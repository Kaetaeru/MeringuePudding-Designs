#!/usr/bin/env python3
"""던전은 돈이다 - 런 경제와 XP 성장 몬테카를로 시뮬레이션 (표준 라이브러리만 사용).

실행: python -I economy_sim.py [--runs 2000] [--seed 1]   (결과는 마크다운 표로 stdout에 출력)

문서에서 가져온 규칙 (2026-12-01 문서 기준으로 확인함)
  - 시작 금고 1인당 15gp (06 2.1, 10 2장)
  - 입장료(1인) = 굴 기본 입장료 x 1.15^(지난 원정 수) x 악명 배율, 동화 단위 올림 (10 5장)
    기본 입장료: 품삯 굴 5gp / 송장 창고 50gp / 악마의 항문 300gp (06 2.2)
  - 숙박비 1인당 5sp, 못 내면 긴 휴식(레벨업)을 못 할 뿐 파산은 아님 (10 6.2)
  - 부활 25gp x 캐릭터 레벨, 마을로 돌아온 뒤 신전에서 (06 2.1, README 7.4)
  - 품삯 굴 4인 기준 층 가치 20/35/90gp (누적 20/55/145), 송장 창고 x10, 악마의 항문 x60 (06 2.3)
  - 층 가치는 파티 인원으로 보정하지 않음 (06 2.3 "인원별 보정은 플레이 테스트로 정한다")
  - 파티 XP 공유: 전투 XP = CR XP / 원정에 들어간 인원, 마일스톤은 나누지 않음 (10 6.3)
  - 마일스톤: 템플릿 의뢰 50, 종착점 100/2,000/10,000, 고정 이야기 단계 150 (10 6.3)
  - 레벨 필요 XP는 SRD 표, 최대 15, 레벨업은 긴 휴식 때 (10 6.3)
  - 2급 허가증 500gp (레벨 5 이상), 1급 허가증 5,000gp (레벨 11 이상) (10 6.3)
  - 파산 = 다음 원정에 한 명도 들어갈 수 없음 (살아 있는 사람의 입장료도, 부활+입장료도 못 냄) (10 7.2)
  - 부분 입장 허용 (10 7.1)
  - 몬스터 마리 수 = 4인 기준 x 인원 계수(0.5/0.7/0.85/1.0), 반올림, 최소 1. 보스/미믹/큐브/러그/
    러스트 몬스터/퍼플 웜은 보정 없음 (07 2장, 11.1, 13.5)
  - 층별 무리 수 3/4/5 (4인), 송장 창고 x1.25, 악마의 항문 x1.5 (08 2장, 8장)
  - 무리 구성과 CR: 07 3~13장. 종착점 수비대: 07 4장, 12.4, 13.4
  - 템플릿 의뢰 동시 2개, 종착점 의뢰 보수 = 그 굴의 4인 입장료 합 (09 4장)

지어낸 가정 (문서에 값이 없어서 정함. 보고서에도 같은 번호로 적음)
  A1  가져오는 전리품 = 층 가치 x U(0.40, 0.90). 감정 안 한 물건의 반값 판매, 무게, 숨 때문에 놓친 것을 모두 포함.
  A2  쓸어 담는 능력(인원 보정): 그 층을 시작할 때 살아 있는 인원 1/2/3/4명 -> x0.60/0.80/0.90/1.00.
      문서는 인원 보정이 없으므로, 보정이 없는 경우(모두 1.0)도 따로 돌린다.
  A3  층마다 마주친 무리 중 처치·무력화한 비율 = U(0.50, 1.00). 몰래 지나친 무리는 XP 없음.
  A4  무리는 그 층에 나올 수 있는 무리 중에서 같은 확률로 뽑는다("1~2마리"는 반반).
      미믹은 07 8.4 배치(2층 0~1, 3층 1~2)로만 센다. 송장 창고의 납골 회랑은 층마다 관 10개 x 30%
      = 미라/와이트 3마리(인원 보정 없음)가 일어난다고 본다.
  A5  1인 1층 사망 확률 = 기본(1층 2%, 2층 5%, 3층 10%) x 티어(1.0/1.2/1.5, 3티어는 숨이 6분)
      x 인원(1인 1.6, 2인 1.25, 3인 1.1, 4인 1.0, 혼자면 응급처치해 줄 사람이 없음)
      x 레벨 차이(권장 최저 레벨보다 낮으면 레벨마다 x1.5, 권장 최고보다 높으면 레벨마다 x0.8, 최소 x0.3). 최대 90%.
  A6  죽은 사람의 가방(파티 가방의 1/생존자 몫)은 동료가 50%를 주워 온다. 전멸하면 전부 잃는다.
      XP는 죽어도 남는다(문서대로).
  A7  템플릿 의뢰: 2개를 받고 각각 50% 확률로 완료(살아서 돌아왔을 때). 순수익(넘겨준 물건값을 뺀 값)
      = U(1, 5)gp x 굴 배율, +50 XP. 종착점 의뢰는 50% 확률로 게시판에 있고, 종착점을 클리어하면
      06 2.3 표의 4인 입장료 합(20/200/1,200gp, 인상 전)을 받는다(+50 XP).
      "인상된 현재 입장료"로 읽는 경우는 7절에서 따로 돌린다(문서가 어느 쪽인지 말하지 않음).
  A8  고정 이야기: 이번 런에서 2, 4, 6번째 원정 뒤에 한 단계씩 끝낸다고 보고 각각 +150 XP, +15gp.
      새 단서 마일스톤(25 XP)은 도감이 이미 찬 재방문 파티로 보고 0.
  A9  범죄 없음: 벌금 0, 악명 배율 1. (악명이 입장료에 주는 영향은 해석식으로 따로 보여 준다.)
  A10 원정 한 번 = U(15, 20)분 (10 3장 "15~20분").
  A11 원정 순서: 관문(허가증 구입, 굴 선택, 입장료) -> 원정 -> 정산 -> 부활 -> 긴 휴식(숙박비, 레벨업) -> 세금 인상.
      부활은 "부활비를 내고도 (살아 있는 사람 + 1) x 다음 품삯 굴 입장료가 남을 때"만 한 명씩 한다.
      숙박비는 살아 있는 사람만 낸다.
  A12 전략
      cautious: 품삯 굴만, 1~2층, 누가 죽으면 바로 귀환.
      greedy:   품삯 굴만, 언제나 3층 종착점까지, 한 명이라도 살아 있으면 계속.
      adaptive: 원정마다 갈 수 있는 굴 중 기대 순이익(층 가치 x 0.65 x 인원 보정 - 들어갈 인원 x 입장료)이
                가장 큰 곳을 고른다(부분 입장 포함). 레벨 조건이 되면, 허가증을 사고 남은 돈으로 파티의 절반
                이상이 새 굴에 들어갈 수 있고 그쪽 기대 순이익이 더 클 때 허가증을 산다.
                레벨 1의 품삯 굴만 2층까지, 나머지는 3층까지. 절반 이상 죽으면 귀환.
  A13 런이 300번을 넘으면 끊는다(실제로는 닿지 않음).
"""
import argparse
import bisect
import math
import random
import statistics
import sys

# ---------------------------------------------------------------- 문서 값
START_GP = 15.0
LODGING = 0.5
REVIVE_PER_LEVEL = 25
FEE_RATE = 1.15
TUNNELS = {  # tier: base fee, loot mult, recommended band, permit, terminal milestone
    1: dict(name="품삯 굴", fee=5, mult=1, lo=1, hi=4, permit=0, milestone=100),
    2: dict(name="송장 창고", fee=50, mult=10, lo=5, hi=10, permit=500, milestone=2000),
    3: dict(name="악마의 항문", fee=300, mult=60, lo=11, hi=15, permit=5000, milestone=10000),
}
FLOOR_VALUE = (20, 35, 90)  # 품삯 굴, 4인 기준
LEVEL_XP = [0, 300, 900, 2700, 6500, 14000, 23000, 34000, 48000, 64000,
            85000, 100000, 120000, 140000, 165000]
SIZE_COEF = {1: 0.5, 2: 0.7, 3: 0.85, 4: 1.0}
GROUPS_PER_FLOOR = (3, 4, 5)
TUNNEL_GROUP_MULT = {1: 1.0, 2: 1.25, 3: 1.5}
QUEST_XP, STORY_XP = 50, 150

# 무리: (나오는 층, [(마리당 XP, 4인 기준 마리 수, 인원 보정 여부)], 가중치)
S, U = True, False
GROUPS = {
    1: [((1, 2), [(25, 3, S)], 1),                # 고블린 정찰조: 졸개 3
        ((1, 2, 3), [(25, 2, S), (50, 1, S)], 1),  # 경비조
        ((2, 3), [(25, 2, S), (50, 2, S)], 1),     # 사냥조
        ((1, 2, 3), [(25, 3, S)], 1),              # 코볼드 함정꾼
        ((1, 2, 3), [(25, 1, S), (25, 2, S)], 1),  # 코볼드 장사 무리
        ((1, 2), [(50, 2, S)], 1),                 # 스켈레톤 순찰조
        ((2, 3), [(50, 4, S)], 1),                 # 묘지기
        ((3,), [(200, 2, S)], 1),                  # 갑옷 경비 (애니메이티드 아머 CR1)
        ((3,), [(450, 1, U)], 1),                  # 러그 (CR2)
        ((3,), [(450, 1, U)], 1)],                 # 젤라틴 큐브 (CR2)
    2: [((1, 2), [(200, 2, S)], 1),                # 구울 무리
        ((1,), [(50, 3, S)], 1),                   # 좀비 무리
        ((1, 2), [(100, 1, S)], .5), ((1, 2), [(100, 2, S)], .5),  # 그림자 1~2
        ((1, 2, 3), [(450, 1, S), (200, 2, S)], 1),  # 가스트 무리
        ((1, 2, 3), [(700, 1, S), (50, 3, S)], 1),   # 와이트 무리
        ((2, 3), [(700, 2, S)], 1),                # 미라 무리
        ((2, 3), [(450, 1, S), (50, 2, S)], 1),    # 거인 해골
        ((2, 3), [(450, 1, U)], 1),                # 오거 좀비
        ((2, 3), [(1100, 1, U)], 1),               # 밴시
        ((2, 3), [(1100, 1, U)], 1),               # 고스트
        ((3,), [(1800, 1, U)], 1),                 # 레이스
        ((3,), [(1800, 1, S)], .5), ((3,), [(1800, 2, S)], .5)],  # 뱀파이어 스폰 1~2
    3: [((1, 2, 3), [(1100, 2, S)], 1),            # 블랙 푸딩 무리
        ((1, 2, 3), [(1800, 2, S)], 1),            # 로퍼 무리
        ((1, 2, 3), [(2900, 2, S)], 1),            # 갑옷 수호자
        ((1, 2), [(5000, 1, U)], 1),               # 클레이 골렘
        ((2, 3), [(5900, 1, U)], 1),               # 스톤 골렘
        ((2, 3), [(5900, 1, U)], 1)],              # 영 레드 드래곤
}
EXTRAS = {  # 무리 뽑기 밖에서 층에 고정으로 있는 것
    1: {1: [], 2: [(450, .5, U)],                                        # 미믹 0~1
        3: [(450, 1.5, U), (200, 1, U), (50, 2, S), (25, 2, S)]},        # 미믹 1~2, 두목 방
    2: {1: [(700, 3, U)], 2: [(700, 3, U)],                              # 납골 회랑의 관 (A4)
        3: [(700, 3, U), (1800, 1, U), (700, 2, S), (700, 2, S)]},       # 왕실 납골당
    3: {1: [], 2: [],
        3: [(13000, 1, U), (13000, 1, U), (2900, 2, S)]},                # 퍼플 웜, 아우렌 왕 + 수호자 2
}

# ---------------------------------------------------------------- 지어낸 가정
LOOT_LO, LOOT_HI, LOOT_MID = 0.40, 0.90, 0.65                  # A1
CAP = {0: 0.0, 1: 0.60, 2: 0.80, 3: 0.90, 4: 1.00}             # A2
CAP_DOC = {0: 0.0, 1: 1.0, 2: 1.0, 3: 1.0, 4: 1.0}
ENGAGE_LO, ENGAGE_HI = 0.50, 1.00                              # A3
BASE_DEATH = (0.02, 0.05, 0.10)                                # A5
TIER_RISK = {1: 1.0, 2: 1.2, 3: 1.5}
SIZE_RISK = {1: 1.6, 2: 1.25, 3: 1.1, 4: 1.0}
BAG_RECOVER = 0.5                                              # A6
SMALL_Q, SMALL_Q_P, TERM_Q_P = 2, 0.5, 0.5                     # A7
STORY_AT, STORY_GP = (2, 4, 6), 15                             # A8
MIN_PER_EXP = (15, 20)                                         # A10
MAX_EXP = 300                                                  # A13


def scaled(count, n, s):
    return max(1, math.floor(count * SIZE_COEF[n] + 0.5)) if s else count


def group_xp(members, n):
    return sum(xp * scaled(c, n, s) for xp, c, s in members)


def floor_xp(tier, f, n):
    """그 층의 무리를 모두 처치했을 때 원정 전체가 얻는 전투 XP (나누기 전)."""
    elig = [(m, w) for floors, m, w in GROUPS[tier] if f in floors]
    mean = sum(w * group_xp(m, n) for m, w in elig) / sum(w for _, w in elig)
    return mean * GROUPS_PER_FLOOR[f - 1] * TUNNEL_GROUP_MULT[tier] + group_xp(EXTRAS[tier][f], n)


FLOOR_XP = {t: {f: {n: floor_xp(t, f, n) for n in (1, 2, 3, 4)} for f in (1, 2, 3)} for t in TUNNELS}


def fee_of(tier, done, rate):
    return math.ceil(TUNNELS[tier]["fee"] * 100 * rate ** done - 1e-6) / 100


def level_for(xp):
    return min(15, bisect.bisect_right(LEVEL_XP, xp))


def death_p(tier, f, level, n):
    t = TUNNELS[tier]
    g = 1.5 ** (t["lo"] - level) if level < t["lo"] else max(0.3, 0.8 ** max(0, level - t["hi"]))
    return min(0.9, BASE_DEATH[f - 1] * TIER_RISK[tier] * SIZE_RISK[n] * g)


def target_floor(strat, tier, level):
    if strat == "cautious":
        return 2
    if strat == "greedy":
        return 3
    return 2 if (tier == 1 and level == 1) else 3


def expedition(rng, strat, tier, n_in, level, cap, loot_scale, death_mult=1.0):
    t = TUNNELS[tier]
    alive, bag, xp, reached = n_in, 0.0, 0.0, 0
    for f in range(1, target_floor(strat, tier, level) + 1):
        xp += FLOOR_XP[tier][f][n_in] * rng.uniform(ENGAGE_LO, ENGAGE_HI)
        bag += FLOOR_VALUE[f - 1] * t["mult"] * rng.uniform(LOOT_LO, LOOT_HI) * cap[alive] * loot_scale
        p = min(0.9, death_p(tier, f, level, n_in) * death_mult)
        died = sum(rng.random() < p for _ in range(alive))
        if died:
            bag = 0.0 if died == alive else bag - bag / alive * died * (1 - BAG_RECOVER)
            alive -= died
        if alive == 0:
            break
        reached = f
        if strat == "cautious" and alive < n_in:
            break
        if strat == "adaptive" and (n_in - alive) * 2 >= n_in:
            break
    return alive, bag, xp, reached == 3  # xp: 나누기 전 전투 XP


def best_option(strat, tiers, vault, fee, alive, level, cap, loot_scale, lmult):
    """(기대 순이익, 굴, 들어갈 인원). 아무도 못 들어가면 None."""
    best = None
    for t in tiers:
        k = min(alive, int(vault / fee[t] + 1e-9))
        if k:
            value = sum(FLOOR_VALUE[:target_floor(strat, t, level)]) * lmult[t]
            net = value * LOOT_MID * cap[k] * loot_scale - k * fee[t]
            if best is None or net > best[0]:
                best = (net, t, k)
    return best


def run(rng, n, strat, rate=FEE_RATE, start=START_GP, cap=CAP, size_loot=False, permit=(TUNNELS[2]["permit"], TUNNELS[3]["permit"]),
        term_q="base", xp_div="n", tier_local=False, loot_mult=None, min_start=0,
        revive=REVIVE_PER_LEVEL, death_mult=1.0):
    """런 하나. 옵션은 조정안 실험용이고 기본값이 문서값(+A1~A13)이다.
    term_q: 종착점 의뢰 보수 기준 'base'(06 2.3 표의 4인 입장료) / 'current'(인상된 현재 입장료)
    xp_div: 전투 XP 나누는 수 'n'(문서: 들어간 인원) / 'coef'(4 x 인원 계수)
    tier_local: 입장료 인상 지수를 허가증을 산 뒤부터 굴별로 센다
    loot_mult: 굴별 층 가치 배율 덮어쓰기, min_start: 파티 시작 금고 최소값
    revive: 레벨당 부활비(gp), death_mult: A5 사망 확률 배수, permit: (2급, 1급) 허가증 값"""
    lmult = loot_mult or {t: TUNNELS[t]["mult"] for t in TUNNELS}
    loot_scale = SIZE_COEF[n] if size_loot else 1.0
    vault, xp, level, alive, dead, done = max(start * n, min_start), 0.0, 1, n, 0, 0
    owned, levels, minutes = {1: 0}, [], 0.0  # owned: 허가증이 있는 굴 -> 산 시점(굴별 인상용)
    r = dict(t2_buy=None, t2_full=None, t3_buy=None, t3_full=None, t2_bought=None, t3_bought=None,
             deaths=0, wipes=0, peak=vault, max_tier=1)
    opt = lambda tiers, v: best_option(strat, tiers, v, fee, alive, level, cap, loot_scale, lmult)
    while done < MAX_EXP:
        fee = {t: fee_of(t, done - owned.get(t, done) if tier_local else done, rate) for t in TUNNELS}
        for t in (2, 3):  # 허가증
            cost, key = permit[t - 2], f"t{t}"
            if level >= TUNNELS[t]["lo"]:
                if r[key + "_buy"] is None and vault >= cost:
                    r[key + "_buy"] = done + 1
                if r[key + "_full"] is None and vault >= cost + fee[t] * n:
                    r[key + "_full"] = done + 1
                if strat == "adaptive" and t not in owned and alive and vault >= cost:
                    new, old = opt(list(owned) + [t], vault - cost), opt(list(owned), vault)
                    if new and new[1] == t and new[2] * 2 >= alive and (old is None or new[0] > old[0]):
                        vault -= cost
                        owned[t] = done
                        r[key + "_bought"] = done + 1
        best = opt(list(owned) if strat == "adaptive" else [1], vault)
        if best is None:
            break  # 파산
        _, tier, k = best
        r["max_tier"] = max(r["max_tier"], tier)
        vault -= k * fee[tier]
        levels.append(level)
        back, bag, cxp, cleared = expedition(rng, strat, tier, k, level, cap, loot_scale, death_mult)
        died = k - back
        alive -= died
        dead += died
        r["deaths"] += died
        r["wipes"] += back == 0
        xp += cxp / (k if xp_div == "n" else 4 * SIZE_COEF[k])
        gold = bag
        if back:
            for _ in range(SMALL_Q):
                if rng.random() < SMALL_Q_P:
                    gold += rng.uniform(1, 5) * TUNNELS[tier]["mult"]
                    xp += QUEST_XP
            if cleared:
                xp += TUNNELS[tier]["milestone"]
                if rng.random() < TERM_Q_P:
                    gold += 4 * (fee[tier] if term_q == "current" else TUNNELS[tier]["fee"])
                    xp += QUEST_XP
        if done + 1 in STORY_AT:
            xp += STORY_XP
            gold += STORY_GP
        vault += gold
        minutes += rng.uniform(*MIN_PER_EXP)
        next_fee = fee_of(1, done + 1, rate)
        while dead and vault - revive * level >= (alive + 1) * next_fee:
            vault -= revive * level
            dead -= 1
            alive += 1
        if alive and vault >= LODGING * alive:
            vault -= LODGING * alive
            level = level_for(xp)
        r["peak"] = max(r["peak"], vault)
        done += 1
    r.update(exps=done, hours=minutes / 60, level=level, levels=levels, xp=xp,
             early_bust=done <= 3)
    return r


# ---------------------------------------------------------------- 집계와 출력
def q(vals, p):
    vals = sorted(vals)
    return vals[min(len(vals) - 1, int(p * len(vals)))] if vals else None


def med(vals):
    return statistics.median(vals) if vals else None


def fmt(x, d=0):
    return "-" if x is None else f"{x:.{d}f}"


def sim(runs, seed, **kw):
    rng = random.Random(seed)
    return [run(rng, **kw) for _ in range(runs)]


def first_time(rs, key):
    hits = [r[key] for r in rs if r[key] is not None]
    return f"{fmt(med(hits))} ({100 * len(hits) / len(rs):.0f}%)"


def table(header, rows):
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join("---" for _ in header) + "|")
    for row in rows:
        print("| " + " | ".join(str(c) for c in row) + " |")
    print()


STRATS = ("cautious", "greedy", "adaptive")
LEVEL_AT = (1, 3, 5, 8, 10, 12, 15, 20, 25, 30)


def selftest():
    # 10 5장 입장료 예시: 원정 2 = 5.8, 10 = 17.6, 15 = 35.4
    assert fee_of(1, 1, 1.15) == 5.75 and round(fee_of(1, 9, 1.15), 1) == 17.6
    assert round(fee_of(1, 14, 1.15), 1) == 35.4
    assert level_for(299) == 1 and level_for(300) == 2 and level_for(6500) == 5
    assert level_for(165000) == 15 and level_for(10 ** 9) == 15
    assert scaled(3, 1, S) == 2 and scaled(1, 1, S) == 1 and scaled(2, 1, U) == 2
    # 10 6.3: "4인 파티가 품삯 굴을 절반쯤 정리하면 원정 한 번에 약 250"
    half = (FLOOR_XP[1][1][4] + FLOOR_XP[1][2][4]) / 4
    assert 150 < half < 350, half
    rs = sim(50, 0, n=4, strat="greedy")
    assert all(r["exps"] >= 1 for r in rs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # -I ignores PYTHONIOENCODING; Windows console default is cp949
    selftest()
    N, N2 = a.runs, max(200, a.runs // 2)

    print(f"# 시뮬레이션 결과 (runs={N}, 민감도 runs={N2}, seed={a.seed})\n")
    print("## 0. 층별 전투 XP (전부 처치했을 때, 원정 전체 합 / 1인 몫)\n")
    rows = []
    for t in TUNNELS:
        for n in (1, 4):
            raw = [FLOOR_XP[t][f][n] for f in (1, 2, 3)]
            rows.append([TUNNELS[t]["name"], n] + [f"{x:,.0f} / {x / n:,.0f}" for x in raw]
                        + [f"{sum(raw) / n + TUNNELS[t]['milestone']:,.0f}"])
    table(["굴", "인원", "1층", "2층", "3층", "3층까지 파티 XP (+종착점)"], rows)

    print("## 1. 기준값 (세금 15%, 시작 15gp/인, 인원 보정 A2)\n")
    base = {}
    rows = []
    for n in (1, 2, 3, 4):
        for s in STRATS:
            rs = base[n, s] = sim(N, a.seed, n=n, strat=s)
            ex = [r["exps"] for r in rs]
            hr = [r["hours"] for r in rs]
            rows.append([n, s, fmt(med(ex)), f"{q(ex, .1)}-{q(ex, .9)}",
                         f"{med(hr):.1f} ({q(hr, .1):.1f}-{q(hr, .9):.1f})",
                         fmt(med([r["level"] for r in rs])), f"{max(r['level'] for r in rs)}",
                         f"{statistics.mean(r['deaths'] for r in rs):.1f}",
                         f"{100 * statistics.mean(r['early_bust'] for r in rs):.1f}%",
                         fmt(med([r["peak"] for r in rs])),
                         f"{100 * statistics.mean(r['max_tier'] >= 2 for r in rs):.0f}%"])
    table(["인원", "전략", "원정 수 중앙값", "P10-P90", "시간(h) 중앙값 (P10-P90)", "최종 레벨 중앙값",
           "최고 레벨", "평균 사망", "3회 안 파산", "최고 금고 중앙값(gp)", "2티어 진입"], rows)

    print("## 2. 원정 차수별 레벨 (중앙값, 괄호는 그 원정까지 살아남은 런 비율)\n")
    for s in ("greedy", "adaptive"):
        rows = []
        for n in (1, 2, 3, 4):
            rs = base[n, s]
            row = [s, n]
            for k in LEVEL_AT:
                lv = [r["levels"][k - 1] for r in rs if len(r["levels"]) >= k]
                row.append(f"{fmt(med(lv))} ({100 * len(lv) / len(rs):.0f}%)" if lv else "-")
            rows.append(row)
        table(["전략", "인원"] + [f"{k}회" for k in LEVEL_AT], rows)

    print("## 3. 허가증 시점 (조건을 처음 채운 원정 번호 중앙값, 괄호는 채운 런 비율)\n")
    rows = []
    for n in (1, 2, 3, 4):
        for s in STRATS:
            rs = base[n, s]
            rows.append([n, s, first_time(rs, "t2_buy"), first_time(rs, "t2_full"), first_time(rs, "t2_bought"),
                         first_time(rs, "t3_buy"), first_time(rs, "t3_bought")])
    table(["인원", "전략", "2급: Lv5+500gp", "2급: +전원 입장료", "2급 실제 구입", "1급: Lv11+5000gp",
           "1급 실제 구입"], rows)

    print("## 4. 세금 인상률 민감도 (원정 수 중앙값 / P10-P90 / 최종 레벨 중앙값)\n")
    rows = []
    for s in ("cautious", "greedy", "adaptive"):
        for n in (1, 2, 3, 4):
            row = [s, n]
            for rate in (1.10, 1.15, 1.20):
                rs = sim(N2, a.seed, n=n, strat=s, rate=rate)
                ex = [r["exps"] for r in rs]
                row.append(f"{fmt(med(ex))} / {q(ex, .1)}-{q(ex, .9)} / Lv{fmt(med([r['level'] for r in rs]))}")
            rows.append(row)
    table(["전략", "인원", "10%", "15%", "20%"], rows)

    print("## 5. 시작 금고 민감도 (adaptive; 원정 수 중앙값 / 3회 안 파산 비율)\n")
    rows = []
    for n in (1, 2, 4):
        row = [n]
        for start in (5, 10, 15, 30, 60):
            rs = sim(N2, a.seed, n=n, strat="adaptive", start=start)
            row.append(f"{fmt(med([r['exps'] for r in rs]))} / "
                       f"{100 * statistics.mean(r['early_bust'] for r in rs):.1f}%")
        rows.append(row)
    table(["인원", "5gp/인", "10gp/인", "15gp/인 (문서)", "30gp/인", "60gp/인"], rows)

    def pct(rs, f):
        return f"{100 * statistics.mean(f(r) for r in rs):.0f}%"

    def brief(rs):
        ex = [r["exps"] for r in rs]
        return (f"{fmt(med(ex))} ({q(ex, .1)}-{q(ex, .9)}) / Lv{fmt(med([r['level'] for r in rs]))}"
                f" / {pct(rs, lambda r: r['early_bust'])} / {pct(rs, lambda r: r['max_tier'] >= 2)}")

    def full(rs):
        return (brief(rs) + f" / {pct(rs, lambda r: r['max_tier'] >= 3)}"
                f" / {pct(rs, lambda r: r['level'] == 15)}")

    cell = "원정 수 중앙값 (P10-P90) / 최종 레벨 / 3회 안 파산 / 2티어 진입"
    cell2 = cell + " / 3티어 진입 / 레벨 15 도달"
    print(f"## 6. 솔로 대 4인 공정성 (adaptive; {cell})\n")
    variants = [("문서 그대로 (쓸어 담기 보정 없음)", dict(cap=CAP_DOC)),
                ("A2 쓸어 담기 보정 (기본)", dict()),
                ("층 가치 x 인원 계수 (A2 대신)", dict(size_loot=True, cap=CAP_DOC)),
                ("전투 XP / (4 x 인원 계수)", dict(xp_div="coef")),
                ("전투 XP / (4 x 인원 계수) + 시작 금고 최소 40gp", dict(xp_div="coef", min_start=40))]
    rows = []
    for label, kw in variants:
        rows.append([label] + [brief(sim(N2, a.seed, n=n, strat="adaptive", **kw)) for n in (1, 2, 3, 4)])
    table(["가정", "1인", "2인", "3인", "4인"], rows)

    print(f"## 7. 종착점 의뢰 보수 해석 (greedy; {cell})\n")
    rows = []
    for label, tq in (("06 2.3 표의 4인 입장료 (기본, A7)", "base"), ("인상된 현재 4인 입장료", "current")):
        rows.append([label] + [brief(sim(N2, a.seed, n=n, strat="greedy", term_q=tq)) for n in (1, 2, 3, 4)])
    table(["보수 기준", "1인", "2인", "3인", "4인"], rows)

    print(f"## 8. 사망 확률(A5) 민감도 (adaptive, 문서값; {cell})\n")
    rows = []
    for dm in (0.5, 1.0, 1.5):
        rows.append([f"x{dm}"] + [brief(sim(N2, a.seed, n=n, strat="adaptive", death_mult=dm)) for n in (1, 2, 3, 4)])
    table(["A5 배수", "1인", "2인", "3인", "4인"], rows)

    def package(n, **over):  # 보고서의 추천안
        kw = dict(revive=10, permit=(60 * n, 2000 + 750 * n), tier_local=True, xp_div="coef", min_start=40,
                  size_loot=True)
        kw.update(over)
        return kw

    print(f"## 9. 조정안 비교 (adaptive; {cell2})\n")
    tunes = [("현재 문서값", lambda n: {}),
             ("세금 12%", lambda n: dict(rate=1.12)),
             ("부활비 10gp x 레벨", lambda n: dict(revive=10)),
             ("허가증 2급 60gp x 인원, 1급 2,000 + 750gp x 인원", lambda n: dict(permit=(60 * n, 2000 + 750 * n))),
             ("굴별 인상 (허가증을 산 뒤부터 그 굴 인상)", lambda n: dict(tier_local=True)),
             ("2·3티어 층 가치 x2 (x20, x120)", lambda n: dict(loot_mult={1: 1, 2: 20, 3: 120})),
             ("추천안 (아래 6개 모두)", package),
             ("추천안 - 부활비 25gp로 되돌림", lambda n: package(n, revive=25)),
             ("추천안 - 허가증 500/5,000gp로 되돌림", lambda n: package(n, permit=(500, 5000))),
             ("추천안 - 1급만 1,500gp x 인원", lambda n: package(n, permit=(60 * n, 1500 * n))),
             ("추천안 - 1급만 5,000gp 고정", lambda n: package(n, permit=(60 * n, 5000))),
             ("추천안 - 굴별 인상 빼기", lambda n: package(n, tier_local=False)),
             ("추천안 - 층 가치 인원 계수 빼기", lambda n: package(n, size_loot=False)),
             ("추천안 - XP 4인 환산 빼기", lambda n: package(n, xp_div="n")),
             ("추천안 - 최소 40gp 빼기", lambda n: package(n, min_start=0)),
             ("추천안 + 세금 18%", lambda n: package(n, rate=1.18)),
             ("추천안, A5 x0.5", lambda n: package(n, death_mult=0.5)),
             ("추천안, A5 x1.5", lambda n: package(n, death_mult=1.5)),
             ("추천안, A2 없음(쓸어 담기 보정 없음)", lambda n: package(n, cap=CAP_DOC))]
    rows = []
    for label, kwf in tunes:
        rows.append([label] + [full(sim(N2, a.seed, n=n, strat="adaptive", **kwf(n))) for n in (1, 2, 3, 4)])
    table(["조정안", "1인", "2인", "3인", "4인"], rows)
    rows = []
    for s in ("cautious", "greedy"):
        rows.append([s] + [brief(sim(N2, a.seed, n=n, strat=s, **package(n))) for n in (1, 2, 3, 4)])
    print(f"추천안에서 다른 전략 ({cell})\n")
    table(["전략", "1인", "2인", "3인", "4인"], rows)
    print("추천안의 원정 차수별 레벨 (adaptive, 중앙값, 괄호는 그 원정까지 살아남은 런 비율)\n")
    rows = []
    for n in (1, 2, 3, 4):
        rs = sim(N2, a.seed, n=n, strat="adaptive", **package(n))
        row = [n]
        for k in LEVEL_AT + (40,):
            lv = [r["levels"][k - 1] for r in rs if len(r["levels"]) >= k]
            row.append(f"{fmt(med(lv))} ({100 * len(lv) / len(rs):.0f}%)" if lv else "-")
        rows.append(row)
    table(["인원"] + [f"{k}회" for k in LEVEL_AT + (40,)], rows)

    print("## 10. 해석식: 3층 종착점까지 전리품 = 입장료가 되는 원정 번호\n")
    print("손익분기 원정 n = 1 + ln(층 가치 x 수거율 x 인원 보정 / 파티 입장료) / ln(1 + 인상률). "
          "굴과 상관없이 같다(입장료와 층 가치가 같은 배율).\n")
    rows = []
    for n in (1, 4):
        for c in (0.40, 0.65, 0.90):
            ratio = 145 * c * CAP[n] / (5 * n)
            rows.append([n, f"{c:.2f}"] + [f"{1 + math.log(ratio) / math.log(rate):.1f}"
                                           for rate in (1.10, 1.12, 1.15, 1.20)])
    table(["인원", "수거율", "10%", "12%", "15%", "20%"], rows)
    print(f"악명 '요주의'(+25%)는 손익분기를 {math.log(1.25) / math.log(1.15):.1f}회, "
          f"'수배'(+50%)는 {math.log(1.5) / math.log(1.15):.1f}회 앞당긴다 (15% 기준).\n")


if __name__ == "__main__":
    main()
