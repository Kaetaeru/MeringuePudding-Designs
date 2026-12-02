#!/usr/bin/env python3
"""기본 출시판 + 품삯 굴 위협 5종(되돌이, 불끄개, 업둥이, 노름꾼, 꿀꺽) 확인. launch_t1_only.py와 economy_recheck_v4.py를 고치지 않고 불러온다.
표준 라이브러리만 쓴다.

실행: python -I launch_threats.py [--runs 2000] [--seed 1]   (결과는 마크다운 표)

모델 (07 몬스터 도감 14장, 모두 초기값)
  T1  되돌이: 숨이 반을 넘으면 깨어난다(인원별 확률 WAKE). 깨어 있으면 한 명마다 Q_ECHO 확률로 죽는다.
  T2  불끄개: 3층에 1마리(3층에 닿으면), 2층에 인원별 확률 P2로 1마리. 만나면 한 명마다 Q_SNUFF 확률로 죽는다.
  T3  위협마다 따로 전멸 확률 W_THREAT. 실력 위험 배수(SKILL risk)와 인원 배수(SIZE)를 곱한다.
  T4  위협을 잡을 확률 KILL(실력별), 보상은 기준가 REWARD gp. 숨는 시간 때문에 시간 배수 TIME.
  T5  (2026-12-02 추가) 등장 원정 GATE: 런의 몇 번째 원정부터 나오는가. 되돌이 3, 업둥이 1, 노름꾼 2, 꿀꺽 4.
      업둥이: 확률 BABY로 붙는다. 사냥감을 부르고 느려져 한 명마다 Q_BABY. 잡기(업고 관문을 나감) KILL_BABY.
      노름꾼: 2층에 닿으면 확률 GAMB. 사망 없음. 판돈으로 가방의 GAMB_LOSS를 잃는다. 잡을 확률 KILL, 보상 REWARD.
      꿀꺽: 3층에 닿으면 미끼 확률 BAIT, 실력별 GREED로 줍는다. 주우면 한 명마다 Q_GULP, 전멸 W_GULP. 살아 나오면 GULP_OUT 확률로 금(80gp)을 들고 나온다.
기존 위험(층마다의 W0, D0)은 그대로 둔다. 죽은 사람의 가방은 기존 규칙대로 70%를 잃는다.
"""
import argparse
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import launch_t1_only as L  # noqa: E402

E = L.E
WAKE = {1: 0.3, 2: 0.5, 3: 0.6, 4: 0.7}          # 되돌이가 깨어날 확률
P2 = {1: 0.0, 2: 0.2, 3: 0.35, 4: 0.5}           # 2층 불끄개 확률
Q_ECHO, Q_SNUFF = 0.045, 0.035                   # 보통 실력 4인, 한 명마다 죽을 확률 (만났을 때)
SIZE = {'echo': {1: 0.5, 2: 1.0, 3: 1.0, 4: 1.0}, 'snuff': {1: 2.0, 2: 1.3, 3: 1.1, 4: 1.0}}  # 혼자면 대답할 일이 적고, 쓰러지면 살려 줄 사람이 없다
W_THREAT = 0.01
KILL = {'weak': 0.03, 'average': 0.08, 'skilled': 0.15}
REWARD = {'echo': 30, 'snuff': 40}
TIME = 1.05
GATE = {'echo': 3, 'baby': 1, 'gamb': 2, 'gulp': 4}
BABY = {1: 0.4, 2: 0.5, 3: 0.6, 4: 0.7}
Q_BABY = 0.006
KILL_BABY = {'weak': 0.15, 'average': 0.3, 'skilled': 0.45}
GAMB = {1: 0.5, 2: 0.5, 3: 0.6, 4: 0.6}
GAMB_LOSS = 0.04
BAIT = 0.3
GREED = {'weak': 0.7, 'average': 0.5, 'skilled': 0.4}
Q_GULP, W_GULP, GULP_OUT = 0.10, 0.04, 0.6
REWARD.update(baby=20, gamb=25, gulp=80)
STATS = Counter()
ORIG = E.expedition
ORIG_RUN = E.run
IDX = [0]


def run(*a, **k):
    IDX[0] = 0
    return ORIG_RUN(*a, **k)


def hit(rng, e, kind, n, sk, cfg, q=None, w=W_THREAT, kill=None):
    if not e['alive']:
        return
    r = E.SKILL[sk]['risk']
    if rng.random() < w * r * cfg['threat']:
        STATS['threat_deaths'] += e['alive']
        e['deaths'] += e['alive']
        e['alive'], e['bag'] = 0, 0.0
        return
    q = (q if q is not None else (Q_ECHO if kind == 'echo' else Q_SNUFF) * SIZE[kind][n]) * r * cfg['threat']
    died = sum(rng.random() < min(0.9, q) for _ in range(e['alive']))
    if died >= e['alive']:
        e['bag'] = 0.0
    elif died:
        e['bag'] -= e['bag'] / e['alive'] * died * (1 - E.BAG_RECOVER)
    e['deaths'] += died
    e['alive'] -= died
    STATS['threat_deaths'] += died
    if e['alive'] and rng.random() < (kill if kill is not None else KILL[sk]):
        e['bag'] += REWARD[kind]
        STATS['kills'] += 1


def expedition(rng, T, n, sk, level, cfg, boss):
    e = ORIG(rng, T, n, sk, level, cfg, boss)
    IDX[0] += 1
    if cfg.get('threat') and T == 1:
        before = e['deaths']
        if e['reached'] >= 2 and rng.random() < P2[n]:
            hit(rng, e, 'snuff', n, sk, cfg)
        if e['reached'] >= 3 or (e['reached'] == 2 and e['alive'] and rng.random() < 0.5):
            hit(rng, e, 'snuff', n, sk, cfg)
        i = IDX[0]
        if i >= GATE['echo'] and rng.random() < WAKE[n]:
            hit(rng, e, 'echo', n, sk, cfg)
        if i >= GATE['baby'] and rng.random() < BABY[n]:
            hit(rng, e, 'baby', n, sk, cfg, q=Q_BABY, w=0, kill=KILL_BABY[sk])
        if i >= GATE['gamb'] and e['reached'] >= 2 and e['alive'] and rng.random() < GAMB[n]:
            e['bag'] *= 1 - GAMB_LOSS
            if rng.random() < KILL[sk]:
                e['bag'] += REWARD['gamb']
                STATS['kills'] += 1
        if i >= GATE['gulp'] and e['reached'] >= 3 and e['alive'] and rng.random() < BAIT and rng.random() < GREED[sk]:
            STATS['gulps'] += 1
            hit(rng, e, 'gulp', n, sk, cfg, q=Q_GULP, w=W_GULP, kill=GULP_OUT)
        STATS['threat_exps_with_death'] += e['deaths'] > before
    STATS['exps'] += 1
    STATS['exps_with_death'] += e['deaths'] > 0
    STATS['wipes'] += e['alive'] == 0
    return e


E.expedition = expedition
E.run = run


def cfg(rate, threat=0.0):
    return L.cfg_for(3, rate=rate, threat=threat, time=TIME if threat else 1.0)


def rates(n, sk, c, runs, seed):
    STATS.clear()
    rs = E.sim(runs, seed, n, sk, c)
    x = STATS['exps']
    ex = [r['exps'] for r in rs]
    return dict(death=100 * STATS['exps_with_death'] / x, wipe=100 * STATS['wipes'] / x,
                tdeath=100 * STATS['threat_exps_with_death'] / x, kills=100 * STATS['kills'] / x,
                med=E.med(ex), p=f"{E.q(ex, .1)}-{E.q(ex, .9)}", hours=E.med([r['hours'] for r in rs]),
                early=E.pct(rs, lambda r: E.lost(r) and r['exps'] <= 5), gulps=100 * STATS['gulps'] / x)


def selftest():
    a = rates(4, 'average', cfg(1.35), 200, 0)
    b = rates(4, 'average', cfg(1.35, 1.0), 200, 0)
    assert b['death'] > a['death'] and b['tdeath'] > 0 and a['tdeath'] == 0 and b['gulps'] > 0, (a, b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--runs', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest()
    N = a.runs
    print(f'# 기본 출시판 + 위협 5종 (품삯 굴만, 레벨 상한 3, runs={N}, seed={a.seed})\n')
    head = ['설정', '실력', '인원', '1명 이상 사망 원정', '위협으로 사망 원정', '전멸 원정', '원정 100번당 위협 처치',
            '버틴 원정 중앙값', 'P10-P90', '시간(h)', '5번 안 파산']
    rows = []
    for label, c in (('위협 없음, 인상 35%', cfg(1.35)), ('위협, 인상 35%', cfg(1.35, 1.0)),
                     ('위협, 인상 32%', cfg(1.32, 1.0)), ('위협, 인상 30%', cfg(1.30, 1.0))):
        for sk in E.SKILLS:
            for n in (1, 2, 3, 4):
                r = rates(n, sk, c, N, a.seed)
                rows.append([label, E.SKILL_KO[sk], n, f"{r['death']:.0f}%", f"{r['tdeath']:.0f}%", f"{r['wipe']:.1f}%",
                             f"{r['kills']:.0f}%", E.fmt(r['med']), r['p'], f"{r['hours']:.1f}", f"{r['early']:.0f}%"])
    E.table(head, rows)
    print('## 위협 세기 배수 (보통 4인, 인상 32%)\n')
    rows = []
    for m in (0.5, 0.75, 1.0, 1.25, 1.5):
        r = rates(4, 'average', cfg(1.32, m), N, a.seed)
        rows.append([f'x{m}', f"{r['death']:.0f}%", f"{r['wipe']:.1f}%", E.fmt(r['med']), f"{r['hours']:.1f}"])
    E.table(['위협 배수', '1명 이상 사망 원정', '전멸 원정', '버틴 원정 중앙값', '시간(h)'], rows)


if __name__ == '__main__':
    main()
