#!/usr/bin/env python3
"""경제 재확인 (몬스터 재조정 뒤). economy_sim_v2.py는 고치지 않고 불러와서 값만 바꾼다. 표준 라이브러리만 쓴다.

실행: python -I economy_recheck_v3.py [--runs 2000] [--seed 1]   (약 3분, 결과는 마크다운 표)

바꾸는 것 (research/monster-retune.md)
  X1  B4 왕 승리 확률을 difficulty_sim_v2.py의 "왕 원정에서 왕에게 닿았을 때 이긴 비율"로 바꾼다.
      실력과 레벨마다 표(4인), 인원 배수는 보통 실력 레벨 8~10의 평균.
  X2  2티어 무리 XP를 새 무리 구성으로 바꾼다 (구울 3, 좀비 4, 그림자 2, 뱀파이어 스폰 1, 왕실 납골당 레이스 1·와이트 1·미라 1).
      3티어 종착점은 아우렌 왕 1·갑옷 수호자 1. CR과 마리당 XP는 SRD 값 그대로다.
  X3  필요 XP 표를 "레벨 하나 = 그 티어 보통 4인 원정 한 번"으로 다시 맞춘 값으로 바꾼다.
비교용 민감도
  X4  B1 전투 시간을 difficulty_sim_v2.py에서 잰 평균으로 (2티어 6초, 3티어 15초, 종착점 20 / 30초)
  X5  B3 사망률의 레벨 곡선을 difficulty_sim_v2.py의 보통 4인 원정당 전멸로 맞춘다 (2·3티어만)
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I는 스크립트 폴더를 경로에 넣지 않는다
import economy_sim_v2 as E  # noqa: E402

S_, U_ = True, False
# X1: difficulty_sim_v2.py --trials 300 --seed 7, 2장 "닿았을 때 이김"
KING = {'weak': {7: 0.0, 8: 0.0, 9: 0.03, 10: 0.07},
        'average': {7: 0.01, 8: 0.11, 9: 0.31, 10: 0.53},
        'skilled': {7: 0.13, 8: 0.47, 9: 0.77, 10: 0.90}}
KING_SIZE = {1: 0.43, 2: 1.2, 3: 1.03, 4: 1.0}
# X3: 2티어 증가분은 이전 표(5,700 / 7,000 / 7,000)에 새 2티어 원정 XP 비율(6,748 / 6,968)을 곱해 100 단위로. 1·3티어는 그대로
NEW_XP = (0, 600, 1500, 2300, 7800, 14600, 21400, 27400, 33400, 39400)
# X5: difficulty_sim_v2.py 1장, 보통 4인 원정당 전멸 (2티어 종착점까지, 3티어 돈 원정)
SIM_WIPE = {2: {4: 0.19, 5: 0.01, 6: 0.005}, 3: {7: 0.35, 8: 0.10, 9: 0.05, 10: 0.01}}


def king_p(level, n, sk, cfg):
    return min(0.95, KING[sk].get(level, 0.0) * KING_SIZE[n] * cfg['boss'])


def set_groups(new):
    if new:
        E.GROUPS[2][0] = ((1, 2), [(200, 3, S_)], 1)          # 구울 무리 2 -> 3
        E.GROUPS[2][1] = ((1,), [(50, 4, S_)], 1)             # 좀비 무리 3 -> 4
        E.GROUPS[2][2] = ((1, 2), [(100, 2, S_)], .5)         # 그림자 1~2 -> 2
        E.GROUPS[2][-2] = ((3,), [(1800, 1, S_)], .5)         # 뱀파이어 스폰 1~2 -> 1
        E.TERMINAL[2] = [(1800, 1, U_), (700, 1, S_), (700, 1, S_)]
        E.TERMINAL[3] = [(13000, 1, U_), (2900, 1, S_)]
    else:
        E.GROUPS[2][0] = ((1, 2), [(200, 2, S_)], 1)
        E.GROUPS[2][1] = ((1,), [(50, 3, S_)], 1)
        E.GROUPS[2][2] = ((1, 2), [(100, 1, S_)], .5)
        E.GROUPS[2][-2] = ((3,), [(1800, 1, S_)], .5)
        E.TERMINAL[2] = [(1800, 1, U_), (700, 2, S_), (700, 2, S_)]
        E.TERMINAL[3] = [(13000, 1, U_), (2900, 2, S_)]
    E.floor_xp.cache_clear()


def set_b1(sim):
    E.FIGHT_S.update({1: 3.5, 2: 6.0, 3: 15.0} if sim else {1: 3.5, 2: 4.4, 3: 10.0})
    E.BOSS_S.update({1: 15.0, 2: 20.0, 3: 30.0} if sim else {1: 15.0, 2: 30.0, 3: 60.0})
    E.plan.cache_clear()
    E.floor_time.cache_clear()


ORIG_RISK, ORIG_BOSS = E.risk_mult, E.boss_p


def econ_wipe(T, level):
    """경제 모델이 보통 4인에게 주는 원정당 전멸 (B3, 계획한 정리 비율로)"""
    F, x, term = E.plan(T, 4, 1.0, 'q9')
    g, rm = 0.5 + 0.5 * x, ORIG_RISK(T, level, 4, 'average', E.PROPOSAL)
    keep = 1.0
    for f in range(F):
        keep *= 1 - min(0.95, E.W0[T][f] * rm * g)
    if term and T < 3:
        keep *= 1 - min(0.95, E.W0[T][3] * rm)
    return 1 - keep


def set_b3(sim):
    if not sim:
        E.risk_mult = ORIG_RISK
        return
    fac = {T: {l: SIM_WIPE[T][l] / max(1e-9, econ_wipe(T, l)) for l in SIM_WIPE[T]} for T in SIM_WIPE}

    def risk(T, level, n, sk, cfg):
        f = fac.get(T, {}).get(min(max(level, E.BAND[T][0]), E.BAND[T][1]), 1.0) if T in fac else 1.0
        return ORIG_RISK(T, level, n, sk, cfg) * f
    E.risk_mult = risk


def tier_xp():
    out = {}
    for T in (1, 2, 3):
        F, x, term = E.plan(T, 4, 1.0, 'q9')
        g = 0.5 + 0.5 * x
        xp = sum(E.xp_share(T, f, 4, E.PROPOSAL) for f in range(1, F + 1)) * g * E.SKILL['average']['kill']
        if term:
            xp += E.xp_share(T, 0, 4, E.PROPOSAL) * E.SKILL['average']['kill'] + E.MILESTONE[T]
        out[T] = (xp, F, x, term)
    return out


def configure(king=True, groups=True, table=True, b1=False, b3=False):
    E.boss_p = king_p if king else ORIG_BOSS
    set_groups(groups)
    set_b1(b1)
    set_b3(b3)
    return dict(E.PROPOSAL, table=NEW_XP if table else E.FIT_XP)


def selftest():
    assert E.level_for(2299, NEW_XP) == 3 and E.level_for(7800, NEW_XP) == 5 and E.level_for(39400, NEW_XP) == 10
    assert king_p(9, 4, 'average', E.PROPOSAL) == 0.31
    set_groups(True)
    assert abs(tier_xp()[2][0] - 6748) < 5, tier_xp()[2]
    set_groups(False)
    assert abs(tier_xp()[2][0] - 6968) < 5


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--runs', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest()
    N, N2 = a.runs, max(300, a.runs // 3)
    print(f'# 경제 재확인 (몬스터 재조정 뒤, runs={N}, 비교 runs={N2}, seed={a.seed})\n')

    print('## 1. 티어별 보통 4인 원정 한 번의 파티 XP (경제 모델, 전투 + 종착점 마일스톤, 의뢰·이야기 제외)\n')
    rows = []
    for label, kw in (('이전 무리 (07 지금 값)', dict(groups=False)), ('새 무리', dict(groups=True)),
                      ('새 무리 + 전투 시간 X4', dict(groups=True, b1=True))):
        configure(**kw)
        tx = tier_xp()
        rows.append([label] + [f'{tx[T][0]:,.0f} (층 {tx[T][1]}, x {tx[T][2]:.2f}{", 종착점" if tx[T][3] else ""})'
                               for T in (1, 2, 3)])
    E.table(['무리', '품삯 굴', '송장 창고', '악마의 항문'], rows)
    print('필요 XP 표 (누적, 레벨 2~10): 이전 ' + ' / '.join(f'{x:,}' for x in E.FIT_XP[1:]) +
          ', 새 값 ' + ' / '.join(f'{x:,}' for x in NEW_XP[1:]) + '\n')

    print('## 2. 결과 (새 B4 + 새 무리 XP + 새 XP 표)\n')
    cfg = configure()
    base = E.grid(N, a.seed, cfg)
    rows = [[E.SKILL_KO[sk], n] + E.report_cell(base[sk, n]) for sk in E.SKILLS for n in (1, 2, 3, 4)]
    E.table(['실력', '인원'] + E.CELL_HEAD, rows)
    print(f'전체 승리율 (약함 25%, 보통 50%, 숙련 25%, 인원 같은 비중): {E.overall_win(base):.1f}%\n')

    print('## 3. 원정 차수별 레벨 (중앙값, 괄호는 그 원정을 시작한 런 비율)\n')
    rows = []
    for sk in E.SKILLS:
        for n in (1, 4):
            rs = base[sk, n]
            row = [E.SKILL_KO[sk], n]
            for k in E.LEVEL_AT:
                lv = [r['levels'][k - 1] for r in rs if len(r['levels']) >= k]
                row.append(f'{E.fmt(E.med(lv))} ({100 * len(lv) / len(rs):.0f}%)' if lv else '-')
            rows.append(row)
    E.table(['실력', '인원'] + [f'{k}번째' for k in E.LEVEL_AT], rows)

    print('## 4. 무엇이 바뀌었나 (하나씩)\n')
    print('칸 = 원정 수 중앙값 / 승리율 / 5번 안 게임 오버. 맨 끝 열은 12칸 가중 전체 승리율.\n')
    cols = (('average', 1), ('average', 2), ('average', 4), ('weak', 4), ('skilled', 1), ('skilled', 4))
    rows = []
    for label, kw in (('경제 v2 제안 그대로 (이전 B4, 이전 무리, 이전 XP 표)', dict(king=False, groups=False, table=False)),
                      ('새 B4만', dict(king=True, groups=False, table=False)),
                      ('새 B4 + 새 무리 XP (XP 표는 이전)', dict(king=True, groups=True, table=False)),
                      ('새 B4 + 새 무리 XP + 새 XP 표 (2장)', dict()),
                      ('2장 + 전투 시간 X4', dict(b1=True)),
                      ('2장 + 사망 곡선 X5', dict(b3=True)),
                      ('2장 + X4 + X5', dict(b1=True, b3=True)),
                      ('2장 + 왕 승리 x1.2', dict()),
                      ('2장 + 왕 승리 x0.8', dict())):
        c = configure(**kw)
        if 'x1.2' in label:
            c = dict(c, boss=1.2)
        if 'x0.8' in label:
            c = dict(c, boss=0.8)
        g = E.grid(N2, a.seed, c)
        rows.append([label] + [E.brief(g[x]) for x in cols] + [f'{E.overall_win(g):.1f}%'])
    E.table(['설정'] + [f'{E.SKILL_KO[sk]} {n}인' for sk, n in cols] + ['전체 승리'], rows)
    configure()


if __name__ == '__main__':
    main()
