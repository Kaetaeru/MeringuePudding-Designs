#!/usr/bin/env python3
"""경제 시뮬레이션 v3: 두 단 구조(윗갱/아랫갱), 두 플레이 방식(바로 내려가기/꼼꼼히), 기연, 정보 할인,
위협 생성(07 §14.19), 짧은 휴식. 품삯 굴 원정 하나를 모델링한다. 표준 라이브러리만 쓴다.

실행: python -I economy_sim_v3.py [--n 4000] [--seed 1]     (결과는 마크다운 표)
문서 근거와 가정(A1~A14)은 research/economy-simulation-v3.md에 있다.
"""
import argparse
import random
import sys
from functools import lru_cache

# ---------------------------------------------------------------- 문서 값
BREATH = 720                                   # 10 §4.1, 08 §2.1
WALK_UP, WALK_LOW = 90, 60                     # 08 §2.1 입구->수직갱, 수직갱->종착점
ROOMS = (12, 8)                                # 08 §2.1
GROUPS, TRAPS = (5, 4), (4, 3)
FORTUNE_P = 0.05                               # 08 §2.2 방마다
COEF = {1: .3, 2: .55, 3: .8, 4: 1.0}          # 06 §2.3 인원 계수
FEE = 5                                        # 06 §2.2 품삯 굴 1인 기본 입장료
CAP = {1: 3, 2: 4, 3: 5, 4: 6}                 # 07 §14.19 힘 상한
# 위협: 힘, 원정마다 최대, 무게, 등장 원정(07 §14.19), 만났을 때 한 명 사망(A9), 만났을 때 전멸(A9)
THREATS = {'darkmantle': (1, 2, 40, 1, .006, 0), 'imp': (1, 1, 20, 2, 0, 0), 'cloaker': (2, 2, 30, 1, .035, .01),
           'doppel': (2, 1, 15, 5, .04, .01), 'jang': (3, 1, 10, 3, .045, .01)}
E_CURVE = ((0, 0), (.2, 0), (.3, .2), (.5, .4), (.7, .7), (.85, 1.0), (.95, 1.5), (1, 1.5))   # 07 §14.19
SHORT_REST = 30                                # 02 §2

# ---------------------------------------------------------------- 가정 (v2 B1~B18에서 가져오거나 새로 정함)
ROOM_S, LOOT_S, LOOT_PAR = 9, 18, .7           # A1 방 하나: 걷기 9초 + 줍기 18초 / (1 + 0.7(n-1))
INVEST_S, TALK_S, FORT_S = 10, 30, 20          # A2 살피기(방마다), 무리와 말하기(윗갱 두 무리), 기연 처리
FIGHT_S, FIGHT_OH = 3.5, 10                    # A3 v2 B1
SIZE_FIGHT = {1: .8, 2: .9, 3: .95, 4: 1.0}
TRAP_S, VAULT_S = {True: 5, False: 15}, {True: 5, False: 30}   # A4 정보 있음/없음
BOSS_S, RECALL_S, LADDER_S, MARGIN = 15, 10, 40, 45            # A5 (08 §10.4 지름길 약 40초)
TERM_SHARE = .4                                # A6 아랫갱 가치 중 종착점(고블린 두목 방) 몫
RUSH_UP = .35                                  # A7 바로 내려가는 파티가 윗갱에서 거치는 방 비율(v2 B2)
W0, D0 = (.035, .03, .03), (.015, .01, .01)    # A8 윗갱, 아랫갱, 종착점 (v2 B3의 1+2층, 3층, 종착점)
SIZE_RISK = {1: 1.25, 2: 1.15, 3: 1.05, 4: 1.0}
INTEL_RISK, REST_HEAL = .7, .8                 # A10 정보가 있으면 아랫갱 위험 x0.7, 짧은 휴식 뒤 1인 사망 x0.8
TAU = 150                                      # A11 위협이 생겨서 파티와 만나기까지 평균(초)
SOLO = {'jang': .5, 'cloaker': 2.0}            # launch_threats.py SIZE (혼자)
BAG_RECOVER = .3
SKILL = {  # A12 v2 B18 + 새 값: 시간, 위험, 줍기, 매각(감정·흥정·깨짐), 살펴서 찾기, 지나가며 찾기, 정보 얻기, 위협 잡기
    'weak': dict(time=1.3, risk=1.6, pick=.75, sale=.85, find=.6, passive=.15, intel=.5, kill=.03),
    'average': dict(time=1.0, risk=1.0, pick=.85, sale=.94, find=.8, passive=.2, intel=.7, kill=.08),
    'skilled': dict(time=.8, risk=.55, pick=.95, sale=1.0, find=.9, passive=.25, intel=.85, kill=.15),
}
CARRY = {1: .85, 2: .95, 3: 1.0, 4: 1.0}
TQ = 2.0                                       # A13 위협 세기 배수 (10 §10.7 사망률에 맞춘 값)


def e_at(t):
    for (a, ea), (b, eb) in zip(E_CURVE, E_CURVE[1:]):
        if t <= b:
            return ea + (eb - ea) * (t - a) / (b - a)
    return E_CURVE[-1][1]


def room_t(n, tm):
    return ROOM_S * tm + LOOT_S / (1 + LOOT_PAR * (n - 1))


def fight_t(n, tm):
    return FIGHT_S * SIZE_FIGHT[n] * tm + FIGHT_OH


@lru_cache(maxsize=None)
def plan(style, n, sk, intel, vu, vl):
    """가장 값이 큰 계획: (x_up, x_low, 종착점, 시간표). 시간표 = (윗갱 끝, 아랫갱 끝, 나가는 시각)."""
    tm = SKILL[sk]['time']
    careful = style == 'careful'
    s = SKILL[sk]
    best = None
    for xu in ((.5, .6, .7, .8, .9, 1.0) if careful else (RUSH_UP,)):
        up = WALK_UP + ROOMS[0] * xu * (room_t(n, tm) + (INVEST_S if careful else 0))
        up += GROUPS[0] * xu * fight_t(n, tm) + TRAPS[0] * xu * (10 if careful else TRAP_S[False])
        up += 2 * TALK_S if careful else 0
        fort_rate = FORTUNE_P * (s['find'] if careful else s['passive'])
        ev_up = vu * xu + ROOMS[0] * xu * fort_rate * vl
        cands = [(ev_up, xu, 0.0, False, up, up, up + WALK_UP)] if up + WALK_UP + SHORT_REST + MARGIN <= BREATH else []
        for i in range(1, 21):
            xl = i / 20
            low = WALK_LOW + xl * (ROOMS[1] * (room_t(n, tm) + (INVEST_S if careful else 0)) + GROUPS[1] * fight_t(n, tm)
                                  + TRAPS[1] * TRAP_S[intel] + VAULT_S[intel])
            ev = ev_up + vl * (1 - TERM_SHARE) * xl + ROOMS[1] * xl * fort_rate * vl
            end_low = up + low
            for term in ((False, True) if xl == 1 else (False,)):
                if term:
                    out = end_low + BOSS_S * tm * SIZE_FIGHT[n] + FIGHT_OH + RECALL_S
                    v = ev + vl * TERM_SHARE
                else:
                    out = end_low + (LADDER_S if intel else WALK_LOW + WALK_UP)
                    v = ev
                if out + SHORT_REST + MARGIN <= BREATH:
                    cands.append((v, xu, xl, term, up, end_low, out))
        for c in cands:
            if best is None or c[0] > best[0] + 1e-9:
                best = c
    return best[1:]


def expedition(rng, style, n, sk, vu, vl, k=5):
    """한 원정. 돌려줌: (매각액 gp, 죽은 수, 전멸, 위협으로 죽은 수, 생긴 위협 수)."""
    s = SKILL[sk]
    careful = style == 'careful'
    intel = careful and rng.random() < s['intel']
    if not careful and k >= 2:   # 굴의 기억(08 §11.1 6): 바로 내려가는 파티는 지름길을 찾지 않으므로 기억도 없다
        intel = False
    xu, xl, term, t_up, t_low, t_out = plan(style, n, sk, intel, vu, vl)
    t_up += SHORT_REST if not careful else 0     # 짧은 휴식: 바로 내려가는 파티는 수직갱에서, 꼼꼼한 파티는 윗갱 끝에서
    t_low += SHORT_REST
    t_out += SHORT_REST
    scale = 20 * COEF[n] * CARRY[n] * s['pick']    # 4인 입장료 20gp 기준 배수 -> gp
    rate = s['find'] if careful else s['passive']
    fort_up = sum(rng.random() < FORTUNE_P * rate for _ in range(round(ROOMS[0] * xu)))
    fort_low = sum(rng.random() < FORTUNE_P * rate for _ in range(round(ROOMS[1] * xl)))
    # 시간 구간마다 들어오는 값: (시작, 끝, gp)
    phases = [(WALK_UP, t_up, (vu * xu + fort_up * vl) * scale), (t_up + WALK_LOW, t_low, (vl * (1 - TERM_SHARE) * xl + fort_low * vl) * scale)]
    term_v = vl * TERM_SHARE * scale if term else 0.0

    def bag_at(t):
        return sum(g * min(1, max(0, (t - a) / max(1, b - a))) for a, b, g in phases)

    # 사건: (시각, 종류, 값)
    ev = []
    rm = s['risk'] * SIZE_RISK[n]
    g_up, g_low = .5 + .5 * xu, .5 + .5 * xl
    ev.append((t_up, 'haz', (W0[0] * rm * g_up, D0[0] * rm * g_up)))
    if xl > 0:
        lm = rm * (INTEL_RISK if intel else 1)
        ev.append((t_low, 'haz', (W0[1] * lm * g_low, D0[1] * lm * g_low * REST_HEAL)))
        if term:
            ev.append((t_out - RECALL_S, 'haz', (W0[2] * lm, D0[2] * lm * REST_HEAL)))
    # 위협 생성 (07 §14.19): 2분부터 1분마다
    live, made, spawned = {}, {}, 0
    rolls = [m * 60 for m in range(2, int(t_out // 60) + 1)]
    if xl > 0 and not intel:
        rolls.append(t_low - 1)   # A4: 금고 자물쇠를 따는 소리가 굴림 하나를 더 부른다
    for t in sorted(rolls):
        e = e_at(t / BREATH) if t != t_low - 1 else .5
        cnt = int(e) + (rng.random() < e - int(e))
        for _ in range(cnt):
            power = sum(THREATS[x][0] for x, a in live.items() for _ in range(a))
            ok = [x for x, (p, mx, w, gate, q, wq) in THREATS.items()
                  if k >= gate and made.get(x, 0) < mx and power + p <= CAP[n] and not (x == 'jang' and live.get('jang'))]
            if not ok:
                break
            x = rng.choices(ok, [THREATS[y][2] for y in ok])[0]
            made[x] = made.get(x, 0) + 1
            live[x] = live.get(x, 0) + 1
            spawned += 1
            meet = t + rng.expovariate(1 / TAU)
            if meet < t_out:
                ev.append((meet, 'threat', x))
    ev.sort(key=lambda z: z[0])
    alive, deaths, tdeaths, bag, last, lost = n, 0, 0, 0.0, 0.0, 1.0
    for t, kind, val in ev:
        bag += bag_at(t) - bag_at(last)
        last = t
        if kind == 'haz':
            w, d = val
            if rng.random() < min(.95, w):
                return 0.0, deaths + alive, True, tdeaths, spawned
            died = sum(rng.random() < min(.9, d) for _ in range(alive))
            is_t = False
        else:
            p, mx, wgt, gate, q, wq = THREATS[val]
            if val == 'imp':
                bag *= .96
                continue
            r = s['risk'] * TQ
            if rng.random() < wq * r:
                return 0.0, deaths + alive, True, tdeaths + alive, spawned
            q = q * r * (SOLO.get(val, 1) if n == 1 else 1)
            died = sum(rng.random() < min(.9, q) for _ in range(alive))
            is_t = True
            if rng.random() < s['kill']:
                live[val] -= 1
        if died >= alive:
            return 0.0, deaths + alive, True, tdeaths + (alive if is_t else 0), spawned
        if died:
            bag -= bag / alive * died * (1 - BAG_RECOVER)
            deaths += died
            tdeaths += died if is_t else 0
            alive -= died
            if (n - alive) * 2 >= n:   # 절반 넘게 죽으면 그 자리에서 나간다 (v2 B12)
                return bag * s['sale'], deaths, False, tdeaths, spawned
    bag += bag_at(t_out) - bag_at(last) + term_v
    return bag * s['sale'], deaths, False, tdeaths, spawned


def cell(rng, style, n, sk, vu, vl, N, ks=(5,)):
    out = [expedition(rng, style, n, sk, vu, vl, ks[i % len(ks)]) for i in range(N)]
    fee = FEE * n
    sales = [o[0] for o in out]
    return dict(mean=sum(sales) / N / fee, fail=sum(x < fee for x in sales) / N, death=sum(o[1] > 0 for o in out) / N,
                wipe=sum(o[2] for o in out) / N, tdeath=sum(o[3] > 0 for o in out) / N, spawned=sum(o[4] for o in out) / N)


def selftest():
    assert abs(e_at(.5) - .4) < 1e-9 and e_at(.1) == 0 and abs(e_at(.9) - 1.25) < 1e-9
    p = plan('rush', 4, 'average', False, 3, 4)
    assert p[2] and p[1] == 1, p           # 보통 4인은 바로 내려가면 종착점까지 닿는다
    p = plan('careful', 4, 'average', True, 3, 4)
    assert p[0] >= .5, p
    r = random.Random(0)
    a = cell(r, 'rush', 4, 'average', 3, 4, 2000)
    assert 0 < a['death'] < 1 and a['mean'] > 1, a


def table(head, rows):
    print('| ' + ' | '.join(head) + ' |')
    print('|' + '---|' * len(head))
    for r in rows:
        print('| ' + ' | '.join(str(x) for x in r) + ' |')
    print()


KO = {'weak': '약함', 'average': '보통', 'skilled': '숙련', 'rush': '바로', 'careful': '꼼꼼'}
RUN = tuple(range(1, 11))     # 런의 원정 1~10 (위협 등장 원정을 고르게 섞는다)


def main():
    global TQ
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=4000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest()
    N, rng = a.n, random.Random(a.seed)

    print(f'# 경제 시뮬레이션 v3 (품삯 굴, 칸마다 {N}번, seed {a.seed})\n')
    print('## 1. 계획 (보통 실력, 정보 있음/없음)\n')
    rows = []
    for st in ('rush', 'careful'):
        for n in (1, 2, 3, 4):
            for intel in (False, True):
                if st == 'rush' and intel:
                    continue
                xu, xl, term, tu, tl, to = plan(st, n, 'average', intel, 3.0, 4.0)
                rows.append([KO[st], n, '있음' if intel else '없음', f'{xu:.2f}', f'{xl:.2f}', '예' if term else '아니오',
                             f'{tu:.0f}', f'{tl:.0f}', f'{to:.0f}'])
    table(['방식', '인원', '정보', '윗갱 x', '아랫갱 x', '종착점', '윗갱 끝(초)', '아랫갱 끝(초)', '나감(초)'], rows)

    print('## 2. 가치 격자 (보통 4인, 원정 5 기준 위협, 입장료 대비 기대 매각액 / 못 건짐)\n')
    rows = []
    for vu in (2.0, 2.5, 3.0, 3.5):
        for vl in (3.0, 3.5, 4.0, 4.5, 5.0):
            r = cell(rng, 'rush', 4, 'average', vu, vl, N)
            c = cell(rng, 'careful', 4, 'average', vu, vl, N)
            gap = abs(r['mean'] - c['mean']) / max(r['mean'], c['mean'])
            rows.append([vu, vl, f"{r['mean']:.2f}x / {100 * r['fail']:.0f}%", f"{c['mean']:.2f}x / {100 * c['fail']:.0f}%",
                         f'{100 * gap:.0f}%'])
    table(['윗갱', '아랫갱', '바로', '꼼꼼', '차이'], rows)

    VU, VL = CHOSEN
    print(f'## 3. 고른 값 윗갱 {VU}배, 아랫갱 {VL}배: 실력과 인원 (원정 5 기준 위협)\n')
    rows = []
    for sk in ('weak', 'average', 'skilled'):
        for n in (1, 2, 3, 4):
            r = cell(rng, 'rush', n, sk, VU, VL, N)
            c = cell(rng, 'careful', n, sk, VU, VL, N)
            gap = abs(r['mean'] - c['mean']) / max(r['mean'], c['mean'])
            rows.append([KO[sk], n, f"{r['mean']:.2f}x", f"{c['mean']:.2f}x", f'{100 * gap:.0f}%',
                         f"{100 * r['fail']:.0f}% / {100 * c['fail']:.0f}%", f"{100 * r['wipe']:.0f}% / {100 * c['wipe']:.0f}%"])
    table(['실력', '인원', '바로 기대', '꼼꼼 기대', '차이', '못 건짐 (바로/꼼꼼)', '전멸 (바로/꼼꼼)'], rows)

    print('## 4. 사망률 (런의 원정 1~10을 고르게, 10 §10.7 목표: 1명 이상 사망 약 40%, 전멸 약 9%)\n')
    for tq in TQS:
        TQ = tq
        rows = []
        for sk in ('weak', 'average', 'skilled'):
            for n in (1, 2, 4):
                for st in ('rush', 'careful'):
                    r = cell(rng, st, n, sk, VU, VL, N, RUN)
                    rows.append([KO[sk], n, KO[st], f"{100 * r['death']:.0f}%", f"{100 * r['tdeath']:.0f}%",
                                 f"{100 * r['wipe']:.1f}%", f"{r['spawned']:.1f}"])
        print(f'### 위협 세기 x{tq}\n')
        table(['실력', '인원', '방식', '1명 이상 사망', '위협으로 사망', '전멸', '생긴 위협 수'], rows)
    TQ = 2.0


CHOSEN = (3.0, 4.0)
TQS = (1.0, 2.0, 2.5)

if __name__ == '__main__':
    main()
