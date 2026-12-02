#!/usr/bin/env python3
"""고용 동료 시뮬레이션, 재조정 뒤 모델. economy_sim_hireling.py를 고치지 않고 불러와 economy_recheck_v4.py의 값을 건다.
표준 라이브러리만 쓴다.

실행: python -I economy_hireling_v3.py [--runs 2000] [--seed 1] [--share 0.10] [--k 0] [--m 0]   (약 2분)

바꾸는 것: X2(새 2티어 무리와 종착점 XP), X3(새 XP 표), Y1·Y2(무덤 앞 휴식 + 새 아우렌 왕의 B4와 실력별 인원 배수).
고용 규칙 E1~E4, 가정 H1~H9(견습 클레릭의 왕 배수 H7 x1.1 포함), 품삯 10%는 economy_sim_hireling.py 그대로다.
출력의 장 번호는 economy_sim_hireling.py와 같다.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # -I는 스크립트 폴더를 경로에 넣지 않는다
import economy_recheck_v4 as V  # noqa: E402
import economy_sim_hireling as H  # noqa: E402

E = V.E


def patch():
    cfg = V.use(V.V4)                     # economy_sim_v2에 X2, X3, Y1을 건다
    H.GROUPS[2] = list(E.GROUPS[2])       # 같은 값을 고용 모델에도 옮긴다
    H.TERMINAL.update({2: E.TERMINAL[2], 3: E.TERMINAL[3]})
    H.floor_xp.cache_clear()
    H.PROPOSAL['table'] = cfg['table']
    H.boss_p = V.king_p
    return cfg


def selftest(cfg):
    """고용하지 않는 런은 economy_recheck_v4의 경제 모델과 같은 계산이다 (옮긴 값이 맞는지)"""
    for n in (1, 4):
        a = H.sim(40, 0, n, 'average', H.PROPOSAL)
        b = E.sim(40, 0, n, 'average', cfg)
        assert [(r['exps'], r['end'], r['level']) for r in a] == [(r['exps'], r['end'], r['level']) for r in b], n


if __name__ == '__main__':
    selftest(patch())
    H.main()
