#!/usr/bin/env python3
"""던전은 돈이다 -- 난이도 모델 v3 (2026-12-02 규칙). v2를 복사해 무덤 앞 짧은 휴식과 새 아우렌 왕을 더했다.

실행:  python -I difficulty_sim_v3.py [--trials 300] [--seed 7] [--stats new|srd] [--quick | --king] [--no-tomb-rest] > out.md
       표준 라이브러리만 쓴다. 결과는 마크다운 표로 stdout에 나온다. --trials 300이면 약 2분 30초.
       --stats srd 는 07의 이전 값(SRD 5.2)으로, new 는 재조정 값(research/monster-retune.md)으로 돈다.
       --quick 은 4인 보통 곡선과 왕 싸움만 낸다(재조정하면서 쓰는 짧은 실행). --king 은 왕 표(2장, 2.1절)만 내고,
       2.1절에 숙련 실력의 인원별 표를 더한다(경제 재확인 v4의 B4와 실력별 인원 배수).
       --no-tomb-rest --king-fist 2d10+4+3d6 이면 v2와 같은 모델이다(같은 seed면 v2와 같은 값이 나온다).

v2에서 바뀐 것 (research/monster-retune.md 9장, 디자이너 결정 11A, 2026-12-02)
  C1  악마의 항문 왕 원정: 무덤 바로 앞에서 짧은 휴식을 1번 더 한다. 원정당 1번과 따로 센다. 규칙은 같은 짧은 휴식
      (30초, 회복 주사위, 재기·신성 변환 1회, 행동 쇄도, 02 2장). 쉴 수 있으면 늘 쉰다. 원정당 1번이 남았고 HP가 80%
      아래면 그것도 이어서 쓴다(v2 A7 그대로). 1·2티어 종착점에는 없다.
  C2  아우렌 왕을 다시 맞췄다(KING_NEW). 4인이 왕 앞에 닿았을 때 이기는 비율이 v2 표의 자리(보통 L9 31%, L10 53%,
      숙련 77%, 90%, 약함 3%, 7%)에 오도록 썩는 주먹의 고정 피해를 +4에서 +8로 올렸다. HP를 올리면 1인이 휴식으로 번 몫을
      다시 잃고(1인 왕 HP x0.35가 그대로 늘어난다), 피해를 올리면 1인은 거의 그대로다(피해 x0.4, 파이터 AC 20의 튕김).

v1(difficulty_sim.py)에서 바뀐 규칙 (문서 근거)
  R1  내성 굴림이 없다. 플레이어는 피할 수 있는 공격을 조작으로 피하고(접촉 확률, 범위 회피 확률), 피할 수 없는 효과는
      맞으면 걸린다. 몬스터도 플레이어의 주문과 기술에 내성을 굴리지 않는다. 지속 시간 = 기본 x (1 - 0.1 x 관련 능력 보정)
      x (그 내성에 숙련 또는 마법 저항이면 0.5) (03 3.1~3.2, 07 1.6~1.7)
  R2  무기 동작 시간 d4 0.45 / d6 0.6 / d8 0.8 / d10, 2d6 1.0초 (+0.2 무거움). 추가 공격은 동작 시간 x2/3 (가벼운 무기 제외).
      한 대마다 붙는 보너스(축복 d4)는 6초에 1회 (04 3.1)
  R3  레벨 1~10 클래스 특성 (02 6~8장, 12장). 파이터: 추가 공격 L4, 재기 2/3/4회(L1/L4/L10), 행동 쇄도 L2, 불굴 L8, 챔피언 치명 19~20
      (L3), 18~20(L7 카드 "우월한 치명타"). 로그: 은밀 공격 (L+1)//2 d6, 불가사의한 회피 L4, 회피 L8, 보조손 단검(연타).
      클레릭: 슬롯 표, 신성 변환 2/3회, 언데드 퇴치(내성 없음, 기본 30초 WIS), 언데드 그을리기 L6, 생명 영역 +2+슬롯,
      신성한 불길 1d8/2d8, 강력한 주문 L8(소마법 + WIS), 축복, 영혼 수호자 L5, 대량 치유의 말 L5, 하급 회복, 죽음 방비 L7,
      대량 상처 치료 L9, 화염 기둥 L9, 소생(다이아몬드가 있을 때)
  R4  인원 보정: 마리 x0.25/0.5/0.75/1 (종류마다 확률 반올림, 무리마다 최소 1, 보스 1마리), 모든 몬스터 HP x0.35/0.6/0.8/1,
      피해 x0.4/0.65/0.85/1 (굴린 피해에 곱하고 내림, 최소 1). 전투 XP = 4인 기준 XP / 4 (07 2장, 10 6.3)
  R5  숨 12분, 악마의 항문 6분. 걷기 3m/초, [모두 담기], 짧은 휴식 30초 원정당 1회. 방 8/10/12, 악마의 항문 4/5/6 (08 2장, 10 4.1)
  R6  함정: 피하는 것은 조작(0.5초), 숨김 DC 1티어 10/15, 2티어 13/16, 3티어 15/18, 피해 x1/1.5/2.5 (낙하 제외),
      한 번 피해 상한 = 층 권장 레벨 세 클래스 평균 최대 HP의 60%, 화살 벽 3발 (08 5장, 8.0)
  R7  출혈 30초, 안정되면 20초 뒤 HP 1로 일어남, 사망 내성은 쓰러진 사람이 고름 (03 5장)
  R8  마비된 플레이어를 치는 근접 공격은 19~20에서 치명타, 풀린 뒤 10초 면역 (04 9장, 07 1.5)

지어낸 가정 (문서에 값이 없어 정함. 보고서 research/monster-retune.md에도 같은 번호로 적는다)
  A1  실력 프로필 (약함 / 보통 / 숙련): 조준 명중 0.60 / 0.75 / 0.85, 몬스터 공격 접촉(막기·피하기 실패) 0.80 / 0.60 / 0.45,
      범위 효과에 남는 확률 0.65 / 0.50 / 0.35, 방 시간 배수 1.3 / 1.0 / 0.8. (v1 A1, A3과 민감도 값)
  A2  공격 가동률 0.60 (전투 시간 중 실제로 휘두르는 몫), 몬스터 가동률 0.75, 동시에 제대로 휘두르는 근접 인원 2.5명 (v1 A2, A4, A23)
  A3  표적 가중치 파이터 3 : 클레릭 2 : 로그 1. 원거리 공격(스톤 골렘의 역장 화살)은 고르게 고른다. 쓰러진 사람은 치지 않는다 (v1 A7)
  A4  파티 1인 F, 2인 F+C, 3인 F+R+C, 4인 F+R+C+F. 직업 고정 능력치와 자동 능력치 상승(02 3.2), 평균 HP
  A5  장비: 상점에 체인 메일보다 좋은 갑옷이 없다(06 6.1). 1·2티어는 시작 장비. 3티어는 던전에서 얻은 +1 무기와 AC +1 물건
      (보호의 망토, +1 방패 등)을 모두 하나씩 가졌다고 본다
  A6  물약(1인): 1티어 치료 물약 1, 2티어 치료 물약 2, 3티어 치료 물약 2 + 상급 1. 소생용 다이아몬드: 3티어 파티만 1개
  A7  클레릭 정책: 클레릭은 뒤에서 신성한 불길을 쓴다(근접 몰림에 들지 않는다). 언데드 2마리 이상이거나 XP 450 이상 언데드가
      있으면 언데드 퇴치(9m 안 80%), 종착점 몫으로 1회는 남긴다. 퇴치된 언데드는 다른 적이 모두 쓰러질 때까지 빠져 있다가
      (지속 시간이 끝나면 그 전에) 돌아와 싸운다. 보스 방 앞에서는 짧은 휴식이 남았으면 쉬고 HP 80%까지 치료한다.
      L1~4는 XP 100 이상 싸움에 축복,
      L5부터 4인 XP 400 이상 싸움에 영혼 수호자(적의 60%가 범위 안, 집중이 끊길 때까지 다음 싸움에도 유지).
      쓰러진 사람에게 치유의 말(둘 이상이면 L5부터 대량 치유의 말). 싸움 사이 상처 치료로 HP 50%까지. L7부터 원정 시작에
      4레벨 슬롯 모두로 죽음 방비(파이터 > 클레릭 > 로그). L9부터 보스에게 화염 기둥(몬스터가 범위를 피할 확률 50%)
  A8  보조손 단검은 6초에 1회(연타는 보너스 행동 쿨다운만 쓰지 않음). 로그의 교활한 일격은 피해와 효과를 맞바꾼다고 보고 뺐다
  A9  파이터의 약화(롱소드): 파이터가 친 몬스터의 다음 공격 1회는 튕김을 두 번 굴린다. 행동 쇄도는 4인 XP 450 이상 싸움 시작에
  A10 시간(초): 방 9(x 실력 배수), 물건 1.0, 추가 인원 줍기 효율 0.7, 물건 40/35/30(악마의 항문 절반), 전투 뒤처리 10, 함정 5,
      위층으로 걸어 올라가기 층당 20, 종착점 귀환 10, 짧은 휴식 30, 숨까지 여유 30. (경제 시뮬레이션 v2 B1과 같다)
      정리 비율 x는 계획용 예상 전투 시간(EST_FIGHT, EST_BOSS)으로 숨 안에 들어오는 가장 큰 값을 고른다
  A11 원정 계획: 1·2티어는 종착점까지 다 털고 귀환. 3티어 "돈 원정"은 1~2층만 털고 걸어 나온다. 3티어 "왕 원정"은 급하게
      (방 35%, 무리 50%, 함정 50%) 3층까지 가서 왕과 싸운다. (경제 시뮬레이션 v2 B2, B12)
  A12 납골 회랑의 관에서 일어나는 미라·와이트 층당 1.5 (v1 A14). 퍼플 웜은 왕 원정의 3층에서 25% 확률로 만난다(큰 소리에만 온다)
  A13 후퇴: 반 이상 쓰러짐, 2명 사망(1~2인은 1명), 또는 회복 없이 HP 35% 미만이면 걸어 나간다. 걸어 나가는 길은 안전하다고 본다.
      한 싸움이 180초를 넘으면 교착으로 보고 물러난다 (v1 A18, A19)
  A14 함정: 발견 = 파티 최고 수동 지각(지각 숙련 없음) >= 숨김 DC, 아니면 25%는 살피기(d20)로 찾는다. 바위·천장은 발동자 말고도
      50%씩 맞는다. 맞은 사람은 범위 회피 확률로 피한다 (v1 A15 개정)
  A15 아군 오사: 휘두름의 2%가 옆 동료를 친다. 로비 기본 50% 피해 (04 10장)
  A16 고스트 빙의: 36초마다, 준비 1초(접촉 확률로 피함). 빙의된 몸이 10 피해를 받거나 지속 시간이 끝나거나 언데드 퇴치로 풀림.
      1인은 6초 기절(CHA) (07 12.1)
  A17 재생(갑옷 수호자)도 인원 HP 계수를 따른다
  A18 스톤 골렘의 둔화: 이동 속도 1/3 감소에 더해 공격·주문 동작 시간 1.5배(출력 x2/3), 범위 효과에 남는 확률 +0.15
      (07 13.1이 "재조정 때 정한다"고 남긴 부분. 초기값)
  A19 아우렌 왕의 모래 회오리(맞으면 AC +2와 순간이동)와 클레이 골렘의 폭주는 모델에 넣지 않았다
"""
import argparse
import math
import random
import sys
from functools import lru_cache

# ----------------------------------------------------------------------------- knobs
SKILL = {'weak': dict(aim=.60, contact=.80, aoe=.65, time=1.3),
         'average': dict(aim=.75, contact=.60, aoe=.50, time=1.0),
         'skilled': dict(aim=.85, contact=.45, aoe=.35, time=0.8)}
SKILL_KO = {'weak': '약함', 'average': '보통', 'skilled': '숙련'}
AIM, CONTACT, AOE, TMULT = .75, .60, .50, 1.0
UPTIME, M_UPTIME, CROWD, SG_COVER, TURN_COVER, MON_DODGE = .60, .75, 2.5, .60, .80, .50
AGGRO = dict(F=3.0, C=2.0, R=1.0)
FF_RATE, FF_PCT = .02, .5
PARTY = {1: 'F', 2: 'FC', 3: 'FRC', 4: 'FRCF'}
CLS = dict(F='파이터', R='로그', C='클레릭')
DT, CAP, BLEED, STAND = 0.5, 180.0, 30.0, 20.0
ROOM_S, LOOT_S, LOOT_PAR, FIGHT_OH, TRAP_S = 9.0, 1.0, .7, 10.0, 5.0
RETURN_S, RECALL_S, SHORT_REST_S, SAFETY = 20.0, 10.0, 30.0, 30.0
ITEMS = {1: 40, 2: 35, 3: 30}
GN, TN = {1: 3, 2: 4, 3: 5}, {1: 2, 2: 3, 3: 4}
EST_FIGHT, EST_BOSS = {1: 5.0, 2: 8.0, 3: 15.0}, {1: 10.0, 2: 15.0, 3: 30.0}   # 계획용 예상 전투 시간 (재조정 값으로 잰 평균)
TUN = {1: dict(name='품삯 굴', gmul=1.0, tmul=1.0, timer=720, hide=(10, 15), tdmg=1.0, rooms=(8, 10, 12), items=1.0),
       2: dict(name='송장 창고', gmul=1.25, tmul=1.0, timer=720, hide=(13, 16), tdmg=1.5, rooms=(8, 10, 12), items=1.0),
       3: dict(name='악마의 항문', gmul=1.0, tmul=1.5, timer=360, hide=(15, 18), tdmg=2.5, rooms=(4, 5, 6), items=0.5)}
BAND = {1: (1, 3), 2: (4, 6), 3: (7, 10)}
SCALE = {1: dict(cnt=.25, hp=.35, dmg=.4), 2: dict(cnt=.5, hp=.6, dmg=.65), 3: dict(cnt=.75, hp=.8, dmg=.85),
         4: dict(cnt=1., hp=1., dmg=1.)}
SLOTS = {1: [2], 2: [3], 3: [4, 2], 4: [4, 3], 5: [4, 3, 2], 6: [4, 3, 3], 7: [4, 3, 3, 1], 8: [4, 3, 3, 2],
         9: [4, 3, 3, 3, 1], 10: [4, 3, 3, 3, 2]}
POTIONS = {1: ['2d4+2'], 2: ['2d4+2', '2d4+2'], 3: ['2d4+2', '2d4+2', '4d4+4']}
DIAMONDS = {1: 0, 2: 0, 3: 1}
RUSH = dict(rooms=.35, groups=.5, traps=.5)
WORM_P, COFFIN = .25, 1.5
XP_CR = {'0': 10, '1/8': 25, '1/4': 50, '1/2': 100, '1': 200, '2': 450, '3': 700, '4': 1100, '5': 1800, '6': 2300,
         '7': 2900, '8': 3900, '9': 5000, '10': 5900, '11': 7200, '12': 8400, '13': 10000, '14': 11500, '15': 13000}
AB = ('STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA')


def set_skill(sk):
    global AIM, CONTACT, AOE, TMULT
    s = SKILL[sk]
    AIM, CONTACT, AOE, TMULT = s['aim'], s['contact'], s['aoe'], s['time']


# ----------------------------------------------------------------------------- dice
@lru_cache(None)
def parse(expr):
    dice, flat = [], 0
    for term in expr.split('+'):
        if 'd' in term:
            a, b = term.split('d')
            dice.append((int(a or 1), int(b)))
        elif term:
            flat += int(term)
    return tuple(dice), flat


def davg(dice):
    return sum(a * (b + 1) / 2 for a, b in dice)


def eavg(expr, crit=0.05):
    dice, flat = parse(expr)
    return davg(dice) * (1 + crit) + flat


def roll(dice, rng, k=1):
    r = rng.random
    return sum(int(r() * b) + 1 for a, b in dice for _ in range(a * k))


def rollx(expr, rng):
    dice, flat = parse(expr)
    return roll(dice, rng) + flat


def bounce(ac):
    return min(max(ac - 10, 0) * 0.05, 0.75)


def d20(rng):
    return int(rng.random() * 20) + 1


def death_save_nat20(rng):
    """선택 사망 내성(03 5장): 3성공/3실패 전에 자연 20이 나오면 True"""
    s = f = 0
    while s < 3 and f < 3:
        r = d20(rng)
        if r == 20:
            return True
        if r == 1:
            f += 2
        elif r >= 10:
            s += 1
        else:
            f += 1
    return False


def dur(base, mod, half):
    """03 3.1: 보정 +1마다 10% 짧게(음수면 길게), 숙련(또는 마법 저항)이면 절반"""
    return base * max(0.2, 1 - 0.1 * mod) * (0.5 if half else 1.0)


# ----------------------------------------------------------------------------- monsters
def ch(per, *atks):
    return (per, list(atks))


def two(wind, rest, k=2):
    """'k연타 뒤 rest초 쉼'의 한 대당 주기 = (k x 준비 + 쉼) / k"""
    return (k * wind + rest) / k


def mon(name, tier, cr, ac, hp, chans, ab, saves='', sp='', **kw):
    return dict(n=name, tier=tier, cr=cr, xp=XP_CR[cr], ac=ac, hp=hp, ch=chans, ab=dict(zip(AB, ab)),
                saves=set(saves.split()), sp=set(sp.split()), **kw)


# 07의 지금 값 (SRD 5.2). 1티어는 재조정 대상이 아니다. 좀비·구울·그림자는 송장 창고에만 나온다.
MON_SRD = {
    'gob_minion': mon('고블린 졸개', 1, '1/8', 12, 7, [ch(1.8, ('1d4+2', None))], (-1, 2, 0, 0, -1, -1), sp='flee'),
    'gob_warrior': mon('고블린 전사', 1, '1/4', 15, 10, [ch(2.0, ('1d6+2', None))], (-1, 2, 0, 0, -1, -1), sp='flee'),
    'gob_boss': mon('고블린 두목', 1, '1', 17, 21, [ch(two(.6, 1.5), ('1d6+2', None))], (0, 2, 0, 0, -1, 0)),
    'kobold': mon('코볼드 전사', 1, '1/8', 14, 7, [ch(1.8, ('1d4+2', None))], (-2, 2, -1, -1, -2, -1), sp='flee pack'),
    'skeleton': mon('스켈레톤', 1, '1/4', 14, 13, [ch(2.2, ('1d6+3', None))], (0, 3, 2, -2, -1, -3), sp='undead vuln_b'),
    'mimic': mon('미믹', 1, '2', 12, 58, [ch(2.5, ('1d8+3+1d8', None), ('1d8+3+1d8', 'grab13'))], (3, 1, 2, -3, 1, -1)),
    'anim_armor': mon('애니메이티드 아머', 1, '1', 18, 33, [ch(two(.7, 1.5), ('1d6+2', None))], (2, 0, 1, -5, -4, -5),
                      sp='construct'),
    'rug': mon('러그 오브 스머더링', 1, '2', 12, 27, [], (3, 2, 0, -5, -4, -5), sp='wrap construct'),
    'cube': mon('젤라틴 큐브', 1, '2', 6, 63, [ch(3.0, ('3d6+2', None), ('3d6', 'engulf'))], (2, -4, 5, -5, -2, -5)),
    'zombie': mon('좀비', 2, '1/4', 8, 15, [ch(2.5, ('1d8+1', None))], (1, -2, 3, -4, -2, -3), 'WIS', 'undead fort'),
    'ghoul': mon('구울', 2, '1', 12, 22, [ch(1.8, ('1d6+2+1d6', None), ('1d4+2', 'para'))], (1, 2, 0, -2, 0, -2),
                 sp='undead', para=3.0),
    'shadow': mon('그림자', 2, '1/2', 12, 27, [ch(2.0, ('1d6+2', 'str'))], (-2, 2, 1, -2, 0, -1), sp='undead vuln_rad'),
    'ghast': mon('가스트', 2, '2', 13, 36, [ch(1.8, ('1d8+3+2d8', None), ('2d6+3', 'para'))], (3, 3, 0, 0, 0, -1),
                 sp='undead', para=3.0),
    'wight': mon('와이트', 2, '3', 14, 82, [ch(two(.6, 1.5), ('1d8+2+1d8', None), ('1d8+2+1d8', None), ('1d8+2', 'drain'))],
                 (2, 2, 3, 0, 1, 2), sp='undead'),
    'mummy': mon('미라', 2, '3', 11, 58, [ch(two(.9, 1.5), ('1d10+3+3d6', 'rot')), ch(6.0, (None, 'glare'))],
                 (3, -1, 2, -2, 1, 1), 'WIS', 'undead', glare=3.0),
    'mino_skel': mon('거인 해골', 2, '2', 12, 45, [ch(2.5, ('2d10+4', None), ('2d6+4', None))], (4, 0, 2, -2, -1, -3),
                     sp='undead vuln_b charge'),
    'ogre_zombie': mon('오거 좀비', 2, '2', 8, 85, [ch(3.0, ('2d8+4', None))], (4, -2, 4, -4, -2, -3), 'WIS', 'undead fort'),
    'specter': mon('스펙터', 2, '1', 12, 22, [ch(2.0, ('3d6', 'drain'))], (-5, 2, 0, 0, 0, 0), sp='undead resist_w'),
    'ghost': mon('고스트', 2, '4', 11, 45, [ch(two(.6, 1.5), ('3d10+3', None))], (-2, 1, 0, 0, 1, 3), sp='undead possess',
                 poss=10.0),
    'wraith': mon('레이스', 2, '5', 13, 67, [ch(2.0, ('4d8+3', 'drain'))], (-2, 3, 3, 1, 2, 2), sp='undead raise'),
    'vamp_spawn': mon('뱀파이어 스폰', 2, '5', 16, 90, [ch(two(.4, 1.2), ('2d4+3', 'grab13'), ('1d4+3+3d6', 'vbite'))],
                      (3, 3, 3, 0, 0, 1), 'DEX WIS', 'undead'),
    'pudding': mon('블랙 푸딩', 3, '4', 7, 68, [ch(2.5, ('4d6+3', 'corrode'))], (3, -3, 3, -5, -2, -5),
                   sp='split imm_slash corr_body'),
    'roper': mon('로퍼', 3, '5', 20, 93, [ch(3.0, (None, 'tentacle')), ch(two(.6, 2.0), ('3d8+4', 'bite'))],
                 (4, -1, 3, -2, 3, -2), grab_dc=14),
    'guardian': mon('갑옷 수호자', 3, '7', 17, 142, [ch(two(.7, 1.5), ('2d6+4+2d6', None))], (4, -1, 4, -2, 0, -4),
                    sp='regen construct', regen=10),
    'clay_golem': mon('클레이 골렘', 3, '9', 14, 123, [ch(two(.9, 2.0), ('1d10+5+1d12', 'acidmax'))], (5, -1, 4, -4, -1, -5),
                      sp='resist_w mr construct haste'),
    'stone_golem': mon('스톤 골렘', 3, '10', 18, 220, [ch(two(1.0, 2.0), ('2d8+6+2d8', None))], (6, -1, 5, -4, 0, -5),
                       sp='mr slow construct', slow=18.0),
    'red_dragon': mon('영 레드 드래곤', 3, '10', 18, 178, [ch(two(.6, 1.5, 3), ('2d6+6+1d6', None))], (6, 0, 5, 2, 0, 4),
                      'DEX WIS', 'breath', breath='16d6', breath_cd=18.0),
    'purple_worm': mon('퍼플 웜', 3, '15', 18, 247, [ch(2.5, ('3d8+9', 'swallow'), ('2d6+9+10d6', None))],
                       (9, -2, 6, -5, -1, -3), 'CON WIS', swallow='5d6'),
    'mummy_lord': mon('아우렌 왕(머미 로드)', 3, '15', 17, 187, [ch(2.0, ('2d10+4+3d6', 'rot'))], (4, 0, 3, 0, 4, 3),
                      'CON INT WIS CHA', 'undead lord mr', la=4, glare='6d6+4', bolt='6d6+4', harm='14d6', plague='4d10',
                      lres=3, fright=3.0, glare_share=1 / 3),
}

# 재조정 값 (research/monster-retune.md). 바뀐 필드만 적는다. 모두 초기값 (SRD 5.2 수정).
NEW = {
    # 2티어 (송장 창고, 레벨 4~6)
    'ghast': dict(hp=50, ch=[ch(1.6, ('1d8+3+2d8', None), ('2d6+3', 'para'))]),
    'wight': dict(ch=[ch(two(.6, 1.2), ('1d8+3+1d8', None), ('1d8+3+1d8', None), ('1d6+2', 'drain'))]),
    'mummy': dict(hp=85),
    'mino_skel': dict(hp=85, ch=[ch(2.4, ('2d10+4', None), ('2d6+4', None))]),
    'ogre_zombie': dict(hp=130, ch=[ch(2.8, ('2d10+4', None))]),
    'specter': dict(hp=30, ch=[ch(1.8, ('2d6', 'drain'))]),
    'ghost': dict(hp=100, ch=[ch(two(.6, 1.8), ('3d10+3', None))]),
    'wraith': dict(hp=130, ch=[ch(1.8, ('2d8+3', 'drain'))]),
    'vamp_spawn': dict(hp=130, ch=[ch(two(.4, 1.5), ('2d4+3', 'grab13'), ('1d4+3+2d6', 'vbite'))]),
    # 3티어 (악마의 항문, 레벨 7~10)
    'pudding': dict(hp=140, ch=[ch(1.6, ('7d6+8', 'corrode'))]),
    'roper': dict(hp=150, ac=18, ch=[ch(2.2, (None, 'tentacle')), ch(two(.6, 1.0), ('5d8+10', 'bite'))]),
    'guardian': dict(hp=200, ch=[ch(two(.7, 0.8), ('3d8+6+2d6', None))]),
    'clay_golem': dict(hp=220, ch=[ch(two(.9, 0.8), ('3d10+10+1d12', 'acidmax'))]),
    'stone_golem': dict(ac=17, hp=280, ch=[ch(two(1.0, 0.6), ('5d8+10+2d8', None), ('6d10', 'ranged'))]),
    'red_dragon': dict(hp=230, ch=[ch(two(.6, 0.7, 3), ('3d8+10+1d6', None))], breath='14d6', breath_cd=15.0),
}
KING_NEW = dict(hp=380, fist='2d10+8+3d6', per=1.6)    # C2 (초기값). v2 값은 2d10+4+3d6. HP와 박자는 그대로
TOMB_REST = True                                       # C1


def set_king(k):
    NEW['mummy_lord'] = dict(hp=k['hp'], ch=[ch(k['per'], (k['fist'], 'rot'))])


set_king(KING_NEW)
MON = MON_SRD


def build_new():
    out = {}
    for k, v in MON_SRD.items():
        d = dict(v, **NEW.get(k, {}))
        d['xp'] = XP_CR[d['cr']]
        out[k] = d
    return out


# ----------------------------------------------------------------------------- encounters (07 11~13장, 08)
GROUPS_SRD = {  # key: (이름, {몬스터: 4인 기준 마리 수}, 종류)  g 무리, s 단독, b 보스 방(우두머리는 1)
    'gob_scout': ('고블린 정찰조', {'gob_minion': 3}, 'g'),
    'gob_guard': ('고블린 경비조', {'gob_minion': 2, 'gob_warrior': 1}, 'g'),
    'gob_hunt': ('고블린 사냥조', {'gob_minion': 2, 'gob_warrior': 2}, 'g'),
    'kob_trap': ('코볼드 함정꾼', {'kobold': 3}, 'g'),
    'kob_trade': ('코볼드 장사 무리', {'kobold': 2}, 'g'),
    'skel_patrol': ('스켈레톤 순찰조', {'skeleton': 2}, 'g'),
    'skel_grave': ('묘지기', {'skeleton': 4}, 'g'),
    'mimic': ('미믹', {'mimic': 1}, 's'),
    'armor': ('갑옷 경비', {'anim_armor': 2}, 'g'),
    'rug': ('러그', {'rug': 1}, 's'),
    'cube': ('젤라틴 큐브', {'cube': 1}, 's'),
    'boss1': ('[종착] 고블린 두목 방', {'gob_boss': 1, 'gob_warrior': 2, 'gob_minion': 2}, 'b'),
    'ghoul_pack': ('구울 무리', {'ghoul': 2}, 'g'),
    'zombie_pack': ('좀비 무리', {'zombie': 3}, 'g'),
    'shadows': ('그림자', {'shadow': 1.5}, 'g'),
    'ghast_pack': ('가스트 무리', {'ghast': 1, 'ghoul': 2}, 'g'),
    'wight_pack': ('와이트 무리', {'wight': 1, 'zombie': 3}, 'g'),
    'mummy_pack': ('미라 무리', {'mummy': 2}, 'g'),
    'mino': ('거인 해골', {'mino_skel': 1, 'skeleton': 2}, 'g'),
    'ogre_z': ('오거 좀비', {'ogre_zombie': 1}, 's'),
    'specter_pack': ('스펙터 무리', {'specter': 3}, 'g'),
    'ghost': ('고스트', {'ghost': 1}, 's'),
    'wraith': ('레이스', {'wraith': 1}, 's'),
    'vamp': ('뱀파이어 스폰', {'vamp_spawn': 1.5}, 'g'),
    'coffin': ('관에서 일어난 미라/와이트', {'mummy': 1}, 's'),
    'boss2': ('[종착] 왕실 납골당', {'wraith': 1, 'wight': 2, 'mummy': 2}, 'b'),
    'pudding_pack': ('블랙 푸딩 무리', {'pudding': 2}, 'g'),
    'roper_pack': ('로퍼 무리', {'roper': 2}, 'g'),
    'guardian_pack': ('갑옷 수호자', {'guardian': 2}, 'g'),
    'clay': ('클레이 골렘', {'clay_golem': 1}, 's'),
    'stone': ('스톤 골렘', {'stone_golem': 1}, 's'),
    'dragon': ('영 레드 드래곤', {'red_dragon': 1}, 's'),
    'worm': ('퍼플 웜', {'purple_worm': 1}, 's'),
    'boss3': ('[종착] 아우렌 왕의 무덤', {'mummy_lord': 1, 'guardian': 2}, 'b'),
}
GROUPS_NEW = {   # 바뀐 무리 (4인 기준)
    'ghoul_pack': ('구울 무리', {'ghoul': 3}, 'g'),
    'zombie_pack': ('좀비 무리', {'zombie': 4}, 'g'),
    'shadows': ('그림자', {'shadow': 2}, 'g'),
    'vamp': ('뱀파이어 스폰', {'vamp_spawn': 1}, 'g'),
    'boss2': ('[종착] 왕실 납골당', {'wraith': 1, 'wight': 1, 'mummy': 1}, 'b'),
    'boss3': ('[종착] 아우렌 왕의 무덤', {'mummy_lord': 1, 'guardian': 1}, 'b'),
}
GROUPS = GROUPS_SRD
LEADER = {'boss1': 'gob_boss', 'boss2': 'wraith', 'boss3': 'mummy_lord'}
HOSTILE = {'gob_scout': .7, 'gob_guard': .7, 'gob_hunt': .7, 'kob_trap': .4, 'kob_trade': 0.0}
FLOORS = {  # 07 11.2
    1: {1: ['gob_scout', 'gob_guard', 'kob_trap', 'kob_trade', 'skel_patrol'],
        2: ['gob_scout', 'gob_guard', 'gob_hunt', 'kob_trap', 'kob_trade', 'skel_patrol', 'skel_grave'],
        3: ['gob_guard', 'gob_hunt', 'kob_trap', 'kob_trade', 'skel_grave', 'armor', 'rug', 'cube']},
    2: {1: ['ghoul_pack', 'zombie_pack', 'shadows', 'ghast_pack', 'wight_pack'],
        2: ['ghoul_pack', 'shadows', 'ghast_pack', 'wight_pack', 'mummy_pack', 'mino', 'ogre_z', 'specter_pack', 'ghost'],
        3: ['ghast_pack', 'wight_pack', 'mummy_pack', 'mino', 'ogre_z', 'specter_pack', 'ghost', 'wraith', 'vamp']},
    3: {1: ['pudding_pack', 'roper_pack', 'guardian_pack', 'clay'],
        2: ['pudding_pack', 'roper_pack', 'guardian_pack', 'clay', 'stone', 'dragon'],
        3: ['pudding_pack', 'roper_pack', 'guardian_pack', 'stone', 'dragon']},
}
EXTRA = {(1, 2): [('mimic', 0.5)], (1, 3): [('mimic', 1.5)], (2, 1): [('coffin', COFFIN)],
         (2, 2): [('coffin', COFFIN)], (2, 3): [('coffin', COFFIN)]}
BOSS = {1: 'boss1', 2: 'boss2', 3: 'boss3'}
MILESTONE = {1: 100, 2: 2000, 3: 10000}


def use_stats(name):
    global MON, GROUPS
    if name == 'srd':
        MON, GROUPS = MON_SRD, GROUPS_SRD
    else:
        MON, GROUPS = build_new(), dict(GROUPS_SRD, **GROUPS_NEW)


def members(g, n, rng):
    """[(몬스터, 이 몬스터 한 마리의 파티 XP 몫)]. 07 2장: 종류마다 확률 반올림, 무리마다 최소 1, 보스는 1"""
    _, comp, kind = GROUPS[g]
    if g == 'coffin':
        comp = {rng.choice(['mummy', 'wight']): 1}
    cnt = {}
    for k, c4 in comp.items():
        if kind == 's' or (kind == 'b' and k == LEADER[g]):
            x = c4
        else:
            x = c4 * SCALE[n]['cnt']
        cnt[k] = int(x) + (rng.random() < x - int(x))
    if not sum(cnt.values()):
        k = next(iter(comp))
        cnt[k] = 1
    out = []
    for k, c in cnt.items():
        if c:
            out += [(k, MON[k]['xp'] * comp[k] / c / 4)] * c
    return out


def group_xp4(g):
    """4인 기준 무리 XP를 4로 나눈 값 (파티 XP에 더하는 양, 10 6.3)"""
    _, comp, _ = GROUPS[g]
    if g == 'coffin':
        return (MON['mummy']['xp'] + MON['wight']['xp']) / 2 / 4
    return sum(MON[k]['xp'] * c for k, c in comp.items()) / 4


# ----------------------------------------------------------------------------- players (02)
def md(x):
    return (x - 10) // 2


def pb(l):
    return 2 if l <= 4 else 3 if l <= 8 else 4


def make_pc(c, l, T):
    P, mag = pb(l), (1 if T == 3 else 0)
    if c == 'F':   # STR -> CON, ASI L6, L8 (02 3.2, 6장)
        ab = dict(STR=15 if l < 6 else 17 if l < 8 else 19, DEX=13, CON=14, INT=8, WIS=12, CHA=10)
        hp = 12 + (l - 1) * 8
        x = dict(ac=19 + mag, die=8, per=0.8 * (2 / 3 if l >= 4 else 1), flat=md(ab['STR']) + mag,
                 crit=20 if l < 3 else 19 if l < 7 else 18, prof={'STR', 'CON'}, dt='S', sneak=0, hd=10, ath=2)
    elif c == 'R':   # DEX -> CHA, ASI L4, L8, L10
        ab = dict(STR=8, DEX=15 if l < 4 else 17 if l < 8 else 19 if l < 10 else 20, CON=13, INT=12, WIS=10,
                  CHA=14 if l < 10 else 15)
        hp = 9 + (l - 1) * 6
        x = dict(ac=11 + md(ab['DEX']) + mag, die=6, per=0.6, flat=md(ab['DEX']) + mag, crit=20, prof={'DEX', 'INT'},
                 dt='P', sneak=(l + 1) // 2, hd=8, ath=0)
    else:   # WIS -> CON, ASI L4, L8
        ab = dict(STR=13, DEX=10, CON=14, INT=8, WIS=15 if l < 4 else 17 if l < 8 else 19, CHA=12)
        hp = 10 + (l - 1) * 7
        x = dict(ac=18 + mag, die=6, per=0.6, flat=md(ab['STR']) + mag, crit=20, prof={'WIS', 'CHA'}, dt='B', sneak=0,
                 hd=8, ath=0)
    p = dict(c=c, l=l, T=T, ab=ab, maxhp=hp, hp=hp, P=P, **x)
    p['mod'] = {a: md(v) for a, v in ab.items()}
    p['pp'] = 10 + md(ab['WIS'])   # 고정 기술에 지각 숙련이 없다 (02 5장)
    return p


def fresh(c, l, T):
    p = make_pc(c, l, T)
    cd = (0 if l < 2 else 2 if l < 6 else 3) if c == 'C' else 0
    sw = (2 if l < 4 else 3 if l < 10 else 4) if c == 'F' else 0
    p.update(st='ok', slots=list(SLOTS[l]) if c == 'C' else [], cd=cd, cd0=cd, sw=sw, sw0=sw,
             surge=1 if (c == 'F' and l >= 2) else 0, indom=1 if (c == 'F' and l >= 8) else 0,
             pots=list(POTIONS[T]), hdl=l, STR=p['ab']['STR'], corr=0, rot=False, ward=False, sg=False, blessing=False,
             dia=0)
    reset_fight(p)
    return p


def reset_fight(p):
    p.update(bl=False, para=-1.0, pimm=-1.0, fright=-1.0, slow=-1.0, busy=-1.0, ba=-1.0, ud=-1.0, bleed=0.0, up=0.0,
             swal=None, eng=None, wrap=None, grap=None, poss=-1.0, pdmg=0.0, dot=0.0, gesc=0.0, ds=False, surge_t=-1.0,
             dead_t=None)


def pdur(p, base, ab):
    return dur(base, p['mod'][ab], ab in p['prof'])


def mdur(m, base, ab, spell=False):
    d = m['d']
    return dur(base, d['ab'][ab], ab in d['saves'] or (spell and 'mr' in d['sp']))


def wmult(p, sp, dt):
    if 'imm_slash' in sp and dt == 'S':
        return 0.0
    f = 0.5 if 'resist_w' in sp else 1.0
    return f * (2.0 if 'vuln_b' in sp and dt == 'B' else 1.0)


def melee_dps(p, ac, sp, mult=1.0):
    die, per, dt = p['die'], p['per'], p['dt']
    if p['c'] == 'F' and 'imm_slash' in sp:   # 베기 면역 푸딩에는 예비 메이스(1d6)로 바꾼다
        die, per, dt = 6, 0.6 * (2 / 3 if p['l'] >= 4 else 1), 'B'
    wm = wmult(p, sp, dt)
    if wm == 0:
        return 0.0
    sw = UPTIME / per * mult
    land = AIM * (1 - bounce(ac))
    pc = (21 - p['crit']) / 20
    d = sw * land * ((die + 1) / 2 * (1 + pc) + p['flat']) * wm
    p6 = 1 - (1 - land) ** max(sw * 6, 0.01)            # 6초 안에 한 번이라도 맞힐 확률
    if p['bl']:
        d += p6 * 2.5 / 6
    if p['c'] == 'R':
        d += p6 * p['sneak'] * 3.5 * (1 + pc) * wm / 6    # 은밀 공격 6초에 1회 (동료가 1.5m 안)
        d += UPTIME * land * 2.5 * wm / 6                 # 보조손 단검 6초에 1회 (A8)
    return d


def flame_dps(p, sp, mult=1.0):
    if p['c'] != 'C':
        return 0.0
    dmg = 4.5 * (2 if p['l'] >= 5 else 1) + (p['mod']['WIS'] if p['l'] >= 8 else 0)   # 강력한 주문 L8
    return UPTIME / 1.4 * mult * dmg * (2 if 'vuln_rad' in sp else 1)


def pc_dps(p, m, mult=1.0):
    if p['c'] == 'C':      # 클레릭은 뒤에서 신성한 불길을 쓴다 (A7)
        return flame_dps(p, m['d']['sp'], mult)
    return melee_dps(p, m['d']['ac'], m['d']['sp'], mult)


def is_melee(p):
    return p['c'] != 'C'


# ----------------------------------------------------------------------------- combat helpers
def heal(p, amt):
    if p['st'] == 'dead' or amt <= 0:
        return
    if p['rot']:
        amt *= 0.5
    if p['st'] in ('down', 'stable'):
        p['st'], p['hp'] = 'ok', 0
    p['hp'] = min(p['maxhp'], p['hp'] + amt)


def life_bonus(c, s):
    return 2 + s if c['l'] >= 3 else 0


def hw_amt(c, s, rng):      # 치유의 말: 2d4/슬롯 레벨 + WIS
    return roll(((2 * s, 4),), rng) + c['mod']['WIS'] + life_bonus(c, s)


def cw_avg(c, s):
    return 9 * s + c['mod']['WIS'] + life_bonus(c, s)


def cw_amt(c, s, rng):      # 상처 치료: 2d8/슬롯 레벨 + WIS
    return roll(((2 * s, 8),), rng) + c['mod']['WIS'] + life_bonus(c, s)


def take_slot(c, lo=1, keep=0, hi=9):
    if sum(c['slots']) - 1 < keep:
        return 0
    for i in range(lo - 1, min(hi, len(c['slots']))):
        if c['slots'][i] > 0:
            c['slots'][i] -= 1
            return i + 1
    return 0


def can_act(p, t):
    return (p['st'] == 'ok' and p['poss'] <= t and p['para'] <= t and p['swal'] is None and p['eng'] is None
            and p['wrap'] is None and p['busy'] <= t)


def drop_conc(c):
    c['sg'] = c['blessing'] = False


def kill(p, R, t):
    if p['st'] != 'dead':
        p['st'], p['dead_t'] = 'dead', t
        R['deaths'] += 1


def hurt_pc(p, dmg, R, t):
    if p['st'] != 'ok' or dmg <= 0:
        return
    p['hp'] -= dmg
    if p['c'] == 'C' and (p['sg'] or p['blessing']) and 10 + p['mod']['CON'] < max(10, int(dmg) // 2):
        drop_conc(p)    # 수동 집중 유지 (02 8.1)
        for q in R['party']:
            q['bl'] = False
    if p['hp'] <= 0:
        if p['ward']:   # 죽음 방비
            p['ward'], p['hp'] = False, 1
            return
        p['hp'], p['st'], p['bleed'] = 0, 'down', t + BLEED
        p['grap'] = p['eng'] = p['wrap'] = None
        p['poss'] = -1.0
        R['downs'] += 1
        if p['c'] == 'C':
            drop_conc(p)
            for q in R['party']:
                q['bl'] = False


def reduce_max(p, amt, R, t):
    p['maxhp'] -= amt
    if p['maxhp'] <= 0:
        kill(p, R, t)
    else:
        p['hp'] = min(p['hp'], p['maxhp'])


def control(p, t, R):
    """불굴(파이터 L8): 피할 수 없는 효과를 곧바로 떨쳐 낸다. True면 막았다"""
    if p['indom'] > 0:
        p['indom'] -= 1
        return True
    return False


def paralyze(p, until, R):
    p['para'] = max(p['para'], until)
    p['pimm'] = until + 10
    if p['c'] == 'C':
        drop_conc(p)


def hurt_mon(m, dmg, p, ms, R, rng):
    if dmg <= 0 or m['hp'] <= 0:
        return
    sp = m['d']['sp']
    if 'split' in sp and not m['split'] and m['hp'] >= 10 and m['hp'] - dmg <= m['max'] / 2 and m['hp'] - dmg > 0:
        m['split'] = True
        m['hp'] = (m['hp'] - dmg) / 2
        ms.append(dict(m, nxt=list(m['nxt']), ci=list(m['ci']), s={}, xp=0))
        return
    if m['turn'] > R['t']:
        m['turn'] = -1.0    # 퇴치된 언데드는 피해를 받으면 돌아온다
    for q in R['party']:
        if q['wrap'] is m:
            hurt_pc(q, dmg * 0.5, R, R['t'])
    m['hp'] -= dmg
    if m['hp'] <= 0:
        if 'fort' in sp and p is not None and d20(rng) + m['d']['ab']['CON'] >= 5 + int(p['die'] / 2 + 0.5 + p['flat']):
            m['hp'] = 1
            return
        m['hp'] = 0
        R['xp'] += m['xp']
        if 'flee' in sp:
            dead = sum(1 for x in ms if 'flee' in x['d']['sp'] and x['hp'] <= 0)
            if dead * 2 >= R['nflee']:
                for x in ms:
                    if 'flee' in x['d']['sp'] and x['hp'] > 0 and not x['gone']:
                        x['gone'] = True
                        R['xp'] += x['xp']


def swing(p, vis, ms, R, rng, t, mult):
    rem = DT
    for m in sorted(vis, key=lambda x: x['hp']):
        if m['hp'] <= 0 or m['gone']:
            continue
        rate = pc_dps(p, m, mult)
        if rate <= 0:
            continue
        use = min(rem, m['hp'] / rate)
        if 'corr_body' in m['d']['sp'] and is_melee(p):   # 부식 몸: 근접으로 치면 한 사람에게 6초에 1회 1d8 산
            if t >= p.get('acid_t', -1):
                p['acid_t'] = t + 6
                hurt_pc(p, max(1, int(roll(((1, 8),), rng) * R['dmgm'])), R, t)
        if p['c'] == 'F':
            m['sap'] = True
        hurt_mon(m, rate * use, p, ms, R, rng)
        rem -= use
        if rem <= 1e-9 or p['st'] != 'ok':
            return


def on_hit(tag, m, p, dmg, rng, R, t):
    d = m['d']
    if tag == 'para':
        if p['pimm'] <= t and not control(p, t, R):
            paralyze(p, t + pdur(p, d.get('para', 3.0), 'CON'), R)
    elif tag == 'rot':
        p['rot'] = True
    elif tag == 'drain':
        reduce_max(p, dmg, R, t)
        if p['st'] == 'dead' or p['st'] == 'down':
            p['drained_by'] = m
    elif tag == 'str':
        p['STR'] -= roll(((1, 4),), rng)
        if p['STR'] <= 0:
            kill(p, R, t)
    elif tag.startswith('grab'):
        if p['grap'] is None:
            p['grap'], p['gesc'], p['gdc'] = m, t + 6, int(tag[4:])
    elif tag == 'swallow':
        if p['grap'] is None:
            p['grap'], p['gesc'], p['gdc'] = m, t + 6, 19
            p['swal_t'] = t + 6
    elif tag == 'engulf':
        p['eng'], p['dot'] = m, t + 6
        hurt_pc(p, max(1, int(roll(((3, 6),), rng) * R['dmgm'])), R, t)
    elif tag == 'corrode':
        p['corr'] = min(p['corr'] + 1, max(0, p['ac'] - 10))
    elif tag == 'acidmax':
        reduce_max(p, 6.5 * R['dmgm'], R, t)


def mon_attack(m, e, tag, ms, R, rng, t):
    party = R['party']
    c = [p for p in party if p['st'] == 'ok' and p['swal'] is None and p['poss'] <= t and p['eng'] is None
         and p['wrap'] is None]
    if not c:
        return
    d = m['d']
    if tag == 'bite':
        c = [p for p in c if p['grap'] is m] or c
    if tag == 'vbite':
        g = [p for p in c if p['grap'] is m or p['para'] > t]
        if g:
            c = g
        else:
            e, tag = d['ch'][0][1][0]
    if tag == 'tentacle':   # 로퍼 촉수: 18m, 접촉 확률로 피한다. 맞으면 붙잡힘(중독), 끌어당긴다
        free = [p for p in c if p['grap'] is None]
        if free and rng.random() < M_UPTIME * CONTACT:
            p = rng.choice(free)
            p['grap'], p['gesc'], p['gdc'] = m, t + 6, d.get('grab_dc', 14)
        return
    if tag == 'ranged':   # 원거리 공격은 표적을 고르게 고른다 (A3)
        p, tag = rng.choice(c), None
    else:
        p = c[0] if len(c) == 1 else rng.choices(c, [AGGRO[q['c']] for q in c])[0]
    para = p['para'] > t
    if tag == 'glare':   # 미라의 무서운 눈길: 피할 수 없다 (07 12.1)
        if rng.random() < M_UPTIME and not control(p, t, R):
            p['fright'] = max(p['fright'], t + pdur(p, d.get('glare', 3.0), 'WIS'))
        return
    if tag == 'vbite':   # 붙잡혔거나 움직일 수 없는 대상, 피할 수 없다
        land = M_UPTIME
    else:
        b = bounce(p['ac'] - p['corr'])
        if m['sap']:
            b, m['sap'] = 1 - (1 - b) ** 2, False
        land = M_UPTIME * (1.0 if para else CONTACT) * (1 - b)
    if rng.random() >= land:
        return
    dice, flat = parse(e)
    nec = 0
    if tag == 'vbite':   # 물기의 사령 피해(마지막 주사위)만큼 최대 HP가 줄고 스폰이 회복한다
        nec, dice = max(1, int(roll(dice[-1:], rng) * R['dmgm'])), dice[:-1]
    adv = p['grap'] is not None or ('pack' in d['sp'] and
                                    sum(1 for x in ms if 'pack' in x['d']['sp'] and x['hp'] > 0 and not x['gone']) > 1)
    crit = rng.random() < (0.10 if para else 0.0975 if adv else 0.05)
    raw = roll(dice, rng, 2 if crit else 1) + flat
    if 'charge' in d['sp'] and not m['s'].get('charged'):
        m['s']['charged'] = True
        raw += roll(((2, 8),), rng)
    dmg = max(1, int(raw * R['dmgm'])) + nec
    if p['c'] == 'R' and p['l'] >= 4 and p['ud'] <= t and tag != 'vbite':   # 불가사의한 회피
        dmg, p['ud'] = dmg // 2, t + 6
    hurt_pc(p, dmg, R, t)
    if tag == 'vbite':
        reduce_max(p, nec, R, t)
        m['hp'] = min(m['max'], m['hp'] + nec)
    elif tag and p['st'] in ('ok', 'down'):
        on_hit(tag, m, p, dmg, rng, R, t)
    if p['st'] == 'dead' or (p['st'] == 'down' and p.get('drained_by') is m):
        R['killers'].append(m)


def aoe(R, rng, t, expr, act, evade=True, frac=1.0):
    """범위 효과: 범위에 남는 확률 AOE(둔화면 +0.15). 로그 회피(L8)는 맞아도 절반"""
    hit = []
    for p in act:
        if rng.random() < frac * min(0.95, AOE + (0.15 if p['slow'] > t else 0)):
            dmg = max(1, int(rollx(expr, rng) * R['dmgm']))
            if evade and p['c'] == 'R' and p['l'] >= 8:
                dmg //= 2
            hurt_pc(p, dmg, R, t)
            hit.append(p)
    return hit


def specials(m, ms, R, rng, t, cl):
    d, sp, s, party = m['d'], m['d']['sp'], m['s'], R['party']
    act = [p for p in party if p['st'] == 'ok' and p['swal'] is None and p['poss'] <= t]
    if 'regen' in sp:
        m['hp'] = min(m['max'], m['hp'] + d.get('regen', 10) * R['hpm'] / 6 * DT)
    if 'possess' in sp:
        body = s.get('body')
        if body is None and t >= s.get('pt', 2.0) and act and not m['hid']:
            s['pt'] = t + 36
            p = rng.choice(act)
            if rng.random() < M_UPTIME * CONTACT and not control(p, t, R):
                if R['n'] == 1:
                    paralyze(p, t + pdur(p, 6.0, 'CHA'), R)
                else:
                    p['poss'], p['pdmg'] = t + pdur(p, d.get('poss', 10.0), 'CHA'), 0.0
                    m['hid'], s['body'] = True, p
                    if p['c'] == 'C':
                        drop_conc(p)
        elif body is not None:
            if body['st'] != 'ok' or body['poss'] <= t or body['pdmg'] >= 10:
                body['poss'], m['hid'], s['body'] = -1.0, False, None
            elif cl is not None and cl is not body and can_act(cl, t) and cl['cd'] > 0:
                cl['cd'] -= 1
                cl['busy'] = t + 1.4
                body['poss'], m['hid'], s['body'] = -1.0, False, None
                m['turn'] = t + mdur(m, 30.0, 'WIS')
            else:
                tg = [q for q in act if q is not body]
                if tg:
                    hurt_pc(rng.choice(tg), melee_dps(body, 15, set()) * DT, R, t)
    if 'breath' in sp and t >= s.get('br', 3.0):
        s['br'] = t + d.get('breath_cd', 18.0)
        aoe(R, rng, t, d['breath'], act)
    if 'slow' in sp and t >= s.get('sl', 6.0):
        s['sl'] = t + 18
        for p in act:
            if rng.random() < AOE and not control(p, t, R):
                p['slow'] = max(p['slow'], t + pdur(p, d.get('slow', 18.0), 'WIS'))
    if 'haste' in sp and t >= s.get('ha', 4.0):
        s['ha'] = t + 18
        s['haste_end'] = t + 6
    if 'lord' in sp and act:
        la = d.get('la', 3)
        if t >= s.get('la_t', 1.0):
            s['la_t'] = t + 6.0 / la
            p = rng.choices(act, [AGGRO[q['c']] for q in act])[0]
            if rng.random() < d.get('glare_share', 1 / 3):
                if rng.random() < M_UPTIME:      # 눈길: 피할 수 없다
                    hurt_pc(p, max(1, int(rollx(d['glare'], rng) * R['dmgm'])), R, t)
                    if p['st'] == 'ok' and not control(p, t, R):
                        p['fright'] = max(p['fright'], t + pdur(p, d.get('fright', 3.0), 'WIS'))
            else:   # 부정 에너지 방출: 투사체, 보고 피한다
                if rng.random() < M_UPTIME * CONTACT * (1 - bounce(p['ac'] - p['corr'])):
                    hurt_pc(p, max(1, int(rollx(d['bolt'], rng) * R['dmgm'])), R, t)
        if d.get('harm') and not s.get('harm') and t >= 6.0:
            s['harm'] = True
            p = rng.choice(act)
            dmg = max(1, int(rollx(d['harm'], rng) * R['dmgm']))
            hurt_pc(p, dmg, R, t)
            if p['st'] != 'dead':
                reduce_max(p, dmg, R, t)
        if d.get('plague') and not s.get('pl') and t >= 9.0:
            s['pl'] = True
            aoe(R, rng, t, d['plague'], act, evade=False)
    if 'wrap' in sp and not s.get('wrap') and act:
        s['wrap'] = True
        p = rng.choice(act)
        p['wrap'], p['dot'] = m, t + 6


def dots(party, R, rng, t):
    for p in party:
        if p['st'] != 'ok':
            continue
        for key, dice, dc in (('eng', ((3, 6),), 12), ('wrap', ((2, 6),), 13)):
            src = p[key]
            if src is None:
                continue
            if src['hp'] <= 0 or src['gone']:
                p[key] = None
                continue
            if t < p['dot']:
                continue
            p['dot'] = t + 6
            hurt_pc(p, max(1, int((roll(dice, rng) + (3 if key == 'wrap' else 0)) * R['dmgm'])), R, t)
            if p['st'] == 'ok' and d20(rng) + p['mod']['STR'] + p['ath'] >= dc:
                p[key] = None
        sw = p['swal']
        if sw is not None:
            if sw['hp'] <= 0:
                p['swal'] = None
            elif t >= p['dot']:
                p['dot'] = t + 6
                hurt_pc(p, max(1, int(rollx(sw['d'].get('swallow', '5d6'), rng) * R['dmgm'])), R, t)
                if pc_dps(p, dict(d=dict(ac=10, sp=set()))) * 6 >= 30:   # 6초 안에 30 피해면 토해 낸다 (07 13.3)
                    p['swal'] = None
        g = p['grap']
        if g is not None:
            if g['hp'] <= 0 or g['gone']:
                p['grap'] = None
            elif 'swal_t' in p and t >= p['swal_t'] and g['k'] == 'purple_worm':
                del p['swal_t']
                p['grap'], p['swal'], p['dot'] = None, g, t + 6
            elif t >= p['gesc']:
                p['gesc'] = t + 6
                best = max(p['mod']['STR'] + p['ath'], p['mod']['DEX'] + (2 * p['P'] if p['c'] == 'R' else 0))
                if d20(rng) + best >= p.get('gdc', 13):
                    p['grap'] = None
                    p.pop('swal_t', None)


def spawn(k, rng, hpm, share):
    d = MON[k]
    hp = max(1, round(d['hp'] * hpm))
    return dict(k=k, d=d, hp=hp, max=hp, xp=share, gone=False, hid=False, split=False, turn=-1.0, sap=False,
                nxt=[rng.uniform(0.3, per) for per, _ in d['ch']], ci=[0] * len(d['ch']), s={})


def fight(party, mem, rng, n, big=False, boss=False):
    hpm, dmgm = SCALE[n]['hp'], SCALE[n]['dmg']
    ms = [spawn(k, rng, hpm, sh) for k, sh in mem]
    R = dict(t=0.0, downs=0, deaths=0, wipe=False, xp=0.0, stale=False, party=party, n=n, dmgm=dmgm, hpm=hpm,
             nflee=sum('flee' in m['d']['sp'] for m in ms), killers=[], revived=0)
    for p in party:
        reset_fight(p)
    xp4 = sum(m['xp'] for m in ms) * 4
    cl = next((p for p in party if p['c'] == 'C' and p['st'] == 'ok'), None)
    if cl is not None:
        und = [m for m in ms if 'undead' in m['d']['sp']]
        keep = 0 if boss else 1     # 종착점 몫으로 언데드 퇴치 1회를 남긴다 (A7)
        if cl['l'] >= 2 and cl['cd'] > keep and und and (len(und) >= 2 or max(m['d']['xp'] for m in und) >= 450):
            cl['cd'] -= 1
            for m in und:
                if rng.random() < TURN_COVER:
                    if 'lord' in m['d']['sp'] and m['s'].get('lres', m['d'].get('lres', 0)) > 0:
                        m['s']['lres'] = m['s'].get('lres', m['d'].get('lres', 0)) - 1     # 전설 저항
                        continue
                    m['turn'] = mdur(m, 30.0, 'WIS')
                    if cl['l'] >= 6:   # 언데드 그을리기
                        hurt_mon(m, roll(((cl['mod']['WIS'], 8),), rng), None, ms, R, rng)
        if cl['l'] >= 5:
            if not cl['sg'] and xp4 >= 400 and take_slot(cl, 3, keep=1):
                cl['sg'] = rng.random() >= 0.05            # 시전 주사위 자연 1 = 역류, 슬롯만 잃는다
        elif xp4 >= 100 and take_slot(cl, 1, keep=1, hi=1) and rng.random() >= 0.05:
            cl['blessing'] = True
            for q in ([q for q in party if q is not cl and q['st'] == 'ok'] + [cl])[:3]:
                q['bl'] = True
        if cl['l'] >= 9 and any('lord' in m['d']['sp'] for m in ms):
            while take_slot(cl, 5, hi=5):   # 화염 기둥: 화염 5d6(왕은 두 배) + 광휘 5d6
                for m in ms:
                    if 'lord' in m['d']['sp'] and rng.random() >= MON_DODGE:
                        hurt_mon(m, roll(((5, 6),), rng) * 2 + roll(((5, 6),), rng), None, ms, R, rng)
                cl['busy'] = cl['busy'] + 1.4 if cl['busy'] > 0 else 1.4
    if big:
        for p in party:
            if p['surge'] > 0:
                p['surge'] -= 1
                p['surge_t'] = 6.0
    pend, t = [], 0.0
    while True:
        R['t'] = t
        live = [m for m in ms if m['hp'] > 0 and not m['gone']]
        if not live:
            break
        if t >= CAP:
            R['stale'] = True
            break
        active = [m for m in live if m['turn'] <= t]
        if not active:          # 퇴치된 언데드만 남으면 쫓아가 친다 (A7)
            for m in live:
                m['turn'] = -1.0
            active = live
        for p in party:
            if p['st'] == 'down' and t >= p['bleed']:
                kill(p, R, t)
            elif p['st'] == 'stable' and t >= p['up']:
                p['st'], p['hp'] = 'ok', 1
        act = [p for p in party if p['st'] == 'ok' and p['poss'] <= t]
        if not act:
            rev = None
            for p in party:
                if p['st'] in ('down', 'stable') and not p['ds']:
                    p['ds'] = True
                    if death_save_nat20(rng):
                        rev = p
                        break
            if rev is not None:
                rev['st'], rev['hp'] = 'ok', 1
                continue
            for p in party:
                kill(p, R, t)
            R['wipe'] = True
            break
        for a in [a for a in pend if a[0] <= t]:
            pend.remove(a)
            _, h, q, kind = a
            if q['st'] != 'down':
                continue
            if kind == 'pot' and h['pots']:
                heal(q, rollx(h['pots'].pop(), rng))
            else:
                r = d20(rng)
                if r == 20 or (r != 1 and r + h['mod']['WIS'] + (h['P'] if h['c'] == 'C' else 0) >= 10):
                    q['st'], q['up'] = 'stable', t + STAND
                elif r == 1:
                    q['bleed'] = t + (q['bleed'] - t) / 2
        cl_ok = cl is not None and cl['st'] == 'ok' and cl['poss'] <= t
        downed = [q for q in party if q['st'] == 'down' and q['swal'] is None and not any(a[2] is q for a in pend)]
        if downed and cl_ok and can_act(cl, t) and cl['ba'] <= t and sum(cl['slots']):
            if len(downed) >= 2 and cl['l'] >= 5 and take_slot(cl, 3, hi=3):   # 대량 치유의 말
                cl['ba'], cl['busy'] = t + 6, t + 0.8
                if rng.random() >= 0.05:
                    for q in downed:
                        heal(q, roll(((2, 4),), rng) + cl['mod']['WIS'] + life_bonus(cl, 3))
            else:
                q = downed[0]
                s = take_slot(cl)
                cl['ba'], cl['busy'] = t + 6, t + 0.8
                if rng.random() >= 0.05:
                    heal(q, hw_amt(cl, s, rng))
            downed = [q for q in party if q['st'] == 'down' and q['swal'] is None and not any(a[2] is q for a in pend)]
        for q in downed:
            hs = [p for p in party if p is not q and can_act(p, t) and p is not cl]
            if hs:
                h = max(hs, key=lambda p: len(p['pots']))
                pot = bool(h['pots'])
                dt_ = 3.0 if pot else 2.0
                h['busy'] = t + dt_
                pend.append((t + dt_, h, q, 'pot' if pot else 'med'))
        if cl_ok and cl['l'] >= 5 and cl['dia'] > 0 and can_act(cl, t):     # 소생: 60초 안의 죽음
            for q in party:
                if q['st'] == 'dead' and q['dead_t'] is not None and t - q['dead_t'] <= 60 and q['swal'] is None \
                        and take_slot(cl, 3):
                    cl['dia'] -= 1
                    cl['busy'] = t + 1.4
                    q['st'], q['hp'], q['dead_t'] = 'ok', 1, None
                    R['deaths'] -= 1
                    R['revived'] += 1
                    break
        vis = [m for m in active if not m['hid']]
        poss = next((p for p in party if p['poss'] > t and p['st'] == 'ok'), None)
        melee_n = sum(1 for p in act if can_act(p, t) and is_melee(p))
        crowd = min(1.0, CROWD / max(1, melee_n))
        for p in act:
            if p['swal'] is not None:
                if p['para'] <= t:
                    hurt_mon(p['swal'], melee_dps(p, 10, set()) * DT, p, ms, R, rng)
                continue
            if not can_act(p, t):
                continue
            if p['c'] == 'F' and p['sw'] and p['hp'] < 0.4 * p['maxhp'] and p['ba'] <= t:
                p['sw'] -= 1
                p['ba'] = t + 6
                heal(p, roll(((1, 10),), rng) + p['l'])
            if p['hp'] < 0.25 * p['maxhp'] and p['pots']:
                heal(p, rollx(p['pots'].pop(), rng))
                p['busy'] = t + 1.0
                continue
            if p is cl and p['ba'] <= t and sum(p['slots']) > 1:
                low = [q for q in act if q['hp'] < 0.25 * q['maxhp']]
                if low:
                    q = min(low, key=lambda q: q['hp'] / q['maxhp'])
                    s = take_slot(p)
                    p['ba'], p['busy'] = t + 6, t + 0.8
                    if rng.random() >= 0.05:
                        heal(q, hw_amt(p, s, rng))
                    continue
            mult = ((2 / 3 if p['slow'] > t else 1.0) * (0.5 if p['fright'] > t else 1.0) *
                    (crowd if is_melee(p) else 1.0) * (2.0 if p['surge_t'] > t else 1.0))
            if poss is not None and poss is not p:
                if not (cl_ok and cl is not poss and cl['cd'] > 0):
                    dd = melee_dps(p, poss['ac'], set(), mult) * DT
                    poss['pdmg'] += dd
                    hurt_pc(poss, dd, R, t)
                    continue
            swing(p, vis, ms, R, rng, t, mult)
            if R['n'] > 1 and is_melee(p) and rng.random() < UPTIME / p['per'] * DT * FF_RATE * AIM:
                others = [q for q in act if q is not p and q['st'] == 'ok']
                if others:
                    q = rng.choice(others)
                    if rng.random() >= bounce(q['ac']):
                        hurt_pc(q, (roll(((1, p['die']),), rng) + p['flat']) * FF_PCT, R, t)
        if cl is not None and cl['sg'] and cl['st'] == 'ok' and cl['para'] <= t and cl['poss'] <= t:
            for m in vis:
                if m['hp'] > 0 and not m['gone']:
                    hurt_mon(m, 13.5 / 6 * SG_COVER * (2 if 'vuln_rad' in m['d']['sp'] else 1) * DT, None, ms, R, rng)
        for m in list(ms):
            if m['hp'] <= 0 or m['gone']:
                continue
            if m['turn'] > t or m['hid']:     # 빠져 있는 동안 공격이 밀리지 않는다
                m['nxt'] = [max(x, t + DT) for x in m['nxt']]
            if m['turn'] > t:
                continue
            if not m['hid']:
                hs = 2 / 3 if m['s'].get('haste_end', -1) > t else 1.0
                for i, (per, atks) in enumerate(m['d']['ch']):
                    while m['nxt'][i] <= t:
                        m['nxt'][i] += per * hs * (0.8 + 0.4 * rng.random())
                        e, tag = atks[m['ci'][i] % len(atks)]
                        m['ci'][i] += 1
                        mon_attack(m, e, tag, ms, R, rng, t)
            specials(m, ms, R, rng, t, cl)
        for m in R['killers']:   # 레이스의 원령 만들기: 죽은 인간형이 스펙터로 일어난다
            if 'raise' in m['d']['sp'] and 'specter' in MON:
                for p in party:
                    if p['st'] == 'dead' and not p.get('raised'):
                        p['raised'] = True
                        ms.append(spawn('specter', rng, hpm, 0))
        R['killers'] = []
        dots(party, R, rng, t)
        t += DT
    R['t'] = t
    for p in party:
        if p['st'] == 'down':
            if p['swal'] is not None and p['swal']['hp'] > 0:
                kill(p, R, t)
            else:
                p['st'] = 'stable'
        p.update(swal=None, eng=None, wrap=None, grap=None, poss=-1.0, bl=False)
        p.pop('swal_t', None)
    if cl is not None:
        cl['blessing'] = False
    return R


# ----------------------------------------------------------------------------- traps (08 5장, 8.0)
TRAPS = [  # key, 피해, 놓이는 곳(T, f)
    ('needle', '1d4', lambda T, f: True),
    ('pit', '', lambda T, f: True),
    ('net', '', lambda T, f: T == 1),
    ('pendulum', '2d6', lambda T, f: True),
    ('arrows', '1d6', lambda T, f: T in (1, 2)),
    ('flame', '2d6', lambda T, f: T in (1, 3)),
    ('oil', '', lambda T, f: T == 1),
    ('boulder', '2d6', lambda T, f: (T == 1 and f == 3) or T == 3),
    ('ceiling', '2d10', lambda T, f: f == 3 or T == 3),
    ('portcullis', '', lambda T, f: True),
    ('rotwall', '', lambda T, f: T in (2, 3)),
    ('false', '2d10', lambda T, f: f == 3),
    ('gas', '1d6', lambda T, f: T == 3),
]


def trap_cap(T, f):
    lv = BAND[T][0] + f - 1
    return 0.6 * sum(make_pc(c, lv, T)['maxhp'] for c in 'FRC') / 3


def spring_trap(T, f, party, rng, E):
    ok = [p for p in party if p['st'] == 'ok']
    if not ok:
        return
    key, base, _ = rng.choice([tr for tr in TRAPS if tr[2](T, f)])
    hdc = TUN[T]['hide'][0 if f == 1 else 1]
    if max(p['pp'] for p in ok) >= hdc:
        return
    if rng.random() < 0.25 and max(d20(rng) + p['pp'] - 10 for p in ok) >= hdc:
        return
    if key == 'pit':
        base = '1d6' if f == 1 else '2d6'
    if not base:
        return
    cap = trap_cap(T, f)
    victims = [rng.choice(ok)]
    if key in ('boulder', 'ceiling', 'false'):
        victims += [p for p in ok if p is not victims[0] and rng.random() < 0.5]
    mult = 1.0 if key == 'pit' else TUN[T]['tdmg']    # 낙하에는 배율 없음. 함정은 인원 보정을 받지 않는다
    for p in victims:
        shots = 3 if key == 'arrows' else 2 if key == 'gas' else 1
        dmg = 0
        for _ in range(shots):
            if rng.random() >= AOE:          # 0.5초 안에 피했다
                continue
            if key == 'arrows' and rng.random() < bounce(p['ac']):
                continue
            x = int(rollx(base, rng) * mult) + (roll(((1, 6),), rng) if key == 'flame' else 0)
            dmg += min(cap, x)
        if p['c'] == 'R' and p['l'] >= 8:
            dmg //= 2
        if dmg <= 0:
            continue
        E['trapdmg'] += dmg
        p['hp'] -= dmg
        if p['hp'] <= 0:
            if p['ward']:
                p['ward'], p['hp'] = False, 1
                continue
            p['hp'] = 0
            E['downs'] += 1
            E['trapdowns'] += 1
            if any(q['st'] == 'ok' and q is not p for q in party):
                p['st'] = 'stable'
            elif death_save_nat20(rng):
                p['hp'] = 1
            else:
                p['st'] = 'dead'
                E['deaths'] += 1
                E['cause']['함정'] = E['cause'].get('함정', 0) + 1


# ----------------------------------------------------------------------------- expedition
def cw_pick(cl, deficit):
    best = 0
    for i, cnt in enumerate(cl['slots']):
        if cnt > 0:
            best = i + 1
            if cw_avg(cl, best) >= 0.8 * deficit:
                return best
    return best


def patch_up(party, rng, target=0.5):
    cl = next((p for p in party if p['c'] == 'C' and p['st'] == 'ok'), None)
    alive = [p for p in party if p['st'] != 'dead']
    if cl is not None and cl['l'] >= 3:
        for p in alive:
            if p['rot'] and take_slot(cl, 2, keep=2):   # 하급 회복으로 미라 부패를 푼다 (07 12.1 게임 규칙)
                p['rot'] = False
    keep = 1 + (1 if cl is not None and cl['l'] >= 5 and not cl['sg'] else 0)
    for p in sorted(alive, key=lambda q: q['hp'] / max(1, q['maxhp'])):
        guard = 0
        while (p['hp'] < target * p['maxhp'] or p['st'] == 'stable') and guard < 12:
            guard += 1
            if p['c'] == 'F' and p['sw'] > 0 and p['st'] == 'ok':
                p['sw'] -= 1
                heal(p, roll(((1, 10),), rng) + p['l'])
                continue
            if cl is not None and sum(cl['slots']) > keep:
                s = cw_pick(cl, p['maxhp'] - p['hp'])
                cl['slots'][s - 1] -= 1
                heal(p, cw_amt(cl, s, rng))
                continue
            if (p['st'] == 'stable' or p['hp'] < 0.3 * p['maxhp']):
                donors = [q for q in party if q['st'] == 'ok' and q['pots']]
                if donors:
                    heal(p, rollx(donors[0]['pots'].pop(), rng))
                    continue
            break
        if p['st'] == 'stable':
            p['st'], p['hp'] = 'ok', 1


def short_rest(party, rng):
    for p in party:
        if p['st'] == 'dead':
            continue
        while p['hdl'] and p['hp'] < 0.8 * p['maxhp']:
            p['hdl'] -= 1
            heal(p, max(1, roll(((1, p['hd']),), rng) + p['mod']['CON']))
        p['sw'] = min(p['sw'] + 1, p['sw0'])
        p['cd'] = min(p['cd'] + 1, p['cd0'])
        if p['c'] == 'F' and p['l'] >= 2:
            p['surge'] = 1


def hp_frac(party):
    alive = [p for p in party if p['st'] != 'dead']
    return sum(p['hp'] for p in alive if p['st'] == 'ok') / max(1, sum(p['maxhp'] for p in alive))


def must_retreat(party, n):
    ok = [p for p in party if p['st'] == 'ok']
    dead = sum(p['st'] == 'dead' for p in party)
    if len(ok) < math.ceil(n / 2):
        return True
    if (dead and n <= 2) or dead >= 2:
        return True
    cl = next((p for p in ok if p['c'] == 'C'), None)
    left = sum(len(p['pots']) for p in ok) + (sum(cl['slots']) if cl else 0) + sum(p['sw'] for p in ok)
    return hp_frac(party) < 0.35 and left <= 1


def floor_events(T, f, n, rng, x=1.0, worm=False):
    """x = 정리 비율. 무리와 함정은 (급하게 몫 + 나머지 x x) 확률로 만난다 (A11, 경제 시뮬레이션 v2 B2)"""
    kg = RUSH['groups'] + (1 - RUSH['groups']) * x
    kt = RUSH['traps'] + (1 - RUSH['traps']) * x
    evs = []
    pl = FLOORS[T][f]
    for _ in range(math.floor(GN[f] * TUN[T]['gmul'] + 0.5)):
        g = rng.choice(pl)
        if rng.random() < HOSTILE.get(g, 1.0) and rng.random() < kg:
            evs.append(g)
    for g, mean in EXTRA.get((T, f), []):
        k = int(mean) + (rng.random() < mean - int(mean))
        evs += [g for _ in range(k) if rng.random() < kg]
    if worm and rng.random() < WORM_P:
        evs.append('worm')
    rng.shuffle(evs)
    for _ in range(math.floor(TN[f] * TUN[T]['tmul'] + 0.5)):
        if rng.random() < kt:
            evs.insert(rng.randrange(len(evs) + 1), 'TRAP')
    return evs


def explore_time(T, f, n, x=1.0):
    rooms = TUN[T]['rooms'][f - 1] * ROOM_S * TMULT * (RUSH['rooms'] + (1 - RUSH['rooms']) * x)
    return rooms + x * ITEMS[f] * TUN[T]['items'] * LOOT_S / (1 + LOOT_PAR * (n - 1))


def plan_x(T, n, mode, timer):
    """숨 안에 들어오는 가장 큰 정리 비율 x (경제 시뮬레이션 v2 B2와 같은 방식)"""
    if mode == 'boss':
        return 0.0
    F = 2 if mode == 'money' else 3
    rush = full = 0.0
    for f in range(1, F + 1):
        pl = FLOORS[T][f]
        ng = (math.floor(GN[f] * TUN[T]['gmul'] + 0.5) * sum(HOSTILE.get(g, 1.0) for g in pl) / len(pl)
              + sum(m for _, m in EXTRA.get((T, f), [])))
        g, tr = ng * (EST_FIGHT[T] + FIGHT_OH), math.floor(TN[f] * TUN[T]['tmul'] + 0.5) * TRAP_S
        rush += explore_time(T, f, n, 0.0) + g * RUSH['groups'] + tr * RUSH['traps']
        full += explore_time(T, f, n, 1.0) + g + tr
    end = EST_BOSS[T] + FIGHT_OH + RECALL_S if mode == 'full' else RETURN_S * F
    return min(1.0, max(0.0, (timer - SAFETY - SHORT_REST_S - end - rush) / max(1e-9, full - rush)))


def ev_cost(T, ev):
    if ev.startswith('boss'):   # 보스 싸움 + 그 앞의 짧은 휴식
        return EST_BOSS[T] + FIGHT_OH + SHORT_REST_S
    return TRAP_S if ev == 'TRAP' else EST_FIGHT[T] + FIGHT_OH


def run_fight(party, g, rng, n, E, f, slot):
    big = group_xp4(g) * 4 >= 450 or g.startswith('boss')
    R = fight(party, members(g, n, rng), rng, n, big, g.startswith('boss'))
    E['fights'] += 1
    E['ftime'] += R['t']
    E['downs'] += R['downs']
    E['deaths'] += R['deaths']
    E['revived'] += R['revived']
    E['fdeath'][slot] += R['deaths']
    if R['deaths']:
        nm = GROUPS[g][0]
        E['cause'][nm] = E['cause'].get(nm, 0) + R['deaths']
    E['xp'] += R['xp']
    return R


def expedition(T, l, n, rng, mode='full', timer=None):
    """mode: full = 종착점까지 털고 귀환(1·2티어), money = 1~2층만 털고 걸어 나감(3티어), boss = 급하게 3층 + 왕 (A11)"""
    party = [fresh(c, l, T) for c in PARTY[n]]
    cl = next((p for p in party if p['c'] == 'C'), None)
    if cl is not None:
        cl['dia'] = DIAMONDS[T]
        if l >= 7:   # 죽음 방비 (A7)
            for p in sorted(party, key=lambda q: 'FCR'.index(q['c'])):
                if take_slot(cl, 4, hi=4):
                    p['ward'] = True
    timer = timer or TUN[T]['timer']
    E = dict(deaths=0, wipe=False, floors=0, term=False, downs=0, trapdowns=0, trapdmg=0.0, el=0.0, breath=False,
             fights=0, ftime=0.0, why='', xp=0.0, cause={}, fdeath=[0, 0, 0, 0], wslot=None, revived=0, king=None,
             reach=False)
    x = plan_x(T, n, mode, timer)
    E['x'] = x
    last = 2 if mode == 'money' else 3
    el, rested = 0.0, False
    for f in range(1, last + 1):
        evs = floor_events(T, f, n, rng, x, worm=mode == 'boss' and T == 3 and f == 3)
        if f == 3 and mode in ('full', 'boss'):
            evs.append(BOSS[T])
        step = explore_time(T, f, n, x) / (len(evs) + 1)
        stop = False
        for i, ev in enumerate(evs):
            cost = [ev_cost(T, e) for e in evs[i:]]
            finish = el + sum(cost) + step * len(cost) + RECALL_S
            can_finish = f == 3 and mode == 'full' and finish <= timer - SAFETY
            if mode != 'boss' and not can_finish and el + step + cost[0] + RETURN_S * f > timer - SAFETY:
                E['why'] = 'time'
                stop = True
                break
            el += step
            if ev == 'TRAP':
                spring_trap(T, f, party, rng, E)
                el += TRAP_S
            else:
                if ev.startswith('boss'):   # 보스 방 앞에서 숨을 고른다 (A7)
                    if T == 3 and TOMB_REST:   # C1: 무덤 앞 짧은 휴식 (원정당 1번과 따로)
                        short_rest(party, rng)
                        el += SHORT_REST_S
                    if not rested and hp_frac(party) < 0.8:
                        short_rest(party, rng)
                        rested = True
                        el += SHORT_REST_S
                    patch_up(party, rng, 0.8)
                    E['reach'] = True
                slot = 3 if ev.startswith('boss') else f - 1
                R = run_fight(party, ev, rng, n, E, f, slot)
                el += R['t'] + FIGHT_OH
                if ev.startswith('boss'):
                    E['king'] = 'win' if not R['wipe'] and not R['stale'] and any(p['st'] == 'ok' for p in party) else 'lose'
                if R['wipe']:
                    E.update(wipe=True, el=el, why='wipe', wslot=slot)
                    return E
                if R['stale']:
                    E['why'] = 'stalemate'
                    stop = True
            patch_up(party, rng)
            if not rested and (hp_frac(party) < 0.5 or any(p['st'] == 'stable' for p in party)):
                short_rest(party, rng)
                rested = True
                el += SHORT_REST_S
                patch_up(party, rng)
            left = len(evs) - i - 1
            back = RECALL_S if (f == 3 and left == 0 and mode == 'full') else RETURN_S * f
            if mode != 'boss' and el + back > timer:   # 숨에 삼켜진다 (10 4.1)
                for p in party:
                    if p['st'] != 'dead':
                        p['st'] = 'dead'
                        E['deaths'] += 1
                        E['cause']['숨'] = E['cause'].get('숨', 0) + 1
                E.update(wipe=True, breath=True, el=el, why='breath', wslot=f - 1)
                return E
            if stop or must_retreat(party, n):
                E['why'] = E['why'] or 'hurt'
                stop = True
                break
        if stop:
            break
        E['floors'] = f
        E['term'] = f == 3 and mode == 'full'
        if f == 3 and mode == 'full':
            E['xp'] += MILESTONE[T]
    E['el'] = el
    return E


def run(T, l, n, trials, rng, mode='full', timer=None):
    keys = ('deaths', 'downs', 'floors', 'fights', 'ftime', 'trapdowns', 'el', 'xp', 'revived', 'x')
    s = dict.fromkeys(keys, 0.0)
    o = dict(wipe=0, anyd=0, term=0, breath=0, stale=0, reach=0, win=0, cause={}, fdeath=[0.0] * 4, wslot=[0] * 4)
    for _ in range(trials):
        E = expedition(T, l, n, rng, mode, timer)
        for k in keys:
            s[k] += E[k]
        for k, v in E['cause'].items():
            o['cause'][k] = o['cause'].get(k, 0) + v
        for i in range(4):
            o['fdeath'][i] += E['fdeath'][i] / trials
        if E['wslot'] is not None:
            o['wslot'][E['wslot']] += 1 / trials
        o['wipe'] += E['wipe'] / trials
        o['anyd'] += (E['deaths'] > 0) / trials
        o['term'] += E['term'] / trials
        o['breath'] += E['breath'] / trials
        o['stale'] += (E['why'] == 'stalemate') / trials
        o['reach'] += E['reach'] / trials
        o['win'] += (E['king'] == 'win') / trials
    o.update({k: v / trials for k, v in s.items()})
    o['ft'] = s['ftime'] / max(1, s['fights'])
    return o


def king_fight(l, n, trials, rng, after_rush=False):
    """왕 싸움만 (A11). after_rush면 왕 원정을 그대로 돌려 '왕 앞에 닿았을 때' 이긴 비율을 낸다"""
    if after_rush:
        o = run(3, l, n, trials, rng, 'boss')
        return dict(win=o['win'] / max(o['reach'], 1e-9), reach=o['reach'], deaths=o['deaths'], ft=o['ft'],
                    wipe=o['wipe'], all_win=o['win'])
    win = deaths = ft = downs = 0
    for _ in range(trials):
        party = [fresh(c, l, 3) for c in PARTY[n]]
        cl = next((p for p in party if p['c'] == 'C'), None)
        if cl is not None and l >= 7:
            cl['dia'] = DIAMONDS[3]
            for p in sorted(party, key=lambda q: 'FCR'.index(q['c'])):
                if take_slot(cl, 4, hi=4):
                    p['ward'] = True
        R = fight(party, members('boss3', n, rng), rng, n, True, True)
        win += (not R['wipe'] and not R['stale'] and any(p['st'] == 'ok' for p in party))
        deaths += R['deaths']
        downs += R['downs']
        ft += R['t']
    return dict(win=win / trials, deaths=deaths / trials, ft=ft / trials, downs=downs / trials)


def group_probe(g, l, n, trials, rng, T):
    """무리 하나와 자원 가득한 상태로 한 판 (재조정할 때 본 표)"""
    dn = de = wp = ft = 0
    for _ in range(trials):
        party = [fresh(c, l, T) for c in PARTY[n]]
        R = fight(party, members(g, n, rng), rng, n, group_xp4(g) * 4 >= 450)
        dn += R['downs']
        de += R['deaths']
        wp += R['wipe']
        ft += R['t']
    return dict(downs=dn / trials, deaths=de / trials, wipe=wp / trials, ft=ft / trials)


# ----------------------------------------------------------------------------- output
def table(head, rows):
    print('| ' + ' | '.join(str(h) for h in head) + ' |')
    print('|' + '|'.join('---' for _ in head) + '|')
    for r in rows:
        print('| ' + ' | '.join(str(c) for c in r) + ' |')
    print()


def pct(x):
    return f'{100 * x:.0f}%'


def cause_str(o, top=4):
    tot = sum(o['cause'].values())
    if not tot:
        return '-'
    return ', '.join(f'{k} {100 * v / tot:.0f}%' for k, v in sorted(o['cause'].items(), key=lambda kv: -kv[1])[:top])


def modes(T):
    return ('full',) if T < 3 else ('money', 'boss')


MODE_KO = {'full': '종착점까지', 'money': '돈 원정(1~2층)', 'boss': '왕 원정'}


def selfcheck():
    assert bounce(25) == 0.75 and bounce(19) == 0.45 and bounce(8) == 0
    assert [make_pc(c, 1, 1)['maxhp'] for c in 'FRC'] == [12, 9, 10], '02 10.1 시작 HP'
    assert [make_pc(c, 1, 1)['ac'] for c in 'FRC'] == [19, 13, 18], '02 10.1 시작 AC'
    f = make_pc('F', 1, 1)
    assert abs(pdur(f, 3.0, 'CON') - 1.2) < 1e-9, '03 3.1 예: 구울 마비 3초 -> 파이터 1.2초'
    assert parse('3d6+4+6d6') == (((3, 6), (6, 6)), 4)
    assert abs(trap_cap(1, 1) - 0.6 * (12 + 9 + 10) / 3) < 1e-9, '08 8.0 1티어 1층 상한 약 6'
    rng = random.Random(1)
    for _ in range(200):
        mm = members('gob_guard', 1, rng)
        assert 1 <= len(mm) <= 3
        assert [k for k, _ in members('boss3', 1, rng)].count('mummy_lord') == 1


def king_tables(N, rng, sizes=True, skilled=False):
    """2장(4인, 실력별)과 2.1절(인원별). 경제 재확인에 넣을 B4 표와 인원 배수를 함께 낸다 (economy_recheck_v4.py)"""
    print('## 2. 아우렌 왕 (4인)\n')
    rows, b4 = [], {}
    for sk in ('weak', 'average', 'skilled'):
        set_skill(sk)
        for l in (7, 8, 9, 10):
            k = king_fight(l, 4, N, rng)
            r = king_fight(l, 4, N, rng, after_rush=True)
            b4[sk, l] = r['win']
            rows.append([SKILL_KO[sk], f'L{l}', pct(k['win']), f'{k["ft"]:.0f}', f'{k["downs"]:.1f}', f'{k["deaths"]:.2f}',
                         pct(r['reach']), pct(r['win']), pct(r['all_win'])])
    set_skill('average')
    table(['실력', '레벨', '왕 싸움만: 이김', '싸움 시간(초)', '쓰러짐', '사망', '왕 원정: 왕에게 닿음',
           '닿았을 때 이김 (B4)', '원정당 이김'], rows)
    print('B4 표: ' + ', '.join(f"'{sk}': {{" + ', '.join(f'{l}: {b4[sk, l]:.2f}' for l in (7, 8, 9, 10)) + '}'
                                for sk in ('weak', 'average', 'skilled')) + '\n')
    if not sizes:
        return
    # 숙련 표는 --king 에서만 낸다(전체 실행의 난수 순서를 v2와 같게 둔다). 약한 파티는 4인 승리가 0~6%라 배수를 낼 수 없다
    for sk in ('average', 'skilled') if skilled else ('average',):
        set_skill(sk)
        print(f'### 2.1 인원별 왕 ({SKILL_KO[sk]} 실력, 왕 원정에서 닿았을 때 이김)\n')
        rows, w = [], {}
        for n in (1, 2, 3, 4):
            r = [f'{n}인']
            for l in (8, 9, 10):
                k = king_fight(l, n, N, rng, after_rush=True)
                w[n, l] = k['win']
                r.append(f'{pct(k["win"])} (닿음 {pct(k["reach"])})')
            rows.append(r)
        table(['인원', 'L8', 'L9', 'L10'], rows)
        base = sum(w[4, l] for l in (8, 9, 10))
        print(f'인원 배수 ({SKILL_KO[sk]}, L8~10 평균, 4인 = 1): ' +
              ', '.join(f'{n}: {sum(w[n, l] for l in (8, 9, 10)) / max(base, 1e-9):.2f}' for n in (1, 2, 3, 4)) + '\n')
    set_skill('average')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--trials', type=int, default=300)
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--stats', default='new', choices=('new', 'srd'))
    ap.add_argument('--quick', action='store_true')
    ap.add_argument('--king', action='store_true', help='왕 표(2장, 2.1절)만')
    ap.add_argument('--no-tomb-rest', action='store_true', help='C1 무덤 앞 휴식을 끈다 (v2 비교용)')
    ap.add_argument('--king-hp', type=int, default=KING_NEW['hp'])
    ap.add_argument('--king-fist', default=KING_NEW['fist'])
    ap.add_argument('--king-per', type=float, default=KING_NEW['per'])
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')     # -I는 PYTHONIOENCODING을 무시한다
    global TOMB_REST
    TOMB_REST = not a.no_tomb_rest
    set_king(dict(hp=a.king_hp, fist=a.king_fist, per=a.king_per))
    use_stats(a.stats)
    selfcheck()
    rng = random.Random(a.seed)
    N = a.trials
    print(f'# 난이도 모델 v3 출력 (stats={a.stats}, trials={N}, seed={a.seed}, 무덤 앞 휴식={TOMB_REST}, '
          f'왕 HP {a.king_hp}, 주먹 {a.king_fist} / {a.king_per}초)\n')
    set_skill('average')
    if a.king:
        return king_tables(N, rng, skilled=True)

    print('## 1. 원정당 사망·전멸 (4인, 보통 실력)\n')
    rows, curve = [], {}
    for T in (1, 2, 3):
        for md_ in modes(T):
            for l in range(BAND[T][0], BAND[T][1] + 1):
                o = run(T, l, 4, N, rng, md_)
                curve[(T, md_, l)] = o
                rows.append([TUN[T]['name'], MODE_KO[md_], f'L{l}', f'{o["deaths"]:.2f}', pct(o['wipe']),
                             f'{o["downs"]:.1f}', f'{o["floors"]:.1f}', pct(o['term']) if md_ == 'full' else
                             (f'닿음 {pct(o["reach"])} / 이김 {pct(o["win"])}' if md_ == 'boss' else '-'),
                             f'{o["ft"]:.1f}', f'{o["el"]:.0f}', f'{o["xp"]:,.0f}', cause_str(o)])
    table(['굴', '원정', '레벨', '사망/원정', '전멸', '쓰러짐', '끝낸 층', '종착점', '평균 전투(초)', '원정 시간(초)',
           '파티 XP', '사망 원인'], rows)

    print('### 1.1 깊이별 위험 (4인 보통. 층마다 사망/원정과 그 층에서 난 전멸)\n')
    rows = []
    for T, md_, l in ((1, 'full', 1), (2, 'full', 4), (2, 'full', 5), (3, 'money', 7), (3, 'money', 8), (3, 'boss', 9),
                      (3, 'boss', 10)):
        o = curve[(T, md_, l)]
        rows.append([TUN[T]['name'], MODE_KO[md_], f'L{l}'] +
                     [f'{o["fdeath"][i]:.2f} / {pct(o["wslot"][i])}' for i in range(4)])
    table(['굴', '원정', '레벨', '1층', '2층', '3층', '종착점(보스)'], rows)

    king_tables(N, rng, sizes=not a.quick)
    if a.quick:
        return

    print('## 3. 인원별 (보통 실력, 사망/원정 / 1인당 사망 / 전멸)\n')
    rows = []
    for T in (1, 2, 3):
        md_ = 'full' if T < 3 else 'money'
        for l in range(BAND[T][0], BAND[T][1] + 1):
            r = [TUN[T]['name'], f'L{l}']
            for n in (1, 2, 3, 4):
                o = curve[(T, md_, l)] if n == 4 else run(T, l, n, N, rng, md_)
                r.append(f'{o["deaths"]:.2f} / {o["deaths"] / n:.2f} / {pct(o["wipe"])}')
            rows.append(r)
    table(['굴', '레벨', '1인', '2인', '3인', '4인'], rows)

    print('## 4. 실력별 (4인, 사망/원정 / 전멸)\n')
    rows = []
    for T in (1, 2, 3):
        md_ = 'full' if T < 3 else 'money'
        for l in range(BAND[T][0], BAND[T][1] + 1):
            r = [TUN[T]['name'], f'L{l}']
            for sk in ('weak', 'average', 'skilled'):
                set_skill(sk)
                o = run(T, l, 4, N, rng, md_)
                r.append(f'{o["deaths"]:.2f} / {pct(o["wipe"])}')
            rows.append(r)
    set_skill('average')
    table(['굴', '레벨', '약함', '보통', '숙련'], rows)

    print('## 5. 무리 한 판 (4인 보통, 자원 가득, 그 층 권장 레벨)\n')
    rows = []
    for T in (2, 3):
        seen = []
        for f in (1, 2, 3):
            for g in FLOORS[T][f] + ([BOSS[T]] if f == 3 else []) + (['coffin'] if T == 2 and f == 1 else []):
                if g in seen:
                    continue
                seen.append(g)
                l = BAND[T][0] + f - 1 if not g.startswith('boss') else BAND[T][1]
                o = group_probe(g, l, 4, max(60, N // 3), rng, T)
                rows.append([TUN[T]['name'], GROUPS[g][0], f'L{l}', f'{group_xp4(g):,.0f}', f'{o["ft"]:.1f}',
                             f'{o["downs"]:.2f}', f'{o["deaths"]:.3f}', pct(o['wipe'])])
    table(['굴', '무리', '레벨', '파티 XP', '전투 시간(초)', '쓰러짐', '사망', '전멸'], rows)


if __name__ == '__main__':
    main()
