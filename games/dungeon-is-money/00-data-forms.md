# 00 공통 폼 (데이터 규약)

> 범위: 모든 문서 · 상태: 완료 (2026-12-02, 경제 시뮬레이션 v2 수치 반영. 고용 동료 품삯과 새 XP 표 반영. 위협 필드·모듈·트리거·숨구멍 추가). 2026-12-05: Actor에 생물 종류 `type` 추가, Species와 Background 폼(4.2절) 추가, RoadEvent 폼(19장) 추가 · 상위 문서: [README](README.md)
>
> **첫 던전은 지하감옥이다(디자이너 2026-12-07).** 모양, 방, 해골, 돈의 자리는 [17 지하감옥 문서](17-prison.md)가 먼저고, 품삯 굴은 지하감옥으로 읽는다. 08에서 남는 것은 17 문서 12장에 있다.
> **2026-12-06 밤 던전을 새로 짰다.** 던전 규칙의 원본은 [08 던전 문서](08-dungeon.md)다. 이 문서에 남은 던전 이야기(옛 08의 절 번호, 윗갱·아랫갱·수직갱·깊이·단 같은 옛 말)는 08 던전 문서 15장의 표로 읽는다. 던전의 폼은 08 던전 문서 16.1절의 Room, Hook, Mood 폼을 더한다. 클로커와 다크맨틀은 없앴다(디자이너 2026-12-07, 08 10.2절). `light_seek`, `snuff`, `flame_lean`, `ride_heavy`의 예는 읽지 않는다.

## 1. 목적과 원칙

- 게임의 모든 콘텐츠(인물, 몬스터, 물건, 함정, 방, 굴, 의뢰, 대사, 상호작용)는 이 문서의 **공통 폼**에 맞춰 데이터로 적는다.
- 코드는 폼을 읽어서 동작한다. 특정 몬스터나 특정 함정을 위한 코드를 따로 쓰지 않는다.
- 새 콘텐츠를 늘릴 때는 데이터 한 줄을 추가한다. 새 폼이나 새 효과 종류가 필요할 때만 코드를 고친다.
- 01~15 문서의 표는 모두 이 폼들의 실제 값(인스턴스)이다. 문서와 데이터가 다르면 이 문서의 폼을 기준으로 맞춘다.
- 폼은 서로를 id로 참조한다. 같은 내용을 두 곳에 적지 않는다.

### 1.1 폼 한눈에 보기

```
Entity (모든 존재의 바탕)
 ├─ Actor (플레이어, NPC, 몬스터) ── Behavior, Dialogue, Attack, Feature
 │    └─ 플레이어: Class, Species, Background (4.1절, 4.2절)
 ├─ Item (물건) ── Weapon, Armor 블록
 └─ WorldObject (문, 상자, 기둥 등)

Effect (모든 결과의 공통 단위)  ← Attack, Spell, Feature, Trap, Status, Reaction, Verb, Quest가 모두 이걸 쓴다
Trigger (언제 일어나나)        ← Trap, Status, Behavior, Reaction이 쓴다
Check (판정)                  ← Verb, Trap, Attack, Spell이 쓴다

Material, Status, Reaction      물리 상호작용
Verb, Request, Lie, Crime       플레이어 상호작용과 자유도
Room, Tunnel, Group             던전 생성
QuestTemplate, StoryArc, Clue   의뢰와 이야기
RoadEvent                       마차 길 사건 (19장)
Constants                       전역 수치
```

## 2. 공통 규약

| 항목 | 규칙 | 예 |
|------|------|----|
| id | 영어 소문자와 밑줄. 폼 종류를 앞에 붙이지 않는다. 전체에서 겹치지 않는다. 예외: Clue는 단서 번호(01 세계관 9.3절)를 따라 `clue_01`처럼 쓴다. | `goblin_warrior`, `rusty_hinge`, `oil_floor` |
| 텍스트 | 데이터에는 문장을 직접 쓰지 않는다. 문자열 키를 쓰고, 문장은 언어별 문자열 표에 둔다. | `name: str.item.rusty_hinge.name` |
| 무게 | 파운드(lb), 소수 한 자리. 화면에는 kg으로 보인다(1lb = 0.45kg, 02 캐릭터 문서 9.1절). | `1.0` (화면 0.45kg) |
| 거리 | 미터(m) | `9` |
| 시간 | 초 | `6` |
| 돈 | 동화(cp) 정수. 표시할 때만 gp/sp/cp로 바꾼다. | 1gp = `100` |
| 주사위 | `NdM+K` 문자열 | `1d6+2`, `2d8` |
| 수식 | 아래 변수와 사칙연산, `max`, `min`, `floor`만 쓴다. | `10 + mod(wis) + prof` |
| 태그 | 문자열 목록. 효과와 반응이 태그로 대상을 고른다. | `[metal, shiny]` |
| 확률 | 0~1 소수 | `0.3` |

**수식 변수:** `mod(능력치)`, `score(능력치)`, `prof`(숙련 보너스), `level`, `depth`(층. 함수 `floor`와 이름이 겹치지 않게 했다), `party_size`, `tunnel.value_mult`, `damage_taken`, `item.value`, `crime.fine`

## 3. Entity (모든 존재의 바탕)

모든 존재가 공유한다. "모든 물체와 캐릭터는 같은 규칙을 따른다"(README 9.5절)가 이 폼에서 나온다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| name | 문자열 키 | |
| kind | `actor` / `item` / `object` | |
| material | Material id | 불, 산, 소리, 부서짐이 여기서 정해진다. |
| weight | lb | 들기와 던지기(08 던전 문서 12.5절)에 쓴다. |
| tags | 태그 목록 | 반응, 욕구, 분류에 쓴다. |
| liftable | 참/거짓 | 손으로 들 수 있는지. 살아 있는 Actor는 거짓. |
| statuses_immune | Status id 목록 | 걸리지 않는 상태 |
| size | `tiny` / `small` / `medium` / `large` / `huge` (선택) | 크기. 몬스터는 SRD 크기를 쓴다(밀치기, 넘어뜨리기의 크기 조건). 물건은 보관 가방 입구(`magic.capacity.max_size`)와 비교한다. |
| hp | 정수 (선택) | 부술 수 있는 물체와 Actor만 |
| ac | 정수 (선택) | |

## 4. Actor (플레이어, NPC, 몬스터)

Entity를 이어받는다. 플레이어, NPC, 몬스터가 같은 폼을 쓴다. 다른 점은 값뿐이다.

| 필드 | 형식 | 설명 |
|------|------|------|
| control | `player` / `npc` / `monster` | |
| type | `humanoid` / `beast` / `undead` / `construct` / `dragon` / `monstrosity` / `ooze` / `fiend` / `aberration` / `elemental` / `plant` / `giant` / `fey` / `celestial` | 생물 종류(2026-12-05 추가). SRD 몬스터는 SRD 5.2 값을 쓴다(고블린은 `fey`, 코볼드는 `dragon`). 이 게임이 만든 생물은 07 몬스터 도감의 설명을 따른다(장산범은 `beast`). 플레이어와 NPC 인물은 `humanoid`. 주문과 기술의 대상 조건이 이 값을 본다(인간형 속박은 `humanoid`만, 02 캐릭터 문서 8.2절) |
| abilities | {str, dex, con, int, wis, cha} | |
| level, class | 정수, Class id (선택) | 플레이어와 클래스 NPC |
| cr | 문자열 (선택) | 몬스터 도전 등급 |
| xp | 정수 (선택) | 처치·무력화 XP. 비우면 Constants의 `xp_by_cr`로 계산하고, NPC는 템플릿 값을 쓴다(10 런과 성장 문서 6.3절). |
| speed | 배율 (플레이어 걷기 = 1) | |
| senses | {view_angle, view_range_lit, view_range_dark, darkvision, notice_deg, notice_m, near_m} | 07 몬스터 도감 1.3절. `notice_*`, `near_m`은 앉아 걷는 플레이어에 대한 걸림 판정의 눈길과 가까움 거리(2026-12-04). 비우면 수동 지각으로 계산한다(Constants `stealth`) |
| skills | {기술 id: 보정} | 지정하지 않으면 능력치 보정만 |
| saves | 능력치 목록 | 숙련한 내성. 내성은 굴리지 않는다. 걸린 효과의 지속 시간을 절반으로 줄이는 데 쓴다(03 판정 문서 3.1절, 3.2절). |
| passive | {perception, stealth, insight, sleight} | 비우면 `10 + 보정`으로 계산 |
| attacks | Attack id 목록 | |
| features | Feature id 목록 | 클래스 특성, 몬스터 특수 능력 |
| resist, immune, vulnerable | 피해 종류 목록 | |
| equipment | {slot: Item id} | |
| inventory | Item id 목록 또는 LootTable id | |
| wallet | 주사위 (cp) | |
| faction | 문자열 | `townsfolk`, `guard`, `goblin`, `kobold`, `undead`, `rival_party` 등 |
| attitude | `friendly` / `neutral` / `wary` / `hostile` 또는 확률표 | 처음 태도 |
| negotiable | 참/거짓 | 비우면 `score(int) >= 8`. 말을 하지 못하는 몬스터(스펙터)는 거짓으로 적는다. |
| desires | 태그 목록 | 뇌물과 던지기 미끼(08 던전 문서 12.5절) |
| bribe_mult | 배율 | 뇌물 기준가에 곱한다. 루츠는 `0.5`, 송장 창고 언데드는 `10`, 악마의 항문 드래곤은 `80` |
| behavior | Behavior id | 5장 |
| dialogue | Dialogue id | 14장 |
| voice | `human_m` / `human_f` / `goblin` / `kobold` / `undead` / `dragon` / `none` | 목소리 종류. NPC와 몬스터의 대사는 모두 웅얼거림 목소리와 자막이다(05 자유도 문서 2.3절, 2026-12-06 TTS를 빼고 웅얼거림으로 되돌렸다). 이름 있는 인물은 자기 목소리를 쓰고, 이름 없는 인물은 이 종류의 목소리를 쓴다. `undead`는 협상할 수 있는 언데드와 아우렌 왕, `dragon`은 영 레드 드래곤(07 몬스터 도감 12.6절, 13.7절) |
| witness_role | `guard` / `caller` / `reporter` / `none` | 05 자유도 문서 6.3절 |
| courage | `coward` / `watcher` / `brave` (선택) | 시민의 용기(05 자유도 문서 6.9.2절, 2026-12-05). 비우면 런 시드와 이름으로 정한다(Constants `courage.weights`) |
| merchant | Merchant id (선택) | 사고파는 인물 |
| hire | {does} (선택) | 고용할 수 있는 동료. 여관에서 원정 한 번씩 고용한다. 고용할 때 내는 돈은 없고, 품삯은 정산 때 매입소 판매액에서 Constants `hire_share`만큼 빠진다. `does`는 해 주는 일(`help`, `first_aid`, `carry`). 종류는 09 여관과 NPC 문서 7장에 있다. |
| party_scaled | 참/거짓 | 무리 마리 수 인원 보정 대상 |
| role | `prey` / `threat` | 몬스터의 갈래(2026-12-02 결정, 07 몬스터 도감 1.8절). 비우면 `prey`. `threat`이면 HP와 AC를 쓰지 않고 피해를 받지 않는다. 피해 숫자 대신 `on_hit` 효과만 난다. 협상하지 않고, 인원 보정을 받지 않는다 |
| on_hit | Effect 목록 (위협) | 위협이 무기나 던진 물건에 맞았을 때. 장산범은 `stagger`(1초)와 `release` |
| kill_when | Trigger (위협) | 위협이 죽는 단 하나의 조건. 8장의 `on_fall`, `on_stand_in` |
| kill_reward | Effect 목록 (위협) | 죽었을 때. 떨어뜨리는 물건, 마일스톤 XP, 단서. `on_death`는 위협에 쓰지 않는다 |
| on_death | Effect 목록 | 떨어뜨리는 물건, 여관 폐쇄 같은 결과 |

```yaml
- id: goblin_warrior
  kind: actor
  control: monster
  type: fey
  material: flesh
  cr: "1/4"
  hp: 10
  ac: 15
  abilities: {str: 8, dex: 15, con: 10, int: 10, wis: 8, cha: 8}
  speed: 1.0
  senses: {view_angle: 120, view_range_lit: 30, view_range_dark: 18, darkvision: true}
  passive: {perception: 9, stealth: 16}
  attacks: [scimitar_goblin, shortbow_goblin]
  features: [nimble_escape, ambush_bonus]
  faction: goblin
  attitude: {hostile: 0.7, neutral: 0.3}
  desires: [shiny, food]
  behavior: goblin_pack
  dialogue: goblin_common
  voice: goblin
  party_scaled: true
  on_death:
    - {type: drop, table: goblin_warrior_loot}
```

### 4.1 Class와 Subclass

클래스 특성표와 서브클래스 카드도 데이터다(02 캐릭터 문서 6~8장, 12장). 특성과 카드는 모두 Feature로 적는다.

| 폼 | 필드 | 설명 |
|----|------|------|
| Class | `levels: {레벨: [Feature id]}` | 짝수 레벨의 고정 특성. 홀수 레벨(3·5·7·9)은 `subclass_card`라고 적는다. |
| Class | `auto: {sneak_dice, spell_slots, ...}` | 레벨에 따라 자동으로 느는 값 |
| Subclass | `class`, `core: Feature id` | 레벨 3에 받는 핵심 특성 |
| Subclass | `deck: [{card: Feature id, min_level}]` | 카드 더미. 레벨업 때 갖지 않은 카드 3장을 뽑는다. |
| Subclass | `unlock: {default: 참/거짓, counter, target}` | 해금 조건. `counter`는 메타 저장의 누적 횟수 이름이다. |

```yaml
- id: porter_brawler
  kind: subclass
  class: fighter
  core: heavy_hands
  deck:
    - {card: master_thrower, min_level: 3}
    - {card: shield_rush, min_level: 3}
    - {card: shoulder_carry, min_level: 3}
    - {card: pack_muscle, min_level: 5}
    - {card: gatekeeper, min_level: 5}
    - {card: prop_up, min_level: 7}
  unlock: {default: false, counter: fighter_bulky_returns, target: 10}
```

### 4.2 Species와 Background (2026-12-05)

종족과 배경(02 캐릭터 문서 1.1~1.3절)도 데이터다. 종족 특성과 출신 재주는 모두 Feature로 적는다. 캐릭터 만들기 화면(13 UI 문서 9.1절)이 이 두 표를 읽는다.

| 폼 | 필드 | 형식 | 설명 |
|----|------|------|------|
| Species | `id`, `name`, `desc` | id, 문자열 키 | |
| Species | `size` | `small` / `medium` | Entity `size`에 들어간다. 몬스터의 밀치기·붙잡기 크기 조건이 이 값을 본다 |
| Species | `speed` | 배율 (플레이어 걷기 = 1) | Actor `speed`와 같다. MVP 세 종족은 모두 1.0(SRD 30피트) |
| Species | `height_m`, `eye_m`, `crouch_eye_m` | m | 몸 높이, 선 채와 앉은 채의 눈(카메라) 높이 |
| Species | `traits` | Feature id 목록 | 종족 특성 |
| Species | `model` | 문자열 | 몸 모델 열쇠. 직업 외모를 이 몸에 입힌다 |
| Background | `id`, `name`, `desc` | id, 문자열 키 | |
| Background | `abilities` | 능력치 셋 | 능력치 증가를 받는 셋. 서로 달라야 한다 |
| Background | `skills` | Skill id 둘 | |
| Background | `tool` | `thieves_tools` / `calligraphers_supplies` / `dice_set` | 도구 숙련 |
| Background | `feat` | Feature id | 출신 재주. 가리키는 Feature는 `origin_feat: true`여야 한다 |
| Background | `items` | Item id 목록 (선택) | 시작할 때 가방에 넣어 주는 것. 이미 있으면 주지 않는다. 범죄자의 도둑 도구 하나뿐이다 |

- Feature에 두 필드를 더한다. `origin_feat: true`는 출신 재주(배경과 인간의 다재다능이 고를 수 있는 것)다. `spells`는 주문을 주는 재주다: `{list, ability, cantrips: {pick, from}, level1: {pick, from}, free_cast, recommended}`. `from`은 Spell id 목록이다. Spell에는 `lists`(그 주문이 있는 SRD 주문 목록, `cleric` / `wizard`)를 둔다. 비우면 `cleric`이다. 검사기는 `from`의 주문이 그 목록과 레벨(소마법 0, 1레벨 1)에 맞는지 본다.
- 수치(암시야 거리, 진동 감지 반경과 시간)는 Constants `species`에 둔다.
- **Unlock (2026-12-05, 02 캐릭터 문서 1.4절):** 잠긴 종족과 배경을 여는 방법. Unlock 표에 없는 종족과 배경은 처음부터 열려 있다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| unlocks | Species id 또는 Background id | 여는 것 |
| kind | `currency` / `challenge` | 조합 패로 사기, 도전 과제 |
| cost | 정수 (`currency`) | 조합 패 수 |
| condition | {counter, target} (`challenge`) | `counter`는 메타 저장의 누적 횟수 이름(Subclass `unlock`과 같은 방식) |
| desc | 문자열 키 (`challenge`) | 화면에 보이는 과제 한 줄 |

```yaml
- {id: unlock_dwarf, unlocks: dwarf, kind: challenge, condition: {counter: lower_mine_returns, target: 2}, desc: str.unlock.dwarf.desc}
- {id: unlock_halfling, unlocks: halfling, kind: currency, cost: 60}
```

```yaml
- id: dwarf
  name: str.species.dwarf.name
  desc: str.species.dwarf.desc
  size: medium
  speed: 1.0
  height_m: 1.35
  eye_m: 1.2
  crouch_eye_m: 0.75
  traits: [darkvision, dwarven_resilience, dwarven_toughness, stonecunning]
  model: dwarf

- id: soldier
  name: str.background.soldier.name
  abilities: [str, dex, con]
  skills: [athletics, intimidation]
  tool: dice_set
  feat: savage_attacker
```

## 5. Behavior (NPC와 몬스터의 행동)

행동은 **모듈을 조합**해서 만든다. 새 몬스터를 만들 때 코드를 쓰지 않고 모듈과 값을 고른다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| states | 상태 목록 | `idle`, `suspicious`, `wary`, `combat`, `flee`. 쓰지 않는 상태는 뺀다. |
| modules | 모듈 목록 | 아래 표 |

| 모듈 | 매개변수 | 하는 일 | 쓰는 곳 |
|------|---------|--------|--------|
| patrol | route: `room_loop` / `fixed` | 경로를 돈다 | 스켈레톤, 경비 |
| sit | spot | 정해진 자리에 앉아 있다 | 여관 손님 |
| investigate_noise | delay_s, look_around_s, marker | 머리 위에 표시(`?`)를 띄우고 소리 난 곳으로 가서 확인한다 | 대부분 |
| hear_voice | idle, alert | 들을 수 있는 가장 작은 목소리. 평소에는 `shout`(고함), 경계·전투에서는 `normal`(보통 말소리)(07 몬스터 도감 1.3절) | 모든 몬스터 |
| wary_ladder | start | 대면 사다리(05 자유도 문서 5.3절). 인내심 시작값(기본 100, 고블린 두목·아우렌 왕 60). 줄고 차는 값은 Constants의 `patience` | 협상 가능 몬스터 |
| melee_rush / ranged_keep | distance | 근접으로 붙거나 거리를 둔다 | |
| flee | hp_below, group_below | 도망 조건 | 고블린, 코볼드, 일반인 |
| hide_after_hit | chance, cooldown_s | 맞으면 숨는다 | 고블린, 그림자 |
| pack_tactics | radius | 동료가 붙어 있으면 이점 공격 | 코볼드, 거대 쥐 |
| steal_dropped | target_tags | 떨어진 가방이나 물건을 주워 달아난다 | 고블린 졸개 |
| ritual_on_breath | threshold, duration_s, perception_penalty | 숨이 가까우면 의식을 한다 | 고블린 |
| trap_knowledge | `all` / `half` / `none` | 함정을 피하는 정도 | 코볼드 all, 고블린 half |
| seek_tag | tags, range | 그 태그를 가진 대상을 노린다 | 러스트 몬스터(metal) |
| lure_by_desire | duration_s | 욕구에 맞는 물건이 던져지면 매달린다 | 협상 가능 몬스터, 쥐, 러스트 몬스터 |
| false_appearance | looks_like: Item/Object id | 물건인 척 기다린다 | 미믹, 러그, 아머 |
| drag_victim | condition | 그 상태의 대상을 어둠으로 끈다 | 구울(paralyzed) |
| engulf | telegraph_s | 몸으로 삼킨다. 예고 시간 안에 비키지 못한 대상이 삼켜진다(07 몬스터 도감 1.6절) | 젤라틴 큐브 |
| alarm | trigger, radius, duration_s | 감지하면 소리를 낸다 | 비명버섯 |
| loot_items | — | 물건을 줍는다 | 경쟁 파티 |
| follow_party | does | 고용한 사람을 따라다니며 돕기, 응급처치, 운반을 한다. 손짓을 알아듣는다 | 고용 동료 |
| return_on_breath | threshold | 숨이 가까우면 입구로 돌아간다 | 경쟁 파티 |
| pickpocket_players | chance_per_min | 플레이어를 소매치기한다 | 세라 |
| witness | — | 목격 규칙을 따른다(witness_role) | 모든 NPC |
| shop | merchant | 거래한다 | 상인, 코볼드 장사꾼 |
| visit_area | area, after_s | 여관 단계에 들어서고 `after_s`초 뒤 한 번 정해진 곳을 둘러본다 | 경비(뒷마당) |
| voice_mimic | call_every_s, clip_s, answer_window_s, chase_call_every_s, dead_voice_share, near_skip_m | 파티원의 목소리 토막으로 부르고, 부름 뒤 `answer_window_s` 안에 보통 이상으로 말한 사람을 대답으로 친다(11 멀티플레이 문서 2.6절) | 장산범 |
| answer_lock | forget_s, search_s, hear_target_m | 마지막으로 대답한 사람을 표적으로 잡는다. 표적의 말소리는 `hear_target_m` 안에서 듣는다 | 장산범 |
| embrace | telegraph_s, hold_s, drag_to, release_on_hit, on_finish | 끌어안고 끌고 간다. `on_finish: swallow`는 시체 없는 즉사, 가방은 그 자리에 떨어진다 | 장산범 |
| walk_to_exit | stop_at | 출구 쪽으로 배회하고 `gate`(윗갱 입구의 문턱)에서 멈춘다 | 장산범 |
| path_ignores | tags | 길 찾기에서 피하지 않는 것 | 장산범 `[pit, breath_hole]` |
| light_seek | sight_m, pick, speeds | 빛만 보고 `pick: brightest`인 빛으로 간다. 사람과 소리는 감지하지 않는다 | 클로커 |
| snuff | telegraph_s, on_holder, linger_s | 빛을 덮어 끈다. 든 사람이 있으면 `on_holder`(클로커 `down`, HP 0) | 클로커 |
| flame_lean | radius_m | 주변 불꽃을 자기 쪽으로 기울인다(연출과 단서, 14 아트 디렉션 문서 7.8절) | 클로커 |
| hush_on_threat | radius_m, crouch_s | 위협이 가까우면 혼잣말을 멈추고 쪼그려 앉는다 | 고블린, 코볼드 |

```yaml
- id: goblin_pack
  states: [idle, suspicious, wary, combat, flee]
  modules:
    - {module: investigate_noise, delay_s: 0.5, look_around_s: 3, marker: "?"}
    - {module: hear_voice, idle: shout, alert: normal}
    - {module: wary_window, seconds: 5, sheathed_bonus_s: 5}
    - {module: flee, hp_below: 0.25, group_below: 0.5}
    - {module: hide_after_hit, chance: 0.5, cooldown_s: 6}
    - {module: steal_dropped, target_tags: [bag, shiny]}
    - {module: ritual_on_breath, threshold: 0.33, duration_s: 10, perception_penalty: 5}
    - {module: trap_knowledge, level: half}
    - {module: lure_by_desire, duration_s: 10}
```

## 6. Attack

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| kind | `melee` / `ranged` / `thrown` | |
| damage | 주사위 + 수식 | `1d6 + mod(dex)` |
| damage_type | 피해 종류 | `slashing`, `piercing`, `bludgeoning`, `fire`, `acid`, `poison`, `necrotic`, `radiant`, `force` |
| reach, range | m | 근접 거리, 원거리 (정상/최대) |
| windup_s, cycle_s | 초 | 07 몬스터 도감 1.2절 |
| hits | 정수 | 연타 수 |
| mastery | Mastery id (선택) | 무기 기술(Weapon Mastery). 04 전투 문서 7장 |
| on_hit | Effect 목록 | 마비, 붙잡힘, 녹 같은 추가 효과 |
| noise | m | 맞았을 때 소리 |

## 7. Effect (모든 결과의 공통 단위)

공격, 주문, 특성, 함정, 상태, 반응, 대화, 의뢰의 **결과는 모두 Effect 목록**이다. 새 콘텐츠는 기존 Effect를 조합하고, 정말 새로운 결과가 필요할 때만 Effect 종류를 추가한다.

| type | 매개변수 | 결과 |
|------|---------|------|
| damage | dice, damage_type | 피해 |
| heal | dice | 회복 |
| apply_status | status, duration_s, shorten_by | 상태를 건다. `shorten_by`는 지속 시간을 줄이는 능력치다. 플레이어와 몬스터 모두 같다(9장) |
| remove_status | status | 상태를 없앤다 |
| push | distance | 밀어낸다 |
| prone | shorten_by | 넘어뜨린다. 넘어져 있는 시간이 `shorten_by` 능력치로 줄어든다(04 전투 문서 9장) |
| grapple | escape_dc, escape_skills | 붙잡는다 |
| modify_stat | stat, amount, until | 능력치를 바꾼다 (`rest`, `permanent`, 초) |
| modify_ac | amount, permanent, min | AC를 바꾼다 |
| transform_item | filter_tags, into | 물건을 바꾼다 (금속 → 녹 덩어리) |
| drop | table / item, chance | 물건을 떨어뜨린다 |
| give_item / take_item | item, count | 주고받는다 |
| coat_weapon | charges, on_hit | 무기에 바른다. 다음 `charges`번의 공격에 `on_hit` Effect가 붙는다(함정 독침, 06 경제와 아이템 문서 5.1절) |
| money | amount | 금고에 넣거나 뺀다 |
| xp | amount, split: `divide` / `whole` | 파티 XP에 더한다. 전투 XP는 `divide`(4인 기준 XP를 Constants `combat_xp_div`(4)로 나눈 몫. 인원 보정으로 마리 수가 준 무리는 한 마리마다 4인 기준 마리 수 ÷ 실제 마리 수를 곱한다. 인원과 상관없이 같다. 10 런과 성장 문서 6.3절), 마일스톤은 `whole`(그대로) |
| noise | radius | 소리를 낸다 |
| light | radius, duration_s | 빛을 낸다 |
| area | shape, radius, duration_s, tick_s, telegraph_s, effects | 장판이나 범위 효과를 만든다 (불바다, 가스, 기름, 용의 숨). `telegraph_s`는 범위가 바닥에 미리 보이는 시간이다. 그 안에 벗어나면 맞지 않는다. 플레이어의 범위 주문은 시전 시간이 곧 예고 시간이고, 몬스터도 이것을 보고 피한다 |
| spawn | entity, count | 무언가를 만든다 |
| move_actor | to | 옮긴다 (회전 벽) |
| block_path | duration | 통로를 막는다 |
| reveal | what: `traps` / `map` / `cache` / `clue` / `overheard` | 드러낸다. `overheard`는 엿듣는 대사 하나(09 여관과 NPC 문서 6장) |
| start_quest | quest | 의뢰를 시작한다 (이야기 의뢰) |
| attitude | steps / set | 태도를 바꾼다 |
| notoriety | points | 악명을 올린다 |
| trigger_trap | — | 함정을 발동시킨다 |
| set_flag | flag, value | 이야기와 메타 저장 플래그 |
| start_dialogue | dialogue, topic | 대화창을 연다 |
| end_expedition | mode: `return` | 귀환한다 |
| end_run | reason: `bankrupt` / `jail` / `normal_ending` / `true_ending` | 런을 끝낸다. 파산과 감옥은 게임 오버(05 자유도 문서 7.1절), 아우렌 왕 처치는 결말이다(07 몬스터 도감 13.4절) |

## 8. Trigger (언제 일어나나)

| type | 매개변수 | 언제 |
|------|---------|------|
| on_hit | — | 공격이 맞았을 때 |
| on_touch | — | 닿았을 때 (미믹 접착) |
| on_step | min_weight | 압력판을 밟거나 무게가 올라갔을 때 |
| on_wire | — | 줄에 닿았을 때 |
| on_open | — | 열었을 때 |
| on_lift | weight_tolerance | 들어 올렸을 때 (거짓 보물) |
| on_enter | area | 들어섰을 때 |
| on_near | radius, filter (`light` / `actor`) | 가까이 왔을 때 (비명버섯) |
| on_noise | radius | 소리를 들었을 때 |
| on_breath | threshold | 숨까지 남은 시간이 비율 이하일 때 |
| on_death | — | 죽었을 때 |
| on_contact_tag | tags | 정해진 태그와 닿았을 때 (반응) |
| on_timer | seconds | 시간이 지났을 때 |
| on_tick | interval_s | 정해진 간격마다 (상태, 장판) |
| on_fall | min_m | 그 높이 넘게 떨어졌을 때 (장산범의 `kill_when`, 3m) |
| on_stand_in | area, seconds | 그 장판 위에 정해진 시간 동안 있었을 때 (클로커의 `kill_when`, 불바다 3초) |

## 9. Check (판정)

판정은 모두 이 폼 하나로 정의한다. **누가 주사위를 던지는지(roll_mode)** 가 03 판정 문서의 대원칙을 데이터로 지킨다.

| 필드 | 형식 | 설명 |
|------|------|------|
| skill 또는 ability | 기술 id / 능력치 | |
| dc | 수식 또는 `contest:<기술>` 또는 `passive:<값>` | |
| roll_mode | 아래 표 | |
| advantage_if | 조건 목록 | 돕기, 쇠지렛대 등 |
| on_success, on_fail | Effect 목록 | |
| on_nat1, on_nat20 | Effect 목록 | 03 판정 문서 8~9장 |

| roll_mode | 누가, 어떻게 | 쓰는 곳 |
|-----------|-------------|--------|
| player_roll | 플레이어가 고른 행동. 주사위가 보인다. | 기술 판정, 주문 시전 |
| target_roll | 플레이어가 건 대결 판정에서 상대도 던진다. 주사위가 보인다. | 흥정, 의심하기 |
| hidden_roll | 보이지 않게 굴린다. 결과는 대상의 반응으로 보인다. | 무기 전투, 피해를 받아서 굴리는 몬스터 자신의 특성(좀비의 끈기) |
| passive | 주사위 없이 고정값으로 비교한다. | 집중 유지, 자동 감지, NPC가 거는 판정 |

**내성 굴림은 플레이어도 몬스터도 하지 않는다.** 몬스터 능력, 함정, 플레이어의 주문과 기술 효과에는 Check를 쓰지 않는다(03 판정 문서 3.1절, 3.2절, 07 몬스터 도감 1.6절, 1.7절, 08 던전 문서 5장).

- 피할 수 있는 범위 효과는 조작으로 피한다. `area`의 `telegraph_s`와 Trap의 `dodge`로 적는다. 몬스터는 플레이어 주문의 예고를 보고 피하려 움직인다.
- 피할 수 없는 효과는 맞으면 걸린다. `apply_status`의 `duration_s`가 기본 지속 시간이고, 대상의 `shorten_by` 능력치가 높을수록 짧아지며, 그 내성에 숙련이 있으면(Actor `saves`) 절반이 된다.
- 그래서 Effect에는 내성(`save`) 매개변수가 없다. 좀비의 끈기처럼 몬스터 자신의 특성 굴림만 Feature 안의 Check(`hidden_roll`)로 적는다.

## 10. 물리 상호작용 폼

### 10.1 Material

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `cloth`, `wood`, `fungus`, `bone`, `metal`, `stone`, `glass`, `flesh`, `jelly`, `leather`, `paper`, `food`. 동전은 `metal`이다. |
| ignite | `never` / 초 | 불이 옮겨붙기까지의 시간 |
| burns_to | Item id (선택) | 타면 무엇이 되나 (가치 0의 재 `ash`. 종이와 천은 `ash`가 된다) |
| breakable_on_impact | 참/거짓 | 던져서 부딪히면 깨지나 |
| impact_noise | m | 부딪힐 때 소리 |
| acid_corrodes | 참/거짓 | |
| tags | 태그 목록 | `flammable`, `conductive`(MVP 이후) 등 |

### 10.2 Status

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `burning`, `wet`, `oiled`, `poisoned`, `acid_coated`, `prone`, `grappled`, `restrained`, `paralyzed`, `frightened`, `incapacitated`, `stunned`, `dazed`, `slowed`, `invisible`, `blinded`, `deafened`, `hidden`, `engulfed`, `possessed`, `downed`, `mummy_rot`, `max_hp_reduced`, `str_drained`, `attached`, `smothered` |
| duration_s | 초 / `until_removed` | |
| immune_after_s | 초 (선택) | 풀린 뒤 다시 걸리지 않는 시간. 구울 마비는 `10` |
| tick | {interval_s, effects} | |
| modifiers | 목록 | `disadvantage: ability_checks`, `cannot: hide`, `speed_mult: 0.5`, `fire_damage_mult: 2`, `crit_on_against: 19`, `heal_mult: 0.5` 등 |
| tags | 태그 목록 | 반응이 이 태그로 상태를 찾는다. 불붙음은 `fire`, 젖음은 `water` |
| ends_on | Trigger 목록 | 물에 들어감, 구르기 등 |

### 10.3 Reaction (반응 규칙)

반응은 **태그 둘이 만나면 무엇이 일어나는지** 만 적는다. 불바다, 포자 폭발, 불 끄기가 모두 이 폼 한 줄씩이다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| when | {a: 태그, b: 태그} | |
| effects | Effect 목록 | |
| consume | `a` / `b` / `both` / `none` | 반응 뒤 사라지는 쪽 |

```yaml
- id: fire_meets_oil
  when: {a: fire, b: oil}
  effects:
    - {type: area, shape: circle, radius: from_b, duration_s: 18, tick_s: 6,
       effects: [{type: damage, dice: 2d6, damage_type: fire}, {type: apply_status, status: burning}]}
  consume: b

- id: fire_meets_spores
  when: {a: fire, b: spores}
  effects:
    - {type: damage, dice: 4d6, damage_type: fire, radius: 6}
    - {type: noise, radius: 30}
  consume: b

- id: water_meets_burning
  when: {a: water, b: fire}
  effects: [{type: remove_status, status: burning}, {type: apply_status, status: wet}]
  consume: none
```

## 11. Item

| 필드 | 형식 | 설명 |
|------|------|------|
| id, name, desc | id, 문자열 키 | desc는 01 세계관의 톤 가이드를 따른다 |
| category | `metal` / `monster_part` / `herb` / `relic` / `jewelry` / `junk` / `food` / `document` / `gear` / `relic_gear` / `story` / `consumable` / `tool` / `magic` / `gem` / `art` | 상인의 매입 분류 |
| tier | 1 / 2 / 3 | 나오는 굴 티어 |
| material, weight, tags | | Entity와 같다 |
| value | cp, 또는 주사위 식에 곱을 붙인 값 | 기준가. 주사위 식(`2d6*10000`)이면 물건이 놓일 때 한 번 굴려 정한다 (보물 더미 한 줌) |
| rarity | `common` / `uncommon` / `rare` | 감정 DC와 가격 공개 여부 |
| fragile | `shatter` / `scuff` (선택) | 깨지기 쉬운 물건. 부딪힐 때마다 충격의 세기에 따라 지금 값의 일부를 잃는다(Constants `fragile_loss`). `shatter`(유리, 도자기, 병)는 큰 충격에 깨져 가치가 0이 되고, `scuff`(석상, 예술품, 가면)는 50%까지만 잃는다. 손실 표시와 소리는 06 경제와 아이템 문서 5.13절 |
| bulky | 참/거짓 | 비우면 `weight >= 10 and category not in [gear, relic_gear]` |
| usable_by | `cleric` / `rogue_umd` / `any` (선택) | 주문 두루마리를 쓸 수 있는 사람. 비우면 `cleric`과 "마법 도구 사용" 카드가 있는 로그. 통신 두루마리(전언, 전송)는 `any`(06 경제와 아이템 문서 6.3절) |
| spawn | {bands, tunnels, weight} | 어디서 얼마나 자주 나오나. `bands`는 깊이 구간(08 던전 문서 2장의 깊이 1 / 2 / 3) |
| equip | {slot, weapon / armor 블록} (선택) | |
| use | Effect 목록 (선택) | 마시기, 읽기, 바르기 |
| on_break | Effect 목록 (선택) | 깨지면 (기름 바닥, 산 웅덩이) |
| clue | Clue id (선택) | |
| disguise_of | Item id (선택) | 깨진 유리 구슬처럼 다른 것처럼 보이는 물건 |
| magic | 블록 (선택) | 마법 물건이면 아래 필드 |
| magic.rarity | `common` / `uncommon` / `rare` / `very_rare` | 가격과 감정 DC(06 경제와 아이템 문서 7.1절) |
| magic.attunement | 참/거짓 | |
| magic.bonus | 정수 | 무기는 피해와 튕김 확률, 갑옷은 AC |
| magic.charges | {max, recharge} (선택) | 구슬, 사용 횟수 |
| magic.cursed | 블록 (선택) | {reveal: `on_attune`, effects: Effect 목록, remove_by: [`remove_curse`, `temple`]} |
| magic.passive | Effect 목록 | 장착하거나 조율하면 계속 적용 (STR 19, 은신 이점 등) |
| magic.capacity | {weight, max_size} (선택) | 보관 가방처럼 무게를 지우는 용기. `weight`는 넣을 수 있는 무게(lb), `max_size`는 입구를 지나는 가장 큰 크기(Entity `size`)다. 보관 가방은 `{weight: 500, max_size: small}`이다. 그 크기 이하면 부피 큰 물건(`bulky`)도 들어간다(06 경제와 아이템 문서 7.4절) |

**가격 표시:** 물건의 값은 보는 캐릭터의 지식에 따라 다르게 보인다(06 경제와 아이템 문서 4.1절).

- 흔한 물건, 감정했거나 물건 도감에 있는 물건, 그 캐릭터의 수동 감정 값이 감정 DC 이상인 물건은 정확한 값이 보인다.
- 아니면 "쌈 / 보통 / 비쌈"으로만 보인다. 경계는 Constants의 `value_bands`에 굴의 물건 가치 배율을 곱한 값이다.
- 깨질 때 뜨는 손실도 같다. 정확하면 "−3gp"가 뜨고, 막연하면 금 가는 소리와 "값이 떨어졌다"만 뜬다.

```yaml
- id: lamp_oil
  category: consumable
  material: glass
  weight: 1.0
  value: 10
  rarity: common
  tags: [oil, flammable]
  use: [{type: light, radius: 9, duration_s: 21600, target: hooded_lantern}]
  on_break: [{type: area, shape: circle, radius: 1.5, duration_s: 300, tags: [oil]}]
```

## 12. WorldObject (환경 오브젝트)

| 필드 | 형식 | 설명 |
|------|------|------|
| id, material, weight, hp, tags | | Entity와 같다 |
| fixed | 참/거짓 | 고정되어 있으면 들 수 없다 |
| detach | {seconds, into: Item id} (선택) | 떼어 내면 물건이 된다 (횃불걸이, 기름 램프) |
| states | 목록 | `open`, `closed`, `locked`, `barred`, `burning`, `broken` |
| verbs | Verb id 목록 | 할 수 있는 상호작용 |
| on_state | {state: Effect 목록} | 상태가 바뀔 때 (레버가 쇠창살을 연다) |
| owner | Actor id / faction (선택) | 주인이 있으면 가져가기가 절도 |
| ending_key | `true_ending` (선택) | 부수면 진 엔딩 조건이 채워지는 오브젝트. 카노푸스 단지에만 쓴다(07 몬스터 도감 13.4절, 08 던전 문서 9.4절, 10 런과 성장 문서 1장) |
| damage_only | 피해 종류 목록 (선택) | 이 피해만 받는다(6장 `damage_type`). 카노푸스 단지는 `[fire]` |
| hide_dc | 정수 (선택) | 숨은 오브젝트. 수동 지각이 이 값 이상인 사람에게 보인다(앉아 걸으면 +5, 03 판정 문서 3장)(08 던전 문서 4.3절) |

- **숨구멍 (2026-12-02 결정):** `id: breath_hole`, `fixed: true`, `tags: [breath_hole]`. 빠진 사람과 물건은 삼켜진다(가방 포함). 장산범이 빠지면 `on_fall`로 죽는다. 배치는 08 던전 문서 13장이다.
- **상자 (2026-12-04 결정):** 상자는 WorldObject다. `chest_tier: 1~5`, `legend: id`(전설 상자의 종류, 5등급만), `lock_dc`, `key: id`(열쇠가 필요한 상자), `open_s`(뚜껑이 열리는 시간), `mimic_ok`(3등급 이상). 등급별 배수와 운은 Constants `loot.chest_mult: [0.3, 1, 3, 6, 15]`, `loot.lucky: {double: 0.1, rare: 0.01}`, `loot.legend_chance: 0.2`, `loot.share: {treasure: 0.45, floor: 0.25, cache: 0.15, monster: 0.15}`(08 던전 문서 4.4절).
- **카노푸스 단지 (2026-12-02 결정):** 들 수 없으므로 Item이 아니라 WorldObject다. `fixed: true`, `ac: 17`, `hp: 10`, `ending_key: true_ending`, `damage_only: [fire]`, `hide_dc: 20`이다. 무덤 벽의 벽감 4곳은 아우렌 왕의 무덤 Room의 `cache` 슬롯(15.2절)이고 (2026-12-06 디자이너: 클리어 기준 없음), 원정마다 그중 한 곳에 단지가 놓인다(08 던전 문서 9.4절).

## 13. 플레이어 상호작용 폼

### 13.1 Verb (상호작용 동사)

플레이어가 세상에 하는 모든 행동이 Verb다. 대화의 [설득]도, 문 열기도, 들기도 같은 폼이다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| input | 입력 | `E`, `E_hold`, `crouch_E`, `dialogue`, `LMB`, `X` 등 |
| targets | 태그 조건 | 이 동사가 뜨는 대상 |
| requires | 조건 목록 | 도구(도둑 도구), 상태(앉음), 무게 한도 등 |
| duration_s | 초 | 행동에 걸리는 시간 |
| check | Check (선택) | 판정이 있으면 |
| effects | Effect 목록 | 판정이 없거나 성공했을 때 |
| crime | Crime id (선택) | 주인이 있거나 NPC 대상이면 범죄 |
| noise | m | |
| second_step | `requests` / `lies` / `none` | 대화 두 번째 단계(05 자유도 문서 4장) |

| MVP 동사 | 입력 | 판정 |
|---------|------|------|
| bag_pick_up | E | 없음 |
| grab | E_hold | 없음 (무게 한도) |
| throw | 들고 LMB | 없음 |
| detach | E_hold (고정물) | 없음 |
| open, close | E | 없음 |
| unlock | E (도둑 도구) | 손재주 |
| force_open | E_hold / 공격 | 운동 |
| disarm | E (도둑 도구) | 손재주 |
| set_trap | 가방 화면 | 손재주 |
| search | X | 지각 |
| appraise | 가방 화면 | 감정 |
| read | 가방 화면 | 종교 (옛 문자일 때) |
| chalk_mark | 빠른 칸 1~4 (분필을 넣었을 때) | 없음 |
| talk | E (`talk_range` 안, 경계 몬스터는 `wary_talk_range` 안) | 없음 |
| listen | E (대화 중인 사람을 조준, `listen_range` 안) | 없음 (다른 플레이어의 대화 듣기, 05 자유도 문서) |
| report | E (경비에게) | 없음 (범인을 지목한다) |
| persuade, intimidate, deceive | dialogue | 설득, 위협, 기만 |
| bribe | dialogue | 없음 (가치 비교) |
| trade, haggle | dialogue | 흥정 |
| suspect | dialogue | 통찰 |
| pickpocket | crouch_E | 손재주 vs 수동 지각 |
| first_aid | E (쓰러진 동료) | 의학 |
| help | 알림에서 E | 없음 (이점) |
| give | E_hold (동료) | 없음 |
| gesture | B (원형 메뉴) | 없음 (소리 없음) |
| hide | C 길게 | 은신 |

### 13.2 Request, Lie

05 자유도 문서 4.2~4.3절의 표가 이 폼의 값이다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| verbs | Verb id 목록 | 이 요청을 쓸 수 있는 동사 |
| dc_mod | 정수 | |
| valid_targets | 조건 | 들어줄 수 있는 상대 |
| bribe_base | cp 또는 수식 | |
| effects | Effect 목록 | |

### 13.3 Crime

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `trespass`, `theft`, `pickpocket`, `assault`, `murder`, `resist_arrest`, `drag_corpse` |
| notoriety | 정수 | 05 자유도 문서 8.1절 |
| fine | 수식 | 05 자유도 문서 7.2절 |
| witness_needed | 참/거짓 | |

## 14. Dialogue

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| topics | 목록 | 그 인물만 가진 화제 |
| topics[].id, text | id, 문자열 키 | |
| topics[].conditions | 조건 목록 | 태도, 이야기 단계, 플래그, 원정 정보 |
| topics[].effects | Effect 목록 | 의뢰 주기, 정보 주기(`reveal`), 플래그 |
| topics[].children | 화제 목록 | 두 번째 단계. 세 번째 단계는 없다. |
| common_verbs | 참/거짓 | 공통 동사를 붙일지 (기본 참) |
| secrets | 문자열 키 목록 | [설득]·[위협]·[뇌물]의 "정보를 줘"가 성공하면 하나씩 털어놓는 것(2026-12-05). 비어 있고 파벌의 정보도 없으면 "정보를 줘"가 나오지 않는다(05 자유도 문서 2.2절) |
| quick | {상황: [{line, answers: [{text, gesture, effects}]}]} | 가벼운 대화(05 자유도 문서 2.0절, 2026-12-04). 상대가 먼저 던지는 한 줄과 1~4 대답. 상황 키: `warn`, `toll`, `hawk`, `request`, `watch`, `surrender`, `greet` 등. `gesture`는 대답할 때 내 캐릭터의 몸짓, `effects`는 인내심과 태도 변화, 행동(거래 창 열기, 동전 던지기, 무거운 대화 열기). 대답이 없으면 6초 뒤 `ignore` 효과 |
| barks | {상황: 문자열 키 목록} | 대화창 밖에서 하는 말. `wary`, `bribed`, `crime_seen` 등. 대화 중의 말은 대화창 아래 자막으로만 나오고 말풍선은 없다(2026-12-02 결정) |

```yaml
- id: jan
  topics:
    - id: brother_sword
      text: str.jan.brother_sword
      conditions: [{story: jan_brother, stage: 1}]
      effects: [{type: start_quest, quest: jan_brother_s1}]
    - id: rumor
      text: str.jan.rumor
      conditions: [{flag: jan_sober, value: true}]
      effects: [{type: reveal, what: overheard_random}]
  barks:
    idle: [str.jan.bark.idle_1, str.jan.bark.idle_2]
```

## 15. 던전 생성 폼

### 15.1 Trap

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| trigger | Trigger | |
| effects | Effect 목록 | |
| dodge | {telegraph_s, area} | 플레이어는 함정에 내성을 굴리지 않는다. 발동 예고(소리, 빛, 흔들림) 동안 범위를 벗어나면 피한다(08 던전 문서 5장). 한 번의 피해는 Constants의 `trap_damage_cap`을 넘지 않는다 |
| hide_dc, disarm_dc | 깊이별 값 (08 던전 문서 2장의 깊이 1 / 2 / 3) | |
| rearm | `none` / 초 | 다시 발동하는 간격 (칼날 진자 3초) |
| disarm_yield | {item, count} | 해제하면 얻는 것 |
| placeable | 참/거짓 | 플레이어가 설치할 수 있나 |
| spawn | {tunnels, bands, room_tags} | `bands`는 깊이 구간 |

### 15.2 Room

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| size | {w, h} m | |
| tags | 태그 목록 | `storage`, `dead_end`, `stairs_up`, `endpoint` 등 |
| slots | 목록 | {kind: `item` / `group` / `trap` / `object` / `cache`, count: 범위} |
| tunnels | Tunnel id 목록 또는 `all` | |
| weight | 숫자 | 뽑힐 확률 가중치 |

### 15.3 Tunnel

| 필드 | 형식 | 설명 |
|------|------|------|
| id, name, nickname | | |
| tier | 1 / 2 / 3 | 굴 티어 |
| levels | {min, max} | 권장 레벨(01 세계관 5.1절) |
| permit | 허가증 등급 (선택) | 2·3티어 굴에 필요한 허가증(10 런과 성장 문서 6.3절) |
| release | `ea` / `update` | 얼리 액세스에 열리는지, 업데이트로 열리는지 |
| fee | cp | 1인 기본 입장료(인상 전). 인상은 Constants `fee_raise` |
| value_mult | 배율 | |
| group_density, trap_density | 배율 | |
| env_rules | Status/Area id 목록 | 물, 포자, 어둠 |
| light_mult | 배율 | 송장 창고 0.5 |
| breath_mult | 배율 | 기본 숨 시간(Constants `breath_s`)에 곱한다. 악마의 항문 0.5 |
| groups | {band: [{group, weight}]} | 깊이 구간마다 |
| special_rooms | Room id 목록 | |
| endpoint | Room id | |
| big_jackpot_xp | 정수 | 큰 대박을 들고 나온 마일스톤 XP (2026-12-06 디자이너: 클리어 기준 없음) |
| category_weights | {category: 배율} | 08 던전 문서 4.2절 |
| object_weights | {object: 배율} | 08 던전 문서 12.6절 |
| living_object_chance | 확률 | 악마의 항문 0.2 |
| threats | [{actor, bands, wake_at, chance_by_party}] | 위협 배치(2026-12-02). `wake_at`은 숨까지 남은 비율(장산범 0.5, 클로커 1.0 = 처음부터), `chance_by_party`는 1~4인 확률. 품삯 굴 값은 08 던전 문서 13장 |

### 15.4 Group

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| members | [{actor, count}] | 4인 기준 |
| scaled | 참/거짓 | 마리 수 인원 보정을 받나. HP와 피해 보정은 모든 몬스터가 받는다(07 몬스터 도감 2장) |
| attitude | 확률표 (선택) | Actor 값을 덮어쓴다 |
| post | `room` / `choke` (선택, 기본 `room`) | 놓이는 곳. `choke`는 갱도 길목에서 통행료를 걷는 무리(08 던전 문서 2.4절, 2026-12-04) |

## 16. 의뢰와 이야기 폼

### 16.1 QuestTemplate

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| kind | `collect` / `specific_item` / `proof` / `relic_recovery` / `big_jackpot_out` / `deliver` / `steal` | `big_jackpot_out`은 정해진 굴에서 큰 대박을 들고 나오는 의뢰다. `deliver`에 `place: deep_room`이 있으면 석조 구역 맨 안쪽 방에 두고 오는 의뢰다 (2026-12-06 디자이너: 클리어 기준 없음) |
| givers | Actor id / `board` | |
| params | 뽑기 규칙 | 분류, 개수, 굴 |
| goal | 조건 | |
| reward | 수식 | |
| crime | Crime id (선택) | 훔치기 |

### 16.2 StoryArc

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `otto_ledger`, `leon_family`, `jan_brother`, `wulf_wager` |
| actor | Actor id | |
| stages | 목록 | 단계마다 {quest, on_complete: Effect 목록, next_run_changes: Effect 목록} |
| persist | `meta` | 런이 끝나도 남는다 |

### 16.3 Clue

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `clue_01` ~ (2장 id 규칙의 예외) |
| channel | `item` / `overheard` / `environment` / `behavior` / `document` / `npc_line` | |
| source | id | 물건, 대사, 방, 행동 모듈 |
| codex | 문자열 키 | 도감에 남는 글 |
| truth | 문자열 키 | 개발팀 전용. 가리키는 진실 |

## 17. Constants (전역 수치)

흩어진 수치를 한 파일에 모은다. 튜닝은 이 파일만 고친다.

| 묶음 | 예 |
|------|----|
| time | `round_s: 6`, `dice_roll_s: 2.0`, `cast_s: 1.4`, `bonus_cast_s: 0.8`, `short_rest_s: 30`, `death_save_s: 6`, `breath_s: 720` |
| combat | `bounce_per_ac: 0.05`, `bounce_max: 0.75`, `crit_on: 20`, `damage_number_range: 15`, `walk_mps: 3`, `run_mps: 5`, `dex_speed_per_mod: 0.03`, `shorten_per_mod: 0.1`, `friendly_fire_default: 0.5` |
| carry | `carry_mult: 15`, `light_hold_mult: 1`, `heavy_hold_mult: 5`, `drag_mult: 30`, `bulky_weight: 10` |
| throw | `throw_table`, `charge_min: 0.4`, `charge_s: 1.0` |
| economy | `start_vault_per_player: 2000`, `offcategory_buy: 0.3`, `unappraised_buy: 0.5`, `relic_gear_value: 0.5`, `haggle_bonus: 0.2`, `lodging_per_player: 50`, `revive_fine_fee_mult: 1.0`, `permit_cost_per_player: {2: 2500, 3: 25000}`, `permit_level: {2: 4, 3: 7}`, `value_bands: {cheap: 50, expensive: 500}`, `fragile_loss: {light: 0.1, medium: 0.25, heavy_scuff: 0.5}`, `hire_share: 0.10`, `hire_condolence: 0` |
| freedom | `attitude_dc`, `notoriety_tiers`, `notoriety_fee_mult`, `fines`, `vision_angle: 120`, `dark_sight_m: 1.5`, `talk_range: 3`, `wary_talk_range: 6`, `wary_trigger_range: 1.5`, `talk_cam_turn_s: 0.3`, `talk_look_deg: [30, 20]`, `quick_answer_s: 6`, `quick_soothe: 20`, `quick_ignore: 15`, `talk_break_m: 8`, `listen_range: 10`, `die_watch_range: 6`, `patience`, `betray` |
| stealth | `freeze_s: 3`, `notice_deg: {base: 90, per_pp: 6, min: 60, max: 160}`, `notice_m: {base: 8, per_pp: 0.5, min: 4, max: 14}`, `near_m: {base: 2, per_pp: 0.5, min: 1, max: 5}`, `rogue_hide_adv_s: 10` (04 전투 문서 5장, 07 몬스터 도감 1.3절, 2026-12-04) |
| dungeon | `sections: 2`, `section_depths`, `rooms_per_section`, `groups_per_section`, `traps_per_section`, `trap_hide_dc`(깊이 구간별), `mimics_per_band`, `trap_damage_cap: 0.6` |
| party | `party_scale: {count: {1: 0.25, 2: 0.5, 3: 0.75, 4: 1.0}, hp: {1: 0.35, 2: 0.6, 3: 0.8, 4: 1.0}, damage: {1: 0.4, 2: 0.65, 3: 0.85, 4: 1.0}, section_value: {1: 0.3, 2: 0.55, 3: 0.8, 4: 1.0}}` |
| threat | `threat_kill_xp: 150`, `torch_light_s: 3`, `torch_light_from_fire_s: 1`, `voice_clip_keep: 20`, `perception_hint: 12` |
| road | `event_chance: 0.5`, `stack_chance: 0.2`, `first_expedition_free: true`, `start_after_s`, `end_tail_s`, `max_s: 75`, `cargo_min_cp: 500`, 사건마다 묶음 `bandits`, `checkpoint`, `stranger`, `race`, `wheel`, `driver` (16 길 사건 문서, 2026-12-05 초기값) |
| meta | `currency: guild_tally`, `earn_base: 2`, `earn_per_expedition: 3` (조합 패, 02 캐릭터 문서 1.4절, 2026-12-05 초기값) |
| species | `darkvision_m: 3`, `darkvision_fade_m: 2`, `tremorsense_m: 18`, `tremorsense_s: 60` (02 캐릭터 문서 1.1절, 2026-12-05 초기값) |
| progression | `xp_by_cr`, `max_level: 10`, `xp_levels: {2: 600, 3: 1500, 4: 2300, 5: 7800, 6: 14600, 7: 21400, 8: 27400, 9: 33400, 10: 39400}`, `combat_xp_div: 4`, `subclass_card_levels: [3, 5, 7, 9]`, `cards_offered: 3`, `milestone_xp`, `credit_window_s: 10`, `fee_raise: 0.30` |

- 던전 키 (2026-12-05, 08 던전 문서 2.5절 모듈식): 층은 없다. 단마다 값은 `*_per_section`(1 윗갱, 2 아랫갱), 깊이 구간마다 값은 `*_per_band`, `bands`(1~3)로 쓴다. 검사기는 `*_per_floor`와 `floors`를 거부한다.

- `cast_s`, `bonus_cast_s`: 슬롯 주문 1.4초, 보너스 행동 주문 0.8초(03 판정 문서 6.1절). 범위 주문은 이 시간이 예고 시간이다. `dice_roll_s`는 기술 판정의 주사위 연출 시간이다.
- `walk_mps`, `run_mps`, `dex_speed_per_mod`: 걷기 초당 3m, 달리기 초당 5m, DEX 보정 +1마다 3%(02 캐릭터 문서 2장). `short_rest_s`: 짧은 휴식 30초.
- `shorten_per_mod`: 피할 수 없는 효과의 지속 시간이 관련 능력치 보정 +1마다 줄어드는 비율. 플레이어와 몬스터가 같이 쓴다(03 판정 문서 3.1절, 3.2절).
- `friendly_fire_default`: 로비 설정 "아군 피해"의 기본값 50%. 고를 수 있는 값은 100 / 50 / 0%이고, 첫 원정부터 같다(04 전투 문서 10장).
- `death_save_s`: 쓰러진 사람의 사망 내성이 저절로 굴러가는 간격(03 판정 문서 5장).
- `patience` (2026-12-04, `wary_window_s`와 `wary_sheathed_bonus_s`를 바꾼다): `{drain_armed: 20, drain_sheathed: 10, approach_per_m: 10, draw_in_talk: 40, flank_per_s: 15, shout: 30, failed_check: 50, back_off_per_s: 15, gift: [40, 20, 10], gift_min_frac: 0.2, gift_small: 5, talk_mult: 0.25, outnumber_mult: [0.75, 1.25], weak_target_mult: 1.25, hands_up_total_s: 10, reset_m: 6, reset_s: 20}`(05 자유도 문서 5.3절, 5.5절).
- `betray` (2026-12-04): `{downed: 0.3, rich_hand: 0.2, rich_hand_mult: 10, guide_trap: 0.25, tell_s: 2, grace_s: 30}`(탐욕 `greed`를 곱한다). `surrender: 0.5`, `follow_m: [6, 8]`, `toll_hint`, `rally_m: 30`, `search_s: 20`(05 자유도 문서 5.7~5.9절, 07 몬스터 도감 1.9절).
- `talk_range`, `wary_talk_range`, `wary_trigger_range`: 대화 거리 3m, 경계 중인 몬스터와의 대화 거리 6m, 경계 공격 거리 1.5m(05 자유도 문서 2.1절, 5.3절, 07 몬스터 도감 1.4절).
- `talk_cam_turn_s`, `listen_range`, `die_watch_range` (2026-12-02 결정): 무거운 대화를 열면 시야가 0.3초 동안 상대 쪽으로 돌아가 붙고, 좌우 30도·위아래 20도까지 둘러볼 수 있다(`talk_look_deg`, 2026-12-04, 킹덤 컴식). 가벼운 대화의 대답 시간은 6초(`quick_answer_s`)다. 8m 넘게 멀어지면 대화가 끝난다(`talk_break_m`). 다른 플레이어의 대화는 10m 안에서 듣는다(초기값). 판정 주사위를 던지면 상대와 6m 안의 구경꾼이 고개를 돌려 주사위를 따라 본다(03 판정 문서, 05 자유도 문서).
- `breath_s`: 기본 숨 시간 12분. 굴의 `breath_mult`를 곱한다(10 런과 성장 문서 4장).
- 경제와 성장 수치는 경제 시뮬레이션 v2 뒤의 결정(2026-12-02)을 따른다(research/economy-simulation-v2.md). 근거와 규칙은 06 경제와 아이템 문서 2장과 10 런과 성장 문서에 있다.
- `start_vault_per_player`: 런 시작 금고 1인당 20gp(2000cp). 런을 시작할 때의 인원을 곱한다(4인 80gp).
- `lodging_per_player`: 숙박비 1인 5sp.
- `revive_fine_fee_mult`: 부활 벌금. 죽은 사람마다 그 원정에 낸 1인 입장료 × 1.0. 정산 때 빠지고 외상은 없다. 벌금을 뺀 금고로 다음 원정의 파티 전원 입장료를 낼 수 없으면 `end_run`(`bankrupt`)이다(10 런과 성장 문서 7장).
- `permit_cost_per_player`, `permit_level`: 허가증 값(cp, 1인당)과 파티 레벨 조건. 2급(2티어) 25gp × 인원·레벨 4, 1급(3티어) 250gp × 인원·레벨 7(10 런과 성장 문서 6.3절).
- `fee_raise`: 원정을 마칠 때마다 입장료 30% 인상. 오른 횟수는 굴마다 따로 센다. 1티어 굴은 런 시작부터, 2·3티어 굴은 허가증을 산 원정부터 센다. 입장료(1인) = Tunnel `fee` × (1 + `fee_raise`)^n × `notoriety_fee_mult`, 동화 단위 올림(10 런과 성장 문서 5장).
- `party_scale`: 1~4인 보정. `count`는 무리 마리 수(종류마다 확률 반올림, 무리마다 최소 1), `hp`와 `damage`는 보스를 포함한 모든 몬스터(07 몬스터 도감 2장), `section_value`는 단 목표 가치(08 던전 문서 4.1절). 인원은 플레이어 수이고 고용 동료는 세지 않는다.
- `xp_levels`: 레벨 2~10의 누적 필요 XP. 규칙은 "레벨 하나 = 그 티어에서 보통 4인 원정 한 번의 XP"다. 2026-12-02 07의 2·3티어 재조정 뒤 같은 규칙으로 다시 맞췄다(초기값, 10 런과 성장 문서 6.3절, research/monster-retune.md).
- `combat_xp_div`: 전투 XP는 4인 기준 XP를 4로 나눈다. 인원과 상관없다(10 런과 성장 문서 6.3절).
- `notoriety_fee_mult`: 악명 단계별 입장료 배율(05 자유도 문서 8.2절).
- `value_bands`: 가격을 막연하게 볼 때 "쌈 / 보통 / 비쌈"을 가르는 기준가(cp). 굴의 물건 가치 배율을 곱한다(11장, 06 경제와 아이템 문서 4.1절).
- `hire_share`, `hire_condolence`: 고용 동료의 품삯과 위로금(초기값, 2026-12-02). 품삯은 동료 한 명마다 그 원정의 매입소 판매액([전부 팔기]와 [골라 팔기])의 10%다. 동전, 의뢰 보수, 이야기 보수에는 붙지 않는다. 동료가 죽어도 빠지고, 위로금(동료가 죽었을 때의 벌금)은 0이다(09 여관과 NPC 문서 7장, research/hireling-cost.md).
- `fragile_loss`: 깨지기 쉬운 물건이 충격마다 잃는 비율. 약함 10%, 보통 25%, 큰 충격은 `shatter`면 깨지고 `scuff`면 50%(06 경제와 아이템 문서 5.13절).
- `dark_sight_m`: 사람과 NPC가 빛 없는 곳에서 보는 거리 1.5m. 08 던전 문서 6장과 05 자유도 문서 6.2절이 같은 값을 쓴다.
- `threat` (2026-12-02, 초기값): 위협을 죽였을 때 파티 마일스톤 XP 150. 횃불은 부싯돌로 3초, 다른 불에 대면 1초에 붙는다(08 던전 문서 6장). 장산범 목소리 토막은 사람마다 최근 20개까지 메모리에만 둔다(12 사운드와 기술 문서 2.2절). 장산범의 "숨소리가 없다" 자막은 수동 지각 12 이상(07 몬스터 도감 14.2절). 위협 하나하나의 값은 07 몬스터 도감 14.9절의 Behavior 모듈에 둔다.
- `trap_damage_cap`: 함정 한 번의 피해 상한. 그 층 권장 레벨의 평균 최대 HP에 곱한다(08 던전 문서 5장).

## 18. 파일 구성 (권장)

- 작성은 사람이 읽기 쉬운 YAML로 하고, 빌드할 때 엔진 형식으로 바꾼다.
- 문자열도 YAML(`strings/ko.yaml`)로 쓰고, 빌드할 때 Godot 번역 기능이 읽는 CSV로 바꾼다(12 사운드와 기술 문서 2.3절).
- 폼 종류마다 폴더 하나, 콘텐츠 묶음마다 파일 하나다.

```
data/
  constants.yaml
  strings/ko.yaml
  materials.yaml  statuses.yaml  reactions.yaml
  actors/  players.yaml  townsfolk.yaml  goblins.yaml  undead.yaml ...
  behaviors.yaml  attacks.yaml  features.yaml  spells.yaml  classes.yaml  species.yaml  backgrounds.yaml  unlocks.yaml
  items/   metal.yaml  relic.yaml ...
  objects.yaml  traps.yaml  rooms.yaml  tunnels.yaml  groups.yaml
  verbs.yaml  requests.yaml  lies.yaml  crimes.yaml
  dialogues/  quests.yaml  stories.yaml  clues.yaml
  road_events.yaml
```

- 빌드할 때 검사한다: 없는 id 참조, 빠진 필수 필드, 문자열 키 누락, 수식 오류. 하나라도 있으면 빌드가 실패한다.
- 엔진은 Godot이다. 빌드할 때 YAML을 JSON으로 바꾸고, 게임은 그 JSON을 GDScript 데이터 클래스로 읽는다(12 사운드와 기술 문서 2.3절).

## 19. RoadEvent (길 사건, 2026-12-05)

마을과 굴 사이 마차 길에서 일어나는 사건(16 길 사건 문서)이다. 길 하나를 달릴 때 Constants `road.event_chance`로 사건이 생길지 정하고, 생기면 그 길에서 일어날 수 있는 사건 가운데 가중치로 하나를 고른다. 사건 하나하나의 시간 수치는 Constants `road`에 둔다.

| 필드 | 형식 | 설명 |
|------|------|------|
| id, name | id, 문자열 키 | |
| legs | `out` / `back` 목록 | 일어나는 길. `out`은 마을 → 굴, `back`은 굴 → 마을(밤) |
| weight | {길: 수} | 길마다 기본 가중치. `legs`에 없는 길은 쓸 수 없다 |
| weight_add | {by, per, max} 목록 (선택) | `by`의 값이 `per` 늘 때마다 +1, 최대 `max`. `by`: `cargo_cp`(짐칸 짐 값), `cargo_lb`(짐칸 짐 무게), `notoriety_tier`(악명 단계 0~4) |
| requires | `bed_cargo` / `rivals_today` 목록 (선택) | `bed_cargo`: 짐칸 짐이 `road.cargo_min_cp` 이상. `rivals_today`: 이번 원정에 경쟁 파티가 같은 굴에 들어온다(08 던전 문서 11장) |
| stacks | 참/거짓 | 다른 사건에 겹칠 수 있다(마부 사고) |
| weapons | 참/거짓 | 사건 동안 짐칸의 무기 잠금(15 §3.1-1)이 풀린다 |
| outcomes | {id, weight, legs, min_expedition, stack_only} 목록 (선택) | 사건이 시작될 때 호스트가 숨겨서 고르는 결과. `stack_only`는 겹칠 때만 나온다 |
| cast | {actor, count, scaled, mount, min_level, outcome, legs} 목록 | 나오는 인물과 몬스터. `mount`는 타고 오는 Actor, `scaled`는 1~4인 마리 수 보정, `outcome`이나 `legs`를 적으면 그 결과나 그 길에서만 나온다 |
| checks | {이름: Check} | 사건의 판정(9장). 사회 판정 DC는 05 자유도 문서 4장의 수식(`attitude_dc + request_mod` 등)을 쓴다 |
| crime | Crime id (선택) | 사건이 낳는 범죄(검문 돌파 `run_checkpoint`) |
| lines | {장면: 문자열 키 목록} | 장면마다 마부와 다른 인물의 대사. 목록에서 하나를 말한다 |

- 검사기는 `weight`와 `outcomes`의 길이 `legs` 안에 있는지, `cast`의 `outcome`이 있는 결과인지 본다.

```yaml
- id: bandits
  name: str.road_event.bandits.name
  legs: [out, back]
  weight: {out: 1, back: 3}
  weight_add: [{by: cargo_cp, per: 2500, max: 4}]
  requires: [bed_cargo]
  weapons: true
  cast:
    - {actor: bandit, count: 4, scaled: true, mount: riding_horse}
    - {actor: bandit_captain, count: 1, mount: riding_horse, min_level: 3}
  checks:
    back_off: {skill: intimidation, dc: attitude_dc + request_mod + strength_mod, roll_mode: player_roll}
  lines:
    start: [str.road.bandits.start_1, str.road.bandits.start_2]
```
