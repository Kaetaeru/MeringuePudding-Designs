#!/usr/bin/env python3
"""던전은 돈이다 -- 전투, 함정, 내성, 생존 난이도 모델.

HOW TO RUN:  python -I difficulty_sim.py [--trials 80] [--seed 7] > difficulty_sim_out.md
             (stdlib only, Python 3.8+; --trials 200 takes ~3.5 min, --trials 20 ~20 s.
              The report research/difficulty-analysis.md used --trials 200 --seed 7.)

Output: markdown tables for report sections 1-10, the difficulty curve
(expected deaths per expedition by level x tunnel), sensitivity, and a
doc-values vs SRD 5.2 comparison. Gold economy and XP pacing are modelled
separately (economy_sim.py); XP here only checks the level a party has when it
first meets each floor.

STAT SETS
  SRD52 (default, main run): monster values corrected per research/srd-verification.md
         (wight HP 82, mummy lord HP 187, vampire spawn AC 16/HP 90 no regen, golems
         not immune to nonmagical weapons, banshee removed (not SRD), ghoul/ghast
         paralysis lasts ~6 s, Dueling style removed, etc.).
  DOC    : values exactly as written in 07-monsters.md / 02-characters.md.

DOC RULES USED (from the design docs, not invented)
  02 s2   1 round = 6 s; bonus actions share one 6 s cooldown; Extra Attack = swing time x2/3 (L5), x1/2 (L11)
  02      standard-array builds, HP, AC, slots, Second Wind 2/3/4, sneak dice, spell DC 8+PB+WIS
  03 s3,5 passive saves for traps and concentration; bleed-out 30 s; first aid DC 10; optional death saves
  04 s3   swing time light 0.5 / normal 0.8 / heavy 1.2 s; bounce = (AC-10)x5% cap 75%; crit = hidden d20
  07 s1-2 SRD HP/AC/damage, no attack bonus (hit = contact, bounce by player AC); attack-cycle tables;
          group size coefficient 0.5/0.7/0.85/1.0, rounded, min 1; singles and bosses unscaled
  08      rooms 8/10/12, groups 3/4/5, traps 2/3/4; tunnel multipliers; tier DC +5/+10, trap dice x2/x4
  10      breath 12 min (T3 6 min); permits at L5 / L11; XP per CR; long rest only in town

INVENTED ASSUMPTIONS (not in the docs; every one is a constant below)
  A1  AIM = 0.75        player melee swing connects (aim). Sensitivity 0.60 / 0.85.
  A2  UPTIME = 0.60     share of fight time a player is actually swinging (rest = moving, blocking, looting).
  A3  CONTACT = 0.60    monster swing connects (player failed to block/dodge). Novice 0.80, skilled 0.45.
  A4  M_UPTIME = 0.75   share of time a monster is in reach and attacking.
  A5  sneak-attack condition met in 85% of 6 s windows with an ally; solo 30% (L1-2), 70% (L3+, Steady Aim).
  A6  Spirit Guardians covers 60% of enemies; cleric casts it once (3rd slot) and keeps it until concentration breaks.
  A7  monsters pick targets weighted Fighter 3 : Cleric 2 : Rogue 1; they do not hit downed players (docs silent).
  A8  friendly fire: 2% of a player's swings hit an adjacent ally (then ally AC bounce applies).
  A9  parties: 1p Fighter, 2p F+C, 3p F+R+C, 4p F+R+C+F.
  A10 builds: recommended arrays; ASIs into the main stat, then CON; average HP per level.
      Gear AC: T1 start gear; T2 +1 (fighter/cleric splint, rogue studded); T3 +2 (plate) / rogue +1.
      T3 weapons are +1 magic. Fighter style: Defense; doc run adds Dueling (+2) at L7 (removed in SRD 5.2 run).
  A11 cleric policy: Turn Undead at start of undead fights with 2+ undead or one CR2+; Bless (L1-4) for fights
      worth 100+ XP; Healing Word revives the downed first; between fights Cure Wounds up to 50% HP,
      keeping 1 slot for Healing Word and 1 third-level slot for Spirit Guardians.
  A12 potions per player: T1 1x 2d4+2 (start kit), T2 2x 4d4+4, T3 3x 8d4+8.
  A13 time model: 15 s per room (travel + look), 2.5 s per item looted, extra players loot at 70% efficiency,
      10 s overhead per fight, 5 s per trap, 35 s to walk back up one floor, 60 s short rest; items per floor 40/35/30.
  A14 T2 coffins: 1.5 risen mummy/wight per floor (2 halls x 5 coffins x 30% x half opened).
  A15 traps: the tier DC bonus also applies to trap saving-throw DCs; arrows bounce off AC; players actively
      search (살피기) for 25% of traps; boulder/ceiling hit the triggerer plus each ally with 50%.
  A16 group size rounding is half-up per monster type with min 1 per type (doc wording is ambiguous).
  A17 hostile share: goblin groups 70%, kobold trappers 40%, kobold traders 0% (doc 07 s3.3, s5.3); all undead hostile.
  A18 the party retreats when fewer than half stand, someone cannot be revived, 2 are dead (1 for 1-2p), or
      HP < 35% with no healing left; it leaves when elapsed + walk-back time reaches the breath minus 30 s.
  A19 a fight longer than 180 s is a stalemate and the party retreats.
  A20 encounter-difficulty thresholds and adventuring-day budgets are the 2014 DMG tables (not in the SRD).
  A21 SRD 5.1 save modifiers for monsters the docs list without ability scores.
  A22 mummy lord (SRD 5.2) legendary actions = 1.5 extra fists + 1.5 glares per 6 s; casts Harm once and
      Insect Plague once per fight. Doc run also casts Hold Person every 12 s.
  A23 crowding: at most 2.5 players can swing effectively at once (2 m corridors, 8 m rooms), so each
      player's swing uptime is scaled by min(1, 2.5 / players able to act).
  A24 possession ends by Turn Undead (doc rule) in both stat sets; SRD 5.2 only ends it at body HP 0.
  A25 proposed solo rule tested in section 8: once per expedition a solo player who drops to 0 HP gets up at 25% HP.
"""
import argparse
import math
import random
import sys
from functools import lru_cache

# ----------------------------------------------------------------------------- knobs
AIM, UPTIME, CONTACT, M_UPTIME = 0.75, 0.60, 0.60, 0.75
SNEAK = dict(group=0.85, solo_lo=0.30, solo=0.70)
SG_COVER = 0.60
CROWD = 2.5
AGGRO = dict(F=3.0, C=2.0, R=1.0)
FF_RATE = 0.02
PARTY = {1: 'F', 2: 'FC', 3: 'FRC', 4: 'FRCF'}
CLS = dict(F='파이터', R='로그', C='클레릭')
DT, CAP, BLEED = 0.5, 180.0, 30.0
ROOM_S, LOOT_S, LOOT_PAR, FIGHT_OH, TRAP_S, RETURN_S, SHORT_REST_S = 15.0, 2.5, 0.7, 10.0, 5.0, 35.0, 60.0
ITEMS, ROOMS, GN, TN = {1: 40, 2: 35, 3: 30}, {1: 8, 2: 10, 3: 12}, {1: 3, 2: 4, 3: 5}, {1: 2, 2: 3, 3: 4}
EST_FIGHT = {1: 15.0, 2: 30.0, 3: 45.0}
COFFIN_RISE, SEARCH = 1.5, 0.25
POTIONS = {1: (1, '2d4+2'), 2: (2, '4d4+4'), 3: (3, '8d4+8')}
SIZE_COEF = {1: 0.5, 2: 0.7, 3: 0.85, 4: 1.0}
# recommended scaling (section 8): count coefficient for group members (probabilistic rounding),
# HP and damage multipliers for unscaled singles and bosses
REC = {1: dict(cnt=0.25, hp=0.35, dmg=0.4), 2: dict(cnt=0.5, hp=0.6, dmg=0.65),
       3: dict(cnt=0.75, hp=0.8, dmg=0.85), 4: dict(cnt=1.0, hp=1.0, dmg=1.0)}
TUN = {1: dict(name='품삯 굴(T1)', gmul=1.0, tmul=1.0, timer=720, dc=0),
       2: dict(name='송장 창고(T2)', gmul=1.25, tmul=1.0, timer=720, dc=5),
       3: dict(name='악마의 항문(T3)', gmul=1.5, tmul=1.5, timer=360, dc=10)}
SLOTS = {1: [2], 2: [3], 3: [4, 2], 4: [4, 3], 5: [4, 3, 2], 6: [4, 3, 3], 7: [4, 3, 3, 1], 8: [4, 3, 3, 2],
         9: [4, 3, 3, 3, 1], 10: [4, 3, 3, 3, 2], 11: [4, 3, 3, 3, 2, 1], 12: [4, 3, 3, 3, 2, 1],
         13: [4, 3, 3, 3, 2, 1, 1], 14: [4, 3, 3, 3, 2, 1, 1], 15: [4, 3, 3, 3, 2, 1, 1, 1]}
# 2014 DMG (A20): per-character thresholds Easy/Medium/Hard/Deadly and adventuring-day XP
THR = {1: (25, 50, 75, 100), 2: (50, 100, 150, 200), 3: (75, 150, 225, 400), 4: (125, 250, 375, 500),
       5: (250, 500, 750, 1100), 6: (300, 600, 900, 1400), 7: (350, 750, 1100, 1700), 8: (450, 900, 1400, 2100),
       9: (550, 1100, 1600, 2400), 10: (600, 1200, 1900, 2800), 11: (800, 1600, 2400, 3600),
       12: (1000, 2000, 3000, 4500), 13: (1100, 2200, 3400, 5100), 14: (1250, 2500, 3800, 5700),
       15: (1400, 2800, 4300, 6400)}
DAY = {1: 300, 2: 600, 3: 1200, 4: 1700, 5: 3500, 6: 4000, 7: 5000, 8: 6000, 9: 7500, 10: 9000, 11: 10500,
       12: 11500, 13: 13500, 14: 15000, 15: 18000}
LVL_XP = [0, 300, 900, 2700, 6500, 14000, 23000, 34000, 48000, 64000, 85000, 100000, 120000, 140000, 165000]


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


def p_succ(mod, dc, adv=False):
    s = min(max((21 - dc + mod) / 20, 0.05), 0.95)
    return 1 - (1 - s) ** 2 if adv else s


def d20(rng, adv=False):
    a = int(rng.random() * 20) + 1
    return max(a, int(rng.random() * 20) + 1) if adv else a


def save(mod, dc, rng, adv=False, bonus=0.0):
    r = d20(rng, adv)
    return r == 20 or (r != 1 and r + mod + bonus >= dc)


def dist(dice, mix=0.0):
    """exact damage distribution {total: p}; mix = chance each die-group is zeroed (not used for plain dice)"""
    out = {0: 1.0}
    for a, b in dice:
        for _ in range(a):
            nxt = {}
            for tot, p in out.items():
                for f in range(1, b + 1):
                    nxt[tot + f] = nxt.get(tot + f, 0) + p / b
            out = nxt
    return out


def conv(x, y):
    out = {}
    for a, p in x.items():
        for b, q in y.items():
            out[a + b] = out.get(a + b, 0) + p * q
    return out


def death_save_nat20(rng):
    """optional death saves (03 s5): True if a natural 20 brings the player up before 3 fails/3 successes"""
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


# ----------------------------------------------------------------------------- monsters
def ch(per, *atks):
    return (per, list(atks))


def two(wind, rest):
    """per-attack period of a '2연타 뒤 rest초 쉼' cycle (A: cycle = 2 x wind-up + rest)"""
    return (2 * wind + rest) / 2


def M(n, tier, cr, xp, ac, hp, chans, srd, sv, sp=()):
    return dict(n=n, tier=tier, cr=cr, xp=xp, ac=ac, hp=hp, ch=chans, srd=srd, sv=sv, sp=set(sp))


def S(STR, DEX, CON, WIS, CHA):
    return dict(STR=STR, DEX=DEX, CON=CON, WIS=WIS, CHA=CHA)


# doc values (07-monsters.md). srd = (SRD attacks per round, SRD attack bonus) for the comparison table only.
MON_DOC = {
    'gob_minion': M('고블린 졸개', 1, '1/8', 25, 12, 7, [ch(1.8, ('1d4+2', None))], (1, 4), S(-1, 2, 0, -1, -1), {'flee', 'humanoid'}),
    'gob_warrior': M('고블린 전사', 1, '1/4', 50, 15, 10, [ch(2.0, ('1d6+2', None))], (1, 4), S(-1, 2, 0, -1, -1), {'flee', 'humanoid'}),
    'gob_boss': M('고블린 두목', 1, '1', 200, 17, 21, [ch(two(.6, 1.5), ('1d6+2', None))], (2, 4), S(0, 2, 0, -1, 0), {'humanoid'}),
    'kobold': M('코볼드 전사', 1, '1/8', 25, 14, 7, [ch(1.8, ('1d4+2', None))], (1, 4), S(-2, 2, -1, -2, -1), {'flee', 'pack', 'humanoid'}),
    'skeleton': M('스켈레톤', 1, '1/4', 50, 14, 13, [ch(2.2, ('1d6+3', None))], (1, 5), S(0, 3, 2, -1, -3), {'undead', 'vuln_b'}),
    'mimic': M('미믹', 1, '2', 450, 12, 58, [ch(2.5, ('1d8+3+1d8', None))], (1, 5), S(3, 1, 2, 1, -1)),
    'anim_armor': M('애니메이티드 아머', 1, '1', 200, 18, 33, [ch(two(.7, 1.5), ('1d6+2', None))], (2, 4), S(2, 0, 1, -4, -5), {'construct'}),
    'rug': M('러그 오브 스머더링', 1, '2', 450, 12, 33, [], (1, 5), S(3, 2, 0, -4, -5), {'wrap', 'construct'}),
    'cube': M('젤라틴 큐브', 1, '2', 450, 6, 84, [ch(3.0, ('3d6', None), ('3d6', 'engulf'))], (1, 4), S(2, -4, 5, -2, -5)),
    'giant_rat': M('거대 쥐*', 1, '1/8', 25, 13, 7, [ch(1.5, ('1d4+2', None))], (1, 4), S(-2, 2, 0, 0, -3), {'pack'}),
    'rat_swarm': M('쥐 떼*', 1, '1/4', 50, 10, 24, [ch(2.0, ('2d6', None))], (1, 2), S(-1, 0, -1, 0, -4), {'swarm'}),
    'stirge': M('스티르지*', 1, '1/8', 25, 14, 2, [ch(6.0, ('1d4+3', None))], (1, 5), S(-3, 3, 0, -1, -2)),
    'rust_monster': M('러스트 몬스터*', 1, '1/2', 100, 14, 27, [ch(2.0, ('1d8+1', None))], (1, 3), S(1, 1, 1, 1, -2)),
    'violet_fungus': M('보라버섯*', 1, '1/4', 50, 5, 18, [ch(two(.8, 1.5), ('1d8', None))], (2, 2), S(-4, -5, 0, -4, -5)),
    'zombie': M('좀비', 2, '1/4', 50, 8, 22, [ch(2.5, ('1d6+1', None))], (1, 3), S(1, -2, 3, 0, -3), {'undead', 'fort'}),
    'ghoul': M('구울', 2, '1', 200, 12, 22, [ch(1.8, ('2d6+2', None), ('2d4+2', 'para10'))], (1, 4), S(1, 2, 0, 0, -2), {'undead'}),
    'shadow': M('그림자', 2, '1/2', 100, 12, 16, [ch(2.0, ('2d6+2', 'str'))], (1, 4), S(-2, 2, 1, 0, -1), {'undead', 'resist_w'}),
    'ghast': M('가스트', 2, '2', 450, 13, 36, [ch(1.8, ('2d8+3', None), ('2d6+3', 'para10'))], (1, 5), S(3, 3, 0, 0, -1), {'undead', 'turn_adv'}),
    'wight': M('와이트', 2, '3', 700, 14, 45, [ch(two(.6, 1.5), ('1d8+2', None), ('1d8+2', None), ('1d6+2', 'drain13'))], (2, 4), S(2, 2, 3, 1, 2), {'undead'}),
    'mummy': M('미라', 2, '3', 700, 11, 58, [ch(2.5, ('2d6+3+3d6', 'mummy'))], (1, 5), S(3, -1, 2, 2, 1), {'undead'}),
    'mino_skel': M('거인 해골', 2, '2', 450, 12, 67, [ch(2.5, ('2d12+4', None))], (1, 6), S(4, 0, 2, -1, -3), {'undead', 'vuln_b', 'charge'}),
    'ogre_zombie': M('오거 좀비', 2, '2', 450, 8, 85, [ch(3.0, ('2d8+4', None))], (1, 6), S(4, -2, 4, 0, -3), {'undead', 'fort'}),
    'banshee': M('밴시', 2, '4', 1100, 12, 58, [ch(2.0, ('3d6+2', None))], (1, 4), S(-5, 2, 0, 2, 5), {'undead', 'wail'}),
    'ghost': M('고스트', 2, '4', 1100, 11, 45, [ch(2.0, ('4d6+3', None))], (1, 5), S(-2, 1, 0, 1, 3), {'undead', 'possess'}),
    'wraith': M('레이스', 2, '5', 1800, 13, 67, [ch(2.0, ('4d8+3', 'drain14'))], (1, 6), S(-2, 3, 3, 2, 2), {'undead'}),
    'vamp_spawn': M('뱀파이어 스폰', 2, '5', 1800, 15, 82, [ch(two(.4, 1.2), ('2d4+3', None), ('1d6+3+2d6', None))], (2, 6), S(3, 6, 3, 3, 1), {'undead', 'regen10'}),
    'pudding': M('블랙 푸딩', 3, '4', 1100, 7, 85, [ch(2.5, ('1d6+3+4d8', 'corrode'))], (1, 5), S(3, -3, 3, -2, -5), {'split'}),
    'roper': M('로퍼', 3, '5', 1800, 20, 93, [ch(1.0, (None, 'grapple')), ch(2.5, ('4d8+4', 'bite'))], (1, 7), S(4, -1, 3, 3, -2)),
    'guardian': M('갑옷 수호자', 3, '7', 2900, 17, 142, [ch(two(.7, 1.5), ('2d6+4', None))], (2, 7), S(4, -1, 4, 0, -4), {'regen10', 'construct'}),
    'clay_golem': M('클레이 골렘', 3, '9', 5000, 14, 133, [ch(two(.9, 2.0), ('2d10+5', 'maxhp15'))], (2, 8), S(5, -1, 4, -1, -5), {'immune_nm', 'magic_res', 'construct'}),
    'stone_golem': M('스톤 골렘', 3, '10', 5900, 17, 178, [ch(two(1.0, 2.0), ('3d8+6', None))], (2, 10), S(6, -1, 5, 0, -5), {'immune_nm', 'magic_res', 'slow_wave', 'construct'}),
    'red_dragon': M('영 레드 드래곤', 3, '10', 5900, 18, 178, [ch(1.5, ('2d10+6+1d6', None), ('2d6+6', None))], (3, 10), S(6, 4, 9, 4, 8), {'breath'}),
    'purple_worm': M('퍼플 웜', 3, '15', 13000, 18, 247, [ch(2.5, ('3d8+9', 'swallow'), ('3d6+9+12d6', None))], (2, 14), S(9, -2, 11, 4, -3)),
    'mummy_lord': M('아우렌 왕(머미 로드)', 3, '15', 13000, 17, 97, [ch(2.0, ('3d6+4+6d6', None)), ch(4.0, ('3d6+4+6d6', None)), ch(4.0, (None, 'glare16'))], (2.5, 9), S(4, 0, 8, 9, 8), {'undead', 'lord', 'magic_res'}),
}

# SRD 5.2 corrections from research/srd-verification.md (only changed fields)
FIX52 = {
    'giant_rat': dict(ch=[ch(1.5, ('1d4+3', None))]),
    'rat_swarm': dict(hp=14, ch=[ch(2.0, ('2d4', None))]),
    'stirge': dict(ac=13, hp=5, ch=[ch(6.0, ('2d4', None))]),
    'rust_monster': dict(hp=33),
    'cube': dict(hp=63, ch=[ch(3.0, ('3d6+2', None), ('3d6', 'engulf'))]),
    'zombie': dict(hp=15, ch=[ch(2.5, ('1d8+1', None))]),
    'ghoul': dict(ch=[ch(1.8, ('1d6+2+1d6', None), ('1d4+2', 'para10s'))]),
    'shadow': dict(hp=27, ch=[ch(2.0, ('1d6+2', 'str'))], sp={'undead', 'vuln_rad'}),
    'rug': dict(hp=27),
    'ghast': dict(ch=[ch(1.8, ('1d8+3+2d8', None), ('2d6+3', 'para10s'))], sp={'undead'}),
    'wight': dict(hp=82, ch=[ch(two(.6, 1.5), ('1d8+2+1d8', None), ('1d8+2+1d8', None), ('1d8+2', 'drain13s'))]),
    'mummy': dict(ch=[ch(two(.9, 1.5), ('1d10+3+3d6', 'mummy'))], srd=(2, 5)),
    'mino_skel': dict(hp=45, ch=[ch(2.5, ('2d10+4', None))]),
    'ghost': dict(ch=[ch(two(.6, 1.5), ('3d10+3', None))], srd=(2, 5)),
    'vamp_spawn': dict(ac=16, hp=90, ch=[ch(two(.4, 1.2), ('2d4+3', None), ('1d4+3+3d6', 'vbite'))], sp={'undead'}),
    'pudding': dict(hp=68, ch=[ch(2.5, ('4d6+3', 'corrode'))], sp={'split', 'imm_slash', 'corr_body'}),
    'roper': dict(ch=[ch(1.0, (None, 'grapple')), ch(two(.6, 1.5), ('3d8+4', 'bite'))], srd=(2, 7)),
    'guardian': dict(ch=[ch(two(.7, 1.5), ('2d6+4+2d6', None))]),
    'clay_golem': dict(hp=123, ch=[ch(two(.9, 2.0), ('1d10+5+1d12', 'acidmax'))], sp={'resist_w', 'magic_res', 'construct'}),
    'stone_golem': dict(ac=18, hp=220, ch=[ch(two(1.0, 2.0), ('2d8+6+2d8', None))], sp={'magic_res', 'slow52', 'construct'}),
    'red_dragon': dict(ch=[ch(1.5, ('2d6+6+1d6', None))]),
    'purple_worm': dict(ch=[ch(2.5, ('3d8+9', 'swallow52'), ('2d6+9+10d6', None))]),
    'mummy_lord': dict(hp=187, ch=[ch(2.0, ('2d10+4+3d6', None)), ch(4.0, ('2d10+4+3d6', None)), ch(4.0, (None, 'glare17'))], sp={'undead', 'lord52', 'magic_res'}),
}
MON_52 = {k: dict(v, **FIX52.get(k, {})) for k, v in MON_DOC.items() if k != 'banshee'}

MON, STATS52, DUEL = MON_52, True, False


def use_stats(name):
    global MON, STATS52, DUEL
    MON, STATS52, DUEL = (MON_52, True, False) if name == '52' else (MON_DOC, False, True)


# ----------------------------------------------------------------------------- encounters
GROUPS = {  # key: (name, {monster: 4p count}, kind)  g = scaled group, s = single (unscaled), b = boss (leader unscaled)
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
    'shadows': ('그림자(1~2)', {'shadow': 2}, 'g'),
    'ghast_pack': ('가스트 무리', {'ghast': 1, 'ghoul': 2}, 'g'),
    'wight_pack': ('와이트 무리', {'wight': 1, 'zombie': 3}, 'g'),
    'mummy_pack': ('미라 무리', {'mummy': 2}, 'g'),
    'mino': ('거인 해골', {'mino_skel': 1, 'skeleton': 2}, 'g'),
    'ogre_z': ('오거 좀비', {'ogre_zombie': 1}, 's'),
    'banshee': ('밴시', {'banshee': 1}, 's'),
    'ghost': ('고스트', {'ghost': 1}, 's'),
    'wraith': ('레이스', {'wraith': 1}, 's'),
    'vamp': ('뱀파이어 스폰(1~2)', {'vamp_spawn': 2}, 'g'),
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
LEADER = {'boss1': 'gob_boss', 'boss2': 'wraith', 'boss3': 'mummy_lord'}
HOSTILE = {'gob_scout': .7, 'gob_guard': .7, 'gob_hunt': .7, 'kob_trap': .4, 'kob_trade': 0.0}
FLOORS = {
    1: {1: ['gob_scout', 'gob_guard', 'kob_trap', 'kob_trade', 'skel_patrol'],
        2: ['gob_scout', 'gob_guard', 'gob_hunt', 'kob_trap', 'kob_trade', 'skel_patrol', 'skel_grave'],
        3: ['gob_guard', 'gob_hunt', 'kob_trap', 'kob_trade', 'skel_grave', 'armor', 'rug', 'cube']},
    2: {1: ['ghoul_pack', 'zombie_pack', 'shadows', 'ghast_pack', 'wight_pack'],
        2: ['ghoul_pack', 'shadows', 'ghast_pack', 'wight_pack', 'mummy_pack', 'mino', 'ogre_z', 'banshee', 'ghost'],
        3: ['ghast_pack', 'wight_pack', 'mummy_pack', 'mino', 'ogre_z', 'banshee', 'ghost', 'wraith', 'vamp']},
    3: {1: ['pudding_pack', 'roper_pack', 'guardian_pack', 'clay'],
        2: ['pudding_pack', 'roper_pack', 'guardian_pack', 'clay', 'stone', 'dragon'],
        3: ['pudding_pack', 'roper_pack', 'guardian_pack', 'stone', 'dragon']},
}
EXTRA = {(1, 2): [('mimic', 0.5)], (1, 3): [('mimic', 1.5)], (2, 1): [('coffin', COFFIN_RISE)],
         (2, 2): [('coffin', COFFIN_RISE)], (2, 3): [('coffin', COFFIN_RISE)], (3, 3): [('worm', 1.0)]}
BOSS = {1: 'boss1', 2: 'boss2', 3: 'boss3'}


def pool(T, f):
    return [g for g in FLOORS[T][f] if all(k in MON for k in GROUPS[g][1])]


def group_count(c4, n, kind, leader, scale='doc', rng=None):
    if kind == 's' or leader:
        return c4
    if scale == 'doc':
        return max(1, math.floor(c4 * SIZE_COEF[n] + 0.5))
    x = c4 * REC[n]['cnt']
    return int(x) + (rng.random() < x - int(x) if rng else round(x - int(x)))


def group_keys(g, n, rng, scale='doc'):
    name, comp, kind = GROUPS[g]
    if g == 'coffin':
        comp = {rng.choice(['mummy', 'wight']): 1}
    keys = []
    for k, c4 in comp.items():
        keys += [k] * group_count(c4, n, kind, kind == 'b' and k == LEADER[g], scale, rng)
    return keys or [next(iter(comp))]


# ----------------------------------------------------------------------------- players
def pb(l):
    return 2 + (l - 1) // 4


def md(x):
    return (x - 10) // 2


def tier_of(l):
    return 1 if l <= 4 else 2 if l <= 10 else 3


def make_pc(c, l):
    T, P = tier_of(l), pb(l)
    if c == 'F':
        ab = dict(STR=15 if l < 4 else 17 if l < 6 else 19 if l < 8 else 20, DEX=13,
                  CON=14 if l < 8 else 15 if l < 12 else 17 if l < 14 else 19, INT=8, WIS=12, CHA=10)
        hp = 10 + md(ab['CON']) + (l - 1) * (6 + md(ab['CON']))
        x = dict(ac=18 + T, per=0.8 * (1 if l < 5 else 2 / 3 if l < 11 else 0.5), dice=((1, 8),),
                 flat=md(ab['STR']) + (2 if (l >= 7 and DUEL) else 0), crit=20 if l < 3 else 19 if l < 15 else 18,
                 prof={'STR', 'CON'}, dt='S', perc=True, ath=True, med=False, sneak=0, hd=10)
    elif c == 'R':
        ab = dict(STR=8, DEX=15 if l < 4 else 17 if l < 8 else 19 if l < 10 else 20,
                  CON=13 if l < 10 else 14 if l < 12 else 16, INT=12, WIS=10, CHA=14)
        hp = 8 + md(ab['CON']) + (l - 1) * (5 + md(ab['CON']))
        x = dict(ac=(11 if T == 1 else 12) + md(ab['DEX']) + (1 if T == 3 else 0), per=0.5, dice=((1, 6),),
                 flat=md(ab['DEX']), crit=20, prof={'DEX', 'INT'} | ({'WIS', 'CHA'} if l >= 15 else set()),
                 dt='P', perc=True, ath=False, med=False, sneak=(l + 1) // 2, hd=8)
    else:
        ab = dict(STR=13, DEX=10, CON=14 if l < 12 else 15, INT=8,
                  WIS=15 if l < 4 else 17 if l < 8 else 19 if l < 12 else 20, CHA=12)
        hp = 8 + md(ab['CON']) + (l - 1) * (5 + md(ab['CON']))
        x = dict(ac=17 + T, per=0.8, dice=((1, 6),), flat=md(ab['STR']), crit=20, prof={'WIS', 'CHA'},
                 dt='B', perc=False, ath=False, med=True, sneak=0, hd=8)
    p = dict(c=c, l=l, ab=ab, maxhp=hp, hp=hp, P=P, magic=T == 3, **x)
    p['flat'] += 1 if T == 3 else 0
    p['dc'] = 8 + P + md(ab['WIS'])
    p['sv'] = {a: md(v) + (P if a in p['prof'] else 0) for a, v in ab.items()}
    p['pp'] = 10 + md(ab['WIS']) + (P if p['perc'] else 0)
    return p


def fresh(c, l):
    p = make_pc(c, l)
    T = tier_of(l)
    cd = (0 if l < 2 else 2 if l < 6 else 3) if c == 'C' else 0
    sw = (2 if l < 4 else 3 if l < 10 else 4) if c == 'F' else 0
    p.update(st='ok', slots=list(SLOTS[l]) if c == 'C' else [], cd=cd, cd0=cd, sw=sw, sw0=sw,
             indom=(0 if l < 9 else 1 if l < 13 else 2) if c == 'F' else 0, pots=POTIONS[T][0], pot=POTIONS[T][1],
             hdl=l, STR=p['ab']['STR'], corr=0, rot=False, sg=False, blessing=False, bl=False, para=-1.0,
             fright=-1.0, slow=-1.0, busy=-1.0, ba=-1.0, ud=-1.0, bleed=0.0, swal=None, eng=None, wrap=None,
             grap=False, poss=False, dot=0.0, gesc=0.0, ds=False)
    return p


def wmult(p, sp):
    if 'immune_nm' in sp and not p['magic']:
        return 0.0
    if 'imm_slash' in sp and p['dt'] == 'S':
        return 0.0
    f = 0.5 if ('resist_w' in sp or 'swarm' in sp) else 1.0
    return f * (2.0 if 'vuln_b' in sp and p['dt'] == 'B' else 1.0)


def pc_dps(p, ac, sp, n, bless=False, aim=AIM, uptime=UPTIME):
    """expected weapon damage per second of one player vs a target (A1, A2, A5)"""
    wm, dice = wmult(p, sp), p['dice']
    if wm == 0 and p['c'] == 'F' and 'imm_slash' in sp:   # fighter swaps to a backup mace vs slashing-immune puddings
        wm, dice = 1.0, ((1, 6),)
    if wm == 0:
        return 0.0
    sw = uptime / p['per']
    land = aim * (1 - bounce(ac))
    pc = (21 - p['crit']) / 20
    d = sw * land * (davg(dice) * (1 + pc) + p['flat'] + (2.5 if bless else 0)) * wm
    if p['sneak'] or (p['c'] == 'C' and p['l'] >= 7):
        p_any = 1 - (1 - land) ** (sw * 6)
        if p['sneak']:
            av = SNEAK['group'] if n >= 2 else SNEAK['solo'] if p['l'] >= 3 else SNEAK['solo_lo']
            d += av * p_any * p['sneak'] * 3.5 * (1 + pc) * wm / 6
        else:
            d += p_any * (4.5 if p['l'] < 14 else 9.0) / 6
    return d


def sg_rate(cl, m):
    """Spirit Guardians damage per second on one monster stat block"""
    pf = 1 - p_succ(m['sv']['WIS'], cl['dc'], 'magic_res' in m['sp'])
    return 13.5 * (pf + 0.5 * (1 - pf)) * SG_COVER / 6 * (2 if 'vuln_rad' in m['sp'] else 1)


def party_dps(l, n, k, aim=AIM):
    m = MON[k]
    ps = [make_pc(c, l) for c in PARTY[n]]
    d = sum(pc_dps(p, m['ac'], m['sp'], n, aim=aim) for p in ps) * min(1.0, CROWD / n)
    if l >= 5 and 'C' in PARTY[n]:
        d += sg_rate(next(p for p in ps if p['c'] == 'C'), m)
    return d


def solo_dps(c, l, k):
    m = MON[k]
    p = make_pc(c, l)
    d = pc_dps(p, m['ac'], m['sp'], 1)
    return d + (sg_rate(p, m) if c == 'C' and l >= 5 else 0)


SAVE_TAGS = {'drain13s', 'vbite'}
GAZE = {'glare16', 'glare17'}


def mon_dps(k, p, contact=CONTACT):
    """expected damage per second of one monster focused on player p (analytic, incl. periodic breath/wrap)"""
    m = MON[k]
    tot = hits = 0.0
    for per, atks in m['ch']:
        for e, tag in atks:
            if e is None:
                if tag == 'glare17':
                    tot += M_UPTIME * (1 - p_succ(p['sv']['WIS'], 17)) * eavg('6d6+4', 0) / per / len(atks)
                continue
            if tag in SAVE_TAGS:
                land = M_UPTIME * contact * (1 - p_succ(p['sv']['CON'], 13 if tag == 'drain13s' else 14))
            else:
                land = M_UPTIME * contact * (1 - bounce(p['ac']))
            tot += land * eavg(e) / per / len(atks)
            hits += land / per / len(atks)
    if 'wrap' in m['sp']:
        tot += eavg('2d6+3', 0) / 6
    if 'breath' in m['sp']:
        ok = p_succ(p['sv']['DEX'], 17)
        ev = p['c'] == 'R' and p['l'] >= 7
        tot += 0.6 * 56 * ((1 - ok) * (0.5 if ev else 1) + ok * (0 if ev else 0.5)) / 18
    if p['c'] == 'R' and p['l'] >= 5 and hits:
        tot -= min(1.0, hits * 6) * 0.5 * (tot / max(hits, 1e-9)) / 6 * 0.5
    return tot


# ----------------------------------------------------------------------------- combat helpers
def heal(p, amt):
    if p['rot'] or p['st'] == 'dead' or amt <= 0:
        return
    if p['st'] in ('down', 'stable'):
        p['st'], p['hp'] = 'ok', 0
    p['hp'] = min(p['maxhp'], p['hp'] + amt)


def hw_amt(c, s, rng):
    return roll(((2 * s, 4),), rng) + md(c['ab']['WIS']) + 2 + s


def cw_avg(s, w):
    return 78 if s == 6 else 2 * s * 4.5 + w + 2 + s


def cw_amt(c, s, rng):
    return 78 if s == 6 else roll(((2 * s, 8),), rng) + md(c['ab']['WIS']) + 2 + s


def take_slot(c, lo=1, keep=0, hi=9):
    if sum(c['slots']) - 1 < keep:
        return 0
    for i in range(lo - 1, min(hi, len(c['slots']))):
        if c['slots'][i] > 0:
            c['slots'][i] -= 1
            return i + 1
    return 0


def pc_save(p, ab, dc, rng):
    b = 2.5 if p['bl'] else 0.0
    if save(p['sv'][ab], dc, rng, bonus=b):
        return True
    if p.get('indom', 0) > 0:   # Indomitable (fighter L9+) rerolls hidden saves (02 s6)
        p['indom'] -= 1
        return save(p['sv'][ab] + p['l'], dc, rng, bonus=b)
    return False


def para_dur(p, ab, dc, rng, maxk=10):
    k = 1
    while k < maxk and not save(p['sv'][ab], dc, rng, bonus=2.5 if p['bl'] else 0):
        k += 1
    return 6.0 * k


def can_act(p, t):
    return (p['st'] == 'ok' and not p['poss'] and p['para'] <= t and p['swal'] is None and p['eng'] is None
            and p['wrap'] is None and p['busy'] <= t)


def drop_conc(c, R):
    c['sg'] = c['blessing'] = False
    for q in R['party']:
        q['bl'] = False


def kill(p, R):
    if p['st'] != 'dead':
        p['st'] = 'dead'
        R['deaths'] += 1


def hurt_pc(p, dmg, R, t):
    if p['st'] != 'ok' or dmg <= 0:
        return
    p['hp'] -= dmg
    if p['c'] == 'C' and (p['sg'] or p['blessing']) and 10 + md(p['ab']['CON']) < max(10, int(dmg) // 2):
        drop_conc(p, R)    # passive concentration (02 s8.1)
    if p['hp'] <= 0:
        p['hp'], p['st'], p['bleed'] = 0, 'down', t + BLEED
        p['grap'], p['eng'], p['wrap'], p['poss'] = False, None, None, False
        R['downs'] += 1
        if p['c'] == 'C':
            drop_conc(p, R)


def reduce_max(p, amt, R):
    p['maxhp'] -= amt
    if p['maxhp'] <= 0:
        kill(p, R)
    else:
        p['hp'] = min(p['hp'], p['maxhp'])


def paralyze(p, until, R):
    p['para'] = max(p['para'], until)
    if p['c'] == 'C':
        drop_conc(p, R)


def hurt_mon(m, dmg, p, ms, R, rng):
    if dmg <= 0 or m['hp'] <= 0:
        return
    sp = m['d']['sp']
    if 'split' in sp and not m['split'] and m['hp'] >= 10:
        trig = (m['hp'] - dmg <= m['max'] / 2) if STATS52 else (p is not None and p['dt'] == 'S')
        if trig:
            m['split'] = True
            m['hp'] /= 2
            tw = dict(m, nxt=list(m['nxt']), ci=list(m['ci']), s={}, xp=0)
            ms.append(tw)
    for q in R['party']:
        if q['wrap'] is m:
            hurt_pc(q, dmg * 0.5, R, R['t'])   # rug splits damage with its victim (07 s10.10)
    m['hp'] -= dmg
    if m['hp'] <= 0:
        if 'fort' in sp and p is not None and save(m['d']['sv']['CON'], 5 + int(davg(p['dice']) + p['flat']), rng):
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
        rate = pc_dps(p, m['d']['ac'], m['d']['sp'], R['n'], p['bl']) * mult
        if rate <= 0:
            continue
        use = min(rem, m['hp'] / rate)
        if 'corr_body' in m['d']['sp']:      # SRD 5.2 pudding: 1d8 acid to each melee hitter, per hit
            hurt_pc(p, 4.5 * UPTIME / p['per'] * use * AIM * (1 - bounce(m['d']['ac'])) * mult, R, t)
        hurt_mon(m, rate * use, p, ms, R, rng)
        rem -= use
        if rem <= 1e-9 or p['st'] != 'ok':
            return


def on_hit(tag, m, p, dmg, rng, R, t):
    if tag == 'para10':
        if not pc_save(p, 'CON', 10, rng):
            paralyze(p, t + para_dur(p, 'CON', 10, rng), R)
    elif tag == 'para10s':
        if not pc_save(p, 'CON', 10, rng):
            paralyze(p, t + 6, R)
    elif tag == 'mummy':
        if not pc_save(p, 'WIS', 11, rng):
            p['fright'] = t + 6
        p['rot'] = True
    elif tag in ('drain13', 'drain14'):
        if not pc_save(p, 'CON', int(tag[-2:]), rng):
            reduce_max(p, dmg, R)
    elif tag == 'str':
        p['STR'] -= roll(((1, 4),), rng)
        if p['STR'] <= 0:
            kill(p, R)
    elif tag in ('swallow', 'swallow52'):
        if not pc_save(p, 'DEX' if tag == 'swallow' else 'STR', 19, rng):
            p['swal'], p['dot'] = m, t + 6
    elif tag == 'engulf':
        if not pc_save(p, 'DEX', 12, rng):
            p['eng'], p['dot'] = m, t + 6
            hurt_pc(p, roll(((3, 6),), rng), R, t)
    elif tag == 'corrode':
        p['corr'] = min(p['corr'] + 1, p['ac'] - 10)
    elif tag == 'maxhp15':
        if not pc_save(p, 'CON', 15, rng):
            reduce_max(p, dmg, R)
    elif tag == 'acidmax':
        reduce_max(p, 6.5, R)
    elif tag == 'grapple':
        p['grap'], p['gesc'] = True, t + 6
    elif tag == 'glare16':
        r = d20(rng)
        tot = r + p['sv']['WIS'] + (2.5 if p['bl'] else 0)
        if r == 20 or (r != 1 and tot >= 16):
            return
        if tot <= 11:
            paralyze(p, t + 6, R)
        else:
            p['fright'] = t + 6
    elif tag == 'glare17':
        if not pc_save(p, 'WIS', 17, rng):
            hurt_pc(p, roll(((6, 6),), rng) + 4, R, t)
            if p['st'] == 'ok':
                paralyze(p, t + 6, R)


def mon_attack(m, e, tag, ms, R, rng, t):
    party = R['party']
    c = [p for p in party if p['st'] == 'ok' and p['swal'] is None and not p['poss'] and p['eng'] is None
         and p['wrap'] is None]
    if not c:
        return
    if tag == 'bite':
        c = [p for p in c if p['grap']] or c
    if tag == 'vbite':
        g = [p for p in c if p['grap'] or p['para'] > t]
        if g:
            c = g
        else:
            e, tag = '2d4+3', None
    p = c[0] if len(c) == 1 else rng.choices(c, [AGGRO[q['c']] for q in c])[0]
    para = p['para'] > t
    if tag in GAZE:
        if rng.random() < M_UPTIME:
            on_hit(tag, m, p, 0, rng, R, t)
        return
    if tag in SAVE_TAGS:
        land = M_UPTIME * (1.0 if para else CONTACT)
    else:
        land = M_UPTIME * (1 - bounce(p['ac'] - p['corr'])) * (1.0 if para else CONTACT)
    if rng.random() >= land:
        return
    if e is None:
        on_hit(tag, m, p, 0, rng, R, t)
        return
    dice, flat = parse(e)
    adv = p['grap'] or ('pack' in m['d']['sp'] and
                        sum(1 for x in ms if 'pack' in x['d']['sp'] and x['hp'] > 0 and not x['gone']) > 1)
    crit = para or rng.random() < (0.0975 if adv else 0.05)
    dmg = (roll(dice, rng, 2 if crit else 1) + flat) * R['dmgm']
    if 'charge' in m['d']['sp'] and not m['s'].get('charged'):
        m['s']['charged'] = True
        dmg += roll(((2, 8),), rng)
    if tag in SAVE_TAGS:
        if pc_save(p, 'CON', 13 if tag == 'drain13s' else 14, rng):
            return
        hurt_pc(p, dmg, R, t)
        reduce_max(p, dmg, R)
        if tag == 'vbite':
            m['hp'] = min(m['max'], m['hp'] + dmg)
        return
    if p['c'] == 'R' and p['l'] >= 5 and p['ud'] <= t:   # Uncanny Dodge
        dmg, p['ud'] = dmg / 2, t + 6
    hurt_pc(p, dmg, R, t)
    if p['st'] == 'ok' and tag:
        on_hit(tag, m, p, dmg, rng, R, t)


def specials(m, ms, R, rng, t, cl):
    sp, s, d, party = m['d']['sp'], m['s'], m['d'], R['party']
    act = [p for p in party if p['st'] == 'ok' and p['swal'] is None and not p['poss']]
    if 'regen10' in sp:
        m['hp'] = min(m['max'], m['hp'] + 10 / 6 * DT)
    if 'wail' in sp and not s.get('wail') and t >= 1.0:
        s['wail'] = True
        for p in act:
            if rng.random() < 0.8:
                if pc_save(p, 'CON', 13, rng):
                    hurt_pc(p, roll(((3, 6),), rng), R, t)
                else:
                    hurt_pc(p, p['hp'], R, t)
    if 'possess' in sp:
        if not s.get('poss'):
            if t >= 2.0 and act:
                s['poss'] = True
                p = rng.choice(act)
                if not pc_save(p, 'CHA', 13, rng):
                    p['poss'], m['hid'], s['body'], s['pt'] = True, True, p, t + 3
        elif m['hid']:
            b = s['body']
            if b['st'] != 'ok' or not b['poss']:
                b['poss'], m['hid'] = False, False
            elif cl is not None and cl is not b and can_act(cl, t) and cl['cd'] > 0 and t >= s['pt']:
                cl['cd'] -= 1
                cl['busy'], s['pt'] = t + 2, t + 6
                if not save(d['sv']['WIS'], cl['dc'], rng):
                    m['gone'], m['hid'], b['poss'] = True, False, False
                    R['xp'] += m['xp']
            else:
                tg = [q for q in act if q is not b]
                if tg:
                    q = rng.choice(tg)
                    hurt_pc(q, pc_dps(b, q['ac'], set(), R['n']) * DT, R, t)
    if 'breath' in sp and t >= s.get('br', 3.0):
        s['br'] = t + 18
        for p in act:
            if rng.random() < 0.6:
                dmg = roll(((16, 6),), rng)
                ok, ev = pc_save(p, 'DEX', 17, rng), p['c'] == 'R' and p['l'] >= 7
                hurt_pc(p, 0 if ok and ev else dmg / 2 if ok or ev else dmg, R, t)
    if ('slow_wave' in sp or 'slow52' in sp) and t >= s.get('sl', 6.0):
        s['sl'] = t + 18
        for p in act:
            if rng.random() < (0.7 if 'slow_wave' in sp else 0.9) and not pc_save(p, 'WIS', 17, rng):
                p['slow'] = t + (60 if 'slow_wave' in sp else para_dur(p, 'WIS', 17, rng))
    if ('lord' in sp or 'lord52' in sp) and act:
        if 'lord' in sp and t >= s.get('hold', 3.0):
            s['hold'] = t + 12
            p = rng.choice(act)
            if not pc_save(p, 'WIS', 17, rng):
                paralyze(p, t + para_dur(p, 'WIS', 17, rng), R)
        if not s.get('harm') and t >= 6.0:
            s['harm'] = True
            p = rng.choice(act)
            dmg = roll(((14, 6),), rng)
            hurt_pc(p, dmg / 2 if pc_save(p, 'CON', 17, rng) else dmg, R, t)
        if 9.0 <= t < 21.0 and t >= s.get('pl', 9.0):
            s['pl'] = t + 6
            for p in act:
                if rng.random() < 0.5:
                    dmg = roll(((4, 10),), rng)
                    hurt_pc(p, dmg / 2 if pc_save(p, 'CON', 17, rng) else dmg, R, t)
    if 'wrap' in sp and not s.get('wrap') and act:
        s['wrap'] = True
        p = rng.choice(act)
        p['wrap'], p['dot'] = m, t + 6


@lru_cache(None)
def big_hit_p(sneak, flat):
    """doc rule: escape the worm only with one hit of 30+ (rogue sneak attack)"""
    dd = dist(((1, 6), (sneak, 6)))
    return sum(p for v, p in dd.items() if v + flat >= 30)


def dots(party, R, rng, t):
    for p in party:
        if p['st'] != 'ok':
            continue
        for key, dice, dc in (('swal', None, 0), ('eng', ((3, 6),), 12), ('wrap', ((2, 6),), 13)):
            src = p[key]
            if src is None:
                continue
            if src['hp'] <= 0 or src['gone']:
                p[key] = None
                continue
            if t < p['dot']:
                continue
            p['dot'] = t + 6
            if key == 'swal':
                hurt_pc(p, roll(((5 if STATS52 else 6, 6),), rng), R, t)
                if STATS52:
                    if pc_dps(p, 10, set(), R['n']) * 6 >= 30 and not save(src['d']['sv']['CON'], 21, rng):
                        p['swal'] = None
                elif p['sneak'] and rng.random() < big_hit_p(p['sneak'], p['flat']):
                    p['swal'] = None
            else:
                hurt_pc(p, roll(dice, rng) + (3 if key == 'wrap' else 0), R, t)
                if p['st'] == 'ok' and d20(rng) + md(p['ab']['STR']) + (p['P'] if p['ath'] else 0) >= dc:
                    p[key] = None
        if p['st'] == 'ok' and p['grap'] and t >= p['gesc']:
            p['gesc'] = t + 6
            best = max(md(p['ab']['STR']) + (p['P'] if p['ath'] else 0), md(p['ab']['DEX']) + (p['P'] if p['c'] == 'R' else 0))
            if d20(rng) + best >= (14 if STATS52 else 15):
                p['grap'] = False


def spawn(k, rng, hpm=1.0):
    d = MON[k]
    return dict(k=k, d=d, hp=d['hp'] * hpm, max=d['hp'] * hpm, xp=d['xp'], gone=False, hid=False, split=False,
                nxt=[rng.uniform(0.3, per) for per, _ in d['ch']], ci=[0] * len(d['ch']), s={})


def fight(party, keys, rng, n, hpm=1.0, dmgm=1.0):
    ms = [spawn(k, rng, hpm) for k in keys]
    R = dict(t=0.0, downs=0, deaths=0, wipe=False, xp=0, stale=False, party=party, n=n, dmgm=dmgm,
             nflee=sum('flee' in m['d']['sp'] for m in ms))
    for p in party:
        p.update(bl=False, para=-1.0, fright=-1.0, slow=-1.0, busy=-1.0, ba=-1.0, ud=-1.0, swal=None, eng=None,
                 wrap=None, grap=False, poss=False, dot=0.0, gesc=0.0, ds=False)
    cl = next((p for p in party if p['c'] == 'C' and p['st'] == 'ok'), None)
    if cl is not None:
        und = [m for m in ms if 'undead' in m['d']['sp']]
        if cl['l'] >= 2 and cl['cd'] > 0 and und and (len(und) >= 2 or max(m['xp'] for m in und) >= 450):
            cl['cd'] -= 1
            for m in und:
                if rng.random() < 0.8 and not save(m['d']['sv']['WIS'], cl['dc'], rng, 'turn_adv' in m['d']['sp']):
                    m['gone'] = True
                    R['xp'] += m['xp']
        if cl['l'] >= 5:
            if not cl['sg'] and take_slot(cl, 3, keep=1):
                cl['sg'] = rng.random() >= 0.05            # natural 1 on the cast die = backlash, slot lost
        elif sum(m['xp'] for m in ms) >= 100 and take_slot(cl, 1, keep=1, hi=1) and rng.random() >= 0.05:
            cl['blessing'] = True
            for q in ([q for q in party if q is not cl and q['st'] == 'ok'] + [cl])[:3]:
                q['bl'] = True
    pend, t = [], 0.0
    while True:
        R['t'] = t
        live = [m for m in ms if m['hp'] > 0 and not m['gone']]
        if not live:
            break
        if t >= CAP:
            R['stale'] = True
            break
        for p in party:
            if p['st'] == 'down' and t >= p['bleed']:
                kill(p, R)
        act = [p for p in party if p['st'] == 'ok' and not p['poss']]
        if not act and n == 1 and party[0].get('selfrev', 0) > 0 and party[0]['st'] in ('down', 'stable'):
            p = party[0]
            p['selfrev'] -= 1
            p['st'], p['hp'] = 'ok', 0.25 * p['maxhp']
            continue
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
                kill(p, R)
            R['wipe'] = True
            break
        for a in [a for a in pend if a[0] <= t]:
            pend.remove(a)
            _, h, q, kind = a
            if q['st'] != 'down':
                continue
            if kind == 'pot' and h['pots'] > 0:
                h['pots'] -= 1
                heal(q, rollx(h['pot'], rng))
            else:
                r = d20(rng)
                if r == 20 or (r != 1 and r + md(h['ab']['WIS']) + (h['P'] if h['med'] else 0) >= 10):
                    q['st'] = 'stable'
                elif r == 1:
                    q['bleed'] = t + (q['bleed'] - t) / 2
        cl_ok = cl is not None and cl['st'] == 'ok' and not cl['poss']
        for q in party:      # rescue the downed (03 s5)
            if q['st'] != 'down' or q['swal'] is not None or any(a[2] is q for a in pend):
                continue
            if cl_ok and cl is not q and can_act(cl, t) and cl['ba'] <= t and sum(cl['slots']) and not q['rot']:
                s = take_slot(cl)
                cl['ba'], cl['busy'] = t + 6, t + 1.2
                if rng.random() >= 0.05:
                    heal(q, hw_amt(cl, s, rng))
                continue
            hs = [p for p in party if p is not q and can_act(p, t)]
            if hs:
                h = max(hs, key=lambda p: p['pots'])
                pot = h['pots'] > 0 and not q['rot']
                dur = 3.0 if pot else 2.0
                h['busy'] = t + dur
                pend.append((t + dur, h, q, 'pot' if pot else 'med'))
        vis = [m for m in live if not m['hid']]
        poss = next((p for p in party if p['poss']), None)
        crowd = min(1.0, CROWD / max(1, sum(1 for p in act if can_act(p, t))))
        for p in act:
            if p['swal'] is not None:
                if p['para'] <= t:
                    hurt_mon(p['swal'], pc_dps(p, 10, set(), n) * DT, p, ms, R, rng)
                continue
            if not can_act(p, t):
                continue
            if p['c'] == 'F' and p['sw'] and p['hp'] < 0.4 * p['maxhp'] and p['ba'] <= t and not p['rot']:
                p['sw'] -= 1
                p['ba'] = t + 6
                heal(p, roll(((1, 10),), rng) + p['l'])
            if p['hp'] < 0.25 * p['maxhp'] and p['pots'] and not p['rot']:
                p['pots'] -= 1
                heal(p, rollx(p['pot'], rng))
                p['busy'] = t + 1.0
                continue
            if p is cl and p['ba'] <= t and sum(p['slots']) > 1:
                low = [q for q in act if q['hp'] < 0.25 * q['maxhp'] and not q['rot']]
                if low:
                    q = min(low, key=lambda q: q['hp'] / q['maxhp'])
                    s = take_slot(p)
                    p['ba'], p['busy'] = t + 6, t + 1.2
                    if rng.random() >= 0.05:
                        heal(q, hw_amt(p, s, rng))
                    continue
            mult = (0.5 if p['slow'] > t else 1.0) * (0.5 if p['fright'] > t else 1.0) * crowd
            if poss is not None and not (cl_ok and cl is not poss and cl['cd'] > 0):
                hurt_pc(poss, pc_dps(p, poss['ac'], set(), n) * DT * mult, R, t)   # beat the possessed friend down
                continue
            swing(p, vis, ms, R, rng, t, mult)
            if n > 1 and rng.random() < UPTIME / p['per'] * DT * FF_RATE * AIM:
                others = [q for q in act if q is not p and q['st'] == 'ok']
                if others:
                    q = rng.choice(others)
                    if rng.random() >= bounce(q['ac']):
                        hurt_pc(q, roll(p['dice'], rng) + p['flat'], R, t)
        if cl is not None and cl['sg'] and cl['st'] == 'ok' and cl['para'] <= t and not cl['poss']:
            for m in vis:
                if m['hp'] > 0 and not m['gone']:
                    hurt_mon(m, sg_rate(cl, m['d']) * DT, None, ms, R, rng)
        for m in list(ms):
            if m['hp'] <= 0 or m['gone']:
                continue
            if not m['hid']:
                for i, (per, atks) in enumerate(m['d']['ch']):
                    while m['nxt'][i] <= t:
                        m['nxt'][i] += per * (0.8 + 0.4 * rng.random())
                        e, tag = atks[m['ci'][i] % len(atks)]
                        m['ci'][i] += 1
                        mon_attack(m, e, tag, ms, R, rng, t)
            specials(m, ms, R, rng, t, cl)
        dots(party, R, rng, t)
        t += DT
    R['t'] = t
    for p in party:
        if p['st'] == 'down':
            if p['swal'] is not None and p['swal']['hp'] > 0:
                kill(p, R)
            else:
                p['st'] = 'stable'
        p.update(swal=None, eng=None, wrap=None, grap=False, poss=False, bl=False)
    if cl is not None:
        cl['blessing'] = False
    return R


# ----------------------------------------------------------------------------- traps (08 s5)
TRAPS = [  # key, name, base dice, save ability, where(T, f)
    ('needle', '독침 압력판', '1d4', 'CON', lambda T, f: True),
    ('pit', '덮인 구덩이', '2d6', 'DEX', lambda T, f: True),
    ('net', '떨어지는 그물', '', 'DEX', lambda T, f: T == 1),
    ('pendulum', '칼날 진자', '2d6', 'DEX', lambda T, f: True),
    ('arrows', '화살 벽(6발)', '1d6', 'DEX', lambda T, f: T in (1, 2)),
    ('flame', '불꽃 분사구(+불붙음 1d6)', '2d6', 'DEX', lambda T, f: T in (1, 3)),
    ('oil', '기름 바닥', '', 'DEX', lambda T, f: T == 1),
    ('boulder', '굴러오는 바위', '4d6', 'DEX', lambda T, f: (T == 1 and f == 3) or T == 3),
    ('ceiling', '무너지는 천장', '2d10', 'DEX', lambda T, f: f == 3 or T == 3),
    ('portcullis', '내리닫이 쇠창살', '', None, lambda T, f: True),
    ('rotwall', '회전 벽', '', None, lambda T, f: T in (2, 3)),
    ('false', '거짓 보물(천장 붕괴)', '2d10', 'DEX', lambda T, f: f == 3),
    ('gas', '가스 방(6초 2틱)', '1d6', 'CON', lambda T, f: T == 3),
]
TMUL = {1: 1, 2: 2, 3: 4}


def trap_dice(key, base, T, f):
    if key == 'pit':
        base = '1d6' if f == 1 else '2d6'
    dice, _ = parse(base)
    return tuple((a * TMUL[T], b) for a, b in dice)


def trap_dc(key, T, f):
    return (12 if key == 'gas' else {1: 10, 2: 12, 3: 15}[f]) + TUN[T]['dc']


def hide_dc(T, f):
    return (10 if f == 1 else 15) + TUN[T]['dc']


def trap_raw_dist(key, base, T, f, ac):
    dd = dist(trap_dice(key, base, T, f))
    if key == 'arrows':
        b = bounce(ac)
        one = {0: b}
        for v, p in dd.items():
            one[v] = one.get(v, 0) + (1 - b) * p
        out = {0: 1.0}
        for _ in range(6):
            out = conv(out, one)
        return out
    if key == 'gas':
        return conv(dd, dd)
    if key == 'flame':
        return conv(dd, dist(((1, 6),)))
    return dd


def trap_factor(key, ab, T, f, p):
    ok = 10 + p['sv'][ab] >= trap_dc(key, T, f)
    ev = ab == 'DEX' and p['c'] == 'R' and p['l'] >= 7
    return 0.0 if ok and ev else 0.5 if ok or ev else 1.0


def spring_trap(T, f, party, rng, E):
    ok = [p for p in party if p['st'] == 'ok']
    if not ok:
        return
    key, _, base, ab, _ = rng.choice([tr for tr in TRAPS if tr[4](T, f)])
    hdc = hide_dc(T, f)
    if max(p['pp'] for p in ok) >= hdc:
        return
    if rng.random() < SEARCH and max(d20(rng) + p['pp'] - 10 for p in ok) >= hdc:
        return
    if not base:
        return
    victims = [rng.choice(ok)]
    if key in ('boulder', 'ceiling', 'false'):
        victims += [p for p in ok if p is not victims[0] and rng.random() < 0.5]
    for p in victims:
        dice = trap_dice(key, base, T, f)
        if key == 'arrows':
            dmg = sum(roll(dice, rng) for _ in range(6) if rng.random() >= bounce(p['ac']))
        elif key == 'gas':
            dmg = roll(dice, rng) + roll(dice, rng)
        else:
            dmg = roll(dice, rng) + (roll(((1, 6),), rng) if key == 'flame' else 0)
        dmg *= trap_factor(key, ab, T, f, p)
        if dmg <= 0:
            continue
        E['trapdmg'] += dmg
        p['hp'] -= dmg
        if p['hp'] <= 0:
            p['hp'] = 0
            E['downs'] += 1
            E['trapdowns'] += 1
            if any(q['st'] == 'ok' and q is not p for q in party):
                p['st'] = 'stable'
            elif p.get('selfrev', 0) > 0:
                p['selfrev'] -= 1
                p['hp'] = 0.25 * p['maxhp']
            elif death_save_nat20(rng):
                p['hp'] = 1
            else:
                p['st'] = 'dead'
                E['deaths'] += 1
                E['cause']['함정'] = E['cause'].get('함정', 0) + 1


# ----------------------------------------------------------------------------- expedition
def cw_pick(cl, deficit):
    w, best = md(cl['ab']['WIS']), 0
    for i, cnt in enumerate(cl['slots']):
        if cnt > 0:
            best = i + 1
            if cw_avg(best, w) >= 0.8 * deficit:
                return best
    return best


def patch_up(party, rng):
    cl = next((p for p in party if p['c'] == 'C' and p['st'] == 'ok'), None)
    alive = [p for p in party if p['st'] != 'dead']
    if cl is not None:
        for p in alive:
            if p['rot'] and cl['l'] >= 5 and take_slot(cl, 3, keep=1):   # Remove Curse
                p['rot'] = False
    keep = 1 + (1 if cl is not None and cl['l'] >= 5 and not cl['sg'] else 0)
    for p in sorted(alive, key=lambda q: q['hp'] / q['maxhp']):
        guard = 0
        while (p['hp'] < 0.5 * p['maxhp'] or p['st'] == 'stable') and not p['rot'] and guard < 12:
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
            donors = [q for q in party if q['st'] == 'ok' and q['pots']]
            if (p['st'] == 'stable' or p['hp'] < 0.3 * p['maxhp']) and donors:
                d = donors[0]
                d['pots'] -= 1
                heal(p, rollx(d['pot'], rng))
                continue
            break


def short_rest(party, rng):
    for p in party:
        if p['st'] == 'dead':
            continue
        spend = max(1, p['l'] // 2)
        while spend and p['hdl'] and p['hp'] < 0.8 * p['maxhp'] and not p['rot']:
            spend -= 1
            p['hdl'] -= 1
            heal(p, max(1, roll(((1, p['hd']),), rng) + md(p['ab']['CON'])))
        p['sw'] = min(p['sw'] + 1, p['sw0'])
        p['cd'] = min(p['cd'] + 1, p['cd0'])


def hp_frac(party):
    alive = [p for p in party if p['st'] != 'dead']
    return sum(p['hp'] for p in alive if p['st'] == 'ok') / max(1, sum(p['maxhp'] for p in alive))


def must_retreat(party, n):
    ok = [p for p in party if p['st'] == 'ok']
    dead = sum(p['st'] == 'dead' for p in party)
    if len(ok) < math.ceil(n / 2) or any(p['st'] == 'stable' for p in party):
        return True
    if (dead and n <= 2) or dead >= 2:
        return True
    cl = next((p for p in ok if p['c'] == 'C'), None)
    left = sum(p['pots'] for p in ok) + (sum(cl['slots']) if cl else 0) + sum(p['sw'] for p in ok)
    return hp_frac(party) < 0.35 and left <= 1


def floor_events(T, f, n, rng):
    evs = []
    pl = pool(T, f)
    for _ in range(math.floor(GN[f] * TUN[T]['gmul'] + 0.5)):
        g = rng.choice(pl)
        if rng.random() < HOSTILE.get(g, 1.0):
            evs.append(g)
    for g, mean in EXTRA.get((T, f), []):
        evs += [g] * (int(mean) + (rng.random() < mean - int(mean)))
    rng.shuffle(evs)
    if f == 3:
        evs.append(BOSS[T])
    for _ in range(math.floor(TN[f] * TUN[T]['tmul'] + 0.5)):
        evs.insert(rng.randrange(len(evs)) if f == 3 else rng.randrange(len(evs) + 1), 'TRAP')
    return evs


def explore_time(f, n):
    return ROOMS[f] * ROOM_S + ITEMS[f] * LOOT_S / (1 + LOOT_PAR * (n - 1))


def expedition(T, l, n, rng, scale='doc', timer=None):
    party = [fresh(c, l) for c in PARTY[n]]
    if scale == 'rec' and n == 1:
        party[0]['selfrev'] = 1
    timer = timer or TUN[T]['timer']
    E = dict(deaths=0, wipe=False, floors=0, term=False, downs=0, trapdowns=0, trapdmg=0.0, el=0.0, breath=False,
             fights=0, ftime=0.0, why='', xp=0, cause={})
    el, rested = 0.0, False
    for f in (1, 2, 3):
        evs = floor_events(T, f, n, rng)
        nf = sum(e != 'TRAP' for e in evs)
        est = explore_time(f, n) + nf * (EST_FIGHT[T] + FIGHT_OH) + (len(evs) - nf) * TRAP_S
        if f > 1 and el + est + (10 if f == 3 else RETURN_S * f) > timer:
            E['why'] = 'time'
            break
        step = explore_time(f, n) / (len(evs) + 1)
        stop = False
        for i, ev in enumerate(evs):
            # careful leaving (A18): finish the floor and recall if it fits, else walk out before the breath
            cost = [TRAP_S if e == 'TRAP' else EST_FIGHT[T] + FIGHT_OH for e in evs[i:]]
            finish = el + sum(cost) + step * len(cost) + 10
            if not (f == 3 and finish <= timer - 15) and el + step + cost[0] + RETURN_S * f > timer - 15:
                E['why'] = 'time'
                break
            el += step
            if ev == 'TRAP':
                spring_trap(T, f, party, rng, E)
                el += TRAP_S
            else:
                keys = group_keys(ev, n, rng, scale)
                hpm = dmgm = 1.0
                if scale == 'rec':
                    hpm, dmgm = REC[n]['hp'], REC[n]['dmg']
                R = fight(party, keys, rng, n, hpm, dmgm)
                E['fights'] += 1
                E['ftime'] += R['t']
                E['downs'] += R['downs']
                E['deaths'] += R['deaths']
                if R['deaths']:
                    E['cause'][GROUPS[ev][0]] = E['cause'].get(GROUPS[ev][0], 0) + R['deaths']
                E['xp'] += R['xp']
                el += R['t'] + FIGHT_OH
                if R['wipe']:
                    E.update(wipe=True, el=el, why='wipe')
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
            left = sum(1 for e in evs[i + 1:])
            back = 10 if (f == 3 and left == 0) else RETURN_S * f
            if el + back > timer:                        # the breath catches them (10 s4)
                for p in party:
                    if p['st'] != 'dead':
                        p['st'] = 'dead'
                        E['deaths'] += 1
                        E['cause']['숨'] = E['cause'].get('숨', 0) + 1
                E.update(wipe=True, breath=True, el=el, why='breath')
                return E
            if stop or must_retreat(party, n):
                E['why'] = E['why'] or 'hurt'
                break
        else:
            E['floors'] = f
            E['term'] = f == 3
            continue
        break
    E['el'] = el
    return E


def run(T, l, n, trials, rng, scale='doc', timer=None):
    keys = ('deaths', 'downs', 'floors', 'fights', 'ftime', 'trapdowns', 'el', 'xp')
    s = dict.fromkeys(keys, 0.0)
    wipes = anyd = term = breath = stale = 0
    cause = {}
    for _ in range(trials):
        E = expedition(T, l, n, rng, scale, timer)
        for k in keys:
            s[k] += E[k]
        for k, v in E['cause'].items():
            cause[k] = cause.get(k, 0) + v
        wipes += E['wipe']
        anyd += E['deaths'] > 0
        term += E['term']
        breath += E['breath']
        stale += E['why'] == 'stalemate'
    out = {k: v / trials for k, v in s.items()}
    out.update(wipe=wipes / trials, anyd=anyd / trials, term=term / trials, breath=breath / trials,
               stale=stale / trials, ft=s['ftime'] / max(1, s['fights']), cause=cause)
    return out


def cause_str(o, top=4):
    tot = sum(o['cause'].values())
    if not tot:
        return '-'
    return ', '.join(f'{k} {100 * v / tot:.0f}%' for k, v in sorted(o['cause'].items(), key=lambda kv: -kv[1])[:top])


# ----------------------------------------------------------------------------- output helpers
def table(head, rows):
    print('| ' + ' | '.join(head) + ' |')
    print('|' + '---|' * len(head))
    for r in rows:
        print('| ' + ' | '.join(str(x) for x in r) + ' |')
    print()


def ttk(hp, dps):
    return hp / dps if dps > 1e-9 else math.inf


def f0(x):
    return '∞' if x == math.inf else f'{x:.0f}'


def f1(x):
    return '∞' if x == math.inf else f'{x:.1f}'


def pct(x):
    return f'{100 * x:.0f}%'


def srd_dpr(p, ac):
    att = {1: 1, 2: 1, 3: 1, 4: 1}.get(p['l'], 2 if p['l'] < 11 else 3) if p['c'] == 'F' else 1
    bonus = p['flat'] - (2 if (p['c'] == 'F' and p['l'] >= 7 and DUEL) else 0) + p['P']
    ph = min(max((21 - (ac - bonus)) / 20, 0.05), 0.95)
    pc = (21 - p['crit']) / 20
    d = att * (ph * (davg(p['dice']) + p['flat']) + pc * davg(p['dice']))
    p_any = 1 - (1 - ph) ** att
    if p['sneak']:
        d += p_any * p['sneak'] * 3.5 * (1 + pc)
    if p['c'] == 'C' and p['l'] >= 7:
        d += p_any * (4.5 if p['l'] < 14 else 9)
    return d


def group_hp_ttk(g, l, n=4):
    comp = GROUPS[g][1]
    keys = [k for k, c in comp.items() for _ in range(group_count(c, n, GROUPS[g][2], GROUPS[g][2] == 'b' and k == LEADER.get(g)))]
    ps = [make_pc(c, l) for c in PARTY[n]]
    tot = 0.0
    for k in keys:
        m = MON[k]
        d = sum(pc_dps(p, m['ac'], m['sp'], n) for p in ps) * min(1.0, CROWD / n)
        cl = next((p for p in ps if p['c'] == 'C'), None)
        if cl and l >= 5:
            d += sg_rate(cl, m) * len(keys)        # SG hits every enemy, so it shortens each kill
        regen = 10 / 6 if 'regen10' in m['sp'] else 0
        tot += m['hp'] / max(1e-9, d - regen) if d > regen else math.inf
    return tot


# ----------------------------------------------------------------------------- sections
ENTRY = {1: (1, 4), 2: (5, 10), 3: (11, 15)}


def s1():
    print('## 1. 실시간 공격 속도와 명중\n')
    print(f'가정: 조준 명중 {AIM}, 공격 가동률 {UPTIME}. "착탄"은 조준 명중 x (1 - 튕김). '
          'SRD 열은 같은 캐릭터가 턴제로 1라운드에 주는 기대 피해(AC 15).\n')
    for c in 'FRC':
        rows = []
        for l in (1, 2, 3, 4, 5, 7, 9, 11, 13, 15):
            p = make_pc(c, l)
            sw = 6 / p['per']
            e = sw * UPTIME
            hits = [e * AIM * (1 - bounce(ac)) for ac in (12, 15, 18)]
            dps = [pc_dps(p, 15, set(), 4, aim=a) * 6 for a in (0.6, 0.75, 0.85)]
            srd = srd_dpr(p, 15)
            rows.append([l, f"{p['per']:.2f}", f1(sw), f1(e), *[f1(h) for h in hits], *[f1(x) for x in dps],
                         f1(srd), f"x{dps[1] / srd:.1f}"])
        print(f'### {CLS[c]}\n')
        table(['L', '동작(초)', '최대 휘두름/6초', '실효 휘두름/6초', '착탄/6초 AC12', 'AC15', 'AC18',
               '피해/6초 AC15 조준.60', '조준.75', '조준.85', 'SRD 1라운드', '실시간/SRD'], rows)
    print('### 무기별 초당 피해 (파이터 L1, STR +2, 튕김 0, 쉬지 않고 휘두를 때)\n')
    rows = []
    base = (4.5 + 2) / 0.8
    for name, die, per, duel in (('단검', 2.5, .5, 1), ('숏소드/시미터', 3.5, .5, 1), ('레이피어', 4.5, .8, 1),
                                 ('롱소드 한손', 4.5, .8, 1), ('롱소드 양손', 5.5, .8, 0), ('메이스', 3.5, .8, 1),
                                 ('워해머 양손', 5.5, .8, 0), ('그레이트소드(대형 무기 전투)', 2 * 13 / 3, 1.2, 0)):
        dps = (die + 2) / per
        rows.append([name, f'{per}', f'{dps:.1f}', f'x{dps / base:.2f}', f'{(die + 4) / per:.1f}' if duel else '-'])
    table(['무기', '동작(초)', '초당 피해', '롱소드 한손 대비', '결투 +2 (SRD 5.1만)'], rows)
    print('### 몬스터 공격 빈도: 실시간 vs SRD (플레이어 AC 19 기준)\n')
    rows = []
    pf = make_pc('F', 1)
    for k, m in MON.items():
        if not m['ch']:
            continue
        rate6 = sum(6 / per for per, atks in m['ch'] if any(e for e, _ in atks))
        rt = mon_dps(k, dict(pf, ac=19, l=1, c='F')) * 6
        sa, sb = m['srd']
        dmg = sum(eavg(e) for per, atks in m['ch'] for e, _ in atks if e) / max(1, sum(1 for per, atks in m['ch'] for e, _ in atks if e))
        ph = min(max((21 - (19 - sb)) / 20, 0.05), 0.95)
        srd = sa * ph * dmg
        rows.append([m['n'], f1(rate6), f'{sa:g}', f'x{rate6 / sa:.1f}', f1(rt), f1(srd), f'x{rt / srd:.1f}'])
    table(['몬스터', '실시간 공격/6초', 'SRD 공격/라운드', '횟수 배율', '실시간 피해/6초', 'SRD 피해/라운드', '피해 배율'], rows)


def s2():
    print('## 2. 처치 시간 (초, 파티 전원이 한 마리에 집중)\n')
    print('파티: 1인 F/R/C 각각, 2인 F+C, 3인 F+R+C, 4인 F+R+C+F. 별표(*)는 업데이트 굴 몬스터. '
          '등장 레벨 = 티어 시작 레벨, 상한 = 티어 마지막 레벨.\n')
    rows = []
    for k, m in MON.items():
        la, lb = ENTRY[m['tier']]
        t = [ttk(m['hp'], solo_dps(c, la, k)) for c in 'FRC']
        t += [ttk(m['hp'], party_dps(la, n, k)) for n in (2, 3, 4)]
        t += [ttk(m['hp'], party_dps(lb, 4, k))]
        rows.append([m['n'], f'T{m["tier"]}', m['hp'], m['ac'], f'L{la}', *[f1(x) for x in t[:6]], f'L{lb}', f1(t[6])])
    table(['몬스터', '티어', 'HP', 'AC', '레벨', '1인F', '1인R', '1인C', '2인', '3인', '4인', '레벨', '4인'], rows)


def s3():
    print('## 3. 쓰러지기까지 걸리는 시간 (초, 무리 전체가 한 명만 노릴 때)\n')
    print(f'가정: 몬스터 접촉 {CONTACT}, 몬스터 가동률 {M_UPTIME}, 튕김 = 플레이어 AC. '
          '"4인 처치"는 4인 파티가 무리 전체를 쓰러뜨리는 시간. 처치 시간이 쓰러지는 시간보다 길면 집중 공격받은 사람은 쓰러진다.\n')
    for T in (1, 2, 3):
        la, lb = ENTRY[T]
        groups = sorted({g for f in (1, 2, 3) for g in pool(T, f)} | {e for (tt, f), lst in EXTRA.items() if tt == T for e, _ in lst} | {BOSS[T]},
                        key=lambda g: list(GROUPS).index(g))
        rows = []
        for g in groups:
            comp = GROUPS[g][1]
            if not all(k in MON for k in comp):
                continue
            r = [GROUPS[g][0]]
            for l in (la, lb):
                for c in 'FRC':
                    p = make_pc(c, l)
                    dps = sum(mon_dps(k, p) * cnt for k, cnt in comp.items())
                    r.append(f1(p['maxhp'] / dps) if dps else '∞')
            r.append(f1(group_hp_ttk(g, la)))
            flags = sorted({tag for k in comp for per, atks in MON[k]['ch'] for e, tag in atks if tag} |
                           {s for k in comp for s in MON[k]['sp'] if s in ('wail', 'possess', 'breath', 'slow_wave', 'slow52', 'lord', 'lord52', 'wrap', 'regen10', 'corr_body')})
            r.append(', '.join(flags))
            rows.append(r)
        print(f'### {TUN[T]["name"]} (L{la} / L{lb})\n')
        table(['무리', f'F L{la}', f'R L{la}', f'C L{la}', f'F L{lb}', f'R L{lb}', f'C L{lb}', f'4인 처치 L{la}', '특수 효과'], rows)


def tier_groups(T):
    gs = {g for f in (1, 2, 3) for g in pool(T, f)} | {e for (tt, f), lst in EXTRA.items() if tt == T for e, _ in lst} | {BOSS[T]}
    return [g for g in GROUPS if g in gs and all(k in MON for k in GROUPS[g][1])]


def s3b(trials, rng):
    print('### 3.1 전투 한 판 몬테카를로 (HP와 자원이 가득한 파티, 티어 시작 레벨)\n')
    print('쓰러짐 = 한 명 이상 HP 0. 사망 = 출혈 30초 안에 못 살림 또는 전멸. 피해 = 파티 최대 HP 대비 받은 피해. '
          '1인 = 파이터 혼자, 4인 = F+R+C+F.\n')
    for T in (1, 2, 3):
        rows = []
        for g in tier_groups(T):
            r = [GROUPS[g][0]]
            for l in ENTRY[T]:
                for n in (1, 4):
                    down = dead = 0
                    dur = dmg = 0.0
                    for _ in range(trials):
                        party = [fresh(c, l) for c in PARTY[n]]
                        hp0 = sum(p['maxhp'] for p in party)
                        R = fight(party, group_keys(g, n, rng), rng, n)
                        down += R['downs'] > 0
                        dead += R['deaths'] > 0
                        dur += R['t']
                        dmg += 1 - sum(p['hp'] for p in party if p['st'] == 'ok') / hp0
                    r.append(f'{pct(down / trials)} / {pct(dead / trials)} / {dur / trials:.0f}초 / {pct(dmg / trials)}')
            rows.append(r)
        la, lb = ENTRY[T]
        print(f'#### {TUN[T]["name"]}\n')
        table(['무리', f'1인 L{la}: 쓰러짐/사망/시간/피해', f'4인 L{la}', f'1인 L{lb}', f'4인 L{lb}'], rows)


def rating(adj, l, n):
    e, m, h, d = (x * n for x in THR[l])
    if adj > 1.5 * d:
        return 'Deadly+'
    return 'Deadly' if adj > d else 'Hard' if adj > h else 'Medium' if adj > m else 'Easy' if adj > e else 'Trivial'


def adjusted(keys, n):
    xp = sum(MON[k]['xp'] for k in keys)
    cnt = len(keys)
    idx = 0 if cnt == 1 else 1 if cnt == 2 else 2 if cnt <= 6 else 3 if cnt <= 10 else 4 if cnt <= 14 else 5
    if n < 3:
        idx = min(idx + 1, 5)
    return xp, xp * [1, 1.5, 2, 2.5, 3, 4][idx]


def extra_xp(g):
    return 700 if g == 'coffin' else sum(MON[k]['xp'] for k in GROUPS[g][1])


def static_keys(g, n):
    comp = GROUPS[g][1]
    return [k for k, c in comp.items() for _ in range(group_count(c, n, GROUPS[g][2], GROUPS[g][2] == 'b' and k == LEADER.get(g)))]


def s4():
    print('## 4. SRD 조우 예산 (2014 DMG 방식)\n')
    print('첫 도착 레벨(T1 L1, T2 L5, T3 L11)과 문서 권장 상한(L4, L10, L15)에서 판정. Deadly+ = Deadly 기준의 1.5배 초과.\n')
    flagged = []
    for T in (1, 2, 3):
        la, lb = ENTRY[T]
        groups = sorted({g for f in (1, 2, 3) for g in pool(T, f)} | {e for (tt, f), lst in EXTRA.items() if tt == T for e, _ in lst} | {BOSS[T]},
                        key=lambda g: list(GROUPS).index(g))
        rows = []
        for g in groups:
            if not all(k in MON for k in GROUPS[g][1]):
                continue
            r = [GROUPS[g][0]]
            for n in (1, 2, 3, 4):
                keys = static_keys(g, n)
                xp, adj = adjusted(keys, n)
                rt = rating(adj, la, n)
                r.append(f'{len(keys)}마리 {adj:,.0f} {rt}')
                if rt == 'Deadly+':
                    flagged.append((TUN[T]['name'], GROUPS[g][0], n, la, adj / (THR[la][3] * n)))
            xp, adj = adjusted(static_keys(g, 4), 4)
            r.append(rating(adj, lb, 4))
            rows.append(r)
        print(f'### {TUN[T]["name"]}\n')
        table(['무리', f'1인 L{la}', f'2인 L{la}', f'3인 L{la}', f'4인 L{la}', f'4인 L{lb}'], rows)
    print('### 원정 1회 총 XP vs 하루 모험 예산 (4인, 1인당)\n')
    rows = []
    for T in (1, 2, 3):
        la, lb = ENTRY[T]
        tot = 0.0
        for f in (1, 2, 3):
            pl = pool(T, f)
            ng = math.floor(GN[f] * TUN[T]['gmul'] + 0.5)
            tot += ng * sum(HOSTILE.get(g, 1) * adjusted(static_keys(g, 4), 4)[0] for g in pl) / len(pl)
            for g, mean in EXTRA.get((T, f), []):
                tot += mean * extra_xp(g)
        tot += adjusted(static_keys(BOSS[T], 4), 4)[0]
        per = tot / 4
        rows.append([TUN[T]['name'], f'{tot:,.0f}', f'{per:,.0f}', f'{per / DAY[la]:.1f}일치 (L{la})', f'{per / DAY[lb]:.1f}일치 (L{lb})'])
    table(['굴', '원정 총 XP(전투, 전체 클리어)', '1인당', '하루 예산 대비', ''], rows)
    return flagged


def s5():
    print('## 5. 회복 경제 (원정 1회 = 긴 휴식 1회)\n')
    print('4인 F+R+C+F. 클레릭 슬롯은 상처 치료 업캐스트(생명의 사도 포함)로 환산, 6레벨 슬롯은 치유(78). '
          '"되살릴 수 있는 횟수"는 회복 총량 / 평균 최대 HP.\n')
    rows = []
    for l in range(1, 16):
        ps = [make_pc(c, l) for c in PARTY[4]]
        cl = ps[2]
        w = md(cl['ab']['WIS'])
        slot_heal = sum(cnt * cw_avg(i + 1, w) for i, cnt in enumerate(SLOTS[l]))
        T = tier_of(l)
        pots = 4 * POTIONS[T][0] * eavg(POTIONS[T][1], 0)
        sw = 2 * (2 if l < 4 else 3 if l < 10 else 4) * (5.5 + l)
        hd = sum(max(1, l // 2) * (p['hd'] / 2 + 0.5 + md(p['ab']['CON'])) for p in ps)
        pres = (5 * l) if l >= 3 else 0
        tot = slot_heal + pots + sw + hd + pres
        hp = sum(p['maxhp'] for p in ps)
        avg = hp / 4
        pot1 = eavg(POTIONS[T][1], 0)
        rows.append([l, f0(hp), f0(slot_heal), f0(pots), f0(sw), f0(hd), f0(pres), f0(tot), f'{tot / hp:.2f}',
                     f'{tot / avg:.1f}', f'{pot1:.0f} ({100 * pot1 / avg:.0f}%)',
                     f'{eavg("2d4+2", 0) / avg * 100:.0f}%'])
    table(['L', '파티 최대 HP', '클레릭 슬롯', '물약', '재기 x2', '짧은 휴식 HD', '생명 보존 1회', '총 회복', '총/파티 HP',
           '되살릴 수 있는 횟수', '물약 1병 (평균 HP 대비)', '상점 물약(2d4+2) 대비'], rows)


def s6():
    print('## 6. 함정 피해 vs HP (티어 배율 x1/x2/x4)\n')
    print('수동 내성(10 + 내성 보정)이 함정 DC(층 10/12/15 + 티어 +5/+10) 이상이면 절반. 로그 L7+ 회피는 DEX 함정에서 성공 0 / 실패 절반. '
          '화살은 6발 각각 AC 튕김(가정 A15). 확률은 HP 가득일 때 한 번에 쓰러질 확률(F/R/C).\n')
    rows = []
    for key, name, base, ab, where in TRAPS:
        if not base:
            continue
        for T in (1, 2, 3):
            l = ENTRY[T][0]
            for f in (1, 2, 3):
                if not where(T, f):
                    continue
                r = [name, f'T{T} {f}층', f'L{l}', trap_dc(key, T, f)]
                avg_dd = trap_raw_dist(key, base, T, f, 10)
                r.append(f'{sum(v * p for v, p in avg_dd.items()):.0f} / {max(avg_dd):.0f}')
                probs = []
                for c in 'FRC':
                    p = make_pc(c, l)
                    fac = trap_factor(key, ab, T, f, p)
                    dd = trap_raw_dist(key, base, T, f, p['ac'])
                    probs.append(sum(q for v, q in dd.items() if v * fac >= p['maxhp']))
                r += [('절반' if 10 + make_pc(c, l)['sv'][ab] >= trap_dc(key, T, f) else '전부') for c in 'FRC']
                r += [pct(x) for x in probs]
                rows.append(r)
    table(['함정', '굴/층', '도착 레벨', '내성 DC', '피해 평균/최대(튕김 없음)', 'F 내성', 'R 내성', 'C 내성', 'F 즉사', 'R 즉사', 'C 즉사'], rows)
    print('### 함정 발견: 최고 수동 지각 vs 숨김 DC\n')
    rows = []
    for T in (1, 2, 3):
        for l in ENTRY[T]:
            best = max(make_pc(c, l)['pp'] for c in 'FRC')
            rows.append([TUN[T]['name'], f'L{l}', best] + [f'{hide_dc(T, f)} ({"보임" if best >= hide_dc(T, f) else "안 보임"})' for f in (1, 2, 3)]
                        + [pct(p_succ(best - 10, hide_dc(T, 3)))])
    table(['굴', '레벨', '최고 수동 지각', '1층 숨김 DC', '2층', '3층', '3층 살피기 1회 성공'], rows)


def s7():
    print('## 7. 내성\n')
    print('### 7.1 플레이어 쪽 DC\n')
    rows = []
    for l in (1, 3, 5, 8, 9, 11, 12, 13, 15):
        f, r, c = make_pc('F', l), make_pc('R', l), make_pc('C', l)
        rows.append([l, c['dc'], 8 + md(f['ab']['STR']) + f['P'], 8 + md(r['ab']['DEX']) + r['P']])
    table(['L', '클레릭 주문 DC', '파이터 넘어뜨리기 DC', '로그 교활한 일격 DC'], rows)
    print('### 7.2 몬스터가 내성에 실패할 확률 (해당 굴 시작 레벨의 클레릭 DC)\n')
    rows = []
    for k, m in MON.items():
        dc = make_pc('C', ENTRY[m['tier']][0])['dc']
        adv = 'magic_res' in m['sp']
        r = [m['n'], f"L{ENTRY[m['tier']][0]} DC{dc}"]
        for ab in ('WIS', 'DEX', 'CON', 'CHA'):
            r.append(pct(1 - p_succ(m['sv'][ab], dc, adv)))
        r.append(pct(1 - p_succ(m['sv']['WIS'], dc, 'turn_adv' in m['sp'])) if 'undead' in m['sp'] else '-')
        r.append('가능' if 'humanoid' in m['sp'] else '불가')
        rows.append(r)
    table(['몬스터', '기준', 'WIS 실패(명령, 영혼 수호자)', 'DEX(신성한 불길)', 'CON(상처 입히기, 해악)', 'CHA(추방)', '언데드 퇴치', '인간형 속박'], rows)
    print('### 7.3 플레이어가 몬스터 효과에 실패할 확률과 통제 상실 시간\n')
    print('통제 상실 = 직접 조작할 수 없는 시간. 반복 내성은 6초마다. 위험도는 실패 1회의 결과.\n')
    eff = [  # name, ability, dc, repeat?, maxdur, tiers, consequence
        ('구울/가스트 마비 (문서: 60초, 6초마다 재굴림)', 'CON', 10, True, 60, 2, '마비 중 근접은 모두 치명타, 끌려감'),
        ('구울/가스트 마비 (SRD 5.2: 다음 턴 끝까지)', 'CON', 10, False, 6, 2, '같음, 약 6초'),
        ('미라 무서운 눈길', 'WIS', 11, False, 6, 2, '겁먹음(지속 시간 문서에 없음, 6초 가정)'),
        ('미라 부패 (내성 없음)', 'CON', 99, False, 9999, 2, '회복 불가 + 최대 HP 감소(속도 미정)'),
        ('밴시 통곡 (문서 전용, SRD에 없음)', 'CON', 13, False, 30, 2, 'HP 0 (즉시 쓰러짐), 9m 전원'),
        ('고스트 빙의', 'CHA', 13, False, 30, 2, '캐릭터를 빼앗겨 동료를 공격'),
        ('와이트 생명 흡수', 'CON', 13, False, 0, 2, '최대 HP 감소'),
        ('레이스 생명 흡수', 'CON', 14, False, 0, 2, '최대 HP 감소'),
        ('뱀파이어 스폰 물기 (SRD 5.2)', 'CON', 14, False, 0, 2, '최대 HP 감소'),
        ('젤라틴 큐브 삼키기', 'DEX', 12, False, 12, 1, '6초마다 3d6, 운동 DC 12로 탈출'),
        ('스톤 골렘 둔화 (문서: 60초, 재굴림 없음)', 'WIS', 17, False, 60, 3, '공격 속도 절반 60초'),
        ('스톤 골렘 감속 (SRD 5.2: 재굴림)', 'WIS', 17, True, 60, 3, '공격 속도 절반'),
        ('드래곤 화염 숨 16d6', 'DEX', 17, False, 0, 3, '평균 56 / 성공 28'),
        ('퍼플 웜 삼키기 (문서 DEX 19)', 'DEX', 19, False, 9999, 3, '6초마다 6d6, 로그만 탈출 가능'),
        ('퍼플 웜 삼키기 (SRD 5.2 STR 19)', 'STR', 19, False, 9999, 3, '6초마다 5d6, 30 피해 + 웜 CON 실패로 탈출'),
        ('아우렌 왕 눈길 (문서 DC 16)', 'WIS', 16, False, 6, 3, '겁먹음, 5 이상 실패 시 마비'),
        ('아우렌 왕 눈길 (SRD 5.2 DC 17)', 'WIS', 17, False, 6, 3, '6d6+4 정신 + 마비'),
        ('인간형 속박 (문서만, 5.1 주문)', 'WIS', 17, True, 60, 3, '마비, 근접 자동 치명타'),
        ('해악 14d6', 'CON', 17, False, 0, 3, '평균 49 / 성공 24.5'),
    ]
    rows = []
    for name, ab, dc, rep, dur, T, cons in eff:
        r = [name, f'{ab} {dc if dc < 99 else "-"}']
        for c in 'FRC':
            p = make_pc(c, ENTRY[T][0])
            pf = 1.0 if dc >= 99 else 1 - p_succ(p['sv'][ab], dc)
            if rep:
                e = 6 * (1 - pf ** (dur / 6)) / (1 - pf) if pf < 1 else dur
            else:
                e = dur
            r.append(f'{pct(pf)} / {"영구" if e >= 9999 else f"{e:.0f}초"}' if dur else pct(pf))
        r.append(f'L{ENTRY[T][0]}')
        r.append(cons)
        rows.append(r)
    table(['효과', '내성', 'F 실패/평균 상실', 'R', 'C', '레벨', '실패하면'], rows)


def s8(trials, rng):
    print('## 8. 1인 vs 4인 공정성 (몬테카를로)\n')
    print('같은 레벨, 같은 굴을 1~4인이 전체 클리어를 노릴 때. 문서 = 07 §2 인원 보정, 제안 = 아래 REC 표(무리 마리 수 확률 반올림 + 단독/보스 HP와 피해 배율).\n')
    print('REC: ' + ', '.join(f'{n}인 마리x{REC[n]["cnt"]} 단독 HPx{REC[n]["hp"]} 피해x{REC[n]["dmg"]}' for n in (1, 2, 3, 4)) + '\n')
    print('숨 타이머는 켠 상태(실제 규칙)와 끈 상태(전투만) 둘 다 본다. 칸 = 1인당 사망 / 전멸 / 끝낸 층.\n')
    for timer, label in ((None, '숨 켬'), (10 ** 9, '숨 끔')):
        rows, solo = [], []
        for T, l in ((1, 1), (1, 3), (2, 5), (2, 8), (3, 11), (3, 14)):
            for scale in ('doc', 'rec'):
                r = [TUN[T]['name'], f'L{l}', '문서' if scale == 'doc' else '제안']
                for n in (1, 2, 3, 4):
                    o = run(T, l, n, trials, rng, scale, timer)
                    r.append(f'{o["deaths"] / n:.2f} / {pct(o["wipe"])} / {o["floors"]:.1f}')
                    if n == 1:
                        solo.append([TUN[T]['name'], f'L{l}', '문서' if scale == 'doc' else '제안', cause_str(o)])
                rows.append(r)
        print(f'### {label}\n')
        table(['굴', '레벨', '보정', '1인', '2인', '3인', '4인'], rows)
        print(f'1인 사망 원인 ({label})\n')
        table(['굴', '레벨', '보정', '원인'], solo)


def s8b(trials, rng):
    print('### 8.1 전투 1회당, 1인당 사망 확률과 쓰러짐 (그 티어의 모든 무리와 보스를 같은 비중으로, 자원 가득)\n')
    print('원정 단위 표는 인원마다 도달하는 층이 달라 비교가 흐려진다. 이 표가 공정성의 기준이다. 칸 = 사망% / 쓰러짐 횟수 (1인당, 전투 1회당).\n')
    rows = []
    for T, l in ((1, 1), (1, 3), (2, 5), (2, 8), (3, 11), (3, 14)):
        for scale in ('doc', 'rec'):
            r = [TUN[T]['name'], f'L{l}', '문서' if scale == 'doc' else '제안']
            vals = []
            for n in (1, 2, 3, 4):
                deaths = downs = fights = 0
                for g in tier_groups(T):
                    for _ in range(trials):
                        party = [fresh(c, l) for c in PARTY[n]]
                        if scale == 'rec' and n == 1:
                            party[0]['selfrev'] = 1
                        hpm, dmgm = (REC[n]['hp'], REC[n]['dmg']) if scale == 'rec' else (1.0, 1.0)
                        R = fight(party, group_keys(g, n, rng, scale), rng, n, hpm, dmgm)
                        deaths += R['deaths']
                        downs += R['downs']
                        fights += 1
                vals.append(deaths / (fights * n))
                r.append(f'{100 * deaths / (fights * n):.1f}% / {downs / (fights * n):.2f}')
            r.append(f'x{vals[0] / vals[3]:.0f}' if vals[3] > 0 else ('x∞' if vals[0] > 0 else '-'))
            rows.append(r)
    table(['굴', '레벨', '보정', '1인', '2인', '3인', '4인', '1인/4인 사망 배율'], rows)


def s8c(trials, rng):
    print('### 8.2 4인 기준을 어렵게 하는 손잡이 (숨 끔, 4인: 사망/원정 / 전멸 / 쓰러짐 / 끝낸 층)\n')
    rows, keep = [], dict(REC[4])
    for label, k in (('현재', dict(cnt=1, hp=1, dmg=1)), ('마리 x1.5', dict(cnt=1.5, hp=1, dmg=1)),
                     ('피해 x1.5', dict(cnt=1, hp=1, dmg=1.5)), ('HP x1.5 + 피해 x1.5', dict(cnt=1, hp=1.5, dmg=1.5)),
                     ('마리 x1.5 + 피해 x1.5', dict(cnt=1.5, hp=1, dmg=1.5))):
        REC[4] = k
        r = [label]
        for T, l in ((1, 1), (1, 3), (2, 5), (2, 8), (3, 11), (3, 14)):
            o = run(T, l, 4, trials, rng, 'rec', 10 ** 9)
            r.append(f'{o["deaths"]:.2f} / {pct(o["wipe"])} / {o["downs"]:.1f} / {o["floors"]:.1f}')
        rows.append(r)
    REC[4] = keep
    table(['4인 보정', 'T1 L1', 'T1 L3', 'T2 L5', 'T2 L8', 'T3 L11', 'T3 L14'], rows)


def s9(curve):
    print('## 9. 숨 타이머 압박\n')
    print(f'가정: 방당 {ROOM_S:.0f}초, 물건당 {LOOT_S}초(추가 인원 효율 {LOOT_PAR}), 전투당 준비/뒤처리 {FIGHT_OH:.0f}초, '
          f'함정당 {TRAP_S:.0f}초, 한 층 걸어 올라가기 {RETURN_S:.0f}초. 전투 시간은 4인 몬테카를로 평균(티어 시작 레벨).\n')
    rows = []
    for T in (1, 2, 3):
        la = ENTRY[T][0]
        for n in (1, 4):
            ft = curve[(T, la)]['ft'] if n == 4 else curve[(T, la)]['ft'] * 2.0
            cum = 0.0
            r = [TUN[T]['name'], f'{n}인']
            for f in (1, 2, 3):
                ng = math.floor(GN[f] * TUN[T]['gmul'] + 0.5) + (1 if f == 3 else 0) + sum(x for (tt, ff), lst in EXTRA.items() if tt == T and ff == f for _, x in lst)
                nt = math.floor(TN[f] * TUN[T]['tmul'] + 0.5)
                ex = explore_time(f, n)
                tot = ex + ng * (ft + FIGHT_OH) + nt * TRAP_S
                cum += tot
                back = 10 if f == 3 else RETURN_S * f
                r.append(f'{tot:.0f}초 (누적 {cum:.0f}+귀환 {back:.0f} = {cum + back:.0f})')
            r.append(f"{TUN[T]['timer']}초")
            r.append('가능' if cum + 10 <= TUN[T]['timer'] else f'불가 ({(cum + 10) / TUN[T]["timer"]:.1f}배)')
            rows.append(r)
    table(['굴', '인원', '1층', '2층', '3층(종착 포함)', '숨', '전체 클리어'], rows)
    print('1인 전투 시간은 4인 평균의 2배로 가정(무리 0.5배, 화력 0.25배).\n')
    print('### 9.1 민감도: 방당 시간과 "급하게 달리기" 전략 (4인, 전체 클리어 + 종착점 귀환에 드는 초)\n')
    print('급하게 = 줍기 없음, 방당 시간 60%, 무리 절반은 은신으로 피함.\n')
    rows = []
    for T in (1, 2, 3):
        ft = curve[(T, ENTRY[T][0])]['ft']
        r = [TUN[T]['name'], f"{TUN[T]['timer']}초"]
        for room, loot, fights in ((10, 1, 1), (15, 1, 1), (20, 1, 1), (15 * 0.6, 0, 0.5)):
            cum = 10.0
            for f in (1, 2, 3):
                ng = math.floor(GN[f] * TUN[T]['gmul'] + 0.5) * fights + (1 if f == 3 else 0)
                nt = math.floor(TN[f] * TUN[T]['tmul'] + 0.5)
                cum += ROOMS[f] * room + loot * ITEMS[f] * LOOT_S / (1 + LOOT_PAR * 3) + ng * (ft + FIGHT_OH) + nt * TRAP_S
            r.append(f'{cum:.0f} ({cum / TUN[T]["timer"]:.2f}배)')
        rows.append(r)
    table(['굴', '숨', '방 10초', '방 15초(기준)', '방 20초', '급하게'], rows)


def s10():
    print('## 10. 레벨 곡선 (전체 클리어 기준, 전투 XP는 인원으로 나눔)\n')
    rows = []
    for T in (1, 2, 3):
        for n in (1, 4):
            tot = 0.0
            for f in (1, 2, 3):
                pl = pool(T, f)
                ng = math.floor(GN[f] * TUN[T]['gmul'] + 0.5)
                tot += ng * sum(HOSTILE.get(g, 1) * sum(MON[k]['xp'] for k in static_keys(g, n)) for g in pl) / len(pl)
                for g, mean in EXTRA.get((T, f), []):
                    tot += mean * extra_xp(g)
            tot += sum(MON[k]['xp'] for k in static_keys(BOSS[T], n))
            ms = {1: 100, 2: 2000, 3: 10000}[T]
            per = tot / n + ms
            la, lb = ENTRY[T]
            need = LVL_XP[lb - 1] - LVL_XP[la - 1]
            rows.append([TUN[T]['name'], f'{n}인', f'{tot:,.0f}', f'{per:,.0f}', f'L{la}->L{lb}: {need:,}', f'{need / per:.1f}회'])
    table(['굴', '인원', '전투 XP 합', '파티 XP/원정(마일스톤 포함)', '티어 안에서 필요한 XP', '필요 원정 수'], rows)
    print('첫 도착 레벨: XP는 긴 휴식(마을)에서만 레벨로 바뀌므로 첫 원정의 1~3층은 모두 L1이다. '
          'T2는 허가증 조건 L5, T3는 L11이 첫 도착 레벨의 하한이다.\n')


def curve_table(curve, title):
    print(title + '\n')
    rows = []
    for l in range(1, 16):
        r = [l]
        for T in (1, 2, 3):
            o = curve.get((T, l))
            if o is None:
                r += ['', '', '']
                continue
            mark = '' if l >= ENTRY[T][0] else ' (허가 전)'
            r += [f'{o["deaths"]:.2f}{mark}', pct(o['wipe']), f'{o["downs"]:.1f}', f'{o["floors"]:.1f} / {pct(o["term"])}']
        rows.append(r)
    table(['L'] + [f'T{T} {h}' for T in (1, 2, 3) for h in ('사망/원정', '전멸', '쓰러짐', '층/종착')], rows)
    rows = []
    for T in (1, 2, 3):
        for l in (ENTRY[T][0], ENTRY[T][0] + 2, ENTRY[T][1]):
            o = curve.get((T, l))
            if o is not None:
                rows.append([TUN[T]['name'], f'L{l}', f'{o["deaths"]:.2f}', cause_str(o)])
    table(['굴', '레벨', '사망/원정', '사망 원인 비율'], rows)


def ascii_curve(curve):
    print('```')
    print('기대 사망/원정 (4인, #=0.1명)')
    for T in (1, 2, 3):
        print(TUN[T]['name'])
        for l in range(1, 16):
            o = curve.get((T, l))
            if o is None or l < ENTRY[T][0] - 1:
                continue
            print(f'  L{l:>2} {"#" * int(round(o["deaths"] * 10)):<45} {o["deaths"]:.2f}  전멸 {pct(o["wipe"])}')
    print('```\n')


def selfcheck():
    assert bounce(25) == 0.75 and bounce(19) == 0.45 and bounce(8) == 0
    assert [make_pc(c, 1)['maxhp'] for c in 'FRC'] == [12, 9, 10], 'doc 02 s10.1 start HP'
    assert [make_pc(c, 1)['ac'] for c in 'FRC'] == [19, 13, 18], 'doc 02 s10.1 start AC'
    assert parse('3d6+4+6d6') == (((3, 6), (6, 6)), 4)
    assert abs(sum(dist(((2, 6),)).values()) - 1) < 1e-9
    assert static_keys('gob_guard', 1) == ['gob_minion', 'gob_warrior'], 'per-type rounding, min 1'
    assert static_keys('boss1', 1).count('gob_boss') == 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--trials', type=int, default=80)
    ap.add_argument('--seed', type=int, default=7)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')     # -I ignores PYTHONIOENCODING; Korean tables need UTF-8
    rng = random.Random(a.seed)
    use_stats('52')
    selfcheck()
    print('# 던전은 돈이다 난이도 모델 출력 (SRD 5.2 보정 수치)\n')
    print(f'trials={a.trials}, seed={a.seed}\n')
    s1()
    s2()
    s3()
    s3b(max(20, a.trials // 2), rng)
    flagged = s4()
    print('### Deadly+ 무리 목록\n')
    table(['굴', '무리', '인원', '레벨', 'Deadly 기준 대비'], [[t, g, n, f'L{l}', f'{x:.1f}배'] for t, g, n, l, x in flagged])
    s5()
    s6()
    s7()
    curve = {}
    for T in (1, 2, 3):
        for l in range(1, 16):
            if l < ENTRY[T][0] - 2:
                continue
            curve[(T, l)] = run(T, l, 4, a.trials, rng)
    print('## 난이도 곡선: 원정당 기대 사망 (4인, SRD 5.2 수치)\n')
    curve_table(curve, '사망/원정 = 원정 1회에서 죽는 플레이어 수 평균. 층/종착 = 끝낸 층 수 평균 / 종착점 클리어 비율.')
    ascii_curve(curve)
    rows = []
    for (T, l), o in sorted(curve.items()):
        if l in ENTRY[T]:
            rows.append([TUN[T]['name'], f'L{l}', f1(o['ft']), f'{o["fights"]:.1f}', f'{o["el"]:.0f}', f'{o["downs"]:.2f}', f'{o["trapdowns"]:.2f}', pct(o['breath']), pct(o['stale']), f'{o["xp"]:,.0f}'])
    table(['굴', '레벨', '평균 전투 시간(초)', '전투 수', '원정 시간(초)', '쓰러짐', '함정 쓰러짐', '숨에 삼켜짐', '교착 후퇴', '처치 XP'], rows)
    nt = {}
    for T in (1, 2, 3):
        for l in range(ENTRY[T][0], 16):
            nt[(T, l)] = run(T, l, 4, a.trials, rng, timer=10 ** 9)
    print('## 난이도 곡선 B: 숨 타이머를 끄고 전체 클리어를 강행할 때 (전투만의 난이도)\n')
    curve_table(nt, '숨이 깊은 층을 막아서 곡선 A에서는 보스가 거의 나오지 않는다. 이 표는 전투 자체가 얼마나 위험한지를 본다.')
    ascii_curve(nt)
    s8(max(10, a.trials // 2), rng)
    s8b(max(10, a.trials // 3), rng)
    s8c(max(10, a.trials // 2), rng)
    s9(curve)
    s10()
    print('## 민감도 (4인, 숨 끄고 전체 클리어 강행: 사망/원정 / 전멸)\n')
    global AIM, CONTACT, CROWD
    rows = []
    base = (AIM, CONTACT, CROWD)
    for label, aim, con, crowd in (('기준', *base), ('조준 0.60', 0.60, base[1], base[2]), ('조준 0.85', 0.85, base[1], base[2]),
                                   ('초보 접촉 0.80', base[0], 0.80, base[2]), ('숙련 접촉 0.45', base[0], 0.45, base[2]),
                                   ('초보 (조준 0.60 + 접촉 0.80)', 0.60, 0.80, base[2]), ('몰림 없음 (4명 모두 휘두름)', base[0], base[1], 4.0)):
        AIM, CONTACT, CROWD = aim, con, crowd
        r = [label]
        for T, l in ((1, 1), (1, 3), (2, 5), (2, 8), (3, 11), (3, 14)):
            o = run(T, l, 4, max(10, a.trials // 2), rng, timer=10 ** 9)
            r.append(f'{o["deaths"]:.2f} / {pct(o["wipe"])}')
        rows.append(r)
    AIM, CONTACT, CROWD = base
    table(['가정', 'T1 L1', 'T1 L3', 'T2 L5', 'T2 L8', 'T3 L11', 'T3 L14'], rows)
    print('## 문서 수치 vs SRD 5.2 수치\n')
    use_stats('doc')
    rows = []
    for T, l in ((1, 1), (1, 3), (2, 5), (2, 6), (2, 8), (2, 10), (3, 11), (3, 13), (3, 15)):
        o = run(T, l, 4, a.trials, rng)
        ob = run(T, l, 4, a.trials, rng, timer=10 ** 9)
        n52, b52 = curve[(T, l)], nt[(T, l)] if (T, l) in nt else curve[(T, l)]
        rows.append([TUN[T]['name'], f'L{l}', f'{o["deaths"]:.2f} / {pct(o["wipe"])} / {o["floors"]:.1f}',
                     f'{n52["deaths"]:.2f} / {pct(n52["wipe"])} / {n52["floors"]:.1f}',
                     f'{ob["deaths"]:.2f} / {pct(ob["wipe"])}', f'{b52["deaths"]:.2f} / {pct(b52["wipe"])}'])
    table(['굴', '레벨', '문서 수치(숨 켬): 사망/전멸/층', 'SRD 5.2(숨 켬)', '문서(숨 끔): 사망/전멸', 'SRD 5.2(숨 끔)'], rows)
    print('### 보스 방 한 판 (4인, 자원 가득, 문서 수치 vs SRD 5.2)\n')
    rows = []
    for T in (1, 2, 3):
        for l in ENTRY[T]:
            r = [GROUPS[BOSS[T]][0], f'L{l}']
            for st in ('doc', '52'):
                use_stats(st)
                down = dead = wipe = 0
                for _ in range(a.trials):
                    party = [fresh(c, l) for c in PARTY[4]]
                    R = fight(party, group_keys(BOSS[T], 4, rng), rng, 4)
                    down += R['downs'] > 0
                    dead += R['deaths']
                    wipe += R['wipe']
                r.append(f'{pct(down / a.trials)} / {dead / a.trials:.2f} / {pct(wipe / a.trials)}')
            rows.append(r)
    table(['보스 방', '레벨', '문서: 쓰러짐/사망/전멸', 'SRD 5.2: 쓰러짐/사망/전멸'], rows)
    use_stats('doc')
    rows = []
    for k in FIX52:
        d, f = MON_DOC[k], MON_52[k]
        la = ENTRY[d['tier']][0]
        use_stats('doc')
        t_doc = d['hp'] / max(1e-9, party_dps(la, 4, k))
        dps_doc = mon_dps(k, make_pc('F', la)) * 6
        use_stats('52')
        t_52 = f['hp'] / max(1e-9, party_dps(la, 4, k))
        dps_52 = mon_dps(k, make_pc('F', la)) * 6
        rows.append([d['n'], f'L{la}', f'{d["ac"]}/{d["hp"]} -> {f["ac"]}/{f["hp"]}', f'{f1(t_doc)} -> {f1(t_52)}', f'{f1(dps_doc)} -> {f1(dps_52)}'])
    table(['몬스터', '레벨', 'AC/HP 문서 -> 5.2', '4인 처치 시간(초)', '파이터에게 주는 피해/6초'], rows)
    use_stats('52')


if __name__ == '__main__':
    main()
