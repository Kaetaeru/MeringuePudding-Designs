#!/usr/bin/env python3
"""던전은 돈이다 - 고용 동료(짐꾼, 견습 클레릭) 고용비 시뮬레이션. 표준 라이브러리만 쓴다.

실행: python -I economy_sim_hireling.py [--runs 1500] [--seed 1]   (결과는 마크다운 표로 stdout에 출력)

economy_sim_v2.py를 복사해 고용 동료를 더했다. 문서 규칙 D1~D18, 가정 B1~B18, 제안 패키지(PROPOSAL = 지금 문서 값)는
economy_sim_v2.py 머리말과 같다. v2 보고서용 비교 표는 뺐다(그 결과는 economy_sim_v2.py로 다시 낸다).
고용하지 않는 런(hire=())은 v2와 같은 계산이다.

문서에서 가져온 고용 규칙 (09 7장, 06 2.1·2.3, 07 2장, 2026-12-02 기준)
  E1 동료는 원정 한 번 고용한다. 파티 인원 + 동료 = 4명까지.
  E2 동료는 인원으로 치지 않는다: 몬스터 인원 보정, 층 가치 인원 계수, 전투 XP(4인 기준 / 4)에 영향 없음.
  E3 짐꾼: 가방 240lb, 가리킨 물건 줍기, 같이 들기, 돕기. 견습 클레릭: 응급처치, 치유의 말 원정마다 2번, 돕기.
  E4 동료가 죽으면 가방이 그 자리에 떨어진다. 숨이 오면 동료도 삼켜진다.

지어낸 가정 (H1~H9, 보고서 research/hireling-cost.md에 같은 번호)
  H1 짐꾼 운반: 운반 계수(B5)를 1.0으로 올린다(1인 0.85 -> 1.0, 2인 0.95 -> 1.0, 3인은 이미 1.0).
  H2 짐꾼 줍기: 줍기 병렬 효율에 0.5명을 더한다(가리켜야 줍는다. 플레이어 추가 인원은 0.7).
  H3 짐꾼 가방: 들고 오는 전리품 중 1/2/3인 40/30/20%를 짐꾼이 든다. 플레이어가 죽어도 이 몫은 남는다.
  H4 견습 클레릭: 원정마다 구조 2번(치유의 말). 1인 사망은 60%로 구조한다. 전멸(W)은 1/2/3인 40/25/15%로 막는다
     (전멸의 일부는 숨 판단 실수라 못 막는다). 막으면 1명이 살아남는다(1인이면 그 사람).
  H5 동료 사망: 층마다 그 층의 1인 사망 확률 D x 1.5(먼저 싸우지 않지만 몸이 약하다). 막지 못한 전멸에는 함께 죽는다.
     파티원이 모두 죽으면 동료도 숨에 삼켜진다. 죽은 짐꾼의 가방은 30%만 주워 온다(B9). 죽은 클레릭은 더 구조하지 못한다.
  H6 돕기: 살아서 나온 동료는 매입소 흥정을 돕는다(이점). 실력과 상관없이 돕는다.
  H7 왕 도전: 견습 클레릭이 살아 있으면 왕 승리 확률 x1.1. 짐꾼은 영향 없음.
  H8 고용 전략: 굴을 고른 뒤, 입장료와 고용비를 내고도 금고에 파티 입장료 x 1.0이 남으면 고용한다(정액이 0이면 늘 고용). 정책은 런마다 고정
     (없음 / 짐꾼 / 클레릭 / 둘 다). 둘 다인데 한 명만 낼 수 있으면 앞의 한 명만 고용한다. 4인은 고용하지 못한다.
  H9 고용비: 관문에서 낸다. 정액 = 그 굴의 지금 1인 입장료 x k (변형: 기본 입장료 x k, 인상 없음).
     몫 = 고용한 동료 한 명마다 그 원정 판매액(의뢰 보수, 이야기 돈 제외)의 s%. 동료가 죽어도 뗀다(죽여서 몫을 아끼는
     길을 막는다). 전멸하면 판매액이 0이라 몫도 0. 위로금 = 동료가 죽으면 정산 때 그 원정의 1인 입장료 x m.
"""
import argparse
import bisect
import math
import random
import statistics
import sys
from functools import lru_cache

# ---------------------------------------------------------------- 문서 값 (v2와 같음)
DOC_XP = (0, 300, 800, 1500, 5000, 9000, 14000, 30000, 50000, 70000)
FIT_XP = (0, 600, 1500, 2300, 8000, 15000, 22000, 28000, 34000, 40000)
BAND = {1: (1, 3), 2: (4, 6), 3: (7, 10)}
PERMIT_LV = {2: 4, 3: 7}
NAME = {1: "품삯 굴", 2: "송장 창고", 3: "악마의 항문"}
BREATH = {1: 720, 2: 720, 3: 360}
ROOMS = {1: (8, 10, 12), 2: (8, 10, 12), 3: (4, 5, 6)}
GROUPS_PER_FLOOR, GROUP_MULT = (3, 4, 5), {1: 1.0, 2: 1.25, 3: 1.0}
TRAPS, TRAP_MULT = (2, 3, 4), {1: 1.0, 2: 1.0, 3: 1.5}
ITEMS = (40, 35, 30)
ROOM_VALUE, TERM_VALUE = (20, 35, 45), 45
LODGING = 0.5
MILESTONE, QUEST_XP, STORY_XP = {1: 100, 2: 2000, 3: 10000}, 50, 150
DOC_COEF = {1: 0.5, 2: 0.7, 3: 0.85, 4: 1.0}
Q9_COEF = {1: 0.25, 2: 0.5, 3: 0.75, 4: 1.0}

S, U = True, False
GROUPS = {
    1: [((1, 2), [(25, 3, S)], 1), ((1, 2, 3), [(25, 2, S), (50, 1, S)], 1), ((2, 3), [(25, 2, S), (50, 2, S)], 1),
        ((1, 2, 3), [(25, 3, S)], 1), ((1, 2, 3), [(25, 1, S), (25, 2, S)], 1), ((1, 2), [(50, 2, S)], 1),
        ((2, 3), [(50, 4, S)], 1), ((3,), [(200, 2, S)], 1), ((3,), [(450, 1, U)], 1), ((3,), [(450, 1, U)], 1)],
    2: [((1, 2), [(200, 2, S)], 1), ((1,), [(50, 3, S)], 1), ((1, 2), [(100, 1, S)], .5), ((1, 2), [(100, 2, S)], .5),
        ((1, 2, 3), [(450, 1, S), (200, 2, S)], 1), ((1, 2, 3), [(700, 1, S), (50, 3, S)], 1), ((2, 3), [(700, 2, S)], 1),
        ((2, 3), [(450, 1, S), (50, 2, S)], 1), ((2, 3), [(450, 1, U)], 1), ((2, 3), [(200, 3, S)], 1),
        ((2, 3), [(1100, 1, U)], 1), ((3,), [(1800, 1, U)], 1), ((3,), [(1800, 1, S)], .5), ((3,), [(1800, 2, S)], .5)],
    3: [((1, 2, 3), [(1100, 2, S)], 1), ((1, 2, 3), [(1800, 2, S)], 1), ((1, 2, 3), [(2900, 2, S)], 1),
        ((1, 2), [(5000, 1, U)], 1), ((2, 3), [(5900, 1, U)], 1), ((2, 3), [(5900, 1, U)], 1)],
}
EXTRAS = {
    1: {1: [], 2: [(450, .5, U)], 3: [(450, 1.5, U)]},
    2: {1: [(700, 3, U)], 2: [(700, 3, U)], 3: [(700, 3, U)]},
    3: {1: [], 2: [], 3: [(13000, 1, U)]},
}
TERMINAL = {1: [(200, 1, U), (50, 2, S), (25, 2, S)],
            2: [(1800, 1, U), (700, 2, S), (700, 2, S)],
            3: [(13000, 1, U), (2900, 2, S)]}

# ---------------------------------------------------------------- 지어낸 가정 (v2와 같음)
ROOM_S, LOOT_S, LOOT_PAR, FIGHT_OH, TRAP_S = 9.0, 1.0, 0.7, 10.0, 5.0
FIGHT_S, BOSS_S = {1: 3.5, 2: 4.4, 3: 10.0}, {1: 15.0, 2: 30.0, 3: 60.0}
RETURN_S, RECALL_S, SHORT_REST, MARGIN = 20.0, 10.0, 30.0, 45.0
RUSH_ROOMS, RUSH_FIGHTS = 0.35, 0.5
W0 = {1: (.015, .02, .03, .03), 2: (.04, .05, .06, .07), 3: (.06, .08, .10, 0)}
D0 = {1: (.005, .01, .01, .01), 2: (.01, .015, .015, .015), 3: (.015, .02, .03, 0)}
BOSS_WIN = {7: .10, 8: .20, 9: .30, 10: .45}
CARRY = {1: 0.85, 2: 0.95, 3: 1.0, 4: 1.0}
RARITY = {1: (.25, .05), 2: (.45, .15), 3: (.30, .55)}
FRAGILE = {1: .10, 2: .15, 3: .25}
BAG_RECOVER = 0.3
BUY_BUFFER, CUSHION = 1.0, 2.0
BOSS_LV = {"weak": 10, "average": 9, "skilled": 9}
MIN_PER_EXP, MAX_EXP = (15, 20), 60
SIZE_RISK = {"doc": {1: 2.5, 2: 1.4, 3: 1.1, 4: 1.0}, "q9": {1: 1.25, 2: 1.15, 3: 1.05, 4: 1.0}}
SIZE_FIGHT = {"doc": {1: 2.0, 2: 1.4, 3: 1.15, 4: 1.0}, "q9": {1: 0.8, 2: 0.9, 3: 0.95, 4: 1.0}}
SIZE_BOSS = {"doc": {1: .4, 2: .75, 3: .9, 4: 1.0}, "q9": {1: .9, 2: .95, 3: 1.0, 4: 1.0}}
SPECT_LEFT = {1: (9, 6, 3), 2: (9, 6, 3), 3: (4.5, 3, 1.5)}
SKILL = {
    "weak": dict(time=1.3, risk=1.6, pick=.75, kill=.70, appr=.2, quest=.4, boss=.5, jar=.15, frag=.40, prof=False, help=False),
    "average": dict(time=1.0, risk=1.0, pick=.85, kill=.85, appr=.4, quest=.5, boss=1.0, jar=.30, frag=.25, prof=False, help=True),
    "skilled": dict(time=0.8, risk=.55, pick=.95, kill=.95, appr=.7, quest=.6, boss=1.4, jar=.50, frag=.10, prof=True, help=True),
}
SKILLS = tuple(SKILL)
SKILL_KO = {"weak": "약함", "average": "보통", "skilled": "숙련"}
SKILL_WEIGHT = {"weak": .25, "average": .5, "skilled": .25}

# ---------------------------------------------------------------- 고용 동료 가정 (H1~H8)
PORTER_CARRY, PORTER_PICK = 1.0, 0.5                                        # H1, H2
PORTER_HOLD = {1: .40, 2: .30, 3: .20}                                     # H3
HEALS, IND_SAVE, WIPE_SAVE = 2, 0.60, {1: .40, 2: .25, 3: .15}              # H4
HIRE_RISK = 1.5                                                            # H5
CLERIC_BOSS = 1.1                                                          # H7
HIRE_KO = {(): "없음", ("porter",): "짐꾼", ("cleric",): "클레릭", ("cleric", "porter"): "클레릭+짐꾼"}

# ---------------------------------------------------------------- 설계값
PROPOSAL = dict(fee=(5, 50, 300), mult=(1, 10, 80), rate=1.30, scope="tunnel", start=20, start_min=0,
                permit=lambda n: (25 * n, 250 * n), fine=("fee", 1.0), disc=1.0, debt=False,
                loot={1: .3, 2: .55, 3: .8, 4: 1.0}, xp="base4", scaling="q9", table=FIT_XP, tq="party",
                buy=BUY_BUFFER, death=1.0, time=1.0, boss=1.0, jail=0.0, revive=0.0,
                # 고용 (H8, H9): 정책, 정액 k, 기본 입장료 고정 여부, 몫 s, 위로금 m, 남길 금고, 구조·동료 사망 배수(민감도)
                hire=(), hfee=0.0, hbase=False, hshare=0.0, hdeath=0.0, hkeep=1.0, save=1.0, hrisk=1.0)


def prof(level):
    return 2 if level <= 4 else 3 if level <= 8 else 4


def fee_of(base, k, rate):
    return math.ceil(base * 100 * rate ** k - 1e-6) / 100


def level_for(xp, table):
    return min(10, bisect.bisect_right(table, xp))


def group_xp(members, n, scaling):
    if scaling == "doc":
        return sum(xp * (max(1, math.floor(c * DOC_COEF[n] + 0.5)) if s else c) for xp, c, s in members)
    sc = [(xp, c) for xp, c, s in members if s]
    part = sum(xp * c * Q9_COEF[n] for xp, c in sc)
    if sc:
        part = max(part, min(xp for xp, _ in sc))
    return part + sum(xp * c for xp, c, s in members if not s)


@lru_cache(maxsize=None)
def floor_xp(T, f, n, scaling):
    elig = [(m, w) for floors, m, w in GROUPS[T] if f in floors]
    mean = sum(w * group_xp(m, n, scaling) for m, w in elig) / sum(w for _, w in elig)
    return mean * GROUPS_PER_FLOOR[f - 1] * GROUP_MULT[T] + group_xp(EXTRAS[T][f], n, scaling)


def xp_share(T, f, n, cfg):
    raw = (lambda nn: group_xp(TERMINAL[T], nn, cfg["scaling"])) if f == 0 else (lambda nn: floor_xp(T, f, nn, cfg["scaling"]))
    return raw(4) / 4 if cfg["xp"] == "base4" else raw(n) / n


@lru_cache(maxsize=None)
def floor_time(T, f, n, tm, scaling, par=0.0):
    """(급하게 지나가는 시간, 다 정리하는 시간), 초. par = 짐꾼이 더하는 줍기 인원(H2)."""
    rooms, items = ROOMS[T][f - 1], ITEMS[f - 1] * (0.5 if T == 3 else 1.0)
    groups, traps = GROUPS_PER_FLOOR[f - 1] * GROUP_MULT[T], TRAPS[f - 1] * TRAP_MULT[T]
    fight = FIGHT_S[T] * SIZE_FIGHT[scaling][n] * tm + FIGHT_OH
    full = rooms * ROOM_S * tm + items * LOOT_S / (1 + LOOT_PAR * (n - 1) + par) + groups * fight + traps * TRAP_S
    rush = rooms * ROOM_S * tm * RUSH_ROOMS + groups * fight * RUSH_FIGHTS + traps * TRAP_S * RUSH_ROOMS
    return rush, full


@lru_cache(maxsize=None)
def plan(T, n, tm, scaling, boss=False, par=0.0):
    times = [floor_time(T, f, n, tm, scaling, par) for f in (1, 2, 3)]
    rush, full = [t[0] for t in times], [t[1] for t in times]
    budget = BREATH[T] - SHORT_REST
    boss_t = BOSS_S[T] * tm * SIZE_FIGHT[scaling][n] + FIGHT_OH
    if boss:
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
    bonus = 1 + prof(level) * (2 if level >= 6 else 1)

    def sold(dc):
        if 10 + bonus >= dc:
            return 1.0
        q = SKILL[sk]["appr"] * min(0.95, max(0.0, (21 - dc + bonus) / 20))
        return q + (1 - q) * 0.5
    unc, rare = RARITY[T]
    return 1 - unc - rare + unc * sold(15) + rare * sold(20)


def haggle(rng, sk, n, level, helper=False):
    s = SKILL[sk]
    d = rng.randint(1, 20)
    if (n >= 2 and s["help"]) or helper:                                    # H6
        d = max(d, rng.randint(1, 20))
    if d == 20:
        return 1.5
    if d == 1:
        return 0.9
    return 1.2 if d + 2 + (prof(level) if s["prof"] else 0) > rng.randint(1, 20) else 1.0


def fine_each(cfg, fee_pp, level):
    kind, k = cfg["fine"]
    return (k * fee_pp if kind == "fee" else k * level) * cfg["disc"]


def expedition(rng, T, n, sk, level, cfg, boss, hire=()):
    """hire: 이번 원정에 데려간 동료 ("porter", "cleric")."""
    s = SKILL[sk]
    tm = s["time"] * cfg["time"]
    porter = "porter" in hire
    F, x, term = plan(T, n, tm, cfg["scaling"], boss, PORTER_PICK if porter else 0.0)
    g = 0.5 + 0.5 * x
    rm = risk_mult(T, level, n, sk, cfg)
    unit = cfg["mult"][T - 1] * cfg["loot"][n] * s["pick"]
    e = dict(alive=n, deaths=0, bag=0.0, hbag=0.0, xp=0.0, cleared=False, win=False, spect=0.0, reached=0,
             porter=porter, cleric="cleric" in hire, hdead=0, saves=0)
    heals = HEALS if e["cleric"] else 0
    revive = n >= 2 and rng.random() < cfg["revive"]

    def loot(value):
        gain = value * unit * (PORTER_CARRY if e["porter"] else CARRY[n]) * rng.uniform(0.8, 1.2)
        hold = PORTER_HOLD[n] if e["porter"] else 0.0
        e["hbag"] += gain * hold
        e["bag"] += gain * (1 - hold)

    def wipe():
        e["deaths"] += e["alive"]
        e["hdead"] += e["porter"] + e["cleric"]                                # H5: 동료도 삼켜진다
        e.update(alive=0, bag=0.0, hbag=0.0, porter=False, cleric=False)

    def kill(died, left):
        if not died:
            return
        if died >= e["alive"]:
            wipe()
            return
        e["bag"] -= e["bag"] / e["alive"] * died * (1 - BAG_RECOVER)
        e["spect"] += died * left
        e["deaths"] += died
        e["alive"] -= died

    def hazard(w, d, left):
        nonlocal heals, revive
        if rng.random() < min(0.95, w):
            if not (e["cleric"] and heals and rng.random() < WIPE_SAVE[n] * cfg["save"]):
                wipe()
                return
            heals -= 1                                                     # H4: 한 명은 일어난다
            e["saves"] += 1
            kill(e["alive"] - 1, left)
        else:
            died = sum(rng.random() < min(0.9, d) for _ in range(e["alive"]))
            if died and died < e["alive"] and revive:
                died, revive = died - 1, False
            for _ in range(died):
                if e["cleric"] and heals and rng.random() < IND_SAVE * cfg["save"]:
                    heals, died = heals - 1, died - 1
                    e["saves"] += 1
            kill(died, left)
        for who in ("porter", "cleric"):                                    # H5
            if e[who] and rng.random() < min(0.9, d * HIRE_RISK * cfg["hrisk"]):
                e[who] = False
                e["hdead"] += 1
                if who == "porter":
                    e["bag"] += e["hbag"] * BAG_RECOVER
                    e["hbag"] = 0.0

    for f in range(1, F + 1):
        loot(ROOM_VALUE[f - 1] * x)
        e["xp"] += xp_share(T, f, n, cfg) * g * s["kill"]
        hazard(W0[T][f - 1] * rm * g, D0[T][f - 1] * rm * g, SPECT_LEFT[T][f - 1])
        if not e["alive"]:
            return e
        e["reached"] = f
        if n >= 2 and (n - e["alive"]) * 2 >= n:
            return e
    if term and T < 3:
        hazard(W0[T][3] * rm, D0[T][3] * rm, 1.0)
        if e["alive"]:
            loot(TERM_VALUE)
            e["xp"] += xp_share(T, 0, n, cfg) * s["kill"] + MILESTONE[T]
            e["cleared"] = True
    elif term:
        if rng.random() < boss_p(level, n, sk, cfg) * (CLERIC_BOSS if e["cleric"] else 1.0):   # H7
            e["win"] = True
        else:
            wipe()
    return e


def run(rng, n, sk, cfg):
    s = SKILL[sk]
    vault, xp, level, done, owe = float(max(cfg["start"] * n, cfg["start_min"])), 0.0, 1, 0, 0.0
    bought = {1: 0}
    r = dict(levels=[], max_tier=1, boss=0, end="cap", deaths=0, wipes=0, spect=0.0, t2=None, t3=None, peak=vault,
             hired=0, hdead=0, hpaid=0.0, income=0.0)
    minutes = 0.0

    def fee(t, k):
        return fee_of(cfg["fee"][t - 1], k - bought[t] if cfg["scope"] == "tunnel" else k, cfg["rate"])
    while done < MAX_EXP:
        new = None
        for t in (2, 3):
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
        hire, hfee = (), cfg["hfee"] * (cfg["fee"][T - 1] if cfg["hbase"] else fees[T])   # H9
        for who in cfg["hire"][:4 - n]:                                    # H8
            if not hfee or vault - hfee >= n * fees[T] * cfg["hkeep"]:
                vault -= hfee
                hire += (who,)
        r["hired"] += bool(hire)
        r["hpaid"] += hfee * len(hire)
        boss = False
        if T == 3 and plan(3, n, s["time"] * cfg["time"], cfg["scaling"], True):
            desperate = vault < n * fee(3, done + 1)
            boss = level >= BOSS_LV[sk] or (level >= 8 and desperate)
        r["levels"].append(level)
        r["max_tier"] = max(r["max_tier"], T)
        r["boss"] += boss
        e = expedition(rng, T, n, sk, level, cfg, boss, hire)
        minutes += rng.uniform(*MIN_PER_EXP)
        done += 1
        if e["win"]:
            r["end"] = "true" if rng.random() < s["jar"] else "win"
            break
        r["deaths"] += e["deaths"]
        r["wipes"] += e["alive"] == 0
        r["spect"] += e["spect"]
        r["hdead"] += e["hdead"]
        xp += e["xp"]
        bag = e["bag"] + e["hbag"]
        living = e["porter"] + e["cleric"]
        sale = bag * appraisal(T, level, sk) * (1 - FRAGILE[T] * s["frag"]) * (haggle(rng, sk, n, level, living > 0) if bag else 1)
        share = sale * cfg["hshare"] * len(hire)                            # H9: 몫
        r["hpaid"] += share
        gold = sale - share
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
        r["income"] += gold
        fines = e["deaths"] * fine_each(cfg, fees[T], level) + e["hdead"] * fees[T] * cfg["hdeath"]   # H9: 위로금
        if cfg["debt"]:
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


def brief(rs):
    ex = [r["exps"] for r in rs]
    return f"{fmt(med(ex))} / {pct(rs, won):.0f}% / {pct(rs, lambda r: lost(r) and r['exps'] <= 5):.0f}%"


def hire_rate(rs):
    return 100 * sum(r["hired"] for r in rs) / sum(r["exps"] for r in rs)


def V(**kw):
    return dict(PROPOSAL, **kw)


def one_exp(rng, T, n, sk, cfg, hire, k=4000):
    """그 티어 권장 최저 레벨에서 원정 한 번(왕 도전 아님)의 기대값: (판매액 - 벌금 - 위로금 없음, 전멸률, 사망 수)."""
    lv = BAND[T][0]
    tot = wipes = deaths = 0.0
    for _ in range(k):
        e = expedition(rng, T, n, sk, lv, cfg, False, hire)
        bag = e["bag"] + e["hbag"]
        living = e["porter"] + e["cleric"]
        sale = bag * appraisal(T, lv, sk) * (1 - FRAGILE[T] * SKILL[sk]["frag"]) * (haggle(rng, sk, n, lv, living > 0) if bag else 1)
        tot += sale - e["deaths"] * cfg["fee"][T - 1]
        wipes += e["alive"] == 0
        deaths += e["deaths"]
    return tot / k, 100 * wipes / k, deaths / k


def selftest():
    assert fee_of(5, 1, 1.30) == 6.5 and round(fee_of(5, 9, 1.30)) == 53                 # 10 5장 예시 (53gp)
    assert level_for(599, FIT_XP) == 1 and level_for(600, FIT_XP) == 2 and level_for(10 ** 9, FIT_XP) == 10
    F, x, term = plan(1, 4, 1.0, "q9")
    assert F == 3 and term and x > 0.9, (F, x, term)
    assert plan(3, 1, 1.3, "q9", False, PORTER_PICK)[1] >= plan(3, 1, 1.3, "q9")[1]     # 짐꾼은 줍기를 늦추지 않는다
    rng = random.Random(0)
    v0, w0, _ = one_exp(rng, 1, 1, "average", PROPOSAL, (), 6000)
    vp, wp, _ = one_exp(rng, 1, 1, "average", PROPOSAL, ("porter",), 6000)
    vc, wc, _ = one_exp(rng, 1, 1, "average", PROPOSAL, ("cleric",), 6000)
    assert vp > v0 * 1.1, (v0, vp)                                                      # 짐꾼: 1인 판매액이 는다
    assert wc < w0 * 0.85, (w0, wc)                                                     # 클레릭: 1인 전멸이 준다
    free = sim(300, 0, 1, "average", V(hire=("porter",)))
    assert all(r["hpaid"] == 0 for r in free) and hire_rate(free) > 90                   # 공짜면 거의 늘 고용한다
    assert all(r["hired"] == 0 for r in sim(50, 0, 4, "average", V(hire=("porter",), hfee=0.5)))   # 4인은 고용 못 함


CELL_HEAD = ["원정 수 중앙값", "P10-P90", "시간(h)", "최종 레벨", "3티어", "왕 도전", "승리", "5번 안 게임 오버",
             "런당 사망", "고용한 원정", "동료 사망/런", "고용비/수입"]


def report_cell(rs):
    ex = [r["exps"] for r in rs]
    inc = sum(r["income"] + r["hpaid"] for r in rs)
    return [fmt(med(ex)), f"{q(ex, .1)}-{q(ex, .9)}", f"{med([r['hours'] for r in rs]):.1f}", fmt(med([r["level"] for r in rs])),
            f"{pct(rs, lambda r: r['max_tier'] >= 3):.0f}%", f"{pct(rs, lambda r: r['boss'] > 0):.0f}%",
            f"{pct(rs, won):.0f}%", f"{pct(rs, lambda r: lost(r) and r['exps'] <= 5):.0f}%",
            f"{statistics.mean(r['deaths'] for r in rs):.1f}", f"{hire_rate(rs):.0f}%",
            f"{statistics.mean(r['hdead'] for r in rs):.2f}", f"{100 * sum(r['hpaid'] for r in rs) / max(inc, 1):.0f}%"]


POLICIES = (("porter",), ("cleric",), ("cleric", "porter"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=1500)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--share", type=float, default=0.10, help="고른 몫 (판매액 비율, 동료 한 명마다)")
    ap.add_argument("--k", type=float, default=0.0, help="고른 정액 (그 굴의 지금 1인 입장료 x k)")
    ap.add_argument("--m", type=float, default=0.0, help="고른 위로금 (그 원정의 1인 입장료 x m)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # -I는 PYTHONIOENCODING을 무시하고, Windows 콘솔 기본은 cp949다
    selftest()
    N, N2 = a.runs, max(300, a.runs // 3)
    P = PROPOSAL
    CH = dict(hshare=a.share, hfee=a.k, hdeath=a.m)
    print(f"# 고용 동료 시뮬레이션 결과 (runs={N}, 비교 runs={N2}, seed={a.seed}, 고른 값 몫={a.share}, k={a.k}, m={a.m})\n")

    print("## 0. 원정 한 번의 값 (보통 실력, 그 티어 권장 최저 레벨, 고용비 빼기 전, 4,000번 평균)\n")
    print("값 = 판매액 - 부활 벌금. 칸 = 고용하지 않을 때보다 는 값을 그 굴 기본 1인 입장료 장 수와 값의 %로 적었다.\n")
    rng = random.Random(a.seed)
    rows = []
    for T in (1, 2, 3):
        for n in (1, 2, 3):
            base = one_exp(rng, T, n, "average", P, ())
            row = [NAME[T], n, f"{base[0]:,.0f}", f"{base[1]:.0f}%"]
            for h in POLICIES:
                v = one_exp(rng, T, n, "average", P, h[:4 - n])
                d = v[0] - base[0]
                row.append(f"{d / P['fee'][T - 1]:+.2f}장 / {100 * d / base[0]:+.0f}% (전멸 {v[1]:.0f}%)")
            rows.append(row)
    table(["굴", "인원", "고용 없음 값(gp)", "전멸", "짐꾼", "클레릭", "클레릭+짐꾼 (3인은 클레릭만)"], rows)

    cols = [("weak", 1), ("average", 1), ("skilled", 1), ("weak", 2), ("average", 2), ("skilled", 2)]
    fee_rows = [("고용 없음", dict(hire=()))] + [
        ("공짜", dict()), ("정액 k 0.25", dict(hfee=0.25)), ("정액 k 0.5", dict(hfee=0.5)), ("정액 k 1.0", dict(hfee=1.0)),
        ("기본 입장료 x 0.5 (인상 없음)", dict(hfee=0.5, hbase=True)),
        ("몫 5%", dict(hshare=.05)), ("몫 10%", dict(hshare=.10)), ("몫 15%", dict(hshare=.15)), ("몫 20%", dict(hshare=.20))]
    for pol in POLICIES:
        print(f"## 1. 고용비 방식 훑기: {HIRE_KO[pol]} (1~2인)\n")
        print("칸 = 원정 수 중앙값 / 승리율 / 5번 안 게임 오버. 괄호 = 고용한 원정 비율.\n")
        rows = []
        for label, kw in fee_rows:
            cfg = V(**dict(dict(hire=pol), **kw))
            g = {c: sim(N2, a.seed, c[1], c[0], cfg) for c in cols}
            rows.append([label] + [f"{brief(g[c])} ({hire_rate(g[c]):.0f}%)" if cfg["hire"] else brief(g[c]) for c in cols])
        table(["고용비"] + [f"{SKILL_KO[sk]} {n}인" for sk, n in cols], rows)

    print("## 1b. 3인 파티 (동료 1명만)\n")
    rows = []
    for label, kw in fee_rows:
        row = [label]
        for pol in (("porter",), ("cleric",)):
            cfg = V(**dict(dict(hire=pol), **kw))
            for sk in ("average", "skilled"):
                rs = sim(N2, a.seed, 3, sk, cfg)
                row.append(f"{brief(rs)} ({hire_rate(rs):.0f}%)" if cfg["hire"] else brief(rs))
        rows.append(row)
    table(["고용비", "짐꾼 보통 3인", "짐꾼 숙련 3인", "클레릭 보통 3인", "클레릭 숙련 3인"], rows)

    print(f"## 2. 고른 값 (몫 {a.share:.0%}, 정액 k {a.k}, 위로금 m {a.m})의 전체 결과\n")
    rows = []
    for sk in SKILLS:
        for n in (1, 2, 3, 4):
            for pol in ((),) + POLICIES:
                if pol and n == 4 or (n == 3 and pol == ("cleric", "porter")):
                    continue
                rs = sim(N, a.seed, n, sk, V(hire=pol, **CH))
                rows.append([SKILL_KO[sk], n, HIRE_KO[pol]] + report_cell(rs))
    table(["실력", "인원", "동료"] + CELL_HEAD, rows)

    def overall(pols):
        """1~4인 같은 비중, 실력 가중치. pols[n] = 그 인원의 정책."""
        return sum(SKILL_WEIGHT[sk] * pct(sim(N2, a.seed, n, sk, V(hire=pols.get(n, ()), **CH)), won) / 4
                   for sk in SKILLS for n in (1, 2, 3, 4))
    print("## 2b. 전체 승리율 (1~4인 같은 비중, 실력 25/50/25%)\n")
    rows = [["아무도 고용하지 않음", f"{overall({}):.1f}%"],
            ["1~2인이 클레릭 고용", f"{overall({1: ('cleric',), 2: ('cleric',)}):.1f}%"],
            ["1~2인이 짐꾼 고용", f"{overall({1: ('porter',), 2: ('porter',)}):.1f}%"],
            ["1인 클레릭+짐꾼, 2인 클레릭, 3인 클레릭", f"{overall({1: POLICIES[2], 2: ('cleric',), 3: ('cleric',)}):.1f}%"]]
    table(["설정", "전체 승리"], rows)

    print("## 3. 동료가 죽을 때 (위로금 = 그 원정의 1인 입장료 x m)\n")
    cols3 = [("average", 1), ("skilled", 1), ("average", 2), ("skilled", 2)]
    rows = []
    for pol in (("cleric",), ("porter",)):
        for m in (0.0, 0.5, 1.0):
            g = {c: sim(N2, a.seed, c[1], c[0], V(hire=pol, **dict(CH, hdeath=m))) for c in cols3}
            rows.append([HIRE_KO[pol], f"m {m:g}"] + [f"{brief(g[c])} (동료 사망 {statistics.mean(r['hdead'] for r in g[c]):.2f})"
                                                     for c in cols3])
    table(["동료", "위로금"] + [f"{SKILL_KO[sk]} {n}인" for sk, n in cols3], rows)

    print("## 4. 가장 불확실한 가정의 민감도 (고른 값)\n")
    rows = []
    for label, kw in (("기준", {}), ("구조 확률 x0.5 (H4)", dict(save=0.5)), ("구조 확률 x1.5", dict(save=1.5)),
                      ("동료 사망 x0.5 (H5)", dict(hrisk=0.5)), ("동료 사망 x2", dict(hrisk=2.0)),
                      ("사망(B3) x1.4", dict(death=1.4)), ("시간(B1) x1.25", dict(time=1.25))):
        row = [label]
        for pol in (("cleric",), ("porter",), ()):
            for c in (("average", 1), ("average", 2)):
                row.append(brief(sim(N2, a.seed, c[1], c[0], V(hire=pol, **dict(CH, **kw)))))
        rows.append(row)
    table(["가정", "클레릭 보통 1인", "클레릭 보통 2인", "짐꾼 보통 1인", "짐꾼 보통 2인", "없음 보통 1인", "없음 보통 2인"], rows)


if __name__ == "__main__":
    main()
