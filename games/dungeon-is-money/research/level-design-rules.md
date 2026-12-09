# 규칙은 많고 수치는 우리가 잰다: 1인칭 레벨 디자인 규칙과 기준

> 작성 2026-12-09 · 연구 보고서 · 고블린 소굴(옛 광산)을 설계하고 검사할 때 옆에 두고 본다. 기획 문서는 고치지 않는다.

1인칭 레벨 디자인의 전문 규칙은 뚜렷하고, 스튜디오가 달라도 서로 겹친다. 그러나 잴 수 있는 공개 수치는 드물고 몇 군데에 몰려 있다. 1인칭 팀들이 거듭 말하는 규칙은 다섯이다. **나무가 아니라 고리와 여러 입구로 짓는다**(데이어스 엑스, 데스루프, 디스아너드 2). **방마다 출구를 적게 두고 구역마다 다른 얼굴을 준다**(Skin Deep, 디스아너드 2). **목표를 길보다 먼저 보여 주고, 눈높이 위는 움직임·소리·빛으로 끌어 올린다**(하프라이프 2). **압박 뒤에는 반드시 쉼을 둔다**(레프트 4 데드, 하프라이프 2). **감각 규칙은 사실적이기보다 일관되고 읽혀야 한다**(시프, 파 크라이 6). 1인칭 출처에 공개된 수치는 엔진 상수(소스 SDK의 32×32×72단위 몸, 눈높이 64, 넘는 턱 18), 레프트 4 데드 감독의 정점 유지 3~5초·휴식 30~45초·무리 간격 90~180초·뒤에서 오는 무리 75%, 헤일로의 3초·30초·3분 겹 고리, 파 크라이 6의 들킨 뒤 1초 제압 유예, 스토커의 약 150m 정밀 시뮬레이션 반경, Shadows of Doubt의 시민 하루 4~10번 이동 정도다. 탐지 1~2초, 5m 규칙, 뼈 8개 가시선 같은 촘촘한 잠입 수치는 3인칭 게임(라스트 오브 어스, 스플린터 셀 블랙리스트)에서 나왔으니 요소만 빌린다. 1인칭 팀 어디도 경비 시야의 각도와 거리, 순찰 주기, 엄폐물 간격, 랜드마크가 보이는 거리, 고리나 갈래의 수, 방당 NPC 밀도, "다 됐다"의 수치 기준을 공개하지 않았다. 그래서 판마다 배치가 바뀌고 지도가 없는 고블린 소굴에서는 규칙을 우리가 직접 재는 검사로 바꿔야 한다. 시드마다 고리, 출구, 플레이 방식별 길, 흐름 거리, 흙바닥 노출 구간을 자동으로 세고, 플레이테스트에서는 갈림길에서 고르는 시간, 입구 방향 가리키기, 기억으로 그린 지도, 동선 분포를 잰다. 찾은 출처 어디에서도 완성을 절대값으로 판정하지 않았다. 다음 판 테스트의 흔적이 의도한 곳에 모이면 끝이었다(헤일로 3의 정글).

## 이 문서를 읽는 법

세 연구 노트(길 찾기·공간 심리·박자·큰 구조·가르치기, 잠입·사회 샌드박스, 치수·검증·절차적 생성·협동·인구)를 하나로 묶었다. 근거의 등뼈는 1인칭 게임이다. 장마다 규칙, 1인칭 근거와 수치, 출처, 공개 수치가 없는 곳의 순서로 쓴다. 1~10장은 주제별 근거이고, 11장이 고블린 소굴에 바로 쓰는 규칙, 시작값, 검사표다.

| 표시 | 뜻 |
|---|---|
| 표시 없음 | 1인칭 게임의 근거다. 개발자 발표, 개발 해설, 엔진 코드, 개발사 글 |
| **요소만** | 1인칭이 아닌 게임(3인칭, 탑다운, 2D)이나 실제 공간에서 왔다. 요소 하나만 빌리고 배치 규칙의 근거로 쓰지 않는다 |
| **일반** | 장르와 상관없는 이론, 지각 연구, 계획 방법 |
| **추론** | 출처의 규칙이나 수치에서 이 보고서가 끌어냈다. 단위 환산도 여기에 든다 |
| **공개 수치 없음** | 찾은 출처에 수치가 없다. 우리가 정하고 재야 한다 |
| **검색 요약** | 검색 결과의 발췌만 보고 본문은 열지 못했다. 확인 전에는 시작값으로만 쓴다 |
| **팬 자료** | 공략, 위키, 커뮤니티 역설계, 미리보기 기사. 개발사의 말이 아니다 |

밸브의 개발 해설은 팬 위키 Combine OverWiki의 녹취에서 인용한다. LDB는 서명 없는 온라인 책 The Level Design Book이다. 게임의 시점은 출처에 없으면 일반 지식으로 정했다. 스카이림은 1인칭을 고를 수 있는 게임으로 친다. 수치는 원 게임의 값이다. 우리에게 옮길 때는 `data/constants.yaml`의 시작값 후보로만 쓴다.

## 1. 길 찾기: 플레이어는 앞과 아래만 본다, 위는 움직임·소리·빛으로 끈다

Dan Taylor(스퀘어 에닉스 몬트리올)의 "좋은 레벨 디자인의 열 가지 원칙"(GDC 2013, 글 두 편)은 숫자가 거의 없는 질적 원칙이다. 지도 없는 1인칭 레벨에 무게가 실리는 것은 셋이다. **#1 돌아다니는 것 자체가 재미있어야 한다.** 미러스 엣지는 아트 스타일로 길을 가리키고(사무실 화면보호기까지), 길 찾기와 부딪치지 않게 전투를 가볍게 둔다. 모던 워페어 2의 "Favela"는 일부러 헷갈리게 만든 미로로 긴장을 만든다. **#3 무엇을 할지는 말하되 어떻게는 말하지 않는다.** **#7 길로 난이도를 고르게 하고, 위험과 보상은 고르기 전에 보여 준다.** 주 경로는 보통 실력에 맞추고, 더 어렵거나 쉬운 길을 곁가지로 낸다 ([Taylor 1부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-1-), [Taylor 2부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-2-)). 레인보우 식스를 만든 Brian Upton은 GDC 2007에서 Lynch의 도시 다섯 요소(길, 가장자리, 구역, 마디, 랜드마크)를 레벨에 옮겼다. 길은 명시적(복도)이거나 암묵적(틈과 장애물)이고, 플레이어는 가던 방향을 지키려 한다. 가장자리(문, 모퉁이)를 넘을 때마다 새것, 곧 전망이나 매복이나 지나온 곳을 돌아보는 시야가 나와야 한다. 일은 마디에서 일어나고, 구역은 주제와 소품으로 정한다. 실패 유형은 둘이다. "비밀 통로"는 엉뚱한 랜드마크, 가볍게 보이는 길, 시야 원뿔 밖의 가장자리에서 생기고, "판잣집"은 쌓아 올림 없이 마디만 많을 때 생긴다. 그가 준 유일한 숫자는 "잘못된 문간" 지침이다. **다가가는 거리는 목표 크기와 비슷해야 한다.** 10m짜리 마디라면 약 10m를 다가간다 ([Upton 2007](https://gamedeveloper.com/game-platforms/post-gdc-i-rainbow-six-i-s-upton-talks-landscaping-game-worlds)).

1인칭에서 가장 많이 인용되는 사실은 **플레이어가 위를 잘 보지 않는다**는 것이다. 하프라이프 2 해설에서 Eric Kirchmer는 테스터들이 시타델을 자주 놓쳤다고 말한다. 모니터에서는 깊이를 읽기 어렵고 FPS 플레이어는 앞이나 아래를 보기 때문이다. 그래서 시타델 쪽으로 나는 새를 더했다 ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 눈높이에서는 4~5층 건물이 시타델을 가리고, 광장의 선전 화면 오벨리스크가 방송과 높이로 시선을 위로 끈 뒤, 시타델 전경이 오벨리스크를 배경 삼아 드러난다. 원칙은 "강요하지 말고 암시하라"이고, 카메라를 빼앗지 않고 건축과 NPC 반응을 쓴다 ([McBride-Charpentier 2008](https://gamedeveloper.com/design/how-designers-turn-heads)). 로스트 코스트의 Robin Walker도 같은 말을 한다. 플레이어는 가는 방향을 본다. 절벽을 오르게 해서 위를 보게 만들어야 위에서 내려오는 적을 알아본다. 보지 못한 위협에 죽으면 불공정하게 느낀다 ([로스트 코스트 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2:_Lost_Coast)). 운하의 문은 단서를 단계적으로 늘린 예다. 까마귀가 진자 들보로 눈을 끌었는데도 문이 열린 것을 놓치는 플레이어가 있어 연기, 경적, 회전등을 더했다 ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). LDB의 방법도 같다. 레벨의 모든 것이 길잡이이고, 약하게 시작해 테스트에서 필요가 보일 때만 강하게 올린다 ([LDB 길 찾기](https://book.leveldesignbook.com/process/blockout/wayfinding)).

길잡이 수단의 세기를 잰 공개 자료는 LDB의 추정뿐이고, LDB 스스로 이것을 비과학적 추정이라고 적었다 ([LDB 길 찾기](https://book.leveldesignbook.com/process/blockout/wayfinding)).

| 길잡이 수단 | 알아채고 쓰는 플레이어 비율(LDB 추정) | 1인칭 예 |
|---|---|---|
| NPC나 동물 따라가기 | 7% | 하프라이프 2의 새, Proteus, 스카이림의 여우 |
| 소리 | 15% | — |
| 구도와 시야선 | 35% | — |
| 빛과 색 | 40% | 레프트 4 데드의 조명, 어두운 주황 바탕의 밝은 파란 문 |
| 세계 안의 표지 | 40% | — |
| 바닥 구성 | 55% | 팀 포트리스 2의 바닥 선 |
| 반복 | 60% | — |
| 연출 장면 | 70% | 하프라이프 2의 NPC 길잡이 |
| 자원과 빵 부스러기 | 80% | — |
| 눈앞의 위협 | 93% | — |
| 늘 켜진 UI | 97% | 콜 오브 듀티, 바이오쇼크의 목표 표시 |
| 넘을 수 없는 벽 | 98% | — |

이 표에서 우리에게 걸리는 점은 둘이다(추론). 광산 사회와 소리가 기댈 수단(NPC 따라가기 7%, 소리 15%)이 가장 약하다. 이것들은 눈에 보이는 단서를 돕는 데 그쳐야 한다. 반대로 눈앞의 위협(93%)은 가장 센 길잡이다. 포식자와 경비는 그 자체로 플레이어를 민다.

빛과 색은 1인칭 근거가 두텁다. 하프라이프 2 해안 장에서는 어두운 굴 끝에 밝은 빛을 두었고(Randy Lundeen), 그 빛은 아직 그리지 않은 지형도 가렸다 ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). Thirty Flights of Loving의 헷갈리던 복도는 조명, 시야를 여는 잘라낸 벽, 비스듬한 모퉁이, 높이 변화, 질감 변화로 고쳤고, 매번 다 필요하지는 않았다. 스크린숏을 찍어 채도를 빼고 흐리게 하는 **흐림 시험**으로 눈이 머무는 곳을 본다 ([Blendo 2026](https://blendogames.com/news/post/2026-06-xx-leveldesign_readability/)). 디즈니랜드에서 온 Scott Rogers의 규칙(요소만)도 같다. 출구만 남기고 어둡게 하고, 흐리게 봤을 때 주 경로가 가장 밝아야 한다 ([Rogers 강연 메모](https://craphound.com/disneylandleveldesign.txt)). 어둠은 "할리우드 어둠"(일반)으로 만든다. 어둡게 느껴지되 실제로 어둡지 않게, 방향 있는 주변광으로 일부 그림자만 0% 검정에 닿게 하고, 테두리 빛으로 실루엣을 살린다. 완전한 암흑은 손전등 공포 게임이 고른 고긴장 장면에만 쓴다 ([LDB 어둠](https://book.leveldesignbook.com/process/lighting/darkness)). 색은 **한 색에 한 뜻**이다. 미러스 엣지의 빨강은 플레이어의 길에만 쓰고 다른 데는 쓰지 않는다 ([Tiercelin 2017](https://gamedeveloper.com/design/practical-guide-on-first-person-level-design)). 폰 레스토프 효과(일반)에 따르면 균일한 바탕에서 크기, 모양, 색, 밝기, 간격이 다른 것이 눈에 띄고 기억된다. 플레이어는 배운 단서를 찾으므로 색 약속은 일관될 때만 통하고, 노랑과 하양은 대부분의 게임 팔레트에 드물어 표지로 쓰인다 ([Krsova 2022](https://lkrsova.github.io/blog/vonrestorff-effect)). 반론도 있다. 레메디의 Mikael Kasurinen은 Control Resonant에서 노란 페인트를 피했다. "여기로 가라"는 느낌이 들면 더는 플레이어의 결정이 아니라는 이유다. 이 게임의 시점은 출처에 없다 ([Game Developer 2026](https://www.gamedeveloper.com/design/control-resonant-director-lays-out-case-for-avoiding-excessive-yellow-paint-)).

길의 위계와 출구 수도 1인칭 근거가 있다. 넓은 길은 주 통로, 좁은 길은 보조로 읽히지만 맥락이 이긴다. 잠긴 듯한 큰 문 옆에서는 작은 문이 주 통로로 읽힌다. 멀티플레이 맵은 대부분 길이 1~3갈래이고, 갈래가 너무 많거나 위계가 없으면 미로가 되어 플레이어가 길을 잃는다. 곤 홈은 날개가 갈라지는 저택을 무대로 골라 허브와 바퀴살 구조를 받쳤다 ([LDB 동선](https://book.leveldesignbook.com/process/layout/flow/circulation)). Skin Deep 팀은 출구 다섯 개짜리 방이 읽기 어렵다는 것을 보고 공간마다 출입구 수를 줄여 머릿속 지도를 그리게 했다. 숫자 기준은 주지 않았다 ([Blendo 2026](https://blendogames.com/news/post/2026-06-xx-leveldesign_readability/)). 디스아너드 2 태엽 저택의 Christophe Carrier는 **길고 좁고 벽을 감아 도는 통로가 플레이어를 헷갈리게 하는 가장 쉬운 방법**이라며 피했다. 뒷길은 큰 공간과 눈으로 이어 두었고, 방마다 실제 쓰임새를 주어 주의 깊은 플레이어는 표시 없이도 다시 길을 찾게 했다 ([태엽 저택](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)). Tiercelin은 랜드마크를 크고, 밝고, 색 있게 두라고 한다(미러스 엣지의 Shard, 배틀필드: 배드 컴퍼니 2의 발파라이소 등대, 거점 깃발 A·B·C가 늘 보이는 Arica Harbor). 비슷한 복도는 독특한 소품과 계단의 층 번호로 구별한다 ([Tiercelin 2017](https://gamedeveloper.com/design/practical-guide-on-first-person-level-design)). 데이어스 엑스: 맨카인드 디바이디드는 건물과 지하철역에서 나올 때 랜드마크가 보이게 두었고 ([Douce 2017](https://gamedeveloper.com/design/level-design-lessons-learned-building-i-deus-ex-mankind-divided-i-s-prague)), 프레이는 깊은 곳으로 갈수록 건축을 브루탈리즘으로 바꿔 구역을 갈랐다 ([프레이](https://gamedeveloper.com/design/designing-i-prey-i-s-sci-fi-space-station-to-be-like-a-mega-dungeon-)).

사람과 사회도 길잡이가 된다. 하프라이프 2에서는 목표를 잊는 플레이어에게 일시정지 메뉴보다 인물이 목표를 다시 말해 주는 편이 잘 통했다(Kirchmer) ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). LDB는 무리를 따라가는 "사회적 길 찾기"를 플레이어 전략의 하나로 꼽는다 ([LDB 길 찾기](https://book.leveldesignbook.com/process/blockout/wayfinding)). 작은 연구(요소만. 탑다운인 A Short Hike와 3인칭인 Sable, 3명이 90분씩, 저자들 스스로 예비 결과라 함)에서는 Lynch의 다섯 요소 가운데 랜드마크와 가장자리만 나왔고, NPC가 기준점, 따라갈 대상, 길을 알려 주는 이로 강하게 나왔다 ([Boakye 외 2025](https://cs.wellesley.edu/~pmwh/mvmap/papers/open_world_elements/open_world_elements.html)). 야생의 숨결(요소만)은 탑을 고르게 흩어 놓은 초기 계획이 오히려 플레이를 이끌리는 직선처럼 만들고 동선을 몇 갈래에 몰리게 한 것을 히트맵으로 봤다. 지형을 세 크기로 나누는 "삼각형 규칙"과 보이는 정도를 달리한 "중력"으로 바꾸자 히트맵이 고르게 퍼졌다 ([CEDEC 2017 번역](https://gist.github.com/idbrii/e39fe96279aa1670319bfa521d907399)). Robert Yang은 시프와 디스아너드 같은 이머시브 심이 랜드마크의 중력 대신 "얼마나 잠입하기 좋은가"라는 놀이 유도로 플레이어를 끈다고 짚었다 ([Yang 2017](https://www.blog.radiator.debacle.us/2017/10/open-world-level-design-spatial.html)).

재는 법은 관찰이다. 밸브는 완전히 막히기 전에는 테스터를 돕지 않았다. 자료를 깨끗하게 지키기 위해서다(John Morello). 실력이 다른 테스터가 다른 길 찾기 문제를 드러냈고, 초보가 가장 많이 드러냈다(Tom Leonard) ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 플레이어가 기억으로 그린 맵 모음 Mapstalgia는 "플레이어 머릿속 지도에 가장 가까운 것"이다 ([LDB 길 찾기](https://book.leveldesignbook.com/process/blockout/wayfinding)). **공개 수치 없음**: 랜드마크가 보이는 거리, 갈림길 사이 간격, 표지 밀도, 소리로 길 찾기의 측정값, 눈높이보다 얼마나 위에 두면 못 보는지는 어느 출처에도 없다.

(추론) 광산은 긴 시야선이 드물어 Upton의 "가장자리 중심" 리듬이 기본이 된다. 그러면 모든 문턱이 무언가를 드러내야 하고, 방향 감각은 먼 랜드마크 하나보다 구역의 얼굴(재질, 빛, 소리), 독특한 소품, 지나온 곳을 돌아보는 전망 자리에 기대야 한다. 고블린의 일상 동선을 주 통로에 두면 "무리 따라가기"가 쓸모 있는 곳으로 이끈다. 배치는 판마다 바뀌어도 단서의 문법(길, 오를 수 있음, 출구나 바깥 빛)은 하나로 고정한다.

## 2. 공간 심리: 낮고 어둡고 둘러싸인 곳이 안전해 보여도, 안전은 규칙이 정한다

두 학파가 있다. 건축을 배운 Christopher Totten은 조망-피난 이론을 쓴다. 조망은 트이고 드러난 땅, 피난처는 둘러싸이고 그늘진 채 숨어서 내다보는 자리이고, 순서는 **피난처 → 조망 → 다음 피난처**다. 피난처마다 다음 트인 구간을 살피고 건널 계획을 세운다 ([Totten 2011](https://www.gamedeveloper.com/design/designing-better-levels-through-human-survival-instincts)). LDB는 이 이론의 증거가 약하다고 본다. 2016년 연구 34편의 메타분석은 조망은 지지했지만 피난은 지지하지 않았다. 그래서 시야선, 전망 자리, 엄폐, 둘러싸임 같은 평범한 말을 쓰고, **안전은 기하가 아니라 게임 상태**라고 한다. 엘든 링(요소만)의 토론장은 보스를 잡고 축복이 생긴 뒤에야 안전한 곳이 된다 ([LDB 조망-피난](https://book.leveldesignbook.com/process/blockout/massing/prospect-refuge)). 1인칭 사례는 두 읽기를 모두 받친다.

기하가 안전을 말하는 1인칭 근거부터 본다. 하프라이프 2의 개미귀신 해변에서 **바위는 피난처, 모래는 드러난 땅**이다. 개미귀신이 발소리를 듣기 때문이다. 땅 울림을 듣는 포식자에 가장 가까운 1인칭 선례다 ([Totten 2011](https://www.gamedeveloper.com/design/designing-better-levels-through-human-survival-instincts)). Totten은 낮은 천장, 그늘, 둘러싸임이 안전하게, 넓고 트이고 높은 곳이 드러나게 읽힌다고 한다. 난간 있는 높이는 든든하고 난간 없는 높이는 아찔하다. 좁은 곳에서 다가오는 적은 사실상 벽이 된다. 그림자는 공간을 숨겨 두려움을, 그늘은 물건을 흐려 호기심을 만들고, 둘을 섞으면 하프라이프 2: 에피소드 1과 레프트 4 데드의 "분위기의 모호함"이 된다. 상자는 들고 다니는 피난처다 ([Totten 2011](https://www.gamedeveloper.com/design/designing-better-levels-through-human-survival-instincts)). Upton은 레인보우 식스가 짧은 시야선, 안전한 길, 위험한 가장자리로 밀실 공포를 만들고, 고스트 리콘이 긴 시야선, 위험한 길, 더 안전한 가장자리로 광장 공포를 만들었다고 한다. 경이는 긴 길, 우뚝한 랜드마크, 오르막, 크기의 변화에서 나온다 ([Upton 2007](https://gamedeveloper.com/game-platforms/post-gdc-i-rainbow-six-i-s-upton-talks-landscaping-game-worlds)).

시프의 잠입 공간 규칙은 Randy Smith의 GDC 2006 강연 "Level Building for Stealth Gameplay"에서 나왔다. 슬라이드는 공개되지 않았고 Robert Yang의 요약으로 전해진다("valence"라는 이름도 Yang이 붙였다) ([GDC Vault](https://gdcvault.com/play/1013211/Level-Building-for-Stealth), [Yang 2011](https://www.blog.radiator.debacle.us/2011/07/dark-past-part-4-useful-post-or-randy.html)). 공간은 네 축에서 잠입에 좋거나 나쁘다. **가림**(높은 곳에서 살필 수 있는가, 사각 모퉁이가 있는가), **그림자**(빛에 드러나는가), **소리**(쇠, 대리석, 물 바닥은 시끄럽고 밝게 비춰야 한다. 카펫과 풀은 조용하다), **영역**(경비의 시야 원뿔과 청각 범위. 경비는 가끔 영역을 비워 줘야 한다)이다. 무른 엄폐(그림자, 덤불)는 NPC의 눈만 막고 단단한 엄폐(벽)는 모두의 눈을 막는다. 짧은 엄폐는 순찰이 오면 위험해지고 긴 엄폐는 안전하다. 가운데 벽을 빙 돌아 추격을 따돌리는 "빙글빙글" 배치가 있다. 규칙은 여섯이다. 실패할 확률이 0인 길을 두거나, 적어도 그렇게 보이게 한다. 무너지는 플레이어를 레벨로 추스르게 해서 죽음이 긴장을 끊지 않게 한다. 들키면 바로 실패하는 잠입은 쫓기는 상태를 없애므로 나쁘다. **나쁜 구역 둘을 바로 잇지 않고 사이에 좋은 완충 구역을 둔다.** 길은 체력이 바닥이고 화살이 없는 플레이어를 기준으로 그린다. 길이 적고 타이밍에 기대는 움직임이 많을수록 잠입하기 나쁘다.

압축과 해방은 밸브가 실제로 쓰는 장치다. 이음목은 작고 둘러싸이게 둔다(Lundeen). 해안 장의 어두운 굴은 밝은 빛으로 끝난다. 로스트 코스트는 밝고 트인 곳에서 좁고 닫힌 제단방으로 들어가고(Viktor Antonov), 동적 톤매핑은 어두운 굴과 햇빛 사이에서 눈이 적응하는 것을 흉내 내며 화면 가운데에 더 큰 무게를 둔다(Chris Green). 수도원 안뜰은 퍼즐이 경보를 울리기 전까지 비어 있어 살필 시간을 준다(Walker) ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2), [로스트 코스트 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2:_Lost_Coast)). Totten(일반)의 "도착"도 같다. 둘러싸인 공간 뒤의 큰 공간은 더 커 보이고, 어두운 공간 뒤의 밝은 공간은 더 돋보인다 ([Totten 2014](https://gamedeveloper.com/design/excerpts-from-an-architectural-approach-to-level-design)). Taylor #9(일반)는 몸에 견준 높이를 준다. **무릎 아래 창은 힘과 엿보기를, 어깨 위 창은 쫓김과 갇힘을** 말한다 ([Taylor 2부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-2-)). 1인칭은 눈높이가 고정이라 이 규칙이 그대로 옮겨진다(추론). 굴을 내려다보는 구멍은 통제를, 수직갱 바닥에서 올려다보는 구멍은 갇힘을 말한다.

1인칭은 사냥꾼을 더 무섭게 만든다. 에일리언: 아이솔레이션 팀은 3인칭 카메라를 시험해 보고 덜 무섭다는 것을 알았다. 에일리언이 플레이어가 아니라 캐릭터를 쫓는 것 같았기 때문이다. 그래서 1인칭을 골랐고, 플레이는 약한 플레이어의 "머물까, 갈까" 결정으로 모인다 ([Parkin 2015](https://gamedeveloper.com/design/how-creative-assembly-brought-fear-to-i-alien-isolation-i-)). Frictional의 Thomas Grip은 플레이어가 스스로 겁먹게 하라고 한다. 빈 공간이 상상을 붙잡지만 효과는 금방 닳는다. SOMA는 레벨마다 빛 쓰임, 의도한 분위기, 적 밀도를 적은 표를 두었다 ([Graft 2014](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)). Tiercelin은 엄폐(플레이어를 지킴)와 가림(정보를 숨김)을 나눈다. 엄폐가 많고 가림이 적을수록 안전하게 느낀다. 미러스 엣지는 높이 자체를 위협으로 쓴다 ([Tiercelin 2017](https://gamedeveloper.com/design/practical-guide-on-first-person-level-design)). Rogers(요소만)는 좁은 곳은 위험, 넓은 곳은 탐험이라고 한다 ([Rogers 강연 메모](https://craphound.com/disneylandleveldesign.txt)).

**공개 수치 없음**: 안전하거나 위험하게 읽히는 천장 높이와 폭은 어느 출처에도 없다. 남는 것은 몸에 견준 Taylor의 창 높이와, 두 사람이 어깨를 나란히 할 만큼만 넓어서 좀비 하나도 진짜 위협이 되는 레지던트 이블(요소만)의 복도뿐이다 ([Totten 2014](https://gamedeveloper.com/design/excerpts-from-an-architectural-approach-to-level-design)). Totten 책의 압축, 해방, 문턱 장은 읽지 못했다.

(추론) 땅 울림을 듣는 포식자에게는 개미귀신 해변과 시프의 시끄러운 바닥 규칙이 바로 맞는다. 흙은 울려서 드러난 땅이고, 돌 턱·널빤지 길·가구는 조용한 피난처다. 시프를 따라 시끄러운 바닥은 밝게 비춰 위험이 읽히게 하고, 흙 구간 둘을 조용한 완충 없이 잇지 않는다. 사회 샌드박스에서 안전은 체계의 상태다. 고블린 식당은 기하가 아니라 사회 규칙 때문에 안전하다. 배치가 판마다 바뀌므로 그 상태는 빛의 색과 소리로 늘 같게 알린다.

## 3. 박자: 정점 3~5초, 휴식 30~45초, 그리고 3초·30초·3분의 겹 고리

업계는 박자를 강도 점수의 오르내림으로 계획한다. 강도는 0~10이나 0~100%의 감으로 매기고 분 단위 시간에 그린다. 강도는 난이도보다 긴장이나 걸린 것에 가깝다. 밸브는 장면을 탐험, 전투, 연출, 퍼즐로 나눴고, GDC 2014에서 하프라이프 2: 에피소드 2의 화이트 포레스트 여관 장면을 그래프로 보였다(LDB를 거쳐 인용). 포털은 따로 만든 장면 수십 개 가운데 좋은 것을 골라 엮는 "장면 더미" 방식으로 만들었다 ([LDB 박자](https://book.leveldesignbook.com/process/preproduction/pacing)).

1인칭에서 박자에 굳은 숫자를 공개한 체계는 **레프트 4 데드의 AI 감독** 하나다 ([Booth 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)).

| 항목 | 값 | 덧붙임 |
|---|---|---|
| 생존자 강도가 오르는 때 | 받은 피해(양에 비례), 쓰러짐, 턱에서 끌려가거나 밀려남, 가까운 감염자의 죽음(거리에 반비례) | 시간이 지나면 0으로 줄지만 감염자와 싸우는 동안은 줄지 않는다. 4명 가운데 최댓값을 쓴다 |
| 쌓기 | 강도가 정점 문턱을 넘을 때까지 위협을 가득 | |
| 정점 유지 | **정점에 닿은 뒤 3~5초** | |
| 정점 사그라짐 | 강도가 정점 범위를 벗어날 때까지 최소 위협 | 지금 싸움은 끝까지 두고, 자연스러운 쉼이 올 때까지 휴식을 시작하지 않는다 |
| 휴식 | **30~45초, 또는 다음 안전실 쪽으로 충분히 나아갈 때까지** | 떠돌이도, 무리도, 새 특수 감염자도 없다 |
| 무리 | **90~180초 무작위 간격**(보통 난이도), 20~30마리 | 크기는 막 나온 뒤의 최소에서 시간이 갈수록 최대로 |
| 무리의 방향 | **75%는 뒤에서** | 떠돌이와 특수 감염자는 보통 앞에서 만나므로 |
| 보스 | 탈출로를 따라 N단위마다, 탱크·위치·없음을 섞은 덱에서, 같은 것 연속 없음 | 박자 조절을 받지 않는다 |
| 원칙 | "알고리즘은 난이도가 아니라 박자를 조절한다" | 세기는 같고 빈도만 바뀐다 |

Booth는 카운터 스트라이크의 뾰족한 박자에서 영감을 얻었다. 변하지 않는 끝없는 전투는 지치게 하고, 긴 무활동은 지루하다.

헤일로의 Jaime Griesemer는 "30초의 재미"가 잘못 읽힌다고 말한다. 같은 30초를 끝없이 복사하라는 뜻이 아니라, 30초마다 다른 환경, 무기, 탈것, 적으로 하라는 뜻이다. 그의 말로는 헤일로의 어떤 30초도 되풀이되지 않는다. Chris Butcher와 함께한 GDC 2002 강연에서 AI는 약 30초 단위로 결정하고, 임무 설계는 약 3분 단위(증원, 후퇴)로 움직였다. 그는 이것을 **3분 고리 안의 30초 고리 안의 3초 고리**라고 불렀다 ([Engadget 2011](https://www.engadget.com/2011-07-14-half-minute-halo-an-interview-with-jaime-griesemer.html)). Taylor가 #8에서 든 메달 오브 아너의 "전투 순간"은 30초~5분짜리 전투 조각을 따로 시험해 다시 엮는 방식이다 ([Taylor 2부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-2-)).

하나뿐인 포식자의 박자는 에일리언: 아이솔레이션의 **위협 게이지**가 쥔다. 에일리언이 걸어서 가까이 있거나, 시야에 있거나, 금방 닿을 거리에서 동작 추적기에 잡히면 게이지가 오른다. 정점이 되면 감독이 에일리언을 옆 구역이나 환기구로 보내 숨 돌릴 틈을 준다. 새 행동은 시간에 따라 풀리지만 **플레이어가 죽어서 풀리는 일은 없다** ([Thompson 2017](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)).

밸브의 해설은 쉼을 압박 바로 뒤에 둔다. 헬리콥터에 쫓긴 뒤 햇빛 드는 운하에서 조용한 퍼즐을 풀게 해서 대비로 피로와 단조로움을 막았다(David Speyrer). 전속력 에어보트가 볼거리를 다 지나쳐서 중간중간 내리게 했다(Dave Riller). 레이븐홈은 싸움 전에 아트와 조명으로 천천히 긴장을 쌓는다(Dario Casali). 물리 도구를 익힌 뒤에야 좁은 곳에서 트인 투기장으로 넘어간다(Steve Bond). 테스터들이 그리고리의 광장을 "날아서 지나가자" 모퉁이와 구석에 위협을 두어 늦췄다. 다리를 되돌아오는 길에는 건십을 더했다(Matt Boone) ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). LDB는 천천히 시작하라고 한다. 하프라이프는 6분짜리 트램으로 시작하고, 둠과 퀘이크는 조용한 방으로 시작한다. 계속된 고강도에 플레이어는 무뎌지고, 10분 넘는 보스전은 고역이 된다. 끝판을 최고 강도로 만들지 않는다. 하프라이프 2는 마지막 장에서 플레이어를 압도적으로 강하게 만들고, 포털은 미리 암시한 단순한 퍼즐로 끝낸다 ([LDB 박자](https://book.leveldesignbook.com/process/preproduction/pacing)). Upton의 말로 줄이면 "쉬는 시간이 없으면 올라갈 일도 없다" ([Upton 2007](https://gamedeveloper.com/game-platforms/post-gdc-i-rainbow-six-i-s-upton-talks-landscaping-game-worlds)).

박자를 차트로 그리는 방법도 공개되어 있다. Mark Davies(2009)는 박자를 네 성분으로 나눈다. **이동 충동**은 뒤의 위협, 앞의 분명한 목표, 시간 제한, 좁은 복도, 눈길 끄는 물건, 앞장서는 NPC가 높이고, 볼거리, 장애물, 앞의 위협, 높은 긴장, 트인 길과 여러 갈래, 줍기, 대화가 낮춘다. **위협**은 실제 위험, **긴장**은 느끼는 위험이다. 잠입의 긴장은 들킬까 두려움이고, 긴장이 높으면 걸음이 느려진다. **템포**는 행동의 세기와 필요한 집중이다. 그는 콜 오브 듀티 4의 "All Ghillied Up" 약 10분을 시간 구간으로 나눠 매우 낮음부터 매우 높음까지 매겼다 ([Davies 2009](https://www.gamedeveloper.com/design/examining-game-pace-how-single-player-levels-tick)). Mike Lopez(2008, 일반)는 계획 비율을 준다. 1~10의 상대 점수를 쓰고 핵심 사건마다 앞뒤로 쉼을 둔다. 장소마다 고강도 사건을 최소 3개, 레벨마다 5~6개를 떠올린 뒤 덜고, 첫 레벨 2~3개에서 마지막 레벨 5~6개로 늘린다. 레벨 목표 시간은 모두 같거나 늘게(편차 약 5%), 정점 간격은 같거나 좁아지게 하고, 30초 눈금을 긋는다. 일정 위험에 대비해 10~20%를 덜고, 20% 넘는 강도 상승은 표시하며, 4~6주마다 다른 사람이 모르는 채로 다시 매긴다 ([Lopez 2008](https://www.gamedeveloper.com/design/gameplay-fundamentals-revisited-part-2-building-a-pacing-structure)).

**공개 수치 없음**: 쉼과 강도의 보편 비율은 없다. 레프트 4 데드 값은 보통 난이도의 협동 슈터에 맞춘 값이고, Lopez의 값은 계획 비율이지 플레이 시간의 비율이 아니다. 암네시아와 SOMA의 박자 수치도, 둠(2016) 투기장 박자를 다룬 GDC 2018 강연의 내용도 얻지 못했다 ([GDC Vault](https://gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in)). 데드 스페이스 2가 약 15분 동안 적을 보여 주지 않았다는 예는 요소만이다 ([Taylor 1부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-1-)).

(추론) 1~4인 협동 잠입에 포식자가 하나 있다면, 레프트 4 데드의 감독과 에일리언의 위협 게이지를 합친 것이 가장 가까운 검증된 모형이다. 플레이어마다 강도를 재서 최댓값을 쓰고, 정점이 이어지면 포식자가 물러난다. 3~5초와 30~45초는 법칙이 아니라 튜닝의 출발값이다. 헤일로의 세 층은 체계적 놀이를 잴 수 있게 나눈다. 약 3초(한 동작), 30초(한 조우), 3분(한 구역)이다. 절차적 생성은 30초와 3분 층을 바꾸고 3초 동사는 건드리지 않는다. 쉼터를 운하처럼 눈에 보이는 곳에 두면 지도 없는 광산에서 방향 기준점도 된다.

## 4. 큰 구조: 나무가 아니라 고리, 막다른 길은 이유가 있을 때만

1인칭 실무는 나무보다 고리와 여러 입구를 강하게 고른다. 데이어스 엑스 사후 분석에서 Warren Spector가 1997년에 세운 규칙은 이렇다. 모든 장애물에 길이 둘 이상이다. 퍼즐이 아니라 문제를 낸다(디자이너의 의도를 맞혀야 풀리는 해법은 없다). **목표를 먼저 보여 준다**(닿거나 설명하기 전에 목적지나 수수께끼를 보게 한다). 모눈종이가 아니라 3D로 생각한다. **고리와 여러 입출구를 고르고, 막다른 길은 전술적 의미가 있을 때만 둔다.** A에서 B로 곧장 가는 굴은 피한다. 반응할 기회가 없는 상황에 플레이어를 두지 않는다. 1998년에 Harvey Smith가 장소마다 여러 길로 닿게 하라는 규칙을 더했다. 실제로는 시뮬레이션이 해법이 저절로 나올 만큼 깊지 않아서, 문제마다 **기술의 길, 행동의 길, 인물과 상호작용하는 길의 세 갈래**를 명시적으로 만들었다. 호텔과 사무실 건물은 나쁜 게임 공간이었고, 사실성과 재미가 부딪히면 현실이 졌다 ([Spector](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)).

막다른 길을 막는 1인칭 근거는 더 있다. 데스루프의 맵 "Complex"(Sylvain Menguy)는 막다른 길과 빠져나갈 수 없는 긴 복도를 금지해서 구역 사이를 빨리 옮겨 다니게 했고, 출발 길 셋이 보스 투기장의 입구 둘로 모인다 ([LDB 주 경로](https://book.leveldesignbook.com/process/layout/criticalpath)). 디스아너드 2의 Steve Lee는 장애물마다 해법을 여럿 두고, 죽이지 않는 길에는 이야기의 이유를 붙이라고 한다. 히트맨 2(요소만)의 Zi Peters는 건축 도면이 막다른 길을 만들기 쉬우니 고리를 지어 달아나거나 숨을 길 없이 갇히는 일이 없게 하고, 블록아웃 단계에서 경비와 표적의 순환을 시험하라고 한다 ([Yarwood 2020](https://gamedeveloper.com/design/from-pen-and-paper-to-blockouts-how-level-designers-craft-iconic-stealthy-encounters)). 프레이의 Ricardo Bare는 탈로스 I를 아르스 파탈리스의 던전을 본뜬, 하나로 이어진 "거대 던전"으로 지었고, 잠긴 문과 숨긴 열쇠로 진행을 막지 말라고 했다 ([프레이](https://gamedeveloper.com/design/designing-i-prey-i-s-sci-fi-space-station-to-be-like-a-mega-dungeon-)). 골든아이 007에서는 건축가가 시작, 출구, 적을 생각하지 않고 공간을 짓고 디자이너가 나중에 채웠다. Martin Hollis는 이를 "반게임 디자인"이라 불렀고, 여러 길이 있는 사실적이고 비선형적인 느낌이 나왔다 ([LDB 주 경로](https://book.leveldesignbook.com/process/layout/criticalpath)).

LDB는 배치 유형을 정리했다. 복도는 내리막, 일방 낙하, 밝은 빛으로 빨라지고 곁방, 오목한 자리, 얼룩진 빛으로 느려진다(P.T.는 같은 복도를 약 12번 돌린다). 되돌아오는 길에 출구가 보이는 막다른 복도(Dear Esther), 가운데 기둥을 도는 "빙글빙글", 출구와 입구를 막는 투기장, 허브와 바퀴살(바이오쇼크의 의료 구역)이 있다. **허브는 들를 때마다 바뀌어야** 되짚기처럼 느껴지지 않는다. 허브로 돌아오는 것 자체가 쉼의 보상이 되고, 막힌 허브는 시간이 지나며 지름길을 연다. 스카이림의 던전은 입구로 되돌아오는 고리를 쓴다. 은근한 고리는 자연스럽고 너무 편한 고리는 꾸민 티가 나며, 이미 치운 곳을 되짚는 것은 지루하다 ([LDB 유형](https://book.leveldesignbook.com/process/layout/typology)). 곤 홈은 현관에서 지하실까지 주 경로가 있는 허브와 바퀴살 저택이다. 조사형 레벨은 단서마다 새 구역으로 보내기보다 한 공간에 머물며 익숙해지게 해야 한다(Gaynor와 Craig, GDC 2015) ([LDB 동선](https://book.leveldesignbook.com/process/layout/flow/circulation)).

되짚기의 값을 치르는 1인칭 방법은 여럿이다. 헤일로 3의 "The Ark"는 돌아가는 길에 탱크를 준다 ([Taylor 2부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-2-)). 하프라이프 2는 다리를 되돌아오는 길에 건십을 더했다 ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 헤일로의 The Maw는 앞서 쓴 기하를 다시 썼다. Jason Jones는 그러지 않았으면 게임이 두세 레벨 짧아졌다고 했다. Silent Cartographer는 섬을 두 방향으로 돌 수 있다(Martin O'Donnell) ([헤일로 해설](https://halopedia.org/Halo:_Combat_Evolved_developer_commentary)). 하프라이프 2는 투기장 앞의 일방 낙하로 익숙한 곳으로 물러나지 못하게 하고(Jakob Jungels), 헬리콥터를 잡기 전까지 바퀴로 여는 문으로 투기장에 가두며(Quintin Doroquez), 바다로 헤엄쳐 나가려는 테스터를 거머리로 막았다(Chris Green) ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 헤일로 3의 정글에서는 테스터 약 30명이 30분 뒤 흩어져 있어서 내려가기만 되는 턱을 더했고, 다음 판의 위치 점이 모였다 ([Wired 2007 사본](https://wirednews.pages.dev/2007/08/ff-halo-2)).

레프트 4 데드는 구조를 숫자의 장으로 만든다. **흐름 거리**는 출발 안전실에서 모든 내비 영역까지 걸어서 가는 거리이고, 흐름이 커지는 쪽을 따라가면 늘 출구에 닿는다. **탈출로**는 출발에서 출구까지 가장 짧은 길이다. 감독은 둘로 적과 물건을 놓고, 어떤 자리가 무리의 앞인지 뒤인지 판단한다. 무기 상자는 디자이너가 후보 자리를 여럿 두고 감독이 고른다 ([Booth 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)).

절차적 생성에서 고리를 보장하는 방법은 1인칭 밖에서 나왔다(요소만). Joris Dormans의 순환 생성(탑다운 Unexplored)은 생성기가 고리보다 가지를 치기 쉬워 막다른 길이 눈에 띈다는 데서 출발한다. 순환의 종류는 길고 안전한 길과 짧고 괴물 많은 길의 두 갈래, 자물쇠와 열쇠(길 A의 잠긴 문, 길 B의 열쇠, 다시 A로), 지름길, 열쇠를 집어야 켜지는 함정, 뒤에서 닫히는 귀환로, 주로 주 경로 밖에 두는 위험한 자물쇠다. **평균 맵은 두어 개의 겹친 순환을 갖고**, 순환은 겹칠 수 있으며, 아뮬렛을 들고 나와야 하므로 던전은 양방향으로 풀린다 ([Thompson 2021](https://gamedeveloper.com/design/unexplored-s-secret-cyclic-dungeon-generation-)). 큰 순환 종류는 24개이고, 고리 하나를 그리는 데 규칙 약 40개가 들며, 5×5 평면 격자에 20개 층이다. 일방 문이 되짚기를 줄이고, 자물쇠는 물건, 스위치, 지식일 수 있으며, 반드시 풀어야 하는 단단한 자물쇠와 돕기만 하는 무른 자물쇠가 있다. 일부 보상은 약 올리듯 손 닿지 않는 곳에 둔다. Dormans는 작은 레벨이 큰 레벨보다 생성하기에 더 재미있다고 했다 ([Boris the Brave 2021](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/)). 디즈니랜드의 Rogers(요소만)는 호기심에 보상하는 곁가지("주의를 흩는 손가락")와 아는 곳으로 돌아오는 길을 말한다 ([Rogers 강연 메모](https://craphound.com/disneylandleveldesign.txt)).

**공개 수치 없음**: 고리 수와 막다른 길 비율의 기준은 없다. 수는 Dormans의 "두어 개"(요소만)뿐이다. 목표당 길 수의 규칙도 없다. 데이어스 엑스의 세 갈래는 한 게임의 실무다. 방당 출구 수도 Skin Deep의 "다섯은 읽기 어렵다"와, Tiercelin이 든 MAZE의 안전 구역(네모난 방, 면마다 문 하나, 건너는 데 30초 이하)이 전부다 ([Tiercelin 2017](https://gamedeveloper.com/design/practical-guide-on-first-person-level-design)).

(추론) 생성된 1인칭 잠입 레벨의 구조 검사는 여섯으로 모인다. 주 그래프에 순환 하나나 둘이 있다. 붐비는 길에 막다른 길이 없고, 길 밖의 막다른 길은 보상이나 숨을 곳으로 값을 치른다. 방마다 출구가 둘 이상이되 다섯보다 적다. 장애물마다 해법이 두세 종류다. 일방 밸브와 귀환로 변화로 지루한 되짚기를 줄인다. 입구에서 시작하는 흐름 거리 장이 있다. 원정이 걸어 나오는 것으로 끝난다면 돌아가는 길은 설계해야 할 장면이다. 새 위협, 닫힌 길, 반대편에서 연 지름길 가운데 하나가 바뀌어야 한다.

## 5. 가르치기: 압력 없는 고정된 곳에서 한 번 가르치고, 같은 문법으로 계속 시험한다

밸브식 **가르치기 → 시험 → 비틀기**는 행동을 가르치고, 알려 주면서 알아보는지 시험하고, 덜 알려 주면서 틀을 비틀어 기억을 시험한다. 비틀기는 시험 바로 뒤에 두지 않고 띄운다. 포털의 10, 12, 15, 18번 방이 예다. 밸브의 1차 설명은 읽지 못했고 LDB가 2차 출처다 ([LDB 박자](https://book.leveldesignbook.com/process/preproduction/pacing)). Taylor #4는 레벨마다 새 메커니즘이나 옛것의 변주를 하나씩 넣으라 하고, 스카이림의 Todd Howard식 "배우기 → 놀기 → 도전 → 놀람" 고리를 든다 ([Taylor 1부](https://gamedeveloper.com/design/ten-principles-of-good-level-design-part-1-)). 슈퍼 마리오 3D 랜드의 하야시다 고이치(요소만)는 레벨마다 분명한 개념 하나를 기승전결로 펼치고, 설문 대신 테스터의 얼굴을 보며, 거듭 죽으면 도움을 준다 ([Nutt 2012](https://www.gamedeveloper.com/design/the-structure-of-fun-learning-from-i-super-mario-3d-land-i-s-director)).

하프라이프 2 해설은 1인칭에서 가르치기가 실패하는 곳을 자세히 남겼다 ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)). 모든 플레이어가 중력총을 배우도록 억지스러운 상황을 만들었고 창의성을 조금 잃었다(Kerry Davis). 레이븐홈에서는 탄약을 빼서 중력총을 쓰게 했고(Steve Bond), 구멍 위 철판으로 중력총 쪽을 슬쩍 밀었다(Dario Casali). 테스터가 레버와 울타리를 잇지 못해 레버가 부러지게 만들었다. 압박 속에서 녹아내리는 효과를 못 알아봐서 압력 없는 훈련방을 더했지만 결과는 반반이었다(Ido Magal). 길 뒤에 둔 수류탄 상자 때문에 막힌 테스터를 위해 창 너머로 수류탄이 보이게 했다(Aaron Seeler). 썸퍼는 눈, 소리, 개미귀신의 반응으로 가르쳤고 대부분 혼자 알아냈다(Adrian Finol). **압박 속의 플레이어는 더 센 입자와 소리 피드백이 있어야 피해를 알아챘고**(Jeff Lane), 적을 보느라 HUD와 레이저 점을 놓쳤다(Eric Smith). 초반에 물건을 쌓아 탈출하게 가르친 것은 나중에 다른 곳에서 막아야 하는 버릇이 되었다(Eric Smith). 말하지 않아도 플레이어는 "사람이 지은 곳에는 보상이 있고 자연에는 없다"는 규칙을 배웠다(Jeff Lane).

읽히기와 행동 유도는 치수의 일관성에서 나온다. Skin Deep 팀은 치수를 표준화해서 오를 수 있는 것, 들어갈 수 있는 것, 나갈 수 있는 것을 한눈에 알게 했고, 머리 공간이 애매한 비탈벽 같은 "금지 건축"을 없앴다. 기준은 최악의 경우, 곧 총에 맞고 있을 때다. 자리마다 카메라를 흔들어 무엇이 보이는지 보고, 애매한 곳은 처음 보는 사람에게 보이고, 흐림 시험을 한다. 그래도 믿을 만한 검사는 플레이테스트뿐이다 ([Blendo 2026](https://blendogames.com/news/post/2026-06-xx-leveldesign_readability/)). Yoder의 퀘이크 검사표는 두 질문이다. 플레이어가 목표를 아는가. 해법을 예상하고 계획할 수 있는가. LDB는 배치도만으로는 레벨이 되는지 알 수 없고 블록아웃과 플레이테스트만이 알려 준다고 덧붙인다 ([LDB 배치](https://book.leveldesignbook.com/process/layout)).

**목표를 길보다 먼저 보여 준다**는 규칙은 1인칭 근거가 가장 두텁다. 데이어스 엑스의 규칙 ([Spector](https://www.gamedeveloper.com/design/postmortem-ion-storm-s-i-deus-ex-i-)), 오벨리스크를 배경 삼은 시타델 ([McBride-Charpentier 2008](https://gamedeveloper.com/design/how-designers-turn-heads)), 마을을 돌아보고 다음 목적지를 엿보게 하는 레이븐홈 끝의 지붕 ([하프라이프 2 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)), 살필 시간을 주려고 비워 둔 로스트 코스트의 안뜰 ([로스트 코스트 해설](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2:_Lost_Coast)), 가는 곳이 보여서 Jason Jones가 좋아한 헤일로의 도서관 ([헤일로 해설](https://halopedia.org/Halo:_Combat_Evolved_developer_commentary)), 복잡한 투기장은 싸움 전에 전망으로 먼저 보여 주라는 LDB의 규칙 ([LDB 구도](https://book.leveldesignbook.com/process/blockout/massing/composition))이 모두 같은 말이다.

**공개 수치 없음**: 메커니즘 하나를 가르치는 데 몇 번 되풀이해야 하는지는 어디에도 없다. 바이오쇼크의 가르치기 자료도 찾지 못했다.

(추론) 절차적 레벨은 판마다 손으로 놓은 가르치기 장면에 기댈 수 없다. 판이 바뀌어도 남는 것은 시각 문법과 고정된 첫 구역이다. 땅 울림 규칙은 고정되고 안전하고 압력 없는 첫 공간에서 한 번 가르치고(밸브의 훈련방), 생성된 판에서 시험하고 비튼다. 광산에서 목표를 먼저 보여 주려면 출구나 바깥 햇빛 줄기, 랜드마크 기계, 보물의 빛이 닿기 전부터 여러 마디에서 보여야 한다.

## 6. 잠입과 사회 샌드박스: 1인칭 팀은 감각의 모양을 공개했고, 미터와 초는 거의 공개하지 않았다

1인칭 팀이 공개한 것은 규칙과 모형이다. 시프의 여러 시야 원뿔과 빛·움직임 가시도 모형과 빛 보석, 아케인의 "해법은 여럿, 길을 잃지 않게, 큰 공간에서 보이는 뒷길", 에이도스 몬트리올의 "플레이어 유형마다 길 하나", 파 크라이의 읽히는 제한 구역과 보이지 않는 경비의 혼잣소리와 들어가기 전 표시하기가 그것이다. 1~2초의 탐지 시간, 뼈 8개 가시선, 5m와 10초 규칙 같은 굳은 수치는 대부분 3인칭 게임에서 나왔고 요소로만 쓸 수 있다. 모든 팀이 같은 말을 한다. **감각 모형은 사실적이기보다 일관되고 읽혀야 한다.**

### 6.1 경비와 시선

Tom Leonard가 2003년에 쓴 시프: 더 다크 프로젝트의 감각 체계 글이 1인칭 잠입 지각 모형의 원전이다 ([Leonard 2003](https://www.gamedeveloper.com/programming/building-an-ai-sensory-system-examining-the-design-of-i-thief-the-dark-project-i-)). 글의 예시 경비는 순서가 정해진 3D 시야 원뿔 **다섯 개**를 갖는다. 원뿔마다 가로각, 세로각, 길이, 그리고 움직임이나 빛에 대한 민감도가 따로 있고, 어느 원뿔이 중요한지는 경비의 경계 상태가 정한다. 원뿔은 머리 방향을 따르고, 목표가 든 첫 원뿔 하나만 쓰며, **원뿔 안에서는 어디서든 출력이 같다.** 각도와 길이는 공개되지 않았다. 다섯째 원뿔은 뒤를 향하고 움직임에만 반응하는 "따라붙음" 감각이라, 소리 없이 너무 바짝 따라오는 플레이어도 잡는다. 모든 물체는 보는 이와 상관없는 가시도 값(0~1)을 갖고, 이 값은 빛, 움직임, 노출(크기와 주변 물체와 떨어진 정도)로 만든다. **플레이어의 빛 값은 발밑 바닥의 빛 쪽으로 기울여** 플레이어가 자기 안전을 예측하게 했다. 경계는 몇 단계의 상태다. 오를 때는 지금 상태에 따라 길이가 다른 시간 필터를 거쳐 목표 상태로 곧장 뛰고, **내릴 때는 모든 중간 상태를 거쳐 천천히** 내려온다. 자극이 끊긴 뒤에도 상태에 비례한 "공짜 지식"이 남아 추리처럼 보이고, 기억은 다른 경비와 나누되 레벨 안에서 퍼지는 범위에 한계를 둔다. 소리는 뜻을 담은 꼬리표를 달고 레벨의 3D 기하를 따라 퍼져, 맞는 방향에서 약해진 값으로 닿는다. Robert Yang은 시프 1·2의 평균 경비가 시야 원뿔 아홉 개를 갖는다는 이야기를 외부 사이트에서 옮겼다(2차 인용) ([Yang 2011](https://www.blog.radiator.debacle.us/2011/07/dark-past-part-4-useful-post-or-randy.html)). 개발 1년 반이 지나도록 잠입이 통하지 않았는데, 플레이어가 자기가 얼마나 숨었는지도, 경비가 무슨 생각인지도 몰랐기 때문이다. 해법은 소리도 함께 내는 **빛 보석**이었다(Paul Neurath) ([Game Developer](https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system)).

에일리언: 아이솔레이션의 시야는 Tommy Thompson이 모딩 도구로 분석한 것이고 개발자의 발표가 아니다. 인물마다 원뿔이 **네 개**다. 보통(길고 앞), 집중(좁고 조금 짧음), 주변(짧고 넓음), 근접(아주 짧고 아주 넓음)이다. 원뿔 안에 머무는 동안 원뿔마다 정한 빠르기로 탐지가 쌓인다. 빛과 연기는 사람과 안드로이드의 시야를 줄이지만 에일리언에게는 빛이 듣지 않는 듯하다. 움직임 소리는 웅크림, 걷기, 달리기의 세 단계이고, 총소리와 렌치 타격은 훨씬 빨리 잡히며, 손전등은 거의 바로 들킨다. 감각 기억은 시간이 지나면 사라진다. 가장 쉬운 난이도에서는 시야와 움직임 소리 반응이 3분의 1 넘게 줄고 무기 소리 반응은 크게 준다 ([Thompson 모딩 분석](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)).

파 크라이 6(Rich Welsh, GDC 2022)은 1인칭 출처에서 드물게 초 단위 수치를 준다. **적이 다가오는 플레이어를 알아챈 뒤에도 1초 동안은 근접 제압이 된다.** 경계한 경비는 더 멀리 보는 대신 **더 빨리** 알아본다. 발소리는 곧장 적대가 아니라 조사를 부르고, 실제로 본 경비가 경보로 달려간다. 의심은 잠깐 미룬 뒤에야 줄어든다. 경비의 개인 공간 가장자리에서 게이지를 깜빡이게 하는 장난을 막으려고 넣었다. 제한 구역은 지도에 빨갛게 둘러져 있고, 들어가면 미니맵 테두리가 빨개지며 소리 신호가 난다. 그 안의 적은 보자마자 쏜다. 한자리에 선 경비는, 특히 모퉁이에서, 휘파람, 흥얼거림, 기침, 잡담으로 자리를 알린다. 카메라와 자동 포탑도 제한 구역을 지킨다 ([Ubisoft 2022](https://news.ubisoft.com/en-us/article/1coXQaIzFcbrESiapwUQJK/improving-stealth-in-far-cry-6)). 파 크라이 4의 AI 책임자 Julien Varnier는 최적의 AI가 아니라 놀이에 목적이 있는 AI를 노리라고 한다. 엄폐물 넘기 같은 능력은 코드보다 애니메이션 변형이 훨씬 비싸서 잘랐고, 대사 한 줄마다 녹음과 대여섯 언어의 번역이 든다 ([Varnier](https://gamedeveloper.com/programming/understanding-the-ai-design-behind-ubisoft-s-biggest-games)).

촘촘한 수치는 3인칭 게임에서 나왔다. 아래 표는 모두 **요소만**이다.

| 게임 | 공개된 규칙과 수치 | 출처 |
|---|---|---|
| 라스트 오브 어스 | 시야각은 거리에 반비례한다(가까우면 넓고 멀면 좁다). 보이는 동안 오르고 안 보이면 내리는 타이머로, 보통 NPC는 **약 1~2초**에 알아챈다. 전투 중에는 훨씬 짧고, 플레이어를 한 번도 못 본 NPC는 훨씬 길다 | [Game AI Pro 2, 34장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| 라스트 오브 어스 | 거의 모든 관절에 광선을 쏘고 60% 문턱을 두던 방식을 버리고 **한 점**(잠입 때 가슴, 전투 때 정수리)만 본다. 플레이어가 엄폐가 안전한지 예측하지 못했기 때문이다 | 같음 |
| 라스트 오브 어스 | 10초 넘게 못 보면 한 명이 확인하러 간다. 이 순환이 시험에서 거의 2분 걸려서, NPC가 믿는 자리에서 플레이어가 **5m 넘게** 움직이면 한 명이 바로 다가가게 해 약 30초로 줄였다 | 같음 |
| 스플린터 셀 블랙리스트 | 뼈 **8개**에 광선을 쏜다. 자세마다 보여야 하는 뼈 수의 하한이 있다. 탐지 모양마다 정한 타이머가 거리에 비례한다. 먼 시야는 넓어졌다 좁아지는 관 모양 상자라 먼 옆의 플레이어는 못 본다. 모양 밖 1cm면 절대 못 보고, 안이면 길어야 2초 남짓에 들킨다. 거리와 시간은 늘 같고 애니메이션과 대사만 바뀐다 | [Game AI Pro 2, 28장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf) |
| 스플린터 셀 블랙리스트 | 소리 거리는 방과 병목을 잇는 길을 따라 잰다(한 방 안에서만 직선). 화면 밖에 있고 못 들어도 그럴듯할 만큼 먼 NPC는 일부 소리에 **청력이 절반**이다. 대사는 세 층(구체적에서 일반적으로)이다. NPC A가 B의 소리를 10초 동안 듣다가 5초 더 못 들으면(B가 죽으면) 조사에 나선다 | 같음 |
| 블랙리스트(Thompson 해설) | 10m 떨어진 소리가 벽을 돌아 50m를 가야 닿기도 한다. 5초 전에 꺼진 불은 수상하고 5분 전은 아니다. 넷이던 무리가 셋이 되는 것이 문이 열리는 것보다 크다. 사람은 180도 가까이 보지만 원뿔은 고정이다. 낮은 난이도에는 사각이 많다 | [Thompson](https://gamedeveloper.com/design/bringing-balance-to-stealth-ai-in-splinter-cell-blacklist) |
| 마크 오브 더 닌자 | 빛은 게이지가 아니라 둘 중 하나다. 경계 셋에 각기 보이는 신호가 있다. 마지막으로 본 자리에 유령 표시가 남는다. 소리는 고리로 보인다. 경비의 행동 변화는 늘 원인을 따라갈 수 있어야 한다 | [Game Developer](https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules) |
| 섀도 택틱스 | 원뿔은 한 번에 하나만 보인다. 모든 경비가 원뿔 크기, 도는 각도, 빠르기가 같고 난이도가 바뀌어도 같다. 원뿔 크기가 난이도와 맵 크기를 정해서 알맞은 값을 찾았다 | [Game Developer](https://gamedeveloper.com/design/game-design-deep-dive-dynamic-detection-in-i-shadow-tactics-i-) |
| 메탈 기어 솔리드(팬 자료) | 경보, 회피(마지막으로 본 자리와 사물함을 뒤짐), 경계(시간 제한), 평상의 순서다. 회피 중에 들키면 경보로 돌아간다 | [Gamepressure](https://www.gamepressure.com/mgs5thephantompain/enemies-states-of-alert/z27b18) |

**공개 수치 없음**: 시프, 디스아너드, 데이어스 엑스, 프레이, 파 크라이, 리딕, 글룸우드 가운데 어느 1인칭 팀도 원뿔의 각도와 길이, 탐지 초, 순찰 한 바퀴 시간, 엄폐물 간격, 시야선 길이를 공개하지 않았다. 언리얼 AI Perception과 크라이엔진 감각 모형의 문서도 기본값 숫자를 보여 주지 않았다.

(추론) 1인칭 시작값은 이렇게 모인다. 중간 거리에서 약 1~2초, 탐지 모양 안에서 거리에 비례(라스트 오브 어스와 블랙리스트, 요소만). 경계한 NPC는 더 멀리가 아니라 더 빨리 본다(파 크라이 6). 제압 유예는 1초다(파 크라이 6). 오를 때는 늦추고, 내릴 때는 단계를 밟아 천천히 내린다(시프). 가시도는 가슴 높이 한 점으로 재서 엄폐가 읽히게 한다(라스트 오브 어스, 요소만). 역할마다 원뿔은 시프처럼 몇 개만 둔다. 일꾼은 짧고 넓게, 경비는 중간, 턱 위 궁수는 길고 좁게, 우두머리에게는 움직임만 잡는 뒤 원뿔을 더한다. 턱 위 궁수의 먼 시야는 관 모양처럼 끝이 좁아져야 멀리 옆에 선 플레이어를 잡지 않는다. 1인칭에서는 NPC 대부분이 거의 늘 화면 밖에 있다. 그래서 블랙리스트의 "보이지 않는 먼 NPC의 청력 절반"과 층진 대사는 그것이 나온 3인칭 게임보다 우리에게 더 중요하다.

### 6.2 빛과 소리

1인칭에서는 자기 몸이 보이지 않으니 자기 가시도를 따로 보여 준다. 시프의 빛 보석(위), 완전 검정, 완전 흰색, 흰 테두리 검정의 세 상태만 있는 시프(2014)의 보석(검색 요약) ([Game Informer 2014](https://gameinformer.com/b/features/archive/2014/04/07/afterwords-thief)), 빛에 들어가면 밝아지는 글룸우드의 고리(팬 자료) ([TechRaptor](https://techraptor.net/gaming/previews/gloomwood-stole-my-heart-away))가 있다. 시프(2014)의 경비는 숨을 만한 자리를 미리 알고, 그림자는 구역마다 구운 라이트맵에서 나왔다(검색 요약). 글룸우드는 바닥 재질마다 발소리가 다르다(팬 자료).

소리는 1인칭의 주 감각이다. 시프의 소리는 뜻과 방향을 싣는다(위). 헌트: 쇼다운의 Florian Füsslin(오디오 감독)과 Dennis Schwarz(수석 디자이너)는 소리의 기둥을 피드백, 몰입, 감정으로 두고, 소리 언어가 무엇을, 어디서 들었는지, 위험한지를 말해야 한다고 한다. 세계 곳곳의 **소리 덫**이 플레이어를 드러낸다. 까마귀가 날아오르고, 개가 짖고, 유리가 바스러지고, 다친 말이 울고, 벌집이 비명을 지르고, 통이 터진다. 총소리는 맵 전체에 들린다. 모든 소리에 실제 원천이 있고 사실적으로 줄어든다. 다이내믹 레인지가 넓은 믹스가 고요를 수상하게 만든다. **시체를 세지 않으면 맵이 비었다고 확신할 수 없다** ([PlayStation Blog](https://blog.playstation.com/?p=221483)). 매달린 사슬, 개 우리, 닭장도 건드리면 소리가 난다(팬 자료) ([Red Bull](https://www.redbull.com/ca-en/hunt-showdown-tips-guide)). 아웃라스트 2의 Philippe Morin은 쫓는 자의 비명, 발소리, 숨소리를 음악 위로 과장하고, 소리를 플레이어 속도, NPC와의 거리, AI 상태로 움직였다 ([Morin](https://gamedeveloper.com/audio/the-art-of-the-chase-level-design-and-player-orientation-in-i-outlast-2-i-)). 파 크라이 6의 혼잣소리(위)는 보이지 않는 경비의 자리를 알린다. 블랙리스트(요소만)의 크리에이티브 디렉터는 보이지 않는 경비에게 들키는 것을 불공정하다고 느꼈다. 앞의 청력 절반과 층진 대사가 미니맵 소리 표시 없이 그것을 고쳤다 ([Game AI Pro 2, 28장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf)).

**공개 수치 없음**: 시프의 바닥 재질별 소리 값, 헌트 소리 덫의 반경, GTFO에서 잠든 적이 깨는 반경과 정찰병이 부르는 범위는 개발자 출처에 없다.

(추론) 광산 굴에서는 블랙리스트처럼 병목을 잇는 길을 따라 소리 거리를 재는 모형이 자연스럽다. 땅 울림 포식자에게는 따로 분명한 규칙이 있어야 한다. 울림이 바위를 곧게 지나는지, 굴을 따라가는지를 정하고 플레이어에게 알린다. 헌트의 소리 덫은 광산에서 자갈 더미, 매달린 사슬, 광차, 쥐나 박쥐 둥지, 고블린 개가 된다. 이것들은 사회와 포식자 모두에게 플레이어를 드러내고, 팀원과 NPC가 같은 신호를 들으니 협동에서도 공정하다.

### 6.3 높이와 관찰 지점

3인칭 카메라도 지도도 없는 1인칭은 들어가기 전에 살피는 도구로 그 빈자리를 채운다. 파 크라이 6은 휴대폰으로, 조준해서(더 눈에 띈다), 개 동료로, 감지 수류탄으로 적을 표시한다 ([Ubisoft 2022](https://news.ubisoft.com/en-us/article/1coXQaIzFcbrESiapwUQJK/improving-stealth-in-far-cry-6)). 디스아너드의 다크 비전은 벽 너머의 적과 시야 원뿔을 보여 주지만 범위가 짧아 넓은 공간에서는 약하다(팬 자료) ([Dishonored Wiki](https://dishonored.fandom.com/wiki/File:Greater_Dark_Vision.png)). 시프(2014)의 집중은 레벨의 중요한 곳을 밝힌다(검색 요약). 에일리언의 동작 추적기는 값을 치르는 정보다. 에일리언이 추적기에 가까이 잡히면 위협 게이지가 오르고, 에일리언은 **약 1.5m** 안에서 추적기 소리를 듣는다 ([Thompson 2017](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)). 한 기사는 디스아너드의 기울여 보기를 덧씌운 표시 없이 정보를 주는 가장 좋은 방법이라 부르지만, 아케인이 밝힌 규칙은 찾지 못했다(팬 자료) ([Twinfinite](https://twinfinite.net/features/every-ingredient-to-a-perfect-stealth-game/)). 건물과 역에서 나올 때 보이는 데이어스 엑스의 랜드마크와, 큰 방에서 보이는 디스아너드 2의 뒷길(1장)도 같은 일을 한다.

높이도 같은 쓸모가 있다. 로스트 코스트의 Walker는 절벽을 오르게 해서 위를 보게 했고(1장), Tiercelin은 미러스 엣지가 높이 자체를 위협으로 쓴다고 했다(2장). 블랙리스트(요소만)는 닿을 수 없는 지붕 위의 플레이어를 알아채면 수류탄, 물러나기, 수색의 무리 행동을 대사와 함께 해서 플레이어가 상황을 알게 한다 ([Game AI Pro 2, 28장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf)).

**공개 수치 없음**: 눈높이에서의 시야선 규칙, 기울여 보는 거리, 기울였을 때 들키는 규칙은 시프, 디스아너드, 데이어스 엑스, 글룸우드 어디에도 없다.

(추론) 1인칭 협동 광산에는 읽을거리 셋이 있어야 한다. 자기 가시도(발밑 바닥 빛으로 재는 빛 보석 방식), NPC 몸에 보이는 의심(돌아보기, 무기 들기, 외침), 공개 굴에서 제한 굴로 넘어갈 때의 구역 신호(파 크라이 6처럼 소리와 가장자리 색)다. 방마다 들어가기 전에 감시자를 모두 셀 수 있는 **관찰 지점**(턱, 회랑, 벽 틈, 기울여 볼 수 있는 문간)을 하나 이상 둔다. 이것이 3인칭 카메라나 지도가 주던 조감을 대신한다. 턱 위 궁수는 바닥의 경비에게서 웅크린 플레이어를 가리던 엄폐 너머를 내려다본다. 낮은 천장의 옆굴과 튀어나온 바위가 그 시야선을 끊어서, 높이가 함정이 아니라 고를 수 있는 것이 되게 한다.

### 6.4 여러 갈래 길

데이어스 엑스의 세 갈래(4장)는 후속작에서 방법이 되었다. 맨카인드 디바이디드의 프라하(Sylvain Douce, GDC 2017)는 잠입과 정면 대결의 두 기둥을 받치고, 플레이어 유형(킬러, 탐험가, 사교가, 성취가)마다 길을 하나씩 주었다. 닿기 어려운 곳은 창의적으로 닿은 플레이어에게 보상한다. **특이한 길을 타는 플레이어는 약 1%** 정도라서 그 길에는 값싼 수법을 쓴다. 한 구역에 길을 너무 많이 넣자 성능이 떨어져 프라하를 두 구역으로 나눴다. 서두르는 플레이어를 위한 빠른 길이 있고, 하위 장소들을 그에 맞는 거리에 둔다. 퀘스트마다 단순한 중심 줄거리에 선택적인 가운데 부분을 끼우는 "괄호 기법"을 썼다(비용은 10점 만점에 5점). 완전히 갈라지는 곁 퀘스트 하나에는 전담 디자이너와 작가가 하나씩 들었고, 길은 QA와 붙어서 확인했다 ([Douce 2017](https://gamedeveloper.com/design/level-design-lessons-learned-building-i-deus-ex-mankind-divided-i-s-prague)). 디스아너드 2의 태엽 저택은 혼돈 수준, 전투와 잠입, 살상과 비살상, 읽는 플레이어와 안 읽는 플레이어, 능력 없이 하기, 표시 없이 하기, 오랜 팬과 새 플레이어의 모든 조합을 받쳐야 했다 ([태엽 저택](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)). Tiercelin은 전기 울타리 하나를 넘는 방법을 적어도 넷 두고, 그것을 둘 중 하나를 고르는 선택의 연속으로 내놓는 예를 든다 ([Tiercelin 2017](https://gamedeveloper.com/design/practical-guide-on-first-person-level-design)).

프레이(검색 요약)의 플레이테스트는 해법이 플레이어 예상대로 되는지 본다. 미믹 능력으로 숨기도 하고 좁은 틈을 빠져나가기도 하는 식이다 ([PC Gamer](https://www.pcgamer.com/is-prey-the-bioshock-successor-weve-been-waiting-for)). 길은 그럴듯해야 한다. 터무니없이 멀리 걷게 하지 않고, 승강기와 계단은 실제로 있을 자리에 둔다 ([Game Informer 2016](https://gameinformer.com/b/features/archive/2016/12/09/building-preys-interconnected-world?PostPageIndex=2)). 데스루프의 Dana Nightingale은 맵을 가로 진행으로 설계해서 한 판에 모든 것을 쓸 수 없게 했다고 말했다(검색 요약) ([NME](https://www.nme.com/features/how-arkane-designed-a-map-worth-revisiting-in-deathloop-3117616)). 요소만 빌리는 것으로, 어쌔신 크리드 신디케이트의 Vincent Barrieres는 모든 충돌을 잠입이나 힘으로 풀 수 있게 하고 높이, 숨을 자리(덤불, 수레), 단순한 순찰 무늬에 기댔다 ([Yarwood 2020](https://gamedeveloper.com/design/from-pen-and-paper-to-blockouts-how-level-designers-craft-iconic-stealthy-encounters)). 데스페라도스 III(요소만)는 황금 길과 곁길을 두고 해법이 하나뿐인 퍼즐을 두지 않는다. 무작위는 경보 중 AI의 수색 하나뿐이다. 플레이어가 다시 불러오며 하기 때문에 규칙이 정확해야 한다 ([Desperados III](https://gamedeveloper.com/design/designing-the-real-time-stealth-and-combat-of-i-desperados-iii-i-)).

**공개 수치 없음**: 목표당 길 수, 수직 층 수, 길 검사를 어떻게 자동으로 하는지는 아케인도 에이도스도 공개하지 않았다. Lee(2017)와 Douce(2017)의 강연 영상은 받아 적지 못했다.

(추론) 팀들이 손으로 한 검사를 생성기의 자동 검사로 바꾼다. 시드마다 플레이 방식별 길(드러내고 걸어 들어가기, 턱과 수직, 잠입, 폭력)이 있는지 증명하고, 방마다 고리가 있는지 증명하고, 목표마다 어떤 해법이 있는지 기록한다. 그리고 생성기의 가장 좋은 시드가 아니라 **가장 나쁜 시드를 사람이 해 본다.** Douce의 1%는 주 고리에 공을 들이고, 가장자리 길은 체계에서 나오는 값싼 대비책으로 다루라는 근거다.

### 6.5 사회 구역과 목격

공간의 사회 규칙을 가장 분명하게 나눈 것은 히트맨(요소만)이다. Mette Podenphant Andersen(GDC 2019)은 공간을 공개(변장도 잠입도 없이 둘러볼 수 있다)와 사적(행동과 출입의 규칙이 엄격하다)으로 나누고 각각을 셋으로 쪼갠다 ([Andersen 2019](https://gamedeveloper.com/design/mapping-out-the-subtle-social-cues-throughout-i-hitman-i-s-level-design)).

| 유형(요소만) | 히트맨에서의 뜻 | 고블린 소굴에 옮기면(추론) |
|---|---|---|
| 기본 공개 | 규칙이 적고 단속하는 이가 없다. 지형을 익히는 곳(사피엔차 광장) | 입구 장터와 큰 굴 |
| 목적 공개 | 단속하는 이는 없고 어떤 행동을 슬쩍 민다(골목) | 광석을 나르는 길처럼 따라 걷기를 미는 굴 |
| 규칙 공개 | 암묵적 규칙과 사회적 단속자가 잘못을 말린다(교회) | 십장이 지키는 작업장 |
| 기본 사적 | 무거운 위험 없이 잠입을 부르는 무단 침입 공간. 센 구역 사이의 쉼 | 창고 옆굴 |
| 직업 사적 | 목적이 엄격하고 일꾼으로 섞여야 한다(부엌) | 제련소, 무기고, 부엌 |
| 개인 사적 | 일부러 드물게 둔다. 표적을 드러내고 특별하게 느껴져야 한다 | 우두머리 방, 소굴마다 하나 |

히트맨 2의 Jacob Mikkelsen(요소만)에 따르면 플레이어는 군중 속에 숨고 단속자는 그를 찾는다. **놓아 둔 무기 하나가 경비를 120초 붙잡는다.** 거울은 양쪽으로 통한다. NPC의 대화는 두 사람이 다 있을 때만 일어나고, 세계는 플레이어가 곁에 있든 없든 돌아간다. 정보는 화면 속 화면, 브리핑, 엿듣기, 미니맵, 소리로 오는데, 플레이어가 받아들일 수 있는 양에 한계가 있어 나눠 준다 ([GamesBeat](https://gamesbeat.com/hitman-2-gives-players-more-information-and-bigger-crowds-to-hide-in/)).

1인칭 사회 샌드박스는 부분마다 근거가 있다. 파 크라이 6에서는 적대 구역이 아닌 곳의 탐지 막대가 의심 게이지를 겸한다. 의심은 눈에 띄는 적에게 너무 가까이 서거나, 차를 훔치거나, 폭탄을 놓거나, 총을 쏘면 오른다. 무기를 넣으면 눈길을 끌지 않고 다닐 수 있다. 꺼낸 무기가 위협의 신호이기 때문이다. 짧게 조준하면 오래 조준할 때보다 덜 화낸다. 민간인은 적대하지 않는다 ([Ubisoft 2022](https://news.ubisoft.com/en-us/article/1coXQaIzFcbrESiapwUQJK/improving-stealth-in-far-cry-6)). Shadows of Doubt에서 시민은 하루 일과를 살다가 억지로 연 문, 비명 같은 수상한 소리, 냄새나기 시작한 시체를 보면 일과를 버리고 조사한다. **누가 범죄를 목격할지는 짜여 있지 않다.** 시민은 아는 사람과 제자리가 아닌 사람(자기 건물의 낯선 이)을 더 잘 기억한다. 남의 집에 몰래 드는 것은 불법이고, 잡히면 밖으로 끌려 나간다. 불러올 때 도시를 약 60배 빠르기로 돌리고, 시체를 찾은 시민은 게임 시간으로 두어 시간까지 밖에서 기다린다 ([DevBlog 10](https://colepowered.com/?p=34184)). 시민의 기억은 시간이 지나면 흐려지고, 플레이어는 누가 언제 어디서 누구를 봤는지 묻는다(검색 요약) ([DevBlog 2](https://colepowered.com/?p=33854)). 데이어스 엑스: 맨카인드 디바이디드의 NPC는 플레이어의 행동에 반응해 말을 걸거나 저희끼리 이야기한다. 도시에는 낮, 밤, 통금 상태가 있고, 되풀이된 침입은 신문과 이메일이 다룬다. Douce의 규칙은 플레이어의 선택을 늘 알아주라는 것이다 ([Douce 2017](https://gamedeveloper.com/design/level-design-lessons-learned-building-i-deus-ex-mankind-divided-i-s-prague)). 스토커는 플레이어가 없는 곳의 사건을 만들어진 소식으로 전한다. "스마트 지형"이 NPC에게 일을 주어 세력 기지, 모닥불 무리, 이동이 생겼고, 계획했던 먹기와 잠의 욕구는 잘랐다 ([Iassenev](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-)).

요소만 빌릴 것이 둘 있다. 데스페라도스 III의 민간 구역은 의심받지 않으면 자유롭고, 행동을 적대, 수상, 중립으로 매긴다. 들킨 유인은 실패하고, 칼을 겨누면 적대다 ([Desperados III](https://gamedeveloper.com/design/designing-the-real-time-stealth-and-combat-of-i-desperados-iii-i-)). 블랙리스트는 경비 대화마다 끊는 대사와 다시 잇는 대사를 써 두어, 둘이 대화를 멈추고 함께 조사한 뒤 이어 간다. 바뀐 문과 불빛은 사건이 되어 처음 본 NPC가 맡는다 ([Game AI Pro 2, 28장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf)). 반대쪽 경고도 1인칭에서 나왔다. 파 크라이 3은 치운 거점이 계속 치운 채로 남아 안전 가옥이 되었고(검색 요약) ([PC Gamer](https://pcgamer.com/far-cry-3-preview/2)), 파 크라이 4를 앞두고 한 번 치운 지역이 너무 안전해진다는 비판이 나왔다(검색 요약) ([GameSpot](https://www.gamespot.com/articles/far-cry-4-to-have-deeper-faction-conflicts-and-a-more-reactive-open-world/1100-6420616/)). **완전히 치운 공간은 죽는다.**

**공개 수치 없음**: 히트맨의 레벨당 기회 수, 구역당 NPC 수, 단속자 표시 논리, 무단 침입 경고 시간은 없다. 사이버펑크 2077의 범죄와 목격 모형, 레디 오어 낫의 민간인 행동도 개발자 출처를 찾지 못했다.

(추론) "훔치거나 죽이는 것을 들켰을 때만 벌한다"는 범죄 규칙은 데스페라도스 III의 행동 등급, 파 크라이 6의 의심 게이지와 무기 넣기와 맞는다. 목격은 짜지 않고 감각으로 정한다는 Shadows of Doubt의 방식은 본 것만 아는 우리 NPC 엔진 규칙과 같은 방향이다. 목격자는 제자리가 아닌 낯선 이를 기억하고 그 기억은 흐려진다. 나중에 발견된 시체는 스스로 조사를 연다(블랙리스트의 10초와 5초 규칙, Shadows of Doubt의 냄새). 파 크라이의 교훈대로, 치운 뒤에 사회가 다시 차거나 반응하는 소굴이 긴장을 지킨다.

### 6.6 무리 읽기

지각 연구(일반)는 흔히 동시에 따라갈 수 있는 물체를 약 넷으로 본다. Pylyshyn과 Storm(1988)의 고전 추정이다(검색 요약). Alvarez와 Franconeri(2007)는 아주 느린 물체는 이 용량을 두 배로 늘리고 아주 빠른 물체는 하나로 줄인다는 것을 보였다(검색 요약) ([Alvarez와 Franconeri 2007](https://visualcognition.psych.northwestern.edu/publications/AlvarezTracking2007.pdf)). 다중 물체 추적 실험은 보통 8~12개 가운데 일부를 목표로 주는데, 용량은 화면 조건에 따라 크게 달라지고 딱 끊기지 않고 서서히 준다. 한 변형에서는 1~6개였다. 빠르기, 시간의 혼잡(방해물이 목표 자리를 1초에 세 번 넘게 지나가면 목표 셋을 놓쳤다), 공간의 혼잡이 추적을 깨고, 왼쪽과 오른쪽 시야의 용량은 거의 따로 논다. 똑같은 목표 넷에 이름을 붙이면 자리는 잘 따라가도 **어느 것이 어느 것인지는 아주 못 맞혔다** ([Wikipedia](https://en.wikipedia.org/wiki/Multiple_object_tracking)).

게임은 한 번에 조금씩 보여 주고 묶어서 읽힌다. 파 크라이 6은 보이지 않는 경비에게 혼잣소리를 주고(6.1), 파 크라이 3은 언제, 어디서, 왜 들켰는지 이해되도록 탐지를 다시 지었다(검색 요약) ([PC Gamer](https://pcgamer.com/far-cry-3-preview/2)). 헌트는 일부러 정보를 숨겨 구역이 비었는지 확신하지 못하게 한다(6.2). 요소만 빌릴 것으로, 섀도 택틱스는 원뿔을 한 번에 하나만 보여 주고, 히트맨은 정보를 나눠 주며, 블랙리스트는 경비를 대화하는 짝으로 묶고 구역 노드로 수색에 드는 NPC 수에 상한을 둔다. 마크 오브 더 닌자는 경계를 셋으로 나눠 행동이 바뀔 때마다 원인을 보이고, 데스페라도스 III는 화면 밖의 경비를 표시한다 ([Shadow Tactics](https://gamedeveloper.com/design/game-design-deep-dive-dynamic-detection-in-i-shadow-tactics-i-), [Game AI Pro 2, 28장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf), [Desperados III](https://gamedeveloper.com/design/designing-the-real-time-stealth-and-combat-of-i-desperados-iii-i-)).

**공개 수치 없음**: 잠입 개발자 누구도 조우당이나 화면당 경비 수의 상한을 공개하지 않았다. Alvarez와 Franconeri의 수치는 검색 요약이다(논문 서버가 접속을 거부했다).

(추론) 한 1인칭 화면에서 따로 움직이며 신경 써야 할 감시자는 **약 넷**으로 묶고, 나머지는 단위로 움직인다. 작업조, 대화하는 경비 짝, 한 몸처럼 걷는 순찰은 각각 추적 칸 하나다. 누가 누구인지 따라가는 힘이 약하니, 역할은 이름이나 번호가 아니라 실루엣, 빛, 소리로 한눈에 읽혀야 한다(십장의 등불, 턱 위 궁수의 활). 이것은 3초 안에 읽혀야 한다는 우리 규칙과도 맞는다. 느리게 걷는 NPC가 뛰는 NPC보다 훨씬 따라가기 쉬우니 사회의 평상시는 느려야 하고, 경보는 빠르기와 소리를 바꿔 그 변화 자체가 신호가 되게 한다.

### 6.7 돌아다니는 포식자

1인칭 포식자 게임들이 모이는 지점은 이렇다. 위협을 조절하는 감독이 있고(가까움과 시야선으로 위협이 오르면 괴물을 무대 뒤로 뺀다), 괴물이 보이지 않게 다니는 무대 뒤 길이 있다. 괴물이 절대 살피지 않는 구역이 있고, 수색은 지날수록 좁아진다. 숨을 곳은 일부러 적게 두고 나중에는 뒤지기도 한다. 세계의 소리가 플레이어를 배신한다. 추격에는 곧은 길이나 미로 대신 고리를 쓴다.

에일리언: 아이솔레이션이 가장 자세하다 ([Thompson 2017](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)). 층이 둘이다. 플레이어가 어디 있는지 늘 아는 감독이 이따금 에일리언을 그쪽으로 보내고, 에일리언은 제 감각으로 플레이어를 찾아야 한다. 무대 앞(쓸고 다니기, 수색)과 무대 뒤(환기구 안에서 플레이어가 갈 만한 길 앞쪽으로 움직임)가 있다. **12~18시간 캠페인에서 순간 이동은 두 번뿐이고, 둘 다 컷신 때문이다.** 죽일 수 없고 한 번에 죽인다. 행동 트리는 노드가 100개 넘고 맨 위 노드가 약 30개다. 행동은 캠페인을 따라 풀리지만 플레이어가 죽어서 풀리지는 않는다. 뒤쪽으로 짧은 광선 검사도 한다. 관심 구역은 손으로 놓거나 소리에서 만들어지고, 에일리언은 가까운 점들의 고리를 **일부러 최적이 아닌 순서**로, 보이는 정도로 가중해 돌기 때문에 되짚고 망설이는 듯 보인다. "수색" 점은 걷는 곳이고 "살핌" 점은 멈춰 서서 둘러보는 곳이다. **디자이너는 불공정한 매복을 막으려고 에일리언이 절대 보지 않는 구역을 표시할 수 있다.** 사냥할 때는 한 구역을 몇 분씩 서성인다.

Thompson의 모딩 분석은 더 들어간다 ([Thompson 모딩 분석](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)). 소리가 "스토킹"을 시작시키면 에일리언은 환기구로 돌아가지 못한다. 첫 스토킹은 반경이 크고 **다음번마다 좁아진다.** 수색 구역은 도넛 모양일 수 있어서 최소 거리를 지킨다. 목표 둘레를 돌게 해서 스위치 위에 버티고 서지 않게 하는 데도 쓴다. 환기구는 실제 기하가 아니다. 에일리언은 렌더러를 끈 채 레벨 위를 직선으로 움직이고, 그 자리에서 환기구 소리를 낸다. 큰 소리가 환기구에서 끌어낸다. 난이도가 높으면 무대 뒤 시간이 짧아지고 순찰 구역이 줄어든다. 에일리언 설정은 적어도 12가지다. 디자이너는 에일리언이 플레이어를 못 보거나 훨씬 못 보는 기어가는 통로를 지었다. 사물함 수색은 거듭 달아난 뒤에야 풀린다. 사물함, 문, 환기구를 여는 것은 에일리언을 부르지 않는 듯하다.

다른 1인칭 포식자도 있다. 암네시아: 더 다크 디센트의 물속 괴물에게서는 시야가 아니라 **재질로 숨는다.** 물에 들어가지 않으면 된다(Thomas Grip, 검색 요약) ([USgamer](https://www.usgamer.net/articles/monster-of-the-week-water-lurker-kaernk-amnesia-the-dark-descent-frictional-games-interview)). 땅 울림 포식자에 가장 가까운 선례다. 아웃라스트의 핵심은 야간 투시 카메라와 사물함이나 침대 밑에 숨기이고, 싸움은 없다(검색 요약) ([Bloody Disgusting](https://bloody-disgusting.com/news/3266528/jt-pety-on-writing-the-scariest-game-of-2013-and-its-horror-movie-inspirations/)). 아웃라스트 2의 Morin은 추격 규칙을 남겼다. 곧은 길(지루하다)과 미로(답답하다)를 피한다. 이끌되 이끌린다고 느끼지 않게 한다. 빛이 주 길잡이다(모를 때 플레이어는 빛을 따른다). 플레이어는 어수선한 곳을 피하고 트인 길을 고르니, 적을 놓아 원치 않는 길을 막고 잡동사니로 길이 자연스러워 보이게 한다. 추격의 시작을 바꾸고(추격이 없는 곳도 있어야 한다), 안전하다고 느끼게 한 뒤 늦춰서 쫓는 자가 따라붙게 한다. 음악 끊김, 부상, 무너지는 길, 새 적 같은 방해를 넣고, 너무 길게 끌지 않는다 ([Morin](https://gamedeveloper.com/audio/the-art-of-the-chase-level-design-and-player-orientation-in-i-outlast-2-i-)). GTFO의 "잠든 적"은 빛이나 소리로 건드리기 전까지 잠들어 있다(공식) ([GTFO 공식](https://gtfothegame.com/llms.txt)). 가까운 총소리, 손전등, 죽이지 못한 타격에 깨고, 정찰병은 잠들지 않고 돌아다니며 옆방의 증원을 부른다(팬 자료) ([Gamepur](https://gamepur.com/?p=274606)). 히트맨 2의 Zi Peters(요소만)는 쫓는 자를 등 뒤에 두고 갇히지 않게 잠입 레벨에 고리를 지으라고 한다 ([Yarwood 2020](https://gamedeveloper.com/design/from-pen-and-paper-to-blockouts-how-level-designers-craft-iconic-stealthy-encounters)).

**공개 수치 없음**: 숨을 곳 간격, 위협 게이지 문턱, 무대 뒤 시간, 암네시아 괴물의 수색, 아웃라스트의 숨을 곳 검사, GTFO가 깨는 규칙, 헌트 소리 덫의 반경은 어디에도 없다. Frictional의 숨기 글과 USgamer 인터뷰 본문은 열지 못했다(서버 오류).

(추론) 흙바닥의 울림을 듣는 포식자는 암네시아의 물속 괴물처럼 바닥 재질로 숨는 괴물이다. 돌 턱, 널빤지 길, 돌무더기 섬, 가구가 안전한 "상자"가 되고, 배치의 질문은 **안전한 바닥 사이의 간격과 그 사이의 고리**가 된다. 에일리언의 나눔(박자를 쥐는 감독과 정직한 감각), 무대 뒤 이동, 절대 살피지 않는 구역, 좁아지는 수색 반경은 그대로 옮겨진다. 포식자는 무른 흙 속으로 무대 뒤를 다니고, 마지막 울림 근처로 나와, 좁아지는 고리로 뒤지고, 표시된 안전 바닥은 살피지 않는다. 위협 게이지가 협동 무리 곁에 눌러앉지 못하게 막는다. 추격은 Morin의 규칙(긴 곧은 굴 없음, 미로 없음, 출구 쪽 빛이 길잡이)과 Peters의 고리 규칙을 따른다. 지도가 없으니 더욱 그렇다.

## 7. 치수, 블록아웃, 검증: 크기는 몸의 배수로, 완성은 다음 판의 흔적으로

1인칭 실무는 잰 플레이어 치수(엔진의 사실)와 고른 건축 치수(경험 목표에 맞춰 정한 값)를 나눈다. 가장 단단한 공개 수치는 밸브가 공개한 소스 SDK의 상수, id 소프트웨어의 둠 상수, 팀 포트리스 2의 거리 띠, LDB의 엔진 비교표다. 과정은 치수 시험 맵을 먼저 짓고, 스케치하고, 벽을 세우고, 바로 플레이테스트하고, 되풀이하는 것이다 ([LDB 치수](https://book.leveldesignbook.com/process/blockout/metrics)).

### 7.1 몸과 움직임의 상수

하프라이프 2의 몸과 움직임은 소스 SDK 2013 코드에 그대로 있다. 미터 값은 1단위를 1인치로 본 추론이다.

| 항목 | 값(소스 단위) | 미터(추론) |
|---|---|---|
| 선 몸 | 32×32×72 | 0.81×0.81×1.83m |
| 눈높이 | 64 | 1.63m |
| 웅크린 몸 높이, 눈높이 | 36, 28 | 0.91m, 0.71m |
| 넘는 턱 | 18 | 0.46m |
| 점프 | 위로 160(중력 600에서 약 21단위 높이) | 약 0.53m |
| 걷기, 보통, 달리기 | 150, 190, 320 단위/초 | 3.8, 4.8, 8.1m/s |
| 달리기 체력 | 초당 12.5 소모, 10 미만이면 못 달림, 0.5초 쉰 뒤 초당 12.5 회복 | — |
| 손전등 거리 | 600 | 15.2m |
| 걸을 수 있는 바닥 | 바닥 법선의 z가 0.7 이상 | 약 45.6° 이하 |
| 안전한 낙하, 죽는 낙하 | 526.5, 922.5 단위/초(코드 주석: 약 20, 60피트) | 약 6.1m, 18.3m |
| 웅크리기, 일어서기 | 0.4초, 0.2초 | — |
| 사다리 | 200 단위/초 | 5.1m/s |

출처는 [gamerules.cpp](https://raw.githubusercontent.com/ValveSoftware/source-sdk-2013/master/src/game/shared/gamerules.cpp), [hl2_player.cpp](https://raw.githubusercontent.com/ValveSoftware/source-sdk-2013/master/src/game/server/hl2/hl2_player.cpp), [movevars_shared.cpp](https://raw.githubusercontent.com/ValveSoftware/source-sdk-2013/master/src/game/shared/movevars_shared.cpp), [gamemovement.cpp](https://raw.githubusercontent.com/ValveSoftware/source-sdk-2013/master/src/game/shared/gamemovement.cpp), [shareddefs.h](https://raw.githubusercontent.com/ValveSoftware/source-sdk-2013/master/src/game/shared/shareddefs.h)다. 하프라이프 2의 중력 600은 약 15.2m/s²로 실제(9.81)보다 무겁다. 손맛을 위한 값이다(추론). 슈트 전력을 100점으로 보면(가져온 코드에서 크기를 확인하지 못했다) 전력 달리기는 약 8초 가고, 0.5초 쉰 뒤 약 8초에 다시 찬다. 공개된 1인칭 체력 박자다(추론). 둠(1993)의 상수는 눈높이 41, 반지름 16(폭 32), 쓰기와 근접 거리 64, 원거리 공격 2048이다 ([p_local.h](https://raw.githubusercontent.com/id-Software/DOOM/master/linuxdoom-1.10/p_local.h)). 32단위를 1m로 보면 눈은 약 1.3m, 손 닿는 거리는 약 2m, 원거리는 약 64m다(추론).

**단위가 서로 맞지 않는다.** SDK 주석은 1피트를 12단위로 계산해 1단위가 1인치라는 쪽을 받치지만, World of Level Design은 레프트 4 데드 맵을 1피트 16단위로 잰다 ([WoLD](https://worldofleveldesign.com/categories/left4dead_mapping/l4d-world-scale-dimensions.php)). 그래서 미터 값은 참고로만 쓰고, 아래처럼 **몸에 견준 비율**로 옮기는 편이 안전하다.

### 7.2 몸에 견준 건축 비율

LDB가 모은 엔진별 표(유니티 몸 1.0×1.8m·복도 2.0m·문 1.25×2.5m·벽 3.0m, 언리얼 몸 60×176cm·복도 150·문 110×220·벽 300, 소스 몸 32×72·복도 64·문 56×112·벽 128, 미국 성인 20×69인치·복도 48·문 36×80·벽 96)와 WoLD의 레프트 4 데드 값(몸 32×72, 문 48×108, 복도 폭 64·높이 128)을 몸의 배수로 바꾸면 이렇다(추론) ([LDB 치수](https://book.leveldesignbook.com/process/blockout/metrics), [WoLD](https://worldofleveldesign.com/categories/left4dead_mapping/l4d-world-scale-dimensions.php)).

| 치수의 출처 | 복도 폭 ÷ 몸 폭 | 문 폭 ÷ 몸 폭 | 문 높이 ÷ 몸 높이 | 벽·천장 ÷ 몸 높이 |
|---|---|---|---|---|
| 유니티 | 2.0 | 1.25 | 1.39 | 1.67 |
| 언리얼 | 2.5 | 1.83 | 1.25 | 1.70 |
| 소스 | 2.0 | 1.75 | 1.56 | 1.78 |
| 레프트 4 데드 | 2.0 | 1.5 | 1.5 | 1.78 |
| 미국 실제 건물 | 2.4 | 1.8 | 1.16 | 1.39 |

세 가지가 보인다. 첫째, **게임은 몸에 견주어 문과 천장을 실제보다 높게 짓는다**(문 높이 1.25~1.56배 대 1.16배, 천장 1.67~1.78배 대 1.39배). 둘째, 게임의 눈은 실제보다 낮다(눈높이 ÷ 몸 높이가 언리얼 0.86, 소스 0.89, 실제 0.96). 셋째, 충돌 상자는 보이는 모델보다 훨씬 크다. 엔진끼리도 문과 복도 크기가 ±40%쯤 다르다. 출처들이 동의하는 것은 숫자가 아니라 순서다. **자기 플레이어 치수를 먼저 정하고 건축 치수는 거기서 끌어낸다.** LDB의 다른 규칙은 이렇다. 복도는 플레이어 폭의 두 배 이상이다. 현대 계단은 30~35°이고(arctan(7/11)은 약 32.5°), 12~16단마다 층계참을 둔다. 시야각은 퀘이크(1996)가 기본 90°, 경쟁 플레이어가 흔히 120°였고, 요즘 상업 게임의 조절 막대는 대개 60~90°에 기본값이 더 좁다 ([LDB 치수](https://book.leveldesignbook.com/process/blockout/metrics)).

### 7.3 거리, 낙하, 엄폐

팀 포트리스 2(밸브 단위)에서 근거리 무기는 256 이하, 중거리는 1024 이하, 로켓과 저격은 2048에서 통한다(약 6.5, 26, 52m, 추론). 피해 없이 떨어질 수 있는 높이는 256이고, 약간 다치는 낙하는 약 320, 512 낙하는 드물다. Badwater Basin의 벽은 대부분 128이나 256이고, 난간 없는 발판은 64나 128 높이다 ([LDB 치수](https://book.leveldesignbook.com/process/blockout/metrics)). 다크타이드의 근거리 "돌격형" 적은 플레이어에게서 **8~12m**를 지키려 한다 ([Fatshark](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)). LDB(방법)는 한 조우에 나오는 적 종류 수로 성격을 나눈다. 1종은 튜토리얼이나 쉼, 2종은 보통, 3종은 복잡, 4종은 난전(두 세력이 2대2로 싸우게 해서 읽히게 한다), 5종 이상은 학살이다. 대부분의 시간에는 적은 종류를 쓴다 ([LDB 조우](https://book.leveldesignbook.com/process/combat/encounter)). 엄폐 높이의 수치는 언차티드 4(요소만)에만 있다. 높은 엄폐 1.75m 이상, 낮은 엄폐 1.0~1.25m, 0.5m 이하는 엄폐가 아니다. 90° 이상의 날카로운 사각 모퉁이는 가까이서도 지켜 준다. Epic은 멀티플레이 엄폐 슈터에서 대체로 낮은 엄폐가 높은 엄폐보다 낫고, 엄폐가 시야선을 막으니 적을수록 낫다고 봤다 ([LDB 엄폐](https://book.leveldesignbook.com/process/combat/cover)). Luke McMillan의 "공간의 치수"(방법)는 숫자 없이 시야선과 보이는 거리, 틈(창, 통로 다리, 높은 곳)과 가림(안개, 어둠, 소음), 접근 방향(병목 예에서 동시 접근 셋 대 일직선 배치의 둘)으로 난이도를 따진다 ([McMillan](https://www.gamedeveloper.com/design/the-metrics-of-space-tactical-level-design)).

**공개 수치 없음**: 1인칭의 엄폐 높이와 간격, 근접전과 원거리전 투기장의 크기, 최소 천장 높이, 두 사람이 엇갈려 지나갈 폭은 어디에도 없다. "복도는 몸 폭의 두 배"는 한 줄로만 지나가게 한다. 두 사람이 엇갈리거나 옮기는 짐 옆을 지나려면 대략 세 배 이상이 든다(추론). 밸브 개발자 위키의 치수 쪽은 HTTP 403으로 열리지 않아 소스 수치는 SDK 코드에서 바로 읽었고, 언리얼과 유니티 1인칭 템플릿의 이동 값은 확인하지 못했다.

### 7.4 블록아웃

LDB의 과정은 이렇다. 플레이어 치수는 엔진에서 재는 사실이고 건축 치수는 경험 목표에 맞춰 고른다. 세계에 맞춘 격자 무늬를 입힌 치수 시험 맵("동물원")을 먼저 짓고, 모듈 키트는 견본 레벨을 지어 시험한다. 실제 크기가 아니라 플레이어 크기에 맞춰 짓는다. 아트 작업 뒤에 치수를 바꾸면 비싸고, 치수가 플레이테스트를 대신하지는 못한다 ([LDB 치수](https://book.leveldesignbook.com/process/blockout/metrics)). 블록아웃은 스케치, 바닥면과 크기 견본 인물과 벽 세우기, 바로 플레이테스트, 갈래 내어 되풀이하기의 순서다. 블록아웃이 시험할 것은 덩어리, 치수(문, 계단, 점프가 맞는가), 길 찾기(길을 잃었다고 느끼지 않고 주 경로를 찾는가), 대부분이 끝까지 갈 수 있는가다. 격자는 둠과 퀘이크가 32단위 플레이어에 32나 64, 유니티가 1m 플레이어에 1이나 2, 언리얼이 60단위 플레이어에 50·100이나 64·128이다. **벽은 견본 인물 키의 150~200%, 문간과 복도는 인물 폭의 두 배 이상**으로 시작한다 ([LDB 블록아웃](https://book.leveldesignbook.com/process/blockout)). 배치 단계에서는 경험 목표를 하나 이상 정한 뒤 박자를 계획하고, 개념 스케치를 5~10장, 거품 그림을 3장 이상 그리며, 평면은 모서리의 약 90% 이상이 직각인 상자꼴로 그린다 ([LDB 배치](https://book.leveldesignbook.com/process/layout)). Totten(일반)은 최종 충돌체와 같은 기하로 화이트블록을 짓고, 고칠 것이 큰 공간이 아니라 작은 세부만 남았을 때 아트로 넘기라고 한다. 팀 포트리스 2의 Badwater Basin은 수레가 플레이어를 막는 것을 테스트에서 보고 굴을 넓혔다 ([Totten 2014](https://gamedeveloper.com/design/excerpts-from-an-architectural-approach-to-level-design)).

1인칭 사례 수치도 몇 있다. Splash Damage의 Dirty Bomb 맵 Castle은 **부활 지점에서 목표까지 8~12초**를 목표로 했고, 최종 블록아웃은 스케치와 달랐다. Respawn의 에이펙스 레전드 World's Edge는 아트 단계에서 많이 바뀌었다. Neon White는 레벨 100개 넘게 냈고 그 두 배쯤을 버렸으며 한 레벨을 50번 넘게 고쳤다. Campo Santo는 그레이박스로는 박자 질문에 답할 수 없어서 Firewatch에서 그레이박스를 건너뛰었다 ([LDB 블록아웃](https://book.leveldesignbook.com/process/blockout)).

### 7.5 검증

헤일로 3가 가장 많은 수치를 남겼다 ([Wired 2007 사본](https://wirednews.pages.dev/2007/08/ff-halo-2), [Microsoft 블로그](https://learn.microsoft.com/en-us/archive/blogs/ewan/the-process-of-testing-halo3)). 마이크로소프트 사용자 연구팀은 일반 게이머 약 600명이 한 **3,000시간 넘는** 플레이를 분석했다(헤일로 2는 두 달이 안 되는 동안 400명이 2,300시간을 했고 매주 시험했다). 시험은 약 2주마다 모집한 플레이어 약 20명으로 돌렸다. 원격 측정은 위치, 쏜 무기, 탈것, 죽이고 죽은 것을 약 1제곱피트 정밀도로 남겼고, 모든 시험을 찍어 보고서에 이었다. 몇 분마다 창을 띄워 얼마나 빠져 있는지, 답답한지 물었고, 정글 레벨의 위치 점은 5초마다 찍었다. 고친 것은 싸고 AI와 상관이 없었다. 정글에서 30분 뒤 테스터 약 30명이 흩어져 있어서 **내려가기만 되는 턱**을 더했고 다음 판의 점이 모였다. 너무 멀리서 쏴서 탄을 낭비하자 사거리 안이면 조준점이 빨개지게 했다. AI 해병이 탈것을 차지해서 워트혹을 더했다. 레이스 포탑을 땅으로 겨눠 자폭해서 포탑이 숙이는 각을 막았다. 발할라 멀티플레이의 죽음이 한 기지에 몰려서 지형을 바꿨다. 절벽 하나를 30분 동안 오르려 한 테스터도 있었다. 한 주에 정글을 52%가 재미 5점, 40%가 4점으로 매겼다. 공개 베타에는 80만 명 넘게 와서 1,200만 시간을 했다.

밸브의 Mike Ambinder(GDC 2009)는 플레이테스트가 버그나 균형이나 포커스 그룹이 아니라 재미를 시험한다고 한다. 죽음, 레벨 시간, 아군 사격을 모으고, 팀 포트리스 2 Dustbowl의 죽음 밀집 지도를 보였다. 한계도 적었다. 평균은 극단을 가리고, 자료에는 맥락이 없고, 없는 무늬가 보인다. 묻는 순서는 설문, 개인, 집단이고, 설문 예로 레프트 4 데드의 적을 1~7점으로 매긴다. 심박, 피부 전도, 시선 추적, 뇌파, 근전도 같은 생리 측정은 비용과 거슬림을 경고하며 소개했다 ([Ambinder 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf)). 밸브의 한 주는 금요일 플레이테스트를 중심으로 돌고 6~8명의 "캐벌"이 맡는다. 에피소드 2에서 Phil Co는 테스트 결과로 전투가 쉬는 구간과 저격을 돕는 건물을 더했다. 기본 측정은 플레이 시간, 죽음, 승률, 한 지점까지 걸린 시간(첫 보스까지 초시계), 열 지도이고, 시험 하나는 15분 이하로 자른다 ([LDB 플레이테스트](https://book.leveldesignbook.com/process/blockout/playtesting)). 레프트 4 데드는 SurvivorBot 넷을 빨리 감은 시간으로 돌려 자동 부하 시험을 했다 ([Booth 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)). 에일리언: 아이솔레이션은 "순간 이동은 두 번만"이라는 속임수 한계를 품질 기준으로 썼다.

요소만 빌리는 측정법도 있다 ([Drachen 외, Game Analytics 14장](https://cmps-people.ok.ubc.ca/bowenhui/game/readings/gameAnalyticsCh14.pdf)). 케인 앤 린치: 독 데이즈는 디자이너가 한 플레이를 기록해 폭 2m의 "완벽한 길"로 넓히고, 테스터의 초 단위 위치를 겹쳐 벗어난 곳을 표시했다. 답답함 탐지는 1초마다 위치, 카메라, 체력, 이동 방식, 엄폐를 모았다. 모형은 **20단위 안에서 2번 이상 죽음**, 같은 길에서 빨라지는 걸음, 줄어드는 처치와 줍기가 함께일 때 답답함으로 봤다. 표본 22명 가운데 6명이 걸렸고 6명 모두 면담에서 답답했다고 했다. 시험마다 5~25명이라 사람이 손으로 찾기에는 너무 어려웠다. 툼 레이더: 언더월드는 격자 죽음 지도에 죽음 원인 층 8개를 GIS로 겹쳤다. 약 5×5m 칸 하나에 적과 까다로운 점프가 겹친 죽음이 몰려 있었다. Fragile Alliance 2는 죽음 약 38,000건을 모았고, 지하철 열차에 죽는 일이 많아 경고 신호를 더해 고쳤다. 갓 오브 워 라그나로크는 20명 출시 전 원격 측정에서 갑옷 쏠림을 보고 너프했고, 테스트가 계획한 장비 성장표와 맞을 때까지 되풀이했다 ([LDB 플레이테스트](https://book.leveldesignbook.com/process/blockout/playtesting)). 레인 월드의 레벨 디자이너는 지역마다 15~20번 돌아 문제 자리를 찾았고, 생물 AI를 묶지 않고 기하를 고쳤다(벽을 5칸에서 6칸으로 올렸다) ([Rain World](https://gamedeveloper.com/design/crafting-the-complex-chaotic-ecosystem-of-i-rain-world-i-)).

**공개 수치 없음**: 보편적인 "다 됐다"의 문턱, 의미 있는 결정 사이의 시간, 가장 가까운 피난처까지의 최대 거리, 최소 길 수는 어디에도 없다. 출처들에서 완성은 절대값이 아니라 상대값이다. 다음 시험의 흔적이 설계 의도와 맞으면 끝이다(헤일로의 점 모임, 갓 오브 워의 성장표, 케인 앤 린치의 2m 길).

(추론) 절차적 1인칭 레벨에서는 이것을 시드마다 자동 검사로 바꿀 수 있다. 목표까지 시간의 띠, 의도한 길에서 벗어난 정도, 원인 층을 붙인 칸별 죽음 밀집, 레프트 4 데드식 강도 정점과 휴식 창, 그리고 답답함의 흔적(좁은 반경 안의 거듭된 죽음과 빨라지는 걸음)이다. 헤일로와 레인 월드처럼 먼저 기하와 신호를 고치고 AI는 나중에 손댄다.

## 8. 절차적 생성: 손으로 만든 방을 규칙대로 잇고, 검사해서, 안 되면 다시 뽑는다

1인칭 절차적 게임은 대부분 손으로 만든 조각, 절차적 조립, 제약을 섞는다. 플레이할 수 있다는 보장은 미리 짠 그래프나 길에 검사와 재시도를 더해서 얻는다. 그 보장이 가장 깔끔하게 문서로 남은 곳은 1인칭이 아닌 게임이라 요소로만 빌린다.

1인칭 게임부터 본다. STRAFE의 Thom Glunt는 순수 절차적 레벨이 한 번도 좋게 느껴지지 않아 스펠렁키의 방식을 빌렸다고 한다. 방은 **작은 멀티플레이 맵처럼 플레이되게 지은 모듈**이고, 격자 대신 노드로 이어서 모양을 다양하게 했다. 손으로 만든 모듈 덕분에 조우, 수직, 매복을 다듬을 수 있었다. 적은 배울 수 있는 예측 가능한 규칙을 따르고, 개발의 상당 부분이 비밀에 들어갔다 ([Game Developer](https://gamedeveloper.com/design/5-design-lessons-90s-style-shooter-i-strafe-i-cribs-from-classic-games)). 공개된 SCP: Containment Breach 코드는 출구 수와 꺾임으로 나눈 방 모양 다섯(ROOM1, ROOM2, ROOM2C, ROOM3, ROOM4), 구역 셋, 시설 격자 크기 19를 쓴다. 방 템플릿을 구역과 모양으로 거른 뒤 rooms.ini의 "Commonness" 가중치로 뽑는다. 따로 있는 숲 생성기는 격자 10, 벗어남 40%, 갈래 65%, 되돌아옴 27%의 확률을 쓴다 ([MapSystem.bb](https://raw.githubusercontent.com/Regalis11/scpcb/master/MapSystem.bb)). GTFO는 10 Chambers가 아니라 커뮤니티가 역설계한 내용이다. 구역은 보통 생체 스캔이 드는 보안문으로 나뉜 영역(A~Z) 하나 이상이고, "지오모프"라는 미리 만든 덩어리를 격자에 놓는다(대부분 타일 크기 64). 아치, 구멍, 문 같은 "플러그"가 지오모프를 잇고, 격벽 열쇠와 주·부·과부하 층이 따로 있으며, 시드 셋(BuildSeed, HostIDSeed, SessionSeed)과 데이터 블록이 배치를 정한다 ([GTFO 생성 분석](https://google0101-ryan.github.io/2024/03/16/gtfo-levelgen.html)). 공식 설명으로는 4인 협동 공포 FPS이고, 출시 때 원정이 80개를 넘었다 ([GTFO 공식](https://gtfothegame.com/llms.txt)).

딥 록 갤럭틱의 Søren Lundgaard는 손으로 만든 부품과 코드를 섞은 방식을 "절차적 레벨 디자인"이라 부른다. 동굴은 임무의 앞이나 뒤에 나오게 정할 수 있고 안에 든 것도 조절한다. 지형 기술을 먼저 증명해야 했다. 비공개 알파에는 동굴 구성이 7~8개, 주 목표는 하나(정한 양의 모르카이트 모으기)였다. 세계 전체가 아니라 파낸 동굴만 존재한다 ([GamingBolt](https://gamingbolt.com/deep-rock-galactic-interview-heigh-ho-off-to-plunder-we-go)). 첫 시제품은 마인크래프트의 블록 세계 생성을 베꼈고, **동굴의 지형이 난이도를 정해서 깊은 굴일수록 지나가기도 빠져나오기도 어렵다**(검색 요약) ([PCGamesN](https://www.pcgamesn.com/deep-rock-galactic/deep-rock-galactic-unreal-engine-4)). 헌트: 쇼다운은 새 맵마다 보스 공간의 크기, 단서 수, 입구 수 같은 규칙을 먼저 만든다. 보스 구역은 엄격한 치수로 두 팀 모두에게 공격과 방어의 선택지를 주는 작은 멀티플레이 맵처럼 짓고, 초반 탐색에는 트인 공간을 준다. 값은 공개하지 않았다 ([80.lv](https://80.lv/articles/the-development-of-hunt-showdown)). 레프트 4 데드는 디자이너가 물건 묶음과 무기 상자의 후보 자리를 여럿 놓고 감독이 고른다. 디자이너의 배치를 남긴 이유는 예측할 수 있는 후보 자리가 돕고, 시각적 이야기를 허락하고, 아트 배치를 풀기 때문이다. **대본 변형을 여럿 두어도 고정 배치는 외워지고 협동을 달리기 경주로 만든다** ([Booth 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)). 다크 앤 다커는 반대 방향의 교훈이다. 2024년 개발자 질의응답을 옮긴 스팀 글(2차 전달)에 따르면 새 플레이어와 중급 플레이어가 배울 수 있도록 맵 배치를 상당히 덜어 냈고, 모두가 같은 조건에서 시작하도록 무작위 생성은 남겼다 ([Steam 토론](https://steamcommunity.com/app/2016590/discussions/0/4522261213604352083)). 리썰 컴퍼니는 내부 생성기의 개발자 설명이 없다. 비상구가 시설 깊은 곳에 더 잘 나오게 하는 모드 "Fairer Fire Exits"가 있다는 것은 기본 배치가 깊이를 따지지 않는다는 뜻으로 읽힌다(팬 자료) ([Thunderstore](https://thunderstore.io/c/lethal-company/p/MikuOreo/Fairer_Fire_Exits/v/1.1.0/required)).

보장 장치의 수치는 1인칭이 아닌 게임에 있다. 아래 표는 모두 **요소만**이다.

| 게임 | 보장 장치와 수치 | 출처 |
|---|---|---|
| 스펠렁키 | 4×4 격자의 방 16개, 방마다 10×8타일. 방 종류는 0(곁방), 1(좌우 출구), 2(좌우와 아래), 3(좌우와 위)이다. 맨 윗줄에서 시작해 1~5를 굴린다(1~2 왼쪽, 3~4 오른쪽, 5 아래). 가장자리에서는 내려가고 방향을 바꾸며, 맨 아랫줄에서 더 내려가려 하면 출구를 놓는다. **주 경로를 먼저 보장**하고 나머지 칸은 0번으로 채운다. 종류마다 템플릿 약 8~16개, 확률 타일, 5×3 장애물 조각, 무작위 좌우 반전 | [1부](http://tinysubversions.com/spelunkyGen/), [2부](http://tinysubversions.com/spelunkyGen2/) |
| 언익스플로어드 | 층마다 5×5 마디 격자. 시작과 목표가 큰 고리를 두 호로 나눠 **늘 두 길**이 있다. 큰 순환 종류 24개에 작은 순환과 막다른 길을 목표 크기까지 더한다. 다시 쓰기 규칙 약 5,000개, 평면 모듈 약 50개, 첫 고리에 규칙 약 40개. 자물쇠와 열쇠를 일반화하고, 둘의 관계를 남겨 "도움 기도" 기능이 진행을 막는 것을 찾게 한다 | [Boris the Brave 2021](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/) |
| 엔터 더 건전 | 층마다 손으로 만든 흐름 그래프 4~8개. 1층 후보 방 약 300개, 한 층에 같은 방 없음. 비밀 방은 90% 확률로 주로 막다른 끝에. 되짚기 최대 3번. 고리 복도 4~30단위(광산 층은 50). 보스는 시작에서 적당히 멀게, 적 방 사이에 쉼 방·상점·허브, 상자는 일방 고리 끝이나 깊은 곳. **가장 어려운 가운데 부분부터 생성** | [Boris the Brave 2019](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/) |
| 데드 셀 | 손으로 짠 세계 틀. 생물군마다 따로 쓰는 방 템플릿. 생물군마다 개념 그래프가 길이, 특수 방 수, 미로 정도, 입구에서 가장 가까운 출구까지 거리를 정하고, 맞을 때까지 방을 다시 고른다. 몬스터 예산: 전투 타일 250개에 5타일당 1마리면 50마리, 위험한 몬스터는 10타일로 치고, 한 발판에 둘은 없다 | [Game Developer](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-) |
| 디아블로 | 40×40타일 층. 미리 만든 세트피스는 층마다 많아야 하나. **다 걸어갈 수 없으면 처음부터 다시 뽑는다.** 바닥 타일 최소 수(카타콤 700, 동굴 600) | [Boris the Brave 2019](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/) |

**공개 수치 없음**: 리썰 컴퍼니의 내부와 비상구, R.E.P.O.의 모듈, 다크 앤 다커의 모듈 체계, Roboquest, Gunfire Reborn, Ziggurat의 생성은 개발자 수준의 설명이 없다. 버민타이드와 다크타이드의 맵은 손으로 만들었고 감독만 절차적이다. GTFO의 타일 크기(미터)와 적 배치 예산, SCP: CB의 구역 경계와 기본 맵 크기도 알 수 없다.

(추론) 1인칭 게임들(STRAFE, SCP: CB, GTFO, 딥 록 갤럭틱, 레프트 4 데드)의 공통 요리법은 이렇다. 정한 격자나 소켓에 맞춘 손으로 만든 방이나 덩어리, 몇 안 되는 큰 구조(구역, 동굴 구성, 흐름), 시드로 고정한 가중 선택, 그리고 검사 단계다. 알아보는 힘은 구역마다의 키트에서 오고, 다양함은 어떤 손 작품이 나오느냐에서 온다. 지도 없는 게임에서는 다크 앤 다커의 배치 덜어 내기와 레프트 4 데드의 후보 자리가 같은 방향을 가리킨다. 플레이어가 방과 자리의 낱말을 배우게 하고, 방 자체가 아니라 **어느 방이 나오고 어떻게 이어지는지**를 무작위로 한다. 옮겨 올 보장은 다섯이다. 주 경로를 먼저 짓는다(스펠렁키). 고리마다 두 호를 두어 늘 두 길이 있게 한다(언익스플로어드). 검사에 실패하면 다시 뽑는다(디아블로, 건전). 열쇠와 자물쇠의 관계를 남겨 디버깅한다(언익스플로어드). 가장 어려운 가운데부터 생성한다(건전). 걸어 나와야 끝나는 원정이라면 딥 록 갤럭틱의 "깊을수록 빠져나오기 어렵다"가 깊이를 난이도로 바꾸는 가장 가까운 1인칭 근거다.

## 9. 1~4인 협동과 탈출: 압력은 생성 규칙에서 오고, 출구는 배신의 자리가 된다

1인칭 협동에서 가장 숫자가 많은 모형은 이번에도 레프트 4 데드의 감독이다 ([Booth 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)). 감독이 다루는 인구는 떠돌이(잦음), 20~30마리 무리(보통), 특수 감염자(보통), 보스(드묾), 무기 상자(드묾), 주울 물건(보통)이다. 무리는 보통 난이도에서 90~180초마다 오고, 부머의 토사물이 무리를 강제로 부르며 타이머를 되돌린다. 무리의 크기는 막 나온 뒤의 최소에서 시간이 갈수록 최대로 자란다. 무리의 75%가 뒤에서 오고, 느린 부머는 앞에, 스모커는 팀 위쪽에 생긴다. 모든 생성은 팀 둘레의 내비 영역 묶음인 **활성 영역 안에서만, 그리고 어느 생존자도 볼 수 없는 곳에서만** 일어난다. 떠돌이 수는 영역마다 저장한다. 맵이 시작할 때 탈출로 길이와 원하는 밀도로 정하고, 영역이 활성 묶음에 들면 생기고, 나가면 지우고, 보이게 되거나 감독이 쉬는 중이면 0으로 만든다. 그래서 적은 개체를 돌려 써서 수백 마리가 있는 것처럼 보인다. 봇 덕분에 밸브는 늘 4인 팀을 가정하고 튜닝했고, 중간에 들고 나기가 됐다. 봇은 아군을 쏘지 않고, 화염병을 쓰지 않고, 사람 동료를 먼저 챙기며, 많이 뒤처지면 아무도 보지 않을 때 팀 곁으로 순간 이동한다.

다크타이드(Fatshark)는 이 모형을 이어 간다. 떠돌이는 근접, 8~12m를 지키는 돌격형, 멀리서 쏘는 소총수로 나뉘고, 무리는 수가 많아야 한다. 특수 적은 붙잡는 쪽(Pox Hound, Trapper)과 흩뜨리는 쪽(Bomber, Poxburster, Flamer, Sniper, Mutant)이다. 특수 적에게는 분명한 소리와 모습의 신호와 단순한 행동이 있어야 한다. **어느 특수 적이든 혼자서 처리할 수 있다.** 동료가 쓰러지면 남은 사람이 그만두는 고리를 막으려는 규칙이다. 화면에는 최대 200 개체가 뜬다 ([Fatshark](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)). 전투 디자이너 Mats Andersson은 시나리오를 단순하게 시작해 플레이어가 익숙해질수록 올린다고 했다. 후반의 예는 무리, 특수 적 셋, 큰 괴물, 빠른 적을 한데 묶는다 ([Level Infinite](https://levelinfinite.com/news/the-undeniable-attraction-of-warhammer-40000-darktides-chaotic-combat)). 버민타이드 2와 다크타이드의 "충돌 감독"이 적의 자리, 때, 종류를 정한다(검색 요약). 특수 적을 최대 80초까지 붙잡아 둔다는 모더의 분석은 확인되지 않았다.

혼자 하기에 대한 1인칭 입장은 셋으로 갈린다. GTFO는 네 명보다 적어도 난이도를 바꾸지 않는다. 잠든 적은 빛이나 소리에 깨고, 팀이 무너지지 않게 잠입을 권하며, 자원과 정보가 모자라 서로 말하게 만든다(공식) ([GTFO 공식](https://gtfothegame.com/llms.txt)). 10 Chambers의 Robin Björkell은 일부러 어렵게 하고 길 표시를 아주 적게 둬서 플레이어가 붙어 일하게 했다고 말한다. 같은 기사는 출처 없이 플레이어의 80%가 첫 레벨을 못 깬다고 적고, 네 명이 안 되는 팀을 위한 봇이 온다고 전한다 ([Level Infinite](https://www.levelinfinite.com/news/the-appeal-of-a-challenge-gtfo-and-what-it-means-to-10-chambers/)). 딥 록 갤럭틱은 협동 게임이지만 연습할 수 있게 "혼자 하기 좋게" 만들었다 ([GamingBolt](https://gamingbolt.com/deep-rock-galactic-interview-heigh-ho-off-to-plunder-we-go)). 레프트 4 데드는 봇으로, 다크타이드는 혼자 처리할 수 있는 위협으로, GTFO는 조절하지 않는 것으로 답했다.

탈출 장르의 출구 압력은 팬 자료가 대부분이다. 타르코프는 맵마다 탈출 지점이 여럿이지만 한 판에 하나만 쓸 수 있고, 쓸 수 있는 곳이 무작위로 바뀌며, 일부는 열쇠나 돈이 든다. 차량 탈출은 돈이 들고 오래 걸린다(팬 자료) ([HyperX](https://blog.hyperx.com/article/9193/how-to-extract-in-escape-from-tarkov)). 판의 길이는 맵에 따라 20~50분이라는 판과 15~45분이라는 예전 판이 서로 맞지 않는다(검색 요약) ([Wikiwand](https://www.wikiwand.com/en/articles/Escape_from_Tarkov)). 헌트의 보스 투기장은 두 팀 모두에게 공격과 방어의 선택지를 주는 작은 멀티플레이 맵처럼 짓는다 ([80.lv](https://80.lv/articles/the-development-of-hunt-showdown)).

출구가 어떤 자리가 되는지는 1인칭이 아닌 게임의 자료가 가장 분명하다. 3인칭 강도·탈출 모드인 Fragile Alliance 2(요소만)의 죽음 약 38,000건을 보면, 용병이 가장 많이 배신한 곳은 **도로와 출구 구역**으로, 55.72%였다. 전리품을 들고 거의 빠져나갔을 때다. 환경 죽음(터지는 차)의 76.04%가 출구 구역에서 났다. 경찰은 자기가 생기는 출구 구역에서 가장 많이 죽었고(69.32%), 배신자는 주로 출발 구역에서 죽고(61.25%) 출구 구역에서는 드물게 죽었다(8.81%). 한 판은 몇백 초였고, 두 번째로 죽으면 다시 살아나지 못했다 ([Drachen 외, 14장](https://cmps-people.ok.ubc.ca/bowenhui/game/readings/gameAnalyticsCh14.pdf)). 레인 월드(요소만)는 정해진 때에 퍼붓는 비가 쉼터 밖의 플레이어를 죽이고, 비 시계가 남은 시간을 보여 주며, 모자란 먹이가 매 순환 새 곳으로 밀어낸다 ([Rain World](https://gamedeveloper.com/design/crafting-the-complex-chaotic-ecosystem-of-i-rain-world-i-)).

**공개 수치 없음**: 리썰 컴퍼니의 할당량, 시계, 배 출발 규칙, R.E.P.O.의 운반과 탈출 설계, 다크 앤 다커의 출구 시간, 딥 록 갤럭틱의 인원별 조절과 혼자 할 때의 드론, 버민타이드 감독의 값은 개발자 출처가 없다. 무거운 전리품이나 광차를 옮기는 길을 다룬 1인칭 출처도 없다. 헌트의 맵 크기, 건물 단지 수, 탈출 지점 수도 찾지 못했다.

(추론) 레프트 4 데드에서 다시 모이게 하는 압력은 대본의 벽이 아니라 생성 규칙(뒤에서 오는 무리 75%, 토사물을 맞은 사람에게 오는 무리, 봇 순간 이동)에서 나온다. 탈출 게임에서 흩어지게 하는 압력은 출구에서 나온다(사람마다 출구 하나인 타르코프, 출구에서 배신이 몰리는 Fragile Alliance 2). 친구 무리의 원정에서 **출구 구역은 겁과 배신이 몰리는 자리**가 될 것이니 일부러 설계한다. 혼자 하기의 세 답 가운데, 친구 없이도 살아남아야 한다는 우리 원칙에 가장 가까운 공개 규칙은 다크타이드의 것이다. 모든 특수 위협은 분명한 소리와 모습의 신호를 내고, 맞는 행동을 하면 혼자서도 넘길 수 있다. 레프트 4 데드의 흐름 거리는 운반 길의 척도로도 쓸 수 있다. 시드마다 보물 자리에서 출구까지 내비 메시를 따라 잰 거리다. 1인칭 출처의 위협 수는 감독이 거리를 쥐는 포식자 하나(에일리언), 20~30마리 무리와 특수 적(레프트 4 데드), 화면에 200 개체(다크타이드)까지 퍼져 있다.

## 10. NPC 인구와 기술 예산: 플레이어 곁의 작은 거품만 정밀하게 돌린다

사회가 있는 1인칭 게임은 정밀한 작은 거품과 값싼 추상 층을 함께 둔다.

| 게임 | 방식과 수치 | 출처 |
|---|---|---|
| 스토커 | 디자이너가 레벨마다 정하는 플레이어 둘레 반경(보통 **약 150m**) 안의 인물만 "온라인"으로 돈다. 밖은 온라인 행동의 LOD다. 애니메이션, 소리, 활성 소지품, 매끄러운 길 없이 전역 내비 그래프로만 움직이고, 오프라인 싸움은 공식과 무작위로 정한다. 플레이어가 있는 레벨만 온라인이다 | [Iassenev](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| 킹덤 컴: 딜리버런스 II | 맵에 NPC 약 2,400명(1편의 네 배), 절반쯤이 한 도시에 산다. 멀리 있어도 일과를 지키고 플레이어의 행동에 반응한다. AI 시뮬레이션 LOD로 프레임 시간과 메모리를 낮췄고, 스크립트는 LOD를 되도록 모르게 했다 | [GDC 2026](https://gdcvault.com/play/1035718/Supporting-Thousands-of-NPCs-in) |
| Shadows of Doubt | 시민마다 하루 **4~10번** 이동한다. 하루 일과를 미리 계획하는 데 인구에 따라 보통 10~15초 이하가 든다. 실시간으로 길을 다시 짜는 시민은 손꼽을 정도다(시체를 찾은 이 등). 이동 중인 시민끼리 서로 보는지는 전역 고리가 검사한다. 기억은 거의 100% 정확하게 시작해 흐려진다. 플레이어는 시민 약 90%와 결코 만나지 않는다. 화면과 가까운 정도로 AI 갱신 빈도를 정해 어느 순간이든 시민 95%의 비용이 미미하다 | [DevBlog 8](https://colepowered.com/?p=34142), [DevBlog 15](https://colepowered.itch.io/shadows/devlog/78044/shadows-of-doubt-devblog-15-moving-in-the-citizens) |
| 사이버펑크 2077 | Philipp Weber: 군중은 어디에나가 아니라 말이 되는 곳에 둔다. 밀도가 시간, 사건, 구역의 위험, 날씨를 따른다는 것은 기사의 해석이다 | [eip.gg](https://eip.gg/cyberpunk-2077/news/where-are-all-the-people-cyberpunk-2077s-crowd-ai/) |
| 레프트 4 데드 | 인구는 팀 둘레의 활성 영역 안, 보이지 않는 곳에서만 생기고 사라진다(9장) | [Booth 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) |
| 다크타이드 | 화면에 최대 200 개체 | [Fatshark](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452) |

실패의 모습도 1인칭에서 나왔다(검색 요약). 킹덤 컴 1편은 말을 가진 NPC 단 두 명 때문에 먼 거리 이동 행동을 따로 만들어야 했다 ([GamesRadar](https://gamesradar.com/games/rpg/kingdom-come-deliverance-had-to-add-complex-pathfinding-for-just-2-npcs-that-owned-horses-if-you-want-to-do-this-feature-you-have-to-support-it)). 2편에서는 밤마다 쿠텐베르크 시민이 성벽 밖으로 한꺼번에 빠져나가는 일이 보고되었고, 일과 체계 탓으로 여겨졌다 ([Vice](https://www.vice.com/en/article/kingdom-come-deliverance-2-players-horrified-by-bizarre-npc-behavior-at-night-what-is-going-on/)). Shadows of Doubt의 성능 모드는 시민 2,120명의 도시에서 먼 시민을 모두 같은 프레임에 옮겨 주기적으로 멈추는 것을 보고, 그 일을 여러 프레임에 나눠 멈춤을 없앴다(팬 자료) ([Thunderstore](https://thunderstore.io/c/shadows-of-doubt/p/Adronyus/SOD_Performance/)).

엔진 예산은 문서에 있다. 언리얼의 애니메이션 예산 할당기는 스켈레탈 메시 일에 기본 **1.0ms**를 주고, 예시 단계로 1.0, 1.5, 2.0, 2.5ms를 든다. 덜 중요한 메시는 덜 자주(기본 10프레임마다 한 번) 돌고, 보간하는 컴포넌트는 많아야 16개, 화면 밖에서 도는 것은 많아야 4개다. 예산의 1.5배 압력에서 일을 줄이고, 2.0배에서 세게, 2.5배에서 비상으로 줄인다 ([Epic 문서](https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-budget-allocator-in-unreal-engine)). Godot은 뼈를 CPU에서 움직여 스켈레탈 물체 수천 개는 어렵다. MultiMeshInstance3D 위의 버텍스 셰이더 애니메이션은 수천 개를 그릴 수 있고, 개체마다 시간 어긋남과 빠르기(예: 50~150%)를 준다. 그래도 개체 변환 수천 개를 매 프레임 고치면 느릴 수 있다 ([Godot 문서](https://docs.godotengine.org/en/stable/tutorials/performance/vertex_animation/animating_thousands_of_fish.html)).

요소만 빌리는 예산도 있다. 어쌔신 크리드 유니티(GDC 2015, 일본어 기사)의 옛 엔진은 모든 종류를 합쳐 NPC 약 100명, 말하는 시민 약 20명, 플레이어 곁의 시민 약 4명이 한계였다. 새 체계는 세 단이다. 40m 이상은 저해상도 군중(폴리곤 약 2,000개, 뼈 11개, 하나에 25µs 미만, 스스로 움직이지 않음), 12~40m는 꼭두각시(150µs 미만), **12m 안은 완전 자율**(하나에 500µs~5ms, 많아야 40명)이다. 평균 비용은 옛 체계의 약 100분의 1이 되었다. "양치기" NPC 하나가 AI 자료를 쥐고 군중 무리를 이끌고, 디자이너는 군중 수, 밀도, 생성 자리를 정한다 ([Game Watch](https://game.watch.impress.co.jp/docs/news/20150307_691715.html)). 히트맨: 앱솔루션은 2012년 콘솔에서 1,200명 군중을 30fps로 돌렸다 ([GDC Vault](https://gdcvault.com/play/1015315/Crowds-in-Hitman)). 레인 월드의 생물은 화면 밖에서도 먹이를 찾고 비 오기 전에 집에 가는 생존 AI로 살고, 정해진 순찰 없이 "방의 매력"으로 느슨한 영역을 갖는다. 종마다 다르게 움직여서 한 종에게 막힌 길이 다른 종에게는 열려 있다. 12개 지역에 방이 약 1,600개다 ([Rain World](https://gamedeveloper.com/design/crafting-the-complex-chaotic-ecosystem-of-i-rain-world-i-)).

**공개 수치 없음**: 1인칭 게임의 방당이나 제곱미터당 NPC 밀도는 어디에도 없다. 스토커의 전체 NPC 수와 오프라인 갱신 주기, 사이버펑크 2077의 군중 수, Shadows of Doubt의 시민 수와 갱신 간격, Godot의 스킨 메시 수 벤치마크도 찾지 못했다.

(추론) 수십 명의 고블린 사회는 이 참고들에 비해 작다(어쌔신 크리드 유니티는 2014년 콘솔에서 곁의 자율 NPC를 많아야 40명 돌렸다). 그래도 1인칭의 문서화된 무늬는 그대로 쓴다. 플레이어 곁의 정밀한 거품, 모두를 위해 미리 짠 일과(하루 4~10번 이동), 사건에 반응하는 몇 명만 실시간으로 다시 계획하기, 보이지 않는 곳에서만 생성하고 정밀도를 바꾸기다. 광산에서는 소리와 시야가 굴을 따라가니 거품을 직선거리보다 굴 그래프의 거리로 재는 편이 맞다. 낮과 밤의 인구는 일과 자료(누가 몇 시에 어디 있는가)로 적고, 킹덤 컴 2의 밤 탈출처럼 여러 일과가 한 목적지를 함께 쓰지 않게 한다. 먼 NPC의 갱신은 여러 프레임에 나눈다. Godot에서는 플레이어 곁에만 스켈레탈 애니메이션을 쓰고, 멀거나 많은 것은 MultiMesh 버텍스 애니메이션으로 그린다. 상태를 C# 구조체 배열에 두고 틱마다 한 번 부르는 우리 규칙은 이 "값싼 추상 층과 정밀한 거품" 무늬와 맞는다. 일과와 기억은 구조체에 두고, 거품 안에 든 고블린만 노드와 애니메이션을 다 받는다.

## 11. 고블린 소굴에 바로 쓰는 규칙, 시작값, 검사표

이 장은 개념을 정한 뒤에 설계를 검사할 때 쓴다. 표가 개념을 대신하지 않는다. 대상은 NPC 사회가 있는 1인칭 협동 잠입·사회 샌드박스다. 옛 광산의 고블린 소굴이고, 높이가 여럿이고, 길이 여러 갈래이고, 흙바닥의 땅 울림을 듣는 포식자가 있고, 판마다 배치가 바뀌고, 지도가 없고, 1~4인이 한다. "시작값"은 출처의 값을 처음 넣어 볼 값이다. 플레이테스트로 재서 "우리 값"으로 바꾸고, 바꾸기 전까지는 `data/constants.yaml`에 시작값 후보로만 둔다. 표시는 앞과 같다. 표시가 없으면 1인칭 근거다.

### 11.1 규칙과 시작값

| 영역 | 규칙 | 시작값 | 근거 |
|---|---|---|---|
| 길 찾기 | 목표를 길보다 먼저 보여 준다. 출구 쪽 빛, 랜드마크 기계, 보물의 빛이 닿기 전 여러 마디에서 보인다 | 입구 다음 첫 갈림길 전에 한 번 이상(추론) | 데이어스 엑스, 하프라이프 2의 시타델, 헤일로의 도서관 |
| 길 찾기 | 눈높이 위의 단서는 움직임, 소리, 빛으로 끌어 올린다. 약하게 시작해 놓치면 한 단계씩 올린다 | 움직임, 소리, 빛의 순서(운하 문) | 하프라이프 2의 새와 운하 문, 로스트 코스트 |
| 길 찾기 | 목표에 다가가는 거리는 목표 크기쯤으로 둔다 | 10m 방이면 약 10m | Upton(레인보우 식스) |
| 길 찾기 | 방마다 출구를 적게 두고, 길고 좁게 벽을 감아 도는 굴을 두지 않는다 | 출구 2~4(추론. 다섯은 읽기 어렵다) | Skin Deep, 디스아너드 2 |
| 길 찾기 | 구역마다 다른 얼굴(재질, 빛 색, 소리)을 주고 한 색에는 한 뜻만 준다. 판이 바뀌어도 문법은 같다 | 길, 오를 수 있음, 출구의 색을 하나씩 고정 | 미러스 엣지, 프레이, Skin Deep |
| 길 찾기 | NPC 따라가기와 소리는 보이는 단서를 돕는 데만 쓴다 | 알아채는 비율 7%, 15%(LDB 추정, 일반) | 하프라이프 2의 새 |
| 길 찾기 | 지나온 곳을 돌아보는 전망 자리를 둔다 | 구역마다 하나 이상(추론) | Upton, 레이븐홈의 지붕 |
| 공간 | 흙은 드러난 땅, 돌 턱·널빤지·가구는 피난처다. 흙 구간 둘을 조용한 완충 없이 잇지 않는다 | 흙 구간 사이에 피난 바닥 하나 이상(추론) | 하프라이프 2의 개미귀신 해변, 시프(Smith) |
| 공간 | 시끄러운 바닥은 밝게 비춘다. 실패할 확률이 0인 길이 있거나 그렇게 보이게 한다 | 방마다 0실패 길 하나(추론) | 시프(Smith) |
| 공간 | 좁고 어두운 곳 뒤에 크고 밝은 곳을 둔다 | — | 하프라이프 2, 로스트 코스트 |
| 박자 | 정점은 짧게 붙잡고 반드시 쉰다 | 정점 유지 3~5초, 휴식 30~45초 또는 충분히 나아갈 때까지 | 레프트 4 데드 |
| 박자 | 세 층으로 계획하고 잰다 | 3초(동작), 30초(조우), 3분(구역) | 헤일로 |
| 박자 | 포식자의 위협 게이지가 정점에 오래 머물면 물러난다. 새 행동은 시간으로 풀고 죽음으로 풀지 않는다 | 문턱과 머무는 시간은 공개 수치 없음 | 에일리언: 아이솔레이션 |
| 박자 | 천천히 시작하고 끝을 최고 강도로 만들지 않는다. 압박 뒤에는 보이는 쉼터를 둔다 | — | LDB, 하프라이프 2의 운하 |
| 구조 | 나무가 아니라 고리로 잇는다. 막다른 길은 보상이나 숨을 곳으로 값을 치를 때만 둔다 | 주 그래프의 순환 1~2(언익스플로어드, 요소만) | 데이어스 엑스, 데스루프 |
| 구조 | 장애물마다 해법을 여럿 둔다 | 2~3종(기술, 행동, 사람) | 데이어스 엑스 |
| 구조 | 돌아가는 길은 바뀐다(새 위협, 닫힌 길, 연 지름길). 지루한 되짚기는 일방 낙하로 막는다 | — | 헤일로 3, 하프라이프 2 |
| 가르치기 | 땅 울림 규칙은 고정된 첫 구역에서 압력 없이 한 번 가르치고 생성된 판에서 시험한다. 압박 속의 피드백은 더 크게 낸다 | — | 하프라이프 2의 훈련방, 포털, Jeff Lane |
| 감각 | 탐지에는 시간이 걸리고, 그 시간은 거리에 비례한다 | 중간 거리 약 1~2초(라스트 오브 어스, 요소만) | 에일리언(원뿔 안에서 쌓이는 탐지, Thompson 분석) |
| 감각 | 경계한 NPC는 더 멀리가 아니라 더 빨리 본다. 들킨 뒤에도 잠깐은 제압할 수 있다 | 제압 유예 1초 | 파 크라이 6 |
| 감각 | 경계는 늦게 오르고 단계를 밟아 내린다. 의심은 미룬 뒤에 준다 | 미루는 시간은 공개 수치 없음 | 시프, 파 크라이 6 |
| 감각 | NPC가 보는 가시도는 몸의 한 점으로, 플레이어 자신의 가시도는 발밑 바닥 빛으로 잰다 | 가슴 높이 한 점(라스트 오브 어스, 요소만) | 시프 |
| 감각 | 보이지 않는 감시자는 혼잣소리를 낸다. 화면 밖의 먼 NPC는 덜 듣는다 | 청력 절반, 대사 세 층(블랙리스트, 요소만) | 파 크라이 6 |
| 감각 | 소리 거리는 굴을 따라 잰다. 땅 울림이 퍼지는 규칙은 따로 정해 플레이어에게 알린다 | 10m 떨어진 소리가 50m를 돌아감(블랙리스트 예, 요소만) | 시프(기하를 따라 퍼지는 소리) |
| 관찰 | 방마다 들어가기 전에 감시자를 셀 수 있는 관찰 지점을 둔다. 턱 위 궁수의 시야선은 낮은 천장과 튀어나온 바위가 끊는다 | 방마다 하나 이상(추론) | 파 크라이 6의 표시하기, 디스아너드 |
| 사회 | 공개에서 사적까지 구역마다 사회 규칙을 나눈다 | 여섯 유형, 개인 사적은 소굴마다 하나(히트맨, 요소만) | 파 크라이 6의 제한 구역 |
| 사회 | 목격은 짜지 않고 감각으로 정한다. 낯선 이를 기억하고 그 기억은 흐려진다. 나중에 찾은 시체는 조사를 연다 | 소리가 10초 들리다 5초 끊기면 조사(블랙리스트, 요소만) | Shadows of Doubt |
| 사회 | 치운 공간도 다시 차거나 반응한다 | — | 파 크라이 3·4 |
| 사회 | 한 화면에서 따로 움직이는 감시자를 묶는다. 역할은 실루엣, 빛, 소리로 읽힌다 | 약 4단위(다중 물체 추적, 일반) | 파 크라이 6의 혼잣소리 |
| 포식자 | 보이지 않을 때도 순간 이동하지 않고 무대 뒤로 실제로 움직인다 | 순간 이동은 12~18시간에 두 번(컷신만) | 에일리언 |
| 포식자 | 절대 살피지 않는 구역을 표시한다. 수색은 지날 때마다 좁히고, 도넛 모양으로 최소 거리를 지킨다 | 반경과 간격은 공개 수치 없음 | 에일리언 |
| 포식자 | 시야가 아니라 바닥 재질로 숨는다 | 안전 바닥 사이 간격은 공개 수치 없음 | 암네시아(검색 요약) |
| 포식자 | 추격 길은 곧은 길도 미로도 아닌 고리이고, 빛이 출구 쪽 길잡이다 | — | 아웃라스트 2, Peters(요소만) |
| 협동 | 생성과 정밀도 변화는 아무도 보지 않는 곳에서만 일어난다. 다시 모이게 하는 압력은 생성 규칙으로 만든다 | 무리의 75%는 뒤에서 | 레프트 4 데드 |
| 협동 | 모든 특수 위협은 분명한 신호를 내고 혼자서도 넘길 수 있다 | — | 다크타이드 |
| 협동 | 출구 구역을 겁과 배신의 자리로 설계한다 | 배신의 55.72%가 출구 구역(Fragile Alliance 2, 요소만) | 타르코프(팬 자료) |
| 인구 | 정밀한 거품은 플레이어 곁에만 둔다. 광산에서는 굴 그래프의 거리로 잰다 | 스토커 약 150m(지상) | 스토커, Shadows of Doubt |
| 인구 | 일과는 미리 짜고 반응하는 몇 명만 다시 짠다. 한 목적지를 함께 쓰지 않고 먼 갱신은 프레임에 나눈다 | 하루 4~10번 이동 | Shadows of Doubt, 킹덤 컴 2 |
| 인구 | 애니메이션에 프레임 예산을 두고 먼 것은 버텍스 애니메이션으로 그린다 | 1.0ms(언리얼 기본) | 언리얼과 Godot 문서 |
| 치수 | 크기는 몸의 배수로 정한다. 한 줄로 지나는 굴은 2배, 엇갈리거나 짐 옆을 지나는 굴은 3배 이상 | 몸 폭의 2배, 3배(추론) | LDB, 소스, 레프트 4 데드 |
| 치수 | 문과 천장은 실제보다 높게 짓는다. 계단은 30~35°이고 12~16단마다 층계참 | 문 높이 1.25~1.56배, 천장 1.67~1.78배(몸 높이 기준) | LDB, 소스, 레프트 4 데드 |
| 치수 | 그냥 넘는 턱과 피해 없는 낙하를 정해 모든 판에서 지킨다 | 턱 0.46m(18단위), 낙하 약 6m(하프라이프 2) | 소스 SDK, 팀 포트리스 2(256단위) |
| 치수 | 블록아웃은 크게 시작한다 | 벽은 인물 키의 150~200%, 문간은 인물 폭의 2배 | LDB |

### 11.2 시드마다 자동으로 하는 검사

팀들이 손과 눈으로 한 검사를 생성기의 검사로 바꾼다. 하나라도 실패하면 그 시드는 버리고 다시 뽑는다(디아블로, 엔터 더 건전, 요소만). 통과 기준의 숫자는 시작값이다. 같은 시드 4인 생성 검사(`game/dungeon/generator/gen_test.tscn`)와 헤드리스 4봇 실행(`tools/run_local4.ps1`)에 얹을 수 있다(추론).

| 검사 | 통과 기준(시작값) | 근거 |
|---|---|---|
| 순환 | 주 그래프에 순환 1~2개 이상. 고리마다 두 호가 있어 늘 두 길이 있다 | 데이어스 엑스, 데스루프, 언익스플로어드(요소만) |
| 막다른 길 | 붐비는 길에는 0개. 길 밖의 막다른 길에는 보상이나 숨을 곳이 있다 | 데이어스 엑스, 데스루프 |
| 방의 출구 | 모든 방이 출구 2~4개(추론) | Skin Deep |
| 플레이 방식별 길 | 입구에서 각 목표와 출구까지 드러내고 걷는 길, 턱과 수직의 길, 잠입의 길, 폭력의 길이 각각 있다 | Douce, 태엽 저택 |
| 흐름 거리와 운반 거리 | 입구 기준 흐름 거리 장을 만들고, 보물 자리마다 출구까지 굴을 따라 잰 거리가 정한 띠 안에 든다(띠는 우리가 정한다) | 레프트 4 데드 |
| 흙 노출 | 흙 구간의 최대 길이가 상한 아래이고, 흙 구간 사이마다 피난 바닥이 있다(상한은 우리가 정한다) | 개미귀신 해변, 시프(Smith) |
| 시끄러운 바닥의 빛 | 시끄러운 바닥 칸의 밝기가 기준 이상이다 | 시프(Smith) |
| 관찰 지점 | 방마다 관찰 지점 하나 이상에서 그 방 감시자 자리 대부분에 시야선 광선이 닿는다 | 추론(파 크라이 6, 디스아너드) |
| 감시자 단위 수 | 어느 관찰 지점에서도 동시에 보이는 독립 감시 단위가 약 4 이하 | 다중 물체 추적(일반) |
| 위쪽 단서 | 눈높이 위에 놓인 목표마다 움직임, 소리, 빛 가운데 하나 이상이 붙어 있다 | 하프라이프 2 |
| 목표 먼저 보임 | 출구 빛이나 랜드마크가 첫 갈림길 전에 보인다 | 데이어스 엑스, 하프라이프 2 |
| 흐림 시험 | 렌더한 장면의 채도를 빼고 흐리게 했을 때 주 길이 가장 밝다 | Blendo, Rogers(요소만) |
| 구역의 얼굴 | 이웃한 구역끼리 재질, 빛 색, 소리 키트가 다르다 | 프레이, Skin Deep |
| 보이는 곳의 변화 금지 | 어느 플레이어의 시야에서도 생성, 순간 이동, 정밀도 변화가 없다 | 레프트 4 데드, 에일리언 |
| 살피지 않는 구역 | 포식자가 절대 살피지 않는 안전 바닥이 표시되어 있고, 포식자의 매복 자리와 겹치지 않는다 | 에일리언(추론) |
| 가장 나쁜 시드 | 점수가 가장 나쁜 시드 몇 개를 골라 사람이 해 본다 | 추론(Douce, 아케인) |

### 11.3 플레이테스트에서 재는 것

| 잴 것 | 어떻게 | 근거 |
|---|---|---|
| 위치 흔적 | 1~5초마다 위치를 찍어 점 지도와 열 지도를 만든다 | 헤일로 3(5초), 케인 앤 린치(1초, 요소만) |
| 갈림길에서 고르는 시간 | 갈림길에 들어선 뒤 한 길로 들어갈 때까지의 초를 잰다 | 공개 수치 없음(Taylor #7) |
| 지금 하는 일 | 몇 분마다 멈추고 "지금 뭐 하는 중인가", "얼마나 빠져 있나, 답답한가"를 묻는다 | 헤일로 3의 팝업, 밸브 |
| 입구 가리키기 | 무작위 때에 멈추고 입구 쪽을 가리키게 해 각도 오차를 잰다 | 추론(지도 없음) |
| 기억 지도 | 판이 끝나면 기억으로 소굴을 그리게 한다 | Mapstalgia(LDB) |
| 갈림길의 위험 | 고르기 전에 어느 길이 위험해 보이는지 묻고 실제와 견준다 | Taylor #7 |
| 잡힌 자리 | 잡히거나 죽은 자리를 원인 층(본 감시자, 들은 소리, 땅 울림, 추락)으로 겹친다 | 헤일로 3, 툼 레이더: 언더월드(요소만) |
| 답답함의 흔적 | 좁은 반경에서 2번 이상 잡힘, 같은 길에서 빨라지는 걸음, 줄어드는 줍기가 함께 나타나는지 본다 | 케인 앤 린치(요소만) |
| 강도 그래프 | 플레이어별 강도(받은 피해, 들킴, 포식자와의 거리)를 시간에 그려 정점 유지와 휴식 창을 확인한다 | 레프트 4 데드 |
| 시험 운영 | 한 시험은 15분 이하로 자른다. 완전히 막히기 전에는 돕지 않는다. 초보를 꼭 넣는다. 설문, 개인, 집단 순으로 묻는다 | 밸브, 하프라이프 2 해설 |
| 봇 부하 시험 | 헤드리스 봇 넷을 빨리 감은 시간으로 돌려 생성기와 감독을 시험한다(`tools/run_local4.ps1`) | 레프트 4 데드 |

### 11.4 공개 수치가 없는 값과 재는 법

| 값 | 처음 둘 값 | 재는 법 |
|---|---|---|
| 경비 원뿔의 각도와 길이, 탐지 초 | 약 1~2초(요소만)에서 시작하고, 역할마다 원뿔은 몇 개만 | 잡힌 자리 지도와 "왜 들켰는지 아는가" 질문. 이유를 말하지 못하면 원뿔보다 읽을거리를 먼저 고친다 |
| 순찰 한 바퀴 시간 | — | 관찰 지점에서 끼어들 틈을 찾기까지 걸린 시간 |
| 피난 바닥 사이 간격 | — | 흙 위에 머문 최대 시간, 땅 울림에 잡힌 자리의 분포 |
| 랜드마크가 보이는 거리 | — | 입구 가리키기의 각도 오차, 기억 지도에 그려진 랜드마크 수 |
| 고리와 갈래의 수 | 순환 1~2(요소만), 해법 2~3종 | 시드 검사, 막다른 길에서 되돌아선 횟수, 위치 흔적의 퍼짐 |
| 방당 고블린 밀도 | 화면당 따로 움직이는 감시 단위 약 4(일반) | 동시에 보인 감시 단위 수와 잡힌 원인 |
| 천장 높이와 폭의 느낌 | 천장은 몸 높이의 1.67~1.78배 | "여기가 안전해 보였나" 질문과 머문 시간 |
| 위협 게이지 문턱과 무대 뒤 시간 | 레프트 4 데드의 휴식 30~45초를 첫 값으로 | 강도 그래프, 포식자가 무리 곁에 머문 시간 |
| 숨을 곳 간격 | — | 추격에서 살아남은 비율과 추격의 길이 |
| 땅 울림 규칙과 가르치는 반복 수 | — | 첫 구역 뒤에 규칙을 말로 설명하는 비율, 다음 판에서 그 규칙을 쓰는 비율 |
| 엇갈려 지나는 폭 | 몸 폭의 3배(추론) | 4봇과 사람 시험에서 막히거나 밀친 횟수 |
| 다 됐다 | 다음 판의 흔적이 의도한 곳에 모인다 | 위치 흔적과 의도한 길의 비교(헤일로 3) |

### 11.5 열지 못한 출처

다음은 찾았지만 본문을 읽지 못해 규칙의 근거로 쓰지 않았다. Randy Smith의 GDC 2006 슬라이드(GDC Vault 회원 전용, Yang의 요약만 썼다). id의 GDC 2018 강연 "Embracing Push Forward Combat in DOOM"(Vault 회원 전용, 질의응답 쪽은 404). 밸브의 GDC 2014 에피소드 2 강도 그래프와 "가르치기, 시험, 비틀기"의 1차 설명(LDB를 거쳐 인용). Taylor의 GDC 2013 영상(글로 된 판만 썼다). Totten 책의 압축, 해방, 문턱 장. Scott Rogers의 책 Level Up! 본문. 밸브 개발자 위키의 치수와 레프트 4 데드 쪽(HTTP 403). Lee(2017)와 Douce(2017)의 강연 영상. 에일리언: 아이솔레이션의 레벨 디자이너 Catherine Woolley가 에일리언을 다른 길로 피하게 하려고 길을 많이 더했다는 인터뷰(검색 요약만 보였고 본문은 404). 게임 공간을 실제보다 크게 짓는다는 GamesRadar 기사(본문을 얻지 못했고, "20~30%" 확대라는 수치는 자동 생성 모음 사이트에서만 보여 확인되지 않았다). Intel의 히트맨 기술 자료(PDF가 너무 커서 열지 못했다). Frictional의 숨기 글과 USgamer 인터뷰 본문(서버 오류). Alvarez와 Franconeri의 논문(서버가 접속을 거부했다). 번지의 "30초의 재미" 원 출처와 TRUE 논문(CHI 2008). 너티 독의 GDC 2018 블록아웃 강연과 Joel Burgess의 스카이림 모듈 키트 글(두 번 다 열리지 않았다).

## 결론

공개된 수치는 공간이 아니라 체계에 있다. 엔진 상수, 감독, 지각 모형에는 숫자가 있지만 방의 크기, 고리의 수, 감시자의 밀도, 랜드마크가 보이는 거리에는 없다. 손으로 레벨 하나를 지은 팀은 그 레벨을 사람이 하는 것을 보고 판정했고(헤일로의 점, 밸브의 금요일), 공간 규칙을 숫자로 만들 까닭이 없었다. 판마다 배치가 바뀌는 게임은 처지가 반대다. 모든 시드를 눈으로 볼 수는 없으니 기계가 재야 하고, 재려면 숫자가 있어야 한다. 그래서 우리에게 빠진 배치 수치는 남의 게임에서 찾아낼 것이 아니라 우리가 만들어야 할 것이다. 출처의 규칙은 시드 검사가 되고, 그 검사의 문턱은 우리 플레이테스트의 흔적이 정한다.

땅 울림을 듣는 포식자가 있으면 플레이어 발밑의 바닥이 곧 안전의 변수가 된다. 시프가 플레이어의 빛 값을 발밑 바닥 쪽으로 기울여 자기 안전을 예측하게 한 것과 같은 구조다. 바닥 재질이 한눈에 구별되면 읽히기는 저절로 따라오지만, 판마다 그 시각 문법이 조금이라도 흔들리면 무너진다. 3인칭에서 빌린 지각 수치(화면 밖 NPC의 청력 절반, 세 층의 대사)는 NPC 대부분이 늘 화면 밖에 있는 1인칭에서 오히려 더 무겁다. 원정이 걸어 나와야 끝난다면 출구로 가는 길은 최고 강도의 끝판이 되어서는 안 되지만(LDB), 사회의 정점, 곧 겁과 배신의 자리는 될 수 있다(Fragile Alliance 2, 요소만). 그 길은 운반 거리, 돌아가는 길의 변화, 출구 구역의 설계로 따로 재고 짓는다.
