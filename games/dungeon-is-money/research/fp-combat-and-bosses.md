# 틈이 길어야 성장이 보인다: 1인칭 전투와 보스 역기획

> 작성 2026-12-09 · 역기획서 · 악당의 밤(21 §7, §7.1), 04 전투, 07 몬스터를 설계할 때 옆에 두고 본다. 이 문서는 그 문서들을 고치지 않는다. 디자이너의 규칙(2026-12-09)은 "기믹 보스는 좋지만 모든 패턴 끝에는 반드시 마음껏 때리는 틈이 있어 강해진 파티가 더 적은 횟수로 잡는다"이다.

1인칭 근접 전투를 잘 만든 게임들은 같은 답에 모였다. **3인칭 카메라가 하던 일을 적의 몸과 소리가 대신한다.** 예고는 머리와 윗몸 높이의 자세로 보이고, 소리는 예고가 시작될 때 나며, 시야 밖의 공격은 규칙으로 앞에 두거나 소리로 알린다. 맞는 범위는 너그럽고, 맞는 순간 칼은 멈추며, 발차기는 모두가 사랑했지만 모든 게임이 비용이나 재사용 시간으로 묶었다. 보스 쪽에서 디자이너의 규칙은 1인칭에서 이미 검증된 꼴이다. 데스티니는 피해 틈을 아주 꼼꼼히 통제하고, 딥 락 갤럭틱은 기믹으로 껍데기를 열고 피해로 횟수를 정하며, 둠 이터널은 방패, 기믹, 짧은 틈을 되풀이한다. 그러나 **성장이 보이는 것은 세 조건이 설 때뿐이다.** 틈에 상한이 없어야 하고(딥 락의 30~40% 체력 문과 다크 앤 다커의 20% 저주는 센 파티의 이득을 지운다), 틈이 화력보다 넉넉해야 하며(적어도 한 번의 연속 공격과 다가가는 시간), 틈 안에 무적이 없어야 한다(보더랜드 3의 면역 단계는 가장 큰 불만이었다). 숫자로는 근접 예고 1~1.5초(2초를 넘기면 플레이어가 세기 시작한다), 땅 표시 1.5~5초, 페이즈 2~3개, 혼자일 때 체력은 넷의 약 40%이고 한 대의 아픔은 그대로다. 틈 없이 사랑받는 적(레프트 4 데드의 탱크와 위치, 버민타이드의 괴물, 바이오쇼크의 빅 대디)은 모두 보스가 아니라 위협이다. 그래서 증거는 디자이너의 나눔, 곧 **악당의 밤에는 틈이 있는 정면 싸움, 던전에는 이길 수 없는 규칙의 위협**을 그대로 뒷받침한다. 우리에게 남은 위험은 다섯이다. 0.9초 예고의 자세가 서로 닮아 동전 던지기가 되는 것, 3m 넘는 악당의 머리에 칼이 닿지 않는 것, 넷이 악당의 등에 몰려 50% 아군 사격으로 서로 쓰러뜨리는 것, 손맛(히트스톱과 화면 꺾임)의 무게를 표적의 최대 체력으로 나누니 악당 앞에서는 어떤 무기로 쳐도 손맛이 같다는 것, 그리고 21 §7.1의 체력 표가 틈의 길이를 모른다는 것이다. 표는 파티가 악당에게 칼을 휘두르는 시간을 싸움의 약 27%로 잡았다. 패턴 5초마다 틈 4초를 주면 틈만 세도 그 몫이 33%이고, 한 사람을 노리는 패턴 동안의 칼질까지 더하면 35%를 넘는다. 첫 악당이 2분이 아니라 약 1분 반~1분 40초에 죽는다. 마지막 장에 규칙 스무 개, 수치 표, 인원별 체력 제안, 검사 목록을 둔다.

## 이 문서를 읽는 법

두 부분이다. 1~5장은 1인칭 근접 전투, 6~10장은 보스와 큰 적이다. 11장은 연구의 빈 곳, 12장은 맺음, 13장은 우리 게임에 옮길 규칙과 수치와 검사 목록이다. 게임 이름 옆의 표시는 셋이다. **[1인칭]**은 1인칭 게임이다. **[겸용]**은 1인칭과 3인칭을 고를 수 있는 게임이다(모드하우, 쉬발리 2, 스카이림, 아바우드). **〔요소만〕**은 1인칭이 아니어서 장치 하나만 가져온 게임이다(다크 소울, 엘든 링, 세키로, 몬스터 헌터, 와우, 파판 14, 하데스, 포 아너, 엑사니마).

| 확실도 | 뜻 |
|---|---|
| **공** | 개발사 사람의 말, 개발 블로그와 강연, 공식 패치 노트, 공식 공략 |
| **파** | 게임 데이터에서 읽은 값을 옮긴 위키(딥 락 wiki.gg, 다크 앤 다커 위키, 엘든 링 wiki.gg) |
| **가** | 공략, 리뷰, 분석 기사, 커뮤니티가 직접 재 본 값 |
| **소** | 포럼 일화, 검색 발췌로만 본 것, 출처끼리 어긋나는 것 |

Fandom, UESP, steamdb는 자동 접근을 막았다. 그래서 모드하우, 스카이림, 버민타이드 위키의 숫자는 검색 발췌(소)다. **1인칭 스튜디오 가운데 예고나 틈의 길이를 프레임 단위로 공개한 곳은 없다.** 숫자는 모두 원 게임의 값이다. 우리에게 옮길 때는 `data/constants.yaml`의 초기값 후보로만 쓴다. "추론"과 "계산"이라고 쓴 문장은 출처의 말이 아니라 이 문서의 셈이다.

21 §7이 처음 질문과 다른 곳은 21이 맞다(코디네이터 정정, 2026-12-09). 악당의 밤은 직업, 레벨, 무기를 모두 꺼내는 정면 싸움이고, 물건으로 속여 푸는 수수께끼가 아니다. 그래서 이 문서에서 방, 함정, 지형(다크 메시아의 키클롭스 같은 것)은 **싸움 안에서 틈을 열거나 늘리는 길**로만 다룬다. 이기는 다른 길로 다루지 않는다. 던전은 생태계가 주인공이고 짧고 지저분한 싸움 몇 번만 있으며, 던전의 위협은 아무리 강해져도 이길 수 없다.

## 1. 1인칭 근접의 뼈대: 답은 다섯 가지로 모였고, 물리는 휘두르기만 맡길 때 사랑받았다

1인칭 근접 게임들은 서로 다른 출발점에서 다섯 답에 모였다. 첫째, **막기는 스태미나를 먹는다.** 킹덤 컴 1편은 막고 있기만 해도 스태미나가 크게 들고 주도권이 넘어가며, 스태미나가 바닥나면 막아도 체력이 깎인다([KCD wiki](https://kingdomcomedeliverance.wiki.gg/wiki/Combat)). 버민타이드, 다크타이드, 쉬발리 2도 막기가 같은 통을 쓴다. 둘째, **잘 맞춘 막기는 공짜이거나 반격이 된다.** 킹덤 컴의 완벽 막기는 스태미나를 쓰지 않고 반격으로 이어지며, 마스터 스트라이크의 창은 기술이 오를수록 길어진다([KCD wiki](https://kingdomcomedeliverance.wiki.gg/wiki/Combat)). 모드하우는 한 패치에서 쳐내기 창을 **400ms에서 350ms로** 줄이고 반격 입력 창을 **150ms에서 400ms로** 늘렸다([steamdb](https://steamdb.info/patchnotes/4423941), 소). 셋째, **값싼 밀치기나 발차기가 공간을 다스린다**(4장). 넷째, **맞는 범위는 글자 그대로가 아니다.** 다크 메시아는 거리를 끝내 풀지 못해 적의 맞는 범위를 키웠고([Game Developer](https://www.gamedeveloper.com/pc/gdc-arkane-s-colantonio-takes-on-first-person-melee)), 다크 앤 다커는 사거리를 무기 길이가 아니라 동작이 정한다([Dark and Darker wiki](https://darkanddarker.wiki.spellsandguns.com/Weapons)). 다섯째, **손맛은 효과, 소리, 적의 비틀거림을 겹쳐 만든다.** 버민타이드의 리드 디자이너는 진짜 충격이 바로 그 겹침에서 나온다고 했다([PC Gamer](https://www.pcgamer.com/games/action/vermintides-developers-only-realized-they-were-wading-into-a-cursed-subgenre-after-they-started-making-a-first-person-melee-game-i-was-so-scared), 소). 밀리초를 공개하는 곳은 PvP 게임과 프롬 소프트웨어의 커뮤니티 위키뿐이다. Warhorse, Fatshark, Arkane, Techland, Obsidian은 의도만 말하고 숫자를 내지 않았다.

킹덤 컴 2는 어렵다는 1편을 덜어 냈다. 제작 책임자 마르틴 클리마는 1편의 세 버튼 조작이 번거로웠다며 2편을 공격 버튼 하나, 막기 버튼 하나로 줄이고 공격 방향을 **넷**으로 줄였다고 했다. 방향이 적으니 막을 자세도 적고, 공격과 막기 사이가 매끄러워졌다는 것이다([Gameranx](https://gameranx.com/updates/id/508780/article/kingdom-come-deliverance-ii-will-make-combat-far-more-accessible/)). 홍보 담당은 바탕은 지키고 배우는 길을 완만하게 했으며, 칼은 깊이를 원하는 사람의 무기이고 도끼와 메이스는 약한 무기가 아니라고 했다([Press Start](https://press-start.com.au/features/2024/12/05/we-spoke-to-the-kingdom-come-deliverance-2-team-about-the-brutal-combat-and-living-world/)). 무리와 싸우는 법으로 디자인 디렉터 빅토르 보찬은 한 명에게 집중하되 그 사람이 다른 적을 가리도록 움직이고, 둘러싸이지 않는 좁은 곳을 고르라고 했다([PC Gamer via Magzter](https://magzter.com/stories/technology/PC-Gamer-US-Edition/WEAPON-MASTER), 소). 우리의 "누르면 바로 휘두르기와 오른쪽 클릭 막기"는 이 단순화와 같은 쪽에 서 있다.

Fatshark는 다크타이드의 목표를 **네트워크 협동에서도 잘 되는 1인칭 근접**으로 잡았다. 전투 디자이너는 싱글 게임의 슬로 모션 같은 타이밍 속임수를 협동에서는 쓸 수 없으니, 적이 화면에 가득해도 예고가 읽혀야 한다고 적었다. 모든 공격에는 두 일이 따로 있다. 끊기(제어)와 피해다. 무작위도, 먼저 누른 사람이 이기는 일도 없다. 적은 떼(쉬운 재미), 정예(흐름을 끊음), 특수(협동을 강요하는 잡기, 쓰러뜨리기, 낭떠러지), 괴물(팀 전체에 도전하고 떼에서 눈을 돌리게 함)로 나뉘고, 각본 대신 규칙과 흐름을 시험으로 맞춘다([Fatshark Hybrid Combat](https://forums.fatsharkgames.com/t/dev-blog-hybrid-combat/49023)). 2024년의 적 설계 글은 화면에 **200개체**까지 있어도 특수 적은 소리와 그림 신호가 분명하고 행동이 단순해야 한다고 덧붙였다([Fatshark 2024](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)).

물리를 앞세운 게임은 칭찬과 조작 불만을 함께 받았다. 블레이드 앤 소서리의 제작자는 물리 샌드박스를 만들다 근접 무기의 손맛을 거의 우연히 발견했다며 사실적 물리와 자유를 꼽았다. 그러나 초기 PvP 시험에서 **지연이 커서 상대의 공격을 제대로 쳐낼 수 없자** 멀티플레이를 미뤘다([GamesBeat](https://gamesbeat.com/blade-sorcery-interview-one-developer-redefines-physics-for-vr-melee-combat/)). 하프 소드는 2026-01-30 앞서 해보기에서 래그돌과 최적화 때문에 복합적 평가를 받았다([Wikipedia](https://en.wikipedia.org/wiki/Half_Sword), 소). 엑사니마〔요소만〕의 개발사는 진짜 운동량과 충돌을 내세웠지만, 플레이어는 조작을 혹평했다([Steam](https://store.steampowered.com/app/362490); [리뷰](https://indiegameenthusiast.blogspot.ca/2016/05/pc-review-145-exanima.html), 소). 추론: **물리 휘두르기는 플레이어가 휘두르기만 다루고 나머지를 게임이 읽히게 지킬 때 사랑받는다.** 우리 휘두르기(04 §3.0)가 바로 그 자리다. 플레이어는 누르는 순간과 겨눔만 정하고, 준비, 긋기, 끝은 용수철이 하며, 피해는 주사위가 정한다. 모드하우의 칼이 벽과 사람을 뚫지 않아 휘두르기 전에 주변을 봐야 하듯([PC Gamer](https://pcgamer.com/mordhau-tips), 소), 04 §3.0의 손도 벽에서 멈춘다.

만드는 순서의 교훈도 같다. 다크 메시아는 레벨을 거의 다 지은 뒤에 전투를 맞췄고, 디렉터는 그 레벨들이 전투 엔진과 잘 맞지 않았다고 인정했다([Game Developer](https://www.gamedeveloper.com/pc/gdc-arkane-s-colantonio-takes-on-first-person-melee)). 제노 클래시는 많은 공격을 늦게 더하는 바람에 애니메이션을 다시 만들었다([Game Developer](https://www.gamedeveloper.com/audio/postmortem-ace-team-s-i-zeno-clash-i-)). 아바우드의 애니메이터는 1인칭에서 근접을 읽히고 편하게 만드는 일이 훨씬 어렵다며, 비판받은 2023년 예고편을 기준으로 개선을 쟀다([Game Developer](https://gamedeveloper.com/art/what-obsidian-entertainment-learned-making-avowed-a-first-person-fantasy-game)). 컨뎀드를 분석한 디자이너는 휘두르는 적 앞에 가만히 서 있으면 거의 반드시 맞으니 막고 반격하는 법을 배워야 한다고 적었다([Game Developer](https://gamedeveloper.com/design/design-lesson-101---i-condemned-criminal-origins-i-)). 우리에게 옮기면, **악당의 싸움터는 악당의 패턴을 정한 뒤에 짓는다.**

### 게임별 뼈대

| 게임 | 뼈대 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|
| 킹덤 컴 1 [1인칭] | 공격 방향 다섯, 막기는 정면 어디서 오든 된다. 완벽 막기(가운데 초록 방패)는 스태미나 0, 마스터 스트라이크는 기술에 따라 창이 길어진다. 발차기로 맞붙기 | 창 길이는 비공개 | 가 | [KCD wiki](https://kingdomcomedeliverance.wiki.gg/wiki/Combat) |
| 킹덤 컴 2 [1인칭] | 공격 버튼 하나, 막기 버튼 하나, 방향 넷. 무기마다 다른 동작 | 방향 4 | 공 | [Gameranx](https://gameranx.com/updates/id/508780/article/kingdom-come-deliverance-ii-will-make-combat-far-more-accessible/), [Deep Silver](https://www.deepsilver.com/games/kingdom-come-deliverance-ii/news/weapons-and-combat-mechanics-in-kingdom-come-deliverance-2) |
| 모드하우 [겸용] | 준비(속일 수 있음), 내보냄(멈출 수 없음), 회복. 칼끼리 닿으면 둘 다 멈춘다 | 쳐내기 350ms, 반격 입력 400ms, 준비 마지막 50ms 전까지 속임, 속임 스태미나 10. 플레이어가 잰 한 예: 준비 475, 내보냄 475, 연속 700, 회복 700ms | 소 | [steamdb](https://steamdb.info/patchnotes/4423941), [fandom](https://mordhau.fandom.com/wiki/Combat?oldid=3196), [Steam](https://steamcommunity.com/app/629760/discussions/0/1642042464734138940/) |
| 쉬발리 2 [겸용] | 거의 모든 공격을 다른 공격으로 바꿔 속인다. 쳐내기는 한 방향만. 방패 막기는 무기 쳐내기보다 스태미나를 훨씬 덜 쓴다 | 반격 뒤 공격 틈 약 0.5초 | 공, 소 | [chivalry2.com](https://chivalry2.com/2022/03/24/advanced-combat-twitch-stream-recap), [TheGamer](https://www.thegamer.com/chivalry-2-guide-combat/) |
| 버민타이드 2 [1인칭] | 무기마다 막는 각(안쪽과 바깥쪽 비용 배수), 연속 피하기 횟수, 밀치기 각과 반경, 피해와 비틀거림의 쪼개기 예산이 따로 | 방패 안쪽 비용 배수 약 0.2, 무기 약 0.5. 밀치기 공격 0.37~0.38초 | 가, 소 | [Fatshark armory](https://forums.fatsharkgames.com/t/guide-armory-weapon-stats-info/49286), [gamepedia](https://vermintide2.gamepedia.com/Push_Radius) |
| 다크타이드 [1인칭] | 공격마다 제어와 피해. 결정적 판정. 적마다 히트 매스 | 쪼개기 3 = 포크스워커 셋 또는 플레이그 오그린 하나 | 공, 소 | [Fatshark](https://forums.fatsharkgames.com/t/dev-blog-hybrid-combat/49023), [Prima](https://primagames.com/tips/what-is-enemy-hit-mass-in-warhammer-40k-darktide-answered) |
| 다크 앤 다커 [1인칭] | 맞은 부위 배수, 칼날의 어느 곳이 맞았는지 배수, 사거리는 동작이 정한다 | 머리 1.5, 몸 1.0, 팔 0.8, 손 0.7, 다리 0.6, 발 0.5. 칼끝 100%, 중간 90%, 손잡이 쪽 70% | 파 | [Damage](https://darkanddarker.wiki.spellsandguns.com/Damage), [Weapons](https://darkanddarker.wiki.spellsandguns.com/Weapons) |
| 다크 메시아 [1인칭] | WASD 방향마다 다른 공격, 발차기, 적의 맞는 범위를 키움 | 숫자 비공개 | 공 | [Game Developer](https://www.gamedeveloper.com/pc/gdc-arkane-s-colantonio-takes-on-first-person-melee) |
| 스카이림 [겸용] | 강공격과 방패치기. 방패치기는 적의 강공격을 끊는다 | 강공격 스태미나 40 + 무게×2, 방패치기 피해 ×0.5와 비틀거림 ×0.5, 방패치기 35·강한 방패치기 55 스태미나 | 소 | [UESP](https://en.uesp.net/wiki/Skyrim:Power_Attack), [UESP](https://en.m.uesp.net/wiki/Skyrim:Damage) |
| 다잉 라이트 1·2 [1인칭] | 1편은 모든 공격이 스태미나를 쓴다. 2편은 완벽 막기가 오래 비틀거리게 하고 느린 화면을 건다. 2편은 파쿠르의 스태미나를 없앴다 | 비공개 | 가, 소 | [wiki.gg](https://dyinglight.wiki.gg/wiki/Skills_%28Dying_Light_2_Stay_Human%29), [GamesRadar](https://www.gamesradar.com/games/open-world/dying-light-2-has-removed-stamina-use-from-the-games-parkour-and-im-just-wondering-why-this-wasnt-the-case-all-along) |
| 아바우드 [겸용] | 무기마다 히트스톱, 맞은 뒤 베어 나가는 동작, 무기 등급이 낮으면 튕겨 나오는 동작 | 칼 궤적은 원본 동작을 60FPS로 샘플링 | 공 | [Game Developer](https://gamedeveloper.com/art/what-obsidian-entertainment-learned-making-avowed-a-first-person-fantasy-game) |
| 블레이드 앤 소서리 [1인칭, VR] | 물리 샌드박스. 막기, 잡기, 던지기, 찌르기를 한꺼번에 섞는다 | 없음 | 공 | [GamesBeat](https://gamesbeat.com/blade-sorcery-interview-one-developer-redefines-physics-for-vr-melee-combat/) |
| 하프 소드 [1인칭] | 능동 래그돌을 마우스 방향으로 다룬다 | 앞서 해보기 평가 복합적 | 소 | [Wikipedia](https://en.wikipedia.org/wiki/Half_Sword) |
| 컨뎀드 [1인칭] | 싸움의 약 85%가 근접, 막고 반격해야 산다 | 무거운 무기의 첫 일격이 반피에서 죽이기도 한다 | 가 | [Game Developer](https://gamedeveloper.com/design/design-lesson-101---i-condemned-criminal-origins-i-) |

## 2. 예고는 몸과 소리가 한다: 0.9초는 짧지 않지만, 닮은 자세 둘은 동전 던지기다

시야 안에서 1인칭 게임은 공격하는 몸에 기댄다. 뒤로 젖힌 무기, 두 손으로 고쳐 잡기, 포효, 머리 위의 빛이다. 다잉 라이트의 구울(Goon)은 두 손으로 무기를 들어 올리는 자세가 신호이고, 공략은 무기가 바닥을 칠 때까지 물러서라고 한다([Prima](https://primagames.com/eguides/dying-light-eguide/the-bestiary/the-infected), 소). 다크 앤 다커의 동굴 트롤은 1인칭 협동 던전의 가장 좋은 예이자 경고다. 메이스를 두 손으로 잡으면 땅 울리기가 오니 무기를 넣고 3~4m 밖으로 뛰고, 포효하면 높게 또는 낮게 도는 휘두르기가 온다. 그런데 **높은 휘두르기와 낮은 휘두르기가 거의 구별되지 않아** 위키는 피하기보다 방패를 권한다. 답은 방향이다. 왼쪽 90도로 막거나, 낮은 것은 뛰어넘고, 높은 것은 앉아 아래를 본다([Cave Troll](https://darkanddarker.wiki.spellsandguns.com/Cave_Troll)). 유령 왕은 예고를 몸에 단다. 머리에 푸른 불꽃이 튀면 땅울림이 오고 뛰지 않은 사람은 한 번에 죽는다. 몸에 푸른 막이 생기면 한 명을 잡아 빨아들이니 표적이 누구든 곧바로 달아나야 한다. 붉은 무적 막은 약 0.5초에 걸쳐 사라지며 사라지는 동안 맞는다([Ghost King](https://darkanddarker.wiki.spellsandguns.com/Ghost_King)). 킹덤 컴은 사실적인 1인칭 타이밍이 너무 어려워 화면 장치를 덧댔다. 완벽 막기 창이 열리면 가운데 초록 방패가 켜지고, 누가 나를 치면 나침반 아래 칼 두 자루가 교차한다([KCD wiki](https://kingdomcomedeliverance.wiki.gg/wiki/Combat)).

길이에 관한 가장 쓸모 있는 기준은 Vigil Games의 전투 디자이너 마이크 버크헤드가 냈다. **예고는 1~1.5초가 알맞고, 2초를 넘기면 플레이어가 느낌으로 받지 않고 숫자를 센다.** 큰 보스는 더 무겁고 느린 시작이 필요하다. 예고는 하나씩이 아니라 함께 판단해야 한다. 각각 깨끗한 두 예고도 모양이나 소리가 닮으면 섞이고, 주변 시야는 움직임은 잡아도 모양은 잡지 못하기 때문이다([Game Developer](https://www.gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer)). 둠 이터널은 화염구의 준비를 약 두 배 빠르게 줄이면서 꾸밈만 덜고 분명한 신호는 남겼다([Game Developer](https://www.gamedeveloper.com/design/q-a-evolving-the-combat-design-of-id-software-s-i-doom-eternal-i-)). 마로더의 눈이 초록으로 번쩍이는 신호는 반응할 시간이 1초가 안 되고 높은 소리가 함께 난다([PC Gamer](https://www.pcgamer.com/how-to-kill-doom-eternal-marauder-tips-fight), 소). PvP인 모드하우에서 플레이어가 잰 준비는 475ms였다([Steam](https://steamcommunity.com/app/629760/discussions/0/1642042464734138940/), 소). Fatshark는 협동에서는 슬로 모션으로 타이밍을 공정하게 만들 수 없다고 했다([Fatshark](https://forums.fatsharkgames.com/t/dev-blog-hybrid-combat/49023)). 추론: **0.9초는 PvP 준비보다 길고 버크헤드의 기준보다 조금 짧다.** 클라이언트는 호스트의 괴물을 지연만큼 늦게 보므로 0.9초는 바닥으로 두고, 넘어뜨리거나 잡거나 한 번에 죽이는 공격은 1.2~1.5초로 늘리는 편이 맞다. 딥 락의 드레드노트는 사람이 많을수록 포효가 빨라져 예고가 짧아진다([DRG wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought)). 예고 길이를 난이도 손잡이로 쓴 예다.

시야 밖은 소리나 규칙이 맡는다. 버민타이드 2는 **뒤쪽 원뿔 안의 적이 공격을 시작할 때** 휙 하는 소리를 낸다. 커뮤니티 분석에 따르면 원뿔은 65도 시야를 기준으로 잡히고, 연타하는 적은 첫 타에만 소리를 내며, 이미 그 적을 보고 있으면 소리가 나지 않는다. 불만은 다섯 번에 한 번만 난다거나, 지연이 크거나 공격이 빠르면 맞은 뒤에 난다는 것이었다([Fatshark forum](https://forums.fatsharkgames.com/t/inaudible-backstabs/43663), 소). Fatshark는 고쳤다고 답했고([Q&A](https://www.vermintide.com/news/q-amp-a-1), 소), 헤드폰을 쓰면 소리 설정을 스테레오로 바꾸라는 조언이 돌았다([Steam](https://steamcommunity.com/app/552500/discussions/0/1742216483309698923/?ctp=2), 소). 다크타이드의 같은 신호는 조금 나아졌지만 너무 늦게 들리고, 어떤 특수 적은 덮칠 때까지 아무 소리도 없다는 불만을 들었다([Fatshark forum](https://forums.fatsharkgames.com/t/could-we-talk-about-unreliable-audio-ques-in-darktide/76673), 소). 쉬발리 2는 규칙으로 앞에 둔다. 쳐내기는 바라보는 방향만 되니 두 적 사이에 끼면 크게 불리하고, 대시로 두 적을 모두 앞에 두는 것이 답이다([chivalry2.com](https://chivalry2.com/2022/03/24/advanced-combat-twitch-stream-recap)). 아바우드 개발진은 1인칭이라도 주변을 다 알게 해야 하고 등을 찔리게 두지 않는다며 적이 몰려들지 못하게 막았다([GamesRadar](https://www.gamesradar.com/games/rpg/despite-its-first-person-combat-avowed-doesnt-want-you-to-get-stabbed-in-the-back-you-have-to-make-sure-youre-giving-players-full-awareness-of-the-area-around-them), 소). 컨뎀드는 좁은 시야 때문에 적이 안 보이게 다가오고, 숨소리가 들릴 만큼 가깝다는 것을 읽기의 일부로 썼다([Game Developer](https://gamedeveloper.com/design/design-lesson-101---i-condemned-criminal-origins-i-)). 마이크 스타우트는 예고의 통로를 동작, 효과음, 목소리, 시각 효과, 진동으로 나눴다([Game Developer](https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing)). 세키로〔요소만〕는 막을 수 없는 공격에 붉은 위험 글자를 띄운다([Fextralife](https://sekiroshadowsdietwice.wiki.fextralife.com/Deflection)). 엘든 링〔요소만〕 플레이어들은 거대 보스 앞에서 근접 캐릭터가 발목만 베며 보이지 않는 공격을 피해야 한다고 불평했고, 다른 이들은 과장된 동작과 경고음을 해법으로 꼽았다([GameFAQs](https://gamefaqs.gamespot.com/boards/323053-elden-ring/79951509), 소).

우리 바탕은 이미 이 문법이다. 04 §3.9는 모든 몬스터와 사람 NPC의 공격을 준비, 때리는 순간, 회복의 세 박자로 짜고, 준비를 적어도 0.5초로 크게 보이게 하며, 모양마다 짧은 준비 소리와 휘두르는 소리를 둔다. 몸을 붉게 칠하던 표시는 없앴다. 막기는 정면 90도뿐이다(04 §4). 쉬발리 2와 같은 규칙이라, 뒤에서 오는 공격을 알리는 일이 더 중요하다. 악당에게 더할 것은 넷이다. 예고 자세가 머리와 윗몸 높이에서 서로 달라야 하고, 준비 소리가 공격 등급마다 달라야 하며, 머리와 몸이 누구를 보는지로 표적이 보여야 하고, 뒤쪽 원뿔에서 시작한 공격은 소리로 알려야 한다.

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| 예고 자세는 머리와 윗몸 높이에서 서로 다르게 | 동굴 트롤(실패한 예), 유령 왕(머리의 불꽃) | 악당의 공격마다 정면 1인칭 화면의 실루엣을 나란히 놓고 비교한다 |
| 근접 예고 1~1.5초, 2초를 넘기지 않음, 큰 것은 무겁고 느리게 | 버크헤드 | 보통 공격 0.9초를 바닥으로, 넘어뜨림과 잡기와 한 방은 1.2~1.5초 |
| 예고는 하나씩이 아니라 함께 판단 | 버크헤드 | 한 악당의 예고 전부를 한 화면에 놓고 본다 |
| 예고 시작에 소리, 등급마다 다른 소리 | 마로더, 스타우트 | 04 §3.9의 준비 소리를 공격 등급(막힘, 뚫음, 못 막음, 잡기)으로 나눈다 |
| 뒤쪽 원뿔에서 시작한 공격에 소리, 이미 보고 있으면 생략 | 버민타이드 | 호스트가 예고 시작에 보내고 클라이언트는 곧바로 낸다. 목소리 대화 위로 들려야 한다 |
| 앞만 막는 규칙과 그것을 푸는 움직임 | 쉬발리 2 | 막기 90도는 그대로 두고, 옆걸음으로 둘을 앞에 둘 수 있게 한다 |
| 몰려들지 못하게 | 아바우드 | 악당 무리가 한 사람을 동시에 치는 수를 묶는다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 같은 준비 자세에서 갈리는 두 공격 | 동굴 트롤의 높고 낮은 휘두르기 | 자세부터 다르게. 높이가 다르면 손 위치도 다르게 |
| 화면 장치로 메우기 | 킹덤 컴의 초록 방패와 교차한 칼 | 우리는 글자와 숫자를 읽지 않는다. 자세와 소리가 그 일을 한다 |
| 소리 없이 덮치는 적 | 다크타이드의 일부 특수 적 | 모든 공격에 준비 소리 |
| 맞은 뒤에 나는 경고 | 버민타이드(지연이 클 때) | 경고는 예고 시작에 보낸다 |

## 3. 큰 적은 화면이 아니라 내 몸으로 크다: 카메라, 질량, 튕김, 그리고 내려와야 하는 머리

1인칭에서 큰 적의 크기는 내 화면과 내 몸에 일어나는 일로 전해진다. 버민타이드 2의 디자이너 마츠 안데르손은 맞을 때 플레이어가 그것을 느끼기를 바랐다. **큰 적에게 맞으면 카메라가 아래로 처박히고 화면이 붉어지며 귀가 울린다.** 실제로 맞은 것처럼 느껴서 방금 것이 나쁜 생각이었다고 배우게 하려는 것이다. 미니보스는 판의 중심이자 큰일 났다고 외치는 순간이고, 처음 만나면 팀 전체를 부수는 거대함으로 느껴져야 한다. 그는 촉수로 사람을 후려치는 약 4.5m(15피트)짜리 카오스 괴물을 예로 들었고, 둘이 보스를 맡고 나머지가 떼를 막는 나눔을 그렸다. 적의 종류는 1편의 12종에서 약 28종으로 늘었지만, 적 하나를 지나치게 꾸미지 말라고 경고했다([PCGamesN](https://www.pcgamesn.com/warhammer-vermintide-2/vermintide-2-enemy-guide)). 1편의 랫 오거는 사람을 공중으로 몇 미터 뒤로 던진다([Vermintide wiki](https://vermintide.fandom.com/wiki/Rat_Ogre?oldid=9675), 소). 추론: **큰 공격은 피해만이 아니라 자리를 옮긴다.** 옮겨진 자리가 낭떠러지나 불이면 친구들이 두고두고 할 이야기가 된다. 우리 04 §3.5.1에는 이미 맞을 때 카메라가 꺾이는 각(6도), 붉은 가장자리, 먹먹함, 귀울림 값이 있고, 04 §3.12의 발차기는 차인 몸을 래그돌로 날린다.

큰 몸은 다른 규칙을 따른다. 다크타이드의 히트 매스는 맞은 적이 휘두르기를 멈추게 하는지, 다음 적으로 베어 나가게 하는지만 정한다. 쪼개기 3인 무기는 포크스워커 셋을 한 번에 베지만 플레이그 오그린에서는 하나에서 멈춘다([Prima](https://primagames.com/tips/what-is-enemy-hit-mass-in-warhammer-40k-darktide-answered), 소; [devtrackers](https://devtrackers.gg/darktide/p/dae84590-crucis-mk-ii-thunder-hammer-cannot-cleave), 소). 아바우드는 무기가 적의 방어 등급보다 낮으면 베어 나가지 못하고 **튕겨 나오는 동작**을 따로 두었다. 이 무기로 이것을 벨 수 있는지를 맞는 순간 자체가 보여 준다([Game Developer](https://gamedeveloper.com/art/what-obsidian-entertainment-learned-making-avowed-a-first-person-fantasy-game)). 버민타이드의 빌 트롤은 되살아나는 동안 비틀거리지 않고([Vermintide 2 wiki](https://vermintide2.fandom.com/wiki/File:Chaos_Monster_Troll.jpg), 소), 다크타이드의 너글의 짐승은 오그린의 삽 주먹에 다른 괴물처럼 비틀거리지 않는다는 보고가 있다([Steam](https://steamcommunity.com/app/1361210/discussions/0/5943120984228685292), 소). 엘든 링〔요소만〕의 큰 보스는 대부분의 공격에서 강인도 피해를 20~40%만 받고 머리에서는 80%를 받는다. 고룡은 기본 120이지만 실제로는 600, 리치드래곤 포르티삭스는 140이지만 350이다. 용광로 골렘은 강인도가 아니라 받은 피해의 합으로 무너진다([Eldenpedia](https://eldenring.wiki.gg/wiki/Stance)). 몬스터 헌터〔요소만〕는 부위마다 움찔과 파괴의 문턱을 따로 두고, 육질 45 이상을 약점으로 친다([Kiranico](https://mhworld.kiranico.com/pl/guide/understanding-monster), 소).

사거리와 맞는 범위는 어디서도 글자 그대로 두지 않았다. 다크 메시아의 디렉터 라파엘 콜란토니오는 가까이서 움직이는 표적 겨누기, 강한 피해 반응, 거리 판단을 1인칭 근접의 세 문제로 꼽았고, **거리는 끝내 풀지 못했다.** 대신 물리적으로 빗나간 찌르기도 충분히 가까우면 맞은 것으로 치도록 적의 맞는 범위를 키웠다. 3인칭에서는 일그러져 보이는 과장된 발차기가 1인칭에서는 자연스럽고 화면 한가운데 꽂혀 정확히 겨눌 수 있었다. 몸 전체 모델을 쓰니 공격이 시야 아래에서 일어나, 몸을 셋(팔, 다리와 가슴, 머리)으로 나눠 카메라 각도에 따라 따로 움직였고, 나중에 시야각을 넓히느라 모든 동작을 다시 만들었다([Game Developer](https://www.gamedeveloper.com/pc/gdc-arkane-s-colantonio-takes-on-first-person-melee)). 다크 앤 다커는 쥐는 법과 동작이 사거리를 정해 짧은 무기가 더 멀리 닿기도 하고, 칼날의 자리마다 피해가 다르며, 막는 동안 이동 속도 ×0.65, 베는 순간 ×0.70처럼 싸우며 움직이는 값을 공개했다([Weapons](https://darkanddarker.wiki.spellsandguns.com/Weapons)). 동굴 트롤은 체력 2,975~4,500에 초당 2씩 되살아나고, **맞을 때마다 4초 동안 35% 느려져** 한 대를 맞으면 도망칠 속도까지 잃는다([Cave Troll](https://darkanddarker.wiki.spellsandguns.com/Cave_Troll)). 다잉 라이트는 드롭킥의 점프를 고쳐 내 다리가 적을 가리지 않고 맞은 뒤에도 적이 화면에 남게 했다([80.lv](https://80.lv/articles/developing-dying-light-s-iconic-dropkick-move)). 추론: 물리 휘두르기는 다크 메시아처럼 맞는 범위를 대놓고 속이면 칼이 허공을 베고도 맞아 어색하다. 너그러움은 다른 데서 와야 한다. 괴물의 맞는 껍데기를 메시보다 조금 크게, 칼의 판정 두께를 넉넉하게, 스친 접촉도 판정 속도만 넘으면 받는 쪽이다. 04 §3.0은 이미 판정 속도(칼끝 2.5m/s, 날 3.5m/s)만 넘으면 받고, 호스트는 팔 길이와 무기 길이에 0.75m 여유를 더해 확인한다.

머리는 따로 풀어야 한다. 버민타이드, 다크타이드, 엘든 링의 용, 다크 메시아의 키클롭스 모두 머리가 약점이다. 추론: 3m 넘는 괴물과 물리로 싸우면 칼은 대부분 다리와 아랫몸에 닿는다. 우리 손은 어깨 앞 팔 길이의 반구 안에서 움직이고 무기는 0.45~1.1m다(04 §3.0). **머리가 2.5m 위에 있으면 칼이 닿지 않는다.** 다크 메시아의 키클롭스는 정면으로 싸우기엔 너무 세서, 차양 밑으로 꾀고, 발리스타로 기절시키고, 매달린 통나무로 넘어뜨린 뒤 눈에 칼을 꽂는다. 기절이 약점을 플레이어 높이로 내려 준다([GamesRadar](https://www.gamesradar.com/see-the-dark-messiah), 소; [Might and Magic wiki](https://mightandmagic.fandom.com/wiki/Dark_Messiah_of_Might_and_Magic), 소). 길은 셋이다. 무너지거나 무릎 꿇는 틈에 머리를 칼 높이로 내리기, 올라설 자리(탁자, 계단), 조준점에 맞는 던지기(04 §2.0.1)다. 반대로 땅을 타고 오는 공격은 1인칭에서 잘 읽힌다. 유령 왕의 땅울림은 뛰어서 피하고, 엘든 링〔요소만〕의 점프는 몸통과 다리에만 무적 25프레임을 준다([Eldenpedia](https://eldenring.wiki.gg/wiki/Invincibility_Frames)). 오는 것이 눈에 보이기 때문이다.

히트스톱은 이제 기본이다. 아바우드의 전투 디자이너 맥스 마첸바허는 동작을 보고 멈춤을 얼마나 둘지 정하며 무기마다 다르게 맞췄고, 격투 게임에서는 어디에나 있는 장치라고 했다. 멈춤은 효과 팀이 효과를 넣을 자리도 주었다([PC Gamer](https://pcgamer.com/games/rpg/if-youve-been-worried-about-avowed-not-looking-punchy-enough-obsidians-combat-designer-has-a-hitstop-animation-superpower-that-might-reassure-you), 소; [Game Developer](https://gamedeveloper.com/art/what-obsidian-entertainment-learned-making-avowed-a-first-person-fantasy-game)). 멈춘 뒤 칼은 튕겨 나가며 베어 지나가는 동작으로 갈라져, 허공을 벤 것과 다르게 보인다. 모드하우는 동료를 쳐도 히트스톱이 걸렸고, 실험 패치에서 그것을 끈 적이 있다([steamdb](https://steamdb.info/patchnotes/7316999), 소). **1인칭 스튜디오 가운데 멈춤 길이를 공개한 곳은 없다.** 우리 값은 0.08초에 그 한 대의 무게(피해 ÷ 표적의 최대 체력) × 0.10초를 더하고, 치명타면 0.06초를 더하며, 0.16초를 넘지 않는다(`combat.hit_feel`, `game/rules/hit_feel.gd`. 옛 고정값 0.05초와 0.09초는 피해를 모를 때만 쓴다). 화면 꺾임과 흔들림도 같은 무게를 쓴다. 추론: **체력 1,100~5,800의 악당 앞에서는 이 무게가 늘 0.01 안팎이라, 어떤 무기로 쳐도 손맛이 바닥값(약 0.08초)에 머문다.** 좋은 무기를 들어도 악당을 칠 때의 손맛은 그대로라는 뜻이다. 몬스터 데이터에 손맛 계산용 체력을 따로 두면(기본은 최대 체력, 악당은 사람 체력쯤) 큰 몸에서도 무거운 무기가 무겁게 느껴진다. 추론: 물리 휘두르기에는 다크타이드의 히트 매스가 가장 잘 맞는다. 큰 몸에 박혀 멈추는 칼이 곧 무게의 신호이자 쪼개기의 한계이고, 넷이 한 괴물을 나눠 칠 때 누가 어디를 치는지를 중요하게 만든다.

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| 큰 공격은 카메라와 몸을 친다 | 버민타이드 | 04 §3.5.1의 꺾임, 붉은 가장자리, 귀울림을 맞힌 쪽의 크기에 따라 키운다 |
| 큰 공격은 사람을 옮긴다 | 랫 오거 | 맞은 사람을 래그돌로 던진다. 던진 자리가 위험이면 이야기가 된다 |
| 칼이 큰 몸에서 멈춘다 | 다크타이드 히트 매스 | 지금의 맞으면 멈춤(`st.stop`)이 그것이다. 좋은 무기는 지나간다(8장의 성장 표시) |
| 못 베는 것은 튕겨 나온다 | 아바우드 | 04 §3.4의 튕김(챙 소리와 불꽃)이 같은 일을 한다 |
| 버티는 때를 정해 둔다 | 빌 트롤, 용광로 골렘〔요소만〕 | 악당이 비틀거리지 않는 때는 자세로 보인다 |
| 머리가 약점이면 내려오게 한다 | 키클롭스, 엘든 링의 용〔요소만〕 | 큰 틈에서 약점이 칼 닿는 높이(약 2m 아래)로 온다 |
| 맞는 껍데기는 메시보다 조금 크게 | 다크 메시아 | 대놓고 속이지 않고 껍데기와 판정 두께로 너그럽게 |
| 히트스톱은 무기마다 | 아바우드 | 지금은 한 대의 무게로 0.08~0.16초. 악당 앞에서는 무게가 0에 가까우니 손맛 계산용 체력을 따로 둔다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 멀리서도 맞는 판정 | 다크 메시아의 확대 판정 | 물리 칼이 허공에서 맞으면 어색하다. 껍데기만 조금 키운다 |
| 발목만 베는 싸움 | 엘든 링〔요소만〕의 불만 | 약점이 내려오는 때를 만든다 |
| 큰 몸을 그냥 지나가는 칼 | (추론) | 무게가 사라진다. 큰 몸에서는 멈춘다 |

## 4. 발차기는 모두가 사랑했고 모두가 묶었다. 기억에 남은 것은 발이 아니라 가시였다

다잉 라이트의 드롭킥은 개발진이 그 내력을 직접 풀었다. 게임플레이 디렉터 바르토시 쿨론, 아트 디렉터 다비드 루브리카, 프랜차이즈 디렉터 티몬 스멕탈라에 따르면 영화 '13구역'과 철권의 킹에서 왔고, 애니메이션 도구에서 본 첫 판은 그냥 영상 같아서 동작, 물리, 카메라를 다시 맞췄다. 점프는 내 다리가 적을 가리지 않고 맞은 뒤에도 적이 보이게 고쳤고, 발목이 아니라 가슴으로 떨어지도록 중력을 늦췄다. 쿨론은 균형보다 움직임의 효율과 만족을 더 신경 썼다. 1편이 나온 뒤 플레이어가 너무 많이 써서 **높은 난이도에 재사용 시간을 넣었고**, 루브리카는 분명히 너무 셌다고 인정했다. 2편에서는 거의 뺄 뻔했지만 없으니 게임이 텅 빈 것 같았다. 2편의 AI는 되풀이하는 동작을 배워 막는다. 적을 가시에, 지붕 밖으로, 불 속으로 차 넣는 것이 잊지 못할 순간을 만든다. 2023년 2월까지 플레이어 528,087명이 2편에서 드롭킥을 **69,970,367번** 썼고, 이는 뛰어넘어 차기의 7배, 테이크다운의 3.5배였다([80.lv](https://80.lv/articles/developing-dying-light-s-iconic-dropkick-move)).

다크 메시아는 차기, 주먹, 점프, 베기가 전부인 게임이라는 평을 들었다. 낭떠러지 근처의 얼어붙은 바닥, 불, 가시가 발차기를 부르고, 상자와 시체를 던질 수 있으며, 무엇 하나 가볍게 움직이지 않는다. 비판은 뻣뻣한 이동, 느린 뒷걸음, 가파른 난이도였다([Game Developer](https://www.gamedeveloper.com/pc/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 가장 효과적인 죽이기는 적을 낭떠러지나 불 속으로 차 넣는 것이었다([PC Gamer](https://pcgamer.com/arkanes-dark-messiah-is-still-the-best-rpg-for-killing-things-with-your-foot), 소). 발차기는 스태미나를 쓰고, 스태미나 기술을 올리면 지치기 전에 몇 번 더 찰 수 있다([GameSpot](https://gamespot.com/articles/dark-messiah-of-might-and-magic-exclusive-single-player-hands-on/1100-6155894/), 소). Arkane은 나중에 발차기를 좋아했지만 디스아너드에는 같은 일을 하는 다른 장치가 있어 필요 없었다고 했고, 데스루프에서 래그돌이 이끄는 발차기 자세로 되살렸다([80.lv](https://80.lv/articles/how-deathloop-s-kick-mechanic-came-to-be/), 소).

PvP 게임은 발차기를 숫자로 묶었다. 모드하우의 옛 위키 판은 빗나가면 스태미나 10을 잃고, 맞히면 10을 돌려받고, 상대에게서 10을 빼앗는다고 적었고, 나중 패치가 빼앗기를 없앴다. 발차기는 아주 빠르고 짧은 방어용 끊기이고, 맞히면 상대가 굳어 다음 공격이 공짜이며, 쳐내기나 받아치기나 발차기를 해낸 쪽이 주도권을 잡는다([fandom](https://mordhau.fandom.com/wiki/Combat?oldid=3196), 소; [steamdb](https://steamdb.info/patchnotes/4558861), 소). 쉬발리 2의 발차기는 밀고 피해도 주지만 **공격을 끊지 못하고 쳐내기도 깨지 못한다.** 발차기는 발차기로 막는다([chivalry2.com](https://chivalry2.com/2022/03/24/advanced-combat-twitch-stream-recap)). 버민타이드 2의 밀치기는 기본 스태미나 2(방패 칸 하나)를 쓰고, 앞쪽 180도에 약한 비틀거림, 100도에 강한 비틀거림을 건다. 방패 밀치기는 적의 비틀거림 저항을 무시하지만 스태미나 회복을 0.75초 늦춘다([gamepedia](https://vermintide2.gamepedia.com/Push_Radius), 소). 스카이림의 방패치기는 스태미나 35, 강한 방패치기는 55를 쓰고 적의 강공격을 끊는다([UESP](https://en.m.uesp.net/wiki/Skyrim:Damage), 소; [UESP](https://en.UESP.net/wiki/Skyrim:Block), 소). 킹덤 컴은 적 가까이서 차기를 누르면 무기를 맞물리는 맞붙기가 되고, 힘과 전투 기술의 차이가 승패를 정한다([KCD wiki](https://kingdomcomedeliverance.wiki.gg/wiki/Combat)).

본보기 넷(다크 메시아, 다잉 라이트, 모드하우, 버민타이드)에서 발차기나 밀치기는 플레이어가 가장 좋아하는 도구였고, **모두 플레이어가 기대기 시작하자 묶였다.** 스태미나(다크 메시아, 모드하우, 버민타이드), 높은 난이도의 재사용 시간(다잉 라이트 1), 공격을 끊지 못함(쉬발리 2), 되풀이를 배우는 AI(다잉 라이트 2)다. 그리고 기억에 남는 것은 발의 피해가 아니라 **차 넣은 곳**이다(Arkane과 Techland의 말). 우리 발차기(04 §3.12)는 이미 이 교훈 위에 있다. 피해가 없고, 1초에 한 번이며, 앞 40도 1.6m 안의 하나를 1.5m × (내 무게 ÷ 상대 무게)만큼 밀고(달리면 두 배, 5m까지), 1m 넘게 밀리면 넘어진다. 일어난 뒤 2초 동안 다시 차이지 않아 구석에 가둬 계속 차는 일을 막는다. 몬스터가 벽이나 가구에 부딪히면 1d6 피해를 받으니 피해는 발이 아니라 벽이 준다. 동료에게도 그대로 걸린다. 그런데 **상대가 나보다 다섯 배 넘게 무거우면 내가 뒤로 넘어진다.** 맨몸의 사람이 165lb이니 825lb가 넘는 악당(트롤, 거인, 900lb인 소장)에게 발차기는 도구가 아니라 웃음거리다. 그래서 악당전에서 발차기의 일을 따로 정해야 한다. 잡힌 친구 빼내기, 친구를 휩쓸기 밖으로 차내기, 졸개 밀기, 그리고 데이터에 '기우뚱'이 붙은 예고에서만 악당 넘어뜨리기(틈을 여는 길, 7장)다. 스타우트는 보스가 공격하지 못하는 상태에 갇히지 않게 방어 수단을 주라고 했다([Game Developer](https://www.gamedeveloper.com/design/boss-battle-design-and-structure)). 넷이 번갈아 차서 악당을 묶을 수 있으면 안 된다.

| 게임 | 밀치기와 발차기 | 묶는 법 | 확실도 | 출처 |
|---|---|---|---|---|
| 다잉 라이트 1 [1인칭] | 드롭킥. 가장 많이 쓴 동작 | 높은 난이도에 재사용 시간 | 공 | [80.lv](https://80.lv/articles/developing-dying-light-s-iconic-dropkick-move) |
| 다잉 라이트 2 [1인칭] | 드롭킥 유지("없으니 텅 빈 것 같았다") | 되풀이하는 동작을 배우는 AI | 공 | [80.lv](https://80.lv/articles/developing-dying-light-s-iconic-dropkick-move) |
| 다크 메시아 [1인칭] | 함정과 낭떠러지로 차 넣기 | 스태미나 | 가, 소 | [Game Developer](https://www.gamedeveloper.com/pc/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-), [GameSpot](https://gamespot.com/articles/dark-messiah-of-might-and-magic-exclusive-single-player-hands-on/1100-6155894/) |
| 모드하우 [겸용] | 빠른 방어용 끊기. 맞히면 주도권 | 스태미나 10(옛 판), 빼앗기는 패치로 제거 | 소 | [fandom](https://mordhau.fandom.com/wiki/Combat?oldid=3196), [steamdb](https://steamdb.info/patchnotes/4558861) |
| 쉬발리 2 [겸용] | 밀고 피해를 준다 | 공격과 쳐내기를 끊지 못함. 발차기로 막힘 | 공 | [chivalry2.com](https://chivalry2.com/2022/03/24/advanced-combat-twitch-stream-recap) |
| 버민타이드 2 [1인칭] | 밀치기. 180도 약하게, 100도 강하게 | 스태미나 2. 방패 밀치기는 회복을 0.75초 늦춤 | 소 | [gamepedia](https://vermintide2.gamepedia.com/Push_Radius) |
| 스카이림 [겸용] | 방패치기가 강공격을 끊음 | 스태미나 35와 55 | 소 | [UESP](https://en.m.uesp.net/wiki/Skyrim:Damage) |
| 킹덤 컴 [1인칭] | 맞붙기 | 힘과 기술의 차이 | 가 | [KCD wiki](https://kingdomcomedeliverance.wiki.gg/wiki/Combat) |
| 우리 (04 §3.12) | 피해 없이 밀기. 벽과 가구가 1d6 | 재사용 1초, 일어난 뒤 2초 면역, 다섯 배 무게면 내가 넘어짐 | — | 04 §3.12 |

## 5. 넷이 한 적에 붙을 때: 아군 사격은 자리 세금이고, 한 사람을 노리면 셋에게 틈이 열린다

협동 근접 게임은 아군 사격을 셋으로 나눴다. 버민타이드 2는 근접을 동료에게 무해하게 두고, 원거리 아군 사격을 챔피언 난이도부터만 켠다([Vermintide 2 wiki](https://vermintide2.fandom.com/wiki/File:Emblem_5_Cataclysm.png), 소). 출시 한 달 뒤 패치 1.0.5는 배수를 챔피언에서 0.25에서 **0.1**로, 레전드에서 0.5에서 **0.25**로 줄였다([Bleeding Cool](https://bleedingcool.com/games/warhammer-vermintide-ii-patch-difficulty)). 리드 디자이너 빅토르 망누손은 레전드에서 원거리 무기만 쓰게 되어 가고 있었다며 근접과 원거리가 반반이어야 한다고 했다([PCGamesN](https://www.pcgamesn.com/warhammer-vermintide-2/vermintide-2-post-release-difficulty-support-dlc)). Fatshark의 다음 게임 다크타이드는 아군 사격을 사실상 없앴다. 2024년의 버그 신고는 원거리 아군 사격이 피해 0이고 동료의 근접 휘두르기 옆에 서도 아무 일이 없다고 적었다([Fatshark forum](https://forums.fatsharkgames.com/t/ogryns-feel-no-pain-keystone-stacks-depleted-by-ranged-friendly-fire/94282), 소). 반대로 모드하우는 아군 사격을 켜 두고 준 피해를 보이게 했으며, 서버가 벌칙만 끄는 값을 둔다. 동료를 친 휘두르기에도 히트스톱이 걸렸고, 칼은 동료를 뚫지 않으며, 휘두르는 도중 마우스를 틀어 동료를 피해 휘게 할 수 있다([steamdb](https://steamdb.info/patchnotes/7316999), 소; [allpatchnotes](https://allpatchnotes.com/g/mordhau/mordhau-16-patch-enhancements-and-hotfixes), 소; [fandom](https://mordhau.fandom.com/wiki/Accels), 소). 쉬발리 2는 팀 피해가 크지 않지만 동료를 쓰러뜨리고 죽일 수 있고, **외로운 기사 하나에 넷이 달려드는 것은 대개 나쁜 수**라고 공략이 말한다([ScreenRant](https://screenrant.com/chivalry-2-combat-survival-guide-tips-tricks-strategies/)). 다크 앤 다커는 파티끼리 근접, 화살, 주문이 모두 맞는다. 지키는 쪽은 자리를 보고 주변을 살피게 만들고 혼자 하는 사람에게 몇 안 되는 균형추라고 했고, 반대쪽은 동료를 죽이고 털어 가는 괴롭힘을 들어 PvE에서 50%로 줄이자고 했다([Steam](https://steamcommunity.com/app/2016590/discussions/0/3757726983067786474/), 소). 친구 게임의 본보기인 리썰 컴퍼니의 삽도 동료를 다치게 하고, 괴롭힘 때문에 아군 사격을 끄는 모드가 돈다([Prima](https://primagames.com/tips/does-lethal-company-have-friendly-fire), 소; [GameSkinny](https://www.gameskinny.com/tips/lethal-company-mods-to-disable-friendly-fire-griefing/), 소).

추론: 근접 아군 사격을 싸고 무해하게 동시에 만든 게임은 없다. 켜 둔 게임(다크 앤 다커, 모드하우, 쉬발리 2)은 칼이 몸에 걸리게 하거나, 한 표적에 몰리는 것을 나쁜 수로 받아들였다. **반쯤 아픈 배수와 동료에게 걸려 멈추는 칼**이 웃음과 탓하기를 남기면서 판을 끝내지 않는 자리다. 모두 아프면 괴롭힘이 따라온다. 우리 규칙(04 §10)은 로비에서 100%, 50%, 0%를 고르고 기본이 50%이며, 무기 기술 효과는 동료에게 걸리지 않고 발차기는 걸린다. 칼은 처음 닿은 몸에서 판정하니(04 §3.0) 동료가 앞에 서면 그 동료가 칼을 막는다. 모드하우와 같은 자리 세금이다. 악당전의 틈은 넷이 악당 한 몸에 몰리는 때다. **아군 사격이 가장 크게 일하는 곳이 바로 거기다.**

한 괴물에 넷이 붙는 문제는 표적 규칙과 잡기로 다스렸다. 버민타이드는 둘이 괴물을, 나머지가 떼를 맡게 의도했다([PCGamesN](https://www.pcgamesn.com/warhammer-vermintide-2/vermintide-2-enemy-guide)). 커뮤니티 정리에 따르면 괴물의 어그로는 준 피해 1에 약 1씩 쌓이고, 거리가 더하며, 특수 적에게 잡히거나 사다리에 있으면 줄고, 랫 오거와 스톰핀드와 트롤은 전에 어그로를 가졌던 사람을 절반으로 친다. 그래서 동료가 괴물을 비틀거리게 한 뒤에는 어그로를 되찾기 어렵고, 폭탄과 넘어뜨리기는 도발처럼 작용한다([Reddit](https://lr.eu.psf.lt/r/Vermintide/comments/18cao7p/how_on_earth_boss_aggro_works_in_this_game), 소). 아이언브레이커의 외침은 괴물도 도발하니 외친 사람이 괴물의 공격을 막아야 한다([TheGamer](https://www.thegamer.com/warhammer-vermintide-2-bardin-ironbreaker-build-guide/), 소). 다크타이드의 플레이그 오그린은 표적을 바꾸는 것이 가장 위험해서, 공략은 노려지는 사람이 막고 피하는 동안 나머지가 치고, 괴물이 돌아서면 역할을 바꾸라고 한다([Games Lantern](https://darktide.gameslantern.com/enemies/plague-ogryn), 소). 다크 앤 다커 위키는 데이터에서 읽은 AI를 적었다. 동굴 트롤은 느려진 사람을 좋아하고, 350 안이면 무거운 휘두르기, 밖이면 달려와 휘두르며, **75% 확률로 어그로가 가장 큰 사람이나 가장 가까운 사람으로 표적을 바꾼다.** 350 밖에서는 30% 확률로 포효하고, 가까이서 보통 공격을 할 때마다 숨은 단계 값이 250~300씩 올라 1,000을 넘으면 땅 울리기를 한다([Cave Troll](https://darkanddarker.wiki.spellsandguns.com/Cave_Troll)). 유령 왕은 75% 확률로 어그로가 가장 큰 사람을 치고 3초마다 다음 행동을 고른다([Ghost King](https://darkanddarker.wiki.spellsandguns.com/Ghost_King)). 버민타이드의 카오스 스폰은 한 명을 잡아 먹으며 회복하고, 동료가 몰아치거나 폭탄을 던져야 풀린다([Gamersky](https://www.gamersky.com/handbook/201804/1032678.shtml), 소). 데스티니의 레이드 디자이너 개빈 이르비는 플레이어가 책임을 되도록 적은 사람에게 몰기 때문에 설계가 나눔을 강요해야 한다고 했고([Game Informer](https://gameinformer.com/b/features/archive/2016/08/22/raiders-of-the-lost-art-destinys-developers-explains-their-raid-development-process.aspx)), 루크 스미스는 모든 플레이어가 모든 일을 할 수 있어야 한다고 했다([Kotaku](https://kotaku.com/q-a-the-lead-designer-of-destinys-vault-of-glass-1647227058)).

여기서 디자이너의 규칙에 중요한 결론이 하나 나온다. 추론: **괴물이 한 사람을 칠 때 나머지 셋에게는 틈이 이미 열려 있다.** 다크타이드의 역할 바꾸기가 그 증거다. 그래서 협동에서 "모든 패턴 끝의 틈"은 노려진 사람과 혼자 하는 사람에게 가장 중요하다. 파티 전체로 보면 한 사람을 노리는 패턴은 모두 셋을 위한 틈이고, 휩쓸기, 내려찍기, 돌진처럼 넷 모두를 위협하는 패턴이 섞여야 틈이 틈으로 남는다. 이 몫이 21 §7.1의 0.6을 바꾼다(13장의 셈).

쪼개기는 휘두르기마다 예산이다. 버민타이드 2는 피해 쪼개기와 비틀거림 쪼개기를 따로 두고, 맞은 적의 질량만큼 예산을 쓰며, 다 쓰면 휘두르기가 멈춘다([gameplay.tips](https://gameplay.tips/guides/4825-warhammer-vermintide-2.html), 소). 다크타이드는 패치 1.2(2023년 10월)에서 가득 모은 강공격에 무한 쪼개기를 주었다([Reddit](https://reddit.fabiomanganiello.com/r/DarkTide/comments/1egrbpx/all_weapon_blessings_and_their_mechanics_explained/lfv0bws/?context=3), 소). 모드하우는 몸이 칼을 실제로 막아서 무리를 베는 것이 길 위의 몸으로 제한된다([PC Gamer](https://pcgamer.com/mordhau-tips), 소). 역할은 다크타이드처럼 일부러 한쪽으로 치우친 무기에서 생긴다. 떼를 잘 베는 산탄총은 갑옷에 약해 동료가 지켜 줘야 하고, 한 임무 안에서 역할이 바뀌어 저마다 조명을 받는다. 강인함은 팀 곁에 있을 때 차오른다([Fatshark](https://forums.fatsharkgames.com/t/dev-blog-hybrid-combat/49023)). 방패는 어디서나 버티는 도구다. 버민타이드에서 방패의 안쪽 막기 비용은 약 0.2로 무기(약 0.5)보다 싸고([gamepedia](https://vermintide2.gamepedia.com/Push_Radius), 소), 다크타이드에서 오그린 방패는 불워크의 방패치기에 막기가 깨지지 않는 몇 안 되는 방어이며([Fatshark forum](https://forums.fatsharkgames.com/t/preliminary-block-efficacy-data-on-darktide-melee-weapons-against-non-monstrosities/82749)), 쉬발리 2에서 방패 막기는 무기 쳐내기보다 스태미나를 훨씬 덜 쓰고 등에 메도 화살을 막는다([chivalry2.com](https://chivalry2.com/2022/03/24/advanced-combat-twitch-stream-recap)). 같은 커뮤니티 시험에서 다크타이드의 크러셔와 몰러의 내려찍기는 근접 무기로 막아도 스태미나만 잃고 그대로 맞는다([Fatshark forum](https://forums.fatsharkgames.com/t/preliminary-block-efficacy-data-on-darktide-melee-weapons-against-non-monstrosities/82749)). 무기와 방패가 막을 수 있는 것을 다르게 둔 것이다. 우리 막기(04 §4)는 방패 80%, 무기 50%, 맨손 20%를 막지만 **대형 이상의 공격은 막기를 뚫고 0.5초 비틀거리게 한다.** 이대로면 악당 앞에서 방패 든 사람이 버티는 역할을 하기 어렵다.

| 게임 | 근접 아군 피해 | 원거리 | 보이는 것 | 반응 | 확실도 | 출처 |
|---|---|---|---|---|---|---|
| 버민타이드 2 [1인칭] | 없음 | 챔피언 0.1, 레전드 0.25 (패치 전 0.25, 0.5) | — | 원거리만 쓰게 되는 것을 막으려 줄임 | 공, 소 | [Bleeding Cool](https://bleedingcool.com/games/warhammer-vermintide-ii-patch-difficulty), [PCGamesN](https://www.pcgamesn.com/warhammer-vermintide-2/vermintide-2-post-release-difficulty-support-dlc) |
| 다크타이드 [1인칭] | 없음 | 피해 0 | — | — | 소 | [Fatshark forum](https://forums.fatsharkgames.com/t/ogryns-feel-no-pain-keystone-stacks-depleted-by-ranged-friendly-fire/94282) |
| 모드하우 [겸용] | 있음 | 있음 | 준 피해 표시, 동료에게도 히트스톱, 칼이 동료를 뚫지 않음 | 서버가 벌칙만 끄는 값 | 소 | [steamdb](https://steamdb.info/patchnotes/7316999) |
| 쉬발리 2 [겸용] | 작지만 죽일 수 있음 | 있음 | — | 넷이 하나에 달려드는 것은 나쁜 수 | 가 | [ScreenRant](https://screenrant.com/chivalry-2-combat-survival-guide-tips-tricks-strategies/) |
| 다크 앤 다커 [1인칭] | 있음 | 있음 | — | 죽이고 털기 괴롭힘, PvE 50% 제안 | 소 | [Steam](https://steamcommunity.com/app/2016590/discussions/0/3757726983067786474/) |
| 리썰 컴퍼니 [1인칭] | 삽이 다치게 함 | — | — | 끄는 모드가 돈다 | 소 | [GameSkinny](https://www.gameskinny.com/tips/lethal-company-mods-to-disable-friendly-fire-griefing/) |
| 우리 (04 §10) | 로비 100, 50, 0%. 기본 50% | 같음 | 칼은 처음 닿은 몸에서 멈춤 | — | — | 04 §10, §3.0 |

## 6. 보스의 고리: 예고, 공격, 회복, 틈을 잇고, 페이즈마다 하나를 더한다

보스를 짜는 문법은 설계자들의 글에 거의 같은 꼴로 나온다. 더블 파인의 레베카 베설은 사이코너츠 2의 보스 행동을 모두 예고, 공격, 회복의 세 토막으로 짜고, 토막을 사슬처럼 이으며, 정한 범위 안에서 조금씩 무작위로 섞고, 대사를 그 사슬에 끼웠다([Game Developer](https://www.gamedeveloper.com/marketing/using-a-modular-system-of-maneuvers-to-design-i-psychonauts-2-i-s-boss-fights-in-a-hurry)). 마이크 스타우트는 보스전을 여덟 박자로 나눴다. 쌓아 올리기, 등장, 새 장치를 안전하게 가르치는 평소 단계, 새 공격과 시간 제한이나 꼬임을 더하는 고조, 중간의 변신, 본격 승부, 마무리, 승리다. 시험할 기술을 먼저 적고 기술마다 공격을 떠올린 뒤 테마를 입히라고 했다([Game Developer](https://www.gamedeveloper.com/design/boss-battle-design-and-structure)). 버크헤드는 틈의 꼴을 정했다. **약점이 드러나는 틈은 적어도 플레이어의 연속 공격 한 번과 보스에게 닿는 시간보다 길어야 하고, 반쯤 열린 틈은 두지 말며, 틈 한 번에 체력이 크게 깎여 체력 막대를 볼 필요가 없어야 한다**([Game Developer](https://www.gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer)). 번지는 데스티니 레이드에서 피해 틈을 아주 꼼꼼히 통제하고 그것을 보스전의 핵심 사건으로 다룬다. 레이드 디자이너 개빈 이르비의 두 황금률은 보스가 어느 자리에서든 위협해야 하고 지형으로 피할 수 없어야 한다는 것이다. 화면에는 버프 하나, 디버프 하나만 띄우고 규칙은 플레이로 읽히게 하며, 천장을 보는 플레이어의 화력은 0이라 FPS의 화력은 MMO보다 훨씬 예측하기 어렵다고 했다([Game Informer](https://gameinformer.com/b/features/archive/2016/08/22/raiders-of-the-lost-art-destinys-developers-explains-their-raid-development-process.aspx)). 볼트 오브 글래스를 이끈 루크 스미스는 격노 시간 제한을 좋아했다. 잘하면 격노를 보지 못하고, 흔들리면 격노가 온다. 그 레이드에는 본편에 없는 실패의 길이 13~14가지 있었고, 아주 어렵게 만드는 것은 쉽다고 했다([Kotaku](https://kotaku.com/q-a-the-lead-designer-of-destinys-vault-of-glass-1647227058)). 밸브의 마이크 부스는 레프트 4 데드의 보스를 드물게 오고 생존자들이 전략을 바꾸게 만드는 강한 감염자로 정의했다([Valve](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)).

1인칭 게임의 실제 고리는 다섯 무리로 갈린다. **기믹이 껍데기를 열고 피해가 횟수를 정하는 무리**(딥 락, 데스티니, 둠)가 디자이너의 규칙과 가장 닮았다. 딥 락의 드레드노트는 앞몸과 다리가 피해 ×0이고 껍데기 아래 등의 약점이 ×2다. 껍데기를 깨면 배가 열리고, 체력의 30%를 잃거나 약 25~35초가 지나면 껍데기가 다시 자란다. 껍데기를 깬 피해는 체력으로 넘어가지 않는다([DRG wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought)). 하이브가드는 세 단계를 되풀이한다. 포효하며 센티널을 부르고, 센티널이 죽으면 돌기 셋을 드러내고, 돌기가 부서지면 멈춰 서서 뒷껍데기를 연다. 그때만 본체가 맞는다. 껍데기는 체력의 40%를 잃거나 바위 터뜨리기를 세 번 하면 닫히고, 문턱은 피해 한 번마다 따지니 작은 여러 번보다 큰 한 번이 낫다([DRG wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought_Hiveguard)). 둠 이터널의 마로더는 방패로 모든 것을 막다가, 가까이서 휘두르기 전 눈이 초록으로 번쩍이는 순간에만 맞고, 그때 맞히면 균형을 잃어 이어 칠 틈이 생긴다([Bethesda](https://slayersclub.bethesda.net/en-AU/article/doom-eternal-boss-tips)). 칸 메이커는 날 때 방패가 내려가지만 한 바퀴에 체력이 조금씩만 깎여 되풀이해야 하고, 아이콘 오브 신은 갑옷 여덟 조각을 벗긴 뒤 살을 벗긴다([Pocket-lint](https://www.pocket-lint.com/games/news/bethesda/151787-how-to-beat-bosses-doom-eternal-tips-and-tricks-marauder-hunter-gladiator-khan-maykr-icon-of-sin)). **틈이 없는 무리**(레프트 4 데드의 탱크, 버민타이드와 다크타이드의 괴물)는 체력 큰 몸이 떼 한가운데서 한 사람을 쫓고 나머지가 계속 친다. 그런 Fatshark도 나중에는 피로를 줄이려 일부러 틈을 넣었다. 다크타이드의 뮤턴트는 던진 뒤 멈추고 잘 피하면 더 오래 열리며, 폭스버스터는 퓨즈가 탄 뒤 비틀거리는 틈이 있다([Fatshark 2024](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)). **문턱마다 벌을 주는 무리**(다크 앤 다커)는 체력 20%를 잃을 때마다 저주나 비명을 쏟아, 틈이 문턱 사이의 시간이 된다. **플레이어가 틈을 만드는 무리**(바이오쇼크의 빅 대디, 스카이림의 용)는 때와 자리를 고르거나 외침으로 용을 땅에 내린다. **각본 사건 무리**(다잉 라이트 2, 헤일로)는 평이 나빴다(10장).

| 게임 | 틈을 여는 것 | 틈이 닫히는 것 | 페이즈 | 예고 | 확실도 | 출처 |
|---|---|---|---|---|---|---|
| 딥 락 드레드노트 [1인칭] | 껍데기(1,700) 깨기 | 체력 30% 잃음, 또는 약 25~35초 | 문턱만, 격노 없음 | 포효와 떠오르는 돌. 사람이 많을수록 포효가 짧다 | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought) |
| 딥 락 하이브가드 | 센티널 → 돌기 셋 → 뒷껍데기 | 체력 40% 잃음, 또는 바위 터뜨리기 3번 | 세 단계를 되풀이 | 포효 | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought_Hiveguard) |
| 딥 락 쌍둥이 | — | 진짜 체력 문이 없다 | — | — | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought_Twins) |
| 딥 락 코를록 | 새싹을 여럿 죽임 | 짧은 시간(수치 없음) | 체력 세 토막, 토막을 못 넘는 회복 꼬투리 | — | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Korlok_Tyrant-Weed) |
| 딥 락 케어테이커 | 흡입구 넷을 부숨 → 눈 하나 | 피해가 충분하거나 시간이 지남 | 세 토막, 토막마다 무작위 공격 하나 추가 | 솟는 푸른 전극, 위상 폭탄 1.5초와 범위 빛, 찌르기 소리와 느린 회전 | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Caretaker) |
| 둠 이터널 마로더 [1인칭] | 초록 눈 번쩍임에 맞힘 | 1초 안팎 | — | 초록 눈과 높은 소리 | 공, 소 | [Bethesda](https://slayersclub.bethesda.net/en-AU/article/doom-eternal-boss-tips), [PC Gamer](https://www.pcgamer.com/how-to-kill-doom-eternal-marauder-tips-fight) |
| 둠 이터널 글래디에이터 | 눈 번쩍임에 쏘면 비틀거림 | — | 2 | 방패를 철퇴로 두드리면 무거운 공격 | 공 | [Bethesda](https://slayersclub.bethesda.net/en-AU/article/doom-eternal-boss-tips) |
| 둠 이터널 칸 메이커 | 날 때 방패가 내려감, 몸이 초록으로 빛나면 붙잡기 | 방패 재충전 | — | — | 가 | [Pocket-lint](https://www.pocket-lint.com/games/news/bethesda/151787-how-to-beat-bosses-doom-eternal-tips-and-tricks-marauder-hunter-gladiator-khan-maykr-icon-of-sin) |
| 둠 다크 에이지스 아가돈 헌터 | 플레이어의 쳐내기 | — | — | 쳐내기 창 길이는 난이도 손잡이 | 가 | [GamingBolt](https://gamingbolt.com/doom-the-dark-ages-will-have-agadon-hunter-as-its-marauder-equivalent), [Inverse](https://www.inverse.com/gaming/doom-the-dark-ages-preview) |
| 데스티니 레이드 [1인칭] | 기믹 | 디버프 30초(크로타), 약 30초(헤럴드), 15~20초(사막 영속) | 여럿 | — | 가, 소 | [Sportskeeda](https://www.sportskeeda.com/mmo/destiny-2-crota-s-end-final-encounter-guide-son-oryx-final-boss), [Destructoid](https://www.destructoid.com/destiny-2-salvations-edge-raid-guide-second-encounter-dissipation/), [The Game Post](https://thegamepost.com/destiny-2-desert-perpetual-raid-guide/) |
| 데스티니 워로드의 폐허 | 토템 넷을 한꺼번에 | 문턱 직전에 멈추고 다시 시작할 수 있다 | — | — | 공 | [Shacknews](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields) |
| 다크 앤 다커 리치 [1인칭] | — | 20%마다 저주(발밑 원이 5초 뒤 폭발) | 20% 문턱 | 색 원 | 파 | [Lich](https://darkanddarker.wiki.spellsandguns.com/Lich) |
| 다크 앤 다커 유령 왕 | — | 20%마다 비명(모두 4번)과 무적, 땅울림 재사용 40초 | 20% 문턱 | 머리의 푸른 불꽃, 푸른 막, 0.5초에 걸쳐 사라지는 붉은 막 | 파 | [Ghost King](https://darkanddarker.wiki.spellsandguns.com/Ghost_King) |
| 버민타이드 2 괴물 [1인칭] | 비틀거림, 긴 공격(돌진, 도약, 토하기, 잡기), 어그로 나눔 | — | 없음 | 포효 뒤 돌진 | 가 | [Ludo.guide](https://www.ludo.guide/guide/warhammer-vermintide-2/boss-guides/boss-strategies/boss-mechanics) |
| 레프트 4 데드 탱크 [1인칭] | 없음. 쫓기며 화력 경주 | — | — | 저만의 음악 | 공, 가 | [Valve](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf), [PC Gamer](https://www.pcgamer.com/great-moments-in-pc-gaming-dont-startle-the-witch) |
| 헌트 스크랩빅 [1인칭] | 광란 단계(최대 넷). 단계마다 무기와 보급품을 떨굼 | — | 큰 피해로 단계를 건너뜀 | 격노의 비명(귀울림) | 공 | [Hunt](https://huntshowdown.com/news/meet-scrapbeak-our-new-boss) |
| 바이오쇼크 빅 대디 [1인칭] | 플레이어가 고른 때와 자리, 덫 | — | — | 건드리기 전엔 무시 | 소 | [Game Developer](https://gamedeveloper.com/game-platforms/exclusive-inside-the-genesis-of-i-bioshock-i-) |
| 스카이림 용 [겸용] | 드래곤렌드로 땅에 내림 | — | — | — | 소 | [UESP](https://en.uesp.net/wiki/Skyrim:Dragon) |
| 헤일로 2 타르타로스 [1인칭] | 존슨이 방패를 벗김(낮은 난이도) | — | — | — | 소 | [TV Tropes](https://www.tvtropes.org/pmwiki/pmwiki.php/YMMV/Halo2) |
| 헤일로 5 워든 [1인칭] | 옆으로 돌아 약점 | — | 같은 보스를 여러 번, 마지막은 셋이 한꺼번에 | — | 공, 가 | [Shacknews](https://shacknews.com/article/94172/halo-5-warden-boss-fight-gets-nerfed) |

### 수치: 예고, 틈, 페이즈, 싸움 길이

| 항목 | 값 | 게임 | 확실도 | 출처 |
|---|---|---|---|---|
| 근접 예고 | 1~1.5초가 알맞다. 2초를 넘기면 센다. 큰 보스는 더 무겁고 느리게 | 버크헤드 | 공 | [Game Developer](https://www.gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer) |
| 빠른 사격 예고 | 1초 남짓의 번쩍임과 높은 소리 | 둠 이터널 마로더 | 소 | [PC Gamer](https://www.pcgamer.com/how-to-kill-doom-eternal-marauder-tips-fight) |
| 땅 표시 | 1.5초(위상 폭탄), 5초(저주 원) | 딥 락, 다크 앤 다커 | 파 | [Caretaker](https://deeprockgalactic.wiki.gg/wiki/Caretaker), [Lich](https://darkanddarker.wiki.spellsandguns.com/Lich) |
| 위협의 규칙 예고 | 놀란 위치가 덮치기까지 8초(가장 쉬움), 5초(그 밖) | 레프트 4 데드 | 소 | [L4D wiki](https://left4dead.fandom.com/wiki/Expert) |
| 틈의 최소 | 연속 공격 한 번 + 보스에게 닿는 시간 | 버크헤드 | 공 | [Game Developer](https://www.gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer) |
| 1인칭 협동의 피해 단계 | 15~20초, 약 30초, 30초 디버프 | 데스티니 | 가, 소 | 위 표 |
| 문이 있는 틈 | 체력 30~40% 또는 25~35초 또는 공격 3번 | 딥 락 | 파 | 위 표 |
| 처형 틈 | 몇 초 안 | 세키로〔요소만〕 | 가 | [Fextralife](https://sekiroshadowsdietwice.wiki.fextralife.com/Posture) |
| 강인도 회복 지연 | 기본 강인도 ÷ 13초(5~15.4초) | 엘든 링〔요소만〕 | 파 | [Eldenpedia](https://eldenring.wiki.gg/wiki/Stance) |
| 분노와 지침 | 분노 약 80초(피해 ×1.2), 지침 15~30초 | 몬스터 헌터〔요소만〕 | 소 | [MH Wiki](https://monsterhunterwiki.org/wiki/Template:EnrageDataTable) |
| 페이즈 | 2(글래디에이터, 아이콘 오브 신, 하데스〔요소만〕), 세 토막(케어테이커, 코를록), 20%마다(유령 왕, 모두 4번) | 여럿 | 공, 파, 가 | [Bethesda](https://slayersclub.bethesda.net/en-AU/article/doom-eternal-boss-tips), [Hades](https://hades.wiki.fextralife.com/Hades), 위 표 |
| 한 사람이 맡는 능력 | 의회 보스는 한 명에 약 2개 | 와우〔요소만〕 | 공 | [PCGamesN](https://www.pcgamesn.com/wow/world-warcraft-52-raids-art-and-science-raid-design) |
| 싸움 길이 | 익스트림과 영웅 10~14분, 절 약 22분 | 파판 14〔요소만〕 | 소 | [FFXIV wiki](https://ffxiv.consolegameswiki.com/wiki/Savage_raid) |
| 싸움 길이 | 긴 전투 10~15분은 던전 뒤쪽에 | 와우〔요소만〕 | 공 | [PCGamesN](https://www.pcgamesn.com/wow/world-warcraft-52-raids-art-and-science-raid-design) |
| 레이드 전체 | 처음 약 20시간, 익숙해지면 약 20분 | 데스티니 | 소 | [mein-mmo](https://mein-mmo.de/en/6-hueter-1-boss-destiny-2,199212/) |
| 긴장의 리듬 | 정점 3~5초 유지, 쉬기 30~45초. 보스 사건은 쉬기에서 빠진다 | 레프트 4 데드 | 공 | [Valve](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) |
| 우리 목표 | 첫 악당 2분, 두 번째 3분, 세 번째 4분(4인) | 21 §7.1 | — | 21 §7.1 |

## 7. 틈을 보장하는 다섯 길, 그리고 상한이라는 함정

틈을 보장하는 길은 다섯이다. 첫째, **크게 휘두른 뒤의 회복**이다. 다잉 라이트의 데몰리셔는 회복 동안 들어가 몇 대 치고 돌아서면 물러나는 적이고([Twinfinite](https://twinfinite.net/guides/dying-light-demolisher-how-beat/), 소), 케어테이커의 찌른 팔은 공격 뒤 잠깐 드러난다([DRG wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Caretaker)). 우리 04 §3.9의 회복이 이것이다. 둘째, **플레이어가 채우는 무너짐 게이지**다. 세키로〔요소만〕의 자세, 엘든 링〔요소만〕의 강인도, 마로더의 번쩍임에 맞힌 기절, 몬스터 헌터〔요소만〕의 지침이다. 셋째, **기믹이 버는 각본 상태**다. 데스티니의 피해 단계, 딥 락의 껍데기, 케어테이커의 눈, 코를록의 심장, 둠의 방패다. 넷째, **동료나 자원이 방어를 벗긴다.** 헤일로 2에서 존슨 상사가 타르타로스의 방패를 저격으로 벗기고([TV Tropes](https://www.tvtropes.org/pmwiki/pmwiki.php/YMMV/Halo2), 소), 데스티니에서는 무거운 탄약을 방패에 쓴다. 다섯째, **플레이어가 만드는 틈**이다. 몬스터 헌터〔요소만〕 개발진은 사냥의 핵심을 틈을 잡는 순환이라 부르고, 틈은 괴물의 공격에서도 오지만 사냥꾼이 덫, 섬광탄, 지형으로 만들 수도 있으며, 분노는 틈을 줄이고 지침은 늘린다고 했다([Automaton](https://automaton-media.com/en/interviews/monster-hunter-wilds-ascendance-developers-talk-about-revisiting-lessons-learned-from-wilds-making-boost-bracers-work-across-14-weapon-types-and-evolving-returning-monsters/), 소). 바이오쇼크의 빅 대디는 플레이어가 고른 때와 자리에서 싸우고([Game Developer](https://gamedeveloper.com/game-platforms/exclusive-inside-the-genesis-of-i-bioshock-i-), 소), 둠 다크 에이지스는 틈의 방아쇠를 적의 타이밍에서 플레이어의 쳐내기로 옮기고 쳐내기 창의 길이를 난이도 손잡이로 내놓았다([Inverse](https://www.inverse.com/gaming/doom-the-dark-ages-preview)). 21 §7에 따라 우리에게 다섯째 길은 정면 싸움 안의 덤이다. 방, 덫, 지형, 발차기, 던지기는 틈을 열거나 늘릴 뿐이고, 없어도 정면으로 이긴다.

피해가 틈의 횟수를 정하는지는 **상한**이 가른다. 상한이 단단하면 성장이 사라진다. 딥 락은 한 틈에서 체력의 30%나 40%까지만 깎이니, 아무리 센 파티도 드레드노트를 적어도 네 번, 하이브가드를 적어도 세 번 열어야 한다(계산: 문은 각각 체력 5%와 10% 위에서만 걸린다). 다크 앤 다커는 체력 20%마다 저주나 비명을 쏟고, 위키는 리치를 너무 빨리 죽이는 것이 좋지 않다고 권한다. 몰아치면 저주가 한 사람에게 겹치기 때문이다([Lich](https://darkanddarker.wiki.spellsandguns.com/Lich)). 하데스〔요소만〕의 메가이라는 체력 50%와 25%에서 잠깐 무적이 된다([Fextralife](https://hades.wiki.fextralife.com/Megaera)). 반대로 상한이 무르거나 없으면 강함이 횟수를 줄인다. 데스티니의 워로드의 폐허는 한 바퀴 만에 피해 단계에 닿도록 일부러 짰고, 플레이어는 체력 문턱을 넘기 직전까지 깎다 멈추고 피해 단계를 다시 시작할 수 있다. 시험 엔지니어 아만다 베이커는 이것이 숙련된 팀에게 탄약을 아끼며 피해에 시간을 더 쓸 길을 준다고 했고, 디자인 리드 브라이언 프랭크는 이쪽이 더 성공한 방식이라고 했다([Shacknews](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields)). 바로 앞 던전 유령의 심해는 보호막이 있을 때만 하는 행동이 있어 보호막을 남겼는데, 플레이어는 무거운 탄약을 보호막에 낭비하고, 한 무기로 몰리며, 빨리 끝낼 수 없는 첫 싸움을 불평했다([Shacknews](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields)). 추론: **틈을 두 번 벌게 하는 것**(틈을 벌고, 그 틈을 다시 보호막에 쓰기)이 가장 큰 불만이다. 칸 메이커의 작은 한 바퀴, 높은 체력에 짧은 틈이 겹친 데스티니 던전의 불평([VideoGamer](https://www.videogamer.com/news/destiny-2-high-hp-bosses-ruin-dungeons/))도 같은 줄기다. 헌트의 스크랩빅은 다른 답을 보였다. 광란 단계마다 보급품을 떨구는데, 큰 피해로 단계를 건너뛰면 보급품을 잃는 대신 빨리 죽인다. 수석 시스템 디자이너 크리스 블리스는 준비해 온 사람을 보상하려 했다([Hunt](https://huntshowdown.com/news/meet-scrapbeak-our-new-boss)).

피해가 다음 틈을 앞당기게 할 수도 있다. 세키로〔요소만〕는 체력이 낮을수록 자세가 느리게 회복된다고 공식 설명에 적었다([Activision](https://support.activision.com/sekiro/articles/sekiro-shadows-die-twice-game-mechanics)). 체력을 먼저 깎아 두면 다음 무너짐이 빨리 온다. 엘든 링〔요소만〕은 강인도가 기본값 ÷ 13초 뒤부터 초당 13씩 차오르니(65면 5초, 120이면 9.2초, 라단의 200이면 15.4초) 몰아쳐야 무너진다([Eldenpedia](https://eldenring.wiki.gg/wiki/Stance)). 우리 휘두르기는 속도와 상관없이 피해 주사위가 하나이고 강공격이 없다(04 §3.0). 그래서 추론하면, 우리에게 큰 한 방은 휘두르기의 세기가 아니라 **넷이 같은 틈에 함께 치는 것**, 치명타, 던지기, 벽에 부딪히기에서 나온다.

기믹이 틈을 벌고 피해가 횟수를 정하는 구조는 MMO〔요소만〕에서 가장 분명하다. 와우의 패치워크는 격노 시간 제한을 화력 검사로 처음 쓴 보스였고, 블리자드는 실제 화력 자료가 없어 손으로 모은 숫자와 어림셈으로 맞췄다([PC Gamer](https://www.pcgamer.com/au/games/world-of-warcraft/former-wow-designer-says-blizzard-had-no-way-to-measure-maximum-player-dps-while-building-early-raids-so-the-studio-enlisted-its-strongest-sickos-to-grind-target-dummies/), 소). 이온 하지코스타스는 영웅 가라잘의 화력 검사를 정상급 길드가 몇 퍼센트 모자라 못 넘긴 일을 약 일주일이면 풀릴 장비 문제로 다뤘고, 블리자드는 보스마다 목표 클리어 수를 정하지 않고 진행 속도를 지켜보며, 출시 뒤에 더 어렵게 만드는 일은 거의 없다고 했다([Engadget](https://www.engadget.com/2013-01-17-dev-watercooler-watcher-on-encounter-tuning.html)). 파판 14〔요소만〕의 오메가는 시간 안에 끝내지 못하면 파티를 무작위로 죽이지 않고 내쫓는 격노를 두었고, 늘어지던 두 번째 레벨 체커 단계를 요시다의 검토에서 잘랐다([PlayStation Blog](https://blog.playstation.com/?p=205623)). 정리하면 **기믹은 틈을 벌 자격을 주고, 화력은 필요한 틈의 수를 정한다.** 1인칭에서는 딥 락이 가장 깨끗한 예다.

| 틈을 보장하는 길 | 예 | 강한 파티가 횟수를 줄이나 | 비용 |
|---|---|---|---|
| 크게 휘두른 뒤의 회복 | 04 §3.9, 다잉 라이트 데몰리셔, 케어테이커의 팔 | 예 | 짧으면 근접이 닿기 전에 닫힌다 |
| 플레이어가 채우는 무너짐 | 세키로, 엘든 링〔요소만〕, 마로더의 기절 | 예. 피해가 다음 무너짐을 앞당긴다 | 게이지가 안 보이면 감으로 친다 |
| 기믹이 버는 각본 상태 | 데스티니, 딥 락, 둠 | 상한이 없을 때만 | 단단한 문은 성장을 지운다. 보호막은 틈을 두 번 벌게 한다 |
| 동료나 자원이 방어를 벗김 | 헤일로 2, 데스티니의 무거운 탄약 | 예 | 혼자일 때 동료가 없다 |
| 플레이어가 만드는 틈 | 몬스터 헌터〔요소만〕, 둠 다크 에이지스, 드래곤렌드, 빅 대디 | 예 | 센 수 하나가 정답이 되기 쉽다. 우리에게는 덤일 뿐이다 |

## 8. 성장은 고정된 적 앞에서만 보인다: 무기는 틈의 횟수로, 레벨은 버티는 대수로 드러난다

스카이림[겸용]의 용은 성장이 숨는 쪽의 본보기다. 토드 하워드는 용을 수가 정해지지 않고 거의 어디서든 덮치는 동적 위협으로 만들었고, 본편 이야기를 진행할수록 용을 더 자주 만나게 했다([PC Gamer](https://pcgamer.com/todd-howard-on-skyrims-toughest-monsters-the-more-of-the-main-quest-you-do-the-more-dragons-youll-run-into), 소). 용의 종류는 플레이어 레벨로 열린다. 블러드 드래곤은 레벨 18~20, 프로스트 드래곤은 27, 엘더 드래곤은 36, 에인션트 드래곤은 45부터 나오고, 체력은 기본 용 약 905에서 에인션트 약 3,071까지 오른다([UESP](https://en.uesp.net/wiki/Skyrim:Dragon), 소). 그래도 플레이어들은 어느 레벨부터 용이 쉬워지고, 저항 물약, 드래곤렌드, 공격이라는 같은 순서가 열다섯 마리쯤 뒤에는 지루해진다고 했으며, 높은 레벨에서 알두인을 칼 한 번에 죽였다는 글도 있다([Nexus](https://forums.nexusmods.com/topic/494917-are-dragons-too-easy-to-kill), 소; [Steam](https://steamcommunity.com/app/72850/discussions/0/616199347861558803), 소). 추론: **레벨 맞춤은 성장을 숨기고, 막는 것 없는 빌드는 끝내 적을 넘어선다.** 둘 다 같은 적을 눈에 띄게 적은 틈으로 잡는 경험을 주지 못한다. 개발자들도 이제 이것을 대놓고 말한다. 디아블로〔요소만〕의 감독 조 셸리는 자동 맞춤이 강해지는 느낌을 가로막을 때가 있다며 다음 작품의 몬스터 레벨 맞춤을 다르게 하겠다고 했고([PC Gamer](https://www.pcgamer.com/games/rpg/diablo-5-will-take-a-somewhat-different-approach-to-diablo-4s-monster-level-scaling-so-your-character-feels-noticeably-stronger-as-you-progress/)), 강해지는 느낌을 주겠다며 내놓은 디아블로 4 시즌 1의 맞춤 변경은 인기가 없었다([GamePressure](https://www.gamepressure.com/newsroom/diablo-4-level-scaling-changes-from-patch-110-criticized/z15c54), 가). 보더랜드 3[1인칭]의 가디언 테이크다운을 높은 메이헴 등급에서 해 본 플레이어는 자기 무기가 아무 일도 하지 못한다고 했다([mein-mmo](https://mein-mmo.de/en/new-takedown-in-borderlands-3-drives-players-to-despair-immune-immune-immune,514768), 가).

성장이 보이는 쪽은 적을 고정하고 파티의 화력을 올린다. 몬스터 헌터〔요소만〕는 퀘스트마다 몬스터 체력을 고정하고(여럿이 할 때의 배수만 다르다), 사냥꾼은 사냥 사이에 장비를 올린다([MHW Fextralife](https://monsterhunterworld.wiki.fextralife.com/Multiplayer), 가). 같은 괴물이 더 빨리 쓰러지는 것이 곧 성장이다. 와우〔요소만〕의 하지코스타스는 영웅 가라잘의 화력 검사를 정상급 길드가 몇 퍼센트 모자라 못 넘긴 일을 약 일주일이면 풀릴 장비 문제로 보았다. 뒤에 나온 장비는 영웅 황제의 의지를 넘을 만하게 만들었고, 시간이 지나면 지역 전체의 난이도를 낮추는 오라도 썼다([Engadget](https://www.engadget.com/2013-01-17-dev-watercooler-watcher-on-encounter-tuning.html)). 그는 공격대의 세 번째 보스쯤에서 일부러 장비를 검사하고, 상위 전리품의 아이템 레벨을 약 6 높게 두어 올라갈 거리를 남겼다([PCGamesN](https://www.pcgamesn.com/wow/world-warcraft-52-raids-art-and-science-raid-design)). 번지의 이르비는 킹스 폴에서 레벨이 넘쳐도 기믹은 쉬워지지 않는다고 했다([Game Informer](https://gameinformer.com/b/features/archive/2016/08/22/raiders-of-the-lost-art-destinys-developers-explains-their-raid-development-process.aspx)). 성장은 기믹을 건너뛰는 데가 아니라 피해에서 보인다는 뜻이다. 21 §7의 결정이 바로 이쪽이다. 악당은 고정된 체력 표를 갖고, **레벨은 체력을, 무기는 화력을 키우며**, 무기는 던전에서 줍거나 산다.

화면에서 성장이 보이려면 틈 하나가 크게 깎여야 한다. 버크헤드는 틈 한 번에 체력이 크게 줄어 막대를 볼 필요가 없어야 한다고 했다([Game Developer](https://www.gamedeveloper.com/design/opinion-boss-design---tips-from-a-combat-designer)). 딥 락은 문턱을 피해 한 번마다 따지니 작은 여러 번보다 큰 한 번이 낫다([DRG wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought_Hiveguard)). 헌트의 스크랩빅은 큰 피해로 광란 단계를 건너뛰게 해, 센 파티가 보급품을 덜 받는 대신 빨리 끝낸다([Hunt](https://huntshowdown.com/news/meet-scrapbeak-our-new-boss)). 추론: 물리 칼로 싸우는 1인칭에서 성장이 가장 잘 보이는 곳은 칼과 악당의 몸이다. 좋은 무기는 큰 몸에 박히지 않고 지나가며(3장의 히트 매스), 덜 튕기고(04 §3.4의 챙 소리), 같은 악당은 더 적은 틈 뒤에 무릎을 꿇는다. 숫자를 읽지 않고도 친구 넷이 이번엔 빨리 눕혔다고 말하게 된다.

틈의 셈(계산). 21 §7.1의 파티 DPS(10, 15, 25, 40)에는 조준 0.75와 싸움 시간의 45%만 휘두른다는 가정이 이미 들어 있고, 0.6은 피하고 되살리는 시간이다. 그래서 표는 파티가 악당에게 칼을 휘두르는 시간을 싸움의 약 27%(0.45 × 0.6)로 잡았다. 틈으로 짠 악당에서는 이 몫을 패턴과 틈의 길이가 정한다. 쉬지 않고 휘두를 때의 파티 화력을 F = DPS ÷ 0.45로 두자(DPS 15이면 약 33). 패턴 5초와 틈 4초가 번갈아 오고 틈에 다가가는 데 1초가 들면, 틈 하나에 칼이 닿는 시간은 3초이고 몫은 3 ÷ 9 = 33%다. 한 사람을 노리는 패턴 동안 나머지 셋이 치는 칼질(5장)을 더하면 35%를 넘고, 기믹과 되살리기에 쓰는 시간을 빼면 줄어든다. 아래 표는 틈 안의 칼질만 세어, 필요한 틈의 횟수(체력 ÷ (F × 3초))와 걸리는 시간(횟수 × 9초)을 셈한 것이다.

| 파티 화력 (21 §7.1의 DPS) | 악당 1 (체력 약 1,100) | 악당 2 (약 2,700) | 악당 3 (약 5,800) |
|---|---|---|---|
| 10 (시작) | 17번, 약 2분 30초. 레벨 1이면 1~2대에 쓰러지니 버티지 못한다 | — | — |
| 15 (악당 1 기대치) | **11번, 약 1분 40초** | 27번, 약 4분 | 58번, 약 8분 40초 |
| 25 (악당 2 기대치) | 7번, 약 1분 | **17번, 약 2분 30초** | 35번, 약 5분 15초 |
| 40 (악당 3 기대치) | 5번, 약 45초 | 11번, 약 1분 40초 | **22번, 약 3분 20초** |

굵은 칸이 21 §7.1의 기대치이고, 셋 다 21이 잡은 2분, 3분, 4분의 약 80%다. 같은 악당 2를 화력 15, 25, 40으로 만나면 틈은 27번, 17번, 11번으로 준다. 무기를 바꾸지 않고 레벨만 오른 파티는 체력이 늘어 버티지만 싸움이 4분으로 늘어진다. **이 표가 21의 "레벨은 체력, 무기는 화력"을 눈에 보이는 결과로 바꾼다.** 다만 상한이 없을 때만 그렇다. 딥 락처럼 틈 하나에 체력의 30%까지만 깎이게 하면, 화력 40의 파티가 9초짜리 큰 틈에서 악당 1의 70% 넘게(약 800) 깎을 수 있는데도 30%에서 멈춘다. 그리고 틈의 몫(33% 이상)이 21의 27%보다 크니, 표의 체력 그대로면 싸움이 2분, 3분, 4분보다 짧다. 2분, 3분, 4분을 지키려면 세 길이 있다. 체력을 약 1.2~1.3배(1,300~1,400, 3,300~3,500, 7,100~7,500)로 올리거나, 패턴을 7초쯤의 공격 줄로 늘려 몫을 27%로 맞추거나, 짧은 싸움을 받아들인다(13장, 디자이너가 정할 것).

## 9. 1~4명과 혼자: 체력은 줄이고 한 대의 아픔은 그대로 두며, 틈 규칙은 사실 혼자를 위한 규칙이다

딥 락은 인원별 표를 공개한 몇 안 되는 1인칭 협동 게임이다. 위험도 4와 5에서 드레드노트와 하이브가드의 체력은 혼자 3,500과 3,750, 넷 8,000과 8,500으로, **혼자가 넷의 약 44%**다. 코를록의 심장은 2,100 대 3,900으로 54%다. 한 대의 피해는 거의 그대로여서, 하이브가드의 물기는 위험도 4에서 혼자 50, 넷 62.5다([Dreadnought](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought); [Hiveguard](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought_Hiveguard); [Korlok](https://deeprockgalactic.wiki.gg/wiki/Korlok_Tyrant-Weed)). Ghost Ship은 둘이나 셋일 때의 드레드노트를 조금 쉽게 고쳐 혼자와 넷의 경험에 맞췄다([SteamDB](https://steamdb.info/patchnotes/3677091), 소). 몬스터 헌터: 월드〔요소만〕는 둘이면 혼자의 약 150%, 셋 이상이면 220~260%이고, 부위 파괴와 기절 문턱도 오르지만 몬스터가 주는 피해는 그대로다. 사냥 도중 혼자 남으면 체력이 다시 내려가도록 패치했고, 둘을 위한 단계를 따로 더했다([MHW Fextralife](https://monsterhunterworld.wiki.fextralife.com/Multiplayer), 가). 엘든 링〔요소만〕은 협력자 하나에 체력 ×1.25~1.75, 둘에 ×1.35~2.68을 준다. 협력자가 둘이 되기 전에는 피해를 올리지 않고, 강인도 피해를 덜 받게 해 여럿이 쉽게 무너뜨리지 못하게 했다. 싸움 도중 협력자가 들어오면 보스의 체력이 눈에 보이게 차오른다([Eldenpedia](https://eldenring.wiki.gg/wiki/Multiplayer_Correction)).

맞추지 않는 게임도 많다. 데스티니 던전은 인원에 따라 보스 체력이 변하지 않는다. 유령의 심해는 셋에 맞췄고 혼자 깨기는 목표로 삼을 위업으로 남겼으며, 혼자 하는 플레이어들은 맞춤을 요구했다([PC Gamer](https://www.pcgamer.com/why-is-destiny-2s-latest-dungeon-so-hard-in-part-because-the-root-of-nightmares-raid-was-so-easy), 소; [Destructoid](https://www.destructoid.com/bungie-mightve-lost-the-solo-flawless-destiny-2-dungeon-community-with-vespers-host/), 가). 버민타이드와 레프트 4 데드는 빈자리를 봇이 메운다. 가장 어려운 단계는 인원을 고정하기도 한다. 와우〔요소만〕는 가장 어려운 싸움을 설계하려면 인원이 고정되어야 한다며 신화 공격대를 20명으로 묶었고([PCGamesN](https://pcgamesn.com/wow/world-warcraft-warlords-draenor-will-introduce-new-mythic-difficulty-and-more-flex-raiding), 가), 보더랜드 2의 테라모퍼스는 넷이 하는 마지막 싸움에 맞췄지만 혼자서도 잡을 수 있다([Gamewatcher](https://www.gamewatcher.com/2012-13-08-gearbox-reveal-borderlands-2-boss-fight-with-terramorphous-the-invincible), 공). 체력 대신 **기믹을 인원에 맞추는** 길도 있다. 다크 앤 다커의 리치는 저주의 세기와 스스로 회복하는 양이 1~5명에 따라 다르다([Lich](https://darkanddarker.wiki.spellsandguns.com/Lich)). 워로드의 폐허는 넷이 토템 넷을 한꺼번에 켜는 싸움을 혼자서는 적어도 둘만 켜도 되게 했다([Shacknews](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields)). Fatshark는 여럿이 하던 촛불 수수께끼의 시간 제한을 혼자서도 되게 늘렸다([Vermintide](https://vermintide.com/news/dev-blog-level-design-lookback)).

혼자일 때 무엇이 달라지는지가 이 장의 핵심이다. 추론: 넷이면 악당이 한 사람을 칠 때 셋에게 틈이 열린다(5장). **혼자면 모든 패턴이 나를 노리니, 패턴 끝의 보장된 틈이 칼을 넣을 수 있는 유일한 때다.** 디자이너의 규칙은 넷보다 혼자에게 더 크게 일하고, 그래서 틈의 최소 길이는 혼자를 기준으로 재야 한다. 잡기도 같다. 버민타이드의 카오스 스폰은 동료가 몰아치거나 폭탄을 던져야 잡힌 사람을 놓는다(5장). 다크타이드의 적 설계 글은 혼자 살아남는 순간이 개인 실력의 핵심이고, 그것을 막으면 동료가 쓰러졌을 때 플레이어가 포기한다고 했다([Fatshark 2024](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)). 우리 원칙도 친구 없이 살아남을 수 있어야 한다는 것이다. 그래서 악당의 잡기는 혼자서 버둥거려 빠져나올 수 있어야 하고, 친구는 그 시간을 줄여 줄 뿐이다. 21 §7.1의 0.6에 들어 있는 되살리기도 혼자에게는 없다. 되살려 줄 사람이 없으니, 혼자일 때는 예고의 공정함이 곧 생존이다.

우리 직업은 고르지 않다. 전사 둘, 도적, 성직자의 화력이 같지 않으니, 둘이나 셋의 화력은 넷의 정확히 절반이나 4분의 3이 아니다. 추론: 딥 락의 비율(혼자 약 0.44)에서 시작해 체력 배수를 혼자 0.4, 둘 0.6, 셋 0.8, 넷 1.0으로 두고, 한 대의 피해는 인원과 상관없이 같게 두며, 동시에 할 일의 수는 인원 수를 넘지 않게 한다(13장의 표). 계산: 혼자의 화력이 넷의 약 4분의 1이고 한 사람을 노리는 패턴 동안의 칼질도 없으니, 체력 0.4면 혼자의 싸움은 넷보다 약 1.7~2.2배 길고 0.3이면 약 1.3~1.6배 길다. 어느 쪽인지는 시험해 보고 디자이너가 정한다.

| 게임 | 혼자 체력 ÷ 넷 체력 | 한 대의 피해 | 기믹의 맞춤 | 확실도 | 출처 |
|---|---|---|---|---|---|
| 딥 락 드레드노트, 하이브가드 [1인칭] | 0.44 (위험도 4~5), 0.25 (위험도 1) | 거의 그대로 (물기 50 대 62.5) | 사람이 많을수록 포효가 짧다 | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Glyphid_Dreadnought) |
| 딥 락 코를록 [1인칭] | 0.54 | — | — | 파 | [wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Korlok_Tyrant-Weed) |
| 몬스터 헌터: 월드〔요소만〕 | 약 0.38~0.45 (둘 1.5배, 셋 이상 2.2~2.6배) | 그대로 | 부위 파괴와 기절 문턱도 오른다 | 가 | [Fextralife](https://monsterhunterworld.wiki.fextralife.com/Multiplayer) |
| 엘든 링〔요소만〕 | 혼자 ÷ 셋 약 0.37~0.74 | 협력자 둘부터 최대 ×1.1 | 강인도 피해를 덜 받는다 | 파 | [Eldenpedia](https://eldenring.wiki.gg/wiki/Multiplayer_Correction) |
| 데스티니 던전 [1인칭] | 1.0 (맞추지 않음, 셋에 맞춤) | 그대로 | 혼자는 토템 넷 가운데 둘 이상 (워로드의 폐허) | 공, 소 | [Shacknews](https://www.shacknews.com/article/138484/destiny-2-interview-ghosts-of-the-deep-shields) |
| 버민타이드 2, 레프트 4 데드 [1인칭] | 1.0 (봇이 메운다) | 그대로 | 혼자를 위해 시간 제한을 늘림 | 공 | [Vermintide](https://vermintide.com/news/dev-blog-level-design-lookback) |
| 다크 앤 다커 리치 [1인칭] | 체력 대신 저주를 맞춤 | — | 저주 세기와 회복량이 1~5명마다 다르다 | 파 | [Lich](https://darkanddarker.wiki.spellsandguns.com/Lich) |
| 와우 신화〔요소만〕 | 20명 고정 | — | — | 가 | [PCGamesN](https://pcgamesn.com/wow/world-warcraft-warlords-draenor-will-introduce-new-mythic-difficulty-and-more-flex-raiding) |
| 우리 (제안) | 0.4 (0.3도 시험) | 그대로 | 동시에 할 일은 인원 수 이하, 혼자는 시간 제한을 늘림 | — | 13장 |

## 10. 칭찬과 미움, 틈 없이 사랑받는 적, 그리고 디자이너의 규칙을 공정하게 따지기

미움은 틈을 버리게 하거나 막는 곳에 몰렸다. 첫째는 **면역과 보호막**이다. 보더랜드 3의 가디언 테이크다운에서 플레이어는 중간 보스와 마지막 보스의 면역 단계가 지나치게 많다고 분노했고, 높은 메이헴 등급의 큰 체력, 중간 저장점 하나, 보이지 않는 발판, 싸우는 도중 거의 동시에 풀어야 하는 수정 수수께끼도 함께 불평했다([mein-mmo](https://mein-mmo.de/en/new-takedown-in-borderlands-3-drives-players-to-despair-immune-immune-immune,514768), 가). 유령의 심해의 보호막은 무거운 탄약을 낭비시키고 한 무기로 몰았다(7장). 둘째는 **큰 체력에 짧은 틈**이다. 데스티니 던전 플레이어들은 체력이 큰 보스와 짧은 피해 단계를 불평했다([VideoGamer](https://www.videogamer.com/news/destiny-2-high-hp-bosses-ruin-dungeons/), 가). 한 논평은 피해 단계마다 앞에 붙은 긴 탄약 모으기를 오래 미움받아 온 경향이라 불렀고([ComicBook](https://comicbook.com/gaming/news/destiny-2s-edge-of-fate-new-raid-fail), 소), 공격대 책임자 조 블랙번은 짧은 피해 단계에 대한 비판을 읽었다고 했다([mein-mmo](https://mein-mmo.de/en/6-hueter-1-boss-destiny-2,199212/), 소). 셋째는 **틈이 없거나 읽히지 않는 공격**이다. 엘든 링〔요소만〕 말레니아의 물새 춤은 피해를 넣을 틈이 거의 없다는 평을 들었고, 출시판은 더 가혹해서 첫날 패치로 누그러졌다([Game Rant](https://gamerant.com/elden-ring-malenia-pinnacle-boss-design-representation-good-bad), 가; [PC Gamer](https://www.pcgamer.com/elden-rings-hardest-boss-used-to-be-even-harder), 가). 마로더의 즉발 사격은 둠 이터널의 다른 적들이 지키는 예고 규칙을 깨고 수동적인 플레이를 강요한다는 비판을 받았다([VICE](https://www.vice.com/en/article/why-the-doom-eternal-marauder-sucks-so-bad), 가). 넷째는 **되풀이와 급등**이다. 헤일로 5의 워든은 몇 번이나 다시 나오고 마지막엔 셋이 한꺼번에 나와, 높은 난이도의 부당한 급등으로 꼽혔고 343이 약하게 고쳤다. 약점을 치려면 옆으로 돌아야 하는데 AI 동료가 그것을 모른다는 평도 있었다([Shacknews](https://shacknews.com/article/94172/halo-5-warden-boss-fight-gets-nerfed); [Shacknews review](https://shacknews.com/article/91880/halo-5-guardians-review-the-new-master), 가). 다섯째는 **기다림과 끊김**이다. 파판 14〔요소만〕는 근접 직업이 칠 수 없는 시간에 지치지 않도록 일부 기믹을 뺐고, 전투 디자인 책임자는 그 방침이 지나칠 때도 있었다고 인정했다([GamesRadar](https://www.gamesradar.com/games/final-fantasy/final-fantasy-14-battle-designer-admits-the-team-vetoed-some-interesting-ideas-for-endwalker-fight-mechanics-so-melee-players-wouldnt-be-frustrated-by-periods-of-downtime), 소; [PC Gamer](https://www.pcgamer.com/games/final-fantasy/final-fantasy-14s-battle-designer-admits-they-went-a-little-overboard-on-streamlining-fights-especially-for-melee-our-policy-of-reducing-gameplay-related-frustrations-was-sometimes-taken-too-far), 소). 다잉 라이트 2는 보스 페이즈 사이의 이야기 장면을 패치로 줄였고, 협동에서 두 번째 페이즈 상대의 행동과 범위 공격을 바꿨다([GamesRadar](https://gamesradar.com/dying-light-2-patch-notes-update), 가). 리뷰는 그 보스전의 AI가 특히 밋밋하다고 했다([PureXbox](https://www.purexbox.com/reviews/xbox-series-x/dying-light-2), 가). 하지코스타스는 한 곳을 5분 동안 찌르게 하거나 탱커를 놀게 하는 설계를 피한다고 했다([PCGamesN](https://www.pcgamesn.com/wow/world-warcraft-52-raids-art-and-science-raid-design)).

칭찬은 읽히고, 배울 수 있으며, 강함을 보상하는 싸움에 갔다. 헤일로 2의 타르타로스는 레전더리에서 번지가 엑스박스로 만든 가장 어려운 보스전의 하나로 꼽히며 옹호받는다([GamingBolt](https://gamingbolt.com/top-xbox-exclusive-boss-fights-of-all-time/10), 가). 워로드의 폐허에서 플레이어는 문턱 사이에서 피해를 다듬는 일을 즐겼고, 스크랩빅은 준비해 온 사람을 보상하며 싸우는 도중 저마다 옳은 선택지를 주려 했다(7장). 마로더에게도 옹호자가 있다. 감독 휴고 마틴은 그가 게임의 모든 것을 응축한다고 했고([PC Gamer](https://pcgamer.com/doom-eternals-director-says-the-marauder-is-good-actually), 소), 게임스팟은 그를 반기는 글을 냈다([GameSpot](https://gamespot.com/articles/i-love-doom-eternals-marauders/1100-6475227/), 가). 말레니아도 난이도로 큰 화제가 되면서 설계와 이야기로 칭찬받았다([Wikipedia](https://www.wikipedia.org/wiki/Malenia), 소).

틈 없이 사랑받는 적도 있다. 레프트 4 데드의 탱크는 저만의 음악을 몰고 와 한 사람을 쫓고, 나머지는 쫓기는 동안 쏟아붓는 화력 경주를 한다. 위치는 다가가는 법의 규칙이다. 놀라게 하면 덮치기까지 가장 쉬운 단계에서 8초, 나머지에서 5초가 걸린다. 둘 다 밸브의 디렉터가 탱크, 위치, 아무것도 없음 세 장을 섞어 길 위에 나눠 주고 같은 것이 연달아 오지 않게 하는 흐름의 사건이다([Valve](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf); [PC Gamer](https://www.pcgamer.com/great-moments-in-pc-gaming-dont-startle-the-witch); [L4D wiki](https://left4dead.fandom.com/wiki/Expert), 소). 버민타이드의 괴물은 떼 한가운데서 쉬지 않고 싸운다([PC Gamer](https://www.pcgamer.com/with-new-enemies-new-loot-and-mod-support-warhammer-vermintide-2-is-your-next-big-co-op-game), 가). 바이오쇼크의 빅 대디는 건드리기 전에는 플레이어를 무시하고, 플레이어가 때와 자리를 고른다(7장). 스카이림의 용은 쉬워진 뒤에도 예측할 수 없어 긴장된다([PC Gamer](https://www.pcgamer.com/au/the-elder-scrolls-onlines-new-dragons-dont-compare-to-skyrims-brood), 가). 추론: **이들은 모두 보스가 아니라 위협이다.** 짧고, 규칙(음악, 울음, 건드리지 않기)이 3초 안에 읽히며, 더 큰 흐름 속의 한 사건이다. 그리고 틈 없는 싸움으로 유명한 Fatshark조차 피로를 줄이려고 나중에 틈을 넣었다. 다크타이드의 뮤턴트는 던진 뒤 멈추고 잘 피하면 더 오래 열리며, 폭스버스터는 퓨즈 뒤에 비틀거리는 틈이 있다([Fatshark 2024](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)).

틈에도 값이 있다. 마로더처럼 틈이 피해를 넣는 유일한 길이고 짧기까지 하면 플레이어는 기다리기만 한다. 비판은 그가 방 안의 재미를 모두 빨아들인다고 했다([VICE](https://www.vice.com/en/article/why-the-doom-eternal-marauder-sucks-so-bad), 가). 틈이 화력보다 작으면 칸 메이커처럼 한 바퀴에 작은 조각만 깎인다. 문턱으로 틈을 막으면 센 파티의 화력이 버려진다(딥 락, 다크 앤 다커, 하데스〔요소만〕, 7장). 보장된 틈은 외울 수 있어서 스카이림처럼 같은 순서가 되풀이된다. 사이코너츠 2는 정한 범위 안의 작은 무작위로 이것을 다스렸다(6장). 추론: 우리에게만 있는 값도 둘이다. 틈은 넷이 한 몸에 몰리는 때여서, 50% 아군 사격과 처음 닿은 몸에서 멈추는 칼 때문에 서로를 벤다(5장). 그리고 틈 사이에 악당이 위협하지 않으면 싸움은 기다림이 된다. 스타우트는 보스가 공격하지 못하는 상태에 갇히지 않도록 방어 수단을 주라고 했고, 이르비는 어느 자리에서든 위협하고 지형으로 피할 수 없게 하라고 했다(6장).

공정하게 따지면, 디자이너의 규칙은 플레이어가 보스에게서 칭찬하는 것(읽힘, 배울 수 있음, 강함의 보상)과 맞고, 가장 큰 불만들(면역, 작은 조각, 틈 없는 공격)을 피한다. 단, 아래 표의 여섯 조건이 서야 한다. 규칙이 맞지 않는 곳도 분명하다. **던전의 위협에는 이 규칙을 쓰지 않는다.** 사랑받은 1인칭 위협은 틈이 없어서 통했고, 대응은 숫자가 아니라 규칙(다가감, 소리, 빛, 건드리지 않기)이었다. 규칙으로 피하게 하면 숫자를 부풀리지 않고도 아무리 강해져도 이길 수 없다는 약속을 지킨다. 숫자로 만든 무적은 플레이어가 맞춤이나 면역 남발로 읽는다(보더랜드). 바이오쇼크의 빅 대디처럼 플레이어가 때와 자리를 고르는 싸움은, 21 §7에 따라 악당의 밤에는 틈을 여는 덤으로만 쓴다.

| 조건 | 지킨 예 | 어긴 예 | 우리 제안 |
|---|---|---|---|
| 틈이 화력보다 넉넉하다 | 버크헤드의 최소 길이, 워로드의 폐허 | 칸 메이커의 작은 조각, 데스티니 던전 | 작은 틈 3~4초, 큰 틈 8~10초 |
| 틈 안에 무적이 없다 | 버크헤드(반쯤 열린 틈을 두지 않는다) | 보더랜드 3 테이크다운, 유령의 심해 보호막 | 무적은 페이즈가 바뀌는 자세의 1초 이하뿐 |
| 상한이 없거나 무르다 | 워로드의 폐허, 딥 락 쌍둥이, 스크랩빅 | 딥 락의 30~40% 문, 다크 앤 다커의 20% | 문턱을 넘은 피해는 넘어간다 |
| 틈 사이에도 악당이 위협한다 | 이르비의 두 황금률, 스타우트 | 마로더 앞의 기다림 | 모두를 노리는 패턴, 안전한 자리 없음 |
| 다시 올 때 상황이 바뀐다 | 레프트 4 데드의 덱(연달아 같은 것 없음) | 헤일로 5의 워든 사본 | 새 패턴 하나와 새 자리 |
| 예고가 공정하다 | 둠 이터널(꾸밈은 덜고 신호는 남김) | 말레니아의 물새 춤〔요소만〕, 마로더의 즉발 사격 | 세 통로 예고, 0.9초 바닥 |

## 11. 연구의 빈 곳

1인칭 스튜디오(Fatshark, 번지, Ghost Ship, Warhorse, Arkane, Techland, Obsidian, id) 가운데 예고, 틈, 히트스톱의 길이를 프레임 단위로 공개한 곳은 없다. 이 문서의 수치는 PvP 게임의 패치 노트, 게임 데이터를 옮긴 위키, 공략, 커뮤니티의 측정에서 왔다. Fandom, UESP, steamdb, doomwiki는 자동 접근을 막아, 모드하우, 스카이림, 버민타이드, 레프트 4 데드, 둠의 숫자는 검색 발췌에 기댔다. 마로더의 체력과 번쩍임의 프레임, 헌트 보스들의 체력과 예고, GTFO의 큰 적, 코를록의 심장과 케어테이커의 눈이 열려 있는 시간은 찾지 못했다. 틈이 있는 보스와 없는 보스의 만족도를 비교한 설문이나 원격 측정 자료도 없어서, 10장의 칭찬과 미움은 리뷰, 인터뷰, 포럼 글이다. 보스 하나를 보통 몇 번의 틈에 맞추는지 밝힌 출처가 없으므로, 8장과 13장의 틈 횟수는 21 §7.1에서 셈한 값이다. 인원별 체력 비율의 이유를 밝힌 1인칭 협동 스튜디오의 말도 찾지 못했다. 물리 휘두르기, 큰 보스, 네트워크 협동이 한 게임에 모인 선례는 이번 조사에서 찾지 못했다. 블레이드 앤 소서리는 지연 때문에 멀티플레이를 미뤘다. 지연이 예고 읽기에 주는 영향을 잰 출처도 없어서, 0.9초를 바닥으로 둔 판단은 추론이다. 끝으로, 3m 넘는 몸에서 히트 매스와 히트스톱을 어떻게 섞는지 공개한 곳이 없다.

## 12. 맺음

증거는 디자이너의 나눔을 지지한다. 틈 없이 사랑받은 1인칭 적은 모두 짧고 규칙으로 읽히는 위협이었고, 틈으로 짠 보스는 틈이 넉넉하고 상한이 없을 때 강해진 파티를 보상했다. 이 조사에서 새로 드러난 것은 셋이다. 첫째, **디자이너의 규칙은 사실 혼자를 위한 규칙이다.** 넷이면 악당이 한 사람을 칠 때 셋에게 이미 틈이 열리지만, 혼자면 패턴 끝의 보장된 틈이 칼을 넣을 유일한 때다. 그래서 틈의 길이는 혼자를 기준으로 재고, 협동에서는 모두를 노리는 패턴을 섞어 틈이 틈으로 남게 한다. 둘째, **싸움의 길이를 정하는 것은 체력 표가 아니라 틈의 셈이다.** 21 §7.1은 칼질 몫을 27%로 잡았지만, 패턴 5초와 틈 4초만으로도 33%가 되어 악당이 예상보다 빨리 죽는다. 체력은 패턴과 틈의 길이를 정한 뒤에 정한다.

셋째, **1인칭 물리 칼에서 성장은 칼에 보여야 하는데, 지금 손맛은 악당 앞에서 성장을 지운다.** 손맛의 무게를 표적의 최대 체력으로 나누니 큰 악당에게는 어떤 무기의 한 대도 같은 바닥값이다. 박히던 칼이 지나가고, 챙 하고 튕기던 칼이 들어가고, 같은 악당이 더 적은 틈 뒤에 무릎을 꿇는 것이 숫자 없이 보이는 성장이다. 그러려면 손맛, 튕김, 박힘을 무기 등급에 묶어야 한다. 남은 가장 큰 물리 위험은 악당의 머리가 칼 위에 있다는 것이다. 큰 틈은 머리를 내려 주는 때여야 한다.

## 13. 다음 게임에 바로 쓸 규칙, 수치, 검사 목록

아래는 21 §7(정면 싸움, 싸움 안의 기믹은 환영, 모든 패턴 끝의 틈, 고정된 악당 체력, 레벨은 체력이고 무기는 화력)에 맞춘 제안이다. 숫자는 `data/constants.yaml`과 몬스터 데이터의 초기값 후보이고, 시험으로 맞춘다. 기획 문서를 고치는 일은 디자이너가 정한다.

### 규칙 스무 개

| 번호 | 규칙 | 근거 |
|---|---|---|
| R1 | 악당의 패턴은 데이터 한 줄이다. 예고 자세, 예고 소리, 예고 길이, 공격 등급(막힘, 뚫음, 못 막음, 잡기), 표적(한 사람, 모두), 회복, 틈의 길이와 종류를 적는다. 악당만을 위한 코드는 쓰지 않는다 | 사이코너츠 2의 세 토막, 00 §1 |
| R2 | 예고는 세 통로로 한다. 머리와 윗몸 높이의 자세, 예고가 시작될 때의 소리(등급마다 다름), 누구를 보는지 | 2장 |
| R3 | 한 악당의 예고 자세는 정면 1인칭 화면에서 서로 달라야 한다. 높이만 다른 두 휘두르기는 손 위치부터 다르게 잡는다 | 동굴 트롤, 버크헤드 |
| R4 | 예고 길이는 보통 0.9초(바닥), 넘어뜨림과 잡기와 한 방은 1.2~1.5초다. 근접 예고는 2초를 넘지 않고, 땅 표시는 1.5~3초다 | 버크헤드, 딥 락, 다크 앤 다커 |
| R5 | 시야 밖에서 시작한 공격은 예고가 시작될 때 소리로 알린다. 이미 그 악당을 보고 있으면 내지 않는다 | 버민타이드 |
| R6 | 모든 패턴 끝에 작은 틈 3~4초를 둔다. 틈 안에는 무적도, 반쯤 열린 틈도 없다 | 버크헤드, 보더랜드 3 |
| R7 | 페이즈마다 큰 틈 하나(8~10초)를 둔다. 그때 약점이 칼 닿는 높이(약 2m 아래)로 내려온다 | 키클롭스, 데스티니, 딥 락 |
| R8 | 페이즈 문턱은 부드럽게 한다. 문턱을 넘은 피해는 버리지 않고, 바뀌는 자세의 무적은 1초 이하이며, 컷신은 없다 | 워로드의 폐허, 딥 락 쌍둥이, 다잉 라이트 2 |
| R9 | 피해가 다음 큰 틈을 앞당긴다. 무너짐 게이지는 칼질로 차고, 악당의 체력이 낮을수록 천천히 빠진다 | 세키로〔요소만〕 |
| R10 | 방, 덫, 지형, 발차기, 던지기, 횃불은 틈을 열거나 늘릴 뿐이다. 그것 없이도 정면으로 이긴다. 안전한 자리는 없다 | 21 §7, 이르비 |
| R11 | 악당의 체력은 고정한다. 레벨에 맞추지 않는다. 무기의 성장은 틈의 횟수로 보인다 | 몬스터 헌터, 와우, 디아블로 |
| R12 | 인원 배수는 체력 0.4, 0.6, 0.8, 1.0이다. 한 대의 피해는 같다. 동시에 할 일은 인원 수를 넘지 않는다 | 딥 락, 몬스터 헌터, 워로드의 폐허 |
| R13 | 표적 바꾸기는 보이게(머리 돌림, 포효) 하고, 모두를 노리는 패턴을 섞는다 | 다크타이드, 동굴 트롤 |
| R14 | 잡기는 혼자서 빠져나올 수 있다. 친구는 그 시간을 줄일 뿐이다 | Fatshark, 9장 |
| R15 | 큰 공격은 사람을 래그돌로 옮긴다. 옮겨진 자리가 이야기가 된다 | 랫 오거, 3장 |
| R16 | 아군 사격 기본 50%는 그대로 두고, 악당에게 앞, 양옆, 뒤의 네 면을 준다. 칼은 처음 닿은 몸에서 멈춘다 | 모드하우, 쉬발리 2, 04 §10 |
| R17 | 발차기는 다섯 배 무게 규칙 때문에 악당을 밀지 못한다. '기우뚱'이 붙은 예고에서만 차서 넘어뜨려 큰 틈 하나를 열고, 그 페이즈 동안은 다시 되지 않는다 | 다잉 라이트, 스타우트, 04 §3.12 |
| R18 | 성장은 칼에서 보인다. 좋은 무기는 큰 몸에서 덜 멈추고(`combat.hit_feel.bite`를 무기 등급에 묶음), 덜 튕기며, 손맛의 무게는 악당의 최대 체력이 아니라 손맛 계산용 체력으로 잰다 | 다크타이드, 아바우드, 3장 |
| R19 | 던전의 위협에는 틈 규칙을 쓰지 않는다. 위협은 규칙으로 피하고, 숫자로 무적을 만들지 않는다 | 레프트 4 데드의 위치, 10장 |
| R20 | 다시 오는 악당은 상황을 바꾼다(새 패턴 하나, 새 자리). 사본으로 늘리지 않고, 덱에서 뽑아 같은 것이 연달아 오지 않게 한다. 싸움터는 패턴을 정한 뒤에 짓는다 | 헤일로 5, 레프트 4 데드, 다크 메시아 |

### 수치

| 항목 | 원 게임의 값 | 우리 지금 | 제안 |
|---|---|---|---|
| 근접 예고 | 1~1.5초, 2초를 넘기면 센다 (버크헤드) | 04 §3.9 준비 0.5초 이상, 말 탄 강도 `tell_s` 0.9 | 보통 0.9, 큰 것 1.2~1.5, 상한 2.0 |
| 땅 표시 | 1.5초 (딥 락), 5초 (다크 앤 다커) | 없음 | 1.5~3초 |
| 뒤쪽 경고 | 시야 65도 밖의 원뿔 (버민타이드, 소) | 없음 | 시야 밖에서 시작한 모든 공격 |
| 작은 틈 | 연속 공격 한 번 + 다가가는 시간 (버크헤드) | 04 §3.9의 회복 (길이 미정) | 3~4초 (d8 휘두르기 0.8초 두 번 + 다가감 1~1.5초) |
| 큰 틈 | 15~35초 (데스티니, 딥 락) | 없음 | 8~10초 (싸움이 2~4분이라 짧게) |
| 페이즈 | 2~3, 또는 체력 20~25%마다 | 없음 | 악당 1은 2, 악당 2는 2~3, 악당 3은 3 |
| 문턱 무적 | 짧게 (하데스〔요소만〕), 0.5초에 걸쳐 사라짐 (유령 왕) | 없음 | 1초 이하, 넘친 피해는 넘어간다 |
| 히트스톱 | 공개한 1인칭 스튜디오 없음 | 0.08초 + 무게 × 0.10초 (치명타 +0.06), 최대 0.16초 | 악당은 손맛 계산용 체력으로 무게를 잰다 |
| 아군 사격 | 버민타이드 원거리 0.1~0.25, 다크타이드 0, 모드하우 켬 | 기본 50% (로비에서 100, 50, 0) | 그대로 |
| 발차기 | 다잉 라이트 1의 재사용 시간(높은 난이도), 모드하우 스태미나 10 | 재사용 1초, 일어난 뒤 2초 면역, 다섯 배 무게면 내가 넘어짐 | 그대로, 악당은 '기우뚱'만 |
| 막기 | 방패가 무기보다 싸다 (버민타이드, 쉬발리 2) | 방패 80%, 무기 50%, 맨손 20%, 대형 이상은 뚫고 0.5초 비틀거림 | 악당의 '막힘' 등급은 방패가 받게 (디자이너) |
| 타이밍 막기 | 모드하우 쳐내기 350ms, 엘든 링 0.17초〔요소만〕 | 없음 | 넣는다면 350~400ms 이상 (지연) |
| 혼자 체력 | 딥 락 0.44, 몬스터 헌터 약 0.38~0.45 | 없음 | 0.4 (0.3도 시험) |
| 싸움 길이 | 와우 긴 싸움 10~15분〔요소만〕 | 21 §7.1: 2분, 3분, 4분 | 틈의 셈으로 다시 맞춘다 |

### 인원별 체력

21 §7.1의 넷 체력에 배수를 곱한 제안이다. 8장의 셈에 따라 체력을 1.2~1.3배로 올리기로 하면 이 표에도 같이 곱한다.

| 인원 | 체력 배수 | 악당 1 | 악당 2 | 악당 3 | 한 대의 피해 | 동시에 할 일 |
|---|---|---|---|---|---|---|
| 4 | 1.0 | 1,100 | 2,700 | 5,800 | 같음 | 4까지 |
| 3 | 0.8 | 880 | 2,160 | 4,640 | 같음 | 3까지 |
| 2 | 0.6 | 660 | 1,620 | 3,480 | 같음 | 2까지 |
| 1 | 0.4 | 440 | 1,080 | 2,320 | 같음 | 1, 시간 제한을 늘린다 |

### 틈의 셈과 악당 셋의 뼈대

```
F  = 파티 DPS ÷ 0.45          쉬지 않고 휘두를 때의 파티 화력 (21 §7.1의 DPS에는 휘두르는 시간 45%가 들어 있다)
D  = F × (W − r)              틈 하나의 피해 (W 틈의 길이, r 다가가는 시간 약 1초)
N  = 체력 ÷ D                 필요한 틈의 횟수
s  = (W − r) ÷ (P + W)        칼질 몫 (P 패턴의 길이. 한 사람을 노리는 패턴 동안의 칼질은 더하고, 기믹과 되살리기 시간은 뺀다)
T  = 체력 ÷ (F × s)           싸움 길이
21 §7.1에 맞추려면 s = 0.27: 체력 × (s ÷ 0.27), 또는 P를 늘린다 (W 4초, r 1초면 P 약 7초)
```

아래 뼈대는 패턴 5초, 작은 틈 4초(칼질 3초), 큰 틈 10초(칼질 9초), 큰 틈을 버는 기믹 약 15초로 셈했다(계산). 패턴의 내용과 기믹은 디자이너가 정한다.

| | 악당 1 | 악당 2 | 악당 3 |
|---|---|---|---|
| 레벨, 파티 DPS, F | 3, 15, 약 33 | 5, 25, 약 56 | 7, 40, 약 89 |
| 체력 (넷) | 약 1,100 | 약 2,700 | 약 5,800 |
| 페이즈 | 2 | 2~3 | 3 |
| 패턴 수 | 3, 둘째 페이즈에 새것 1 | 4, 페이즈마다 새것 1 | 5, 페이즈마다 새것 1 |
| 큰 틈 | 1번, 약 300 (체력의 27%) | 2번, 약 1,000 (37%) | 2번, 약 1,600 (28%) |
| 작은 틈 | 약 8번 | 약 11번 | 약 16번 |
| 걸리는 시간 (계산) | 약 1분 40초 | 약 2분 30초 | 약 3분 15초 |
| 21 §7.1의 목표 | 2분 | 3분 | 4분 |
| 한 대에 쓰러지는 수 | 전사 약 4대, 도적 2~3대 | 같음 | 같음 |

### 검사 목록

**예고**
- [ ] 악당의 모든 공격 예고를 정면 1인칭 화면에 나란히 놓고 찍었다. 서로 닮은 둘이 없다.
- [ ] 예고 소리가 공격 등급(막힘, 뚫음, 못 막음, 잡기)마다 다르고, 근접 음성 대화 위로 들린다.
- [ ] 시야 밖에서 시작한 공격이 예고 시작에 소리를 낸다. 이미 보고 있으면 내지 않는다.
- [ ] 보통 공격 0.9초, 넘어뜨림과 잡기와 한 방 1.2~1.5초이고, 근접 예고는 2초를 넘지 않는다.
- [ ] 누구를 노리는지 머리와 몸이 보여 준다.

**틈**
- [ ] 모든 패턴이 틈으로 끝난다. 혼자일 때도 작은 틈마다 3초 넘게 칼이 닿는다.
- [ ] 틈 안에 무적, 보호막, 반쯤 열린 틈이 없다.
- [ ] 페이즈마다 큰 틈에서 약점이 칼 닿는 높이(약 2m 아래)로 내려온다.
- [ ] 문턱을 넘은 피해가 버려지지 않는다. 바뀌는 자세의 무적은 1초 이하이고, 컷신은 없다.
- [ ] 틈 사이에도 악당이 모두를 위협한다. 공격하지 못하게 묶어 두는 자리나 수가 없다.

**성장**
- [ ] 악당의 체력을 레벨에 맞추지 않았다.
- [ ] 같은 악당을 화력 15, 25, 40으로 잡을 때 틈의 횟수가 눈에 띄게 준다(8장의 표).
- [ ] 악당을 칠 때 손맛의 무게를 손맛 계산용 체력으로 잰다. 무거운 무기가 악당 앞에서도 무겁게 느껴진다.
- [ ] 좋은 무기는 큰 몸에서 덜 멈추고 덜 튕긴다. 숫자를 보지 않아도 안다.
- [ ] 레벨 1 파티는 악당 1에게 1~2대에 쓰러진다(21 §7.1).

**인원**
- [ ] 혼자서 악당 1, 2, 3을 모두 잡을 수 있다. 친구가 있어야만 되는 기믹이 없다.
- [ ] 모든 잡기를 혼자 빠져나올 수 있다.
- [ ] 체력 배수 0.4, 0.6, 0.8, 1.0을 넣고 인원별 싸움 길이를 쟀다.
- [ ] 동시에 할 일이 인원 수를 넘지 않는다.

**아군 사격**
- [ ] 50%에서 넷이 큰 틈에 악당을 칠 때, 서로 쓰러뜨리는 일이 웃음거리로 끝나고 판을 끝내지 않는다.
- [ ] 악당이 앞, 양옆, 뒤의 네 면을 내준다.

**발차기**
- [ ] 악당을 차면 다섯 배 무게 규칙대로 내가 넘어진다. 그것이 의도한 웃음으로 보인다.
- [ ] '기우뚱'을 쓴다면, 차서 넘어뜨린 뒤 그 페이즈 동안은 다시 되지 않는다. 넷이 번갈아 차서 악당을 묶을 수 없다.
- [ ] 발차기로 잡힌 친구를 빼내거나 휩쓸기 밖으로 차낼 수 있다.

**큰 몸**
- [ ] 큰 공격이 맞은 사람을 래그돌로 옮긴다. 낭떠러지나 불로 옮겨지면 죽을 수 있다는 것이 미리 보인다.
- [ ] 악당의 맞는 껍데기가 메시보다 조금 크다. 칼이 허공에서 맞지 않는다.
- [ ] 큰 몸에 칼이 박혀 멈출 때의 히트스톱과 화면 꺾임을 따로 맞췄다.
- [ ] 악당이 비틀거리지 않는 때가 자세로 보인다.

**위협**
- [ ] 던전의 위협에 틈 규칙을 쓰지 않았다. 위협의 대응은 한 줄 규칙이다.
- [ ] 위협을 이길 수 없게 만든 것이 규칙이지, 부풀린 숫자가 아니다.

**네트워크**
- [ ] 예고 소리는 호스트가 예고 시작에 보낸다. 클라이언트 화면에서 예고 시작부터 맞기까지의 시간을 쟀다(`tools\run_local4.ps1` 4인).
- [ ] 악당전 도중 호스트를 꺼도(`run_local4.ps1 -KillHost`) 악당의 체력, 페이즈, 패턴, 틈이 이어진다.

**데이터**
- [ ] `data/constants.yaml`의 `block_reduction.torch: 0.3`이 04 §4(횃불로는 막지 못한다)와 어긋난다. 문서가 맞으니 데이터 담당이 고친다.

### 디자이너가 정할 것

1. **(디자이너)** 21 §7.1의 0.6을 틈의 몫으로 다시 셀지. 틈만 세도 칼질 몫이 33%라 표의 27%보다 크다. 체력을 1.2~1.3배로 올리거나, 패턴을 약 7초의 공격 줄로 늘리거나, 약 1분 40초, 2분 30초, 3분 20초의 짧은 싸움을 받아들이는 셋 가운데 하나다.
2. **(디자이너)** 04 §4의 "대형 이상의 공격은 막기를 뚫는다"를 악당에게도 그대로 둘지. 그대로면 방패 든 사람이 악당 앞에서 버티는 역할을 하지 못한다. 제안은 악당의 공격에 '막힘' 등급을 두어 방패가 받게 하고, '뚫음'과 '못 막음'은 소리로 가르는 것이다.
3. **(디자이너)** 악당을 넘어뜨리는 발차기 예외('기우뚱')를 둘지.
4. **(디자이너)** 혼자일 때의 체력 배수를 0.4로 할지 0.3으로 할지, 그리고 혼자일 때 쓰러지면 어떻게 되는지.
5. **(디자이너)** 격노 시간을 둘지. 둔다면 잘하는 파티는 보지 못하는 길이로 한다(스미스).
6. **(디자이너)** 타이밍 막기(쳐내기)를 넣을지. 넣는다면 지연 때문에 창은 350~400ms 이상이다.
7. **(디자이너)** 04 §3.4의 튕김과 박힘(`bite`)을 무기 등급에 묶을지. 묶으면 성장이 칼에서 보인다.
8. **(디자이너)** 큰 틈의 길이(제안 8~10초)와 약점의 피해 배수를 둘지. 배수를 두면 큰 틈이 싸움을 거의 다 차지하니 체력을 다시 셈해야 한다.
