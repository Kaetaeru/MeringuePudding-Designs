#!/usr/bin/env python3
"""경제 시뮬레이션 v4: v3(두 단, 두 방식, 기연, 정보, 위협 생성)에 마차 짐칸 규칙을 더한다.

15 흐름 문서 3.1절 6, 10 런과 성장 문서 6.1절 1 (2026-12-04 디자이너 결정):
- 원정 중 굴 밖 마차 짐칸에 실은 것은 건진 것이다. 여러 번 오갈 수 있다.
- 전멸하면(모두 죽으면) 짐칸도 잃는다. 한 명이라도 살아 있으면 짐칸은 지킨다. 공터에는 몬스터가 없다.

원정 하나는 "길"(굴에 들어갔다 짐칸으로 나오는 한 번)의 줄이다. 계획 후보마다 몬테카를로로 기대 매각액을
재고, 가장 큰 것을 고른다(실수 없는 파티). 표준 라이브러리만 쓴다. v3의 문서 값과 가정(A1~A14)을 그대로 가져온다.

실행: python -I economy_sim_v4.py [--n 4000] [--plan-n 150] [--seed 1] [--quick]
가정(B1~B8)과 결과는 research/economy-simulation-v4.md에 있다.
"""
import argparse
import random
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import economy_sim_v3 as v3  # noqa: E402  문서 값, 가정 A1~A14, e_at, room_t, fight_t

BREATH, WALK_UP, WALK_LOW, ROOMS, GROUPS, TRAPS = v3.BREATH, v3.WALK_UP, v3.WALK_LOW, v3.ROOMS, v3.GROUPS, v3.TRAPS
FORTUNE_P, COEF, FEE, CAP, THREATS, SHORT_REST = v3.FORTUNE_P, v3.COEF, v3.FEE, v3.CAP, v3.THREATS, v3.SHORT_REST
INVEST_S, TALK_S, TRAP_S, VAULT_S = v3.INVEST_S, v3.TALK_S, v3.TRAP_S, v3.VAULT_S
BOSS_S, RECALL_S, LADDER_S, MARGIN, FIGHT_OH = v3.BOSS_S, v3.RECALL_S, v3.LADDER_S, v3.MARGIN, v3.FIGHT_OH
RUSH_UP, W0, D0, SIZE_RISK, INTEL_RISK, REST_HEAL = v3.RUSH_UP, v3.W0, v3.D0, v3.SIZE_RISK, v3.INTEL_RISK, v3.REST_HEAL
TAU, SOLO, BAG_RECOVER, SKILL, SIZE_FIGHT = v3.TAU, v3.SOLO, v3.BAG_RECOVER, v3.SKILL, v3.SIZE_FIGHT
e_at, room_t, fight_t = v3.e_at, v3.room_t, v3.fight_t

# ---------------------------------------------------------------- v4 가정 (B1~B8)
LOAD_S = 10            # B1 짐칸에 싣기 (E, 무거운 것은 둘이)
DEPOSIT_S = 2 * WALK_UP + LOAD_S   # B2 윗갱을 턴 뒤 짐칸에 들렀다 수직갱으로: 수직갱 쪽 -> 입구 -> 수직갱
SWEEP_WALK = 30        # B3 짐칸에서 윗갱 입구 쪽 남은 방까지 (한쪽)
BULKY_SHARE = .18      # B4 단 가치 가운데 부피 큰 물건(10lb 이상, 손으로만 나름) 몫 (게임 데이터 깊이 1~3: 21/15/15%)
BULKY_N = (4, 2)       # B4 단마다 부피 큰 물건 수 (인원과 상관없음). 한 사람이 길마다 하나 든다
SWEEP_STEPS = (0, .15, .3, .45, .65)   # B5 짐칸에서 다시 들어가 윗갱 남은 방을 터는 비율
TQ = 2.0               # A13 v3 그대로
WAGON = True           # False면 짐칸 규칙 전 (v3): 짐칸 들르기, 다시 들어가기, 지킴이가 없다


def up_time(n, tm, x, careful):
    t = ROOMS[0] * x * (room_t(n, tm) + (INVEST_S if careful else 0))
    return t + GROUPS[0] * x * fight_t(n, tm) + TRAPS[0] * x * (10 if careful else TRAP_S[False])


def low_time(n, tm, x, careful, intel):
    return x * (ROOMS[1] * (room_t(n, tm) + (INVEST_S if careful else 0)) + GROUPS[1] * fight_t(n, tm)
                + TRAPS[1] * TRAP_S[intel] + VAULT_S[intel])


def candidates(style, n):
    """계획 후보: (윗갱 x, 짐칸에 들르기, 아랫갱 x, 종착점, 다시 들어가 털 윗갱 y, 지킴이 0/1/2)."""
    careful = style == 'careful'
    out = []
    sweeps = SWEEP_STEPS if WAGON else (0,)
    for xu in ((.5, .6, .7, .8, .9, 1.0) if careful else (RUSH_UP,)):
        for dep in ((False, True) if careful and WAGON else (False,)):
            for i in range(0, 21):
                xl = i / 20
                for term in ((False, True) if xl == 1 else (False,)):
                    for y in sweeps:
                        if xu + y > 1 + 1e-9:
                            continue
                        # 지킴이: 0 없음, 1 다시 들어갈 때만, 2 원정 내내 (B7)
                        for keep in (((0, 1, 2) if y else (0, 2)) if n > 1 and WAGON else (0,)):
                            if dep and xl == 0:
                                continue   # 아랫갱에 안 가면 마지막에 어차피 짐칸으로 나온다
                            out.append((xu, dep, xl, term, y, keep))
    return out


@lru_cache(maxsize=None)
def schedule(style, n, sk, intel, cand):
    """길(leg)의 줄. 길 = dict(a, b, inside, phases, haz, bank). 없으면 None (숨 안에 못 끝냄).
    phases: (시작, 끝, 단, x, 몫) — 몫은 'room' 또는 'term'. haz: (시각, 단, 노출)."""
    xu, dep, xl, term, y, keep = cand
    s = SKILL[sk]
    tm = s['time']
    careful = style == 'careful'
    legs = []
    m = n - 1 if keep == 2 else n      # 굴에 들어가는 사람 (B7: 지킴이 하나는 짐칸 옆에 남는다)
    # 길 1: 윗갱 (바로: 35%를 지나며 수직갱까지, 꼼꼼: 살피고 두 무리와 말한다)
    t_up = WALK_UP + up_time(m, tm, xu, careful) + (2 * TALK_S if careful else 0)
    leg = dict(a=0, inside=m, phases=[(WALK_UP, t_up, 0, xu, 'room')], haz=[(t_up, 0, .5 + .5 * xu)])
    t = t_up + SHORT_REST
    if xl > 0:
        if dep:   # B2: 수직갱 쪽에서 입구로 나와 싣고 다시 수직갱으로
            leg['b'] = t + WALK_UP
            legs.append(leg)
            a2 = leg['b'] + LOAD_S
            leg = dict(a=a2, inside=m, phases=[], haz=[])
            t = a2 + WALK_UP
        t_low0 = t + WALK_LOW
        t_low = t_low0 + low_time(m, tm, xl, careful, intel)
        leg['phases'].append((t_low0, t_low, 1, xl, 'room'))
        leg['haz'].append((t_low, 1, .5 + .5 * xl))
        if term:
            t_out = t_low + BOSS_S * tm * SIZE_FIGHT[m] + FIGHT_OH + RECALL_S
            leg['phases'].append((t_out - RECALL_S, t_out - RECALL_S, 1, 1, 'term'))
            leg['haz'].append((t_out - RECALL_S, 2, 1))
        else:
            t_out = t_low + (LADDER_S if intel else WALK_LOW + WALK_UP)
    else:
        t_out = t + WALK_UP   # 아랫갱에 안 가면 걸어 나온다 (v3과 같다)
    leg['b'] = t_out
    legs.append(leg)
    t = t_out + LOAD_S
    # 길 3: 다시 들어가 윗갱 남은 방 (짐칸 지킴이가 있으면 n-1명)
    if y:
        k = n - 1 if keep else n   # keep 1, 2: 다시 들어갈 때 한 명이 남는다
        a = t
        t_in = a + SWEEP_WALK
        t_done = t_in + up_time(k, tm, y, careful)
        t = t_done + SWEEP_WALK
        legs.append(dict(a=a, b=t, inside=k, phases=[(t_in, t_done, 0, y, 'room')], haz=[(t_done, 0, .5 * y)]))
    # 마지막에 싣는 시간은 굴 밖이라 숨과 상관없다. 굴에서 나온 시각에 여유를 둔다.
    if legs[-1]['b'] + MARGIN > BREATH:
        return None
    return tuple(legs)


def expedition(rng, style, n, sk, vu, vl, cand_by_intel, k=5, intel=None):
    """한 원정. 돌려줌: (매각액 gp, 죽은 수, 전멸, 위협으로 죽은 수, 생긴 위협 수, 지킴이가 짐칸을 지켰나).
    intel을 주면 정보 굴림을 건너뛴다 (계획 고르기용)."""
    s = SKILL[sk]
    careful = style == 'careful'
    if intel is None:
        intel = careful and rng.random() < s['intel']
    legs = schedule(style, n, sk, intel, cand_by_intel[intel])
    scale = 20 * COEF[n] * s['pick']
    rate = s['find'] if careful else s['passive']
    val = (vu, vl)
    bulky_left = [0.0, 0.0]        # 손이 모자라 두고 온 부피 큰 물건 (단 가치 몫)

    # 길마다 들어오는 값을 미리 굴린다 (기연 포함). 부피 큰 물건은 들 사람 수만큼만.
    leg_gp = []
    for lg in legs:
        items = []
        for a, b, sec, x, kind in lg['phases']:
            if kind == 'term':
                items.append((a, b, vl * v3.TERM_SHARE * scale))
                continue
            share = 1 - v3.TERM_SHARE if sec == 1 else 1
            v = val[sec] * share * x
            bulky_here = v * BULKY_SHARE + bulky_left[sec]
            bulky_left[sec] = 0
            per_item = val[sec] * share * BULKY_SHARE / BULKY_N[sec]
            can = min(1.0, lg['inside'] / max(1e-9, bulky_here / per_item))
            taken = bulky_here * can
            bulky_left[sec] += bulky_here - taken
            fort = sum(rng.random() < FORTUNE_P * rate for _ in range(round(ROOMS[sec] * x)))
            items.append((a, b, (v * (1 - BULKY_SHARE) + taken + fort * vl) * scale))
        leg_gp.append(items)

    inside = [(lg['a'], lg['b']) for lg in legs]
    t_end = legs[-1]['b']

    def defer(t):
        """위협은 굴 안에 있을 때만 만난다. 밖이면 다음 길에 들어온 뒤 다시 기다린다."""
        for a, b in inside:
            if t < a:
                t = a + rng.expovariate(1 / TAU)
            if t <= b:
                return t
        return None

    ev = []
    for li, lg in enumerate(legs):
        for t, sec, g in lg['haz']:
            m = s['risk'] * SIZE_RISK[lg['inside']] * (INTEL_RISK if intel and sec > 0 else 1)   # 굴 안 인원의 위험
            heal = REST_HEAL if sec > 0 else 1
            ev.append((t, 'haz', (W0[sec] * m * g, D0[sec] * m * g * heal, li)))
        ev.append((lg['b'] + 1e-6, 'bank', li))
    live, made, spawned = {}, {}, 0
    rolls = [m * 60 for m in range(2, int(t_end // 60) + 1)]
    low_leg = next((li for li, lg in enumerate(legs) for ph in lg['phases'] if ph[2] == 1), None)
    if low_leg is not None and not intel:
        t_vault = next(ph[1] for ph in legs[low_leg]['phases'] if ph[2] == 1) - 1
        rolls.append(t_vault)   # A4 금고 자물쇠 소리
    else:
        t_vault = None
    for t in sorted(rolls):
        e = .5 if t == t_vault else e_at(t / BREATH)
        cnt = int(e) + (rng.random() < e - int(e))
        for _ in range(cnt):
            power = sum(THREATS[x][0] for x, a in live.items() for _ in range(a))
            ok = [x for x, (p, mx, w, gate, q, wq) in THREATS.items()
                  if k >= gate and made.get(x, 0) < mx and power + p <= CAP[n] and not (x == 'jang' and live.get('jang'))]
            if not ok:
                break
            x = rng.choices(ok, [THREATS[z][2] for z in ok])[0]
            made[x] = made.get(x, 0) + 1
            live[x] = live.get(x, 0) + 1
            spawned += 1
            meet = defer(t + rng.expovariate(1 / TAU))
            if meet is not None:
                ev.append((meet, 'threat', x))
    ev.sort(key=lambda z: (z[0], z[1] != 'bank'))

    # 진행: 가방(굴 안 파티 공동)은 phase 끝에 들어온다고 보고, 중간 사건은 진행 비율만큼 들어온 값으로 판다.
    def bag_at(li, t):
        return sum(gp * min(1, max(0, (t - a) / max(1, b - a))) for a, b, gp in leg_gp[li])

    bank, deaths, tdeaths = 0.0, 0, 0
    alive = n                     # 살아 있는 사람 (지킴이 포함)
    lost = [0.0] * len(legs)      # 길마다 죽은 사람과 함께 잃은 가방 값
    cur = None

    def current_leg(t):
        for li, (a, b) in enumerate(inside):
            if a <= t <= b:
                return li
        return None

    for t, kind, v in ev:
        if kind == 'bank':
            li = v
            bank += bag_at(li, legs[li]['b']) - lost[li]
            continue
        li = v[2] if kind == 'haz' else current_leg(t)
        if li is None:
            continue
        lg = legs[li]
        keeper = n - lg['inside']           # 밖 짐칸 옆에 있는 사람 (죽지 않는다)
        in_alive = alive - keeper
        if in_alive <= 0:
            continue
        bag = max(0.0, bag_at(li, t) - lost[li])
        if kind == 'haz':
            w, d, _ = v
            is_t = False
            if rng.random() < min(.95, w):
                died = in_alive
            else:
                died = sum(rng.random() < min(.9, d) for _ in range(in_alive))
        else:
            p, mx, wgt, gate, q, wq = THREATS[v]
            if v == 'imp':
                lost[li] += bag * .04
                continue
            r = s['risk'] * TQ
            is_t = True
            if rng.random() < wq * r:
                died = in_alive
            else:
                q = q * r * (SOLO.get(v, 1) if lg['inside'] == 1 else 1)
                died = sum(rng.random() < min(.9, q) for _ in range(in_alive))
            if rng.random() < s['kill']:
                live[v] -= 1
        if not died:
            continue
        deaths += died
        tdeaths += died if is_t else 0
        alive -= died
        if alive <= 0:                       # 전멸: 짐칸도 잃는다
            return 0.0, n, True, tdeaths, spawned, False
        if died >= in_alive:                 # 굴 안 사람은 다 죽었지만 짐칸 지킴이가 산다
            return bank * s['sale'], deaths, False, tdeaths, spawned, True
        lost[li] += bag / in_alive * died * (1 - BAG_RECOVER)
        if (n - alive) * 2 >= n:             # 절반 넘게 죽으면 이 길을 끝내고 나간다 (v2 B12)
            return (bank + max(0.0, bag_at(li, t) - lost[li])) * s['sale'], deaths, False, tdeaths, spawned, False
    return bank * s['sale'], deaths, False, tdeaths, spawned, False


@lru_cache(maxsize=None)
def best_plan(style, n, sk, vu, vl, plan_n, seed):
    """정보 있음/없음마다 기대 매각액이 가장 큰 후보. 같은 난수(시드 고정)로 후보를 비교한다."""
    out = {}
    for intel in ((False, True) if style == 'careful' else (False,)):
        best = None
        for c in candidates(style, n):
            if schedule(style, n, sk, intel, c) is None:
                continue
            rng = random.Random(seed)
            plans = {False: c, True: c}
            m = sum(expedition(rng, style, n, sk, vu, vl, plans, intel=intel)[0] for _ in range(plan_n))
            if best is None or m > best[0] * 1.01:   # 1% 넘게 나아야 바꾼다: 후보 순서상 단순한 계획을 남긴다
                best = (m, c)
        out[intel] = best[1]
    if style != 'careful':
        out[True] = out[False]
    return out


def cell(rng, style, n, sk, vu, vl, N, ks=(5,), plan_n=600, seed=7):
    plans = best_plan(style, n, sk, vu, vl, plan_n, seed)
    out = [expedition(rng, style, n, sk, vu, vl, plans, ks[i % len(ks)]) for i in range(N)]
    fee = FEE * n
    sales = [o[0] for o in out]
    return dict(mean=sum(sales) / N / fee, gp=sum(sales) / N, fail=sum(x < fee for x in sales) / N,
                death=sum(o[1] > 0 for o in out) / N, wipe=sum(o[2] for o in out) / N,
                tdeath=sum(o[3] > 0 for o in out) / N, spawned=sum(o[4] for o in out) / N,
                saved=sum(o[5] for o in out) / N, plans=plans)


def selftest():
    c = (RUSH_UP, False, 1.0, True, 0, 0)
    legs = schedule('rush', 4, 'average', False, c)
    assert legs and len(legs) == 1 and legs[0]['b'] < BREATH, legs
    c = (.6, True, .5, False, .3, 1)
    legs = schedule('careful', 4, 'average', True, c)
    assert legs is None or (len(legs) == 3 and legs[2]['inside'] == 3)
    assert schedule('careful', 4, 'average', False, (1.0, True, 1.0, True, 0, 0)) is None   # 숨 안에 못 끝낸다
    r = random.Random(0)
    a = cell(r, 'rush', 4, 'average', 3, 4, 1500, plan_n=60)
    assert 0 < a['death'] < 1 and a['mean'] > 1, a
    # 지킴이가 밖에 있는 길에서는 전멸하지 않는다: 지킴이가 지킨 원정은 전멸로 세지 않는다
    c = (.5, False, 0.0, False, .15, 1)
    assert schedule('careful', 2, 'skilled', False, c) is not None
    out = [expedition(r, 'careful', 2, 'skilled', 3, 4, {False: c, True: c}, intel=False) for _ in range(3000)]
    assert all(not (o[2] and o[5]) for o in out) and any(o[5] for o in out)


def table(head, rows):
    print('| ' + ' | '.join(head) + ' |')
    print('|' + '---|' * len(head))
    for row in rows:
        print('| ' + ' | '.join(str(x) for x in row) + ' |')
    print()


KO = {'weak': '약함', 'average': '보통', 'skilled': '숙련', 'rush': '바로', 'careful': '꼼꼼'}
RUN = tuple(range(1, 11))


def plan_str(c):
    xu, dep, xl, term, y, keep = c
    p = [f'윗{xu:.2f}']
    if dep:
        p.append('짐칸')
    p.append(f'아랫{xl:.1f}' + ('+종착' if term else ''))
    if y:
        p.append(f'다시 윗{y:.2f}' + (' (지킴이)' if keep == 1 else ''))
    if keep == 2:
        p.append('지킴이 내내')
    return ' → '.join(p)


def main():
    global TQ
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=4000)
    ap.add_argument('--plan-n', type=int, default=600)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--quick', action='store_true', help='가치 격자를 줄인다')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest()
    N, P, rng = a.n, a.plan_n, random.Random(a.seed)
    VU, VL = CHOSEN

    print(f'# 경제 시뮬레이션 v4 (품삯 굴, 마차 짐칸, 칸마다 {N}번, 계획 고르기 {P}번, seed {a.seed})\n')

    print('## 1. 가치 격자 (숙련 2~4인과 보통 4인, 원정 5 기준 위협. 입장료 대비 기대 / 못 건짐)\n')
    rows = []
    grid = ((2.5, 3.5), (3.0, 3.5), (3.0, 4.0), (3.5, 3.5), (2.5, 4.0)) if a.quick else \
        tuple((u, l) for u in (2.0, 2.5, 3.0, 3.5) for l in (3.0, 3.5, 4.0, 4.5))
    for vu, vl in grid:
        row = [vu, vl]
        worst_gap, worst_fail, worst_mean = 0, 0, 99
        for sk, n in (('skilled', 2), ('skilled', 3), ('skilled', 4), ('average', 4)):
            r = cell(rng, 'rush', n, sk, vu, vl, N // 2, plan_n=P)
            c = cell(rng, 'careful', n, sk, vu, vl, N // 2, plan_n=P)
            gap = abs(r['mean'] - c['mean']) / max(r['mean'], c['mean'])
            row.append(f"{r['mean']:.2f}/{c['mean']:.2f} ({100 * gap:.0f}%)")
            if sk == 'skilled':
                worst_gap, worst_fail = max(worst_gap, gap), max(worst_fail, r['fail'], c['fail'])
                worst_mean = min(worst_mean, r['mean'], c['mean'])
        row.append(f'{worst_mean:.2f}x / {100 * worst_gap:.0f}% / {100 * worst_fail:.0f}%')
        rows.append(row)
    table(['윗갱', '아랫갱', '숙련 2인 바로/꼼꼼 (차이)', '숙련 3인', '숙련 4인', '보통 4인',
           '숙련 2~4인 최저 기대 / 최대 차이 / 최대 못 건짐'], rows)

    print(f'## 2. 고른 값 윗갱 {VU}배, 아랫갱 {VL}배: 실력과 인원 (원정 5 기준 위협)\n')
    rows, prow = [], []
    for sk in ('weak', 'average', 'skilled'):
        for n in (1, 2, 3, 4):
            r = cell(rng, 'rush', n, sk, VU, VL, N, plan_n=P)
            c = cell(rng, 'careful', n, sk, VU, VL, N, plan_n=P)
            gap = abs(r['mean'] - c['mean']) / max(r['mean'], c['mean'])
            rows.append([KO[sk], n, f"{r['mean']:.2f}x", f"{c['mean']:.2f}x", f'{100 * gap:.0f}%',
                         f"{100 * r['fail']:.0f}% / {100 * c['fail']:.0f}%", f"{100 * r['wipe']:.1f}% / {100 * c['wipe']:.1f}%",
                         f"{r['gp']:.0f} / {c['gp']:.0f}"])
            prow.append([KO[sk], n, plan_str(r['plans'][False]), plan_str(c['plans'][False]), plan_str(c['plans'][True])])
    table(['실력', '인원', '바로 기대', '꼼꼼 기대', '차이', '못 건짐 (바로/꼼꼼)', '전멸 (바로/꼼꼼)', '평균 gp (바로/꼼꼼)'], rows)
    print('### 고른 계획\n')
    table(['실력', '인원', '바로', '꼼꼼 (정보 없음)', '꼼꼼 (정보 있음)'], prow)

    print('## 3. 사망률 (런의 원정 1~10을 고르게, 10 §10.7 목표: 1명 이상 사망 35~45%, 전멸 8~10%)\n')
    for tq in TQS:
        TQ = tq
        rows = []
        for sk in ('weak', 'average', 'skilled'):
            for n in (1, 2, 4):
                for st in ('rush', 'careful'):
                    r = cell(rng, st, n, sk, VU, VL, N, RUN, plan_n=P)
                    rows.append([KO[sk], n, KO[st], f"{100 * r['death']:.0f}%", f"{100 * r['tdeath']:.0f}%",
                                 f"{100 * r['wipe']:.1f}%", f"{100 * (r['wipe'] + r['saved']):.1f}%", f"{r['spawned']:.1f}"])
        print(f'### 위협 세기 x{tq}\n')
        table(['실력', '인원', '방식', '1명 이상 사망', '위협으로 사망', '전멸 (짐칸 잃음)', '굴 안 전원 사망 (지킴이만 삶 포함)', '생긴 위협 수'], rows)
    TQ = 2.0

    print('## 4. 짐칸 규칙이 없을 때 (v3 비교: 다시 들어가기와 짐칸 들르기를 빼고, 지킴이 없음)\n')
    global WAGON
    WAGON = False
    best_plan.cache_clear()
    rows = []
    for sk, n in (('average', 4), ('skilled', 2), ('skilled', 4)):
        r = cell(rng, 'rush', n, sk, VU, VL, N, plan_n=P)
        c = cell(rng, 'careful', n, sk, VU, VL, N, plan_n=P)
        rows.append([KO[sk], n, f"{r['mean']:.2f}x / {100 * r['fail']:.0f}%", f"{c['mean']:.2f}x / {100 * c['fail']:.0f}%"])
    table(['실력', '인원', '바로 (기대 / 못 건짐)', '꼼꼼'], rows)
    WAGON = True
    best_plan.cache_clear()


CHOSEN = (3.0, 4.0)
TQS = (2.0, 2.5)

if __name__ == '__main__':
    main()
