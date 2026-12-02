#!/usr/bin/env python3
"""던전은 돈이다 - 런 경제 시뮬레이션 v2 (새 구조). 표준 라이브러리만 쓴다.

실행: python -I economy_sim_v2.py [--runs 2000] [--seed 1]   (결과는 마크다운 표로 stdout에 출력)

이전 모델(economy_sim.py)의 구조를 따른다. 바뀐 것: 파티 전원이 들어가고 전원의 입장료를 낸다, 죽은 사람은
다음 원정에 자동으로 돌아오고 정산 때 벌금을 낸다, 악마의 항문 최종 보스를 쓰러뜨리면 런이 엔딩으로 끝난다,
레벨 1~10과 새 XP 표, 숨 안에서 층을 얼마나 정리하는지 시간으로 계산한다, 매입소 자동 감정과 흥정,
깨지기 쉬운 물건, 실력 프로필 3개(weak / average / skilled).

문서에서 가져온 규칙 (2026-12-02 문서 기준으로 확인함)
  D1  원정에는 언제나 파티 전원이 들어가고 전원이 입장료를 낸다. 전원의 입장료를 못 내면 파산 (10 7.1~7.2)
  D2  죽은 사람은 다음 원정에 자동으로 돌아온다. 들고 있던 가방을 잃고, 정산 때 금고에서 부활 벌금 (10 7.1, 06 2.1)
  D3  악마의 항문 종착점의 아우렌 왕을 쓰러뜨리면 엔딩. 카노푸스 단지를 부순 뒤면 진 엔딩 (10 1장, 08 9.2~9.4)
  D4  레벨 1~10, 누적 XP 300/800/1,500/5,000/9,000/14,000/30,000/50,000/70,000, 긴 휴식마다 레벨업 (10 6.3)
  D5  티어 권장 레벨 1~3 / 4~6 / 7~10. 2급 허가증은 파티 레벨 4, 1급은 7 (10 6.3)
  D6  숨 12분, 악마의 항문 6분. 걷기 3m/초, [모두 담기], 동전 자동 줍기, 짧은 휴식 30초 (10 4.1, 02 2장, 08 4.3)
  D7  방 수 8/10/12, 악마의 항문 4/5/6. 무리 3/4/5 x 굴 배율(1.0 / 1.25 / 1.0). 함정 2/3/4 x (1 / 1 / 1.5) (08 2장, 8장)
  D8  층 가치(4인) 20/35/90gp x 물건 가치 배율 1/10/60. 종착점에 3층 가치의 절반 (06 2.3, 08 9.1)
  D9  입장료(1인) = 기본 5/50/300gp x 인상^(지난 원정 수), 동화 단위 올림. 인상 15% (06 2.2, 10 5장)
  D10 숙박비 1인당 5sp, 못 내면 레벨업만 못 한다 (10 6.2)
  D11 매입소: 자동 감정(파티 최고 수동 감정 값, 못 미치면 기준가의 50%), 흥정 정산마다 1번
      (성공 +20%, 자연 20 +50%, 자연 1 -10%), 감정 DC 드묾 15 / 희귀 20 (06 3.3, 4장)
  D12 깨지기 쉬운 물건: 약한 충격 -10%, 보통 -25%, 큰 충격 깨짐 (06 5.13)
  D13 마일스톤 XP 의뢰 50, 종착점 100/2,000/10,000, 이야기 150. 종착점 의뢰 보수 = 그 굴의 4인 입장료 합 (10 6.3, 09 4장)
  D14 장례 영역 카드 "장례 할인": 부활 벌금 30% 할인. 핵심 특성: 긴 휴식마다 1회 현장 복귀 (02 12.8)
  D15 감옥 = 게임 오버 (05 7.1)
  D16 무리 XP는 07의 SRD CR XP. 무리 표는 이전 모델 것에서 밴시를 스펙터 무리(스펙터 3)로 바꿨다 (07 12.3)
  D17 로그 INT 12, 감정 숙련, 6레벨 감정 특기. 숙련 보너스 +2/+3/+4 (레벨 1~4/5~8/9~10). CHA 최고 14 (02 3장, 5장)
  D18 문서의 현재 인원 보정: 무리 마리 수 x 0.5/0.7/0.85/1.0, 종류별 반올림 최소 1, 단독 몬스터와 보스는 그대로 (07 2장)

제안 패키지 (PROPOSAL, 보고서의 "권하는 숫자")
  입장료 인상 30%, 굴별로 센다(품삯 굴은 런 시작부터, 2·3티어는 허가증을 산 원정부터). 기본 입장료 5/50/300gp 그대로.
  시작 금고 20gp x 인원. 층 가치 배율 1/10/80. 인원별 층 가치 계수 0.3/0.55/0.8/1.0. 종착점 의뢰 보수 = 파티 기본 입장료 합.
  부활 벌금 = 죽은 사람마다 그 원정의 1인 입장료, 외상 없음. 허가증 2급 25gp x 인원, 1급 250gp x 인원.
  전투 XP = 4인 기준 XP / 4 (인원과 상관없음). 인원 보정은 난이도 분석 9.2(Q9 A). XP 표 600/1,500/2,300/8,000/15,000/
  22,000/28,000/34,000/40,000 (레벨 하나 = 그 티어 보통 4인 원정 한 번).

지어낸 가정 (문서에 값이 없어서 정함. 보고서에도 같은 번호로 적음)
  B1  시간 모델(초): 방 9 (걷기 3m/초로 이전 15초의 이동 몫을 줄임), 물건 1.0 ([모두 담기]), 추가 인원 줍기 효율 0.7,
      전투 4인 3.5 / 4.4 / 10 + 뒤처리 10, 함정 5, 종착점 보스 15 / 30 / 60, 위층으로 걸어 올라가기 20 / 층,
      종착점 귀환 10, 짧은 휴식 30(1번), 여유 45. 악마의 항문은 물건 수도 절반. 실력의 시간 배수를 방과 전투에 곱한다.
  B2  급하게 지나가는 길: 방의 35%, 무리의 50%, 함정의 50%만 거친다. 정리 비율 x(0~1)는 세 층에 같게 두고,
      숨 안에 들어오는 가장 큰 x와 가장 값이 큰 목표(종착점 / 3층 / 2층)를 고른다.
  B3  사망: 층마다 전멸 확률 W와 1인 사망 확률 D (평균 실력 4인, 그 티어 권장 최저 레벨). 난이도 분석 15.2의 목표 곡선.
      품삯 굴 W 1.5/2/3%(+종착점 3%), D 0.5/1/1%(+1%). 송장 창고 W 4/5/6%(+7%), D 1/1.5/1.5%(+1.5%).
      악마의 항문 W 6/8/10%, D 1.5/2/3% (보스는 B4). 노출 = 0.5 + 0.5x. 숨 판단 실수도 W에 들어 있다.
      배수: 실력, 레벨(권장 최저보다 낮으면 레벨마다 x1.5, 권장 안에서 레벨마다 x0.85, 넘으면 x0.7, 최소 x0.15), 인원(B16).
  B4  아우렌 왕 승리 확률: 레벨 7/8/9/10 = 10/20/30/45% x 실력 배수 x 인원 배수, 최대 90%. 지면 전멸.
  B5  가져오는 전리품 = 방 가치 x x x 줍기(실력) x 운반(1인 0.85, 2인 0.95, 3~4인 1.0) x 인원 계수(설계값) x U(0.8, 1.2).
      종착점 가치는 종착점을 클리어해야 얻는다.
  B6  희귀도별 가치 몫(드묾/희귀): 1티어 25/5%, 2티어 45/15%, 3티어 30/55%. 파티 최고 수동 감정 값은 로그의 값.
      던전에서 감정해 보는 몫은 실력 배수. 감정 판정 = d20 + 로그 감정 보너스.
  B7  깨지기 쉬운 물건 몫: 1/2/3티어 10/15/25%. 그중 잃는 값은 실력 배수(40 / 25 / 10%).
  B8  흥정: 설득 +2(CHA 14). 숙련 파티는 긴 휴식 [바꾸기]로 설득 숙련을 더한다. 2인 이상이면 돕기(이점), 약한 파티는 돕지 않는다.
      서기(일반인) 통찰 +0. 동점은 실패.
  B9  죽은 사람의 가방(파티 가방의 1/산 사람 몫)은 동료가 30%를 주워 온다. 전멸하면 다 잃는다.
  B10 템플릿 의뢰 2개, 각각 실력 확률로 완료, 순수익 U(1, 5)gp x 굴 배율, 50 XP. 종착점 의뢰는 50% 확률, 보수는 인상 전 기본 입장료 x 4(문서) 또는 x 인원(제안).
  B11 고정 이야기: 2, 4, 6번째 원정 뒤 각 150 XP와 15gp.
  B12 전략: 레벨 조건을 채우고 금고가 허가증 + 그 굴의 파티 입장료 이상이면 허가증을 사고 바로 그 굴에 간다
      (민감도: 입장료 2배가 남을 때만 산다).
      그 밖에는 금고가 파티 입장료의 2배 이상인 가장 높은 굴에 간다(없으면 낼 수 있는 가장 높은 굴).
      절반 이상 죽으면 더 내려가지 않는다.
      왕 도전: 악마의 항문에서 레벨이 실력별 기준(약함 10, 보통 9, 숙련 9) 이상이거나, 레벨 8 이상인데 이번 입장료를
      내고 나면 다음 입장료를 낼 수 없을 때. 왕에게 갈 때는 급하게 지나간다(x = 0).
  B13 원정 한 번 = U(15, 20)분.
  B14 범죄 없음. 감옥은 민감도에서만 원정마다 고정 확률로 넣는다.
  B15 원정 60번에서 끊는다(실제로 닿지 않음).
  B16 인원 보정 방식별 배수 (1/2/3/4인). 문서 방식: 사망 2.5/1.4/1.1/1.0, 전투 시간 2.0/1.4/1.15/1.0, 왕 승리 0.4/0.75/0.9/1.0.
      난이도 분석 제안(Q9 A): 사망 1.25/1.15/1.05/1.0, 전투 시간 0.8/0.9/0.95/1.0, 왕 승리 0.9/0.95/1.0/1.0.
  B17 관전 시간: 1인 사망(동료는 살아 있음)마다 남은 숨. 12분 굴 1/2/3층 9/6/3분, 악마의 항문 4.5/3/1.5분.
  B18 실력 프로필 (약함 / 보통 / 숙련): 시간 x1.3/1.0/0.8, 사망 x1.6/1.0/0.55, 줍기 0.75/0.85/0.95, 무리 처치 0.70/0.85/0.95,
      던전 감정 0.2/0.4/0.7, 의뢰 완료 0.4/0.5/0.6, 왕 승리 x0.5/1.0/1.4, 단지를 부순 승리 15/30/50%.
"""
import argparse
import bisect
import math
import random
import statistics
import sys
from functools import lru_cache

# ---------------------------------------------------------------- 문서 값
DOC_XP = (0, 300, 800, 1500, 5000, 9000, 14000, 30000, 50000, 70000)       # D4
# 제안: 레벨 하나 = 그 티어에서 보통 4인 원정 한 번의 XP (0장 표에서 맞춤)
FIT_XP = (0, 600, 1500, 2300, 8000, 15000, 22000, 28000, 34000, 40000)
BAND = {1: (1, 3), 2: (4, 6), 3: (7, 10)}                                  # D5
PERMIT_LV = {2: 4, 3: 7}
NAME = {1: "품삯 굴", 2: "송장 창고", 3: "악마의 항문"}
BREATH = {1: 720, 2: 720, 3: 360}                                          # D6
ROOMS = {1: (8, 10, 12), 2: (8, 10, 12), 3: (4, 5, 6)}                     # D7
GROUPS_PER_FLOOR, GROUP_MULT = (3, 4, 5), {1: 1.0, 2: 1.25, 3: 1.0}
TRAPS, TRAP_MULT = (2, 3, 4), {1: 1.0, 2: 1.0, 3: 1.5}
ITEMS = (40, 35, 30)
ROOM_VALUE, TERM_VALUE = (20, 35, 45), 45                                  # D8: 3층 90 = 방 45 + 종착점 45
LODGING = 0.5                                                              # D10
MILESTONE, QUEST_XP, STORY_XP = {1: 100, 2: 2000, 3: 10000}, 50, 150       # D13
DOC_COEF = {1: 0.5, 2: 0.7, 3: 0.85, 4: 1.0}                               # D18
Q9_COEF = {1: 0.25, 2: 0.5, 3: 0.75, 4: 1.0}                               # 난이도 분석 9.2

# 무리: (나오는 층, [(마리당 XP, 4인 기준 마리 수, 인원 보정 여부)], 가중치)  (D16, 이전 모델 표)
S, U = True, False
GROUPS = {
    1: [((1, 2), [(25, 3, S)], 1), ((1, 2, 3), [(25, 2, S), (50, 1, S)], 1), ((2, 3), [(25, 2, S), (50, 2, S)], 1),
        ((1, 2, 3), [(25, 3, S)], 1), ((1, 2, 3), [(25, 1, S), (25, 2, S)], 1), ((1, 2), [(50, 2, S)], 1),
        ((2, 3), [(50, 4, S)], 1), ((3,), [(200, 2, S)], 1), ((3,), [(450, 1, U)], 1), ((3,), [(450, 1, U)], 1)],
    2: [((1, 2), [(200, 2, S)], 1), ((1,), [(50, 3, S)], 1), ((1, 2), [(100, 1, S)], .5), ((1, 2), [(100, 2, S)], .5),
        ((1, 2, 3), [(450, 1, S), (200, 2, S)], 1), ((1, 2, 3), [(700, 1, S), (50, 3, S)], 1), ((2, 3), [(700, 2, S)], 1),
        ((2, 3), [(450, 1, S), (50, 2, S)], 1), ((2, 3), [(450, 1, U)], 1), ((2, 3), [(200, 3, S)], 1),  # 스펙터 무리
        ((2, 3), [(1100, 1, U)], 1), ((3,), [(1800, 1, U)], 1), ((3,), [(1800, 1, S)], .5), ((3,), [(1800, 2, S)], .5)],
    3: [((1, 2, 3), [(1100, 2, S)], 1), ((1, 2, 3), [(1800, 2, S)], 1), ((1, 2, 3), [(2900, 2, S)], 1),
        ((1, 2), [(5000, 1, U)], 1), ((2, 3), [(5900, 1, U)], 1), ((2, 3), [(5900, 1, U)], 1)],
}
EXTRAS = {  # 무리 뽑기 밖에서 층에 고정으로 있는 것 (종착점 제외)
    1: {1: [], 2: [(450, .5, U)], 3: [(450, 1.5, U)]},                       # 미믹
    2: {1: [(700, 3, U)], 2: [(700, 3, U)], 3: [(700, 3, U)]},               # 납골 회랑의 관
    3: {1: [], 2: [], 3: [(13000, 1, U)]},                                    # 퍼플 웜
}
TERMINAL = {1: [(200, 1, U), (50, 2, S), (25, 2, S)],                         # 고블린 두목 방
            2: [(1800, 1, U), (700, 2, S), (700, 2, S)],                      # 왕실 납골당
            3: [(13000, 1, U), (2900, 2, S)]}                                 # 아우렌 왕의 무덤

# ---------------------------------------------------------------- 지어낸 가정
ROOM_S, LOOT_S, LOOT_PAR, FIGHT_OH, TRAP_S = 9.0, 1.0, 0.7, 10.0, 5.0       # B1
FIGHT_S, BOSS_S = {1: 3.5, 2: 4.4, 3: 10.0}, {1: 15.0, 2: 30.0, 3: 60.0}
RETURN_S, RECALL_S, SHORT_REST, MARGIN = 20.0, 10.0, 30.0, 45.0
RUSH_ROOMS, RUSH_FIGHTS = 0.35, 0.5                                         # B2
W0 = {1: (.015, .02, .03, .03), 2: (.04, .05, .06, .07), 3: (.06, .08, .10, 0)}   # B3 (층1, 층2, 층3 방, 종착점)
D0 = {1: (.005, .01, .01, .01), 2: (.01, .015, .015, .015), 3: (.015, .02, .03, 0)}
BOSS_WIN = {7: .10, 8: .20, 9: .30, 10: .45}                                # B4
CARRY = {1: 0.85, 2: 0.95, 3: 1.0, 4: 1.0}                                  # B5
RARITY = {1: (.25, .05), 2: (.45, .15), 3: (.30, .55)}                      # B6
FRAGILE = {1: .10, 2: .15, 3: .25}                                          # B7
BAG_RECOVER = 0.3                                                          # B9
BUY_BUFFER, CUSHION = 1.0, 2.0                                              # B12
BOSS_LV = {"weak": 10, "average": 9, "skilled": 9}
MIN_PER_EXP, MAX_EXP = (15, 20), 60                                         # B13, B15
SIZE_RISK = {"doc": {1: 2.5, 2: 1.4, 3: 1.1, 4: 1.0}, "q9": {1: 1.25, 2: 1.15, 3: 1.05, 4: 1.0}}  # B16
SIZE_FIGHT = {"doc": {1: 2.0, 2: 1.4, 3: 1.15, 4: 1.0}, "q9": {1: 0.8, 2: 0.9, 3: 0.95, 4: 1.0}}
SIZE_BOSS = {"doc": {1: .4, 2: .75, 3: .9, 4: 1.0}, "q9": {1: .9, 2: .95, 3: 1.0, 4: 1.0}}
SPECT_LEFT = {1: (9, 6, 3), 2: (9, 6, 3), 3: (4.5, 3, 1.5)}                  # B17
SKILL = {                                                                  # B18
    "weak": dict(time=1.3, risk=1.6, pick=.75, kill=.70, appr=.2, quest=.4, boss=.5, jar=.15, frag=.40, prof=False, help=False),
    "average": dict(time=1.0, risk=1.0, pick=.85, kill=.85, appr=.4, quest=.5, boss=1.0, jar=.30, frag=.25, prof=False, help=True),
    "skilled": dict(time=0.8, risk=.55, pick=.95, kill=.95, appr=.7, quest=.6, boss=1.4, jar=.50, frag=.10, prof=True, help=True),
}
SKILLS = tuple(SKILL)
SKILL_KO = {"weak": "약함", "average": "보통", "skilled": "숙련"}
SKILL_WEIGHT = {"weak": .25, "average": .5, "skilled": .25}                 # "전체" 비율을 낼 때의 가중치

# ---------------------------------------------------------------- 설계값 (문서 현재값과 제안)
DOC = dict(fee=(5, 50, 300), mult=(1, 10, 60), rate=1.15, scope="global", start=15, start_min=0,
           permit=lambda n: (500, 5000), fine=("level", 25), disc=1.0, debt=False, loot={1: 1, 2: 1, 3: 1, 4: 1},
           xp="div_n", scaling="doc", table=DOC_XP, tq="four", buy=BUY_BUFFER, death=1.0, time=1.0, boss=1.0, jail=0.0, revive=0.0)
PROPOSAL = dict(DOC, scope="tunnel", start=20, permit=lambda n: (25 * n, 250 * n), fine=("fee", 1.0),
                loot={1: .3, 2: .55, 3: .8, 4: 1.0}, xp="base4", scaling="q9", mult=(1, 10, 80), rate=1.30,
                table=FIT_XP, tq="party")


def prof(level):
    return 2 if level <= 4 else 3 if level <= 8 else 4


def fee_of(base, k, rate):
    return math.ceil(base * 100 * rate ** k - 1e-6) / 100


def level_for(xp, table):
    return min(10, bisect.bisect_right(table, xp))


def group_xp(members, n, scaling):
    """무리 하나의 XP 합. doc: 종류별 반올림 최소 1. q9: 기대값, 무리 전체 최소 1마리."""
    if scaling == "doc":
        return sum(xp * (max(1, math.floor(c * DOC_COEF[n] + 0.5)) if s else c) for xp, c, s in members)
    sc = [(xp, c) for xp, c, s in members if s]
    part = sum(xp * c * Q9_COEF[n] for xp, c in sc)
    if sc:
        part = max(part, min(xp for xp, _ in sc))
    return part + sum(xp * c for xp, c, s in members if not s)


@lru_cache(maxsize=None)
def floor_xp(T, f, n, scaling):
    """그 층의 무리와 고정 몬스터를 모두 처치했을 때 원정 전체가 얻는 전투 XP (나누기 전, 종착점 제외)."""
    elig = [(m, w) for floors, m, w in GROUPS[T] if f in floors]
    mean = sum(w * group_xp(m, n, scaling) for m, w in elig) / sum(w for _, w in elig)
    return mean * GROUPS_PER_FLOOR[f - 1] * GROUP_MULT[T] + group_xp(EXTRAS[T][f], n, scaling)


def xp_share(T, f, n, cfg):
    """1인 몫(= 파티 XP에 더하는 양). f=0은 종착점."""
    raw = (lambda nn: group_xp(TERMINAL[T], nn, cfg["scaling"])) if f == 0 else (lambda nn: floor_xp(T, f, nn, cfg["scaling"]))
    return raw(4) / 4 if cfg["xp"] == "base4" else raw(n) / n


@lru_cache(maxsize=None)
def floor_time(T, f, n, tm, scaling):
    """(급하게 지나가는 시간, 다 정리하는 시간), 초."""
    rooms, items = ROOMS[T][f - 1], ITEMS[f - 1] * (0.5 if T == 3 else 1.0)
    groups, traps = GROUPS_PER_FLOOR[f - 1] * GROUP_MULT[T], TRAPS[f - 1] * TRAP_MULT[T]
    fight = FIGHT_S[T] * SIZE_FIGHT[scaling][n] * tm + FIGHT_OH
    full = rooms * ROOM_S * tm + items * LOOT_S / (1 + LOOT_PAR * (n - 1)) + groups * fight + traps * TRAP_S
    rush = rooms * ROOM_S * tm * RUSH_ROOMS + groups * fight * RUSH_FIGHTS + traps * TRAP_S * RUSH_ROOMS
    return rush, full


@lru_cache(maxsize=None)
def plan(T, n, tm, scaling, boss=False):
    """(가장 깊은 층, 정리 비율 x, 종착점 도전 여부). 왕 도전이 숨 안에 안 되면 None."""
    times = [floor_time(T, f, n, tm, scaling) for f in (1, 2, 3)]
    rush, full = [t[0] for t in times], [t[1] for t in times]
    budget = BREATH[T] - SHORT_REST
    boss_t = BOSS_S[T] * tm * SIZE_FIGHT[scaling][n] + FIGHT_OH
    if boss:  # 왕에게 곧장: 이기면 런이 끝나고, 지면 모두 죽으므로 돌아올 시간이 필요 없다
        return (3, 0.0, True) if sum(rush) + boss_t <= budget else None
    best = None
    for F, term in ((3, T < 3), (3, False), (2, False), (1, False)):
        base = sum(rush[:F]) + (boss_t + RECALL_S if term else RETURN_S * F) + MARGIN
        if base > budget:
            continue
        x = min(1.0, (budget - base) / (sum(full[:F]) - sum(rush[:F])))
        val = sum(ROOM_VALUE[:F]) * x + (TERM_VALUE if term else 0)
        if best is None or val > best[0] + 1e-9:
            best = (val, F, x, term)
    return best[1:] if best else (1, 0.0, False)


def risk_mult(T, level, n, sk, cfg):
    lo, hi = BAND[T]
    if level < lo:
        lv = 1.5 ** (lo - level)
    else:
        lv = max(0.15, 0.85 ** (min(level, hi) - lo) * 0.7 ** max(0, level - hi))
    return SKILL[sk]["risk"] * cfg["death"] * lv * SIZE_RISK[cfg["scaling"]][n]


def boss_p(level, n, sk, cfg):
    return min(0.9, BOSS_WIN.get(level, 0) * SKILL[sk]["boss"] * SIZE_BOSS[cfg["scaling"]][n] * cfg["boss"])


def appraisal(T, level, sk):
    bonus = 1 + prof(level) * (2 if level >= 6 else 1)   # 로그: INT +1, 감정 숙련, 6레벨 특기 (D17)

    def sold(dc):
        if 10 + bonus >= dc:
            return 1.0
        q = SKILL[sk]["appr"] * min(0.95, max(0.0, (21 - dc + bonus) / 20))
        return q + (1 - q) * 0.5
    unc, rare = RARITY[T]
    return 1 - unc - rare + unc * sold(15) + rare * sold(20)


def haggle(rng, sk, n, level):
    s = SKILL[sk]
    d = rng.randint(1, 20)
    if n >= 2 and s["help"]:
        d = max(d, rng.randint(1, 20))
    if d == 20:
        return 1.5
    if d == 1:
        return 0.9
    return 1.2 if d + 2 + (prof(level) if s["prof"] else 0) > rng.randint(1, 20) else 1.0


def fine_each(cfg, fee_pp, level):
    kind, k = cfg["fine"]
    return (k * fee_pp if kind == "fee" else k * level) * cfg["disc"]


def expedition(rng, T, n, sk, level, cfg, boss):
    s = SKILL[sk]
    tm = s["time"] * cfg["time"]
    F, x, term = plan(T, n, tm, cfg["scaling"], True) if boss else plan(T, n, tm, cfg["scaling"])
    g = 0.5 + 0.5 * x
    rm = risk_mult(T, level, n, sk, cfg)
    unit = cfg["mult"][T - 1] * cfg["loot"][n] * CARRY[n] * s["pick"]
    e = dict(alive=n, deaths=0, bag=0.0, xp=0.0, cleared=False, win=False, spect=0.0, reached=0)
    revive = n >= 2 and rng.random() < cfg["revive"]

    def hazard(w, d, left):
        if rng.random() < min(0.95, w):
            e["deaths"] += e["alive"]
            e["alive"], e["bag"] = 0, 0.0
            return
        died = sum(rng.random() < min(0.9, d) for _ in range(e["alive"]))
        nonlocal revive
        if died and died < e["alive"] and revive:
            died, revive = died - 1, False
        if not died:
            return
        if died >= e["alive"]:
            e["bag"] = 0.0
        else:
            e["bag"] -= e["bag"] / e["alive"] * died * (1 - BAG_RECOVER)
            e["spect"] += died * left
        e["deaths"] += died
        e["alive"] -= died

    for f in range(1, F + 1):
        e["bag"] += ROOM_VALUE[f - 1] * x * unit * rng.uniform(0.8, 1.2)
        e["xp"] += xp_share(T, f, n, cfg) * g * s["kill"]
        hazard(W0[T][f - 1] * rm * g, D0[T][f - 1] * rm * g, SPECT_LEFT[T][f - 1])
        if not e["alive"]:
            return e
        e["reached"] = f
        if n >= 2 and (n - e["alive"]) * 2 >= n:
            return e  # 절반 이상 죽으면 돌아간다
    if term and T < 3:
        hazard(W0[T][3] * rm, D0[T][3] * rm, 1.0)
        if e["alive"]:
            e["bag"] += TERM_VALUE * unit * rng.uniform(0.8, 1.2)
            e["xp"] += xp_share(T, 0, n, cfg) * s["kill"] + MILESTONE[T]
            e["cleared"] = True
    elif term:  # 아우렌 왕
        if rng.random() < boss_p(level, n, sk, cfg):
            e["win"] = True
        else:
            e["deaths"] += e["alive"]
            e["alive"], e["bag"] = 0, 0.0
    return e


def run(rng, n, sk, cfg):
    s = SKILL[sk]
    vault, xp, level, done, owe = float(max(cfg["start"] * n, cfg["start_min"])), 0.0, 1, 0, 0.0
    bought = {1: 0}
    r = dict(levels=[], max_tier=1, boss=0, end="cap", deaths=0, wipes=0, spect=0.0, t2=None, t3=None, peak=vault)
    minutes = 0.0

    def fee(t, k):
        return fee_of(cfg["fee"][t - 1], k - bought[t] if cfg["scope"] == "tunnel" else k, cfg["rate"])
    while done < MAX_EXP:
        new = None
        for t in (2, 3):  # 허가증
            if t not in bought and level >= PERMIT_LV[t]:
                price = cfg["permit"](n)[t - 2]
                first = cfg["fee"][t - 1] if cfg["scope"] == "tunnel" else fee(1, done) * cfg["fee"][t - 1] / cfg["fee"][0]
                if vault >= price + n * first * cfg["buy"]:
                    vault -= price
                    bought[t], new = done, t
                    r[f"t{t}"] = done + 1
        fees = {t: fee(t, done) for t in bought}
        ok = [t for t in sorted(bought, reverse=True) if vault >= n * fees[t]]
        if not ok:
            r["end"] = "bust"
            break
        if rng.random() < cfg["jail"]:
            r["end"] = "jail"
            break
        T = new if new in ok else next((t for t in ok if vault >= n * fees[t] * CUSHION), ok[0])
        vault -= n * fees[T]
        boss = False
        if T == 3 and plan(3, n, s["time"] * cfg["time"], cfg["scaling"], True):
            desperate = vault < n * fee(3, done + 1)
            boss = level >= BOSS_LV[sk] or (level >= 8 and desperate)
        r["levels"].append(level)
        r["max_tier"] = max(r["max_tier"], T)
        r["boss"] += boss
        e = expedition(rng, T, n, sk, level, cfg, boss)
        minutes += rng.uniform(*MIN_PER_EXP)
        done += 1
        if e["win"]:
            r["end"] = "true" if rng.random() < s["jar"] else "win"
            break
        r["deaths"] += e["deaths"]
        r["wipes"] += e["alive"] == 0
        r["spect"] += e["spect"]
        xp += e["xp"]
        gold = e["bag"] * appraisal(T, level, sk) * (1 - FRAGILE[T] * s["frag"]) * (haggle(rng, sk, n, level) if e["bag"] else 1)
        if e["alive"]:
            for _ in range(2):
                if rng.random() < s["quest"]:
                    gold += rng.uniform(1, 5) * cfg["mult"][T - 1]
                    xp += QUEST_XP
            if e["cleared"] and rng.random() < 0.5:
                gold += (4 if cfg["tq"] == "four" else n) * cfg["fee"][T - 1]
                xp += QUEST_XP
        if done in (2, 4, 6):
            xp += STORY_XP
            gold += 15
        vault += gold
        fines = e["deaths"] * fine_each(cfg, fees[T], level)
        if cfg["debt"]:  # 외상: 이번 벌금은 다음 정산에서 먼저 뺀다
            pay = min(vault, owe)
            vault, owe = vault - pay, owe - pay + fines
        else:
            vault -= fines
        if vault >= LODGING * n:
            vault -= LODGING * n
            level = level_for(xp, cfg["table"])
        r["peak"] = max(r["peak"], vault)
    r.update(exps=done, hours=minutes / 60, level=level, xp=xp, early=r["end"] in ("bust", "jail") and done <= 3)
    return r


# ---------------------------------------------------------------- 집계와 출력
def sim(runs, seed, n, sk, cfg):
    rng = random.Random(f"{seed}-{n}-{sk}")
    return [run(rng, n, sk, cfg) for _ in range(runs)]


def q(vals, p):
    vals = sorted(vals)
    return vals[min(len(vals) - 1, int(p * len(vals)))] if vals else None


def med(vals):
    return statistics.median(vals) if vals else None


def fmt(x, d=0):
    return "-" if x is None else f"{x:.{d}f}"


def pct(rs, f):
    return 100 * sum(1 for r in rs if f(r)) / len(rs)


def won(r):
    return r["end"] in ("win", "true")


def lost(r):
    return r["end"] in ("bust", "jail")


def table(header, rows):
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join("---" for _ in header) + "|")
    for row in rows:
        print("| " + " | ".join(str(c) for c in row) + " |")
    print()


def grid(runs, seed, cfg):
    return {(sk, n): sim(runs, seed, n, sk, cfg) for sk in SKILLS for n in (1, 2, 3, 4)}


def overall_win(g):
    return sum(SKILL_WEIGHT[sk] * pct(g[sk, n], won) / 4 for sk in SKILLS for n in (1, 2, 3, 4))


def brief(rs):
    ex = [r["exps"] for r in rs]
    return f"{fmt(med(ex))} / {pct(rs, won):.0f}% / {pct(rs, lambda r: lost(r) and r['exps'] <= 5):.0f}%"


def selftest():
    assert fee_of(5, 1, 1.15) == 5.75 and round(fee_of(5, 9, 1.15), 1) == 17.6      # 10 5장 예시
    assert level_for(299, DOC_XP) == 1 and level_for(300, DOC_XP) == 2 and level_for(70000, DOC_XP) == 10
    assert level_for(10 ** 9, DOC_XP) == 10
    assert group_xp([(25, 3, S)], 1, "doc") == 50 and group_xp([(450, 1, U)], 1, "q9") == 450
    F, x, term = plan(1, 4, 1.0, "q9")
    assert F == 3 and term and x > 0.9, (F, x, term)                                  # 4인 품삯 굴은 다 턴다
    assert plan(3, 4, 1.0, "q9", True)                                               # 보통 4인은 왕까지 닿는다
    assert 0.5 < appraisal(3, 7, "average") < 1.0 and appraisal(1, 9, "skilled") > 0.97
    rs = sim(30, 0, 4, "average", PROPOSAL)
    assert all(r["exps"] >= 1 and r["end"] in ("bust", "win", "true", "cap") for r in rs)


def report_cell(rs):
    ex = [r["exps"] for r in rs]
    hr = [r["hours"] for r in rs]
    lose_ex = [r["exps"] for r in rs if lost(r)]
    return [fmt(med(ex)), f"{q(ex, .1)}-{q(ex, .9)}", f"{med(hr):.1f}", fmt(med(lose_ex)), fmt(med([r["level"] for r in rs])),
            f"{pct(rs, lambda r: r['max_tier'] >= 2):.0f}%", f"{pct(rs, lambda r: r['max_tier'] >= 3):.0f}%",
            f"{pct(rs, lambda r: r['boss'] > 0):.0f}%", f"{pct(rs, won):.0f}%", f"{pct(rs, lambda r: r['end'] == 'true'):.0f}%",
            f"{pct(rs, lambda r: r['early']):.0f}%", f"{pct(rs, lambda r: lost(r) and r['exps'] <= 5):.0f}%",
            f"{statistics.mean(r['deaths'] for r in rs):.1f}"]


CELL_HEAD = ["원정 수 중앙값", "P10-P90", "시간(h)", "게임 오버 런의 원정 수", "최종 레벨", "2티어", "3티어", "왕 도전",
             "승리", "진 엔딩", "3번 안 게임 오버", "5번 안 게임 오버", "평균 사망"]
LEVEL_AT = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # -I는 PYTHONIOENCODING을 무시하고, Windows 콘솔 기본은 cp949다
    selftest()
    N, N2 = a.runs, max(300, a.runs // 3)
    P = PROPOSAL
    print(f"# 경제 시뮬레이션 v2 결과 (runs={N}, 비교 runs={N2}, seed={a.seed})\n")

    print("## 0. 원정 한 번의 모양 (제안 인원 보정, 왕 도전 아님)\n")
    print("정리 비율 x와 목표는 숨 안에 들어오는 가장 값이 큰 계획이다(B1, B2). XP는 1인 몫, 금액은 4인 기준 층 가치(배율 x1) 단위.\n")
    rows = []
    for T in (1, 2, 3):
        for n in (1, 4):
            for sk in SKILLS:
                tm = SKILL[sk]["time"]
                F, x, term = plan(T, n, tm, "q9")
                full = sum(floor_time(T, f, n, tm, "q9")[1] for f in (1, 2, 3))
                g = 0.5 + 0.5 * x
                xp = sum(xp_share(T, f, n, P) for f in range(1, F + 1)) * g * SKILL[sk]["kill"]
                if term:
                    xp += xp_share(T, 0, n, P) * SKILL[sk]["kill"] + MILESTONE[T]
                val = sum(ROOM_VALUE[:F]) * x + (TERM_VALUE if term else 0)
                bt = plan(T, n, tm, "q9", True) if T == 3 else None
                rows.append([NAME[T], n, SKILL_KO[sk], f"{full:.0f} / {BREATH[T] - SHORT_REST}", F,
                             "예" if term else "아니오", f"{x:.2f}", f"{val:.0f} / 145", f"{xp:,.0f}",
                             ("가능" if bt else "불가") if T == 3 else "-"])
    table(["굴", "인원", "실력", "다 털기 시간 / 숨(초)", "목표 층", "종착점", "x", "가져갈 수 있는 가치", "전투+종착점 XP", "왕까지 급행"], rows)

    print("## 0b. 원정 한 번의 돈 (제안 패키지, 보통 실력, 그 티어 권장 최저 레벨, 아무도 안 죽을 때)\n")
    hrng = random.Random(a.seed)
    rows = []
    for T in (1, 2, 3):
        lv = BAND[T][0]
        for n in (1, 2, 4):
            F, x, term = plan(T, n, 1.0, "q9")
            hag = statistics.mean(haggle(hrng, "average", n, lv) for _ in range(4000))
            sale = ((sum(ROOM_VALUE[:F]) * x + (TERM_VALUE if term else 0)) * P["mult"][T - 1] * P["loot"][n] * CARRY[n]
                    * SKILL["average"]["pick"] * appraisal(T, lv, "average") * (1 - FRAGILE[T] * SKILL["average"]["frag"]) * hag)
            party_fee = n * P["fee"][T - 1]
            rows.append([NAME[T], n, f"{party_fee:,.0f}", f"{sale:,.0f}", f"{sale / party_fee:.1f}",
                         f"{appraisal(T, lv, 'average'):.2f}", f"{hag:.2f}",
                         f"{math.log(sale / party_fee) / math.log(P['rate']):.1f}"])
    table(["굴", "인원", "첫 파티 입장료", "기대 판매액", "배수", "감정 배수", "흥정 배수", "본전까지 원정 수(인상만)"], rows)

    print("## 1. 제안 패키지 결과\n")
    base = grid(N, a.seed, P)
    rows = []
    for sk in SKILLS:
        for n in (1, 2, 3, 4):
            rows.append([SKILL_KO[sk], n] + report_cell(base[sk, n]))
    table(["실력", "인원"] + CELL_HEAD, rows)
    print(f"전체 승리율 (실력 가중치 약함 25%, 보통 50%, 숙련 25%, 인원 같은 비중): {overall_win(base):.1f}%\n")

    print("## 2. 원정 차수별 레벨 (제안 패키지, 중앙값, 괄호는 그 원정을 시작한 런 비율)\n")
    rows = []
    for sk in SKILLS:
        for n in (1, 4):
            rs = base[sk, n]
            row = [SKILL_KO[sk], n]
            for k in LEVEL_AT:
                lv = [r["levels"][k - 1] for r in rs if len(r["levels"]) >= k]
                row.append(f"{fmt(med(lv))} ({100 * len(lv) / len(rs):.0f}%)" if lv else "-")
            rows.append(row)
    table(["실력", "인원"] + [f"{k}번째" for k in LEVEL_AT], rows)

    print("## 3. 허가증과 관전 (제안 패키지)\n")
    rows = []
    for sk in SKILLS:
        for n in (1, 2, 4):
            rs = base[sk, n]
            t2 = [r["t2"] for r in rs if r["t2"]]
            t3 = [r["t3"] for r in rs if r["t3"]]
            exps = sum(r["exps"] for r in rs)
            rows.append([SKILL_KO[sk], n, f"{fmt(med(t2))} ({100 * len(t2) / len(rs):.0f}%)",
                         f"{fmt(med(t3))} ({100 * len(t3) / len(rs):.0f}%)", fmt(med([r['peak'] for r in rs])),
                         f"{sum(r['spect'] for r in rs) / exps / n:.2f}", f"{sum(r['wipes'] for r in rs) / exps * 100:.0f}%"])
    table(["실력", "인원", "2급 구입 원정 (런 비율)", "1급 구입 원정 (런 비율)", "최고 금고 중앙값(gp)",
           "1인 원정당 관전(분)", "원정당 전멸"], rows)

    def variants(title, items, cols=(("average", 1), ("average", 2), ("average", 4), ("weak", 4), ("skilled", 1), ("skilled", 4))):
        print(f"## {title}\n")
        print("칸 = 원정 수 중앙값 / 승리율 / 5번 안 게임 오버. 맨 끝 열은 12칸 가중 전체 승리율.\n")
        rows = []
        for label, cfg in items:
            g = grid(N2, a.seed, cfg)
            rows.append([label] + [brief(g[c]) for c in cols] + [f"{overall_win(g):.1f}%"])
        table(["설정"] + [f"{SKILL_KO[sk]} {n}인" for sk, n in cols] + ["전체 승리"], rows)

    def V(**kw):
        return dict(P, **kw)

    variants("4. 문서 현재값과 하나씩 빼 보기", [
        ("문서 현재값 (15% 전체 인상, 15gp, 허가증 500/5,000, 벌금 25gp x 레벨, XP / 인원, 마리 수 보정만)", DOC),
        ("제안 패키지", P),
        ("제안 - 인상 15%", V(rate=1.15)),
        ("제안 - 인상 25%", V(rate=1.25)),
        ("제안 - 전체 인상(굴별 아님)", V(scope="global")),
        ("제안 - 시작 금고 15gp/인", V(start=15)),
        ("제안 - 시작 금고 max(15gp x 인원, 40gp) (이전 R6)", V(start=15, start_min=40)),
        ("제안 - XP 표 문서값", V(table=DOC_XP)),
        ("제안 - 악마의 항문 배율 60 (문서)", V(mult=(1, 10, 60))),
        ("제안 - 종착점 의뢰 보수 4인 입장료 합 (문서)", V(tq="four")),
        ("제안 - 허가증 500 / 5,000gp 고정", V(permit=lambda n: (500, 5000))),
        ("제안 - 벌금 25gp x 레벨", V(fine=("level", 25))),
        ("제안 - 층 가치 인원 계수 없음 (모두 1.0)", V(loot={1: 1, 2: 1, 3: 1, 4: 1})),
        ("제안 - XP / 인원 (Q9 마리 수 보정과 함께)", V(xp="div_n")),
        ("제안 - 인원 보정을 문서 방식(마리 수만)으로", V(scaling="doc")),
    ])
    variants("5. Q6 인상 방식과 인상률", [
        (f"{scope} {round((rate - 1) * 100)}%", V(scope=scope, rate=rate))
        for scope, rate in (("tunnel", 1.15), ("tunnel", 1.20), ("tunnel", 1.25), ("tunnel", 1.30),
                            ("global", 1.15), ("global", 1.30))])
    variants("6. Q5 허가증 값", [
        ("2급 25 x 인원, 1급 250 x 인원 (제안)", P),
        ("2급 100, 1급 1,000 고정", V(permit=lambda n: (100, 1000))),
        ("2급 40 x 인원, 1급 400 x 인원", V(permit=lambda n: (40 * n, 400 * n))),
        ("2급 15 x 인원, 1급 150 x 인원", V(permit=lambda n: (15 * n, 150 * n))),
        ("허가증 없음 (레벨 조건만)", V(permit=lambda n: (0, 0))),
    ])
    variants("7. 부활 벌금과 Q12 현장 부활", [
        ("벌금 = 그 굴 1인 입장료 x 1 (제안)", P),
        ("벌금 = 1인 입장료 x 0.5", V(fine=("fee", 0.5))),
        ("벌금 = 1인 입장료 x 2", V(fine=("fee", 2.0))),
        ("벌금 = 10gp x 레벨", V(fine=("level", 10))),
        ("벌금 0", V(fine=("fee", 0.0))),
        ("제안 + 외상 (벌금은 다음 정산에서 먼저 뺀다)", V(debt=True)),
        ("제안 + 장례 할인 30% (늘 켬)", V(disc=0.7)),
        ("제안 + 원정마다 1명 현장 부활 (확률 60%)", V(revive=0.6)),
        ("제안 + 원정마다 1명 현장 부활 (확률 100%)", V(revive=1.0)),
    ])
    variants("8. Q9 인원별 층 가치 계수", [
        ("1인 0.3, 2인 0.55, 3인 0.8 (제안)", P),
        ("n / 4 (0.25, 0.5, 0.75)", V(loot={1: .25, 2: .5, 3: .75, 4: 1})),
        ("0.5, 0.7, 0.85 (이전 R4)", V(loot={1: .5, 2: .7, 3: .85, 4: 1})),
        ("모두 1.0", V(loot={1: 1, 2: 1, 3: 1, 4: 1})),
    ], cols=(("average", 1), ("average", 2), ("average", 3), ("average", 4), ("skilled", 1), ("skilled", 4)))
    variants("9. 가장 불확실한 가정의 민감도 (제안 패키지)", [
        ("기준", P),
        ("사망 x0.7", V(death=0.7)), ("사망 x1.4", V(death=1.4)),
        ("시간 x0.8 (방과 전투가 빠름)", V(time=0.8)), ("시간 x1.25", V(time=1.25)),
        ("왕 승리 x0.7", V(boss=0.7)), ("왕 승리 x1.3", V(boss=1.3)),
        ("감옥 원정마다 1%", V(jail=0.01)),
        ("허가증을 사고도 파티 입장료 2배가 남을 때만 산다 (B12)", V(buy=2.0)),
    ])

    print("## 10. 1인 XP 비율 (3층까지 다 처치, 종착점 제외, 4인 1인 몫 = 1.0)\n")
    rows = []
    for label, cfg in (("문서: 마리 x0.5~1.0, XP / 인원", DOC), ("Q9 마리 x0.25~1.0, XP / 인원", V(xp="div_n")),
                       ("Q9 마리 + XP = 4인 기준 / 4 (제안)", P)):
        row = [label]
        for T in (1, 2, 3):
            base4 = sum(xp_share(T, f, 4, cfg) for f in (1, 2, 3))
            row.append(" / ".join(f"{sum(xp_share(T, f, n, cfg) for f in (1, 2, 3)) / base4:.2f}" for n in (1, 2, 3)))
        rows.append(row)
    table(["규칙", "품삯 굴 (1 / 2 / 3인)", "송장 창고", "악마의 항문"], rows)


if __name__ == "__main__":
    main()
