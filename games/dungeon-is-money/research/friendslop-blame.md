# 한 명이 쥐고 다른 한 명이 치른다: 친구가 친구를 망치는 장치 역기획

> 작성 2026-12-09 · 역기획서 · 발차기, 던지기, 다섯 칸의 짐, 함께 쓰는 밧줄, 근접 음성, 래그돌 죽음, 아군 사격 위에 "친구가 친구를 망치는" 규칙을 얹거나 고칠 때 옆에 두고 본다. 이 문서는 기획 문서를 고치지 않는다. 8장에서 우리 기획과 견줄 때 쓴 절 번호(04 §10 등)는 기획 저장소의 문서이고, 키(`kick.drop_mps` 등)는 `data/constants.yaml`이다.

열한 게임을 겹쳐 보면 오래 사랑받는 장치는 모두 한 꼴이다. **한 친구가 손잡이를 쥐고 정하면 다른 친구가 값을 치르고, 그 값은 일부뿐이며, 누가 정했는지 모두가 안다.** 리썰 컴퍼니의 순간이동기는 위험에 빠진 친구를 배로 끌어오는 대신 그가 든 것을 모두 버리게 하고, PEAK의 도와주는 손은 돕는 사람까지 아래로 끌어당기며, R.E.P.O.는 꽃병이 벽에 닿는 순간 깎인 값을 띄운다. 이것이 독해지지 않는 까닭도 셋으로 모인다. 손해가 짧고(시 오브 시브즈는 죽은 뒤 15~25초, 딥 락 갤럭틱의 되살리기는 6초), 일부이며(딥 락은 임무에 실패해도 보상의 25%를 준다), 망치는 일이 대개 공격이 아니라 실패한 도움이다. 독은 반대편에서 나왔다. 몫을 두고 다투는 아군 사격(헬다이버즈 2)과, 친구끼리는 연극인 처벌 투표가 낯선 사람에게는 따돌림이 된 시 오브 시브즈의 감옥이다. 우리 기획은 이 꼴의 대부분을 이미 갖췄다. 감옥의 이길 수 없는 위협 넷은 저마다 하지 말아야 할 것이 하나씩 있고 친구가 그것을 망치며, 잡힌 사람은 바로 죽지 않고 말을 한다(18 §7). 이 연구의 결론을 미리 한 줄로 적은 것과 같다. 그 밖에도 아군 피해 다이얼(100/50/0%, 기본 50%), 피해 없이 미는 발차기, 부딪힐 때마다 일부만 깎이는 깨지기 쉬운 짐, 뒤에 선 친구를 반동으로 날리는 큰 석궁, 친구 초대로만 여는 방(11 §1)이 있다. 크게 빈 곳은 하나다. **죽은 사람은 남은 원정 내내 관전만 하고, 산 사람에게 닿을 길이 없다.** 그 길이던 시체와 대화와 소생 주문은 지금 보류다(02 §8.3). 연구한 게임들은 이 시간을 1분 아래로 줄이거나 죽은 사람에게 작은 손잡이를 줬다. 우리는 장산범 때문에 죽은 사람의 목소리를 산 사람에게 들려줄 수 없으니, 목소리가 아닌 소리 하나가 답이다. 혼자 남은 사람이 거인 품에서 90초를 기다리는 빈칸도 하나 찾았다. 8장에 열두 규칙, 이미 맞는 것, 더할 것 여섯, 첫 값, 검사 목록, 하지 않을 것을 둔다.

## 이 문서를 읽는 법

다룬 게임은 1인칭 협동 여덟과 1인칭이 아닌 셋이다. 여덟은 리썰 컴퍼니(Lethal Company), R.E.P.O., PEAK, 콘텐트 워닝(Content Warning), 파스모포비아(Phasmophobia), 시 오브 시브즈(Sea of Thieves), 딥 락 갤럭틱(Deep Rock Galactic), 메이지 아레나(Mage Arena)다. 메이지 아레나는 1인칭이지만 팀 대전(1대1~4대4)이어서 "목소리가 곧 입력"이라는 요소의 근거로만 쓴다. 헬다이버즈 2(Helldivers 2), 체인드 투게더(Chained Together), 휴먼 폴 플랫(Human: Fall Flat)은 3인칭 카메라 덕분에 범인과 피해자가 한 화면에 저절로 잡힌다. 1인칭에서는 그 덕을 보지 못하므로 장치의 요소만 가져오고, 문서 안에서 **(요소만)**으로 표시한다. 2.8절에 따로 모았다. 장은 게임이 아니라 시스템으로 나눈다. 1장은 게임별 한눈에 보기, 2장은 한 사람의 행동을 남의 위험으로 바꾸는 일곱 갈래, 3장은 탓, 4장은 손해의 길이와 크기, 5장은 혼자 할 때, 6장은 클립, 7장은 개발자의 의도와 평가, 8장은 우리 게임에 바로 쓸 규칙과 수치와 검사 목록, 9장은 아직 모르는 것이다.

| 확실도 | 뜻 |
|---|---|
| **공** | 개발사 사람의 말(기사가 옮긴 것 포함), 상점 글, 공식 패치 노트 |
| **파** | 게임 코드나 모드 코드에서 읽은 것. 값은 믿을 만하고 뜻은 읽은 사람의 해석이다 |
| **가** | 위키, 공략, 리뷰, 기사. 공략의 숫자는 판이 지났을 수 있다 |
| **소** | 스팀 토론, 모드 설명, 검색 발췌만 본 것, 출처끼리 어긋나는 것 |

Fandom 위키, TV Tropes, PC Gamer 공략 본문, Dot Esports, Patreon은 이번 조사에서 자동 접근을 막았다. 그 출처의 내용은 검색 발췌로만 읽었고 **소**로 친다. 출처끼리 어긋나는 값은 그 자리에 적었다. **추론**이라고 쓴 것은 출처의 말이 아니라 이 문서의 해석이다. 숫자는 모두 원 게임의 값이고, 우리에게 옮길 때는 `data/constants.yaml`의 첫 값 후보로만 쓴다.

## 1. 열한 게임 한눈에: 장치, 탓, 손해, 혼자

| 게임 | 시점·인원 | 친구를 망치는 핵심 장치 | 누구 탓인지 보이는 법 | 손해의 크기와 길이 | 혼자 | 출처 |
|---|---|---|---|---|---|---|
| 리썰 컴퍼니 (Zeekerss, 2023) | 1인칭, 1~4 | 자정에 떠나는 배(산 사람이 아무도 안 타면 고철 전부 잃음), 할당량 실패는 모두 해고, 구하면 든 것을 다 떨구는 순간이동기, 죽은 사람의 조기 출발 투표, 삽 아군 사격 | 버튼과 투표를 쥔 사람을 목소리로 안다. 하루 끝 직원 평가가 행동을 놀린다(벌칙 없음) | 대개 고철 일부와 그날 하루. 죽으면 그날 끝까지 관전 | 된다. 순간이동기는 배에 남는 친구가 있어야 쓴다 | [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company), [The Nerd Stash](https://thenerdstash.com/how-does-the-teleporter-work-in-lethal-company-explained) |
| R.E.P.O. (semiwork, 2025) | 1인칭, 1~6 | 부딪힐 때마다 값이 깎이는 물리 귀중품, 함께 들기, 던진 물건·폭발물·카트 무기의 아군 피해, 친구가 머리를 날라야 되살아남 | 깎인 값이 그 순간 뜨고, 누가 들고 있었는지 모두 봤다 | 한 번 부딪힐 때 일부. 죽은 사람은 추출까지 머리로 조금 움직임 | 되지만 비어 보이고 난이도가 한 사람에 맞춰지지 않았다는 평 | [Steam](https://store.steampowered.com/app/3241660/REPO/), [Respawn Inn](https://www.respawninn.co.uk/projects/repo-review) |
| PEAK (Aggro Crab × Landfall, 2025) | 1인칭, 1~4 | 돕는 사람도 끌려가는 도와주는 손, 받쳐 주기, 한 사람이 건 밧줄, 기절한 친구는 60초 뒤 죽음(업으면 멈춤), 무리를 떠난 사람만 노리는 Scoutmaster | 실패한 도움이라 탓하되 용서한다. 떠난 사람은 세상이 벌한다 | 60초 창. 죽으면 산 사람에게 들리는 유령, 석상으로 되살리면 저주 | 혼자이고 상태가 무거우면 기절 10초. Scoutmaster는 여럿일 때만 | [PEAK wiki](https://peak.wiki.gg/wiki/Scouts), [PCGamesN](https://www.pcgamesn.com/peak/scoutmaster) |
| 콘텐트 워닝 (Landfall, 2024) | 1인칭, 상점 기준 2~4 | 친구가 괴물에게 당하는 장면을 찍어야 조회수, 산소 500초, 사흘 할당량, 카메라 하나 | 망신이 곧 수입이라 탓이 칭찬으로 뒤집힌다 | 1~2일차에 잃은 카메라는 돌아옴. 할당량 실패는 장비와 돈을 잃고 끝 | 상점은 2~4인 온라인만 적는다 | [Steam](https://store.steampowered.com/app/2881650/Content_Warning/), [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning) |
| 파스모포비아 (Kinetic, 2020) | 1인칭, 1~4 | 사냥 중 귀신은 9~10m 안의 목소리로 찾아옴, 무리 평균 정신력, 이름 부르기(2026-11-24에 명령어로 바뀜) | 정신력은 숨은 값이라 탓이 안 보인다. 비명은 들린다 | 죽은 사람은 판이 끝날 때까지 산 사람에게 말하지 못함 | 상점은 최대 4명이라고만 적는다 | [Kinetic Games](https://kineticgames.co.uk/news/phasmophobia-voice-recognition-update), [Phasmopedia](https://phasmopedia.com/en/ghosts/yokai/) |
| 시 오브 시브즈 (Rare, 2018) | 1인칭, 1~4 | 돛에 가려 앞을 못 보는 키잡이와 갑판 아래 지도, 구멍과 물 퍼내기, 감옥 투표, 다치지 않고 밀기만 하는 대포알 | 역할이 나뉘어 실수마다 주인이 있다 | 죽으면 15~25초. 가라앉아도 통 자원이 떠오름 | 혼자 타는 슬루프. 더 어렵지만 내놓는 것이 중요했다 | [MCV/DEVELOP](https://mcvuk.com/development-news/when-we-made-sea-of-thieves/), [SoT wiki](https://seaofthieves.wiki.gg/wiki/Ferry_of_the_Damned) |
| 딥 락 갤럭틱 (Ghost Ship, 2018 앞서 해보기, 2020) | 1인칭, 1~4 | 난이도에 따라 0.1~0.7배인 아군 사격과 이를 절반으로 줄이는 특성, 시간이 되면 떠나는 드롭 포드 | 쏜 사람을 알리는지는 확인 못 함 | 되살리기 6초 무제한, 한 명만 타도 성공, 실패해도 25% | Bosco 드론이 정해진 횟수만큼 되살림 | [DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Hazard_Level), [DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Mission) |
| 메이지 아레나 (jrsjams, 2025) | 1인칭(유저 태그), 1대1~4대4 팀 대전 | 주문 이름을 마이크로 정확히 말해야 나감 | 틀린 발음을 모두가 듣는다 | 깃발을 뺏긴 팀은 다시 살아나지 못함 | 1대1 콜로세움 | [Steam](https://store.steampowered.com/app/3716600/Mage_Arena/), [Wikipedia](https://en.wikipedia.org/wiki/Mage_Arena) |
| 헬다이버즈 2 (Arrowhead, 2024) **(요소만)** | 주로 3인칭, 1~4 | 늘 켜진 아군 사격, 적과 아군을 함께 깔아뭉개는 증원 포드, 불러서 늦게 떨어지는 폭격 | 죽음 메시지가 친구 이름을 찍음(가끔 틀림). 해마다 아군 사격 통계 | 표가 남으면 증원 0초 | 혼자는 표 5장 | [Kotaku](https://kotaku.com/helldivers-2-friendly-fire-always-on-arrowhead-ps5-pc-1851329269), [Helldivers wiki](https://helldivers.wiki.gg/wiki/Reinforcement) |
| 체인드 투게더 (Anegar, 2024) **(요소만)** | 3인칭(유저 태그), 1~4 | 모두 사슬 하나에 묶여 한 사람의 실수가 모두의 추락 | 사슬이 화면에 보인다 | 체크포인트는 쉬움 난이도에만 | 혼자 모드가 있다 | [Steam](https://store.steampowered.com/app/2567870/Chained_Together/), [Wikipedia](https://en.wikipedia.org/wiki/Chained_Together) |
| 휴먼 폴 플랫 (No Brakes, 2016) **(요소만)** | 3인칭 카메라(확인 필요), 온라인 최대 8 | 두 팔로 잡고 끌기, 서툰 도움 | 서툰 몸짓이 보이고, 진지한 내레이션이 대비를 만든다 | 확인 못 함 | 혼자 게임으로 시작했고 멀티플레이를 넣은 뒤 터졌다 | [TheGamer](https://www.thegamer.com/human-fall-flat-interview-tomas-sakalauskas/), [Wikipedia](https://en.wikipedia.org/wiki/Human:_Fall_Flat) |

표를 세로로 읽으면 한 줄이 보인다. 가장 많이 이야기되는 장치는 **손잡이를 쥔 사람과 값을 치르는 사람이 다르다.** 순간이동기는 누르는 사람과 짐을 잃는 사람이, 조기 출발 투표는 죽은 사람과 남겨진 사람이, 헬다이버즈의 폭격은 부른 사람과 깔린 사람이, PEAK의 밧줄은 건 사람과 믿고 오른 사람이 다르다. 모두가 모두를 쏠 수 있는 대칭 아군 사격은 이 꼴이 아니고, 그래서 가장 쉽게 괴롭힘이 된다(추론). 다른 한 줄은 손해의 길이다. 오래 사랑받는 장치일수록 망친 결과가 몇 초에서 1분 안에 끝나거나, 끝나지 않으면 당한 사람에게 할 일이 남는다.

## 2. 한 사람의 행동을 남의 위험으로 바꾸는 일곱 갈래

갈래는 아군 사격, 함께 쓰는 시간, 함께 쓰는 자원, 물리와 들고 나르기, 목소리에 반응하는 괴물, 근접 음성과 나눈 정보, 죽음과 관전과 되살리기다. 갈래마다 규칙과 숫자를 먼저 놓고 해석을 뒤에 붙인다.

### 2.1 아군 사격: 모두가 모두를 쏘는 총보다, 불러서 늦게 떨어지는 폭격이 웃긴다

**딥 락 갤럭틱은 아군 사격을 다이얼로 만든다.** 친구가 받는 피해 배율이 위험 단계 1에서 0.10, 2에서 0.20, 3에서 0.30, 4에서 0.40, 5에서 0.70이고, 단계 5 위의 "플레이어 취약" 변형은 단계 5 대비 1.43배와 2.14배를 곱한다(계산하면 약 1.0과 1.5). 깊은 잠수 임무는 3.5단계 0.30, 4.5단계 0.55, 5.5단계 0.70이다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Hazard_Level)). 특성 Friendly는 2포인트로 친구에게 주고받는 피해를 모두 절반으로 줄이고, 둘이 함께 가져도 겹치지 않으며, 제 폭발에 다치는 것은 줄이지 않는다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Friendly)). 폭발물의 범위 피해가 친구에게 0배라는 플레이어 주장과 친구에게 큰 피해를 준다는 위키 경고는 어긋난다(**소**) ([Steam](https://steamcommunity.com/app/548430/discussions/1/601891467285281158), [DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Tips,_tricks_and_strategies)). 반대 끝은 헬다이버즈 2 **(요소만)**다. 아군 사격은 늘 켜져 있고, 당시 CEO이자 크리에이티브 디렉터였던 Johan Pilestedt는 믿을 만한 세계가 먼저이니 아군 사격이 있어야 하고, 보급 포드가 적과 아군을 함께 깔아뭉개는 식으로 시스템이 서로 이어지며, 그런 상황의 블랙 유머를 다룰 수 있다고 말했다 ([Kotaku](https://kotaku.com/helldivers-2-friendly-fire-always-on-arrowhead-ps5-pc-1851329269)). 끄려면 적에게 들어가는 총알 피해도 꺼야 한다며 바꾸지 않겠다고 했다 ([Dexerto](https://www.dexerto.com/helldivers/helldivers-2-devs-turning-off-friendly-fire-break-essential-game-mechanic-2611370/)). 2년차 전쟁 보고에서 헬다이버의 죽음 86억 번 가운데 **1억 7,700만 번이 아군 사격**이었고, 친구를 가장 많이 죽인 것은 이글 기총 소사(Eagle Strafing Run, 3,400만 번)였다. 앞선 보고에서는 아군 사격 3,850만 번, 로봇 12억 번, 벌레 15억 번이었다 ([Space.com](https://www.space.com/entertainment/space-games/the-helldivers-2-annual-report-is-in-and-you-have-a-lot-of-friendly-fire-to-explain), [Game*Spark](https://www.gamespark.jp/article/2026/03/04/163486.html)).

덜 독한 꼴도 있다. 시 오브 시브즈의 보통 대포알은 같은 배 선원을 다치게 하지 않고 밀쳐 내기만 하며, 수류탄과 저주 대포알과 화염병은 적처럼 다치게 한다(공식 포럼의 커뮤니티 정리, **소**) ([Sea of Thieves forum](https://www.seaofthieves.com/community/forums/post/1604902)). 리썰 컴퍼니는 삽으로 친구를 죽일 수 있고(세 대면 죽는다는 한 매체의 어림), 공개 방에서는 한 방에 죽이는 삽 모드로 판을 쓸어버리는 괴롭힘이 나와 플레이어끼리 삽 피해를 막는 모드가 생겼다 ([Prima Games](https://primagames.com/tips/does-lethal-company-have-friendly-fire), [GameSkinny](https://www.gameskinny.com/tips/lethal-company-mods-to-disable-friendly-fire-griefing/)). R.E.P.O.는 던진 물건, 수류탄, 지뢰, 카트 대포와 레이저가 친구를 다치게 한다. 바로 이것만 막는 모드가 인기이고, 모두가 깔아야 제대로 돈다 ([NoFriendlyFire](https://thunderstore.io/c/repo/p/PxntxrezStudio/NoFriendlyFire/)).

독이 나온 곳은 분명하다. 헬다이버즈 2 **(요소만)**는 PvP를 빼서 독을 줄이려 했는데도 플레이어들이 함께 쓰는 자원과 무기를 두고 서로 죽였고, 화면 곳곳에 "함께 쓰는 것"이라고 적혀 있어도 그랬다. 공동체가 이름난 팀킬러 한 명을 공개 망신 주는 일까지 생겼다(기사 제목만 확인) ([GamesRadar](https://www.gamesradar.com/helldivers-2-avoided-pvp-to-reduce-toxicity-so-of-course-some-players-are-being-toxic-anyway-by-fighting-over-shared-resources-and-team-killing-to-steal-weapons), [PC Gamer](https://www.pcgamer.com/some-helldivers-2-players-are-inexplicably-killing-each-other-for-resources-despite-a-dozen-different-ui-elements-telling-you-theyre-shared), [GamesRadar](https://gamesradar.com/helldivers-2-is-so-wholesome-that-a-single-notorious-team-killer-called-gantz-the-demon-is-being-put-on-blast-by-the-community)). **추론:** 독은 아군 사격 자체가 아니라 "아군 사격 × 한 사람에게만 쌓이는 몫 × 낯선 사람"에서 나온다. 친구 사이에서는 같은 규칙이 농담이다. 그리고 가장 클립이 되는 아군 사격은 대칭 총격이 아니라 **불러서, 넓게, 늦게 떨어지는 것**이다. 부른 사람이 정하고 몇 초 뒤 친구에게 떨어지니 "누가 저거 불렀어?"가 저절로 나온다. 총이 없는 중세 판타지에서는 던진 불단지, 큰 석궁, 당긴 사슬이 그 자리에 선다.

### 2.2 함께 쓰는 시간: 한 명만 나와도 되면 남겨진 사람이 농담이 된다

리썰 컴퍼니의 배는 자정에 자동으로 떠나고, 떠날 때 산 사람이 아무도 타고 있지 않으면 **모은 고철을 모두 잃는다** ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company)). 죽은 사람은 산 사람에게 말할 수 없지만 일찍 떠나자고 투표할 수 있고, 투표가 통과되면 누가 탔든 안 탔든 배가 곧 떠난다. 마지막 생존자가 자정까지 버티며 모두를 기다리게 하는 것을 막는 규칙이다(검색 발췌, **소**) ([TV Tropes](https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/LethalCompany)). 딥 락 갤럭틱의 드롭 포드는 대개 5분, 현장 정제와 지점 추출 임무는 3분, 회수 임무는 연료를 채운 뒤 2분을 기다리고 떠난다. 목표를 마치고 **드워프 한 명만 타도 성공**이며, 실패해도 크레딧과 경험치와 광물의 25%를 주고, 보상은 임무가 끝날 때 남아 있는 플레이어 모두에게 간다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Mission)). "드워프를 두고 가지 마라"는 관습을 두고 기다리자는 쪽과 그냥 떠나자는 쪽이 갈리고, 남겨진 친구에게 보급 포드를 떨궈 주는 사람도 있다 ([Steam](https://steamcommunity.com/app/548430/discussions/1/3819656934431471548)).

콘텐트 워닝은 잠수종 밖에서 산소가 500초 동안 줄고(종 안에서는 멈춘다), 사흘 안에 조회수 할당량을 채워야 하며, 하루에 한 번만 내려간다. 못 채우면 장비와 돈을 잃고 판이 끝난다 ([Wikipedia](https://en.wikipedia.org/wiki/Content_Warning)). PEAK는 같은 압력을 몸 하나로 줄였다. 상태 이상이 스태미나 막대를 다 채우면 기절하고 **60초** 뒤에 죽는데, 친구가 배낭 칸에 업으면 시계가 멈춘다(포자 50 이상이면 안 멈춘다). 산 사람이 아무도 없고 오래가는 상태가 100을 넘으면 10초로 줄며, E를 3초 누르면 포기한다 ([PEAK wiki](https://peak.wiki.gg/wiki/Scouts)).

**추론:** 리썰과 딥 락은 반대 끝이다. 리썰에서는 한 사람의 늑장이 모두의 하루를 날릴 수 있어 탓은 세지만 손해도 크다. 딥 락에서는 한 명이면 충분하니 남겨진 사람이 웃음거리가 되고 판은 산다. 우리 기획은 종착점이 없고 모두 걸어서 입구로 나오며, 한 명이라도 살아 나오면 마차 짐칸을 지키므로(15 §3.1) 딥 락 쪽에 가깝다. 모두 죽으면 짐칸도 잃는 리썰의 규칙은 맨 끝에만 남겼다. 함께 쓰는 시간 압력은 18 §6의 소란이 맡는다. 소란은 화면에 막대나 숫자가 없는 숨은 값이지만, 선을 넘을 때 감옥 전체에 쿵 소리가 울린다. 종(+15)을 치거나 큰 대박(+40)을 집어 선을 넘기면 쿵은 그 사람 바로 뒤에 오니, 누구 탓인지 모두가 안다. 18 §0은 이 압력을 한 줄로 적는다. 언제 그만 나갈지를 다툰다.

### 2.3 함께 쓰는 자원: 보이는 자원은 고함을, 숨은 자원은 긴장을 만든다

리썰 컴퍼니의 할당량은 채우면 더 높은 목표로 사흘이 다시 시작되고, 못 채우면 선원 모두가 우주로 내던져진다. 첫 할당량은 130이고 오르는 폭이 주기마다 커진다(공식은 확인 못 함) ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company), [Fandom](https://lethal-company.fandom.com/wiki/Profit_Quota)). 죽은 사람마다 크레딧에서 빠지는 벌금은 출처끼리 어긋난다. Prima는 시체 하나에 지갑의 20%, 한 모드 페이지는 시체를 찾아와도 8%, Dot Esports는 시체를 찾아오면 벌금이 없다고 한다(**소**) ([Prima Games](https://primagames.com/news/should-you-recover-the-body-in-lethal-company), [CreditLossOnDeathConfigurator](https://thunderstore.io/c/lethal-company/p/GiGaGon/CreditLossOnDeathConfigurator/), [Dot Esports](https://dotesports.com/general/news/what-is-the-highest-quota-in-lethal-company-answered)). 어느 쪽이든 "저 녀석 시체를 가지러 갈까"가 무리의 결정이 된다(추론). 헬다이버즈 2 **(요소만)**는 목숨을 표로 모은다. 한 사람에 5장, 넷이면 최대 20장(부스터로 24장)이고, 표가 남아 있으면 누구나 0초 만에 죽은 친구를 다시 부른다. 표가 떨어지면 2분에 한 장씩 돌아오고, 쓰러진 친구 곁에 다시 부르면 그가 떨군 샘플을 주울 수 있다 ([Helldivers wiki](https://helldivers.wiki.gg/wiki/Reinforcement)).

파스모포비아는 정신력을 숨은 공동 자원으로 쓴다. 공략에 따르면 여럿일 때 귀신의 사냥은 한 사람이 아니라 **무리의 평균 정신력**으로 정해지니, 어둠에 혼자 남은 친구 하나가 모두의 위험을 올린다(검색 발췌, 어느 공략인지 불분명, **소**) ([Steam guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3731409552), [NamuWiki](https://en.namu.wiki/w/Phasmophobia/%EC%9C%A0%EB%A0%B9)). 요괴(Yokai)는 그 방에서 누가 말하면 사냥 문턱이 평균 정신력 50%에서 80%로 오른다 ([Phasmopedia](https://phasmopedia.com/en/ghosts/yokai/)). 콘텐트 워닝은 카메라 하나와 할당량 하나를 나눠 쓴다. 카메라를 든 사람이 1~2일차에 죽으면 카메라가 돌아오지만 마지막 날에는 끝이고, 산 친구가 카메라를 주워 달아날 수도 있다 ([Sportskeeda](https://www.sportskeeda.com/esports/can-get-camera-back-dying-content-warning), [Charlie Intel](https://charlieintel.com/games/content-warning-how-to-get-camera-back-315611)).

리썰 컴퍼니의 순간이동기는 자원이자 손잡이다. 375크레딧에 사서 배에 남은 친구가 모니터를 보며 버튼을 누르면 위험에 빠진 친구가 배로 돌아오는데, **그가 든 것은 모두 그 자리에 떨어진다** ([The Nerd Stash](https://thenerdstash.com/how-does-the-teleporter-work-in-lethal-company-explained)). 역순간이동기는 425크레딧이고, 들어선 사람이 모두 장착한 것을 떨구며, 재사용 대기는 약 3분이다(공략) ([Prima Games](https://primagames.com/tips/how-the-inverse-teleporter-works-in-lethal-company), [Dot Esports](https://dotesports.com/indies/news/how-to-use-the-inverse-teleporter-in-lethal-company)). **추론:** 보이는 자원(고철, 표, 카메라)은 누가 썼는지 보여서 고함이 나오고, 숨은 자원(정신력)은 탓이 보이지 않아 긴장만 남는다. 파스모포비아가 리썰보다 덜 슬랩스틱인 까닭의 하나다. 순간이동기의 핵심은 "구조의 값을 구조받은 사람이 짐으로 치른다"는 꼴이다. 버튼을 누른 친구가 깨끗하게 옳을 수 없으니, 구한 것인지 턴 것인지를 목소리로 다투게 된다.

### 2.4 물리와 들고 나르기: 원인이 화면에 있어서 UI가 필요 없다

R.E.P.O.의 상점 글은 모든 것이 물리 물체이고, 깨지기 쉬운 도자기와 무거운 피아노를 협동으로 조심히 옮기라고 하며, 근접 음성과 최대 6인을 내세운다. 가져온 때 평가는 144,167개 중 96% 긍정이었다 ([Steam](https://store.steampowered.com/app/3241660/REPO/)). 거칠게 다루면 값이 깎이거나 깨지고 ([Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.)), **깎인 값이 기본으로 화면에 뜬다.** 그 숫자를 숨기기만 하는 모드가 따로 있을 정도다(**소**) ([ObfuscatedValues](https://thunderstore.io/c/repo/p/OrigamiCoder/ObfuscatedValues/)). 공략은 단단함, 조금 깨지기 쉬움, 깨지기 쉬움의 단계를 들고, 부딪힐 때마다 값이 조금씩 깎이다 0이 되면 깨진다고 한다 ([Dot Esports](https://dotesports.com/indies/news/r-e-p-o-valuables-list-price-and-all-effects), [ItemLevel](https://itemlevel.net/r-e-p-o-best-valuable-items-guide-and-their-values-best-items-to-fight-with/)). 값 손실을 0배에서 5배로 바꾸는 모드가 게임의 깨짐 이벤트에 곱을 거는 것을 보면, 손실은 충격 하나하나마다 코드에서 계산된다(**파**) ([UnbreakableValuables](https://thunderstore.io/c/repo/p/TolgaFlashTR/UnbreakableValuables/)). 기본값의 폭도 크다. 앞서 해보기 때 인형은 500달러, 그리핀 석상은 32,000달러였다(검색 발췌) ([esports.gg](https://esports.gg/guides/repo/every-treasure-in-r-e-p-o-and-their-value)). 몬스터도 카트나 추출 지점의 귀중품을 부수고, 동물과 노움은 일부러 귀중품을 노린다 ([Dot Esports](https://dotesports.com/indies/news/how-to-extract-in-r-e-p-o)).

리썰 컴퍼니는 칸이 넷에 한 손 장비 칸 하나가 더 있고, 두 손으로 드는 고철을 들면 사다리를 못 오르고 다른 것을 줍지 못한다 ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company)). 무게는 걷는 속도와 스태미나 회복을 늦춘다. 한 공략은 장치(Apparatus) 31파운드, 큰 볼트 19파운드, 양보 표지판 21파운드를 적는다 ([Destructoid](https://www.destructoid.com/all-scrap-list-items-and-values-lethal-company/), [GameSkinny](https://www.gameskinny.com/tips/lethal-company-all-scrap-list-with-sell-prices-guide/)). PEAK는 "돕기"에 몸을 걸었다. 빈손으로 오른쪽 클릭을 하면 아래에서 오르는 가까운 친구를 끌어올리는데, 위키는 **돕는 사람도 조금 끌려간다**고 경고한다. 웅크린 친구를 밟고 뛰어 스태미나 없이 높이 오르는 받쳐 주기가 있고, "죽은 척"과 "뒤공중제비" 감정 표현은 래그돌이 되어 높은 데서 떨어질 수 있다. 물건을 들고는 못 오르고, 칸 셋에 배낭 칸 하나(4개 더)가 있으며, **친구가 내 등의 배낭에서 물건을 꺼낼 수 있다** ([PEAK wiki](https://peak.wiki.gg/wiki/How_to_play)).

묶는 줄은 두 갈래다. PEAK의 밧줄 타래는 모두 12.5m이고, 한 번에 0.75~10m를 왼쪽 버튼 2초로 파란 표면에 건다. 밧줄을 오르면 바위보다 스태미나가 덜 들고, 밧줄은 지형하고만 부딪칠 뿐 **오르는 사람의 무게나 관성에 흔들리지 않는다.** 무게는 정보 상자의 2.5와 1.7 패치의 1이 어긋난다 ([PEAK wiki](https://peak.wiki.gg/wiki/Rope_Spool)). 체인드 투게더 **(요소만)**의 사슬은 완전히 시뮬레이션되어 발판을 감는다 ([Steam](https://store.steampowered.com/app/2567870/Chained_Together/)). **추론:** 물리로 묶는 갈래는 가장 읽기 쉽다. 원인이 화면에 있으니 UI가 필요 없고, 총 없는 1인칭 중세 판타지에도 그대로 맞는다. PEAK는 밧줄이 무게를 전하지 않게 해서 끌림을 손 하나에만 남겼고, 체인드 투게더는 사슬에 모든 무게를 실었다. 우리 밧줄은 "가벼운 쪽이 끌려간다"는 제안 위에 있으니 체인드 투게더 쪽이다. 그렇다면 끌림은 두고 잃는 것을 막아야 한다(8.3절).

### 2.5 목소리에 반응하는 괴물: 하나둘만, 정해진 때에만

리썰 컴퍼니에서 목소리를 듣는 것은 사실상 **눈 없는 개 하나**다. 큰 소리로 떠들면 사냥하러 오고, 다른 몬스터는 대개 말을 무시하며, 발소리도 소음으로 친다 ([GameRevolution](https://www.gamerevolution.com/guides/956348-lethal-company-can-monster-hear-talking-speaking-mic), [The Nerd Stash](https://thenerdstash.com/can-monsters-hear-you-in-lethal-company-answered)). v45의 가면 쓴 자(Masked)는 플레이어의 생김새와 둘러보기, 모퉁이 엿보기, 제자리 돌기 같은 버릇을 흉내 내고 닿으면 죽인다. 희극·비극 가면을 쓴 사람은 빙의될 수 있고, 한 스레드는 가면 쓴 자가 다섯 번째 플레이어처럼 보였다고 적는다 ([Game8](https://game8.co/games/Lethal-Company/archives/439014), [ItemLevel](https://itemlevel.net/lethal-company-masked-mimic-guide/), [Steam](https://steamcommunity.com/app/1966720/discussions/0/4632611078380002938)). 친구 목소리를 흉내 내는 것은 기본 게임이 아니라 **모드**다. Skinwalkers는 동료가 실제로 한 말을 몬스터가 다시 틀게 하는데, 모두가 깔고 게임 음성을 써야 하며, 가져온 때 내려받기가 **15,063,265회**였다. Mirage는 가면 쓴 자가 기본으로 목소리를 흉내 내게 하고 모두에게 맞춘다 ([Thunderstore](https://thunderstore.io/c/lethal-company/p/RugbugRedfern/Skinwalkers), [GitHub](https://github.com/qwbarch/mirage)). 기사들은 이 모드를 친구를 다시는 못 믿게 만드는 것으로 소개했다 ([TechRadar](https://www.techradar.com/gaming/pc-gaming/lethal-company-has-a-new-mod-that-ensures-youll-never-trust-your-friends-again), [Destructoid](https://www.destructoid.com/lethal-companys-skinwalkers-mod-mimics-your-friends-voices/)).

파스모포비아는 상점 글 맨 앞에 목소리를 둔다. 실제 목소리로 귀신과 상호작용한다는 것이다 ([Steam](https://store.steampowered.com/app/739630/Phasmophobia/)). Kinetic은 콘솔 출시 때 귀신 근처에서 이름이나 알아들을 수 있는 말을 하면 잠시 활동이 오를 수 있다고 적었고, 확률과 거리는 밝히지 않았다 ([Kinetic Games](https://kineticgames.co.uk/news/phasmophobia-voice-recognition-update)). 대부분의 귀신은 사냥 중에 약 9~10m 안의 음성 채팅을 듣고 말한 사람에게 간다(Fandom은 9m) ([Fandom](https://phasmophobia.fandom.com/wiki/Guides/Surviving_a_hunt), [Steam guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3041688036)). 요괴는 사냥 중에는 2.5m 안의 목소리만 듣는다(공략마다 2m와 2.5~3m로 어긋남) ([Phasmopedia](https://phasmopedia.com/en/ghosts/yokai/)). 2026-11-24의 Resonance 업데이트는 문, 스위치, 물건을 움직이게 하는 분명한 음성 명령을 넣고, 이름이나 특정 말로 활동을 올리던 것을 대신했다(2차 보도, 원문 패치 노트는 못 읽음) ([Mixed News](https://mixed-news.com/en/phasmophobia-resonance-update-november-24-ghost-commands/), [MyNewsDesk](https://mynewsdesk.com/uk/swipe-right/pressreleases/phasmophobias-resonance-update-launches-today-bringing-technical-and-content-improvements-3481545)). 같은 달의 한 공략은 여전히 이름을 부르면 귀신이 화날 수 있으니 사냥이 시작되면 음성을 끄라고 권한다 ([clip.dor.gg](https://clip.dor.gg/en/blog/phasmophobia-ghost-commands)). R.E.P.O.는 공략 하나가 근처 몬스터가 말소리, 물건 깨지는 소리, 무거운 발소리를 듣는다고 하고(공식 확인 없음), 시끄러운 죽은 머리도 몬스터를 부른다 ([GamerBlurb](https://gamerblurb.com/articles/repo-can-monsters-hear-you), [GamerBlurb](https://gamerblurb.com/articles/repo-how-to-move-when-dead-death-head-guide)).

메이지 아레나는 목소리를 입력으로 만든다. 파이어볼, 서리 화살, 웜홀을 목소리로 외워 쏘고 ([Steam](https://store.steampowered.com/app/3716600/Mage_Arena/)), **정확히 발음해야만 나가서** 다급할 때 틀린 발음 자체가 웃음이 된다 ([Dexerto](https://www.dexerto.com/uncategorized/chaotic-pvp-wizard-game-lets-you-cast-spells-by-shouting-into-your-mic-3231435/)). **추론:** 목소리를 듣는 위협은 맵마다 하나둘, 또는 사냥 같은 정해진 상태로 묶어야 한다. 말하기는 이 장르의 핵심 놀이라서, 모든 괴물이 말을 들으면 그 놀이 자체를 벌한다. 파스모포비아가 누구나 장난으로 걸 수 있는 함정(이름 부르기)에서 분명한 명령으로 옮긴 것은 괴롭힘의 여지를 줄이고 알아보기 쉽게 한 거래다. 친구끼리는 장난 버전이 더 사회적이고, 혼자일 때는 분명한 버전이 낫다. 우리 게임은 목소리의 크기만 재고 말의 뜻은 듣지 않는다(11 §2.6). 그래서 메이지 아레나식 주문은 새 기술이고, 목소리 흉내는 이미 장산범과 늦는 메아리가 맡고 있다(8.6절).

### 2.6 근접 음성과 나눈 정보: 재난을 소리로 들려준다

리썰 컴퍼니는 근접 음성과 근접 글 채팅을 쓴다 ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company)). 무전기는 12크레딧이고, Q로 켜서(배터리가 계속 닳는다) 손에 들고 왼쪽 버튼을 누르는 동안 말한다. 한 공략은 배터리를 13분 40초쯤으로 적는다 ([Sportskeeda](https://sportskeeda.com/esports/walkie-talkie-lethal-company-how-easily-obtain-use), [Game8](https://game8.co/games/Lethal-Company/archives/438961)). 켠 무전기가 칸에 있으면 남의 말을 받지만 보내려면 손에 들어야 하고, 보내는 동안에는 남의 말을 못 듣는다(검색 발췌) ([Dot Esports](https://dotesports.com/indies/news/how-to-get-and-use-walkie-talkies-in-lethal-company), [The Nerd Stash](https://thenerdstash.com/how-to-get-use-walkie-talkie-in-lethal-company/)). 플레이어들이 모두에게 무전기를 주자고 하자, 무전의 "죽은 공기"가 긴장의 일부이고 진짜 요령은 한 사람이 배에 남아 안에 있는 사람들과 말하는 것이라는 반론이 나왔다 ([Steam](https://steamcommunity.com/app/1966720/discussions/0/4034727918503359594)). 리뷰는 친구 목소리가 그가 있는 방에 맞게 울리는 것을 칭찬했다(이번에 다시 확인하지 못함) ([PC Gamer](https://www.pcgamer.com/lethal-companys-co-op-horror-comedy-is-like-phasmophobia-but-immediately-more-chaotic-and-deadly)). 파스모포비아는 20m 안에 들리는 지역 음성과 모두에게 들리는 무전을 V와 B로 나눈다 ([Pro Game Guides](https://progameguides.com/phasmophobia/how-to-talk-in-phasmophobia/)). PEAK는 메아리와 도플러가 있는 근접 음성을 쓰고, 기절한 친구의 말은 들리지 않는다 ([PEAK wiki](https://peak.wiki.gg/wiki/How_to_play)). 한 비평은 친구가 떨어질 때 **목소리가 멀어지는 것이 그대로 들린다**고 썼다 ([United Critics](https://www.united-critics.com/post/_peak)).

시 오브 시브즈는 정보를 일부러 나눴다. 수석 디자이너 Shelley Preston은 기능마다 "어떻게 사회적으로 만들까"를 물었고, 닻은 혼자 올릴 수 있지만 여럿이면 빠르며, **키잡이는 돛에 가려 앞을 못 봐서 선원 말을 들어야 하고, 지도는 갑판 아래에 있어 오가며 말하게 된다** ([MCV/DEVELOP](https://mcvuk.com/development-news/when-we-made-sea-of-thieves/)). **추론:** 정보를 나누면 실수마다 주인이 생긴다("왼쪽이라며"). 아군 사격보다 싸고 순한 탓의 엔진이다. 근접 음성은 재난을 소리로 만든다. 당한 사람의 목소리가 멀어지고, 먹먹해지고, 끊기는 순간이 곧 클립이다(6장). 우리 규칙 안에서도 위에서 밧줄을 쥔 사람과 아래에 매달린 사람, 등불을 든 사람과 어둠 속에서 짐을 나르는 사람은 저절로 정보가 나뉜 짝이 된다. 두더지에게 물린 사람은 먹이 창고에 산 채로 갇히고, 위치 표시 없이 근접 음성이 닿아야 친구가 찾는다는 20 §3.3의 결정은 근접 음성을 구조의 신호로 쓴 우리 판이다.

### 2.7 죽음, 관전, 되살리기: 죽은 사람에게는 손잡이를, 산 사람에게는 짐을

리썰 컴퍼니에서 죽은 사람은 따로 된 음성 채널에 있다. 죽은 사람끼리는 들리고 산 사람에게는 들리지 않는다(**소**) ([Steam](https://steamcommunity.com/app/1966720/discussions/0/4034727918503359594)). 대신 2.2절의 조기 출발 투표를 쥔다. 파스모포비아의 죽은 사람도 산 사람에게 말하지 못하고 듣기만 하며, 죽은 사람이 무전기를 쓰던 것은 버그로 고쳤다 ([GameRevolution](https://www.gamerevolution.com/guides/662045-what-to-do-when-dead-in-phasmophobia-pc), [GameSpot](https://gamespot.com/articles/phasmophobias-new-patch-adds-dozens-of-fixes-and-halloween-content/1100-6483958/)). 2020-11-09 패치는 죽은 사람이 (쓰는 중이 아닌) 물건을 집어 던질 수 있게 했고, 기사는 이를 죽은 사람이 친구를 놀래게 하는 기능으로 소개했다(지금도 그런지는 확인 못 함) ([GameRant](https://gamerant.com/phasmophobia-november-2020-update-new-gameplay/), [ScreenRant](https://screenrant.com/phasmophobia-update-dead-players-scare-friends/)). 반대편에서 PEAK의 죽은 사람은 유령이 되어 산 친구를 돌아가며 보고, 줌을 하고, 음성 채팅을 쓰며, **산 사람이 유령을 보고 듣는다** ([PEAK wiki](https://peak.wiki.gg/wiki/Scouts)). R.E.P.O.는 2025-10-30의 v0.3.0에서 죽어 있는 동안 차는 배터리를 넣어, 죽은 사람이 그것을 써서 제 머리를 움직이고(뛰면 더 닳는다) 산 사람과 어울리게 했다 ([Steam news](https://store.steampowered.com/news/app/3241660/view/511846967442148737), [Destructoid](https://www.destructoid.com/r-e-p-o-v0-3-0-monster-update-full-patch-notes-listed/)). 같은 업데이트의 머리 훔치는 적은 죽은 머리를 잡으면 더 빠르고 위험해지고, 시끄러운 죽은 머리는 근접 음성 규칙대로 몬스터를 부른다 ([Destructoid](https://www.destructoid.com/r-e-p-o-v0-3-0-monster-update-full-patch-notes-listed/), [GamerBlurb](https://gamerblurb.com/articles/repo-how-to-move-when-dead-death-head-guide)).

산 사람에게는 짐이 넘어간다. R.E.P.O.에서 죽으면 머리가 떨어지고 친구가 그 머리를 날라야 한다. GamesRadar는 트럭에 가져가 마지막 추출을 끝내면 되살아난다고 하고, 한 리뷰의 사진 설명은 쓰지 않은 추출 지점에 가져가면 판 도중에 되살아난다고 한다(어긋남, **소**). 그러지 못하면 다음 레벨이나 전멸까지 기다린다 ([GamesRadar](https://gamesradar.com/games/horror/repo-revive), [Treat Your Geek](https://treatyourgeek.co.uk/r-e-p-o-chaos-fear-and-friendship-tested/)). PEAK는 기절한 친구를 업으면 시계가 멈추고, 죽은 친구는 구간 끝의 고대 석상이 모두 한꺼번에, 스카우트 인형이 한 명씩 되살린다. 석상으로 되살리면 대개 저주가 붙고, 저주받은 해골은 쓴 사람을 바로 죽이며(공략: 친구 하나를 살리는 대가로), 뼈의 책은 죽은 친구를 부상을 8배로 받는 살아 있는 해골로 일으킨다. 어센트 7에서는 저주를 안고 시작하고 되살릴 때마다 더 붙는다 ([PEAK wiki](https://peak.wiki.gg/wiki/Scouts), [Destructoid](https://www.destructoid.com/how-to-revive-players-in-peak/), [Gamertweak](https://gamertweak.com/peak-revive-unconscious-dead-teammates/)). PEAK 위키는 위험이 더 크면 쓰러진 친구를 구하려 하지 말라고, 내가 살아서 나가면 언제든 되살릴 수 있다고 권한다 ([PEAK wiki](https://peak.wiki.gg/wiki/How_to_play)). 딥 락 갤럭틱은 E를 6초 누르면 되살리고, 여럿이 누르면 빨라지며, 되살리는 사람은 움직이거나 쏘지 못하고, 횟수 제한이 없다. 되살아난 체력은 위험 단계 1에서 60%, 5에서 10%다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Health), [DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Hazard_Level)).

**추론:** 두 철학이 갈린다. 죽은 사람을 산 사람에게 들리지 않게 한 리썰과 파스모포비아는 산 사람의 외로움과 공포를 지킨다. 죽은 사람을 들리게 하거나(PEAK) 움직이게 한(R.E.P.O.) 게임은 죽은 사람을 농담 안에 남겨 둔다. 당한 사람이 마지막 한마디를 할 수 있으면 망신이 말싸움으로 바뀐다. 되살리기를 "몸으로 하는 심부름"으로 만들면 죽음이 두 번째 이야기를 낳는다. 누가 머리를 들었나, 누가 떨어뜨렸나, 머리 훔치는 놈은 어디 있나. 되살리는 값을 누가 치르는지도 갈린다. PEAK의 저주와 딥 락의 낮은 체력은 되살아난 사람이, R.E.P.O.의 나르기와 리썰의 벌금은 무리가 치른다.

### 2.8 요소만: 1인칭이 아닌 세 게임

헬다이버즈 2 **(요소만)**에서 가져올 것은 셋이다. 불러서 늦게 떨어지는 넓은 피해, 0초에 가까운 기다림, 그리고 아군 사격을 해마다 통계로 내는 농담이다. 증원 포드는 조종할 수 있고 적과 아군을 함께 깔아뭉개며 ([Helldivers wiki](https://helldivers.wiki.gg/wiki/Reinforcement)), 한 기사는 이 증원이 죽음을 재미있게 만든다고 제목에 적었다 ([PC Gamer](https://pcgamer.com/helldivers-2s-reinforcement-system-fixes-my-biggest-issue-with-horde-shootersit-makes-dying-fun)). 체인드 투게더 **(요소만)**는 규칙 하나(모두 사슬로 묶인다)로 한 사람의 실수를 모두의 추락으로 만든다. 기사 제목은 친구 넷의 우정을 한 번에 망칠 수 있다고 했고, 예고 없이 앞서 달려가는 친구 이야기도 나왔다. 추락을 만회하는 날개 아이템이 10개 있고, **체크포인트는 쉬움 난이도에만 있으며**, 어려움에서는 용암이 차오른다. 첫 주 8만 명이 했고 골든 조이스틱 스트리머 선정상과 스트리머 어워즈 올해의 방송 게임을 받았다 ([Wikipedia](https://en.wikipedia.org/wiki/Chained_Together)). 휴먼 폴 플랫 **(요소만)**은 두 팔을 따로 움직여 잡고 오르는 물리 게임이다. 만든 Tomas Sakalauskas는 퍼즐을 무시하고 파쿠르를 하며 웃는 아들을 보고 방향을 정했고, 플레이어가 예상 못 한 행동을 하면 지원하기 어려울 때는 매력 없게 만들고 아니면 기대대로 되게 했으며, 진지한 내레이션은 웃음과 대비를 만들려고 넣었다 ([TheGamer](https://www.thegamer.com/human-fall-flat-interview-tomas-sakalauskas/)).

**추론:** 세 게임은 3인칭 카메라 덕분에 범인과 피해자를 한 화면에 공짜로 잡는다. 1인칭에서 발에 차여 떨어지는 사람의 화면에는 하늘만 보인다. 그래서 1인칭 게임은 탓을 따로 설계해야 한다. 래그돌이 날아가는 방향, 소리가 나는 쪽, 죽은 사람의 카메라가 잠깐 머무는 자리, 셋째 친구의 시점이 그 일을 한다. 우리 래그돌은 이미 숨을 끊은 타격이 맞은 자리에서 그 방향으로 몸을 던진다(`ragdoll`).

## 3. 탓은 화면이 보여 주고 입이 말한다

열한 게임 가운데 범인의 이름을 적는 게임은 드물다. 탓을 읽히게 하는 길은 셋이다. 하나는 **그 자리에서 보이는 결과**다. R.E.P.O.는 부딪힌 순간 깎인 값을 띄우고, 모두가 누구의 빔이 꽃병을 들고 있었는지 봤다. 그래서 리뷰는 짜증 나게 깨지기 쉬운 꽃병을 누가 깼는지 다투게 된다고 적었다 ([ObfuscatedValues](https://thunderstore.io/c/repo/p/OrigamiCoder/ObfuscatedValues/), [Respawn Inn](https://www.respawninn.co.uk/projects/repo-review)). 둘은 **벌칙 없는 놀림**이다. 리썰 컴퍼니는 하루가 끝나면 직원마다 한 줄을 단다. 가장 겁 많은 직원(카메라를 가장 많이 돌림), 가장 게으른 직원(가장 적게 걸음, 흔히 배를 지킨 사람이나 일찍 죽은 사람), 가장 많이 다친 직원, 가장 돈을 많이 번 직원(배에 넣은 고철 값, 들고 들어온 사람이 공을 가져감)이다. 게임에는 아무 영향이 없다 ([Dot Esports](https://dotesports.com/indies/news/lethal-companys-employee-notes-explained), [GameSkinny](https://www.gameskinny.com/tips/what-does-most-paranoid-employee-mean-in-lethal-company-answered/), [Gameplay.tips](https://gameplay.tips/guides/lethal-company-how-the-game-assigns-you-your-notes-programmatically.html), [SuperCheats](https://www.supercheats.com/lethal-company/employee-notes-in-lethal-company-explained)). 이 보고에 사망 원인을 더하는 Coroner 모드가 인기인 것을 보면 기본 게임은 죽음의 까닭을 적지 않는다 ([Coroner](https://www.github.com/EliteMasterEric/Coroner)). 셋은 **아무것도 적지 않고 목소리에 맡기는 것**이다. 대부분의 게임이 이 길이다.

범인을 적는 쪽의 경험은 엇갈린다. 헬다이버즈 2 **(요소만)**의 죽음 메시지는 친구 이름을 찍는데, 플레이어들은 가끔 엉뚱한 친구가 찍히거나 "알 수 없음"으로 나온다고 보고한다. 팀킬 신고 기능도 있다(**소**) ([Steam](https://steamcommunity.com/app/553850/discussions/0/4298194451992760967), [Steam](https://steamcommunity.com/app/553850/discussions/0/6400272865046860538)). Arrowhead는 해마다 친구를 가장 많이 죽인 전략 지원을 순위로 낸다 ([Space.com](https://www.space.com/entertainment/space-games/the-helldivers-2-annual-report-is-in-and-you-have-a-lot-of-friendly-fire-to-explain)). 다른 슈터의 스팀 토론에서는 죽인 친구의 이름을 띄우지 말자는 까닭으로 복수 팀킬을 들었다 ([Steam](https://steamcommunity.com/app/393380/discussions/0/1474222499227373072)). 시 오브 시브즈는 역할을 나눠 탓을 구조로 만들고(키, 지도, 돛), 감옥 투표로 판결까지 내리게 한다 ([MCV/DEVELOP](https://mcvuk.com/development-news/when-we-made-sea-of-thieves/), [Game8](https://game8.co/games/Sea-of-Thieves/archives/451242)). PEAK는 탓을 세상에게 넘긴다. Scoutmaster는 여럿일 때 무리에서 멀리 떨어진 한 사람만 노려 집어 들고 산 밖으로 던진다 ([PCGamesN](https://www.pcgamesn.com/peak/scoutmaster)). 콘텐트 워닝은 탓을 칭찬으로 뒤집는다. 조회수는 괴물이 얼마나 위험한지, 화면에 얼마나 크게 잡혔는지, **플레이어와 어떻게 얽혔는지**에 달려 있다 ([Wikipedia](https://en.wikipedia.org/wiki/Content_Warning)). 친구가 괴물에게 당하는 장면이 곧 수입이니 "너 때문에 죽었잖아"가 "그거 조회수 잘 나오겠다"가 된다(추론).

**추론:** "누가 했나"는 플레이어가 보이는 원인에서 스스로 알아내 소리 내 말할 때 가장 재미있다. 게임이 "X가 Y를 죽였다"를 적으면 정확하지만, 가끔 틀리고, 낯선 사람 사이에서는 복수를 부른다. 리썰의 놀림처럼 겁과 게으름을 놀리되 죄를 묻지 않는 쪽이 더 안전한 웃음의 자리다. 헬다이버즈의 누적 통계처럼 아군 사격을 게임의 정체성으로 만들면 한 번 한 번의 아픔이 줄어든다. 이 결론은 디자이너의 원칙 둘과 같은 방향이다. 하나는 **납득**(망가진 뒤 왜 그런지 바로 안다)이고, 하나는 **3초 안에 글 없이 읽힌다**이다. 게임은 원인을 보여 주고, 이름은 친구의 입이 말한다.

## 4. 짧고 일부만: 죽은 뒤 1분, 실패해도 25%

친구가 만든 재난이 웃음으로 남는 까닭은 친절이 아니라 셈이다. 손해가 짧고, 일부이고, 규칙 안에서 줄일 수 있다. 처벌 도구는 친구 사이에서만 연극이 된다.

| 게임 | 아무것도 못 하는 시간 | 그동안 죽은 사람이 하는 일 | 되살리는 값 | 확실도 | 출처 |
|---|---|---|---|---|---|
| 시 오브 시브즈 | 선원 1~4명에 15, 19, 23, 25초(2022-09-29 패치 2.6.2부터) | 망자의 배에서 기다림 | 없음. 제 배의 아무 자리에서 체력과 탄약을 채우고 다시 남 | 가 | [SoT wiki](https://seaofthieves.wiki.gg/wiki/Ferry_of_the_Damned) |
| 딥 락 갤럭틱 | 친구가 와서 되살릴 때까지. 모두 쓰러지면 실패(Iron Will 특성은 10초 유예) | 기다림 | E 6초, 무제한. 되살린 체력 60%(단계 1)~10%(단계 5), Bosco는 40% | 가 | [DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Health) |
| 헬다이버즈 2 (요소만) | 표가 남으면 0초. 다 쓰면 2분에 1장 | 기다림 | 표 한 장. 떨어지는 포드가 아군도 깔아뭉갬 | 가 | [Helldivers wiki](https://helldivers.wiki.gg/wiki/Reinforcement) |
| PEAK | 기절 60초(업으면 멈춤). 죽으면 석상이나 인형까지 | 유령으로 보고 말하고, 산 사람이 들음 | 석상은 저주, 저주받은 해골은 쓴 사람이 죽음 | 가 | [PEAK wiki](https://peak.wiki.gg/wiki/Scouts) |
| R.E.P.O. | 머리가 추출되거나 다음 레벨까지 | 배터리로 머리를 움직이고 어울림(v0.3.0) | 친구가 머리를 날라야 함. 머리 훔치는 적 | 가·소 | [Destructoid](https://www.destructoid.com/r-e-p-o-v0-3-0-monster-update-full-patch-notes-listed/), [GamesRadar](https://gamesradar.com/games/horror/repo-revive) |
| 리썰 컴퍼니 | 그날이 끝날 때까지 | 죽은 사람끼리 말하고, 조기 출발 투표 | 시체를 찾아오면 벌금이 줄거나 없음(어긋남) | 소 | [Steam](https://steamcommunity.com/app/1966720/discussions/0/4034727918503359594), [Prima Games](https://primagames.com/news/should-you-recover-the-body-in-lethal-company) |
| 파스모포비아 | 판이 끝날 때까지 | 듣기만. 2020년부터 물건 던지기 | 해당 없음 | 가 | [GameRant](https://gamerant.com/phasmophobia-november-2020-update-new-gameplay/) |

**추론:** 이 표에서 나오는 실용 규칙은 하나다. 친구 때문에 죽은 사람이 **아무것도 못 하는 시간은 1분 아래**여야 하고, 그보다 길면 죽은 사람에게 할 일(투표, 머리, 유령 목소리, 물건 던지기)을 줘야 한다. 판 전체를 관전하게 하는 리썰과 파스모포비아가 가장 긴 쪽이고, R.E.P.O.와 파스모포비아는 출시 뒤 패치로 죽은 사람의 할 일을 더했다.

손해를 일부로 묶는 장치도 게임마다 있다. 딥 락은 실패해도 크레딧, 경험치, 광물의 25%를 준다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Mission)). 리썰은 산 사람이 하나라도 배에 타면 고철을 지킨다 ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company)). 콘텐트 워닝의 카메라는 1~2일차에 잃으면 돌아온다 ([Sportskeeda](https://www.sportskeeda.com/esports/can-get-camera-back-dying-content-warning)). 시 오브 시브즈는 배가 가라앉아도 통에 든 자원이 떠오르고, 선원은 가라앉은 자리의 물이나 가까운 섬에서 다시 난다 ([SoT wiki](https://seaofthieves.wiki.gg/wiki/Ships)). R.E.P.O.는 한 번 부딪힐 때 값의 일부만 깎는다. **추론:** 일부 손해가 독을 막는 지렛대다. 판이 살아남아야 무리가 범인을 놀리며 웃을 수 있다. 반대로 체인드 투게더 **(요소만)**처럼 체크포인트가 쉬움에만 있으면, 기본 난이도에서 한 사람의 추락은 모두가 멀리 되돌아가는 일이 된다. 장르에서 가장 센 탓의 지렛대이고 가장 화내기 쉬운 자리다.

괴롭힘을 막는 도구는 대개 투표였고, 낯선 사람과 함께일 때 그 투표가 남용됐다. 시 오브 시브즈는 선원이 투표로 한 사람을 감옥에 가두고 5분마다 다시 투표해 풀 수 있게 했다. 슬루프에는 감옥 대신 침상이 있고, 그 공략 기준으로 쫓아내기는 없다 ([Game8](https://game8.co/games/Sea-of-Thieves/archives/451242)). 출시 직후 플레이어들은 친구 자리를 맡으려고, 갑판에서 춤춘다고, 실수로 닻을 내렸다고, 마이크가 없다고 낯선 사람을 가뒀다 ([GamesBeat](https://gamesbeat.com/sea-of-thieves-players-are-immediately-throwing-strangers-in-the-brig/), [PC Gamer](https://pcgamer.com/we-locked-two-strangers-in-the-brig-in-sea-of-thieves-but-were-we-right-to-do-so)). Rare는 감옥을 말 안 듣는 선원 때문에 넣었고, 그 영향은 출시 전에 내다보기 어려웠다고 했다 ([MCV/DEVELOP](https://mcvuk.com/development-news/when-we-made-sea-of-thieves/)). 배를 스스로 가라앉히려면 선원 모두가 찬성해야 하고 ([SoT wiki](https://seaofthieves.wiki.gg/wiki/Ships)), Rare는 다른 플레이어를 괴롭히지 않고도 싸울 수 있게 AI 배를 넣었다 ([Xbox Wire](https://news.xbox.com/en-us/2023/03/20/miracle-on-the-sea-of-thieves/)). 리썰의 죽은 사람 투표는 버티는 생존자를 막고, PEAK의 Scoutmaster는 혼자 앞서 달리는 사람을 벌한다. 헬다이버즈 2 **(요소만)**에는 팀킬 신고가 있고, 공동체가 이름난 팀킬러를 공개 망신 줬다 ([Steam](https://steamcommunity.com/app/553850/discussions/0/6400272865046860538), [GamesRadar](https://gamesradar.com/helldivers-2-is-so-wholesome-that-a-single-notorious-team-killer-called-gantz-the-demon-is-being-put-on-blast-by-the-community)). **추론:** 투표로 벌하는 도구는 친구 넷 사이에서는 연극이고(친구를 5분 동안 감옥에), 낯선 사람 사이에서는 따돌림이다. 친구만 초대하는 게임은 공개 방이 못 쓰는 장난스러운 벌을 쓸 수 있다. 우리 게임이 그렇다(11 §1).

끄는 선택은 셋으로 갈린다. 딥 락은 난이도(아군 피해 10~70%)와 Friendly 특성(−50%)으로 규칙 안에 줄이는 길을 넣었고, 리썰과 R.E.P.O.는 공동체가 아군 사격을 끄는 모드를 만들었으며, Arrowhead는 원칙으로 거절하고 불만을 견딘다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Friendly), [GameSkinny](https://www.gameskinny.com/tips/lethal-company-mods-to-disable-friendly-fire-griefing/), [NoFriendlyFire](https://thunderstore.io/c/repo/p/PxntxrezStudio/NoFriendlyFire/), [Dexerto](https://www.dexerto.com/helldivers/helldivers-2-devs-turning-off-friendly-fire-break-essential-game-mechanic-2611370/)). **추론:** 규칙 안의 줄이는 길은 기본을 맵게 두면서 조심스러운 무리의 체면을 지킨다. 거절이 버티는 것은 헬다이버즈처럼 기다림이 0초에 가까울 때뿐이다. 마지막 장치는 말투다. Zeekerss는 리썰 컴퍼니를 "a game about laughing at death"라고 불렀고 ([Push To Talk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies)), Pilestedt는 아군 사격의 블랙 유머를, Kaman은 프렌드슬롭이라는 말을 훈장처럼 단다고 했다 ([Kotaku](https://kotaku.com/helldivers-2-friendly-fire-always-on-arrowhead-ps5-pc-1851329269), [Inverse](https://www.inverse.com/gaming/peak-steam-landcrab-friendslop-update-interview-nick-kaman-pc)). 휴먼 폴 플랫의 진지한 내레이션처럼 표정을 지운 말투가 실패를 망신이 아니라 웃음으로 읽게 한다 ([TheGamer](https://www.thegamer.com/human-fall-flat-interview-tomas-sakalauskas/)).

## 5. 혼자일 때: 돕는 기능은 대신하고 해치는 기능은 사라진다

혼자 할 때의 지원은 넓게 퍼져 있다. 딥 락 갤럭틱은 혼자일 때 드론 Bosco를 주고, Bosco는 임무마다 정해진 횟수만큼 쓰러진 플레이어를 체력 40%로 되살린다 ([DRG wiki](https://deeprockgalactic.wiki.gg/wiki/Health)). 시 오브 시브즈는 혼자 타는 슬루프를 만들었다. Preston은 혼자가 선원과 할 때보다 어렵지만 내놓는 것이 더 중요했다고 말했고, 망자의 배는 혼자면 15초, 넷이면 25초다 ([MCV/DEVELOP](https://mcvuk.com/development-news/when-we-made-sea-of-thieves/), [SoT wiki](https://seaofthieves.wiki.gg/wiki/Ferry_of_the_Damned)). PEAK는 산 사람이 아무도 없고 오래가는 상태가 무거우면 기절 시간을 10초로 줄이고, Scoutmaster는 여럿일 때만 나오며, 그를 부르는 나팔은 혼자일 때만 나온다고 한다(공략) ([PEAK wiki](https://peak.wiki.gg/wiki/Scouts), [Destructoid](https://www.destructoid.com/what-scoutmasters-bugle-does-in-peak-and-how-to-get-it/)). 헬다이버즈 2 **(요소만)**는 혼자면 표 5장이고 증원을 미리 걸어 둘 수 없다 ([Helldivers wiki](https://helldivers.wiki.gg/wiki/Reinforcement)). R.E.P.O.는 혼자서도 되지만 비어 보이고 난이도가 한 사람에 맞춰지지 않았다는 평을 받는다 ([Treat Your Geek](https://treatyourgeek.co.uk/r-e-p-o-chaos-fear-and-friendship-tested/), [repogame.wiki](https://repogame.wiki/guides/repo-review-buyers-guide.html)). 체인드 투게더 **(요소만)**는 상점 글에 혼자 또는 셋까지의 친구와 사슬로 묶여 한다고 적는다 ([Steam](https://store.steampowered.com/app/2567870/Chained_Together/)). 콘텐트 워닝 상점은 2~4인 온라인만, 파스모포비아 상점은 최대 4명을 적고, 메이지 아레나에는 1대1 콜로세움이 있다 ([Steam](https://store.steampowered.com/app/2881650/Content_Warning/), [Steam](https://store.steampowered.com/app/739630/Phasmophobia/), [Steam](https://store.steampowered.com/app/3716600/Mage_Arena/)). 휴먼 폴 플랫 **(요소만)**은 혼자 게임으로 시작해 멀티플레이를 넣은 뒤 폭발했다 ([TheGamer](https://www.thegamer.com/human-fall-flat-interview-tomas-sakalauskas/)).

| 친구가 해 주던 일 | 혼자일 때 | 게임 |
|---|---|---|
| 쓰러지면 되살린다 | 횟수가 정해진 드론이 40%로 되살린다 | 딥 락 갤럭틱 |
| 배를 함께 몬다 | 한 사람이 몰 수 있는 작은 배. 더 어렵다 | 시 오브 시브즈 |
| 업어서 시계를 멈춘다 | 상태가 무거우면 시계가 10초로 줄어든다 | PEAK |
| 무리를 떠난 사람을 벌한다 | 나오지 않는다 | PEAK |
| 목숨 표를 나눠 쓴다 | 5장, 미리 부르기 없음 | 헬다이버즈 2 (요소만) |
| 배에 남아 순간이동기를 누른다 | 대신할 것이 없다(추론) | 리썰 컴퍼니 |

**추론:** 혼자가 되는 게임은 친구의 **돕는 기능**에 친구가 아닌 대안을 두고(드론, 작은 배, 짧은 시계), 친구의 **해치는 기능**은 그냥 사라지게 둔다. 한 사람이 손잡이를 쥐는 장치는 혼자일 때 저절로 돌거나 없어야 한다. 리썰의 순간이동기가 혼자 할 때 쓸모없는 것은 혼자 하는 리썰이 약한 까닭의 하나다. 목소리에 반응하는 위협도 같다. 혼자 하는 사람은 말을 하지 않으니, 리썰의 개가 발소리도 듣듯 같은 규칙이 발소리와 물건 소리로도 돌아야 한다.

## 6. 퍼지는 클립의 모양: 잡담, 한 친구의 손, 끊기는 목소리, 탓하는 한 줄

이 장르는 광고가 아니라 클립으로 컸고, 만든 사람들도 그것을 노렸다. Zeekerss는 전작 It Steals의 예고편에 플레이어의 실제 반응 소리를 쓸 만큼 스트리머를 겨냥했다. 리썰 컴퍼니의 동시 접속은 입소문만으로 출시일(2023-10-23) 약 611명에서 일주일 뒤 약 3,200명, 이어 12,220명, 43,268명으로 늘었다 ([Push To Talk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies)). 2023년 11월에는 동시 접속 10만, 2024년 1월에는 1,000만 장 넘게 팔린 것으로 추산됐다 ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company)). Innersloth 공동 창업자 Forest Willard는 인디다운 덜컹거림과 일단 저질러 보고 결과를 맛보는 놀이를 스트리머와 시청자가 좋아한다고 봤고, 기사는 이 게임을 플레이어가 다시 말하고 싶어지는 이야기를 만드는 시스템이라고 불렀다 ([Push To Talk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies)). Naavik의 2026-08-09 분석은 화면에서 가장 웃긴 것이 친구의 행동이라고 하며, 근접 음성의 비명이 침묵으로 끊기는 클립 같은 것이 돈 들인 광고 없이 퍼진다고 썼다. Dear Passengers 예고편은 전제가 15초 만에 팔려서 약 4,500만 조회를 냈다고 한다. 같은 분석에서 프렌드슬롭 게임의 30일 잔존율은 평균 약 **3%**이고 매출은 거의 출시 무렵에 모이며, PEAK 플레이어의 **61%**가 R.E.P.O.도 했다 ([Naavik](https://naavik.co/digest/friendslop-disrupting-the-live-ops-status-quo/)).

다른 게임의 퍼진 순간도 같은 모양이다. 콘텐트 워닝은 친구를 찍는 것 자체를 목표로 삼았고, 24시간 무료로 약 620만 명이 받아 갔다 ([Steam](https://store.steampowered.com/app/2881650/Content_Warning/), [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning)). PEAK에서는 떨어지는 친구의 목소리가 멀어지는 것이 들린다 ([United Critics](https://www.united-critics.com/post/_peak)). 메이지 아레나는 수백만 조회의 틱톡 영상으로 컸다 ([Wikipedia](https://en.wikipedia.org/wiki/Mage_Arena)). 체인드 투게더 **(요소만)**는 스트리머 상을 받았고, 휴먼 폴 플랫 **(요소만)**은 큰 스트리머들이 찾아낸 뒤 터졌다 ([Wikipedia](https://en.wikipedia.org/wiki/Chained_Together), [TheGamer](https://www.thegamer.com/human-fall-flat-interview-tomas-sakalauskas/)). 리썰의 목소리 흉내 모드는 친구를 다시는 못 믿게 만든다는 기사로 퍼졌고 ([TechRadar](https://www.techradar.com/gaming/pc-gaming/lethal-company-has-a-new-mod-that-ensures-youll-never-trust-your-friends-again)), Arrowhead는 아군 사격 통계를 해마다 뉴스로 만든다 ([Space.com](https://www.space.com/entertainment/space-games/the-helldivers-2-annual-report-is-in-and-you-have-a-lot-of-friendly-fire-to-explain)). 클립 종류별 조회수 같은 1차 자료는 찾지 못했다. 아래 해부는 기사와 Naavik 분석에 기댄다.

**추론:** 퍼지는 클립은 짧고, 친구들의 평범한 잡담으로 시작해, 한 친구의 행동이 다른 친구에게 갑작스러운 몸의 재난이나 시스템의 재난을 일으키고, 소리로 끝난다. 침묵으로 끊기는 비명, 낭떠러지 아래로 멀어지는 목소리, 틀린 주문 발음이 그 소리다. 그 뒤에 탓하는 한 줄이 붙는다. 근접 음성이 클립의 엔진인 까닭은 재난의 소리를 게임 안의 소리로 만들기 때문이다. 당한 사람의 목소리가 그 순간 작아지고, 먹먹해지고, 끊긴다. 그래서 거리에 따른 줄어듦, 벽 너머의 먹먹함, 죽는 순간의 끊김은 전투만큼 공들여 맞출 값이다. 클립에는 원인과 피해자가 한 화면에 있어야 한다. 1인칭에서는 범인의 동작(발차기, 던진 단지, 놓친 밧줄)이 피해자나 셋째 친구의 화면에 잡혀야 하고, 죽은 사람의 카메라가 잠깐 살아 있어야 장면이 닫힌다. 30일 잔존율 3%는 이 장르가 출시 무렵의 클립으로 산다는 뜻이다. 첫 원정의 처음 30분 안에 이런 클립 하나가 나와야 한다.

## 7. 개발자는 웃음을 노렸다고 말하고, 평가는 혼자 할 때의 빈자리를 짚는다

### 의도: 죽음을 웃고, 플레이어를 보고, 잼에서 키웠다

의도를 밝힌 말은 세 갈래로 모인다. 첫째는 **죽음을 웃음으로 다루겠다는 말**이다. Zeekerss는 리썰 컴퍼니를 죽음을 보고 웃는 게임이라 부르며, 곧 돌아올 친구를 두고 일부러 크게 슬퍼하는 척하는 장면을 예로 든다 ([Push To Talk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies)). 업데이트는 외계 동물원에 몰래 들어가 동물을 모두 풀어 준 느낌이기를 바라고 ([PC Gamer](https://www.pcgamer.com/lethal-company-dev-thinking-updates-should-be-bigger-and-less-frequent-and-like-i-broke-into-an-alien-zoo/)), 무섭게만 만들던 전작들과 달리 무섭고 웃긴 것을 함께 노렸다고 썼다(Patreon, 검색 요약) ([Patreon](https://www.patreon.com/zeekerss/posts/looking-back-84963141)). Pilestedt는 헬다이버즈 2 **(요소만)**의 아군 사격을 믿을 만한 세계, 서로 이어지는 시스템, 싸우는 동안의 생각, 블랙 유머, 그리고 플레이어 하나하나가 세계 안에서 실제로 부딪히는 존재가 되는 것으로 설명했다 ([Kotaku](https://kotaku.com/helldivers-2-friendly-fire-always-on-arrowhead-ps5-pc-1851329269)). PEAK의 Nick Kaman은 프렌드슬롭이라는 말을 훈장처럼 단다고 했고, 친구와 장난치는 것이 좋은 일 아니냐고 되물었으며, 경쟁보다 느긋한 어울림을 골랐다 ([Inverse](https://www.inverse.com/gaming/peak-steam-landcrab-friendslop-update-interview-nick-kaman-pc)).

둘째는 **플레이어를 보고 고쳤다는 말**이다. 시 오브 시브즈의 원칙은 Players Creating Stories Together와 Tools Not Rules(규칙 말고 도구)다. 화면의 표시 대신 진짜 지도와 나침반을 준 것이 그 원칙이고, 초기 데모에서 Xbox 임원이 자기 선원을 배신하고 보물을 훔쳐 다른 배로 헤엄쳐 가 싸움을 건 일을 Rare는 계획하지 않았지만 도구가 허락했다. 스튜디오 대표 Craig Duncan은 해적은 역할이 정해져 있어서 좋았다고 했다 ([Xbox Wire](https://news.xbox.com/en-us/2023/03/20/miracle-on-the-sea-of-thieves/)). R.E.P.O.는 저택을 청소하며 Headman을 피해 숨는 혼자 게임으로 시작했고, 멀티플레이는 나중에 들어왔으며, 머리가 흐느적거리는 캐릭터를 보고 팀이 웃긴 게임이라고 확신했다. 리썰 컴퍼니에서 영감을 받지 않았다고 했고, 무료화나 유료 꾸미기 계획이 없다 ([PC Gamer](https://www.pcgamer.com/games/horror/repo-dev-says-it-wasnt-actually-inspired-by-lethal-company-and-started-as-a-singleplayer-cleaning-game-it-was-nice-but-far-from-what-repo-is-now/), [Yahoo/GamesRadar](https://tech.yahoo.com/gaming/articles/lets-just-fail-quickly-repo-142853084.html), [Yahoo/GamesRadar](https://tech.yahoo.com/gaming/articles/repo-dev-says-no-plans-174011044.html)). 휴먼 폴 플랫 **(요소만)**의 Sakalauskas는 멀티플레이를 처음엔 계획하지 않았고 요청이 많아 넣었다고 한다(검색 발췌) ([TheGamer](https://www.thegamer.com/multiplayer-human-fall-flat-sold-one-million-copies/), [Game Developer](https://www.gamedeveloper.com/business/-i-human-fall-flat-i-dev-credits-community-feedback-for-success)).

셋째는 **잼에서 키웠다는 말**이다. PEAK는 2025년 2월 서울에서 Aggro Crab 세 명과 Landfall 네 명이 4주 동안 모여 길 잃은 스카우트 이야기로 시작했고, 잼이 곧 게임이었으며, 바나나 껍질은 장난으로 늦게 넣었다. 예산은 20만 달러 아래였고 24시간에 10만 장, 약 일주일에 160만 장을 팔아 두 회사 모두 처음 몇 시간 만에 손익을 맞췄다. Kaman은 우정의 힘과, 친구 모두를 설득하기 쉬운 5달러 아래의 충동구매 가격을 꼽았다 ([Game Developer](https://www.gamedeveloper.com/production/how-co-op-climbing-hit-peak-achieved-2-million-sales-for-less-than-200-000-)). 콘텐트 워닝도 Landfall 다섯 명이 2024년 2~4월에 주로 서울 사내 잼에서 만들었고, 2024-04-01에 24시간 무료로 풀려 약 620만 명이 받았으며, 24시간 안에 동시 접속 20만을 넘고 4월 중순까지 무료분 밖으로 100만 장 넘게 팔렸다 ([Wikipedia](https://en.wikipedia.org/wiki/Content_Warning)). 메이지 아레나는 1인 개발자 jrsjams가 Unity로 만들어 2025-07-24에 앞서 해보기로 냈고, 버그가 많아 할인가로 출시했다 ([Wikipedia](https://en.wikipedia.org/wiki/Mage_Arena)).

말이 없는 곳도 적어 둔다. R.E.P.O.가 왜 깎인 값을 보여 주는지, 딥 락이 왜 아군 사격을 단계로 올리는지, 리썰이 왜 직원 평가를 다는지, 콘텐트 워닝이 왜 친구의 죽음에 조회수를 주는지, 파스모포비아가 왜 죽은 사람을 조용히 두는지를 설명한 개발자 말은 찾지 못했다. 이 문서의 해석은 모두 규칙에서 거꾸로 읽은 것이다.

### 평가: 다툼은 칭찬이고 빈자리는 불만이다

칭찬은 하나같이 친구끼리의 다툼을 가리킨다. R.E.P.O.는 깨지기 쉬운 꽃병을 누가 깼는지 다투게 되고, 손발이 안 맞는 친구와 가구를 나르는 것이 최고이며, 근접 음성이 도움이 되면서도 뜻밖에 웃기고, 친구와 시청자 앞에서 방송하기 딱 좋다는 평을 받았다 ([Respawn Inn](https://www.respawninn.co.uk/projects/repo-review)). 다른 리뷰는 꽃병이나 피아노 하나를 나르는 일이 재난이 되고, 친구를 실수로 치고, 겁에 질려 짐을 떨어뜨리는 순간을 꼽았다 ([Treat Your Geek](https://treatyourgeek.co.uk/r-e-p-o-chaos-fear-and-friendship-tested/)). PEAK는 서투름에 의한 배신과 엉뚱한 자리에 건 밧줄 탓하기(검색 발췌) ([PUG Empire](https://www.pugempire.com/blog/peak-review)), 실수로 친구를 밀어 떨어뜨림 ([GamingOnLinux](https://www.gamingonlinux.com/2025/07/co-op-climbing-game-peak-is-a-truly-great-time-with-friends/)), 가장 나쁜 순간에 떨어진 친구를 보고 웃음 ([Hopes Gaming](https://hopesgaming.com/peak-game-review/))으로 이야기된다. 리썰은 Rock, Paper, Shotgun의 기사 제목에서 앞뒤가 하나도 안 맞는 슬랩스틱 잔치로 불렸고 스트리머 어워즈 올해의 방송 게임을 받았다 ([Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company)). 헬다이버즈 2 **(요소만)**의 Eurogamer 리뷰 제목은 팀킬과 벌레 밟기의 짜릿함이었다 ([Wikipedia](https://en.wikipedia.org/wiki/Helldivers_2)). 메이지 아레나는 스팀 어워드 2025의 가장 혁신적인 게임플레이 후보에 올랐다 ([Wikipedia](https://en.wikipedia.org/wiki/Mage_Arena)).

불만은 혼자 할 때와 낯선 사람과 할 때에 모인다. R.E.P.O.는 혼자 하면 비어 보이고 난이도가 한 사람에 맞춰지지 않았으며, 맵이 되풀이되고 물리가 덜컹거린다는 불만을 받는다 ([repogame.wiki](https://repogame.wiki/guides/repo-review-buyers-guide.html), [OpenCritic](https://opencritic.com/glit/review/18190/r-e-p-o-)). 시 오브 시브즈는 감옥 남용을, 헬다이버즈 2 **(요소만)**는 몫을 두고 다투는 팀킬과 이름난 팀킬러를 기사로 남겼다. 딥 락에는 가장 착한 드워프 게임에 아군 사격 문제가 커진다는 기사 제목이 있다(본문 미확인) ([GamesRadar](https://gamesradar.com/the-worlds-most-wholesome-dwarf-game-apparently-has-a-massive-problem-with-friendly-fire-and-its-getting-worse)). 한 의견 기사는 시 오브 시브즈의 Tall Tales 이야기 임무가 도구 중심의 모래상자에서 짜인 이야기 쪽으로 옮겨 갔다고 본다 ([Escapist](https://www.escapistmagazine.com/after-a-year-of-tall-tales-sea-of-thieves-has-reimagined-video-game-storytelling/)).

## 8. 다음 게임에 바로 쓸 규칙, 수치, 검사 목록

대상은 1~4인 1인칭 협동, 서양 중세 판타지, 친구가 친구를 망치는 재미가 가운데인 게임이다. 판단 기준은 하나다. **친구 넷이 소리 지르고, 서로 탓하고, 끝나고 그 이야기를 하게 되는가.** 동사는 이미 있다. 근접 음성, 친구를 미는 발차기, 조준한 곳에 맞는 던지기, 다섯 칸의 무거운 짐, 함께 쓰는 밧줄, 래그돌 죽음, 아군 사격이다. 혼자서도 할 수 있어야 하고, 여럿이면 상호작용만 늘어난다. 이 장은 규칙을 먼저 놓고, 우리 기획에 이미 맞는 것과 더할 것을 가른 뒤, 첫 값과 검사 목록과 하지 않을 것으로 끝낸다. *(제안)*은 이 문서의 제안이고, **(디자이너)**는 기획 문서의 확정 규칙을 바꾸므로 디자이너가 정할 일이다. 기획 문서의 절은 2026-12-09에 다시 읽고 적었다.

### 8.1 열두 규칙

| # | 규칙 | 근거 | 우리 게임에서 |
|---|---|---|---|
| 1 | **한 명이 쥐고 다른 한 명이 치른다.** 새 장치마다 누가 정하고 누가 치르는지 한 줄로 적는다. 둘이 같으면 친구를 망치는 장치가 아니다 | 리썰 순간이동기와 조기 출발 투표, PEAK 밧줄과 손, 헬다이버즈 폭격(요소만) | 큰 석궁을 쏘는 사람과 뒤에 선 사람, 나팔에 외치는 사람과 짐칸에 선 사람, 종을 치는 사람과 감옥 전체, 밧줄 비탈에서 당기는 사람과 매달린 사람 |
| 2 | **망치는 것은 실패한 도움이다.** 돕는 동작마다 실패하면 친구를 해치는 면이 하나 있다 | PEAK, R.E.P.O. 함께 나르기, 휴먼 폴 플랫(요소만) | 던져 준 물건은 받는 사람의 칸이 차 있으면 맞고 떨어진다(04 §2.0). 두더지의 코를 차서 친구를 구하면 내가 다음이다(20 §3.3, 제안) |
| 3 | **손해는 일부이고, 그 순간에 보인다.** 한 사람의 한 번 실수로 원정을 통째로 잃지 않는다 | R.E.P.O. 깎인 값, 딥 락 25%, 리썰 한 명만 타도 지킴 | 깨지기 쉬운 짐 10/25%, 죽으면 칸의 짐만 잃음, 한 명이라도 살아 나오면 마차 짐칸은 지킴 |
| 4 | **아무것도 못 하는 시간은 60초 아래.** 넘으면 할 일을 준다 | 시 오브 시브즈 15~25초, PEAK 60초, R.E.P.O. 머리 배터리 | 쓰러짐은 30초 안에 끝나고, 잡힌 사람은 말을 한다. 넘는 것은 죽은 사람(8.3의 1)과 혼자 거인 품에 안긴 사람(8.3의 3)이다 |
| 5 | **되살리기는 몸으로 하는 심부름이다.** 값은 시간, 손, 무게로 치른다 | R.E.P.O. 머리, PEAK 업기, 딥 락 6초 | E 길게로 끌기, 응급처치, 클레릭의 뺨 때려 깨우기, 마차 그물 침대 |
| 6 | **게임은 범인을 글로 적지 않는다.** 원인을 보여 주고 이름은 입이 말한다 | R.E.P.O., 리썰 직원 평가, 헬다이버즈 오지목(요소만) | 래그돌은 숨을 끊은 타격의 방향으로 날아간다. 친구가 준 피해는 그 친구의 주사위 색이다(04 §3.5). 맞은 해골은 때린 사람을 기억한다 |
| 7 | **무리를 떠난 사람은 세상이 벌한다.** 친구가 친구를 단속할 필요가 없게 한다 | PEAK Scoutmaster, 리썰 투표 | 위협은 혼자 떨어진 사람을 노린다(10 §10.7). 감옥의 위협 넷에도 넓힌다(8.3의 5) |
| 8 | **목소리를 듣는 위협은 하나둘, 정해진 상태에서만, 크기로만.** 말하기는 핵심 놀이다 | 리썰 눈 없는 개, 파스모 사냥 중 9~10m | 보통 말은 경계하거나 쫓는 몬스터만 6m에서 듣는다(11 §2.2). 거인은 큰 목소리에만 뒤척인다(18 §7.1) |
| 9 | **아군 사격은 켜 두고 다이얼로 조절한다.** 미는 것은 피해 0, 넓은 피해는 무겁게 | 딥 락 0.1~0.7과 Friendly, 시 오브 시브즈 대포알, 헬다이버즈(요소만) | 100/50/0%, 기본 50%. 발차기와 큰 석궁 반동은 피해가 없다 |
| 10 | **혼자일 때 돕는 기능은 대신하고, 해치는 기능은 사라진다** | 딥 락 Bosco, 시 오브 시브즈 슬루프, PEAK 10초 | 관에 갇힌 혼자 남은 사람은 한 번 차고 나온다(18 §7.2). 큰 석궁은 혼자 20초에 장전한다. 견습 클레릭과 짐꾼(09 §7.2). 거인 품에는 아직 길이 없다(8.3의 3) |
| 11 | **빼앗아 얻는 이익과 처벌은 친구 방에서만 연극이다** | 헬다이버즈 자원 다툼(요소만), 시 오브 시브즈 감옥 | 친구 초대로만 연다(11 §1). 그래서 죽은 친구의 짐을 주운 사람이 갖는 규칙(11 §3.1)이 도둑질이 아니라 좋은 다툼이 된다 |
| 12 | **클립의 모양을 설계한다.** 잡담, 한 친구의 동작, 다른 친구의 몸의 재난, 멀어지거나 끊기는 목소리, 탓하는 한 줄 | Naavik, PEAK의 멀어지는 목소리, 리썰 | 목소리의 줄어듦, 벽과 문의 먹먹함, 쓰러진 목소리의 끊김(`spatial.states.down`), 죽는 순간의 카메라(8.3의 2) |

### 8.2 우리 기획에 이미 맞는 것

연구한 꼴의 대부분이 이미 기획에 있고, 몇은 연구한 게임보다 한 걸음 더 나갔다. 아래는 고치지 말고 지킬 것이다.

| 갈래 | 우리 기획 | 같은 꼴 |
|---|---|---|
| 위협의 짜임 | 이길 수 없는 위협 넷은 저마다 하지 말아야 할 것이 하나씩 있고, 친구가 그것을 망친다. 잡힌 사람은 바로 죽지 않고 말을 한다(18 §7) | 이 문서의 결론 그대로. 잡힌 사람의 말은 PEAK 유령과 R.E.P.O. 머리가 하던 일을 죽기 전에 한다 |
| 친구가 꺼내 준다 | 거인 품의 친구는 둘이 조용히 4초, 한 명이면 8초 당기거나 해골을 차 넣어 바꾼다. 관 속 친구는 관을 차서 복도로 밀고 간다. 쥐 떼에 늦은 친구는 손을 내밀어 건진다. 돌팔이는 차면 톱을 떨어뜨린다(18 §7). 장산범에게 끌려가는 친구는 6초 안에 한 대 치면 풀린다(07 §14.2) | PEAK의 손과 60초 창, 시 오브 시브즈의 "혼자도 되지만 함께면 빠르다" |
| 친구가 망친다 | 쥐 떼가 오면 좁은 가구 위에서 서로 밀고, 차면 떨어진다(18 §7.3). 장의사는 10초 가만히 있는 사람을 시체로 치고, 쓰러진 친구도 시체다(18 §7.2). 두더지는 놀라서 뛴 사람이 다음이고, 다 같이 뛰면 전멸한다(20 §3.3) | PEAK의 밀어 떨어뜨리기, 파스모의 사냥 중 목소리 |
| 아군 사격 | 로비 설정 100/50/0%, 기본 50%, 첫 원정부터 같다. 주문과 던진 물건도 같은 비율이고, 무기 기술 효과는 친구에게 안 걸린다. 친구끼리 해치는 것은 범죄가 아니다(04 §10) | 딥 락 다이얼. 리썰과 R.E.P.O.의 끄는 모드를 규칙 안으로 |
| 미는 아군 사격 | 발차기는 친구에게 그대로 걸리고 피해가 없다. 벽에 박히면 1d6, 차인 사람은 2초 동안 다시 안 차이고, 든 것이 날아간다(04 §3.12, `kick`) | 시 오브 시브즈 대포알 |
| 불러서 떨어지는 피해 | 큰 석궁: 뒤에 선 친구는 반동에 나가떨어지고(피해 없음) 난간 옆이면 마차 밖으로 떨어진다. 말이 5초 날뛴다(18 §11.1) | 헬다이버즈 폭격(요소만) |
| 목소리로 친구를 망침 | 마부의 나팔에 크게 외치면 마차가 휘청해 짐칸에 선 사람이 모두 넘어진다(18 §12). 거인은 운동장의 큰 목소리에 뒤척이고, 안긴 사람이 큰 소리를 내면 꽉 안는다(18 §7.1) | 파스모의 이름 부르기 |
| 친구를 물건처럼 | 종이 울려 쇠문이 떨어질 때 식탁, 통, 동료를 밑에 끼우면 열린 채로 있고, 깔린 사람은 다치지 않는다(18 §5). 밧줄 비탈은 한 명이 밧줄을 매고 미끄러져 들어가고 나머지가 당긴다(디자이너 구상, 2026-12-08) | 휴먼 폴 플랫의 잡고 끌기(요소만), PEAK의 받쳐 주기 |
| 깨지기 쉬운 짐 | 사람에 부딪히기만 해도 10%, 보통 25%, 큼은 깨짐 또는 흠집 50%. 그 자리에 손실 표시가 뜨고, 잃은 값이 클수록 소리가 +3/+6/+9m 커진다(06 §5.13). 같은 물건을 둘이 잡으면 근력을 더한다(11 §6) | R.E.P.O.에 "손실이 소리가 되어 몬스터를 부른다"를 더한 판 |
| 남의 것 채 가기 | 뿅 파밍으로 튀어나온 물건은 친구 눈에도 보이고 채 갈 수 있다(18 §9). 죽은 친구의 짐은 주운 사람 것이고, 돌아온 사람은 돌려받기 요청을 보낸다(11 §3.1) | 리썰의 시체 회수, PEAK의 배낭 꺼내기 |
| 함께 쓰는 돈과 시간 | 금고는 파티가 함께 쓰고, 30gp 넘는 지출은 동료 한 명이 승인한다. 혼자면 승인이 없다(11 §6). 소란은 숨은 값이고 선을 넘을 때 쿵이 울린다(18 §6). 18 §0의 요약대로 언제 그만 나갈지를 다툰다 | 리썰의 할당량과 자정, 파스모의 공동 정신력 |
| 근접 음성 | 10m까지 그대로, 20m에서 0, 벽 하나 절반, 닫힌 문 30%(11 §2.1). 쓰러진 사람의 목소리는 먹먹하고 끊긴다(`spatial.states.down`). 관 속 목소리는 먹먹하게 새어 나온다(18 §7.2). 두더지 창고에 갇힌 친구는 위치 표시 없이 목소리로만 찾는다(20 §3.3) | 파스모 지역 음성 20m, PEAK의 멀어지는 목소리 |
| 목소리를 듣는 위협 | 보통 말은 경계하거나 쫓는 몬스터만 6m에서, 외침은 15m에서 듣는다(11 §2.2). 두더지는 말소리를 못 느낀다(20 §3.1, 제안) | 파스모의 사냥 중에만, 리썰의 개 하나 |
| 목소리 흉내 | 장산범이 이번 원정의 말 토막으로 부르고, 각자 끌 수 있다. 토막은 메모리에만 두고 원정이 끝나면 지운다. 늦는 메아리도 같다. 말의 뜻은 듣지 않는다(11 §2.6) | 리썰의 Skinwalkers 모드(1,500만 회)를 기본 게임에, 개인정보 끄기와 함께 |
| 쓰러짐 | 사망 내성이 6초마다 저절로 굴러가 늦어도 30초 안에 일어나거나 죽는다. 응급처치면 바로 일어나고, E 길게로 끈다(03 §5). 클레릭은 뺨을 때려 깨우고, 멀쩡한 친구를 때리면 그냥 아프고 웃기다(18 §10). 마차 그물 침대에서는 굴리지 않는다(18 §11) | PEAK 60초 창, 딥 락 6초. PEAK식 "업으면 멈춤"을 던전 안 끌기로 넓힐 필요는 작다. 우리 내성은 30초 안에 끝나고 절반쯤은 저절로 일어난다 |
| 죽음의 값 | 칸의 짐만 시체 자리에 떨어지고 장착은 남는다(11 §3.1). 부활 벌금은 1인 입장료다(10 §7.1). 모두 쓰러지기만 하면 가방은 잃어도 마차 짐칸은 지킨다. 모두 죽어야 짐칸을 잃고, 공터에 한 명이 남아 있으면 그래도 산다(15 §3.1) | 리썰 시체 회수와 배 지킴이, 딥 락 "한 명이면 성공" |
| 죽음의 빈도 | 누가 죽었다는 이야기는 원정 두세 번에 한 번, 런을 끝내는 전멸은 열 번에 한 번(10 §10.7) | 리썰 |
| 혼자 떨어진 사람 | 위협은 혼자 떨어진 사람과 말이 많은 파티를 노린다(10 §10.7). 소매치기 고블린(08 §8.9.5), 장산범(07 §14.2), 원한 품은 고용 동료(09 §7.5.6)가 그렇게 고른다 | PEAK Scoutmaster |
| 세상이 기억하는 탓 | 맞은 해골은 때린 사람을 원정 내내 잊지 않는다(18 §5). 결투에서 도망친 기사는 다음 원정에 비겁했던 사람의 이름을 부른다(18 §13.1). 고용 동료는 세 번 때리거나 두고 도망친 사람에게 원한을 품는다(09 §7.5.6) | 리썰 직원 평가의 놀림을 세상의 반응으로 |
| 친구 방 | 친구 초대와 초대 코드로만 들어온다. 공개 방은 없다(11 §1) | 시 오브 시브즈의 감옥 남용과 헬다이버즈의 팀킬 다툼이 난 자리를 처음부터 막았다 |
| 혼자의 대안 | 견습 클레릭(응급처치, 치유의 말 2번)과 짐꾼(쓰러진 파티원을 끌어 옴)(09 §7.2). 관에 갇힌 혼자 남은 사람은 15초 차서 한 번 나온다(18 §7.2). 큰 석궁은 혼자 20초(18 §11.1) | 딥 락 Bosco, 시 오브 시브즈 슬루프 |

가장 앞선 것은 18 §7의 짜임이다. 연구한 게임들은 "잡히면 죽는다, 죽은 뒤에 할 일을 준다"의 순서로 풀었는데, 감옥의 위협은 잡힌 사람을 죽이지 않고 말하게 두고 친구가 꺼내게 한다. 망신의 순간(거인의 베개가 된 친구, 관 속에서 먹먹하게 외치는 친구)이 길어지고, 그동안 당한 사람이 계속 말싸움에 낀다. 6장의 클립 해부로 보면 "멀어지거나 끊기는 목소리" 자리에 "갇혀서 계속 들리는 목소리"를 놓은 것이다. 이 짜임은 새 위협을 만들 때마다 지킬 틀이다.

### 8.3 더할 것 여섯

**1. 죽은 사람에게 목소리가 아닌 소리 하나 (디자이너, 11 §3을 바꾼다).** 지금 죽은 사람은 남은 원정 내내 관전하고, 죽은 사람끼리만 말한다(11 §3, 18 §15). 산 사람에게 닿던 두 길인 시체와 대화(60초)와 소생은 마법 단순화로 보류다(02 §8.3). 10 §10.7은 누가 죽는 원정을 두세 번에 한 번으로 잡았으니, 이 기다림은 드문 일이 아니다. 연구한 게임 가운데 판 전체를 관전하게 한 둘(리썰, 파스모포비아)은 죽은 사람에게 투표나 물건 던지기를 줬고, R.E.P.O.도 출시 뒤 머리 배터리를 더했다(2.7절). 우리는 죽은 사람의 목소리를 산 사람에게 들려줄 수 없다. 죽은 친구의 목소리가 들리면 장산범이라는 것이 장산범의 단서이기 때문이다(11 §2.6, 07 §14.2). 그래서 손잡이는 소리여야 하되 목소리가 아니어야 한다. *(제안)* 관전이 시작되면 죽은 사람은 **덜컹** 하나를 쥔다. 시체 자리에 떨어졌거나 친구의 칸에 들어간 **제 물건 하나**를 덜컹 소리 나게 흔든다. 반경은 06 §5.13의 가장 작은 손실 소리와 같은 3m이고, 20초에 한 번이며, 근처 해골과 몬스터는 듣지만 소란에는 넣지 않는다. 돕는 데 쓰면 "내 시체와 짐이 여기 있다"는 신호이고, 망치는 데 쓰면 내 짐을 주워 간 친구의 칸에서 덜컹여 해골을 부른다. 한 명(죽은 사람)이 쥐고 다른 한 명(주운 친구)이 치르는 꼴이고, 11 §3.1의 "주운 사람이 갖는다"와 맞물려 탐욕과 우정을 부딪치게 한다. 11 §2.6은 관전자가 장산범을 보고도 경고할 수 없다고 정했으니, **장산범의 부름이 들리는 동안과 그 뒤 대답 창 5초에는 덜컹이 나지 않는다.** 산 사람 쪽에서는 아무 일도 일어나지 않으므로 새 단서가 생기지 않는다. 앞선 꼴은 R.E.P.O.의 머리 배터리와 파스모포비아의 물건 던지기이고, 우리 것은 "제 물건만, 소리만"으로 좁혔다. 18 §15가 뺀 "해골로 일어나 다시 하기"보다 훨씬 작다. 혼자일 때는 죽으면 원정이 끝나므로 기다림이 없다(10 §10.7).

**2. 죽는 순간 카메라가 2초 머문다 *(제안)*.** 11 §3은 관전의 기본 시점을 산 동료 주위를 도는 3인칭 궤도로 정했고, 언제 넘어가는지는 적지 않았다. 넘어가기 전에 2초 동안 카메라를 죽은 사람의 몸에 붙여 래그돌을 따라가게 한다. 1인칭은 범인과 피해자를 한 화면에 잡지 못하니(2.8절) 이 2초가 "누가 날 찼냐"를 보여 주고, 클립의 끝을 닫는다(6장). 래그돌은 `ragdoll.max_s` 4초 안에 잠드니 2초면 날아가는 몸이 보인다. 시험 범위는 1~3초다.

**3. 혼자 남으면 거인 품에서 한 번 빠져나온다 *(제안)*.** 여럿이면 친구가 4~8초에 꺼내 주지만(18 §7.1), 혼자 남은 사람이 빠져나올 길은 문서에 없다. 지금 코드는 90초 뒤에 거인이 저절로 놓는다(`giant.hug_s`, 문서에 없는 값). 혼자 하는 사람에게 이 90초는 아무것도 못 하는 시간이고, 규칙 4의 60초를 넘는다. 관에는 이미 같은 빈칸을 메운 추천이 있다. 혼자 남은 사람은 관 뚜껑을 15초 눌러 차서 한 번 나온다(18 §7.2, §17의 4). 같은 꼴로, 혼자 남은 사람은 조용히 8초 버둥거려 거인 품에서 한 번 빠져나온다. 8초는 친구 한 명이 당기는 시간과 같다. 버둥거리는 동안 큰 소리를 내면 꽉 안기는 규칙(18 §7.1)은 그대로라, 혼자서도 "조용히"가 기술로 남는다.

**4. 밧줄은 끌림을 두고 잃는 것을 막는다 *(제안, 밧줄을 만들 때)*.** 밧줄은 마차에 하나 싣는 파티의 주요 도구로 정했고, 디자이너는 한 명이 밧줄을 매고 미끄러져 들어가면 나머지가 당기는 밧줄 비탈을 프렌드슬롭의 맛 그대로라고 했다(2026-12-08). 규칙은 아직 기획 문서에 없다. 20 §0은 밧줄을 "모든 장소에서 쓰는 것"으로만 적는다. 지금까지 반대 없이 지나간 제안은 손으로 던지는 갈고리, 가벼운 쪽이 끌려감, 창살과 고리와 들보와 난간과 몸에는 걸리고 매끈한 돌에는 안 걸림, 당기는 동안 두 손이 바쁨, 다섯 칸 가운데 하나를 차지함이다. 연구에서 더할 것은 셋이다. 첫째, 묶인 사람이 떨어지면 줄 길이에서 멈춘다. 쥔 사람이 더 가벼우면 가장자리로 끌려가되(체인드 투게더의 끌림), 둘 다 멀리 되돌아가지는 않는다(체인드 투게더의 반면교사). 둘째, 걸어 둔 밧줄은 모두가 쓰는 길이 되고, 건 사람이 그 길의 주인이 된다. 매끈한 돌에서 미끄러지면 건 사람 탓이다(PEAK의 밧줄 자리 탓하기). 셋째, 혼자일 때는 쇠고리에 매고 천천히 두 손으로 오른다(이미 낸 제안). 첫 값은 길이 15m(06의 상점 밧줄과 같다), 거는 시간 2초(PEAK)로 둔다.

**5. 감옥의 위협 넷도 혼자인 사람부터 고른다 *(제안)*.** 위협이 혼자 떨어진 사람을 노린다는 줄은 이미 있다(10 §10.7, 8.2절). 18 §7의 위협 넷은 저마다의 조건으로 표적을 고른다. 거인은 소리와 움직임, 장의사는 10초 가만히 있는 사람, 돌팔이는 다치거나 헐떡이는 사람이다. 조건에 맞는 사람이 여럿이면 **혼자인 사람**을 먼저 고르게 한다. "혼자"는 09 §7.5.6의 원한 규칙을 그대로 쓴다. 12m 안에서 그 사람을 보고 있는 파티원이 없으면 혼자다. PEAK의 200~400m는 산 위의 값이라 감옥에는 맞지 않는다. 여럿일 때만 쓴다. 혼자 하는 사람은 언제나 혼자이기 때문이다(09 §7.5.6이 45초를 기다리게 한 것도 같은 까닭이다).

**6. 끝난 뒤의 놀림은 물건으로 *(제안, 낮음)*.** 리썰의 직원 평가처럼 이번 원정에서 일어난 일로 한 사람마다 놀림을 하나 단다. 가장 많이 찬 사람, 가장 많이 깨뜨린 사람, 업혀 나온 사람, 남의 짐으로 부자가 된 사람 같은 것이고, 게임에는 아무 영향이 없다. 우리는 글을 읽게 하지 않으니 글 대신 물건으로 단다. 마차 난간에는 이미 쓰러뜨린 큰 것의 뿔, 이빨, 투구가 걸리니(18 §11), 그 옆에 깨뜨린 사람의 금 간 단지, 업혀 나온 사람의 들것 조각을 거는 식이다. 죄를 묻지 않고 행동을 놀린다(3장). 해골과 기사가 범인을 기억하는 것(18 §5, §13.1)이 이미 같은 일을 세상 안에서 하므로 우선은 낮다.

### 8.4 첫 값

| 항목 | 우리 값 | 근거 게임의 값 | 판단 |
|---|---|---|---|
| 아군 피해 기본 | 50%, 로비에서 0/50/100%(04 §10) | 딥 락 10~70%(위험 단계), 헬다이버즈 100%(요소만) | 그대로 |
| 발차기 | 피해 0, 벽에 박히면 1d6, 차인 뒤 2초 면역(`kick`) | 시 오브 시브즈 대포알: 밀기만 | 그대로 |
| 깨지기 쉬운 짐 | 약함 10%, 보통 25%, 큼은 깨짐 또는 50%(06 §5.13) | R.E.P.O. 충격마다 일부(공식 미공개) | 그대로 |
| 손실 소리 | 한 번에 1/10/100gp 이상 잃으면 +3/+6/+9m(06 §5.13) | R.E.P.O. 깨지는 소리를 듣는 몬스터(공략 하나) | 그대로 |
| 근접 음성 | 10m까지 그대로, 20m에서 0(11 §2.1) | 파스모 지역 음성 20m | 그대로 |
| 보통 말을 듣는 거리 | 6m, 경계하거나 쫓는 몬스터만(11 §2.2) | 파스모 사냥 중 9~10m, 요괴 2.5m | 그대로. 가까이서만 듣는 위협을 새로 만들면 2~3m |
| 목소리를 듣는 위협의 수 | 몬스터는 상태(경계, 추적)로 묶고, 흉내는 장산범과 메아리뿐 | 리썰 개 하나 | 맵마다 1~2를 넘기지 않는다 |
| 쓰러진 뒤 결판 | 6초마다 한 번, 늦어도 30초(03 §5) | PEAK 60초 | 그대로 |
| 친구가 꺼내는 시간 | 장산범 6초 안에 한 대(07 §14.2), 거인 둘 4초·한 명 8초(18 §7.1), 관 못 빼기 8초(18 §7.2) | 딥 락 되살리기 6초 | 그대로 |
| 함께면 빠르다 | 큰 석궁 장전 둘 8초·혼자 20초(18 §11.1), 거인 둘 4초·한 명 8초(18 §7.1) | 시 오브 시브즈 닻 | 그대로. 새 손잡이도 둘이면 절반쯤을 첫 값으로 |
| 죽은 뒤 기다림 | 남은 원정 내내 | 시 오브 시브즈 15~25초, 헬다이버즈 0초, PEAK 유령 | 8.3의 1로 할 일을 준다 |
| 죽은 사람의 덜컹 | (제안) 20초에 한 번, 3m, 소란 0, 장산범의 부름과 대답 창에는 나지 않음 | R.E.P.O. 머리 배터리(값 미공개), 파스모 물건 던지기 | 시험 범위 10~30초, 3~6m |
| 죽은 뒤 카메라 | (제안) 2초 | 없음. 1인칭의 탓과 클립을 위해 | 시험 범위 1~3초 |
| 혼자 안긴 시간 | 지금 90초(`giant.hug_s`) | 규칙 4의 60초 | (제안) 조용히 8초 버둥거려 한 번 빠진다 |
| 혼자인 사람 | 12m 안에서 보는 파티원 없음(09 §7.5.6) | PEAK 200~400m(산 위) | 위협 넷에도 쓴다(8.3의 5). 시험 범위 8~20m |
| 밧줄 | (제안) 15m, 거는 시간 2초 | PEAK 12.5m(한 번에 0.75~10m), 2초 | 길이는 06의 상점 밧줄과 같게 |
| 부활 벌금 | 죽은 사람마다 1인 입장료(10 §7.1) | 리썰 시체 벌금(출처마다 0~20%) | 그대로 |
| 짐칸을 잃는 조건 | 모두 죽을 때만(15 §3.1) | 리썰: 산 사람이 아무도 안 타면 전부 | 그대로 |

### 8.5 검사 목록

새 장치나 위협을 낼 때, 그리고 시험 판을 본 뒤에 하나씩 확인한다.

**장치**
- [ ] 누가 정하고 누가 치르는지 한 줄로 적었고, 둘이 다르다.
- [ ] 웃기는 쪽은 실패한 도움이다. 처음부터 해치려고 쓰는 길만 있는 장치가 아니다.
- [ ] 이미 있는 동사(발차기, 던지기, 칸, 밧줄, 목소리, 빛, 문)로 일어난다. 새 버튼이 없다.
- [ ] 서양 중세 판타지의 물건과 생물로 보이고, 짐, 발차기, 모자, 해골, 문, 빛, 목소리 가운데 둘 이상과 얽힌다.
- [ ] 리썰 컴퍼니나 R.E.P.O.의 장치를 이름만 바꾼 것이 아니다. 먼저 나온 게임을 찾아봤다.
- [ ] 위협이면 하지 말아야 할 것 하나와 친구가 그것을 망치는 길 하나가 있고, 잡힌 사람은 바로 죽지 않고 말을 한다(18 §7의 짜임).

**탓**
- [ ] 3초 안에, 글 없이, 원인이 몸과 소리로 보인다(래그돌 방향, 깨지는 소리, 밧줄, 반동, 쿵).
- [ ] 1인칭에서도 보인다. 당한 사람이나 셋째 친구의 화면에 원인과 결과가 한 번에 잡힌다.
- [ ] 게임이 범인의 이름을 글로 적지 않는다. 기억은 세상이 한다(해골, 기사, 고용 동료).

**손해**
- [ ] 손해는 일부다. 한 사람의 한 번 실수로 원정 전체를 잃지 않는다.
- [ ] 당한 사람이 아무것도 못 하는 시간이 60초를 넘지 않는다. 넘으면 할 일이 있다. 혼자일 때도 잰다.
- [ ] 같은 사람을 되풀이해 괴롭힐 수 없다(차인 뒤 2초 면역 같은 틈이 있다).
- [ ] 처벌이나 빼앗기가 있으면, 친구 방이라서 괜찮은 것인지 적어 둔다(11 §1).

**혼자**
- [ ] 혼자일 때 이 장치가 사라지거나 세상 물건과 고용 동료가 대신한다. 혼자여서 막히거나 텅 비지 않는다.
- [ ] 목소리로 움직이는 것은 혼자일 때 발소리와 물건 소리로 같은 규칙이 돈다.

**클립**
- [ ] 15초 안에 잡담, 한 친구의 동작, 다른 친구의 몸의 재난, 멀어지거나 끊기거나 갇힌 목소리, 탓하는 한 줄이 나올 수 있다.
- [ ] 친구 넷이 소리 지르고, 서로 탓하고, 끝나고 그 이야기를 한다. 시험 판을 녹화해 처음 보는 사람에게 보여 주고 판단한다.

**자동 테스트로 걸 것**
- [ ] 혼자 판에서 둘이 필요한 손잡이(큰 석궁 장전, 관에서 나오기, 거인 품, 밧줄로 오르기)가 더 느리게라도 끝까지 된다.
- [ ] 아군 피해 0%에서도 발차기와 큰 석궁 반동은 사람을 민다. 피해만 없다.
- [ ] 죽은 사람의 목소리는 산 사람에게 0으로 들린다.
- [ ] 한 명이라도 살아 나오거나 모두 쓰러지기만 하면 마차 짐칸이 남는다. 모두 죽으면 사라진다.
- [ ] (8.3의 1을 넣으면) 죽은 사람의 덜컹은 소란을 바꾸지 않고, 장산범의 부름과 대답 창 동안에는 나지 않는다.

### 8.6 하지 않을 것

| 하지 않을 것 | 까닭 |
|---|---|
| 리썰의 순간이동기를 이름만 바꿔 넣기 | 디자이너가 무작위 순간 이동을 리썰 컴퍼니의 장치라며 뺐다(08 §8.9.7). 옮길 것은 "구조의 값을 구조받은 사람이 치른다"는 꼴뿐이다 |
| 죽은 사람의 목소리를 산 사람에게 들려주기(PEAK식 유령) | 장산범의 단서가 깨진다(11 §2.6, 07 §14.2). 그 예외였던 시체와 대화(60초)도 지금 보류다(02 §8.3) |
| 새 목소리 흉내 위협, 친구인 척하는 위협 | 장산범과 늦는 메아리가 그 자리를 쓴다. 18 §7.5에서 둘 다 뺐다(2026-12-08) |
| 말의 뜻을 알아듣는 입력(메이지 아레나식 주문) | 게임은 목소리 크기만 재고 음성 인식은 쓰지 않는다(11 §2.6). 새 애드온이라 디자이너에게 먼저 묻는다 |
| 모든 몬스터가 보통 말소리를 듣게 하기 | 말하기는 핵심 놀이다. 지금 규칙(경계하거나 쫓는 몬스터만)이 맞다 |
| 한 사람의 실수 하나로 짐칸까지 잃게 하기 | 리썰의 "아무도 안 타면 전부"와 체인드 투게더의 먼 되돌아가기는 탓은 세지만 화를 부른다. 지금 규칙(모두 죽어야 짐칸을 잃는다)을 지킨다 |
| 공개 방 | 처벌, 주운 사람이 갖기, 피해 숫자의 색은 친구 사이라서 연극이다. 11 §1이 지금은 막았고, 공개 방을 열게 되면 이 셋을 다시 본다 |
| "X가 Y를 죽였다"는 글 | 가끔 틀리고, 복수를 부르고, 글을 읽게 한다. 원인은 몸과 소리로 보인다 |
| 죽은 사람의 손잡이를 소란에 넣기 | 죽은 사람이 원정 전체를 망치게 된다. 근처 몬스터만 듣게 한다 |

## 9. 아직 모르는 것

| 게임 | 확인하지 못한 것 |
|---|---|
| 리썰 컴퍼니 | 순간이동기 재사용 대기, 죽음 벌금(출처끼리 어긋남), 할당량 공식, 삽 피해와 체력, 근접 음성과 죽은 사람 투표에 대한 Zeekerss의 직접 설명. Fandom, TV Tropes, Patreon은 자동 접근을 막았다 |
| R.E.P.O. | 충격 하나당 손실 공식과 단계, 총이 친구를 다치게 하는지, 되살리는 곳(트럭 대 쓰지 않은 추출 지점)과 되살린 체력, 머리 배터리 수치, 값을 보여 주는 까닭에 대한 개발사 말 |
| PEAK | 낙하 피해, 스태미나 크기, 남이 밧줄을 끊거나 걷을 수 있는지, 다이너마이트 같은 물건의 아군 피해, Scoutmaster의 목적에 대한 공식 설명(거리 값도 공략마다 다름) |
| 콘텐트 워닝 | 친구의 죽음에 조회수를 주는 까닭에 대한 Landfall의 말, 지금 혼자 할 수 있는지 |
| 파스모포비아 | 목소리 인식과 조용한 죽은 사람을 고른 까닭, 사냥이 무리 평균 정신력인지 건물 안 사람만인지(공식 확인 없음), Resonance 원문 패치 노트 |
| 시 오브 시브즈 | 쓰러짐과 되살리기, 가라앉을 때 통이 아닌 보물의 행방, 지금의 감옥 시간 제한과 쫓아내기 |
| 딥 락 갤럭틱 | 아군 사격에 대한 개발사 말, 남겨진 드워프의 보상, 쏜 사람을 알리는지, 폭발물 범위 피해(어긋남) |
| 헬다이버즈 2 (요소만) | PlayStation Blog 원문 인터뷰, 포드 피해와 착륙 시간, 죽음 메시지가 범인을 늘 맞게 찍는지 |
| 메이지 아레나 | 팀원끼리 주문 피해, 옆 사람 목소리가 내 주문을 쏘는지, 개발자 인터뷰 |
| 체인드 투게더 (요소만) | 사슬 길이, 보통 난이도의 추락 규칙, 혼자 모드의 방식, 개발자 인터뷰 |
| 휴먼 폴 플랫 (요소만) | 플레이어가 다른 플레이어를 잡아 던질 수 있는지(영상으로 널리 보이나 이번 출처에 없음), 정확한 시점 |
| 장르 전체 | 어떤 갈래가 클립을 가장 많이 낳는지에 대한 수치 연구, 아군 사격 사고 뒤 무리가 그만두는 비율, 클립 종류별 조회수 |

## 결론

친구가 친구를 망치는 장치는 재미를 더하는 장치가 아니라 **비용을 옮기는 장치**다. 한 사람의 결정이 다른 사람의 손해로 옮겨 가고, 그 옮김이 작고(일부), 짧고(1분 아래), 눈에 보이고(원인이 몸과 소리에), 의도가 애매할(실패한 도움) 때 사람들은 소리 지르고 웃는다. 옮김이 크거나, 길거나, 보이지 않거나, 이익이 한 사람에게 쌓이면 같은 장치가 독이 된다. 그래서 새 장치를 볼 때 물어야 할 것은 "얼마나 웃긴가"보다 "무엇이, 누구에게서 누구에게로, 얼마만큼, 얼마 동안 옮겨 가는가"다. 이 질문에 답하지 못하는 장치는 웃길 수는 있어도 친구를 망치는 장치는 아니다.

1인칭이라는 조건은 생각보다 크다. 3인칭 게임은 카메라가 범인과 피해자를 공짜로 한 화면에 담지만, 1인칭에서 차여 떨어지는 사람은 하늘만 본다. 래그돌의 방향, 소리의 방향, 죽은 사람의 카메라가 머무는 2초는 1인칭 협동에서 따로 설계해야 하는 탓의 시스템이다. 우리 기획은 장치 대부분을 이미 옳게 놓았고, 감옥의 위협 넷(18 §7)은 이 문서의 결론을 미리 한 줄로 적어 두었다. 남은 큰 위험은 망치는 것이 너무 많은 것이 아니라 망쳐진 사람, 곧 죽은 사람이 너무 오래 조용히 있는 것이다. 장산범 때문에 그 사람의 목소리를 돌려줄 수 없으니, 목소리가 아닌 소리 하나가 이 문서가 남기는 가장 큰 제안이다.
