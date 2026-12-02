#!/usr/bin/env python3
"""경제 재확인 v4 (무덤 앞 짧은 휴식 + 새 아우렌 왕). economy_recheck_v3.py를 고치지 않고 불러와서 B4만 바꾼다.
표준 라이브러리만 쓴다.

실행: python -I economy_recheck_v4.py [--runs 2000] [--seed 1]   (약 30초, 결과는 마크다운 표)

바꾸는 것 (research/monster-retune.md 9장)
  Y1  B4 왕 승리 확률을 difficulty_sim_v3.py --king --trials 2000 --seed 7 의 "닿았을 때 이김"(4인, 실력과 레벨마다)으로
      바꾼다. X2(새 무리 XP), X3(새 XP 표)는 v3 그대로다.
  Y2  인원 배수를 실력마다 쓴다(같은 출력 2.1절의 보통·숙련 "인원 배수", L8~10 평균). 약함은 4인 승리가 0~6%라 배수를
      낼 수 없어 보통 배수를 쓴다. v3는 보통 배수 하나를 모든 실력에 썼다. 무덤 앞 휴식은 혼자인 보통 파티를 크게
      돕고(배수 0.56 -> 1.01) 숙련은 덜 돕는다(0.60 -> 0.75). 보통 배수를 숙련에 쓰면 숙련 1인 승리를 부풀린다.
  Y3  왕 원정의 시간 계획은 그대로 휴식 1번(30초)만 센다. 무덤 앞에서 쉬면 길에서는 쉬지 않는다고 본다.
비교용 (3장)
  - v3 그대로: economy_recheck_v3.py의 B4 표(difficulty_sim_v2 300번)와 보통 배수
  - v2 왕 2,000번: 무덤 앞 휴식 없이, 이전 왕으로 difficulty_sim_v3를 2,000번 돌린 B4 (300번 표의 우연을 뺀 값)
  - v4를 v3 방식(보통 배수를 모든 실력에)으로
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I는 스크립트 폴더를 경로에 넣지 않는다
import economy_recheck_v3 as R  # noqa: E402

E = R.E
# (4인 B4, {실력: 인원 배수}). 약함은 보통 배수를 쓴다(Y2)
V3 = (R.KING, {'average': R.KING_SIZE})
# difficulty_sim_v3.py --king --trials 2000 --seed 7 --no-tomb-rest --king-fist 2d10+4+3d6
V2_2000 = ({'weak': {7: 0.0, 8: 0.0, 9: 0.01, 10: 0.06},
            'average': {7: 0.02, 8: 0.12, 9: 0.28, 10: 0.47},
            'skilled': {7: 0.17, 8: 0.50, 9: 0.72, 10: 0.90}},
           {'average': {1: 0.56, 2: 1.49, 3: 1.21, 4: 1.0}, 'skilled': {1: 0.60, 2: 0.99, 3: 0.97, 4: 1.0}})
# Y1, Y2: difficulty_sim_v3.py --king --trials 2000 --seed 7 (무덤 앞 휴식 + 새 왕)
V4 = ({'weak': {7: 0.01, 8: 0.01, 9: 0.02, 10: 0.06},
       'average': {7: 0.02, 8: 0.13, 9: 0.28, 10: 0.50},
       'skilled': {7: 0.16, 8: 0.55, 9: 0.77, 10: 0.92}},
      {'average': {1: 1.01, 2: 1.46, 3: 1.14, 4: 1.0}, 'skilled': {1: 0.75, 2: 0.94, 3: 0.93, 4: 1.0}})
KING, SIZE = V4


def king_p(level, n, sk, cfg):
    return min(0.95, KING[sk].get(level, 0.0) * SIZE.get(sk, SIZE['average'])[n] * cfg['boss'])


def use(k):
    global KING, SIZE
    KING, SIZE = k
    cfg = R.configure()
    E.boss_p = king_p
    return cfg


def flat(k):
    """v3 방식: 보통 배수를 모든 실력에"""
    return k[0], {'average': k[1]['average']}


def selftest():
    use(V4)
    assert king_p(9, 4, 'skilled', E.PROPOSAL) == V4[0]['skilled'][9]
    assert king_p(9, 1, 'skilled', E.PROPOSAL) == V4[0]['skilled'][9] * V4[1]['skilled'][1]
    assert king_p(10, 1, 'weak', E.PROPOSAL) == V4[0]['weak'][10] * V4[1]['average'][1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--runs', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest()
    N, N2 = a.runs, max(300, a.runs // 3)
    print(f'# 경제 재확인 v4 (무덤 앞 휴식 + 새 왕, runs={N}, 비교 runs={N2}, seed={a.seed})\n')

    print('## 1. 결과 (새 B4 + 실력별 인원 배수 + 새 무리 XP + 새 XP 표)\n')
    base = E.grid(N, a.seed, use(V4))
    rows = [[E.SKILL_KO[sk], n] + E.report_cell(base[sk, n]) for sk in E.SKILLS for n in (1, 2, 3, 4)]
    E.table(['실력', '인원'] + E.CELL_HEAD, rows)
    print(f'전체 승리율 (약함 25%, 보통 50%, 숙련 25%, 인원 같은 비중): {E.overall_win(base):.1f}%\n')

    print('## 2. 원정 차수별 레벨 (중앙값, 괄호는 그 원정을 시작한 런 비율)\n')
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

    print('## 3. B4 비교\n')
    print('칸 = 원정 수 중앙값 / 승리율 / 5번 안 게임 오버. 맨 끝 열은 12칸 가중 전체 승리율.\n')
    cols = (('average', 1), ('average', 2), ('average', 4), ('weak', 4), ('skilled', 1), ('skilled', 4))
    rows = []
    for label, k, boss in (('v3 그대로 (difficulty_sim_v2 300번 표)', V3, 1.0),
                           ('v2 왕 2,000번 (무덤 앞 휴식 없음, 실력별 배수)', V2_2000, 1.0),
                           ('v4를 v3 방식으로 (보통 배수를 모든 실력에)', flat(V4), 1.0),
                           ('v4: 무덤 앞 휴식 + 새 왕 (1장)', V4, 1.0),
                           ('v4 + 왕 승리 x0.9 (모든 인원)', V4, 0.9)):
        g = E.grid(N2, a.seed, dict(use(k), boss=boss))
        rows.append([label] + [E.brief(g[x]) for x in cols] + [f'{E.overall_win(g):.1f}%'])
    E.table(['B4'] + [f'{E.SKILL_KO[sk]} {n}인' for sk, n in cols] + ['전체 승리'], rows)
    use(V4)


if __name__ == '__main__':
    main()
