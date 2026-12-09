# 적은 규칙을 곱하고 원인은 보이게 한다: 시스템 상호작용과 직관성 역기획

> 작성 2026-12-09 · 역기획서 · 차기, 던지기, 나르기, 밧줄, 불, 소리, 그리고 거기에 반응하는 몬스터와 NPC를 설계하고 검사할 때 옆에 두고 본다. 기획 문서는 고치지 않는다.

"이렇게 하면 저렇게 되지 않을까"가 통하는 게임은 규칙이 많은 게임이 아니다. **적은 규칙을 좁은 통로 하나로만 곱하는 게임**이다. 하비 스미스는 도구가 열·전기·충격 같은 성질을 내보내고 물체가 전역 규칙으로 답하게 했다. 시프는 AI의 감각을 시각과 청각 둘로 줄였다. 젤다 야숨(요소만)은 "원소는 재질을 바꾸지만 재질끼리는 바꾸지 못한다"는 세 줄로 같은 자리에 닿았다. 짐작이 맞으려면 **같은 생김새가 어느 방에서나 같은 짓을 해야 한다.** 하프라이프 2의 종이 상자가 레벨마다 다르게 부서지고 데이어스 엑스의 닫힌 문이 소리를 막지 않았을 때, 플레이어는 세계를 다시 배워야 했고 속았다고 느꼈다. AI는 **플레이어도 아는 감각으로, 단계를 밟아 천천히, 소리 내어** 알아채야 납득이 생긴다. 기준은 시프의 넓은 회색 지대와 라이트 젬, 그리고 "괴물은 플레이어의 죽음이 아니라 되풀이한 전술로만 배운다"는 에일리언: 아이솔레이션의 규칙이다. 가르치기는 하프라이프 2의 순서를 따른다. 규칙 하나를 위험 없는 자리에서 과장된 반응으로 보여 주고, 해 볼 틈을 준 뒤, 늘 쓰던 목발(탄약)을 치운다. 실패와 익스플로잇은 **원인이 앞이나 뒤에 보이고 대가가 따르면 이야기로 남고, 원인이 숨으면 버그로 남는다.** 그래서 다음 게임(1~4인 1인칭 협동, 서양 중세 판타지)에 필요한 것은 거대한 시뮬레이션이 아니다. **원소 둘(불, 물), 재질 일곱, 자극 다섯(소리, 빛, 땅 울림, 본 것, 닿음)으로 된, 손으로 다 시험할 수 있는 표 하나**, 물성을 한곳에서 정하는 재질 표, 단계마다 외침이 붙은 네 단계 경계, 번지는 모든 것에 첫날부터 거는 상한, 그리고 "친구가 한 문장으로 설명하고 누구 탓인지 가리킬 수 있는가"라는 납득 검사다. 10장에 규칙, 시작값, 검사표를 모았다.

## 이 문서를 읽는 법

조사 노트 한 묶음(2026-12-09)을 주제별로 다시 짰다. 등뼈는 1인칭 게임 열 편이다. 프레이, 디스아너드 1·2, 데이어스 엑스, 시프, 하프라이프 2, 다크 메시아(데스루프의 발차기 포함), 티어다운, 스카이림, 파 크라이 2, 에일리언: 아이솔레이션이다. 1인칭이 아닌 여섯 편(젤다 야숨·왕눈, 디비니티 오리지널 신 2, 노이타, 히트맨, 드워프 포트리스, 스플린터 셀 블랙리스트)은 **요소만** 빌린다. 위에서 내려다보거나 등 뒤에서 보는 게임은 판 전체를 화면으로 보여 줄 수 있다. 1인칭은 앞만 보인다. 그런 게임이 화면으로 주던 정보를 1인칭은 소리, 몸짓, 오래 남는 흔적으로 대신 줘야 한다. 그래서 이 여섯 편에서는 규칙의 짜임만 가져오고, 1인칭에서도 그대로 읽힌다는 근거로 쓰지 않는다. 1~8장은 주제별 근거, 9장은 종합, 10장은 다음 게임에 바로 쓰는 규칙, 시작값, 검사표다.

| 표시 | 뜻 |
|---|---|
| 표시 없음 | 1인칭 게임의 근거다. 개발자 발표, 인터뷰, 포스트모템, 게임 속 개발자 해설 |
| **요소만** | 1인칭이 아닌 게임(3인칭, 탑다운, 2D)에서 왔다. 요소 하나만 빌린다 |
| **추론** | 출처의 규칙이나 수치에서 이 문서가 끌어낸 판단이다 |
| **검색 요약** | 본문을 열지 못하고 검색 결과의 발췌만 봤다. 확인 전에는 시작값으로만 쓴다 |
| **공개 수치 없음** | 찾은 출처에 수치가 없다. 우리가 정하고 잰다 |

하프라이프 2의 개발자 해설은 팬 위키 Combine OverWiki의 녹취에서 인용한다. 에일리언: 아이솔레이션의 세부는 토미 톰프슨의 분석 두 편이고, 블랙리스트는 톰프슨이 마틴 월시의 GDC 2014 발표를 정리한 글이다. 스카이림은 1인칭을 고를 수 있는 게임으로 친다. 숫자는 모두 원 게임의 값이다. 우리에게 옮길 때는 `data/constants.yaml`의 시작값 후보로만 쓴다.

### 게임별 한 줄 지도

| 게임 | 핵심 장치 | 가져올 것 | 조심할 것 |
|---|---|---|---|
| 프레이(2017) | GLOO 캐논(빨리 굳고, 불에 강하고, 전기가 안 통함), 미믹, 설계 주문 20개 | 성질 몇 개로 여러 질문에 답하는 도구. 시험에서 나온 뜻밖의 일은 살리고 키운다 | 도구를 못 쓰게 묶는 이동(사다리) |
| 디스아너드 1·2(2012, 2016) | 블링크, 쥐 빙의, 시간 멈추기, 시체를 찾는 쥐 | 아는 조합 몇 개로 길을 보장하고 나머지는 시스템에 맡긴다 | 핵심 동사와 싸우는 시스템(바람 레벨)은 고치지 말고 뺀다 |
| 데이어스 엑스(2000) | "직소 퍼즐이 아니라 장애물 코스", 성질과 전역 규칙 | 물체에 성질 꼬리표를 붙이면 새 물건이 대본 없이 움직인다 | 일반 규칙이 늦으면 길을 손으로 깎게 된다. 소리를 안 막는 문 |
| 시프(1998) | 시야 원뿔, 빛·움직임·드러남, 길 따라 퍼지는 소리, 라이트 젬, 물·이끼 화살 | 감각 둘, 넓은 회색 지대, 말하는 경비, 감각의 입력을 바꾸는 도구 | 숨은 변수를 보여 주지 않으면 운으로 읽힌다 |
| 하프라이프 2(2004) | 물리 소품, 중력건, 라벤홈 | 규칙 하나, 안전한 첫 만남, 과장된 반응, 목발 치우기 | 상자가 레벨마다 다르게 부서짐. 길찾기가 옮긴 물건을 모름 |
| 다크 메시아(2006), 데스루프(2021)의 발차기 | 물리 발차기, 가시·절벽·기름·얼음, 밧줄 화살 | 조작을 막지 않는 발차기. 모르는 적은 날리고 아는 적은 비틀거리게 | 발차기가 모든 빌드를 삼킴. 불 싸움이 기름 항아리 찾기가 됨 |
| 티어다운(2020, 2022) | 복셀 파괴, 차분한 준비 뒤 시한 탈출 | 구조 붕괴를 일부러 안 해서 믿고 계획할 수 있다 | '폭탄 하나' 같은 자원 제한은 재미없었다 |
| 스카이림(2011) | 머리에서 나가는 시선 한 줄, 양동이 | 무엇이 시야를 막는지 일부러 정한다 | 덮인 사람이 덮인 줄 모른다. 아무도 시험하지 않았다 |
| 파 크라이 2(2008) | 바람·경사·습도로 번지는 불, 불을 피하는 AI | 눈에 보이는 입력과 상한. 불은 공포 구역 | 한 발이 2분 만에 몇 마일을 태웠다 |
| 에일리언: 아이솔레이션(2014) | 디렉터와 감각만 쓰는 괴물, 잠긴 행동 | 되풀이한 전술로만 배우고 죽음으로는 안 배운다 | 빛의 밝기는 사실상 효과가 없었다(분석가의 판단) |
| **요소만** 젤다 야숨(2017)·왕눈(2023), 3인칭 | 물리 엔진과 화학 엔진, 세 규칙, 곱하기 놀이 | 원소→재질만. 질량은 재질·크기·모양에서 | 잘 보이게 키운 판자가 너무 무거워짐 |
| **요소만** 디비니티 오리지널 신 2(2017), 탑다운 | 지면 10종 × 축복·저주 = 27종, 구름 9종 | 오래 남고 눈에 보이는 땅 상태 | 변형자가 외울 것을 두 배로 늘림 |
| **요소만** 노이타(2020), 2D | 모든 픽셀을 시뮬레이션 | 결정을 바꾸는 것만 시뮬레이션한다 | 시뮬레이션이 놀이를 가로막을 수 있다 |
| **요소만** 히트맨(2016~), 3인칭 | 물건 이력이 있는 지식, 행동 구역 | 사라진 물건 알아채기, 반경·각도가 있는 사건 | 공유 지식이 낡아서 생기는 틈 |
| **요소만** 드워프 포트리스(2006~), 탑다운 | 재질, 온도, 액체, 몸 부위 | 상식의 사슬은 버그여도 이야기가 된다 | 규칙을 다시 쓸 때 양의 한도를 따로 |
| **요소만** 스플린터 셀 블랙리스트(2013), 3인칭 | 관 모양 시야, 뼈 8곳 광선, 바뀐 문과 불의 기억, 길로 재는 소리 | 최근 변화만 수상하다. 무엇을 지각했는지 말하는 외침 | 이유 없이 풀리는 경계 |

## 1. 규칙 고르기: 원소는 재질을 바꾸고, 재질끼리는 바꾸지 않는다

1인칭 계보의 설계도는 하비 스미스가 2001년에 쓴 글이다. 무기와 도구는 탄도·열·전기 같은 **성질을 실은 개체를 내보낸다.** 물체는 무기와 물체를 하나씩 잇는 코드가 아니라 **전역 규칙으로** 그 성질에 답한다. 물체에 성질 꼬리표를 붙여 두면 새 물건이 대본을 더 쓰지 않아도 움직인다 ([Smith, The Future of Game Design](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)). 그가 든 예가 이 짜임의 힘을 보여 준다. 시스템 쇼크 2의 한 플레이어는 염력으로 폭발 통을 포탑의 사선에 끌어다 놓았고, 어떤 대본도 없이 규칙이 그 장면을 풀었다. 그가 든 또 다른 예에서 플레이어들은 죽으면서 터지는 적을 잠긴 상자 옆으로 꾀어 그 폭발로 상자를 열었다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)).

시프는 같은 생각을 먼저 엔진에 넣었다. '다크 오브젝트 시스템'에서 프로그래머는 성질을 정의하고, 디자이너는 코드 없이 GUI 도구로 물체 계층을 짰다. 리드 프로그래머 톰 레너드는 이것을 프로젝트에서 가장 잘된 일 가운데 하나로 꼽는다 ([Thief 포스트모템](https://www.gamedeveloper.com/design/postmortem-i-thief-the-dark-project-i-)). 데이어스 엑스는 반대쪽 교훈이다. 워런 스펙터는 팀이 **"특수한 해법이 아니라 일반 해법"이 필요하다는 것을 너무 늦게 깨달았다**고 썼다. 여러 해법은 기대만큼 저절로 생기지 않았다. 디자이너들은 기술, 행동, 상호작용 종류마다 대체 길을 하나씩 손으로 깎았다. 그의 처방은 "풍부하지만 제한된 도구 모음"이다 ([데이어스 엑스 포스트모템](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)).

프레이는 이 원리를 도구 하나에 담았다. GLOO 캐논의 거품은 빨리 굳고, 굳으면서 부풀고, 불에 강하고, 전기가 통하지 않는다. 그래서 도구 하나가 적을 묶고, 불을 끄고, 전기 아크를 잠시 멈추고, 불이나 가스를 뿜는 관과 환풍구를 막고, 올라설 발판을 만든다. 작은 미믹보다 센 것은 시간이 지나면 풀려난다 ([Prey 위키](https://prey.fandom.com/wiki/GLOO_Cannon), 검색 요약). 라파엘 콜란토니오는 도구가 직접 무기만이 아니라 간접 도구여야 하고, 결과는 따로 짠 대본이 아니라 **겹쳐 쌓은 시뮬레이션**에서 나와야 한다고 말했다. GLOO는 사람을 묶지만, 디자이너가 계획하지 않은 곳으로 올라가게도 해 준다 ([PlayStation Blog](https://blog.playstation.com/2017/03/02/the-developers-of-prey-love-when-players-improvise/)). 프레이 팀의 설계 주문 20개 가운데 셋이 이 방향을 못 박는다. "플레이어에게 예라고 말하라"는 떠오른 생각이 재밌어 보이면 하게 하라는 뜻이다. "생태"는 AI가 서로, 그리고 세계와 얽혀 플레이어가 이용할 수 있게 하라는 뜻이다. "시뮬레이션된 세계"는 플레이어와 상관없이 일관된 규칙을 따르라는 뜻이다 ([PCGamesN](https://www.pcgamesn.com/prey/arkane-studios-design-principles)). 개발자들을 놀라게 한 일도 이 겹침에서 나왔다. 키네틱 블래스트가 메드킷을 플레이어 쪽으로 날려 보냈고(리카르도 베어: "우리는 모든 것을 시뮬레이션하려 한다"), 폴터가이스트가 던진 냉장고를 플레이어가 되던졌고, 리프트로 천장에 붙인 팬텀을 리프트가 끝난 뒤에도 GLOO가 붙잡아 두었다 ([Game Informer](https://gameinformer.com/b/features/archive/2016/12/23/seven-ways-prey-has-shocked-its-own-developers.aspx)).

디스아너드는 현실적인 절충을 보여 준다. 팀은 이단 뛰기 정점에서 블링크를 쓰는 조합과 쥐 빙의처럼 **이미 아는 조합 몇 개로 주 경로를 보장하고**, 나머지는 시스템이 낳게 두었다. 시험에서 본 창발 전략에 맞춰 만남을 고치기도 했다 ([Game Developer](https://www.gamedeveloper.com/design/not-really-artists-the-creative-team-behind-i-dishonored-i-), 검색 요약). 다크 메시아는 가장 단순한 꼴이다. 물리 발차기 하나에 가시 받침, 절벽, 불, 기름, 얼음을 거의 모든 싸움터에 깔아 **동사 하나가 환경 전체와 곱해지게** 했다 ([Game Developer 분석](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 티어다운에서 가장 쓰임새가 많은 도구는 널빤지다. 다리도 되고, 끌기에도 쓰고, 뗏목도 된다 ([Game Developer](https://gamedeveloper.com/design/combining-bombastic-heists-with-a-fully-destructible-voxel-world-in-i-teardown-i-)).

**요소만.** 닌텐도는 이 짜임을 가장 짧게 적었다. 야숨 팀은 물체가 움직이는 법(물리 엔진)과 물체가 서로의 상태를 바꾸는 법(화학 엔진)을 나눴다. 화학은 세 규칙이다. **원소는 재질의 상태를 바꾼다. 원소는 서로의 상태를 바꾼다. 재질은 서로의 상태를 바꾸지 못한다.** 불이 나무를 태우고, 물이 불을 끄고, 폭풍 속에 던진 칼이 번개를 부르는 일이 모두 이 세 줄에서 나온다. 도타 다카히로는 이것이 "진짜 화학은 아니"고 게임 논리를 따른다고 인정했다 ([GamesBeat](https://gamesbeat.com/the-legend-of-zelda-breath-of-the-wild-makes-chemistry-just-as-important-as-physics/)). 팀은 답이 하나뿐인 퍼즐 대신 상황과 목표를 내놓았다 ([Engadget](https://www.engadget.com/2017/03/12/breath-of-the-wild-gdc-talk/)). 왕눈에서 도타는 "재미있는 것을 만들기보다 재미있는 일이 생기는 시스템을 만들라", "**예외 없이 모든 것이 물리로 움직여야** 곱하기 놀이가 된다"고 말했다 ([Digital Trends](https://digitaltrends.com/computing/how-nintendo-designed-tears-of-the-kingdom-physics)). 원소의 수는 2차 출처끼리 엇갈린다(불, 물, 얼음, 바람, 전기의 다섯을 드는 곳도 있다). 1차 출처의 수는 찾지 못했다 ([Thumbsticks](https://www.thumbsticks.com/gdc-17-breath-of-the-wild-science-lies), 검색 요약).

디비니티 오리지널 신 2(요소만)는 원소를 땅 위에 오래 남는 지면과 구름으로 바꾸고 짧은 변환표를 두었다. 불은 얼음이나 물에 꺼지며 연기를 남기고, 독과 만나면 터지고, 기름을 붙인다. 물은 불에 김이 되고, 얼음에 얼고, 공기(번개)에 감전된다. 여기에 축복과 저주 두 변형자를 곱하면 **지면 27종(기본 10, 축복 9, 저주 8)과 구름 9종**이 된다 ([Gamepressure](https://www.gamepressure.com/originalsinii/environmental-effects-and-combinations/zea274)). 노이타(요소만)는 픽셀마다 몇 가지 자동자 규칙만 돌린다. 액체는 떨어지고 옆으로 흐르며 밀도에 따라 자리를 바꾸고, 기체는 그 반대이며, 타는 픽셀은 이웃을 태우려 한다. 기름은 타고, 물은 불을 끄며 김이 되고, 나무는 정해진 시간 동안 탄 뒤 사라진다 ([80.lv](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation/)).

곱하기만큼 빼기가 중요하다. 노이타에는 풀과 이끼 자라기, 얼기, 눈 녹기, 시체 썩기 같은 느린 효과도 있지만 플레이어는 거의 알아채지 못한다 ([80.lv](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation/)). 팀은 물리로 움직이는 적의 팔다리와 무너지는 건물을 버렸고, 페트리 퓌르호는 "시뮬레이션이 더 재미있는 놀이를 가로막을 수 있다"고 말했다 ([Game Developer](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-nolla-games-i-noita-i-)). 드워프 포트리스의 탄 애덤스는 느리고 헷갈리는 병참 시스템을 잘랐고, 숫자는 이야기를 못 만든다며 "가능한 한 반숫자적"이려 한다 ([Game Developer 문답](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams)). 아케인은 은신 이동과 부딪히는 물리 퍼즐, 그리고 바람이 점프 거리를 바꾸는 레벨을 늦게나마 잘랐다 ([Game Developer](https://www.gamedeveloper.com/design/the-story-behind-the-design-of-i-dishonored-death-of-the-outsider-i-)). 티어다운은 구조 붕괴와 '폭탄 하나' 식 자원 제한을 거부했다 ([SE Daily](https://softwareengineeringdaily.com/wp-content/uploads/2024/12/SED1772-Teardown.txt)). 파 크라이 2의 목표는 "불 시뮬레이션 게임이 아니라 불이 번지는 게임"이었다 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)). 스펙터는 2013년에 이것을 한 줄로 줄였다. 맞물린 시스템은 **"예측 가능하고 일관되어야"** 하고, 물은 물이게 두라. 그가 든 도구 모음의 예는 **불붙는 물건, 빛에 민감한 경비, 횃불**이다 ([Game Developer](https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you)). 중세 판타지 던전의 재료와 같다.

(추론) 이 사례들을 겹치면 뼈대는 세 층이다. 화학 층에서는 원소 둘(불, 물)이 물건마다 하나씩 붙은 재질(나무, 천·짚·밧줄, 기름, 돌, 쇠, 도기·유리, 생물)을 바꾼다. 물리 층에는 질량을 옮기는 짧은 동사 목록(차기, 던지기, 나르기, 밧줄로 끌기)이 있다. 지각 층에서는 두 층에서 난 모든 사건이 자극(소리, 빛, 땅 울림, 본 것, 닿음)을 내고, AI는 그 자극만 받는다. 상호작용은 원소에서 재질로, 자극에서 AI로만 흐르고 재질에서 재질로는 흐르지 않는다. 그래야 표가 원소×재질로만 자라서 손으로 다 시험할 수 있다. 디비니티의 축복·저주처럼 표를 통째로 두 배로 만드는 변형자는 외울 것도 두 배로 만든다. 3초 안에 읽혀야 하는 게임은 변형자 대신 **이미 있는 원소를 다시 쓰는 새 재질**로 넓힌다.

## 2. 물성 지키기: 같은 생김새는 어느 방에서나 같은 짓을 한다

짐작은 생김새에서, 그리고 똑같이 생긴 물건이 지난번에 한 일에서 나온다. 하프라이프 2는 물리 물체가 수천 개가 되자 행동이 레벨마다 흘러갔다. **종이 상자 하나가 어떤 레벨에서는 권총 한 발에 부서지고 다른 레벨에서는 안 부서져서** 하나로 맞춰야 했다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 하비 스미스는 플레이어가 종이는 타고 유리는 깨지리라 기대한다고 썼다. 깨지지 않는 유리와 타지 않는 종이는 플레이어에게 세계를 다시 배우게 한다. 아무 일도 안 하는 전화기는 사무실을 가짜처럼 보이게 하므로 차라리 빼는 편이 낫다. 닫혀도 소리를 막지 않는 문은 **속임수처럼 느껴졌다** ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)). 하프라이프 2는 놀이터 미끄럼틀의 마찰이 끝내 맞지 않자 사다리를 부숴 두었다. 앞쪽으로 걸어 오를 수는 있다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 제대로 못 하는 행동은 권하지 않는다.

**무게.** 무게는 보는 순간 읽혀야 한다. 하프라이프 2는 공기 저항을 시뮬레이션해서 중력건으로 던지거나 폭발에 날린 물체가 그럴듯하게 날고 **질량 차이가 눈에 보이게** 했다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 다크 메시아에서는 "가볍게 움직이는 것이 하나도 없다." 관성이 플레이어를 절벽 너머로 데려갈 정도다 ([Game Developer 분석](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 왕눈(요소만)은 질량과 관성을 재질·크기·모양에서 자동으로 계산했다. 그런데 화면에서 잘 보이게 키운 나무판이 너무 무거워져서 손으로 고쳐야 했다 ([Digital Trends](https://digitaltrends.com/computing/how-nintendo-designed-tears-of-the-kingdom-physics)). 생김새를 키우면 무게도 다시 계산해야 짐작이 맞는다.

**불.** 불은 읽히는 입력이 있어야 한다. 파 크라이 2에서는 바람이 방향을 정하고, 뜨거운 기체 때문에 오르막으로 더 빨리 번진다. 습한 정글은 마른 사바나보다 붙기 어렵고, 비가 오거나 막 그친 뒤에는 마를 때까지 잘 안 붙는다 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)). 다크 메시아의 기름 항아리는 깨지면 웅덩이를 남기고, 어떤 불꽃이든 그 웅덩이를 붙인다. 밧줄을 끊으면 함정이 움직인다 ([GameSpot 공략](https://www.gamespot.com/features/6160412/index.html), 검색 요약).

**전기.** 전기는 가장 쉽게 어긋나는 물성이다. 프레이의 GLOO는 전기가 통하지 않아서 전기 아크를 잠시 멈추는 데 쓰인다 ([Prey 위키](https://prey.fandom.com/wiki/GLOO_Cannon), 검색 요약). 야숨(요소만)에서는 폭풍 속에 던진 칼이 번개를 부른다 ([GamesBeat](https://gamesbeat.com/the-legend-of-zelda-breath-of-the-wild-makes-chemistry-just-as-important-as-physics/)). 디비니티(요소만)에서는 감전된 물과 감전된 피가 충격과 기절을 준다 ([Gamepressure](https://www.gamepressure.com/originalsinii/environmental-effects-and-combinations/zea274)). (추론) 중세 판타지에 전기를 넣는다면 "쇠와 물은 전기를 옮기고 나무·천·돌은 안 옮긴다"가 어디서나 참이어야 한다. 그렇게 지키지 못할 바에는 스미스의 전화기처럼 아예 빼는 편이 낫다.

**물에 뜨기.** 하프라이프 2는 떠 있는 다리와 나무 실패로 부력을 도구로 소개하고, 통을 모아 경사로를 띄우는 발견거리를 길 밖에 두었다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 파 크라이 2에서 불타는 물건을 물에 떨어뜨리면 **잠긴 부분만 꺼진다** ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)). 왕눈(요소만)은 물속 움직임을 물체마다 따로 쓰지 않고 부력과 항력으로 계산했다 ([Digital Trends](https://digitaltrends.com/computing/how-nintendo-designed-tears-of-the-kingdom-physics)). 야숨(요소만)의 QA는 모델과 텍스처 크기는 자동으로 검사했지만 **물건이 타는지, 무기가 물에 뜨는지는 손으로** 확인했다 ([CEDEC 2017 번역](https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399)).

**소리.** 소리는 AI의 입력이라 더 엄격해야 한다. 시프의 발소리는 바닥에 따라 다르다. 물, 깨진 유리, 쇠 통로에서는 웅크려야 한다. 이끼 화살은 발소리를 죽이는 이끼를 깐다 ([Thief 위키](https://thief.fandom.com/wiki/Bow), [PC Gamer](https://pcgamer.com/why-thief-water-arrows), 검색 요약). 스미스는 "소리는 튀고 카펫은 소리를 죽인다"는 시프의 규칙을, 시뮬레이션을 플레이어에게 설명한 본보기로 든다. 데이어스 엑스: 인비저블 워는 **같은 소리 전파 규칙을 플레이어와 경비에게 똑같이** 적용해서 경비가 무엇을 들을지 짐작할 수 있게 했다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)).

**빛.** 시프의 물 화살은 주로 불빛을 끈다 ([Thief 위키](https://thief.fandom.com/wiki/Bow), 검색 요약). 끈 불빛은 경비의 입력에서도 사라진다. 시프에서 보임은 플레이어 발밑 바닥의 빛에 무게를 두기 때문이다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)). (추론) 횃불, 초, 등잔, 화로처럼 불로 된 빛은 모두 물에 꺼져야 한다. 꺼진 빛은 같은 순간 AI의 보임 계산에서도 빠져야 한다. 빛이 꺼졌는데 몬스터가 여전히 보면 플레이어는 규칙이 아니라 게임을 의심한다.

**생김새와 크기.** 프레이의 설계 주문 "명료함"은 UI 없이도 읽히게 세계에 표시하라는 뜻이고, "물건 밀도"는 풍부하되 어지럽지 않게 하라는 뜻이다 ([PCGamesN](https://www.pcgamesn.com/prey/arkane-studios-design-principles)). 검고 흐릿한 타이폰은 **시각적 복잡함을 모두 실루엣에** 담아야 했다 ([80.lv](https://80.lv/articles/how-arkane-created-preys-enemies)). 하프라이프 2는 현실의 참고 지도로 문, 환풍구, 물건의 크기와 플레이어의 점프·웅크리기 한계를 맞췄다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 다크 메시아의 밧줄 화살은 나무에 맞았을 때만 밧줄을 내린다 ([GameSpot 공략](https://www.gamespot.com/features/6160412/index.html), 검색 요약). (추론) 이 규칙은 나무가 한눈에 나무로 보일 때만 직관적이다. 그래서 일찍, 뻔한 들보로 가르쳐야 한다.

**믿을 수 있음이 현실보다 앞선다.** 티어다운은 구조 강도를 시뮬레이션하지 않는다. 집이 복셀 하나 위에 서 있을 수도 있다. 데니스 구스타프손은 그 덕에 플레이어가 환경을 믿고 무너뜨릴 자리를 계획할 수 있어서 "놀이에 좋은 결정"이었다고 말한다 ([SE Daily](https://softwareengineeringdaily.com/wp-content/uploads/2024/12/SED1772-Teardown.txt)). 티어다운의 강도는 시간 제한 없는 준비와 시한 탈출로 나뉜다. 첫 경보 표적을 훔치면 60초 카운트다운이 시작되고(설정에서 75, 90, 120초로 늘린다), 준비 때 뚫어 둔 구멍은 시계가 돌 때도 그대로다 ([Teardown 커뮤니티 문서](https://get-teardown.readthedocs.io/en/latest/_sources/gameplay/heist-basics.rst.txt), 검색 요약). 프레이의 설계 주문 "의도성"도 같은 말이다. 계획을 세울 만큼 정보를 줘라 ([PCGamesN](https://www.pcgamesn.com/prey/arkane-studios-design-principles)). 야숨(요소만)의 다키자와 사토루는 그림체를 "놀이성과 현실의 화해"라고 불렀다 ([Nintendo Everything](https://nintendoeverything.com/?p=472483)). (추론) 차분한 준비와 시끄러운 실행의 리듬은 협동에 맞는다. 친구들이 "우리 이렇게 하면…"을 말로 맞춰 볼 시간이 생기기 때문이다.

(추론) 이 장의 규칙은 하나다. **물건마다 재질 하나, 재질 표 하나가 타기·뜨기·깨지기·전기·맞을 때 소리·무게를 모두 정한다. 레벨 디자이너는 물건을 놓을 뿐, 방마다 물성을 덮어쓰지 않는다.** 그림을 과장하면(1인칭에서 잘 보이게 키운 열쇠나 소품) 물리 값을 다시 계산한다. 할 것처럼 생겼는데 아무것도 안 하는 소품은 없는 것보다 나쁘다.

**공개 수치 없음**: 재질별 색과 실루엣 규칙을 적은 스튜디오 아트 문서는 찾지 못했다.

## 3. AI 지각: 플레이어도 아는 감각으로, 천천히, 소리 내어 알아챈다

시스템 사건이 놀이가 되려면 몬스터와 NPC가 그 사건을 알아채야 한다. 그리고 알아챈 방식이 플레이어의 짐작과 맞아야 한다.

### 3.1 시프의 뼈대: 감각 둘, 넓은 회색 지대, 말하는 경비

시프의 AI는 **시각과 청각 두 감각**만 모델링한다. 인식은 대상의 존재·위치·정체를 AI가 얼마나 확신하는지 나타내는 몇 개의 이산 상태다. 상위 AI가 인식을 '경계' 상태로 바꾸고, 경계는 다시 감각의 민감도를 높인다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)). 시각은 머리 방향을 따르는 3차원 '시야 원뿔' 여러 개다. 원뿔마다 가로·세로 각도, 길이, 예민함, 그리고 움직임과 빛 가운데 무엇에 반응하는지가 정해진다. 대상이 든 첫 원뿔만 계산하고, 원뿔 안에서는 어디든 값이 같다. 예로 든 경비는 원뿔이 다섯이고, **다섯째는 뒤를 보며 움직임에만 반응한다.** 미행당하는 느낌을 주는 '거미 감각'이다. 보임은 빛, 움직임, 드러남(크기와 떨어짐)을 각각 0~1로 두고 합친다. 플레이어의 빛은 **발밑 바닥의 빛**에 무게를 둔다. 보통 시선은 광선 하나로 재지만 플레이어의 드러남은 광선 여러 개로 잰다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)).

소리는 의미 꼬리표를 달고 레벨 구조를 따라 퍼져, 맞는 방향에서 줄어든 값으로 도착한다. 실제로 재생되지 않는 소리도 꼬리표로 퍼뜨릴 수 있다. AI끼리는 말로 '개념'을 주고받는다. 경비마다 '감각 고리'에 아는 것을 담고, 서로 말하거나 서로를 보며 나눈다. 지식이 레벨 끝까지 번지지 않도록 한도를 둔다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)).

시간 처리가 납득의 핵심이다. 가장 센 감각이 인식을 정한다. 오를 때는 현재 상태에 따라 길이가 다른 시간 필터를 지난 뒤 목표 상태로 뛴다. 이 지연이 반응 시간이자 플레이어에 대한 용서다. 내릴 때는 중간 상태를 하나씩 밟는다. 자극이 사라져도 AI는 상태에 비례한 '공짜 지식'을 잠시 들고 있어서 추리하는 것처럼 보인다. 레너드가 밝힌 목표는 셋이다. 안전과 발각 사이에 **넓은 회색 지대**를 두어 플레이어가 '들킴'과 '안 들킴'을 오가지 않고 아슬아슬한 가장자리에서 살게 한다. 입력과 출력을 적고 이산적으로 두어 플레이어와 디자이너가 이해하게 한다. 그리고 결과는 "**플레이어가 지각하고 이해할 수 있어야 한다.**" 감각은 게임 설계를 섬긴다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)).

포스트모템은 경비가 주로 **말로** 자기 위치와 상태를 알렸다고 적는다. 팀은 '모름'과 '다 앎' 사이의 넓은 폭을 원했고, AI는 환경에 대해 "거의 속이지 않는다." 실시간 소리 전파는 단순화한 '방 데이터베이스'로 했다 ([Thief 포스트모템](https://www.gamedeveloper.com/design/postmortem-i-thief-the-dark-project-i-)). 값도 치렀다. 감각 처리가 AI CPU 예산의 큰 몫을 먹어서 길찾기와 전술에 쓸 몫이 줄었고, 빛 값은 게임 상태에서 권위 있게 나와야 했다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)).

(추론) 시프의 규칙은 작다. 감각 둘, 인식 3~5단계, 몇 가지 바닥 소음 종류, 그리고 빛이나 소리를 바꾸는 도구. 모든 도구가 플레이어가 이미 아는 감각 입력에 작용하기 때문에 직관적이다. 불을 끄면 덜 보이고, 바닥을 무르게 하면 덜 들린다. 느리게 알아채고 천천히 잊고 단계마다 소리를 내는 비대칭이 아슬아슬한 순간을 읽히게 한다.

**공개 수치 없음**: 시프의 인식 상태 수와 이름, 바닥별 소음 값은 읽은 본문에 없다.

### 3.2 에일리언의 두 뇌: 디렉터는 알고, 괴물은 모른다

에일리언: 아이솔레이션은 뇌를 둘 둔다. **디렉터는 플레이어가 어디 있는지 늘 알지만 괴물에게 알려 주지 못하고 대략의 구역만 가리킨다.** 괴물은 자기 감각으로 플레이어를 찾아야 하므로 속을 수 있다. 가까움과 시선으로 오르는 '위협 게이지'가 정점에 닿으면 디렉터는 괴물을 옆 구역이나 환풍구로 보내 숨 돌릴 틈을 준다 ([The Perfect Organism](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)). 괴물은 걷거나 뛰는 발소리와 총소리를 듣고, 약 **1.5 m** 안에서는 모션 트래커 소리도 듣는다. 등 뒤로 짧은 광선을 쏴서 바짝 따라붙는 플레이어를 잡는다. 행동 트리는 노드가 100개 넘고 맨 위 노드가 약 30개다. 일부 행동은 잠긴 채 시작해서 **플레이어가 같은 전술(사물함이나 환풍구에 숨기)을 되풀이하면 풀리고, 플레이어의 죽음으로는 절대 풀리지 않는다.** 캠페인의 정해진 지점에서 풀리는 행동도 있다. 디자이너는 괴물이 뒤지지 않는 구역을 표시해 억울한 기습을 막는다. 괴물은 12~18시간 캠페인에서 컷신 때문에 두 번 말고는 순간이동하지 않는다. 한 번에 죽이고, 죽일 수 없다 ([The Perfect Organism](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)).

톰프슨의 후속 분석은 세부를 더한다. 이동 소음은 웅크리기, 걷기, 뛰기의 세 단계로 반경이 다르고, 가까이서 뛰면 괴물이 소리 쪽으로 뛰어온다. 무기 소리(렌치질도)는 이동 소리보다 빨리 괴물을 끌고, 큰 소리는 괴물을 환풍구에서 끌어낸다. 감각 기억은 흐려진다. 사물함, 문, 환풍구를 여는 일은 괴물을 깨우지 않는다. 시야 원뿔은 보통, 집중, 주변, 근접의 넷이고 차는 속도가 다르다. 손전등은 거의 바로 들킨다. 연기와 빛은 원뿔마다 보정값이 있지만, 분석가는 **빛의 밝기가 사실상 효과가 없었다**고 봤다. 화염방사기에 맞으면 촉각 센서가 문턱을 넘겨 물러나게 하고, 괴물은 불을 만난 기억으로 매복이나 측면 공격으로 바꾼다. 환풍구 안의 이동 소리는 괴물의 **실제 위치**에서 나서 플레이어가 귀로 쫓을 수 있다. 쉬움 난이도는 괴물의 시야와 이동 청각을 **3분의 1 넘게** 줄인다 ([Revisiting the AI of Alien: Isolation](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)).

(추론) 소리, 빛, 시선에 반응하는 던전 몬스터에 가장 가까운 1인칭 선례다. 박자를 쥐는 디렉터와 감각만 믿는 몬스터를 나누면 위협이 정직하게 남는다. "죽음이 아니라 되풀이한 전술로만 배운다"는 그 자체로 납득 규칙이다. 몬스터가 바뀌면 플레이어는 "우리가 옷장에 너무 자주 숨었지"라고 말할 수 있다. 1인칭에서는 보이지 않는 위협의 위치 소리가 탐지 HUD를 대신한다. 빛의 밝기가 효과 없던 점은 경고다. 빛에 반응하는 몬스터를 둔다면 빛은 눈에 띄게 중요하거나 아예 상관없어야 한다.

**공개 수치 없음**: 괴물의 청각 반경과 시야 원뿔의 길이는 공개되지 않았다.

### 3.3 불, 소리, 빛, 옮긴 물건: 1인칭 게임이 시스템 사건을 읽은 방식

**불.** 파 크라이 2에서 **모든 생명체는 불을 피하거나 달아난다.** 게임플레이 프로그래머 장프랑수아 레베크는 불을 "범위 공포 주문"이라 불렀다. 적은 플레이어를 사냥하는 대신 제 목숨을 구한다. 트인 곳에서 측면을 도는 AI에게 불은 벽을 세우고 적을 한곳으로 모는 대응책이 된다 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)). 에일리언의 괴물은 불에 닿으면 물러나고, 불을 만난 일을 기억해서 다음에는 돌아 들어온다(3.2).

**소리.** 데이어스 엑스의 플레이어는 닫힌 문이 소리를 막으리라 기대했다. 스미스는 같은 글에서 '새가 흩어진다'를 세 단계로 그렸다. 반경 트리거에서 출발해 진짜 감각 자극에 반응하는 데까지 올라가는 단계다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)). 디스아너드 팀이 꼽은 이상적인 창발 순간은 **아까 낸 소리 때문에 경비가 고개를 돌려 버리는 것**이다. 남의 얼굴을 빌리는 능력(Semblance)을 만들 때는 "개는 반응하지 않아야 한다"처럼 감각마다 규칙을 따졌다 ([Game Developer](https://www.gamedeveloper.com/design/the-story-behind-the-design-of-i-dishonored-death-of-the-outsider-i-)). 하프라이프 2는 플레이어 쪽에서 소리를 읽게 했다. 건십 엔진의 음높이가 플레이어와의 상대 속도에 따라 바뀌어 귀로 위치를 잡는다. 반응 규칙 시스템은 인물이 플레이어를 발견하거나, 다치거나, 마지막 탄을 쏠 때 말하게 한다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)).

**빛.** 시프에서 보임은 발밑의 빛, 움직임, 드러남이고(3.1), 에일리언에서는 손전등이 거의 바로 들킨다(3.2). 스펙터가 든 도구 모음의 예는 불붙는 물건, 빛에 민감한 경비, 횃불이다 ([Game Developer](https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you)). (추론) 빛이 AI의 입력이 되는 순간 플레이어가 든 모든 불은 양날이 된다. 길을 밝히는 횃불이 몬스터에게는 표적이다.

**옮긴 물건.** 하프라이프 2는 함정을 남겼다. AI 길찾기가 **움직이는 물리 물체를 몰라서** NPC에게 미는 힘을 더 주고 복도를 넓혔다. 큰 물리 물체에 밀린 NPC가 끼기도 했다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 대신 개미귀신이 텀퍼에 반응하는 모습과 소리는 텀퍼가 무엇을 하는지 이해시켰다. 스카이림의 시선은 **머리 한가운데서 보는 곳까지 그은 선 하나**다. 그래서 머리에 씌운 양동이가 선을 끊고, 상인은 눈앞의 도둑질을 못 본다. 소리는 여전히 들킬 수 있다 ([Attack of the Fanboy](https://attackofthefanboy.com/?p=945754), 검색 요약). 쥐가 시체를 찾는다는 걸 배운 디스아너드 플레이어는 시체를 경비 곁으로 끌어다 놓아 주의를 돌렸다 ([PlayStation Blog](https://blog.playstation.com/2017/03/02/the-developers-of-prey-love-when-players-improvise/)). 프레이에서는 오퍼레이터로 변신한 QA 시험자를 다른 오퍼레이터가 공격하지 않았다. 그녀는 버그라 여겼고 프로듀서는 "완벽하게 작동한다"며 남겼다 ([Game Informer](https://gameinformer.com/b/features/archive/2016/12/23/seven-ways-prey-has-shocked-its-own-developers.aspx)). 외계 능력을 많이 얻을수록 '나이트메어'가 플레이어를 더 쉽게 쫓는 것도 설계 주문 '결과'의 일부다 ([PCGamesN](https://www.pcgamesn.com/prey/arkane-studios-design-principles)).

(추론) 스카이림의 양동이에서 플레이어는 맞게 짐작했다. 시선이 눈으로 모델링되어 있었기 때문이다. 그러나 세계는 뻔한 두 번째 단서(누가 내 머리에 양동이를 씌웠다)를 무시했다. 씌우는 일을 허락한다면 씌워진 쪽이 알아채야 한다. 닿음도 사건이다. 문이 닫힐 수 있다면 문은 AI의 귀에도 소리를 줄여야 한다. 그러지 않으면 플레이어는 속았다고 느낀다.

### 3.4 요소만: 블랙리스트와 히트맨은 바뀐 세계를 기억한다

**요소만.** 스플린터 셀 블랙리스트는 3인칭이지만 1인칭 던전에 쓸 장치가 많다. 톰프슨이 정리한 마틴 월시의 발표에 따르면 주 시야는 관 모양이고, 신호는 시간에 따라 쌓인다. 드러남은 **뼈대 여덟 곳을 향한 광선**으로 재고 자세마다 최소값이 있다. 문, 창, 불빛은 최근 상태 변화를 기억한다. **5초 전에 꺼진 불은 수상하고 5분 전에 꺼진 불은 수상하지 않다.** 소리 거리는 직선이 아니라 목을 지나는 길로 잰다. 그래서 **다른 방의 10 m 소리가 50 m로 셈해질 수 있다.** 화면 밖의 경비는 덜 듣는다. 외침은 "뭔가 봤다"부터 "저 불이 꺼졌다"까지 무엇을 지각했는지 단계별로 말한다. 무리는 동료가 사라진 걸 알아챈다. 경계 상태는 이유 없이 평온으로 돌아가지 않는다. 월시는 "멍청하게 느껴지는" 적은 이겨도 만족이 없다고 말했다 ([Game Developer](https://gamedeveloper.com/design/bringing-balance-to-stealth-ai-in-splinter-cell-blacklist)).

**요소만.** 히트맨의 NPC는 **자기가 아는 것으로만** 움직인다. 행동 트리가 한 레벨에서 300명 넘는 인물을 움직인다. 인물마다 공개·비공개 지식 기반에 마지막으로 본 위치와 **물건 이력**을 두어, 근처 물건이 사라지거나 손댄 흔적이 있으면 알아챈다. 변장, 시체, 플레이어에 대한 지식은 몇 개의 공유 서비스가 주기적으로 갱신하는데, 낡을 수 있어서 익스플로잇의 틈이 된다. 사건은 반경과 각도를 가진 **행동 구역**을 내보내 근처 NPC에게 쳐다보기, 피하기, 경계하기, 겁먹기, 엎드리기를 청한다. 총을 꺼내면 구역이 셋 생긴다. 사선 위는 엎드림, 가까이는 공황, 범위 안은 경계다. 같은 주먹싸움도 클럽에서는 평범하게, 패션 바에서는 놀랍게 읽히도록 레벨마다 구역을 조정한다. 공황에 빠진 군중은 출구로 흐르고 다시 가라앉지 않는다 ([Game Developer](https://gamedeveloper.com/design/the-ai-of-hitman-2016-)).

(추론) 두 게임에서 가져올 것은 같다. AI는 **세계가 어떻게 생겼었는지**(불, 문, 값진 물건의 자리)를 기억하고, 최근에 바뀐 것만 수상하게 여긴다. 중요한 물건마다 마지막으로 본 자리를 두고 NPC가 볼 때 비교하면 된다. 차기, 던진 항아리, 불, 외침은 반경, 각도, 종류를 가진 사건 구역을 내보내고, 몬스터는 가장 센 반응 하나를 고른다. 반응 종류가 적어야 읽힌다.

### 3.5 땅 울림은 아직 아무도 따로 만들지 않았다

이번 조사 노트에서는 **땅 울림을 독립된 AI 감각으로 모델링한 게임을 찾지 못했다.** 가장 가까운 선례는 시프와 에일리언의 발소리, 그리고 시프의 움직임에만 반응하는 뒤쪽 원뿔이다 ([Leonard](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-), [Revisiting](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)). 땅 울림은 선례 없이 우리가 정의하고 가르쳐야 하는 감각이다.

(추론) 땅 울림은 '발소리·충격' 꼬리표가 붙은 짧은 거리의 청각 채널로 두고 벽을 무시하게 한다. 납득을 위해 두 쪽에서 보여야 한다. 울림을 듣는 몬스터는 그 순간 몸으로 보여 준다(손바닥이나 귀를 땅에 댄다). 플레이어 쪽에도 울림이 보인다(천장에서 떨어지는 먼지, 떨리는 잔). 이 장을 합친 최소 지각 장비는 다섯이다. 시간에 따라 차는 시야 원뿔 몇 개와 발밑의 빛·움직임, 길을 따라 퍼지고 문에서 줄어드는 꼬리표 달린 소리, 짧은 거리의 땅 울림, 차이고 맞고 씌워지고 불에 닿는 닿음, 그리고 꺼진 불·열린 문·옮긴 값진 물건 같은 **최근 변화의 기억**이다. 단계가 오를 때마다 외침이나 몸짓이 나와야 음성 채팅에서 친구가 "쟤 들었어"라고 말할 수 있다. 불, 거대한 짐승, 빛을 꺼리는 몬스터 앞의 빛처럼 크고 단순한 공포 규칙은 플레이어가 AI를 직관적으로 무기로 쓰게 한다.

## 4. 글 없이 가르치기: 규칙 하나, 안전한 첫 만남, 과장된 반응, 그리고 목발 치우기

하프라이프 2의 개발자 해설은 글 없는 가르침의 교과서다. 순서는 늘 같다. 공간 하나에 새 규칙 하나, 위험 없는 첫 만남, 규칙을 확인해 주는 과장된 반응, 그리고 압박 속의 재사용이다.

던지기는 콤바인 경비가 깡통을 주워 쓰레기통에 넣으라고 시키는 이야기 장면 안에서 배운다. 턱 아래 놓인 '환영하는 상자'는 뛰어내려도 안전하고 그쪽이 길이라고 말한다. 시소는 질량과 경사로를 단순한 꼴로 먼저 보여 주고, 더 어려운 세탁기·경사로 퍼즐은 헬리콥터에 쫓긴 뒤의 쉼표가 된다. 떠 있는 다리와 나무 실패는 부력을 도구로 소개한다. **쌓기 튜토리얼은 더 복잡한 안을 시험해 보니 단순한 안보다 덜 가르쳤다** ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)).

라벤홈에서는 압박을 건다. 톱날 옆의 좀비 같은 '뻔한 설정'은 일부러 뻔하다. 정답 하나를 찾는 게 아니라 누구에게나 통해야 했기 때문이다. 페인트 통은 좀비에게 페인트를 튀겨서, 던진 물건이 중요하다는 기대를 굳힌다. 호퍼 지뢰는 플레이어가 곧바로 중력건을 써 볼 때 훨씬 잘 가르쳐졌다. 그래서 쇠판 하나로 그쪽을 슬쩍 밀고, 지뢰를 여러 개 두어 실험할 틈을 줬다. 독 헤드크랩은 혼자서는 플레이어를 죽이지 못하므로 좁은 방에서 처음 만나게 해서 그 방을 훈련장으로 썼다. 무엇보다 **탄약을 걷어 내** 물건으로 살아남게 했다. 중력건은 톱날을 쏘는 힘이 더 일찍 와야 한다는 플레이테스트 결과로 앞당겨졌다. 톱날은 라벤홈이 "진짜로 무엇에 관한 곳인지" 알려 준 물건이었다. 물리를 적에게 가져가는 것이다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)).

잘못된 신호는 잘못된 규칙을 가르친다. 중력건으로 툭 쳤을 때 좀비가 살짝 움찔하자, 한 시험자는 그게 통한다고 믿고 좀비가 죽을 때까지 계속 쳤다. 팀은 **움찔을 지웠다.** 쌓아서 빠져나가는 법을 가르친 튜토리얼은 나중에 팀이 막아 두려던 곳까지 쌓아서 빠져나가게 만들었다. 반대로 플러그마다 선을 보이게 이은 퍼즐은 선 하나로 장치를 이해시켰다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)).

보이지 않는 변수는 보여 줘야 한다. 시프는 개발 1년 반이 지나도록 은신이 "엉성했다." 플레이어는 경비 옆을 안 들키고 지나가는가 하면, 잘 숨었는데도 바로 들켰다. 문제는 **자기가 숨었는지 알 수 없다**는 데 있었다. 보임에 따라 밝아지고 어두워지는 아이콘, 라이트 젬이 이 억울함을 고쳤다 ([Game Developer](https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system)). 에일리언은 같은 일을 소리로 했다. 환풍구 소리를 괴물의 실제 위치에 두어 귀로 쫓는 법을 가르쳤다 ([Revisiting](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)).

다른 1인칭 게임도 같은 결론에 닿았다. 티어다운의 튜토리얼 집은 주어진 프로판 통으로는 일부러 부서지지 않아서 플레이어가 다른 도구를 찾게 만든다 ([SE Daily](https://softwareengineeringdaily.com/wp-content/uploads/2024/12/SED1772-Teardown.txt)). 다크 메시아는 가시 받침, 불, 절벽을 거의 모든 싸움터에 두어 발차기의 쓸모를 설명할 필요가 없게 했다 ([Wikipedia](https://en.wikipedia.com/wiki/Dark_Messiah_Might_and_Magic), 검색 요약). 디스아너드의 레벨 디자인 디렉터 크리스토프 카리에는 모든 플레이테스트 영상을 보며 적고, 플레이어가 길을 잃으면 "이끄는 작은 것"을 더한다 ([Game Developer](https://www.gamedeveloper.com/design/the-story-behind-the-design-of-i-dishonored-death-of-the-outsider-i-)). 스펙터는 스위치나 깜짝 놀람을 외울 때까지 되풀이하게 하는 '실패-학습-재시도' 고리를 나쁜 설계라고 경고했다 ([Game Developer](https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you)).

**요소만.** 왕눈은 붙인 부분 사이의 접착제를 보이게 남겼다. 무엇이 붙었는지 보여 주는 가장 분명한 방법이기 때문이다. 무엇을 붙이든 **같은 '붙는' 소리 하나**가 난다. 조나우 장치는 선풍기 같은 일상 물건을 닮아 한눈에 이해된다. 긴 것 둘을 붙이면 더 긴 것이 된다 ([Nintendo, 개발자에게 묻다 9권](https://www.nintendo.com/sg/interview/totk/04.html)). 히트맨은 열린 샌드박스 레벨을 튜토리얼과 선형 안내 층으로 받친다 ([Game Developer](https://gamedeveloper.com/design/video-how-i-hitman-i-guides-players-through-non-linear-level-design)). 야숨의 '삼각형 규칙'은 큰 삼각형을 이정표로, 중간 것을 시야 가림으로, 작은 것을 박자 조절로 쓴다 ([CEDEC 2017 번역](https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399)).

(추론) 동사마다(차기, 던지기, 밧줄, 불, 소리) '첫 만남 방'을 하나 짠다. 안전한 대상, 과장된 반응, 바로 옆의 두 번째 기회. 그다음 그 동사가 쉬운 답인 방을 둔다. 반응은 입력에 비해 작으면 안 된다. 작은 반응은 사실적이라서 남길 것이 아니라 잘못 가르치니 지울 것이다. 협동에서는 규칙을 처음 찾은 친구가 목소리로 나머지를 가르친다. 게임은 효과를 손가락으로 가리킬 만큼 크고 오래 보이게만 하면 된다.

**공개 수치 없음**: 규칙을 찾기까지 걸린 시간이나 찾은 플레이어 비율 같은 플레이테스트 수치는 공개된 것이 없다.

## 5. 범위와 시험: 표는 손으로 다 시험할 만큼, 번지는 것엔 첫날부터 상한

범위가 터지는 모습은 파 크라이 2가 가장 잘 보여 준다. 불은 처음에 **10 m × 10 m를 넘지 않는 풀밭**에만 쓸 계획이었다. 그런데 경영진은 사바나 전체와 모든 나무가 타기를 원했다. 한 시험에서 경비 대여섯 명이 있는 진지 근처의 폭발 통에 쏜 한 발이 연쇄를 일으켜 **약 2분 만에 몇 마일의 땅을 태우고** PC를 기어가게 만들었다. 팀은 전파를 제한하고 모든 입자를 시뮬레이션하지 않기로 했다. 레베크는 불에 1년 반을 썼고, 식생 시스템에는 한 개발자가 약 3년을 전업으로 매달렸다. 사바나 화재 영상과 박사 논문을 공부한 뒤 수학은 "모서리를 깎았다." 가장 오래 걸린 일은 현실과 놀이의 균형이었다 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)).

시스템 게임은 늦게 맞물린다. 시프는 50명 넘게 만들었고, 시스템이 "맞물린" 것은 본개발 약 15개월째, 출시 석 달 전이었다 ([Thief 포스트모템](https://www.gamedeveloper.com/design/postmortem-i-thief-the-dark-project-i-)). 데이어스 엑스는 AI를 진공 속에서 설계해서 마지막 날까지 바꿨다. 300쪽이던 설계 문서는 500쪽을 넘었다가 270쪽으로 잘렸다 ([데이어스 엑스 포스트모템](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)). 다크 메시아는 대부분의 레벨이 나온 뒤에 전투를 끝내서, 레벨이 전투와 잘 맞지 않았다 ([Game Developer](https://www.gamedeveloper.com/pc/gdc-arkane-s-colantonio-takes-on-first-person-melee)). 하프라이프 2는 많은 물리 소품을 시험하고 잘랐고, 라벤홈을 포함한 구역들을 통째로 옮겼다. 기능이 하나 늘 때마다 셰이더 변형이 곱해져 "수천 개의 셰이더"가 되었다는 해설은, 조합 폭발이 놀이 밖에서도 값을 매긴다는 것을 보여 준다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 드워프 포트리스(요소만)의 애덤스조차 "규칙을 모두 머리에 담기는 어렵다"고 말한다 ([Game Developer 문답](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams)).

제약이 설계를 낳기도 한다. 티어다운은 강도 구조에 닿기까지 약 2년 동안 시제품을 만들었고 ([SE Daily](https://softwareengineeringdaily.com/wp-content/uploads/2024/12/SED1772-Teardown.txt)), 지도를 작게 해서 플레이어가 구석구석을 배우게 했다 ([Game Developer](https://gamedeveloper.com/design/combining-bombastic-heists-with-a-fully-destructible-voxel-world-in-i-teardown-i-)). 복셀 데이터를 동기화하기 어려워서 멀티플레이는 결정론에 기댔다 ([80.lv](https://80.lv/articles/teardown-developer-breaks-down-multiplayer-and-voxel-destruction-tech), 검색 요약). 프레이의 보이지 않는 폴터가이스트는 온전한 생물 하나를 더 만들 자원이 없어서 태어났다 ([Game Developer](https://gamedeveloper.com/design/how-i-prey-i-s-designers-turned-technical-limitations-into-inspiration)). 시험 문화도 남았다. 프레이의 QA가 버그라 여긴 일이 기능으로 남았고 ([Game Informer](https://gameinformer.com/b/features/archive/2016/12/23/seven-ways-prey-has-shocked-its-own-developers.aspx)), 디스아너드는 플레이테스트 영상을 모두 본다 ([Game Developer](https://www.gamedeveloper.com/design/the-story-behind-the-design-of-i-dishonored-death-of-the-outsider-i-)).

**요소만.** 닌텐도는 시험을 장비로 만들었다. 야숨은 2D처럼 보이는 시제품에서 핵심 개념부터 시험했다 ([Engadget](https://www.engadget.com/2017/03/12/breath-of-the-wild-gdc-talk/)). 개발은 세 바퀴였다. 시제품(핵심 기능만, 옛 에셋 재사용), 본제작(모든 에셋, 다듬기 없음), 다듬기다. 시험자는 게임 안에서 버그를 올렸고 좌표, 장면, 사건 정보가 저절로 붙었다. 프로그래머는 **ZELDA_ERROR 검사 약 6,000개**를 심었고, 첫 시험 플레이는 이틀 동안 **617번 멈췄다.** 플레이어 경로 열지도와 죽은 자리를 모은 '게임 오버 뷰'는 자동 저장을 늘리게 했다. 본 빌드는 약 5분마다 나왔고 52%는 손으로, 48%는 Jenkins로 돌렸다 ([CEDEC 2017 번역](https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399)). 왕눈의 물리 팀은 매일 게임을 부쉈다. 울트라핸드가 애니메이션 물체(문, 톱니)와 부딪히자 모든 것을 물리 물체로 다시 만들었다. 문은 나무와 모터와 사슬이고, 바퀴는 바퀴와 모터와 축과 서스펜션이다 ([Digital Trends](https://digitaltrends.com/computing/how-nintendo-designed-tears-of-the-kingdom-physics)). 노이타는 세계를 64×64 픽셀 덩이로 나누고 체크무늬 네 차례로 갱신해서 스레드에 잠금이 필요 없게 했다 ([80.lv](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation/)). 드워프 포트리스는 시스템마다 따로 프로젝트로 만든 뒤 나중에 잇는다 ([Game Developer](https://gamedeveloper.com/design/-i-dwarf-fortress-i-figuring-out-how-to-simulate-the-universe-one-step-at-a-time)). 라리안은 새 원소 조합을 일찍 시제품으로 시험했다 ([PC Gamer](https://www.pcgamer.com/the-making-of-divinity-original-sin-2), 검색 요약).

(추론) 작은 팀의 결론은 넷이다. 첫째, 상호작용 표(행은 원소와 동사, 열은 재질과 AI 종류)를 문서로 두고 칸마다 헤드리스 시험을 하나씩 붙인다. 불이 짚을 붙이는가, 물이 횃불을 끄는가, 걷어찬 통의 소리를 몬스터가 듣는가. 이 표는 그대로 플레이어가 모르는 사이 배우는 규칙서다. 둘째, 번지는 모든 것(불, 물리 연쇄, 군중 공황)에는 첫날부터 상한을 건다. 셋째, 협동에서는 연쇄의 결과를 한 곳(호스트)이 정해서 네 화면이 같은 원인과 결과를 보게 한다. 티어다운이 결정론을 고른 것과 같은 문제다. 넷째, 플레이테스트 영상을 모두 보고 죽은 자리 지도를 만든다.

**공개 수치 없음**: 어느 팀도 상호작용 칸을 몇 개 시험했는지, 버그의 몇 할이 시스템 사이에서 났는지 공개하지 않았다.

## 6. 납득시키는 피드백: 원인이 앞이나 뒤에 보이면 자멸도 웃음이 된다

플레이어는 원인이 앞서 보였거나 뒤에라도 보이면 놀랍고 자멸적인 결과도 받아들인다. 원인이 안 보이면(숨었는데 들킴, 시체를 무시하는 경비) 받아들이지 않는다.

파 크라이 2의 플레이어는 바람을 거슬러 불을 놓거나 오르막에 서 있다가 제 불에 갇혔다고 털어놓는다. 가장 흔한 불만은 불을 다루기 어렵다는 것이었는데, 레베크는 그것을 농부의 쓰레기 불이 번지는 것처럼 재미의 일부로 본다 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)). PC 게이머는 불이 번지는 걸 지켜보는 일을 PC 게임의 위대한 순간으로 꼽았다 ([PC Gamer](https://www.pcgamer.com/great-moments-in-pc-gaming-watching-fire-spread-in-far-cry-2), 검색 요약). 에일리언의 괴물이 새 행동을 꺼내면 플레이어는 이유를 댈 수 있다. 행동이 죽음으로 풀리지 않으므로 알 수 없는 규칙에 벌받는 일이 없다. 불 앞에서 괴물이 쉭쉭대는 소리는 대치 상태를 알린다 ([The Perfect Organism](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation), [Revisiting](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)). 시프의 라이트 젬과 블랙리스트(요소만)의 단계별 외침은 같은 일을 한다. 성패를 가르는 숨은 변수를 계속 드러낸다(3장, 4장).

1인칭에서는 카메라가 곧 피드백 창이다. 다크 메시아는 1인칭 동작을 과장해서 카메라에서 읽히고 화면 가운데 가까이 맞게 했다. 거리 판단 문제를 끝내 풀지 못하자 **맞는 구역을 키워 아슬아슬한 빗맞음도 맞게** 했다 ([Game Developer](https://www.gamedeveloper.com/pc/gdc-arkane-s-colantonio-takes-on-first-person-melee)). 데스루프의 발차기는 결과를 몸으로 보여 준다. 애니메이션 디렉터가 물리 래그돌의 자세를 다듬었고, 충격은 직선 속도(세기)와 각속도(회전)를 더해 만들었으며, 다리는 조준점을 가리지 않게 오른쪽으로 비켰다 ([PlayStation Blog](https://blog.playstation.com/?p=355211)). 상식적인 결과가 늘 일어나도록 몰래 돕기도 한다. 데스루프는 절벽이나 깨지는 것 근처의 NPC를 찾아 그쪽으로 끌어당긴다 ([PlayStation Blog](https://blog.playstation.com/?p=355211)). 하프라이프 2는 장면이 요구할 때 스트라이더의 발이 자동차나 수송 컨테이너를 어김없이 걷어차도록 발 디딤 코드를 다듬었다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)).

**요소만.** 왕눈은 결과가 실망스럽지 않도록 퓨즈 물건마다 따로 손봤다 ([Nintendo](https://www.nintendo.com/sg/interview/totk/04.html)). 야숨 팀은 플레이어가 천재가 된 기분을 느끼는 순간을 노렸다 ([Nintendo Everything](https://nintendoeverything.com/?p=472483)). 히트맨의 시그니처 처치에는 표적의 결함에 대한 시적 정의, 흥미로운 '장난감 상자' 장치, "즙 많은 보상 연출"이 필요하다 ([TechRadar](https://www.techradar.com/gaming/how-does-ioi-come-up-with-hitman-world-of-assassinations-creative-murder-methods-its-senior-level-designer-says-its-a-combination-of-serving-poetic-justice-to-the-target-intriguing-toy-box-mechanics-and-a-juicy-payoff-presentation)). 노이타의 퓌르호는 기술보다 설계가 어려웠다며, 플레이어가 "무슨 일이 일어나는지 이해할지"를 가장 큰 질문으로 꼽는다. 그가 든 예는 적의 떨어지는 몸이 기름 등잔을 깨고, 그 기름이 적을 태운 장면이다 ([Game Developer](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-nolla-games-i-noita-i-)).

드워프 포트리스(요소만)의 술 취한 고양이는 납득의 교과서다. 2015년 선술집 업데이트 뒤 고양이들이 쏟아진 술을 밟고, 털을 핥다 술을 먹고, 취해 죽었다. 탄 애덤스는 "재밌다"면서도 너무 많이 회자된다고 했다 ([Kotaku](https://kotaku.com/dwarf-fortress-creators-favorite-bug-questions-the-natu-1833375249)). 원인은 털이 술잔의 액체 그릇 코드를 빌려 써서 최소 한 파인트가 한 번에 들어간 데 있다고 전해진다 ([커뮤니티 글](https://piefed.nullspace.lol/c/gaming/p/75894/what-s-going-on-over-at-dwarf-fortress), 검색 요약, 애덤스의 확인 없음). 단계마다 상식이었고, 틀린 것은 양뿐이었다. 애덤스는 체력 대신 몸 부위를 쓰는 이유를 "더 구체적이고 공감되는 이야기 순간, 오래 남는 결과"라고 말한다 ([Game Developer 문답](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams)).

(추론) '예측 가능하지만 놀라운'의 정체는 이렇다. 규칙 하나하나는 예측 가능하다. 놀라움은 어느 규칙들이 만나느냐에서 온다(몸이 등잔 위로 떨어지고, 기름이 쏟아지고, 적이 탄다). 놀라움이 숨은 규칙에서 와서는 안 된다. 실패가 날 때마다 셋을 묻는다. 원인이 전에 보였는가(바람, 기름 웅덩이, 열린 문). 후에 보이는가(그을음, 몬스터의 외침, 머리 위 양동이). 친구가 한 문장으로 설명할 수 있는가. 셋 다 아니면 피드백을 더하거나 규칙을 뺀다. 협동에서는 넷째 질문이 붙는다. **누구 탓인지 보이는가.** 사슬이 길어도 괜찮다. 고리 하나하나가 보이면 된다. 술 취한 고양이처럼 상식의 사슬로 생긴 버그는 이야기로 기억되고, 원인이 안 보이는 버그는 버그로 기억된다.

## 7. 익스플로잇과 실패: 살리고, 조이고, 막고, 신호를 지우고, 상한을 건다

익스플로잇은 알아볼 수 있는 몇 갈래로 나뉘고, 팀들은 갈래마다 다르게 다뤘다.

| 다룬 법 | 사례 | 그렇게 한 까닭 |
|---|---|---|
| 살리고 키운다 | 프레이: 레벨 디자이너가 해킹한 고정 포탑을 리프트로 발코니에 올리자 미믹을 죽였고, 그 뒤 "이제 포탑은 들고 다닌다"가 됐다. 오퍼레이터로 변신한 시험자를 다른 오퍼레이터가 안 쏜 일도 남겼다 ([Game Informer](https://gameinformer.com/b/features/archive/2016/12/23/seven-ways-prey-has-shocked-its-own-developers.aspx)) | 보이는 규칙에서 나왔고 재밌다. 더 좋은 규칙을 드러냈다 |
| 그대로 둔다 | 스카이림 양동이: 전 리드 브루스 네스미스는 개발 중 누구 머리에도 양동이를 씌워 보지 않았을 것이라 했다. 재출시 내내 살아남았고 폴아웃 4에서도 통했다 ([GamesRadar](https://www.gamesradar.com/games/the-elder-scrolls/ex-skyrim-lead-says-bethesda-never-even-tried-to-put-a-bucket-on-anyones-head-during-development-setting-players-up-for-one-of-the-most-iconic-exploits-in-rpg-history), [PC Gamer](https://pcgamer.com/tragic-skyrims-ultra-sneaky-bucket-trick-doesnt-work-in-starfield), 검색 요약) | 원인이 보이고 웃기다 |
| 조인다 | 다크 메시아의 발차기는 모든 빌드에서 가장 확실한 처치였다. 데스루프는 모르는 적만 한 번에 날리고, 아는 적은 짧은 틈 안에 다시 차야 날린다 ([Game Developer 분석](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-), [PlayStation Blog](https://blog.playstation.com/?p=355211)) | 보이지만 다른 선택을 지운다 |
| 조인다 | 데이어스 엑스: 외부 시험자들이 기술과 증강에 긴장이 없다고 봤다. 하비 스미스가 소모 자원과 증강의 에너지 비용을 더했다 ([포스트모템](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)) | 대가가 없다 |
| 막는다 | 오블리비언: 시험 중 스쿠마 중독자들이 암흑 형제단 퀘스트에 필요한 스쿠마 상인을 죽였다. 에밀 파글리아룰로는 AI가 퀘스트를 망친다며 래디언트 AI를 제한했다 ([GamesBeat](https://gamesbeat.com/dimming-the-radiant-ai-in-oblivion/)) | 저작한 내용을 지운다 |
| 신호를 지우고 조심스레 고친다 | 하프라이프 2: 움찔 제거, 늦게 찾은 '창밖으로 상자 던지기'는 보수적으로 고침, 종이 상자 통일, NPC에게 미는 힘 추가 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)) | 잘못된 규칙을 가르친다 |
| 상한을 건다 | 파 크라이 2의 불 전파 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)) | 연쇄가 놀이와 성능을 삼킨다 |
| 고치거나 규칙을 바꾼다 | 티어다운: 치운 바닥이 그대로 서 있던 버그를 출시 몇 달 뒤 고쳤다 ([SE Daily](https://softwareengineeringdaily.com/wp-content/uploads/2024/12/SED1772-Teardown.txt)). 스타필드: 양동이 같은 물건이 탐지를 막지 못하고, NPC 눈앞에서 물건을 들어 올리면 절도가 된다 ([PC Gamer](https://pcgamer.com/tragic-skyrims-ultra-sneaky-bucket-trick-doesnt-work-in-starfield), 검색 요약) | 명백히 틀린 결과이거나, 짐작을 앞지르는 지름길이다 |
| 이야기를 옮긴다 | 노이타: 마법에 죽은 NPC가 퀘스트를 막을까 봐 이야기를 책과 일기에 넣었다 ([4Gamer](https://www.4gamer.net/games/423/G042319/20190322105/)). 에일리언: 괴물이 뒤지지 않는 구역, 순간이동 금지 ([The Perfect Organism](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)) | 시뮬레이션과 이야기가 부딪힌다 |

계획하지 않은 창발은 자주 왔다. 데이어스 엑스 플레이어는 벽에 근접 지뢰를 박고 밟고 올라가 레벨 경계를 넘었다. 팀은 이것을 잡지 못했다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)). 스미스는 훗날 이것을 버그로 볼 것이 아니라 스튜디오가 미리 계획해야 할 즉흥의 상징으로 들었다고 전해진다 ([PC Gamer 좌담](https://pcgamer.com/the-designers-of-dishonored-bioshock-2-and-deus-ex-swap-stories-about-making-pcs-most-complex-games/2), 검색 요약). 디스아너드 2의 한 시험자는 두 능력을 이어 여러 표적을 한꺼번에 치웠고, 스미스는 "그런 게 되는 줄 몰랐다"고 했다 ([GameSpot](https://www.gamespot.com/articles/dishonored-2s-powers-can-be-combined-in-ways-the-d/1100-6440454/), 검색 요약). 데스루프는 다크 메시아의 발차기를 되살리면서 디스아너드에서 뺐던 이유도 밝혔다. 다른 시스템이 그 역할을 맡았기 때문이다. 낮은 발차기와 날아차기도 시험했고 날아차기는 버렸다 ([PlayStation Blog](https://blog.playstation.com/?p=355211)).

실패의 목록도 남았다. 데이어스 엑스의 피할 수 없는 경보는 은신 플레이어에게도 울렸다. 놀이 방식마다 길 하나씩 둔 '세 갈래' 지도는 다른 접근을 갑갑하게 했다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)). 하프라이프 2의 한 시험자는 스크립트로 넘어지는 장면을 피하려고 열 번 넘게 빠른 불러오기를 했다. 은신하는 플레이어는 제압 사격 장면에서 탄을 거의 쓰지 않아 탄약 균형이 깨졌다 ([Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 다크 메시아에서 불 마법을 고르면 싸움이 기름 항아리 찾기가 됐다 ([bit-tech](https://bit-tech.net/reviews/gaming/pc/Dark_Messiah_of_Might_Magic/2/), 검색 요약). 히트맨(요소만)의 '사고' 판정은 공식 문서가 없고 팬이 지도를 그렸다. 바나나 껍질 미끄러짐은 표적이 아닌 사람에게만 사고로 치고, 폭발이 둘째 폭발물을 터뜨려 죽이면 사고로 치며, 수상한 사고가 거듭되어도 아무도 조사하지 않는다 ([Steam 토론](https://steamcommunity.com/app/1659040/discussions/0/3805029361163409266), 검색 요약). 플레이어의 직관과 게임의 장부가 갈라지는 곳이 바로 여기다. 스펙터는 "플레이어는 게임을 부순다"고 경고했고 ([Game Developer](https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you)), 스미스는 게임을 깨는 익스플로잇에 대비해 시스템을 단단히 하라고 했다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)). 애덤스는 "내 기억에 남는 이야기는 모두 버그"라고 말한다 ([Game Developer 문답](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams)).

(추론) 모든 사례와 맞는 판정 규칙은 이렇다. 살린다: (1) 원인이 보이고 상식이며, (2) 대가나 위험이 있고, (3) 저작한 내용이나 다른 플레이어의 재미를 지우지 않는다. 셋 가운데 하나라도 아니면 상한을 걸거나, 조이거나, 그것을 부르는 신호를 지운다. 협동에서는 친구가 친구에게 쓰는 익스플로잇(눈 가리기, 넘어뜨리기, 불붙이기)이 (1)을 지키는 한 버그가 아니라 놀잇거리다. 사고와 범죄의 판정은 숨은 표가 아니라 본 사람의 기억에서 나와야 직관과 장부가 갈라지지 않는다.

## 8. 개발자의 의도와 평가: 사실보다 그럴듯함, 장면보다 시스템

이머시브 심 개발자들의 말은 한 방향이다. 리카르도 베어는 세계가 규칙대로 움직이고 그 규칙을 배우면 즉흥할 수 있다고 했다. 그 결과가 **"무엇이든 해 볼 수 있고, 통할지도 모른다"는 느낌**이다. 몰입은 현실적이라는 뜻이 아니지만 규칙은 일관되어야 한다. 프레이의 모습 바꾸는 외계인도 엄격한 행동 패턴을 따라서 플레이어가 내다보고 결국 다룰 수 있다 ([Game Developer](https://gamedeveloper.com/design/-i-prey-i-devs-explore-the-tenets-of-immersive-sim-design)). 콜란토니오는 AI에게 플레이어가 배우고 이용할 수 있는 행동이 있어야 한다고 했다 ([PlayStation Blog](https://blog.playstation.com/2017/03/02/the-developers-of-prey-love-when-players-improvise/)). 하비 스미스는 현실성보다 그럴듯함을 고른다. 경비의 출근길이 말이 되어야 한다는 식이다. 능력을 레벨로 잠그는 일정은 "훨씬 비싸고 훨씬 어렵더라도" 피한다 ([Game Developer](https://www.gamedeveloper.com/design/-i-dishonored-i-s-harvey-smith-player-choice-is-paramount-in-design)). 그에게 능력은 '스마트 폭탄'이 아니라 다른 놀이 방식이다 ([Game Developer](https://www.gamedeveloper.com/design/the-story-behind-the-design-of-i-dishonored-death-of-the-outsider-i-)). 그는 크게 다친 데이어스 엑스의 적이 달아나면서 계획에 없던 윤리적 선택이 생겼다고 적었다 ([Smith](https://mirror.deusexnetwork.com/planetdeusex.com/witchboy/articles/thefuture.shtml)).

워런 스펙터는 데이어스 엑스를 "플레이어 표현에 관한 게임"으로 보고 플레이어를 협력자로 대했다. 결과를 짐작할 수 있도록 현실 논리를 따르되, 재미와 현실이 부딪히면 재미가 이긴다. 개발 내내 가장 자주 나온 말은 "선택과 결과"였다. 팀 규칙에는 "목표를 도착 전에 보여 준다", "모든 장애물에 길을 둘 이상 둔다", "억지 실패를 피한다", "플레이어가 하고 NPC는 본다"가 있었다 ([포스트모템](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)). 2013년에 그는 창발을 "끝없는 새로움의 엔진"이라 부르면서도, 기술과 예술의 도전이 크고 어떤 플레이어는 자유에 겁먹는다고 경고했다 ([Game Developer](https://www.gamedeveloper.com/design/spector-go-emergent---game-design-is-not-all-about-you)). 파 크라이 2의 클린트 호킹은 몰입의 새 기준을 원했다 ([Game Developer](https://gamedeveloper.com/game-platforms/interview-how-i-far-cry-2-i-s-fire-fuels-spreads)). 티어다운의 구스타프손은 "파괴가 먼저였고" 배경은 나중에 맞췄다. 파괴는 "자유를 너무 많이" 줘서 보통의 레벨 관문을 깨뜨리지만, 빡빡한 자원 제한은 덜 재밌어서 버렸다 ([Game Developer](https://gamedeveloper.com/design/combining-bombastic-heists-with-a-fully-destructible-voxel-world-in-i-teardown-i-)).

**요소만.** 닌텐도는 '거짓말'을 숨기지 않는다. 도타의 물리 접근은 "하복 더하기 거짓말"로 요약됐다 ([Nintendo Everything](https://nintendoeverything.com/?p=472483)). 후지바야시 히데마로는 팀의 방법을 "곱하기로 만든다"(주인공의 능력 × 풍부한 세계)고 설명한다. 사내 플레이테스트에서 어떤 사람은 정교한 발명을 했고 어떤 사람은 효율만 쫓았다 ([Nintendo](https://www.nintendo.com/sg/interview/totk/04.html)). IOI는 플레이어가 "언제든 무엇이든" 할 수 있다고 느끼길 바라고, 게임을 "살아 있는 유기체"라 부르며, 시스템을 "오용"하라고 권한다 ([IOI Craft Talks](https://ioi.dk/careers/craft/craft-talks-game-design)). 애덤스는 기능을 그것이 더하는 이야기로 판단한다 ([Game Developer 문답](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams)).

평가 자료는 의도에 비해 적다. 파 크라이 2의 불은 사랑받았지만 통제하기 어렵다는 불만을 낳았다(6장). 다크 메시아는 무게감으로 칭찬받았지만 발차기가 모든 빌드를 삼켰고, 뻣뻣한 이동, 느린 뒷걸음, 무기 바꾸기 오류, 빈약한 가방이 불만이었다 ([Game Developer 분석](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 이스케이피스트는 스카이림의 양동이 강도를 플레이어 창의성의 증거라 불렀다 ([Escapist](https://www.escapistmagazine.com/skyrim-bucket-robbery-is-a-testament-to-player-creativity/), 검색 요약). 히트맨 에피소드 1의 GameSpot 리뷰(요소만)는 일관되지 않은 AI와 변장 의존을 비판했다 ([GameSpot](https://www.gamespot.com/reviews/hitman-episode-one-review/1900-6416378/), 검색 요약). 데이어스 엑스의 외부 시험자들은 기술과 증강에 긴장이 없다고 봤다 ([포스트모템](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)).

(추론) 의도와 평가를 겹치면, 칭찬은 "내가 생각한 게 통했다"에서 나오고 불만은 두 곳에서 나온다. "한 가지만 통한다"(발차기, 기름 항아리, 변장)는 곱하기가 한쪽으로 쏠린 것이고, "왜 그런지 모르겠다"(일관되지 않은 AI)는 납득의 실패다.

## 9. 종합: 직관성과 납득은 한 약속의 앞면과 뒷면이다

이번 역기획에서 바뀐 이해는 이것이다. 직관성과 납득은 두 기능이 아니라 **한 약속의 앞면과 뒷면**이다. 재질 표와 일관된 물성은 행동 전의 짐작을 맞게 하고, 흔적과 외침과 단계는 행동 뒤의 결과를 설명한다. 한쪽만 있으면 다른 쪽이 무너진다. 스카이림의 양동이는 앞면만 있는 경우다. 짐작(눈을 가리면 못 본다)은 맞았지만, 세계가 두 번째 단서(머리에 뭔가 씌워졌다)를 무시해서 익스플로잇이 전략이 됐다. 라이트 젬 이전의 시프는 뒷면이 없는 경우다. 규칙은 일관됐지만 결과를 보고도 다음을 짐작할 수 없어 운으로 읽혔다. 그래서 규칙 하나를 넣는 진짜 값은 구현이 아니라 **그 규칙이 모든 방, 모든 물건, 모든 몬스터에서 참이도록 지키는 일**이다. 사례의 실패 대부분(종이 상자, 문, 전화기, 움찔)은 칸이 모자라서가 아니라 칸이 어긋나서 났다. 작은 팀에게는 반쯤 지킨 300칸 표보다 끝까지 지킨 30칸 표가 낫다.

1~4인 협동은 이 약속에 한 줄을 더한다. 혼자 하는 이머시브 심에서 납득은 "왜 그랬는지 안다"에서 끝난다. 친구 넷이 하는 게임에서는 **"누가 그랬는지 가리킨다"**까지 가야 한다. 몬스터가 소리 낸 사람 쪽으로 고개를 돌리고, 불이 누군가 던진 횃불에서 보이게 번지고, 걷어찬 통이 쨍 소리를 내는 순간이 서로 탓하며 웃는 순간이다. 결과가 네 화면에서 다르게 보이거나 원인이 숨으면 친구 대신 게임을 탓한다. 그러니 협동에서 시스템의 결과를 한 곳에서 정하는 일은 네트워크 기술이 아니라 납득의 조건이다. 땅 울림처럼 선례가 없는 감각은 위험하다. 가르칠 것도 보여 줄 것도 모두 우리 몫이다. 그러나 바로 그래서, 다른 게임에 없는 읽기 쉬운 장면(천장 먼지가 떨어지고, 몬스터가 땅에 손바닥을 댄다)을 가질 기회이기도 하다.

**연구의 빈 곳.** 야숨의 원소와 재질 수(1차 출처 없음), 시프의 인식 상태 수와 바닥별 소음 값, 에일리언의 청각 반경과 원뿔 길이, 데스루프 발차기의 힘과 재차기 틈은 공개되지 않았다. 티어다운의 60초 경보는 커뮤니티 출처다. 히트맨의 공식 사고 규칙, 스카이림의 탐지 공식(UESP가 접근을 막음), 드워프 포트리스의 재질 속성 수는 찾지 못했다. 플레이어가 시스템 결과를 얼마나 이해하는지 잰 통제 연구는 없었다. 하프라이프 2, 프레이, 에일리언, 티어다운의 비평과 판매 자료는 이번에 모으지 않았다. 땅 울림을 따로 모델링한 게임은 이번 노트에서 찾지 못했다.

## 10. 다음 게임에 바로 쓰는 규칙, 시작값, 검사표

대상은 1~4인 1인칭 협동, 서양 중세 판타지다. 플레이어는 차고, 던지고, 나르고, 밧줄을 쓰고, 불을 붙이고, 소리를 낸다. 몬스터와 NPC는 소리, 빛, 땅 울림, 본 것에 반응한다. 핵심 플레이는 3초 안에 읽혀야 하고 글로 설명하지 않는다. 원칙은 **직관성**(누구나 처음 해 볼 것이 통한다)과 **납득**(잘못되면 왜인지 바로 안다)이다. 아래는 제안이다. 기획 문서가 이미 정한 규칙이나 값이 있으면 문서가 맞다. 기획의 선택이 필요한 곳은 **(디자이너)**로 표시했다. 수치는 `data/constants.yaml`의 시작값 후보다.

### 10.1 규칙 열여섯 줄

| # | 규칙 | 원칙 | 근거 |
|---|---|---|---|
| 1 | 화학은 원소(불, 물)가 재질을 바꾸는 길로만 일어난다. 재질끼리는 서로 바꾸지 않는다 | 직관성 | 야숨(요소만)의 세 규칙, 스미스의 전역 규칙 |
| 2 | 모든 사건은 자극을 낸다. 불은 빛과 타닥 소리, 충격은 재질의 소리와 (무거우면) 땅 울림, 물은 첨벙 소리. AI는 사건이 아니라 자극을 받는다 | 직관성, 납득 | 시프의 꼬리표 달린 소리, 스미스 |
| 3 | 물건마다 재질 하나. 타기·뜨기·깨지기·전기·맞을 때 소리·무게는 재질 표에서만 정하고, 방마다 덮어쓰지 않는다 | 직관성 | 하프라이프 2의 종이 상자 |
| 4 | 무게는 재질 밀도 × 보이는 부피다. 그림을 키우면 무게를 다시 계산한다 | 직관성 | 왕눈(요소만)의 나무판 |
| 5 | 할 것처럼 생긴 것은 한다. 제대로 못 하면 놓지 않는다 | 직관성 | 스미스의 전화기, 하프라이프 2의 미끄럼틀 |
| 6 | 불은 눈에 보이는 연료(짚, 천, 기름, 마른 나무)를 따라서만 번지고, 한 번의 불에는 범위 상한이 있다. 살아 있는 것은 불을 피한다 | 납득 | 파 크라이 2 |
| 7 | 소리는 길을 따라 퍼지고 닫힌 문에서 줄어든다. 플레이어가 듣는 소리와 AI가 듣는 소리는 같은 계산이다 | 직관성, 납득 | 시프, 데이어스 엑스, 블랙리스트(요소만) |
| 8 | 보임은 발밑의 빛, 움직임, 드러남으로 정한다. 자기가 얼마나 보이는지 늘 보여 준다. 불로 된 빛은 모두 물에 꺼지고, 꺼지는 순간 보임 계산에서도 빠진다 | 납득 | 시프의 라이트 젬과 물 화살 |
| 9 | 몬스터는 감각으로 얻은 것만 안다. 디렉터는 방향만 준다. 보이는 곳에서 생기거나 순간이동하지 않는다 | 납득 | 에일리언 |
| 10 | 경계는 단계로 오르고, 단계마다 외침이나 몸짓이 하나 나온다. 이유 없이 '모름'으로 돌아가지 않는다 | 납득 | 시프, 블랙리스트(요소만) |
| 11 | 꺼진 불, 열린 문, 옮긴 값진 물건은 최근일 때만 수상하다 | 직관성 | 블랙리스트(요소만), 히트맨(요소만) |
| 12 | 길찾기는 옮긴 가구를 안다. 막히면 밀거나 넘거나 부수고, 그 모습이 보인다 | 납득 | 하프라이프 2 |
| 13 | 발차기는 조작을 막지 않고 늘 같은 키다. 모르는 상대는 날아가고 아는 상대는 비틀거린다. 절벽과 깨지는 것 쪽으로 살짝 끌어당긴다 | 직관성 | 데스루프, 다크 메시아 |
| 14 | 밧줄은 성질 몇 개(묶는다, 오른다, 끈다, 탄다, 베인다)로 여러 질문에 답한다. 매달린 동안에도 차기와 던지기를 막지 않는다. 묶이는 곳은 생김새로 안다 | 직관성 | 프레이의 GLOO와 "F\*\*\* ladders", 다크 메시아의 밧줄 화살과 밧줄 끊기 |
| 15 | 몬스터는 되풀이한 전술로만 새 행동을 배우고, 플레이어의 죽음으로는 배우지 않는다 | 납득 | 에일리언 |
| 16 | 탓과 범죄는 본 사람의 기억에서만 나온다. 숨은 판정표를 두지 않는다. 연쇄의 결과는 호스트 한 곳이 정해서 네 화면이 같은 원인을 본다 | 납득 | 히트맨(요소만)의 사고 판정, 티어다운의 결정론(검색 요약) |

16번의 앞 두 문장은 "NPC는 본 것만 안다"는 지금의 NPC 엔진 방향과 같다.

### 10.2 상호작용 표 초안

원소와 충격이 재질에 하는 일이다. 칸마다 헤드리스 시험 하나를 붙인다. 초안이며 **(디자이너)**가 정한다.

| | 나무 | 천·짚·밧줄 | 기름 | 돌 | 쇠 | 도기·유리 | 생물 |
|---|---|---|---|---|---|---|---|
| 불 | 천천히 붙고 오래 탄다 | 곧 붙고 빨리 탄다. 밧줄은 끊어진다 | 웅덩이 전체가 한 번에 붙는다 | 안 탄다 | 안 탄다 | 안 탄다 | 데고 달아난다 |
| 물 | 뜬다. 불이 꺼지고 젖은 동안 안 붙는다 | 젖은 동안 안 붙는다 | 불이 꺼진다(단순한 쪽, 10.5 참고) | 가라앉는다 | 가라앉는다 | 가라앉는다 | 젖으면 몸의 불이 꺼진다 |
| 충격(차기, 던지기, 떨어짐) | 둔탁한 소리. 상자는 부서진다 | 작은 소리 | 담긴 그릇을 따른다 | 딱 소리, 구른다 | 가장 멀리 가는 쨍 소리 | 깨지며 큰 소리. 담긴 것이 쏟아진다 | 밀리고 넘어진다 |
| 전기(넣을 때만) | 안 옮긴다 | 안 옮긴다 | 안 옮긴다 | 안 옮긴다 | 옮긴다 | 안 옮긴다 | 멈칫한다 |

속이 빈 나무 통과 상자는 뜨고, 쇠 갑옷은 가라앉는다. 원소끼리는 "물이 불을 끈다" 하나만 두고, 전기를 넣으면 "물이 전기를 옮긴다"를 더한다. 쇠가 불에 달궈지는 것처럼 눈에 안 보이는 상태는 넣지 않는다. 결정을 바꾸지 않거나 보이지 않는 효과는 노이타의 교훈대로 뺀다. 그릇에 담긴 것(기름, 물, 술)은 그릇이 깨질 때 쏟아지되, 그릇마다 쏟아지는 양의 한도를 따로 둔다. 드워프 포트리스의 고양이는 한 규칙을 여러 주인이 같은 양으로 나눠 쓰다 생겼다.

### 10.3 시작값

| 항목 | 시작값 | 근거 | 맞추는 법 |
|---|---|---|---|
| 원소 | 2(불, 물). 전기는 원천이 있을 때만 셋째 | 야숨(요소만), 스미스 | 하나 더할 때마다 칸과 시험 수를 센다 |
| 자극 | 5(소리, 빛, 땅 울림, 본 것, 닿음) | 시프의 감각 둘을 넓힘(추론) | 자극마다 몬스터의 반응이 눈에 보이는지 본다 |
| 재질 | 7(나무, 천·짚·밧줄, 기름, 돌, 쇠, 도기·유리, 생물) | 추론 | 새 재질은 있는 원소만 쓴다 |
| 오래 남는 땅 상태 | 3 이하(기름, 물, 불) | 디비니티(요소만) 27종의 반대 | 셋의 색과 소리가 서로 달라야 한다 |
| 표를 통째로 곱하는 변형자 | 0 | 디비니티(요소만)의 축복·저주 | 없음 |
| 원소·충격 × 재질 칸 | 40 이하, 칸마다 헤드리스 시험 1 | 야숨(요소만)이 손으로 확인한 타기·뜨기 | 시험이 없는 칸은 넣지 않는다 |
| 경계 단계 | 4(모름, 갸웃, 찾음, 앎) | 시프의 이산 상태 | 단계마다 외침·몸짓 하나 |
| 몬스터 종류마다 지각 외침 | 8(단계 4 + 원인 4: 소리, 빛 바뀜, 땅 울림, 사라진 물건) | 블랙리스트(요소만)의 단계별 외침 | 녹화를 보고 친구가 원인을 맞히는지 |
| 자극에서 첫 반응까지 | 첫 몸짓이나 외침이 1초 안 | 3초 원칙, 시프의 반응 지연(공개 수치 없음) | "왜 들켰지?"가 나오면 '앎'까지의 시간을 늘린다 |
| 내려가기 | 한 번에 한 단계, 단계당 15초 | 시프의 단계별 하강(공개 수치 없음) | 플레이테스트 |
| 시야 원뿔 | 3(정면 좁고 멀리, 옆 넓고 가까이, 등 뒤 움직임만 2.5 m) | 시프 5개, 에일리언 4개. 2.5 m는 이미 정한 마을 목격 규칙과 같은 값 | 디버그로 원뿔을 그려 본다 |
| 소리 거리 | 길 거리로 잰다. 닫힌 문 하나마다 들리는 거리 ½ | 블랙리스트(요소만)의 10 m → 50 m, 데이어스 엑스의 문 | 문 하나를 사이에 두고 시험한다 |
| 변화 기억 | 30초 | 블랙리스트(요소만): 5초 전은 수상, 5분 전은 아님 | 플레이테스트 |
| 땅 울림 | 벽을 무시. 걷기 2 m, 달리기·뛰어내리기 6 m, 무거운 것 떨어뜨리기 10 m, 웅크려 걷기 0 | 공개 수치 없음. 가장 가까운 값은 에일리언 모션 트래커의 1.5 m | 플레이어 쪽 표시(먼지, 떨리는 잔)와 함께 맞춘다 |
| 난이도 한 단계 | 감각 거리 ×0.65 | 에일리언 쉬움: 시야와 이동 청각을 3분의 1 넘게 줄임 | 혼자 하는 판에서 먼저 맞춘다 |
| 몬스터 적응 문턱 | 같은 전술 3번 → 대응 행동 1. 죽음으로는 0 | 에일리언(3은 제안) | 적응이 일어난 순간을 몬스터의 몸짓으로 보여 준다 |
| 순간이동·눈앞 생성 | 0 | 에일리언: 12~18시간에 컷신 2번 | 없음 |
| 불 범위 | 한 번의 불은 10 m × 10 m 안. 연료가 끊기면 멈춘다 | 파 크라이 2의 첫 계획 | 성능과 함께 잰다 |
| 발차기 | 조작 잠금 0초. 비틀린 상대를 1초 안에 다시 차면 날아간다 | 데스루프(수치 비공개) | 아는 적에게 늘 통하면 줄인다 |
| 밧줄 | 매달린 동안 차기·던지기 잠금 0초 | 프레이 "F\*\*\* ladders" | 없음 |
| 3초 검사 | 처음 보는 사람이 원인과 결과를 3초 안에 가리킨다 | 기획 원칙 | 녹화 영상으로 잰다 |

### 10.4 검사표

| 언제 | 물을 것 | 아니면 | 이 검사가 막는 실패 |
|---|---|---|---|
| 물건을 넣을 때 | 재질이 하나인가? 생김새로 그 재질이 읽히는가? 무게가 크기와 맞는가? 할 것처럼 생겼는데 안 하는 것이 없는가? | 재질을 바꾸거나 물건을 뺀다 | 하프라이프 2의 종이 상자, 왕눈(요소만)의 나무판, 데이어스 엑스의 전화기 |
| 규칙을 넣을 때 | 원소→재질이나 자극→AI 통로를 지나는가? 플레이어의 결정을 바꾸는가? 칸이 몇 개 늘고 칸마다 시험이 있는가? 번진다면 상한이 있는가? | 빼거나 상한을 건다 | 노이타(요소만)의 팔다리와 건물, 파 크라이 2의 불 |
| 몬스터를 넣을 때 | 감각 목록이 있는가? 단계마다 외침·몸짓이 있는가? 옮긴 가구를 아는가? 무엇이 시야를 막는가(연기, 씌운 것)? 씌워지면 알아채는가? 불과 빛에 대한 반응이 표대로인가? | 감각이나 외침을 더한다 | 스카이림의 양동이, 하프라이프 2의 길찾기 |
| 동사나 도구를 넣을 때 | 첫 만남 방(안전, 과장된 반응, 두 번째 기회)과 그것이 쉬운 답인 방이 있는가? 잘못된 도구를 암시하는 작은 반응이 없는가? 조작을 오래 묶지 않는가? | 방을 더하거나 반응을 지운다 | 하프라이프 2의 움찔, 프레이의 사다리 |
| 실패가 났을 때 | 원인이 전에 보였는가? 후에 보이는가? 친구가 한 문장으로 설명하는가? 누구 탓인지 보이는가? | 피드백을 더하거나 규칙을 뺀다 | 라이트 젬 전의 시프 |
| 익스플로잇을 찾았을 때 | 원인이 보이고 상식인가? 대가나 위험이 있는가? 저작한 내용이나 다른 플레이어의 재미를 지우지 않는가? | 셋 다면 살린다. 아니면 조이거나, 막거나, 신호를 지우거나, 상한을 건다 | 프레이의 포탑, 다크 메시아의 발차기, 오블리비언의 상인 |
| 네트워크 | 네 화면이 같은 원인과 결과를 보는가? | 결과를 호스트가 정하게 한다 | 티어다운의 결정론(검색 요약) |
| 인원 | 혼자서도 모든 동사 조합이 통하는가? | 두 사람을 요구하는 조합을 고친다 | 기획 원칙 |
| 플레이테스트 | 영상을 모두 봤는가? 죽은 자리와 막힌 자리 지도가 있는가? | 영상과 지도를 남긴다 | 디스아너드의 카리에, 야숨(요소만)의 게임 오버 뷰 |

### 10.5 디자이너가 정할 것

| 정할 것 | 갈림 | 근거 |
|---|---|---|
| 몬스터가 근접 음성을 듣는가 **(디자이너)** | 듣는다: 목소리도 꼬리표 달린 소리로 다루고 크기를 늘 보여 준다. 안 듣는다: 어떤 몬스터도 듣지 않는다. 반쯤은 없다 | 시프의 꼬리표 달린 소리(추론) |
| 물이 기름불을 끄는가 **(디자이너)** | 끈다(단순, 디비니티와 같음) 또는 못 끈다(현실). 어느 쪽이든 모든 기름불에 같다 | 디비니티(요소만), 스펙터의 "물은 물이게" |
| 전기를 넣는가 **(디자이너)** | 넣으면 "쇠와 물은 옮긴다"를 어디서나 지킨다. 안 넣으면 번개도 뺀다 | 스미스의 전화기, 야숨(요소만)의 칼과 번개 |
| 머리에 씌운 것이 시야를 막는가 **(디자이너)** | 막는다면 씌워진 쪽이 알아채고 벗으려 한다. 안 막는다면 씌울 수 있는 물건도 그렇게 보이지 않게 한다 | 스카이림, 스타필드(검색 요약) |
| 불을 안 무서워하는 몬스터 **(디자이너)** | 둔다면 예외가 생김새로 읽혀야 한다(예: 살이 없는 해골) | 파 크라이 2의 "모든 생명체는 불을 피한다" |
