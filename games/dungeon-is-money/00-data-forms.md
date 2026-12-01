# 00 공통 폼 (데이터 규약)

> 범위: 모든 문서 · 상태: 완료 (2026-12-01) · 상위 문서: [README](README.md)

## 1. 목적과 원칙

- 게임의 모든 콘텐츠(인물, 몬스터, 물건, 함정, 방, 굴, 의뢰, 대사, 상호작용)는 이 문서의 **공통 폼**에 맞춰 데이터로 적는다.
- 코드는 폼을 읽어서 동작한다. 특정 몬스터나 특정 함정을 위한 코드를 따로 쓰지 않는다.
- 새 콘텐츠를 늘릴 때는 데이터 한 줄을 추가한다. 새 폼이나 새 효과 종류가 필요할 때만 코드를 고친다.
- 01~12 문서의 표는 모두 이 폼들의 실제 값(인스턴스)이다. 문서와 데이터가 다르면 이 문서의 폼을 기준으로 맞춘다.
- 폼은 서로를 id로 참조한다. 같은 내용을 두 곳에 적지 않는다.

### 1.1 폼 한눈에 보기

```
Entity (모든 존재의 바탕)
 ├─ Actor (플레이어, NPC, 몬스터) ── Behavior, Dialogue, Attack, Feature
 ├─ Item (물건) ── Weapon, Armor 블록
 └─ WorldObject (문, 상자, 기둥 등)

Effect (모든 결과의 공통 단위)  ← Attack, Spell, Feature, Trap, Status, Reaction, Verb, Quest가 모두 이걸 쓴다
Trigger (언제 일어나나)        ← Trap, Status, Behavior, Reaction이 쓴다
Check (판정)                  ← Verb, Trap, Attack, Spell이 쓴다

Material, Status, Reaction      물리 상호작용
Verb, Request, Lie, Crime       플레이어 상호작용과 자유도
Room, Tunnel, Group             던전 생성
QuestTemplate, StoryArc, Clue   의뢰와 이야기
Constants                       전역 수치
```

## 2. 공통 규약

| 항목 | 규칙 | 예 |
|------|------|----|
| id | 영어 소문자와 밑줄. 폼 종류를 앞에 붙이지 않는다. 전체에서 겹치지 않는다. | `goblin_warrior`, `rusty_hinge`, `oil_floor` |
| 텍스트 | 데이터에는 문장을 직접 쓰지 않는다. 문자열 키를 쓰고, 문장은 언어별 문자열 표에 둔다. | `name: str.item.rusty_hinge.name` |
| 무게 | 파운드(lb), 소수 한 자리 | `1.0` |
| 거리 | 미터(m) | `9` |
| 시간 | 초 | `6` |
| 돈 | 동화(cp) 정수. 표시할 때만 gp/sp/cp로 바꾼다. | 1gp = `100` |
| 주사위 | `NdM+K` 문자열 | `1d6+2`, `2d8` |
| 수식 | 아래 변수와 사칙연산, `max`, `min`, `floor`만 쓴다. | `10 + mod(wis) + prof` |
| 태그 | 문자열 목록. 효과와 반응이 태그로 대상을 고른다. | `[metal, shiny]` |
| 확률 | 0~1 소수 | `0.3` |

**수식 변수:** `mod(능력치)`, `score(능력치)`, `prof`(숙련 보너스), `level`, `floor`(층), `party_size`, `tunnel.value_mult`, `damage_taken`, `item.value`, `crime.fine`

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
| hp | 정수 (선택) | 부술 수 있는 물체와 Actor만 |
| ac | 정수 (선택) | |

## 4. Actor (플레이어, NPC, 몬스터)

Entity를 이어받는다. 플레이어, NPC, 몬스터가 같은 폼을 쓴다. 다른 점은 값뿐이다.

| 필드 | 형식 | 설명 |
|------|------|------|
| control | `player` / `npc` / `monster` | |
| abilities | {str, dex, con, int, wis, cha} | |
| level, class | 정수, Class id (선택) | 플레이어와 클래스 NPC |
| cr | 문자열 (선택) | 몬스터 도전 등급 |
| xp | 정수 (선택) | 처치·무력화 XP. 비우면 Constants의 `xp_by_cr`로 계산하고, NPC는 템플릿 값을 쓴다(10 런과 성장 문서 6.3절). |
| speed | 배율 (플레이어 걷기 = 1) | |
| senses | {view_angle, view_range_lit, view_range_dark, darkvision} | 07 몬스터 도감 1.3절 |
| skills | {기술 id: 보정} | 지정하지 않으면 능력치 보정만 |
| saves | 능력치 목록 | 숙련한 내성 |
| passive | {perception, stealth, insight, sleight} | 비우면 `10 + 보정`으로 계산 |
| attacks | Attack id 목록 | |
| features | Feature id 목록 | 클래스 특성, 몬스터 특수 능력 |
| resist, immune, vulnerable | 피해 종류 목록 | |
| equipment | {slot: Item id} | |
| inventory | Item id 목록 또는 LootTable id | |
| wallet | 주사위 (cp) | |
| faction | 문자열 | `townsfolk`, `guard`, `goblin`, `kobold`, `undead`, `rival_party` 등 |
| attitude | `friendly` / `neutral` / `wary` / `hostile` 또는 확률표 | 처음 태도 |
| negotiable | 참/거짓 | 비우면 `score(int) >= 8` |
| desires | 태그 목록 | 뇌물과 던지기 미끼(08 던전 문서 12.5절) |
| bribe_mult | 배율 | 뇌물 기준가에 곱한다. 루츠는 `0.5` |
| behavior | Behavior id | 5장 |
| dialogue | Dialogue id | 14장 |
| voice | `human_m` / `human_f` / `goblin` / `kobold` / `none` | 주사위 눈 읽기 목소리 |
| witness_role | `exiler` / `guard` / `caller` / `reporter` / `none` | 05 자유도 문서 6.3절 |
| merchant | Merchant id (선택) | 사고파는 인물 |
| party_scaled | 참/거짓 | 무리 마리 수 인원 보정 대상 |
| on_death | Effect 목록 | 떨어뜨리는 물건, 여관 폐쇄 같은 결과 |

```yaml
- id: goblin_warrior
  kind: actor
  control: monster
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
| investigate_noise | delay_s, look_around_s | 소리 난 곳으로 간다 | 대부분 |
| wary_window | seconds, sheathed_bonus_s | 공격 전 경계 시간 | 고블린, 코볼드 |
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
| engulf | save, dc | 몸으로 삼킨다 | 젤라틴 큐브 |
| alarm | trigger, radius, duration_s | 감지하면 소리를 낸다 | 비명버섯 |
| loot_items | — | 물건을 줍는다 | 경쟁 파티 |
| return_on_breath | threshold | 숨이 가까우면 입구로 돌아간다 | 경쟁 파티 |
| pickpocket_players | chance_per_min | 플레이어를 소매치기한다 | 세라 |
| witness | — | 목격 규칙을 따른다(witness_role) | 모든 NPC |
| shop | merchant | 거래한다 | 상인, 코볼드 장사꾼 |
| visit_area | area, times_per_day | 정해진 곳을 둘러본다 | 경비(뒷마당) |

```yaml
- id: goblin_pack
  states: [idle, suspicious, wary, combat, flee]
  modules:
    - {module: investigate_noise, delay_s: 0.5, look_around_s: 3}
    - {module: wary_window, seconds: 3, sheathed_bonus_s: 3}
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
| mastery | Mastery id (선택) | 04 전투 문서 7장 |
| on_hit | Effect 목록 | 마비, 붙잡힘, 녹 같은 추가 효과 |
| noise | m | 맞았을 때 소리 |

## 7. Effect (모든 결과의 공통 단위)

공격, 주문, 특성, 함정, 상태, 반응, 대화, 의뢰의 **결과는 모두 Effect 목록**이다. 새 콘텐츠는 기존 Effect를 조합하고, 정말 새로운 결과가 필요할 때만 Effect 종류를 추가한다.

| type | 매개변수 | 결과 |
|------|---------|------|
| damage | dice, damage_type, save | 피해 |
| heal | dice | 회복 |
| apply_status | status, duration_s, save | 상태를 건다 |
| remove_status | status | 상태를 없앤다 |
| push | distance | 밀어낸다 |
| prone | save | 넘어뜨린다 |
| grapple | escape_dc, escape_skills | 붙잡는다 |
| modify_stat | stat, amount, until | 능력치를 바꾼다 (`rest`, `permanent`, 초) |
| modify_ac | amount, permanent, min | AC를 바꾼다 |
| transform_item | filter_tags, into | 물건을 바꾼다 (금속 → 녹 덩어리) |
| drop | table / item, chance | 물건을 떨어뜨린다 |
| give_item / take_item | item, count | 주고받는다 |
| money | amount | 금고에 넣거나 뺀다 |
| xp | amount, split: `divide` / `whole` | 파티 XP에 더한다. 전투 XP는 `divide`(원정 인원으로 나눈 몫), 마일스톤은 `whole`(그대로) |
| noise | radius | 소리를 낸다 |
| light | radius, duration_s | 빛을 낸다 |
| area | shape, radius, duration_s, tick_s, effects | 장판을 만든다 (불바다, 가스, 기름) |
| spawn | entity, count | 무언가를 만든다 |
| move_actor | to | 옮긴다 (회전 벽) |
| block_path | duration | 통로를 막는다 |
| reveal | what: `traps` / `map` / `cache` / `clue` | 드러낸다 |
| attitude | steps / set | 태도를 바꾼다 |
| notoriety | points | 악명을 올린다 |
| exile | — | 추방한다 |
| trigger_trap | — | 함정을 발동시킨다 |
| set_flag | flag, value | 이야기와 메타 저장 플래그 |
| start_dialogue | dialogue, topic | 대화창을 연다 |
| end_expedition | mode: `return` | 귀환한다 |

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
| reaction_set | `social` / `stealth` / `spell_save` / `haggle` / `none` | 상대가 주사위를 보고 하는 반응(03 판정 문서 6.5절) |

| roll_mode | 누가, 어떻게 | 쓰는 곳 |
|-----------|-------------|--------|
| player_roll | 플레이어가 고른 행동. 주사위가 보인다. | 기술 판정, 주문 시전, 사망 내성 |
| target_roll | 플레이어 행동의 결과로 상대가 던진다. 주사위가 보인다. | 내 주문에 대한 내성, 흥정 |
| hidden_roll | 보이지 않게 굴린다. | 무기 전투, 전투 중 몬스터 능력에 대한 내성 |
| passive | 주사위 없이 고정값으로 비교한다. | 함정 내성, 집중 유지, 자동 감지, NPC가 거는 판정 |

## 10. 물리 상호작용 폼

### 10.1 Material

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `cloth`, `wood`, `fungus`, `bone`, `metal`, `stone`, `glass`, `flesh`, `jelly` |
| ignite | `never` / 초 | 불이 옮겨붙기까지의 시간 |
| burns_to | Item id (선택) | 타면 무엇이 되나 (가치 0의 재) |
| breakable_on_impact | 참/거짓 | 던져서 부딪히면 깨지나 |
| impact_noise | m | 부딪힐 때 소리 |
| acid_corrodes | 참/거짓 | |
| tags | 태그 목록 | `flammable`, `conductive`(MVP 이후) 등 |

### 10.2 Status

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | `burning`, `wet`, `oiled`, `poisoned`, `acid_coated`, `prone`, `grappled`, `paralyzed`, `frightened`, `incapacitated`, `blinded`, `deafened`, `hidden`, `engulfed` |
| duration_s | 초 / `until_removed` | |
| tick | {interval_s, effects} | |
| modifiers | 목록 | `disadvantage: ability_checks`, `cannot: hide`, `speed_mult: 0.5`, `fire_damage_mult: 2` 등 |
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
| value | cp | 기준가 |
| rarity | `common` / `uncommon` / `rare` | 감정 DC와 가격 공개 여부 |
| bulky | 참/거짓 | 비우면 `weight >= 10 and category not in [gear, relic_gear]` |
| spawn | {floors, tunnels, weight} | 어디서 얼마나 자주 나오나 |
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
| magic.capacity | {weight, max_size} (선택) | 보관 가방처럼 무게를 지우는 용기 |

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
| chalk_mark | 분필 | 없음 |
| talk | E | 없음 |
| persuade, intimidate, deceive | dialogue | 설득, 위협, 기만 |
| bribe | dialogue | 없음 (가치 비교) |
| trade, haggle | dialogue | 흥정 |
| suspect | dialogue | 통찰 |
| pickpocket | crouch_E | 손재주 vs 수동 지각 |
| first_aid | E (쓰러진 동료) | 의학 |
| help | 알림에서 E | 없음 (이점) |
| give | E_hold (동료) | 없음 |
| gesture | 휠 | 없음 (소리 없음) |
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
| barks | {상황: 문자열 키 목록} | 대화창 밖에서 하는 말. `wary`, `bribed`, `fail_read`, `crime_seen`, `exile` 등 |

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
| save | Check (roll_mode: passive) | |
| hide_dc, disarm_dc | 층별 값 | |
| rearm | `none` / 초 | 다시 발동하는 간격 (칼날 진자 3초) |
| disarm_yield | {item, count} | 해제하면 얻는 것 |
| placeable | 참/거짓 | 플레이어가 설치할 수 있나 |
| spawn | {tunnels, floors, room_tags} | |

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
| fee | cp | 1인 입장료 |
| value_mult | 배율 | |
| group_density, trap_density | 배율 | |
| env_rules | Status/Area id 목록 | 물, 포자, 어둠 |
| light_mult | 배율 | 송장 창고 0.5 |
| breath_mult | 배율 | 악마의 항문 0.5 |
| groups | {floor: [{group, weight}]} | |
| special_rooms | Room id 목록 | |
| endpoint | Room id | |
| endpoint_xp | 정수 | 종착점 클리어 마일스톤 XP |
| category_weights | {category: 배율} | 08 던전 문서 4.2절 |
| object_weights | {object: 배율} | 08 던전 문서 12.6절 |
| living_object_chance | 확률 | 악마의 항문 0.2 |

### 15.4 Group

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| members | [{actor, count}] | 4인 기준 |
| scaled | 참/거짓 | 인원 보정을 받나 |
| attitude | 확률표 (선택) | Actor 값을 덮어쓴다 |

## 16. 의뢰와 이야기 폼

### 16.1 QuestTemplate

| 필드 | 형식 | 설명 |
|------|------|------|
| id | id | |
| kind | `collect` / `specific_item` / `proof` / `relic_recovery` / `endpoint` / `deliver` / `steal` | |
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
| id | id | `clue_01` ~ |
| channel | `item` / `overheard` / `environment` / `behavior` / `document` / `npc_line` | |
| source | id | 물건, 대사, 방, 행동 모듈 |
| codex | 문자열 키 | 도감에 남는 글 |
| truth | 문자열 키 | 개발팀 전용. 가리키는 진실 |

## 17. Constants (전역 수치)

흩어진 수치를 한 파일에 모은다. 튜닝은 이 파일만 고친다.

| 묶음 | 예 |
|------|----|
| time | `round_s: 6`, `dice_roll_s: 2.0`, `bonus_roll_s: 1.2`, `bleed_out_s: 30`, `wary_window_s: 3` |
| combat | `bounce_per_ac: 0.05`, `bounce_max: 0.75`, `crit_on: 20`, `damage_number_range: 15` |
| carry | `carry_mult: 15`, `light_hold_mult: 1`, `heavy_hold_mult: 5`, `drag_mult: 30`, `bulky_weight: 10` |
| throw | `throw_table`, `charge_min: 0.4`, `charge_s: 1.0` |
| economy | `start_vault_per_player: 1500`, `offcategory_buy: 0.3`, `unappraised_buy: 0.5`, `relic_gear_value: 0.5`, `haggle_bonus: 0.2` |
| freedom | `attitude_dc`, `notoriety_tiers`, `fines`, `vision_angle: 120` |
| dungeon | `rooms_per_floor`, `groups_per_floor`, `traps_per_floor`, `trap_dc_by_floor` |
| party | `party_scale: {1: 0.5, 2: 0.7, 3: 0.85, 4: 1.0}` |
| progression | `xp_by_cr`, `xp_levels: {2: 300, 3: 900, 4: 2700, 5: 6500}`, `milestone_xp`, `credit_window_s: 10`, `fee_raise: 0.15` |

## 18. 파일 구성 (권장)

- 작성은 사람이 읽기 쉬운 YAML로 하고, 빌드할 때 엔진 형식으로 바꾼다.
- 폼 종류마다 폴더 하나, 콘텐츠 묶음마다 파일 하나다.

```
data/
  constants.yaml
  strings/ko.yaml
  materials.yaml  statuses.yaml  reactions.yaml
  actors/  players.yaml  townsfolk.yaml  goblins.yaml  undead.yaml ...
  behaviors.yaml  attacks.yaml  features.yaml  spells.yaml  classes.yaml
  items/   metal.yaml  relic.yaml ...
  objects.yaml  traps.yaml  rooms.yaml  tunnels.yaml  groups.yaml
  verbs.yaml  requests.yaml  lies.yaml  crimes.yaml
  dialogues/  quests.yaml  stories.yaml  clues.yaml
```

- 빌드할 때 검사한다: 없는 id 참조, 빠진 필수 필드, 문자열 키 누락, 수식 오류. 하나라도 있으면 빌드가 실패한다.
- 엔진이 정해지면(12 문서) 이 폼을 그대로 엔진의 데이터 형식(ScriptableObject, Resource 등)으로 옮긴다.
