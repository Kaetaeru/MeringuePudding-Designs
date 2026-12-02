#!/usr/bin/env python3
"""기본 출시판 경제 확인 (2027-02, 품삯 굴만, 레벨 1~3). economy_recheck_v4.py를 고치지 않고 불러와서 값만 바꾼다.
표준 라이브러리만 쓴다.

실행: python -I launch_t1_only.py [--runs 2000] [--seed 1]   (결과는 마크다운 표)

바꾸는 것
  L1  허가증을 살 수 없다(2·3티어 굴이 없다). 런은 파산으로만 끝난다(감옥은 B14대로 모델 밖).
  L2  레벨 상한 3: 필요 XP 표를 레벨 3까지만 쓴다. XP는 쌓이지만 레벨은 3에서 멈춘다.
  L3  스트레치 1 비교: 송장 창고와 2급 허가증이 있고 레벨 상한 6. 1급 허가증은 없다.
  L4  출시판 손잡이(KNOB): 입장료 인상만 바꿔 본다. 기본 출시판 초기값은 35%(1b).
그 밖의 값은 v4 그대로다(인상 30% 굴별, 시작 금고 20gp x 인원, 층 가치 인원 계수, 부활 벌금 = 1인 입장료, 동료 없음).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I는 스크립트 폴더를 경로에 넣지 않는다
import economy_recheck_v4 as V  # noqa: E402

E, R = V.E, V.R
NO = float('inf')
KNOB = 1.35   # 기본 출시판 입장료 인상 (초기값). 문서 값 1.30이면 보통 4인이 11번(3.3시간)이라 목표 8~10번보다 길다


def cfg_for(cap, t2=False, **kw):
    base = V.use(V.V4)
    return dict(base, permit=lambda n: (25 * n if t2 else NO, NO), table=R.NEW_XP[:cap], **kw)


def cell(rs):
    ex = [r['exps'] for r in rs]
    return [E.fmt(E.med(ex)), f"{E.q(ex, .1)}-{E.q(ex, .9)}", f"{E.med([r['hours'] for r in rs]):.1f}",
            f"{E.pct(rs, lambda r: E.lost(r) and r['exps'] <= 3):.0f}%",
            f"{E.pct(rs, lambda r: E.lost(r) and r['exps'] <= 5):.0f}%",
            f"{E.pct(rs, lambda r: r['end'] == 'cap'):.0f}%", E.fmt(E.med([r['level'] for r in rs]))]


HEAD = ['실력', '인원', '버틴 원정 중앙값', 'P10-P90', '시간(h)', '3번 안 파산', '5번 안 파산', '60번 끊김', '최종 레벨']


def brief(rs):
    ex = [r['exps'] for r in rs]
    return f"{E.fmt(E.med(ex))} ({E.q(ex, .1)}-{E.q(ex, .9)}) / {E.pct(rs, lambda r: E.lost(r) and r['exps'] <= 5):.0f}%"


def selftest():
    rs = E.sim(50, 0, 4, 'skilled', cfg_for(3))
    assert all(r['level'] <= 3 and r['max_tier'] == 1 and r['end'] in ('bust', 'cap') for r in rs)
    rs = E.sim(50, 0, 4, 'skilled', cfg_for(6, t2=True))
    assert all(r['level'] <= 6 and r['max_tier'] <= 2 and r['end'] in ('bust', 'cap') for r in rs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--runs', type=int, default=2000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    selftest()
    N, N2 = a.runs, max(300, a.runs // 2)
    print(f'# 기본 출시판 경제 확인 (품삯 굴만, 레벨 상한 3, runs={N}, 비교 runs={N2}, seed={a.seed})\n')

    for title, c in (('1. 기본 출시판: 품삯 굴만, 레벨 상한 3, 문서 값 그대로 (인상 30%)', cfg_for(3)),
                     (f'1b. 기본 출시판 + 인상 {round((KNOB - 1) * 100)}% (출시판 초기값)', cfg_for(3, rate=KNOB)),
                     ('2. 스트레치 1: 품삯 굴 + 송장 창고, 레벨 상한 6, 문서 값 그대로', cfg_for(6, t2=True))):
        print(f'## {title}\n')
        g = E.grid(N, a.seed, c)
        E.table(HEAD, [[E.SKILL_KO[sk], n] + cell(g[sk, n]) for sk in E.SKILLS for n in (1, 2, 3, 4)])

    print('## 3. 손잡이 하나씩\n')
    print('칸 = 버틴 원정 중앙값 (P10-P90) / 5번 안 파산.\n')
    cols = (('average', 2), ('average', 4), ('weak', 4), ('skilled', 4), ('skilled', 2))
    rows = []
    for label, c in [('기본: 문서 값 (인상 30%)', cfg_for(3))] + \
                    [(f'기본: 인상 {round((r - 1) * 100)}%', cfg_for(3, rate=r)) for r in (1.35, 1.40, 1.45, 1.50)] + \
                    [(f'기본: 품삯 굴 층 가치 x{m}', cfg_for(3, mult=(m, 10, 80))) for m in (0.8, 0.7)] + \
                    [(f'스트레치 1: 인상 {round((r - 1) * 100)}%', cfg_for(6, t2=True, rate=r)) for r in (1.30, 1.40, 1.50)]:
        g = {k: E.sim(N2, a.seed, k[1], k[0], c) for k in cols}
        rows.append([label] + [brief(g[k]) for k in cols])
    E.table(['설정'] + [f'{E.SKILL_KO[sk]} {n}인' for sk, n in cols], rows)


if __name__ == '__main__':
    main()
