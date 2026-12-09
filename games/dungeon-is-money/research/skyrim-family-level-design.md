# 벽은 돌려 쓰고 사는 놈은 바꾼다: 스카이림 계열 레벨 디자인 역기획

> 작성 2026-12-09 · 역기획서 · 던전과 거점(요새, 야영지, 크리처 마을)을 설계할 때 옆에 두고 본다. 기획 문서를 고치지 않는다. 마지막 14장이 고블린 소굴(기획 20)에 바로 쓸 교훈과 수치다.

스카이림 계열 게임은 던전과 거점을 **두 겹으로 만든다. 벽과 바닥은 돌려 쓰는 키트로 짓고, 그 공간의 얼굴은 "누가 살고 무엇을 하는가"와 갈고리 하나로 만든다.** 스카이림의 던전 300여 개는 키트 일곱 벌에서 나왔고, 동굴 키트 하나가 200번 넘게 쓰였다. 그래도 굴마다 달라 보인 것은 사는 놈과 갈고리가 달랐기 때문이다. 전형적인 스카이림 던전은 "고유한 것 하나"를 적은 한 쪽짜리 기획에서 시작하는 한두 구역짜리 외길이다. 위험을 NPC에게 먼저 보여 주고 플레이어에게 시험하며, 보스와 보스 상자와 반대편에서만 열리는 지름길 문으로 끝난다. 거점은 사람 수만큼 일을 나눠 준다. 작은 광산의 산적 아홉에게 망보기, 모닥불 수다, 잠, 열쇠 지키기, 대장간, 높은 발판 순찰을 하나씩 맡기고, 오블리비언의 고블린 부족은 굴 하나에 9~26마리를 주술사, 토템, 전쟁 두목, 궁수, 요리사로 짠다. 탐지는 게임 데이터로 밝혀진 공식이다. 거리의 제곱으로 줄어 약 36m에서 0이 되고, 시선이 막힌 소리는 30%만 남는다. 친척 게임들은 같은 생각을 더 밀었다. 울티마 언더월드와 아르크스 파탈리스는 사회마다 층이나 방위나 깊이를 영토로 주고, 지도자 하나에게 원하는 것 하나를 쥐여 줬다. 다크 메시아는 방마다 발차기로 쓸 죽을 자리를 깔았고, 킹덤 컴은 실제 도시의 길과 일과를, 아바우드와 아우터 월드는 "막다른 길 없음"과 "늘 다른 길"을 원칙으로 삼았다. 욕을 먹은 때는 늘 사는 층이 얇아지거나 똑같이 되풀이된 때다. 오블리비언의 복사한 굴, 스타필드의 "늘 보던 네다섯 개" 거점, 블랙리치의 닮은 랜드마크, 엔데랄의 가짜 잡동사니가 그렇다. 고블린 소굴에 옮기면 **벽보다 사는 놈과 더미와 길을 판마다 바꾸고, 서열마다 자리와 높이를 주고, 구역마다 생김새가 다른 랜드마크 하나를 두고, 층 사이 시선을 끊어야 한다.** 그러지 않으면 카스스파이어처럼 한 놈이 보면 온 마을이 보는 굴이 된다.

## 이 문서를 읽는 법

다룬 게임은 둘로 나눈다. 베데스다 게임은 스카이림을 중심으로 모로윈드, 오블리비언, 폴아웃 3·4·76, 스타필드를 비교한다. 친척 게임은 울티마 언더월드 1·2(UU1, UU2), 아르크스 파탈리스(Arx), 다크 메시아, 엔데랄, 킹덤 컴 1·2(KCD1, KCD2), 아바우드, 아우터 월드다. 1인칭이 아닌 엘든 링과 고딕은 13장에 **요소만**으로 따로 모았다. 장은 게임이 아니라 주제로 나눈다. 각 장은 베데스다를 먼저, 친척 게임을 뒤에 둔다.

출처 표시는 이렇다. 인라인 링크는 직접 읽은 쪽이다. **(검색 요약)** 은 검색 엔진의 요약만 본 쪽이라 약하다. **(계산)** 은 출처의 수를 이 문서가 셈한 것이고, **(추론)** 은 이 문서의 해석이다. 스카이림의 수치는 UESP(게임 데이터를 정리한 위키)와 오블리비언 Construction Set 위키에서 왔다. 베데스다가 직접 쓴 Creation Kit의 레벨 디자인 튜토리얼(Layout, Encounters, Lighting, Dungeon Wrapup)은 사이트의 봇 차단 때문에 읽지 못했다. 가장 큰 빈 곳이다.

길이 단위는 베데스다 기준을 미터로 바꿨다. 버지스와 퍼키파일은 베데스다 캐릭터가 128유닛, "대략 6피트"라고 말했다 ([Game Developer, GDC 2013 재게재](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design)). 그래서 1유닛은 약 1.43cm, 256유닛은 약 3.7m, 512유닛은 약 7.3m, 2,500유닛은 약 36m다(계산).

**킹덤 컴의 범죄, 목격, 경비, 장물, 수색 규칙은 되풀이하지 않는다.** [오픈월드 사회 시스템 역기획](open-world-social-systems.md)의 1장(지각, 옷의 세 값), 2장(목격과 신고), 3장(범죄 기록과 수배), 4장(경비와 체포), 5장(장물과 몸수색), 9장(기억)을 본다. 같은 문서 6장이 NPC의 하루(패키지 더미)를 다루므로, 이 문서의 4장은 배치와 레벨에 닿는 부분만 적는다.

## 1. 큰 구조: 던전 하나에 갈고리 하나, 넷 중 셋은 한 구역짜리다

베데스다의 던전은 **한 쪽짜리 기획서**에서 시작한다. 조엘 버지스의 GDC 2014 발표는 레벨 목록이 정해진 직후의 "0번째 패스"에 "짧게", "**고유한 것 하나에 집중**", "에셋 요청 목록 만들기"를 요구하고, 에디터 배치, 자세한 종이 지도, 군더더기 문서를 금한다 ([Burgess, GDC 2014 슬라이드](https://www.slideshare.net/slideshow/3-10gdc2014-iterativeleveldesignprocess/34994256)). 그다음은 정해진 패스다. 1패스는 키트로 전체 배치를 끝까지 짓고 키트를 시험하는 단계이며, 최적화, 내비메시, 적 배치, 조명, 잡동사니를 금한다. 2패스가 "적, 순찰, 전리품, 장면"과 내비메시이고, 규칙은 "다 부수고 다시 시작하지 않는다"다. 3패스는 "임시나 빠진 것 없음"과 "황금 경로 밖도 소홀히 하지 않음"이다. 조명, 효과, 잡동사니는 아티스트가 주로 맡는 보너스 패스이고, 마지막이 플랫폼 테스트와 최종 내비메시와 최적화다 (같은 슬라이드). 3패스는 사내에서 "**부끄러워도 낼 수 있는**" 패스로 불렸다. 끝까지 지나갈 수는 있지만 자랑할 수는 없는 상태다 ([Escapist, GDC 2014 기사](https://www.escapistmagazine.com/?p=56731)). 폴아웃 4는 같은 흐름을 컨셉, 배치, 게임플레이, 채우기, 다듬기의 다섯 단계로 불렀다 ([DTF, GDC 2016 정리](https://dtf.ru/gamedev/3788796-modulnyi-dizain-fallout-4)).

규모는 작다. UESP는 던전 크기를 따로 불러오는 실내 칸인 "구역(zone)"으로 잰다. 1구역은 작음, 2~3구역은 중간, 4구역 이상은 큼이다 ([UESP Oblivion:Places](https://en.uesp.net/wiki/Oblivion:Places)). 스카이림 장소 목록을 종류별로 세면 아래와 같다 ([UESP Skyrim:Places](https://en.uesp.net/wiki/Skyrim:Places), 계산).

| 종류 | 개수 | 크기(기본판, 작음/중간/큼) |
|---|---|---|
| 동굴 | 91 (기본판 88) | 68 / 14 / 2 |
| 노르드 유적 | 45 | 18 / 20 / 4 |
| 드워프 유적 | 22 (기본판 18) | 5 / 3 / 6 |
| 광산 | 26 | 24 / 2 / 0 |
| 요새 | 20 | 10 / 10 / 0 |
| 거인 야영지, 용 둥지, 야영지 | 12, 11, 10 | — |

**동굴 넷 중 셋, 광산은 거의 전부가 한 구역이다.** 네 구역 이상인 큰 던전은 기본판 동굴, 유적, 광산의 약 6%뿐이고, 대개 퀘스트나 세력의 장소다(계산). 전체 규모는 던전 300여 개, 관심 지점 140여 개, 마을 37곳, 큰 도시 5곳, 지상 약 16제곱마일, "모두 꽤 큰" 드워프 던전 약 10곳, 키트 일곱 벌로 지은 실내 칸 400여 개, 던전 작업 약 2년 반이다 ([Game Developer, GDC 2013](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design)). 던전은 기본 10일, 깨끗이 비운 뒤에는 30일마다 다시 채워지고, 던전의 레벨은 처음 들어간 때 정해진다 ([UESP Respawning](https://en.uesp.net/wiki/Skyrim:Respawning)).

모양의 본보기는 메인 퀘스트의 첫 던전 블리크 폴스 배로다. UESP의 서술을 순서대로 읽으면 **"보여 주고, 그다음에 시험한다"** 는 박자가 보인다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))). 바깥 탑과 입구에 산적 3명씩이 있다. 안에서는 모닥불 옆 산적 둘이 죽은 산적 둘 곁에 있고, 플레이어를 못 본 산적 하나가 문을 열려다 다트 함정을 밟아 대개 죽는다. 같은 방의 석상이 답을 보여 주는 기둥 퍼즐, 스키버 셋, 천장에서 떨어지는 거대 거미가 뒤따른다. 거미는 "너무 커서 방을 나가지 못해" 물러나면 안전하다. 드라우그는 갑옷이나 옷을 걸친 시체만 일어나므로 읽을 수 있는 신호가 있다. 아벨은 압력판을 밟아 가시벽에 죽고, 그의 일기가 마지막 문의 단서다. 그 뒤로 칼날 진자와 그 너머의 당김줄, 기름 웅덩이, 햇빛이 드는 폭포 동굴, 발톱 퍼즐 문(조합은 발톱 자체에 있다)이 이어진다. 끝은 용언 벽, 관에서 터져 나오는 보스, 용의 돌, 지름길 출구다. 다트, 가시벽, 거미가 모두 NPC나 안전한 퇴로로 먼저 소개된다는 점이 공개된 비트 차트에 가장 가까운 자료다(추론). 던전 하나의 플레이 시간, 방이나 전투 수, 버블 다이어그램 사용 여부는 베데스다 쪽 자료에서 찾지 못했다.

폴아웃 3 때 에밀 파글리아룰로는 베데스다 게임이 "시간제한 장면"과 "일직선 레벨"을 피하고, 플레이어가 지도를 가로지르게 퀘스트를 놓는다고 했다 ([Game Developer, 2009](https://gamedeveloper.com/design/exploring-a-devastated-world-emil-pagliarulo-and-fallout-3)). 이 말은 세계 단위의 이야기다. 던전 하나는 오히려 외길이라는 비판을 들었다(3장, 12장).

친척 게임의 큰 구조는 **층 하나가 사회 하나의 영토**라는 점이 다르다. UU1의 스티지언 어비스는 여덟 층이고, 각 층은 한두세 사회의 "영역"이다. 1층은 고블린 두 부족과 인간 추방자, 2층은 광산과 산사람, 3층은 늪과 도마뱀인간과 산적, 4층은 기사단과 트롤이다 ([Ultima Codex: Abyssal Colony](https://wiki.ultimacodex.com/wiki/The_Abyssal_Colony)). 층마다 한 사람이 64×64칸 격자로 즉흥적으로 지었고, 인공지능 프로그래머 댄 슈미트가 여덟 층을 하나로 이었다 ([Filfre](https://www.filfre.net/2019/01/life-off-the-grid-part-1-making-ultima-underworld)). 더그 처치는 팀에 규칙도 문서도 없이 "던전 시뮬레이션"을 목표로 거의 내내 즉흥으로 만들었다고 말한다 ([Wikipedia: UU1](https://en.wikipedia.org/wiki/Ultima_Underworld:_The_Stygian_Abyss)). UU2는 로드 브리티시의 성을 허브로 두고 여덟 세계로 포털을 냈다. 고블린이 차지한 감옥 탑, 떠다니는 요새, 얼음 동굴, 마법 학교, 감옥 투기장 같은 곳이 저마다 사회 하나나 문제 하나를 중심에 둔다 ([Wikipedia: UU2](https://en.wikipedia.org/wiki/Ultima_Underworld_II:_Labyrinth_of_Worlds)). Arx도 여덟 층이며 깊이가 곧 종족의 땅이다. 맨 위가 인간의 성과 도시, 그 아래가 고블린 감옥과 파괴신의 신전, 3층이 고블린 도시와 트롤 광산, 더 아래가 지하 호수의 반군, 일사이드 전초기지, 맨 밑이 드워프 광산이다 ([Arx Libertatis wiki](https://wiki.arx-libertatis.org/World_of_Arx_Fatalis)). 폴 뉴래스는 2018년에 후속작의 구조로 허브와 바큇살 꼴의 포털을 내세우며, 15분짜리 퀘스트를 하러 10~15분을 걷게 하지 않겠다고 했다. 손으로 지은 레벨 안에서 생물 배치와 구성을 바꾸고, 같은 곳을 "두세 번에서 네 번" 다시 찾게 하겠다는 계획이었다 ([Game Informer, 2018](https://gameinformer.com/games/underworld_ascendant/b/pc/archive/2018/03/29/paul-neurath-discusses-how-underworld-ascendant-builds-on-the-immersive-sim-legacy.aspx)). 다크 메시아는 반대로 일직선 전투장을 정해진 순서와 밀도로 잇는다 ([Game Developer, Tom Cross 2010](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 아바우드는 열린 세계를 버리고 큰 구역 여러 개로 바꿨다 ([Wikipedia: Avowed](https://en.wikipedia.org/wiki/Avowed)).

## 2. 키트: 일곱 벌로 400칸을 짓고, 되풀이는 벽보다 잡동사니에서 들킨다

버지스와 퍼키파일은 키트를 "격자에 맞물리는 맥락 있는 체계"라 부르고 보드게임 카르카손에 견줬다 ([GDC 2013 슬라이드](https://www.slideshare.net/JoelBurgess/gdc2013-kit-buildingfinal)). 규칙은 단단하다. **바닥 넓이는 서로의 배수여야 한다.** 512×512×512 방은 256×256×256 복도와 맞물리지만 384 방은 틈이나 겹침을 만든다. 격자 스냅은 대개 넓이의 절반이다. 키트는 한 축(복도)이나 두 축(방)으로만 이어 붙이고, 세로 이음은 따로 하위 키트로 만든다. 바닥 두께와 피벗(바닥면, 가운데)은 일찍 못 박는다. 나중에 피벗을 바꾸면 수백 개를 손으로 고쳐야 하기 때문이다. 문틀 치수는 모든 키트에서 하나다 ([Game Developer, GDC 2013](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design)). 격자를 벗어나는 수도 정해져 있다. 돌린 조각을 새 스냅 기준으로 삼는 "Snap to Reference", 돌린 터널 조각 사이 틈을 아치로 가리는 "Pivot and Flange"(랫웨이), 격자에 맞춘 껍데기 안에 벽과 기둥과 발코니를 자유롭게 넣는 동굴의 "껍데기 짓기", 그리고 키트끼리 잇는 접착 키트다. 원칙은 "**키트마다 논리의 별난 점은 하나만**"이다 (같은 글). 동굴은 직각 격자 모듈이고, 모서리는 바닥에서 천장까지 닿는 삽입물과 돌기둥으로 가렸다. 이음매는 삼면 투영 텍스처가 숨겼고, 같은 동굴끼리는 조명과 고유 장식이 갈랐다 ([DTF](https://dtf.ru/gamedev/3788796-modulnyi-dizain-fallout-4)).

수치는 이렇다. 던전 팀은 **레벨 디자이너 8명과 전담 키트 아티스트 2명**이었고, 스튜디오는 약 90명이었다. 일곱 벌로 "족히 400칸이 넘게" 지었다. **동굴 키트는 200번 넘게** 쓰였고 하위 키트가 7개, 그중 작은 복도 하위 키트가 조각 약 50개다. 랫웨이 키트는 두 번 쓰였고 복도 하위 키트가 조각 7개다. 오블리비언은 비슷한 분량을 절반쯤 되는 팀으로 만들었다 ([Game Developer, GDC 2013](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design); [PC Games, 2013](https://www.pcgames.de/Spiele-Entwicklung-Thema-35261/Specials/So-entstehen-Skyrim-Fallout-und-Co-Das-modulare-Level-Design-von-Bethesda-erklaert-Teil-2-1067744/)). 키트 일정은 증명 1~3주(거의 디테일 없음, 대개 텍스처 없음), 그레이박스 1~4주, 본 제작 "몇 달", 다듬기는 계속이다. 목표는 "**돌아가지만 못생긴**" 상태에 최대한 일찍 닿는 것이다. 치수는 캐릭터 키 128유닛(약 1.83m), **가장 좁은 통로는 캐릭터 둘의 폭**(AI 둘이 비켜 갈 수 있게), AI가 오르는 경사는 보통 60°, 애니메이션이 보기 좋은 경사는 30~45°다 (같은 글).

**되풀이는 벽에서보다 잡동사니에서 먼저 들킨다.** 버지스는 플레이어가 넓은 건축의 되풀이보다 잡동사니 같은 세부의 되풀이에 더 나쁘게 반응했고, 1인칭에서 특히 그렇다고 말하며 이를 "아트 피로"라 불렀다 ([Kotaku, 2013](https://kotaku.com/an-incredibly-in-depth-look-at-the-making-of-skyrim-481342214)). 그래서 되풀이를 막는 규칙의 첫 줄이 **건축의 정체성과 공간의 정체성(사는 놈, 게임플레이)을 나누는 것**이다. 나머지는 오블리비언의 복사한 "창고" 칸 대신 잘게 나눈 키트, 드워프 복도를 얼음 동굴에 넣는 식의 키트 섞기, 외관이나 고유 적 같은 가벼운 고유 에셋, 어색한 이음매를 가리는 앰비언트 오클루전과 조명, 아트 리뷰, 그리고 새 조각마다 값을 하라는 "싸울 곳을 골라라"다 ([Game Developer, GDC 2013](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design)). 넓이 문제는 핵심 조각에서 고치고, 땜질 조각은 "더 깊은 문제 위의 반창고"라고 했다 (같은 글).

일은 이렇게 나눴다. 레벨 디자이너의 핵심 기술은 배치, 게임플레이, 마크업, 스크립트, 성능이다. 조명, 효과, 잡동사니 패스에서는 "대체로 손을 떼되 관심은 놓지 말라"고 했다. 아티스트가 "더 잘, 더 빨리" 하기 때문이다 ([GDC 2014 슬라이드](https://www.slideshare.net/slideshow/3-10gdc2014-iterativeleveldesignprocess/34994256)). 키트 아티스트와 디자이너는 첫날부터 붙어 일하고, 디자이너는 나쁜 조건에서 키트를 시험하며, 아티스트는 거친 조각을 일찍 넘긴다. 너무 가는 엄폐 기둥이나 비치는 벽 같은 실수가 관계를 해친다 ([Game Developer, GDC 2013](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design)). 망가지는 레벨에는 다시 하기, 다른 데 쓰기, 줄이기, 자르기, 특공대, "짧게 스스로 정한 크런치"를 쓰고 "죽음의 행군"은 피한다 ([GDC 2014 슬라이드](https://www.slideshare.net/slideshow/3-10gdc2014-iterativeleveldesignprocess/34994256)). 아티스트 하나에 디자이너 넷이라는 비율은 아트가 끝나기 전에 못생긴 키트로 배치를 끝까지 짓는 순서가 있어야 돌아간다(추론).

폴아웃 4는 이 체계를 넓혔다. 위치 키트 14벌이 공용 "빌딩 키트" 위에 섰고, 에디터 안 프리팹, 같은 형상에 벽돌, 벽지, 나무, 콘크리트를 바꿔 씌우는 재질 교체, 구멍 난 벽 11종으로 만드는 파손 조합 121가지, 아무 두 키트나 잇는 "소켓과 플러그"가 더해졌다. 세계의 "약 99.9%"가 표준 키트 방이고, 고유 소품 하나는 컨셉과 모델링에 약 2주가 든다. 실용 조각을 먼저, 부서진 변형을 다음에, 영웅 조각을 마지막에 만든다. 보스턴 도서관의 열람실 창과 천장처럼 키트로 지을 수 없는 정체성 조각은 미리 계획해야 했다 ([DTF](https://dtf.ru/gamedev/3788796-modulnyi-dizain-fallout-4)). 반대 사례도 같은 발표에 있다. 도심 구역을 처음에는 전초기지의 몇 배 시간을 들인 "슈퍼 던전"으로 지었다. 디자이너끼리 경계 다툼, 낮은 관심 지점 밀도, 평평한 길 위의 단조로운 AI 전투, 성능, 시각적 정체성 상실이 겹쳤고, 큰 구역 메시가 실패해 일정이 약 1년 밀렸다. 더 작은 모듈과 더 많은 디자이너로 풀었다 (같은 글).

친척 게임에서도 격자는 같은 구실을 한다. UU의 한 층은 64×64칸이고, 칸 종류는 막힘, 열림, 대각선 넷, 경사 넷이다. 바닥 높이는 0~15단계(15는 천장), 한 단계는 11유닛, 한 칸은 48유닛이다. 층마다 생물 칸이 256개(0번은 비고 1번은 플레이어), 물건 칸이 768개다 ([Ultima Codex: 내부 형식](https://wiki.ultimacodex.com/wiki/Ultima_Underworld_internal_formats)). 256은 수용량일 뿐 실제 배치 수가 아니다. 엔데랄은 지형과 조명 코드를 만질 수 없어서 장식을 두껍게 깔았는데, 로버트 양은 그 결과 먹을 수 없는 버섯, 빵, 접시가 "닮은 것은 같게 움직여야 한다"는 규칙을 깼다고 본다 ([Radiator Blog, 2021](https://www.blog.radiator.debacle.us/2021/05/open-world-rpg-design-notes-from.html)).

## 3. 끝맺음: 보스, 보스 상자, 반대편에서만 열리는 문

스카이림 던전의 끝은 **세 가지가 정해진 순서로** 온다. 보스, 보스 상자, 한쪽으로만 열리는 출구다. 블리크 폴스 배로에서는 용언 벽의 말을 배우는 순간 드라우그 보스가 "관에서 터져 나와 공격"하고, 보스가 퀘스트 물건(용의 돌)을 지닌다. 손잡이 하나가 숨은 통로를 열고, 그 안에 상자, 제단, 출구가 있다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))). 엠버샤드 광산에서는 의자에 앉은 경비가 보물 방 열쇠를 지니고, 그 방은 문에 닿기 전에 판자 틈으로 들여다보인다 ([UESP Embershard Mine](https://en.uesp.net/wiki/Skyrim:Embershard_Mine)). 그레이무어 요새의 보스 상자는 지붕 뚜껑문으로 사다리가 난 위층 방에 있다 ([UESP Fort Greymoor](https://en.uesp.net/wiki/Skyrim:Fort_Greymoor)).

**보스 상자는 데이터 꼬리표다.** 래디언트 퀘스트가 "보스 상자가 있는 던전 아무 곳(140곳 이상)"을 목표로 고른다 ([UESP Radiant](https://en.uesp.net/wiki/Skyrim:Radiant)). 보스는 보스용 레벨 목록에서 뽑으므로 이름 붙은 보스도 종족과 성별이 무작위일 수 있다(가죽 벗기는 크레브). 보스급 팔머는 "언제나 가능한 가장 높은 레벨"이다 (같은 글; [UESP Falmer](https://en.uesp.net/wiki/Skyrim:Falmer)). 블리크 폴스는 레벨 상한이 20이라 마지막 보스의 레벨이 다른 적과 다를 수 있다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))). 보스가 방에 서 있는 것이 아니라 **플레이어가 목표(용언 벽, 보물)에 손대는 순간 깨어난다**는 점은 탐욕에 반응하는 보스라는 재사용할 수 있는 틀이다(추론).

출구는 반대편에서 빗장을 건 "빠른 출구" 문이다. 던전이 다시 채워지면 빗장도 다시 걸린다 ([UESP Respawning](https://en.uesp.net/wiki/Skyrim:Respawning)). 블리크 폴스는 들어온 곳의 반대편 산자락으로, 엠버샤드는 맨 위 턱에서 리버우드 남서쪽 바깥으로, 그레이무어는 물에 잠긴 복도 끝의 하수관으로 나간다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place)); [UESP Embershard Mine](https://en.uesp.net/wiki/Skyrim:Embershard_Mine); [UESP Fort Greymoor](https://en.uesp.net/wiki/Skyrim:Fort_Greymoor)). 이 문이 입구까지 걸어 돌아가는 수고를 없앤다. 버지스는 GDC 2012에서 닿지 못하게 둔 출구에 플레이어가 닿는 "뒷문" 문제를 밝혔다. 던전마다 손으로 고쳐야 해서, 이야기가 어긋나는데도 그대로 열어 뒀다 ([GameBanshee, EDGE 요약](http://www.gamebanshee.com/kuuy)). 대가도 있다. 한 포럼 글은 이것이 "제대로 된 고리가 아니라" 끝마다 "처음으로 내려놓는 긴 국숫발 통로"라고 했고, 다른 글들은 "너무 일직선", "복도 걷기 시뮬레이터", "탐험한다기보다 따라간다"고 했다 ([Doomworld](https://www.doomworld.com/forum/post/1840108) (검색 요약); [RPGHQ](https://rpghq.org/forums/viewtopic.php?p=301974) (검색 요약)). 끝이 모두 같은 모양이라는 불평이다.

중간의 볼거리도 대개 한 번의 대본 사건이다. 떨어지는 거미, 퍼즐 문, 내려오는 도개교 같은 것이다. 베데스다는 던전마다 볼거리 수를 밝히지 않았고, 보스가 반드시 있어야 한다는 말도 없다. 버지스는 카스스파이어를 "바깥에 지은 평범한 던전"이라 불렀다 ([inkl, Maher 2022](https://www.inkl.com/news/how-oblivion-sparked-a-level-design-revolution-that-gave-us-skyrim-s-blackreach) (검색 요약)).

친척 게임의 끝맺음은 **지도자에게 가는 길이 여럿**이라는 점이 다르다. Arx의 고블린 왕은 왕좌의 방에 틀어박혀 있다. 요리사가 사과 파이를 구워 문 앞에 두면 왕이 나와 침실까지 걷고, 플레이어는 따라가서 말을 건다. 파이를 직접 구워 포도주를 넣을 수도 있다 ([UHS hints](https://www.uhs-hints.com/uhsweb/hints/arxfatal/67) (검색 요약); [Arx 공략, 3층](https://gq-game-mods.blogspot.com/2016/03/arx-fatalis-walkthrough-level-3.html)). 옆 트롤 광산의 왕 포그에게는 지키는 앞문 말고도 돌계단을 올라 창살 난 창과 턱으로 가서 웅크려 창살 사이로 들어가는 뒷길이 있다 (같은 공략). 문을 억지로 여는 대신 사회의 일과를 먹여 보스를 끌어내는 방식이다(추론). 블랙리치의 큰 승강기 셋은 아래에서만 열리고, 한 번 열면 빠른 이동 지점이 된다 ([UESP Blackreach](https://en.uesp.net/wiki/Skyrim:Blackreach)). 스카이림의 빠른 출구와 같은 원리를 더 큰 굴에 쓴 것이다. UU1의 입구 문은 안에서 열리지 않는다 ([Ultima Codex: 1층](https://wiki.ultimacodex.com/wiki/Green_Goblin_Hall)). 스미스와 워치는 거꾸로 "지리적으로 둥근 공간"을 만들어 플레이어가 자기가 남긴 흔적을 다시 지나게 하라고 권한다 ([Smith & Worch, GDC 2010](http://www.worch.com/files/gdc/What_Happened_Here_Web_Notes.pdf)).

## 4. 적 배치와 AI 패키지: 아홉 명에게 아홉 가지 일을 준다

작은 스카이림 거점에는 사람형 적이 6~10명쯤 있고, **한 명 한 명이 일을 하나씩 맡는다.** 엠버샤드 광산(작은 철광산, 1구역, 레벨 6~10)의 산적 9명이 본보기다 ([UESP Embershard Mine](https://en.uesp.net/wiki/Skyrim:Embershard_Mine)).

| 몇 명 | 자리 | 하는 일 |
|---|---|---|
| 1 | 바깥 | "물러가라"고 경고한다 |
| 2 | 침낭 있는 야영 자리 | 숨어서 들으면 경비와 함정 이야기를 한다. 그 뒤 하나는 눕고, 하나는 입구를 보는 자리로 간다 |
| 2 | 도개교 근처 | 레버를 당기면 살피러 오고, 둘로 갈라져 뒤진다 |
| 1 | 보물 방 앞 의자 | 앉아서 열쇠를 지닌다 |
| 3 | 큰 방 | 대장간 일꾼, 식당에 앉은 양손 무기 전사, 매달린 나무 발판과 뼈 풍경 달린 서쪽 턱을 도는 궁수 |

방도 생활을 보여 준다. 침낭 셋 놓인 벽감, 대장간, 식당, 식료품실, 감방, 보물 방이 있고, 철광맥이 8개다 (같은 글). 그레이무어 요새(2구역, 최소 레벨 6)는 입구 위 성벽에 둘, 성벽과 안뜰에 셋, 탑에 하나를 둬 **바깥 수비의 절반을 높은 곳에** 올린다. 안에는 허수아비가 선 훈련실을 도는 산적과 해골을 살피는 마법사가 있다. 지붕 뚜껑문과 하수관 같은 출구가 여럿이고, 내전의 한쪽이 차지하므로 비울 수 없다 ([UESP Fort Greymoor](https://en.uesp.net/wiki/Skyrim:Fort_Greymoor)). 블리크 폴스는 바깥 산적 약 6, 안 산적 3, 스키버 3, 거대 거미 1에 벽감과 관에서 일어나는 드라우그를 섞는다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))).

**여러 층짜리 야영지는 카스스파이어가 본보기이자 경고다** ([UESP Karthspire](https://en.uesp.net/wiki/Skyrim:Karthspire)). "여러 층에 퍼진" 포스원 야영지로, 강 위 나무 발판을 나무다리가 잇고, 돌계단이 위층으로 오르며, 강을 내려다보는 보루 둘과 맨 위 대장간 층이 있다. 바깥의 포스원 약 10명은 천막 안 의자, 모퉁이, 모닥불, 계단 머리에 하나씩, 맨 위에 둘(하나는 냉기 마법사), 식탁과 생선 건조대 곁에 둘, 창고 천막 곁에 하나로 퍼진다(계산). 하그레이븐은 울타리 친 제 구석에 연금술 천막과 보스 상자를 두고, 바위 위에 죽은 거인과 의식 재료 그릇을 늘어놓는다. 굴 안에는 모닥불 곁에서 자는 경비, 좁은 다리 둘 사이에 앉은 경비, 지도자 브라이어하트가 있다. UESP는 "**야영지 전체를 깨우지 않고**" 다가가거나 하나씩 떼어 내기가 "극히 어렵다"고 경고한다. 모든 보초가 서로를 볼 수 있으면 잠입은 큰 싸움 한 번으로 무너진다. 층 사이 시선을 끊어야 하나씩 떼어 낼 수 있다(추론).

배치의 뼈대는 **패키지**다. 오블리비언 Construction Set 위키에 따르면 배우의 패키지는 "흘러내리는 목록"이다. 위에서부터 검사해 일정과 조건이 맞는 첫 패키지 하나만 돌고, 일정은 최소 한 시간 단위다 ([CS wiki: Package](https://cs.uesp.net/wiki/Package)). 배회 패키지는 반경 안을 거닐고(권장 반경 100유닛, 약 1.4m 초과), 사교 반경 안의 말 상대를 찾고, 기운 값에 따라 자주 또는 드물게 움직이며, 반경 안에 의자가 있으면 "한동안 앉을 가능성이 크다" ([CS wiki: Wander Package](https://cs.uesp.net/wiki/Wander_Package)). 순찰 튜토리얼은 레벨 배치에 바로 닿는 조언을 준다 ([CS wiki: Basic NPC Patrols Tutorial](https://cs.uesp.net/wiki/Basic_NPC_Patrols_Tutorial)). 두 표지 사이 "핑퐁" 순찰은 "반드시 도착" 이동 패키지와 거리 512유닛(약 7.3m) 미만 조건으로 만든다. 모든 NPC 더미의 맨 밑에 기본 배회를 안전장치로 둔다. 잠과 읽기는 시간 조건을 붙여 순찰 위에 쌓아, NPC가 "다른 일이 없을 때만" 순찰하게 한다. 순찰 길은 함정을 지나지 않게 하고, 길 위의 싸움 균형을 맞춘다. 길은 **플레이어가 핑퐁을 눈치채지 못할 만큼 길게** 잡는다. 순찰자에게 **횃불을 들려** 주변에서 튀어 보이게 하고 움직임에 눈이 가게 한다. 기본 산적에는 "BanditSleep4x4", "BanditGruntWanderExterior" 같은 패키지가 붙고, 다양함은 손으로 만든 NPC가 아니라 레벨 목록 틀에서 나온다 (같은 글). 스카이림의 Sandbox 패키지 값(반경, 가구 사용, 기운)과 CK의 "Encounters" 튜토리얼은 봇 차단으로 읽지 못했다. 패키지 더미의 동작(끝나면 다시 고르기, 멈춘 자리에서 잇기)은 [오픈월드 사회 시스템 역기획](open-world-social-systems.md) 6장에 있다.

난이도는 **조우 구역**이 정한다. 최소 레벨보다 낮은 플레이어에게는 최소값을, 최대 레벨이 상한을 쓰고(0이면 상한 없음), 들어갈 때 레벨을 정해 레벨 목록마다 배우를 뽑는다 ([CK wiki: Encounter Zone](https://ck.uesp.net/wiki/Encounter_Zone) (검색 요약)). 그 레벨은 첫 방문 때 굳어 다시 채워져도 유지된다 ([UESP Respawning](https://en.uesp.net/wiki/Skyrim:Respawning)). 래디언트 목표는 플레이어 레벨을 무시해 최소 레벨이 훨씬 높은 던전으로 보낼 수 있다 ([UESP Radiant](https://en.uesp.net/wiki/Skyrim:Radiant)). 팔머는 레벨에 따라 종류가 갈리지만 높은 레벨에서도 낮은 레벨 팔머를 계속 만난다 ([UESP Falmer](https://en.uesp.net/wiki/Skyrim:Falmer)). 오블리비언의 일반 고블린 목록에서 궁수는 낮은 레벨에서 "3명 중 1명", 워로드 목록에서 "4명 중 1명"이고, 표준 고블린 목록은 228곳, 보스 목록은 8곳에서 쓰인다 ([UESP Oblivion:Goblins](https://en.uesp.net/wiki/Oblivion:Goblins)).

**목표를 쫓는 자유로운 AI는 손으로 지은 내용을 깬다.** 네스미스가 전하는 토드 하워드의 냅킨 그림은 이렇다. 모로윈드의 세계는 저희끼리 상호작용하지 않았고, 오블리비언의 NPC는 "조금" 상호작용했으며, 스카이림은 "세계가 플레이어를 가리키게" 하려 했다 ([PC Gamer, 2025](https://www.pcgamer.com/games/the-elder-scrolls/skyrims-version-of-radiant-ai-was-developed-from-a-drawing-todd-howard-made-on-a-napkin/)). 오블리비언의 목표 지향 AI는 너무 집요해 "퀘스트를 망쳐" 줄여야 했다. 시험에서는 스쿠마에 중독된 NPC들이 상인을 죽이고 물건을 털었다 ([GamesBeat, 2010](https://gamesbeat.com/dimming-the-radiant-ai-in-oblivion/)). 같은 글의 필자는 200시간 넘게 오블리비언을 하며 기억할 만한 창발 사건을 하나밖에 보지 못했다고 썼다 (같은 글).

친척 게임은 같은 문제를 다른 손잡이로 푼다. Arx의 콜랑토니오는 세계가 플레이어 없이도 돌아가야 탐험이 진짜로 느껴진다며, 사람들이 일정대로 제 일을 하고 던진 돌의 소리가 사람을 끌어온다고 했다 ([Bethesda.net, 2020](https://bethesda.net/en-NZ/news/arx-fatalis-birth-of-a-dynasty)). 킹덤 컴은 마을 단위로 배치한다. 라타이 경비는 약 60명(일반 경비 45명 이상, 스칼리츠 경비 약 10명, 이름 있는 경비)이고, 교대를 엇갈려 늘 몇 명은 돌아다니게 한다 ([KCD wiki: City guard of Rattay](https://kingdomcomedeliverance.wiki.gg/wiki/City_guard_of_Rattay)). 대부분의 주민에게 일정이 있어서, 일정을 바꾸는 모드는 손으로 고칠 수 없을 만큼 많아 스크립트로 바꿨다 ([Nexus Mods](https://nexusmods.com/kingdomcomedeliverance/mods/726) (검색 요약)). KCD2는 NPC를 거의 네 배인 약 2,400명으로 늘리고 그 절반쯤을 도시 하나에 모았으며, 프레임과 메모리를 지키려고 AI 시뮬레이션에 새 상세 단계를 넣었다 ([GDC Vault 2026, Smrcek](https://gdcvault.com/play/1035718/Supporting-Thousands-of-NPCs-in)). 드문 공간 기능도 비싸다. KCD는 말을 가진 NPC 둘을 위해 복잡한 길 찾기를 따로 넣어야 했다 ([GamesRadar](https://gamesradar.com/games/rpg/kingdom-come-deliverance-had-to-add-complex-pathfinding-for-just-2-npcs-that-owned-horses-if-you-want-to-do-this-feature-you-have-to-support-it) (제목)). 야영지는 일과를 읽고 이용하는 곳이다. 베인 독약은 산적 야영지용으로 음식과 포도주에 넣으면 체력 110을 서서히 빼고, 독으로 죽은 것은 플레이어 탓이 되지 않는다 ([KCD wiki: Bane potion](https://kingdomcomedeliverance.wiki.gg/wiki/Bane_potion)). 밤에 솥에 몰래 독을 타는 것은 조용하지만, 횃불로 불화살을 붙이면 곁의 적이 곧바로 깬다 ([KCD wiki: Nest of Vipers](https://kingdomcomedeliverance.wiki.gg/wiki/Nest_of_Vipers) (검색 요약)).

적의 구성이 단조로우면 장소가 아무리 빽빽해도 지친다. 로버트 양의 어림으로 엔데랄의 적은 약 50%가 해골이나 좀비, 30%가 산적, 10%가 늑대, 5%가 트롤이다. 시작 지역이 바닐라 스카이림보다 2~3배 빽빽하고, 좁은 길이 싸움을 몰아 마을 사이를 걷다가 늑대 무리 여섯과 싸울 수 있으며, 바위 잡동사니와 높이 차 때문에 NPC가 끼인다 ([Radiator Blog](https://www.blog.radiator.debacle.us/2021/05/open-world-rpg-design-notes-from.html)). 아바우드의 적 야영지는 "사나운 전투로 커지지만" 생물 종류가 적어 싸움이 되풀이된다는 평을 들었다 ([Game Informer](https://www.gameinformer.com/review/avowed/high-fun-per-square-foot)). 한 디자이너는 탐험용으로 지은 여러 층짜리 숲속 빈터가 전투를 넣자 싸우기 어려워졌다고 털어놨다 ([PC Gamer](https://pcgamer.com/games/rpg/obsidians-designers-discuss-how-they-decide-the-size-of-avoweds-environments-we-dont-want-to-have-those-empty-meaningless-spaces-just-to-have-them) (검색 요약)).

## 5. 탐지: 거리 제곱으로 36m에서 0이 되고, 막힌 소리는 30%만 남는다

스카이림의 탐지는 공개된 식이다 ([UESP Sneak](https://en.uesp.net/wiki/Skyrim:Sneak)). 값이 높을수록 잘 들킨다.

> 탐지값 = fSneakBaseValue(−15) + 소리 × 감쇠 + 시각 × 감쇠 + 관찰자 기술 × 감쇠 + (관찰자 기술 − 숨는 사람 기술)
>
> 감쇠 = (1 − 거리 ÷ 2,500)², fSneakMaxDistance 2,500유닛(약 36m), 지수 2
>
> 소리 = (움직임 + 행동) × (시선이 닿으면 1, 막히면 **0.3**)
>
> 움직임 = (12 + 갑옷 무게 ÷ 2) × (달리면 **2**) × 소음 줄임. 서 있으면 0. 행동 = 행동 소리 × 2

주문, 외침, 단검이 아닌 무기 휘두르기가 행동 소리를 내고, 무기를 뽑는 것은 소리가 없다. 시각은 시야 원뿔 안에서 재며, NPC 머리에 씌운 양동이 같은 물건이 시야를 막는다. 밝을수록 잘 보이고, 준비한 주문의 빛도 눈에 띄며, 투명화는 눈은 속여도 귀는 못 속인다. 한 번 경계한 적은 다시 알아채기 쉽다 (같은 글). 중요한 점은 **잠입 기술이 내 소리나 모습을 줄이지 않고 관찰자 쪽 기술 항만 깎는다**는 것이다 (같은 글).

거리 항은 9m(625유닛)에서 56%, 18m에서 25%, 27m에서 6%, 36m에서 0이다(계산). **위험은 마지막 10m에서 가파르게 오른다.** 자는 놈이나 일하는 놈의 9m 안을 지나야 하는 방에 긴장이 살고, 폭이 30m를 넘는 방은 거의 공짜로 건넌다(추론). 시선이 막히면 소리가 0.3배가 되므로 문과 모퉁이가 소리 칸막이 구실을 한다(추론).

상태는 눈 아이콘 네 단계로 읽힌다. 감긴 선은 숨음, 조금 뜬 눈은 "가까이 있을지 모른다고 생각함", 반쯤 뜬 눈은 "적극적으로 찾는 중", 다 뜬 눈은 위치를 앎이다. 바뀔 때 "DETECTED"와 "HIDDEN"이 번쩍인다. 동료는 따로 재며 "대체로 플레이어보다 잘 들키고", 들키면 돌격한다. 개는 짖고, 동료는 밤에 횃불을 켠다 ([UESP Sneak](https://en.uesp.net/wiki/Skyrim:Sneak)). 레벨 쪽 도구도 있다. UESP는 "꽤 밝은" 엠버샤드에서 벽걸이 횃불을 빼 "어둡게 해 잠입을 도우라"고 권한다 ([UESP Embershard Mine](https://en.uesp.net/wiki/Skyrim:Embershard_Mine)). 팔머는 "눈이 멀어 소리로 사냥"하며 실명 80과 은신 강화 30을 지니고, "흔히 벌집 함정에서 튀어나와 매복"한다 ([UESP Falmer](https://en.uesp.net/wiki/Skyrim:Falmer)). 듣는 적은 "곁에서는 천천히 걸어라"로 곧바로 읽힌다(추론).

| 잠입 수치 (스카이림) | 값 |
|---|---|
| 기습 배수 | 맨손 ×2, 활 ×2(Deadly Aim ×3), 양손 ×2, 한손 ×3(Backstab ×6), 단검 ×3(×6, Assassin's Blade ×15) |
| Stealth 특기 | 들키기 20/25/30/35/40% 어려워짐 |
| Muffled Movement | 갑옷 소리 절반 |
| Light Foot(잠입 40) | 압력판을 밟아도 안 터짐 |
| Silence(잠입 70) | 걷기와 달리기가 탐지에 영향 없음 |
| Shadow Warrior(잠입 100) | 웅크리면 "잠깐 전투가 멈춤" |
| 특기 나무 | 9개, 13점 |

출처: [UESP Sneak](https://en.uesp.net/wiki/Skyrim:Sneak)

오블리비언의 식은 비교할 가치가 있다 ([CS wiki: Detection](https://cs.uesp.net/wiki/Detection); [CS wiki: 탐지 설정값](https://cs.uesp.net/wiki/Category:Detection)). 탐지 수준 = 기본값(−25) + 소리(헤엄 중 제외) + 자는 관찰자 보정(−10) + 시각(깨어 있고 시선이 닿을 때만) + 기술이다. 시각 = fSneakLightMult(1.4) × 거리 × 빛 × 카멜레온 × 실명이고, 빛 항은 대상이 받는 빛 0~100에 보정값을 더한다. 거리는 **선형**(1 − 거리 ÷ 최대)이고 최대 거리는 실내 1,500유닛(약 21m), 실외는 그 2배(약 43m)다(계산). 달리기 배수는 1.3, 전투 중인 대상은 +25, 막힌 소리 배수는 1.0이다. 스카이림은 이것을 0.3으로 낮췄다. 문턱에는 **이력 현상**이 있다. 모르던 배우는 −20을 넘으면 알아채고 경고 대사를 하지만, 전투 중인 배우는 −50 밑으로 내려가야 놓친다. 위키는 이 낮은 문턱 때문에 한 번 들키면 다시 숨기가 "매우 어려울 수 있다"고 적는다. 비용도 적혀 있다. 처리 단계가 높은 배우는 **0.3초마다** 범위 안 모두에게 탐지를 돌리므로 검사 수가 무리의 제곱으로 는다. 배우 10에 플레이어 하나면 한 바퀴 약 100번(초당 약 300번), 배우 30이면 약 900번(초당 약 2,700번)이다 (같은 글).

스카이림 쪽 빛 설정값(fSneakLightMult 기본값과 빛 척도), 실명 80이 식에 들어가는 방식, 던전 조명 규칙(CK의 Lighting 튜토리얼), 탐지 조정에 대한 베데스다 디자이너의 말은 찾지 못했다.

친척 게임에서 빛과 소리는 레벨 도구다. UU의 자동 지도는 **최소 밝기 위에서 본 곳만** 그리고, 들고 다니는 광원은 종류마다 시야를 다르게 넓히며, 자기 전에 끄지 않으면 다 탄다 ([Wikipedia: UU1](https://en.wikipedia.org/wiki/Ultima_Underworld:_The_Stygian_Abyss)). Arx에서는 던진 돌의 소리가 사람을 끌어오고 ([Bethesda.net, 2020](https://bethesda.net/en-NZ/news/arx-fatalis-birth-of-a-dynasty)), 고블린 도시의 보물 방을 지키는 보초는 문틈으로 지켜볼 수 있어 그가 어디 있는지로 상자를 열어도 되는 때를 안다. 엿보기 전에 주문으로 횃불을 끌 수 있고, 그냥 걸어 들어가는 것은 괜찮지만 **집어 가는 것을 들키면** 경비가 적이 된다 ([Arx 공략, 3층](https://gq-game-mods.blogspot.com/2016/03/arx-fatalis-walkthrough-level-3.html)). 다크 메시아에서 은신 기습은 한 번에 죽이지만, 콜랑토니오는 플레이어 대부분이 칼이나 마법부터 집어서 시프식 잠입 중심을 버렸다고 했다 ([GameBanshee, CVG 인터뷰](http://www.gamebanshee.com/qdu3)). 킹덤 컴의 옷이 정하는 보이기, 소리, 알아보기 세 값은 [오픈월드 사회 시스템 역기획](open-world-social-systems.md) 1장에 있다. 같은 장이 지각을 "문과 게이지"로 정리했고, 기획 19 §5.2가 그 틀을 받아들였다.

## 6. 함정: 압력판은 복도 한가운데, 맞는 레버는 모퉁이 너머

스카이림의 함정은 **작고 읽히는 어휘**다. 방아쇠 하나에 효과 하나를 잇고, 둘 다 눈과 귀에 신호를 준다 ([UESP Traps](https://en.uesp.net/wiki/Skyrim:Traps)). 압력판은 "대개 복도 한가운데" 있어서 벽에 붙거나 뛰어넘어 피한다. 무게가 빠지면 다시 서고, 판 위에 남은 시체는 함정을 한 번 터뜨린 뒤 막아 버리며, 화살로도 터진다. 인계철선은 한 번 쓰는 함정(떨어지는 바위, 흔들리는 철퇴, 파성추)을 터뜨리고 끊거나 쏠 수 있다. 상자와 문의 장력선은 열 때 터지고 자물쇠 따개로 풀 수 있다. 보물 밑의 무게판은 물건을 집으면 터지며 끌 수 없지만 다른 물건과 바꿔치기는 된다. 레버, 사슬, 단추에는 함정이 있다. "**닫힌 문에서 가장 가까운 레버가 문을 열지 않고 함정을 터뜨릴 수 있다.** 맞는 레버는 대개 방의 다른 곳이나 모퉁이 너머에 있다." 동료에게 스위치를 당기라고 시킬 수도 있다 (같은 글).

효과와 신호도 정해져 있다. 칼날 진자는 그 너머의 당김줄을 당길 때까지 돌고, 가시벽은 "철컹" 소리가 나는 경첩 창살이며, 다트 함정은 대롱이 보인다. 떨어지는 바위는 머리 위 나무틀에 있다가 떨어진 뒤 길을 막는다. 기름 웅덩이 위에는 등불이 매달려 있어 쏘아 떨어뜨리면 불이 붙는다. 광산(글룸바운드, 나이프포인트 등)의 **가연성 가스**는 불꽃에 터지고 "근처의 적도 깨운다". 광산의 **썩은 판자**는 금이 보이고 밟으면 꺼진다. 함정 문은 아래층으로 떨어뜨려 "던전을 거쳐 돌아오는 길을 찾게" 한다. 곰 덫은 다시 놓아 쫓는 적을 늦출 수 있다. 산적이 사는 광산과 포스원 야영지의 **뼈 풍경**은 아무도 다치게 하지 않지만, 건드리면 "적 NPC가 듣는 소리"를 내고 짤랑거림이 "자는 NPC나 언데드를 깨울 수 있으며", 끌 수 없다 (같은 글).

| 함정 | 레벨대별 피해 | 기타 |
|---|---|---|
| 파성추 | 50(1~10), 75, 100, 125, 150, 175(31+) | |
| 가시벽 | 75(1~10) … 200(31+) | 질병 1% |
| 칼날 진자 | 30(1~10) … 80(31+) | 질병 2.5% |
| 곰 덫 | 20(1~6) … 45(23+) | 질병 2.5% |
| 발톱 | 80(1~15) … 225(36+) | |
| 다트 | 한 발 1~3(일반), 2~5(드워프) | |
| 떨어지는 바위 | 작은 것 10~25, 큰 것 20~50 | |

출처: [UESP Traps](https://en.uesp.net/wiki/Skyrim:Traps)

퍼즐은 답을 같은 방에 둔다. 기둥은 같은 방의 석상과 맞추고, 발톱 문의 조합은 발톱에 새겨져 있다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))). 레버 순서 퍼즐은 틀리면 다트를 쏜다 ([UESP Traps](https://en.uesp.net/wiki/Skyrim:Traps)). 함정 빈도에 대한 베데스다의 말은 없지만, 튜토리얼 던전은 함정 종류마다 NPC를 먼저 다치게 한다(1장). 평은 갈린다. GamesBeat는 함정과 압력판과 숨은 통로가 천천히 걷는 플레이어에게 보상한다고 했고 ([GamesBeat, 2011](https://gamesbeat.com/olde-skyrim/)), 다른 이들은 모든 던전이 "같은 퍼즐, 같은 함정"이라고 했다 ([TheGamer](https://www.thegamer.com/skyrim-dungeons-need-variety/) (검색 요약)). 함정은 적에게도 쓸 수 있고 먼저 밟은 사람이 터뜨리므로, 협동에서는 남 탓이 생기는 웃음거리가 된다(추론).

**다크 메시아는 방 전체를 함정으로 만들었다.** 적은 정면으로 잡기 어렵고, 발차기가 적을 밀어내며, 가시 틀과 불과 구덩이가 대부분의 싸움에 있어 무기보다 빨리 끝낸다 ([Wikipedia: Dark Messiah](https://en.wikipedia.org/wiki/Dark_Messiah_of_Might_and_Magic)). 톰 크로스의 분석으로는 적을 벼랑이나 불로 차 넣는 것이 가장 잘 먹히고, 냉기 주문으로 턱과 가시 곁의 바닥을 얼려 차인 적이 미끄러져 들어가게 하며, 밧줄 화살이 방과 골짜기를 오르고 싸우고 물러나는 곳으로 바꾼다. 오우거와 용은 플레이어를 몇 초 만에 죽이며, 실제로는 함정으로만 쓰러뜨린다 ([Game Developer, Tom Cross 2010](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 다락 바닥은 무게에 부서져 던진 상자 하나로 경비 셋을 아래층에 떨어뜨렸고, 밧줄을 끊으면 샹들리에가 크게 흔들리며 떨어진다. 적의 체력은 플레이어와 비슷하고 혼자 오는 일이 드물다 ([GameBanshee, Eurogamer 회고 요약](http://www.gamebanshee.com/9xr3)). 대가는 되풀이다. PC Gamer 필자들은 가시 덮인 면이 거의 모든 방에 있고 그 튜토리얼 안내가 몇 임무 뒤에도 뜬다고 적었다 ([PC Gamer](https://pcgamer.com/dark-messiah-of-might-and-magic-is-still-a-brilliant-murder-sim) (검색 요약)). 크로스는 모든 직업이 발차기에 기대어 직업 선택이 생각보다 덜 중요하다고 봤다 ([Game Developer, 2010](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 동사 하나가 모든 것을 풀면 역할이 흐려진다(추론).

UU2는 내리닫이 철창과 압력판 같은 입체 퍼즐을 늘렸고, 오르기는 많은 퍼즐을 깰 것이라 넣지 않았다 ([Game Bytes, 1992](https://www.ultimacodex.com/archive/ftp/text/intrview/lglass.txt)). Arx의 드워프 광산 용암 뛰기는 제대로 만들지 못해 플레이어들의 욕을 먹었다 ([RPG Codex](https://rpgcodex.net/article.php?id=1081) (검색 요약)). 엔데랄은 본편에서 환경 퍼즐로 비밀 통로를 연다 ([GameStar](https://www.gamestar.de/artikel/enderal,3275552,seite2.html) (검색 요약)).

## 7. 길 찾기와 랜드마크: 외길과 빛으로 버티다가, 지도 없는 큰 굴에서 길을 잃었다

스카이림 던전은 강한 내부 랜드마크보다 **외길, 빛, 한쪽 출구**로 길을 잃지 않게 한다. 블리크 폴스는 박자마다 "폭포가 있는 크고 밝은 동굴", "하늘로 열린" 동굴, 마지막 "크고 밝은 동굴"을 둔다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))). 폴아웃 4의 공업 키트는 "길 찾기를 돕도록" 복도를 콘크리트 덩어리 둘레로 감는다 ([DTF](https://dtf.ru/gamedev/3788796-modulnyi-dizain-fallout-4)). 던전 안 길 찾기에 대한 베데스다의 발표나 시선, 랜드마크 간격 수치는 찾지 못했다.

**블랙리치는 이 방식이 끝나는 곳을 보여 준다.** 게임이 "바깥"으로 치는 자연광의 큰 굴이고, 팔머가 차지한 드워프 도시가 있다. 들어가는 길은 알프탄드, 므진찰레프트, 랄드바르 세 드워프 유적을 끝까지 지나는 것뿐이고, 이 입구들은 아래에서 열리지 않는다. 지상 관문으로 가는 "큰 승강기" 셋은 블랙리치 쪽에서만 열리며, 열면 빠른 이동 지점이 된다. 므자크의 탑이 넷째 출구다 ([UESP Blackreach](https://en.uesp.net/wiki/Skyrim:Blackreach)). 구역도 나뉜다. 북동쪽은 알프탄드에서 내려오는 도착점과 연구소와 승강기, 서쪽은 팔머가 사는 폐허 도시, 북쪽 벽은 므진찰레프트 관문과 서리거미 탑, 남쪽은 "멀리 아래 호수로 쏟아지는 폭포"가 지배하고 남서쪽 첨탑 위에 므자크의 탑이 선다. 도시 위에 걸린 "큰 주황색 구체"를 외침으로 치면 용이 한 번 내려온다. 정동석 광맥이 36개(굴에 34, 지하 묘지에 2), 크림슨 니른루트는 여기에만 난다. 최소 레벨은 18, 하위 장소는 10일마다 다시 채워지고, 안에서는 빠른 이동이 안 된다 (같은 글). 베데스다는 이런 큰 굴을 문 없이 이어진 하나의 월드스페이스로 짓고, 건물은 따로 문으로 들어가는 실내 칸으로 둔다. 같은 방식으로 지은 곳이 하늘이 열린 동굴, 큰 볼거리 유적, 포스원 야영지(카스스파이어 포함)까지 약 20곳이다 ([UESP Skyrim:Worldspaces](https://en.uesp.net/wiki/Skyrim:Worldspaces); [UESP 지도 설계 목록](https://en.uesp.net/wiki/UESPWiki:Skyrim_Map_Design)).

블랙리치는 일정에 없었다. 퍼키파일은 "전혀 일정에 없던" 곳이라 했고 ([80.lv](https://80.lv/articles/ex-skyrim-dev-said-creative-freedom-shaped-beloved-moments-of-the-game)), 버지스는 "있어서는 안 되던" 곳이 마케팅에 한 번도 나오지 않아 플레이어를 놀라게 했고 게임에서 가장 널리 칭찬받는 장소가 됐다고 했다 ([inkl, Maher 2022](https://www.inkl.com/news/how-oblivion-sparked-a-level-design-revolution-that-gave-us-skyrim-s-blackreach) (검색 요약)). 누가 지었는지는 매체마다 다르게 전한다 ([GamesRadar](https://www.gamesradar.com/games/the-elder-scrolls/former-skyrim-dev-says-a-lot-of-the-great-stuff-in-the-rpg-came-from-the-devs-having-quite-a-bit-of-freedom-to-create-what-they-wanted-even-if-it-wasnt-on-schedule) (검색 요약)). 피트 하인스는 "놀랍다"고 했지만 같은 PC Gamer 기사의 필자는 지도를 넓혀 굴 전체를 볼 수 없고, "**드워프 탑과 빛나는 거대 버섯이 모두 옆의 것과 똑같이 생겼다**"고 썼다. "옳은 길도 틀린 길도 없다. '어느 길'만 있다." 한 시간 뒤 그는 "아까 왔던 데다. 여기 싫다"고 말하고 있었다. 하인스도 첫 플레이에서는 여기에 닿지 못했다 ([PC Gamer, Morton 2020](https://www.pcgamer.com/skyrims-blackreach-broke-my-spirit-and-now-the-elder-scrolls-online-is-going-there-too/)). UESP도 게임 지도가 "굴의 일부만 보여 준다"고 적는다 ([UESP Blackreach](https://en.uesp.net/wiki/Skyrim:Blackreach)). 칭찬받는 것은 비좁은 드워프 유적이 갑자기 도시와 호수와 빛나는 구체가 있는 거대한 굴로 열리는 드러남이고, 약점은 닮은 랜드마크에 전체 지도가 없다는 것이다. 굴 대부분에서 보이는 강한 랜드마크는 도시 위의 구체 하나뿐이다(추론).

친척 게임에도 **처음부터 지도가 없는 게임은 없다.** UU와 Arx는 자동 지도를, 킹덤 컴과 아바우드는 지도를 준다. UU2의 에테르 공허만 지도가 없다 ([Wikipedia: UU2](https://en.wikipedia.org/wiki/Ultima_Underworld_II:_Labyrinth_of_Worlds)). UU1의 지도는 빛에 묶인다. 충분히 밝을 때 본 곳만 그려지고, 플레이어가 메모를 적을 수 있다 ([Wikipedia: UU1](https://en.wikipedia.org/wiki/Ultima_Underworld:_The_Stygian_Abyss)). 문과 자동 지도는 계획에 없었고, 개발 중에 팀원의 제안으로 들어갔다 ([Game Bytes, 1992](https://www.ultimacodex.com/archive/ftp/text/intrview/lglass.txt)).

킹덤 컴은 **표식 없는 길 찾기를 어려움 모드로 둔다.** KCD1의 하드코어 모드(패치 1.6, 2018)는 지도에서 내 위치를, 나침반에서 방위를 지워 랜드마크와 해로 길을 찾게 했다. 퀘스트 표식은 지도에 남고 가까이 가야 나침반에 뜬다 ([GOG 패치 1.6 노트](https://gog.com/forum/kingdom_come_deliverance/release_notes_for_patch_16) (검색 요약)). KCD2 하드코어는 내 위치, 나침반 방위, 빠른 이동을 모두 지운다. 대신 NPC에게 여기가 어딘지 물을 수 있고, 도와줄지는 평판과 생김새가 정하며, 받은 표식은 지도를 연 동안만 보인다. "Shy" 특기는 이 도움을 아예 없애고, "Sleepwalker" 특기는 엉뚱한 곳에서 깨게 한다 ([Deep Silver: This is Hardcore](https://www.deepsilver.com/games/kingdom-come-deliverance-ii/news/this-is-hardcore-adventuring-inside-a-brutal-new-bohemia)). 디자이너 카렐 콜만은 빠른 이동도 나침반도 없으면 목표로 곧장 걸을 수 없고, 지도를 펴고 풍경 속 랜드마크를 찾아야 한다고 설명했다 (같은 글).

**도시가 읽히는 방식은 쿠텐베르크가 보여 준다.** 실제 쿠트나 호라의 길을 따라 골목 미로 대신 넓은 대로와 블록을 깔고, 구역을 시장(석탄 시장, 소고기 시장, 과일 시장)으로, 거리를 직업(정육, 구두, 재단)으로 묶었다. 왕립 조폐소인 이탈리아 궁정이 하나뿐인 중심이고, 교회는 어느 도시에나 있으며, 납골당은 성 밖에 있다. 은광 도시로 시작했기에 플레이어가 도시를 가로지르고 몰래 다닐 수 있는 지하 통로와 갱도가 있다 ([Deep Silver: Kuttenberg](https://www.deepsilver.com/games/kingdom-come-deliverance-ii/news/kuttenberg-a-medieval-metropolis)). 쓰임으로 공간에 이름을 붙이고 구역마다 하나뿐인 랜드마크를 두는 것이 읽히는 까닭이다(추론). 쿠텐베르크는 KCD1의 라타이보다 약 10배 크다 (같은 글).

**신호는 어디서나 같은 뜻이어야 한다.** 로버트 양은 엔데랄의 열리지 않는 문이 스카이림에서는 대개 중요한 곳을 뜻했지만 엔데랄에서는 자주 아무 데로도 이어지지 않는다고 지적했다. 그의 원칙은 닮은 것은 같게 움직이고, 잡동사니와 높이 차를 줄여 AI 길 찾기를 믿을 수 있게 하고, 숨 돌리고 즉흥할 빈 땅을 남기고, 둠과 퀘이크의 맵처럼 지형을 NPC를 위해 먼저 짓는 것이다. 그는 산을 올라 몰래 들어갈 수 있는 바닐라 스카이림의 조용하고 트인 가운데 땅을 칭찬한다 ([Radiator Blog](https://www.blog.radiator.debacle.us/2021/05/open-world-rpg-design-notes-from.html)). 아바우드의 한 디자이너는 지붕과 턱으로 가는 길을 막지 않고 보상하기로 했고, **막다른 길이 많으면 플레이어는 "이 게임은 줄 것이 별로 없다"고 배운다**고 말했다 ([PC Gamer](https://www.pcgamer.com/games/rpg/obsidian-snuck-goodies-and-secrets-around-every-corner-to-make-exploring-avowed-feel-worthwhile-if-you-have-a-lot-of-dead-ends-that-lead-nowhere-you-learn-the-lesson-as-a-player-this-game-doesnt-have-much-to-offer-me) (검색 요약)). 아우터 월드 2의 GDC 2026 발표는 관심 지점 설계를 세계관, 진행, 공간 설계, **길 찾기** 넷으로 나눈다 ([GDC Vault 2026](https://gdcvault.com/play/1035724/Designing-POIs-%28Points-of-Interest)). 굴 속에서 소리를 길잡이로 쓰는 연구는 이 자료 묶음에 없다.

## 8. 환경 스토리텔링: 시체 하나가 레벨 몬스터를 설명하고, 일기가 자물쇠를 연다

베데스다 던전은 **놓아둔 시체와 소품, 그리고 퍼즐 단서를 겸하는 일기**로 이야기한다. 블리크 폴스의 토마스는 밧줄 아래 턱에 누워 있다. 내려가다 죽은 것이 분명하다. 밧줄과 시체는 플레이어 레벨이 18 이상일 때만 나타나는데, 그 동굴의 서리 트롤과 "관계가 있기" 때문이다. 시체가 레벨에 따라 나오는 괴물을 설명하는 셈이다. 아벨의 일기는 발톱 문의 단서다 ([UESP Bleak Falls Barrow](https://en.uesp.net/wiki/Skyrim:Bleak_Falls_Barrow_(place))). 엠버샤드에서는 숨어서 들은 산적들의 말이 함정과 경비를 알려 주고, 무너진 옆 굴에 해진 일기가 있다 ([UESP Embershard Mine](https://en.uesp.net/wiki/Skyrim:Embershard_Mine)). 그레이무어에는 경비처럼 입힌 허수아비, 불탄 시체가 든 우리, 해골을 살피는 마법사가 있다 ([UESP Fort Greymoor](https://en.uesp.net/wiki/Skyrim:Fort_Greymoor)). GamesBeat는 아끼던 물건을 꼭 쥔 시체가 흐름을 끊지 않고 이야기를 한다고 칭찬했다 ([GamesBeat, 2011](https://gamesbeat.com/olde-skyrim/)).

이 기술의 정의는 스미스와 워치의 GDC 2010 발표 "여기서 무슨 일이 있었나?"가 했다. 폴아웃 3의 장면들이 예다. 환경 스토리텔링은 "플레이어 공간을 환경 속성으로 꾸며 의미 있는 전체로 읽히게 하고, 게임의 이야기를 진전시키는 것"이다. 플레이어가 떨어진 요소들을 스스로 잇게 하고, 지각과 능동적 문제 풀이를 엮어 몰입을 만들며, 해석을 부르고, 핏자국이나 전기 울타리 위의 시체처럼 위험을 미리 알린다 ([Smith & Worch, GDC 2010](http://www.worch.com/files/gdc/What_Happened_Here_Web_Notes.pdf)). 기법도 적었다. 사건의 사슬을 알아볼 수 있게 세우고(그들은 장면을 퍼즐 구조처럼 도표로 그렸다), 어긋나게 놓은 소품 하나로 장면을 바꾸고, 게임의 전제를 되울린다. 예와 경계선도 분명하다. 아이 노예상의 소굴(술상, 술, 기둥의 족쇄, 곰 인형)은 "일이 플레이어의 머릿속에서 일어나게" 한다. 침대에서 껴안은 해골 둘은 받아들일 만하지만 시뮬레이션의 한계를 보여 준다. 오토바이가 있는 하수구 경사로는 플레이어가 탈 수 없으니 아슬아슬하다. 피할 것은 "문에 깔려 죽은 NPC"다. 플레이어가 똑같이 해 보고 싶어진다 (같은 글).

같은 발표는 **체계가 남기는 이야기**도 다룬다. 데칼과 부서지는 물건은 "그때그때 쓰이는 역사"이고, 남는 시체와 잔해에 대해 콜랑토니오는 "돌아와서 내가 어질러 놓은 것을 보는 게 기억에 남는다"고 했다. 그래서 플레이어가 제 흔적을 다시 지나도록 "지리적으로 둥근 1인용 공간을 만들라"고 권한다 (같은 글). 협동에서는 이쪽이 더 중요하다. 판 내내 남는 시체, 부서진 소품, 흘린 전리품이 친구들이 나중에 다시 말할 이야기가 된다(추론).

반면교사도 있다. 스타필드의 버려진 냉동 연구소는 어디에 생기든 같은 내부, 같은 쪽지(입구의 잡지, 통제실과 시체의 "Marzanna Project Data", 단말기), 같은 과학 전리품 상자와 그것을 지키는 로봇을 둔다. 바뀌는 것은 사는 세력뿐이다 ([Starfield Wiki](https://starfieldwiki.net/wiki/Starfield:Abandoned_Cryo_Lab)). 손으로 쓴 층이 똑같으면 같은 던전임이 곧바로 들킨다(10장). 엔데랄의 가짜 잡동사니는 쓸 수 있어 보이는데 쓸 수 없어서, 이야기를 하기 전에 신호를 깨뜨렸다 ([Radiator Blog](https://www.blog.radiator.debacle.us/2021/05/open-world-rpg-design-notes-from.html)). UU1 1층의 작은 방에는 먹이를 지키는 큰 쥐가 있는데, 누가 그 먹이를 가져가지 않으면 얌전하다 ([Ultima Codex: 1층](https://wiki.ultimacodex.com/wiki/Green_Goblin_Hall)). 생물 하나, 그것이 가진 물건 하나, 방아쇠 하나로 된 가장 작은 읽히는 이야기다(추론).

## 9. 크리처 사회: 자리, 일, 원하는 것, 그리고 규칙 하나

### 오블리비언의 고블린 부족: 주술사가 죽으면 부족이 전쟁을 그만둔다

베데스다에서 가장 완성된 던전 사회는 오블리비언의 고블린 부족이다. UESP는 고블린을 "게임에서 가장 정교한 생물"이라 부른다 ([UESP Oblivion:Goblins](https://en.uesp.net/wiki/Oblivion:Goblins)). 고블린의 약 절반이 여덟 부족에 속하고, 그중 일곱은 저마다 "본거지 굴, 주술사, 전쟁 두목, 부족 토템 지팡이"와 팔 문양을 가진다. 부족끼리는 서로 미워하지만 부족 없는 고블린은 봐준다. **주술사는 토템을 지키며 굴을 거의 떠나지 않고 다시 나지 않는다.** 주술사가 죽으면 부족은 "더는 토템을 두고 전쟁하지 않고" 바깥사람에게 "얌전해져" 제 몸만 지킨다. 전쟁 두목은 군사 지도자이고 다시 난다. 토템은 "굴의 가장 깊은 곳"에, 빼앗아 온 남의 토템은 "굴의 3분의 2쯤 들어간 곳"에 둔다. 입구는 흔히 사람 해골을 꽂은 말뚝으로 지키고 꾸민다. 감방에 포로가 있고, 방마다 쓰임이 있다. 식당, 종교 중심, 창고, 모이는 곳, 왕좌의 방, 무기고, 부엌이다. 약탈이 주된 벌이이고, 쥐를 가축으로 친다 (같은 글).

| 부족 (굴) | 전체 | 고블린 | 척후(궁수) | 광전사 | 주술사 | 전쟁 두목 | 그 밖 |
|---|---|---|---|---|---|---|---|
| 샤프 투스 (버려진 광산) | 26 | 8 | 11 | 4 | 1 | 1 | 요리사 1 |
| 화이트 스킨 | 22 + 고블린 짐 | 13 | 4 | 4 | — | 1 | |
| 스리 페더 (약탈당한 광산) | 20 + 바깥 순찰 2 | 8 | 7 | 3 | 1 | 1 | |
| 블러디 핸드 (크랙트 우드 굴) | 17 | 6 | 3 + 크롭스퍼드 근처 순찰 3 | 1 | 1 | 1 | 요리사 1, 쥐 치는 놈 1 |
| 록 바이터 (팀버스카 골) | 12 | 4 | 4 | 2 | 1 | 1 | |
| 스컬 브레이커 (웬더벡 굴) | 11 | 5 | 3 | 1 | 1 | 1 | |
| 더스트 이터 (메마른 광산) | 9 | 2 | 4 | 1 | 1 | 1 | |

출처: [UESP Oblivion:Goblins](https://en.uesp.net/wiki/Oblivion:Goblins). 레벨은 플레이어 기준 고블린 −1, 척후 0, 광전사 +1, 전쟁 두목 +2, 요리사와 쥐 치는 놈 −3이다 ([UESP Goblin Trouble](https://en.uesp.net/wiki/Oblivion:Goblin_Trouble)).

**굴 하나에 9~26마리, 궁수는 대개 4분의 1에서 2분의 1 사이**다(계산, 화이트 스킨만 약 5분의 1). 지도자 둘(대체할 수 없는 영적 지도자와 다시 나는 군사 지도자), 시중드는 일꾼, 감방의 포로, 문 앞의 해골 말뚝이 기본 짜임이다(추론).

전쟁의 장치는 퀘스트 하나에서 나왔다. "고블린 소동" 퀘스트에서는 농촌 마을이 두 경쟁 굴 사이에 있다. 록 바이터가 블러디 핸드의 토템을 훔쳤고, 전쟁 무리가 마을을 가로지른다. 해결은 둘이다. 고블린들이 "서로 싸우느라 바쁜" 틈에 토템을 몰래 되찾거나, 고블린 "열 마리쯤"을 지나 블러디 핸드 주술사를 죽인다. 싸움이 붙자마자 전쟁 두목이 토템을 집는다. 토템을 돌려주면 전쟁이 다시 붙고, 다른 부족에게 주면 새 전쟁이 붙는다. **토템을 든 사람은 쫓긴다.** 고블린은 "멀리서도 너와 지팡이의 냄새를 맡고" 오블리비언 관문 안까지 따라온다. 전쟁 스크립트는 플레이어 근처에서만 제대로 돌고, 약탈이 성공하면 토템을 집으로 가져간다 ([UESP Goblin Trouble](https://en.uesp.net/wiki/Oblivion:Goblin_Trouble)). 만든 사람 커트 쿨먼은 한 던전에서 다른 던전으로 주기적으로 약탈을 보내는 스크립트가 어차피 필요해서 "체계로 만드는 데 일이 많이 더 들지 않으리라 생각했다"고 했다. 그는 정말 적은 일이었는지 의심하면서도 "재미있는 창발 플레이"를 낳았다고 말한다. 고블린이 토템이 "어디에 있든" 그리로 가게 한 것은 거의 쓰지 않던 "Find" 패키지였다. 늦게 들어가 더 할 시간이 없었고, 도구는 "아주 원시적"이었다 ([PC Gamer, 2025](https://www.pcgamer.com/games/rpg/oblivions-forgotten-goblin-wars-system-which-saw-gobbos-battling-each-other-all-over-cyrodiil-emerged-from-designing-a-single-quest-i-figured-it-wouldnt-be-a-lot-more-work-to-make-this-systemic)). **행동을 장소가 아니라 물건에 묶었기 때문에** 어느 굴에서나 돈다(추론).

그런데 실제 플레이에서는 거의 터지지 않았다. UESP는 훔친 토템을 숨기거나 놓아도 "게임에 든 거리 제한 때문에" 전쟁이 나지 않으며, 전쟁은 그 퀘스트와 화이트 스킨 약탈대가 버려진 광산의 샤프 투스를 치는 한 번뿐이라고 적는다 ([UESP Oblivion:Goblins](https://en.uesp.net/wiki/Oblivion:Goblins)). PC Gamer는 남의 굴에 토템을 놓으면 전면전이 난다고 쓰고, 리마스터에서도 2006년처럼 "예측할 수 없고 쉽게 깨진다"고 평한다 ([PC Gamer, 2025](https://www.pcgamer.com/games/rpg/oblivions-forgotten-goblin-wars-system-which-saw-gobbos-battling-each-other-all-over-cyrodiil-emerged-from-designing-a-single-quest-i-figured-it-wouldnt-be-a-lot-more-work-to-make-this-systemic)). 두 출처가 엇갈리며, 더 구체적인 쪽은 UESP다. 어느 쪽이든 교훈은 같다. **플레이어가 보지 못하는 사회 체계는 버린 것과 같다**(추론).

### 팔머, 포스원, 산적: 감각 하나와 소리 나는 문간

스카이림의 팔머는 눈이 멀어 소리로 사냥하고, 독 묻은 키틴 무기를 쓰며, 카우루스를 "가축으로" 기르고, 드워프 기계 곁에 산다. "흔히 벌집 함정에서 튀어나와 매복"하며, 근접, 궁수, 주술사, 마법 검사가 있고, 블랙리치에는 팔머의 하인이 있다 ([UESP Falmer](https://en.uesp.net/wiki/Skyrim:Falmer)). 감각 하나(소리)와 매복 장치 하나(벌집)로 사회가 읽힌다. 산적이 사는 광산과 포스원 야영지에는 뼈 풍경과 곰 덫이 있다 ([UESP Traps](https://en.uesp.net/wiki/Skyrim:Traps)). 래디언트는 지도자를 목표로 삼는다. "현상금: 포스원"은 리치 지방에서 포스원 지도자가 있는 12곳 이상을, "포스원 지도자 죽이기"는 야영지 8곳을 쓴다 ([UESP Radiant](https://en.uesp.net/wiki/Skyrim:Radiant)). 팔머에 대한 디자이너의 말은 찾지 못했다.

### 울티마 언더월드: 방위로 나눈 영토, 지도자의 열쇠 하나

UU1의 1층은 방위로 나뉜다. 서쪽은 베르닉스 왕의 녹색 고블린, 동쪽은 회색 고블린, 남쪽은 인간 추방자다 ([Ultima Codex: 공략](https://wiki.ultimacodex.com/wiki/Stygian_Abyss_(Underworld))). 두 고블린 부족의 운명을 정하는 것이 게임의 가능한 줄거리 하나다 ([Wikipedia: UU1](https://en.wikipedia.org/wiki/Ultima_Underworld:_The_Stygian_Abyss)). 왕마다 문지기와 감정의 열쇠가 하나씩 있다. 베르닉스는 허영이 커서 계속 아첨해야 말을 이어 가고(공식 단서집은 아첨이 그가 반응하는 유일한 말이라 한다), 떠날 때 회색 고블린 왕을 죽여 달라고 한다 ([Ultima Codex: Vernix](https://wiki.ultimacodex.com/wiki/Vernix)). 그를 만나는 흔한 길은 호위 라누고다 ([Ultima Codex: Lanugo](https://wiki.ultimacodex.com/wiki/Lanugo) (검색 요약)). 회색 고블린 왕 케차발은 왕비 레티찰이 허락해야 만나고, 공손한 나그네에게는 해가 없지만 베르닉스의 친구라고 하면 적대한다. 그는 불에 타지 않고 강철처럼 질긴 거미줄을 치는 거대 늑대거미 나브레이 나이트아이즈를 불평한다 ([Ultima Codex: Ketchaval](https://wiki.ultimacodex.com/wiki/Ketchaval)). 다른 층도 같은 식이다. 산사람 지도자 골드서스트는 금화 5닢 이상의 뇌물에 암호 "Deco Morono"를 주고, 광산을 괴롭히는 게이저를 죽이면 보석 연마기를 준다. 도마뱀인간은 인간 포로 무르고를 잡고 있고, 플레이어는 도마뱀인간 말 안내서로 설득한 뒤 먹을 것으로 뇌물을 준다. 5층의 니니블은 생선을 받고 광산 암호를 판다. 지식은 층을 건넌다. 2층의 암호를 7층의 포로에게 쓰고, 8층에서 찾은 뼈를 5층에 묻는다 ([Ultima Codex: 공략](https://wiki.ultimacodex.com/wiki/Stygian_Abyss_(Underworld))). 적은 죽을 때가 되면 도망치려 하고, 잠입으로 싸움을 피할 수도 있다 ([Wikipedia: UU1](https://en.wikipedia.org/wiki/Ultima_Underworld:_The_Stygian_Abyss)). 뉴래스는 많은 생물이 무해하거나 도움이 되는데 모두와 싸운 플레이어는 그것을 놓쳤다고 했고 ([Game Informer, 2018](https://gameinformer.com/games/underworld_ascendant/b/pc/archive/2018/03/29/paul-neurath-discusses-how-underworld-ascendant-builds-on-the-immersive-sim-legacy.aspx)), NPC가 이런 게임의 약한 고리이며 정말로 반응하는 NPC는 만들기 매우 어렵다고도 했다 ([Games That Changed the World: Neurath](https://pixsoriginadventures.co.uk/othercrap/underworld/neurath.htm)). UU의 사회는 AI보다 **배치와 대화로** 읽힌다. 영토, 이름 있는 지도자, 원하는 것 하나(포로, 뇌물, 먹을 것, 부탁), 주는 것 하나(암호, 주문, 장비)다(추론). 두 고블린 부족이 AI로 서로 싸우는지는 자료가 없고, 층마다 실제로 놓인 생물 수도 없다.

### 아르크스 파탈리스: 일하는 방들로 된 궁정, 이웃과의 거래

Arx의 고블린 도시는 **일이 있는 방들로 된 궁정**이다 ([Arx 공략, 3층](https://gq-game-mods.blogspot.com/2016/03/arx-fatalis-walkthrough-level-3.html)). 왕은 왕좌의 방에 있고, 요리사는 부엌에서 일하고, 보초는 보물 방을 지킨다. 고블린 군주는 동료 쿨타르와 함께 싸워 이기며, 이자크는 감독이고, 둘은 모닥불가에서 낚시한다. 지키는 창고("예약실")에 횃불과 훔친 트롤 우상이 있다. 들어가는 것은 괜찮지만 집어 가다 들키면 경비가 적이 된다 (같은 공략). 이웃 트롤 광산과는 보석 거래로 묶여 있는데, 트롤의 **파업**이 보석 장사를 멈췄다. 파업이 끝나면 트롤들이 캐러 나가며 상자를 비워 두고, 잔해 뒤에 트롤 포로가 있다. 나중에 회계 장부를 넘기면 고블린이 적이 되고 포그 왕이 보석 상인이 된다 (같은 공략). 고블린은 플레이어가 처음 만나는 세력이고, 영웅의 적에서 쓸모 있는 편으로 바뀔 수 있다 ([Arx Libertatis wiki: Goblin](https://wiki.arx-libertatis.org/Goblin)). 이웃 관계 하나(트롤과 보석)가 새 체계 없이 상황을 만든다(추론). 고블린과 트롤의 수, 고블린 도시의 전체 배치는 찾지 못했다.

언더월드 어센던트(2018)는 다크 엘프, 드워프, 섐블러 세 세력이 어비스를 두고 다투고, 한쪽을 도우면 세력의 균형과 반응이 바뀌는 구조를 내걸었다. 킥스타터에서 60만 달러 목표에 86만 356달러를 모았지만 메타크리틱 37점을 받았고, 덜 만들어졌고 버그가 많으며 저장하면 레벨 처음으로 돌아간다는 평을 들었다 ([Wikipedia: Underworld Ascendant](https://en.wikipedia.org/wiki/Underworld_Ascendant)). 실패의 원인은 생각보다 마감이었다. 세력 층은 작게, 잘 다듬어 만드는 편이 낫다(추론).

## 10. 래디언트: 던전에 꼬리표를 달아 퀘스트가 가리키게 한다

스카이림은 던전에 **꼬리표**(보스 상자, 지도자 종류, 사는 놈 종류, 지방)를 달고, 만들어 낸 퀘스트가 그것을 가리키게 해 던전을 다시 쓴다. 래디언트 퀘스트는 장소, 적 종류, 보상 같은 부품으로 만들어지고, "아직 발견하지 않은 장소로 보내려" 한다. 대부분은 사는 놈이나 지방으로 거른 "열두 곳쯤" 중에서 고르고, 일부는 "보스 상자가 있는 던전 아무 곳(140곳 이상)" 같은 긴 목록을 쓴다. 같은 종류의 부탁은 한 번에 하나만 열린다 ([UESP Radiant](https://en.uesp.net/wiki/Skyrim:Radiant)). 목록의 크기는 보스 상자 던전 140곳 이상, 보스 상자 있는 산적 은신처 24곳 이상, 용 둥지 10곳, 거인 야영지 12곳, 포스원 야영지 8곳이다 (같은 글). 래디언트 스토리는 게임 요소를 지켜보는 스토리 매니저가 이끌고, 래디언트 암살자 사건은 플레이어가 레벨 10을 넘고 암흑 형제단이 아니어야 일어난다 ([GameBanshee, EDGE 요약](http://www.gamebanshee.com/kuuy)). 네스미스가 말한 자료 모델은 이렇다. "NPC는 자기가 속한 장소를 알고, 장소는 자기에게 속한 배우와 물건을 안다." 사건은 조건 붙은 퀘스트 목록을 지나며, 베데스다는 줍기, 훔치기, 장소 바꾸기처럼 지켜볼 행동을 "30가지쯤" 정했다 ([PC Gamer, 2025](https://www.pcgamer.com/games/the-elder-scrolls/skyrims-version-of-radiant-ai-was-developed-from-a-drawing-todd-howard-made-on-a-napkin/)). 그의 말로는 목표가 "세계가 플레이어를 보는" 느낌이었다 (같은 글).

한계는 처음부터 인정했다. 하워드는 래디언트를 "어디 가서 뭘 가져오는" 단순한 생성 퀘스트로, 이야기와 세력 퀘스트는 손으로 만든 것으로 나눴다 ([PC Gamer, Howard 인터뷰](https://www.pcgamer.com/the-elder-scrolls-v-skyrim-todd-howard-interview/2) (검색 요약)). UESP의 정리로는 이 체계가 "크거나 복잡하거나 딱히 재미있는 퀘스트는 못 만들지만, 아주 적은 시간과 노력으로 거의 끝없는 퀘스트를" 만든다. 목표는 플레이어 레벨을 무시해 너무 높은 던전으로 보낼 수 있다 ([UESP Radiant](https://en.uesp.net/wiki/Skyrim:Radiant)). 다시 쓸 수 있는 것은 퀘스트 글이 아니라 **꼬리표 모델**(장소, 배우, 물건, 보스 상자 표시)이다(추론).

폴아웃 76의 데일리 옵스는 "같은 던전을 판마다 다르게"에 가장 가까운 베데스다 선례다. 장소, 적, 적의 변이를 매일 바꾸고, 출시 때 장소는 더 버로스, 불타는 광산, 밸리 갤러리아, 볼트 94였으며, 판마다 적 세력 하나와 모든 적에게 거는 변이 하나를 쓴다 ([Bethesda.net](https://bethesda.net/en-US/news/fallout-76-inside-the-vault-daily-ops-preview) (검색 요약)). 바뀌는 것은 건축이 아니라 사는 놈과 그들의 움직임이다(추론).

**스타필드는 바뀌는 층을 잘못 골랐다.** 지형은 "거의 다 절차 생성"인 킬로미터 크기 타일이고, 하워드는 손으로 만든 내용이 "우리가 만든 어떤 게임보다" 많다고 했다 ([PC Gamer, 2023](https://www.pcgamer.com/todd-howard-says-starfields-1000-planets-wont-be-all-boring-procgen-globes-and-contain-more-handcrafted-work-than-skyrim-and-fallout-4-combined/)). 한 팬은 고유 장소 82곳, 관심 지점 설계 150개, 항성계 120개, 행성 1,000개 이상을 세어 스카이림의 장소 343곳과 견줬다. 플레이어들은 "행성에 내리면 늘 가장 흔한 네다섯 개"라 "탐험할 마음이 사라진다", "되풀이를 꽤 빨리 느낀다", "되풀이처럼 느껴진다. 중요한 건 느낌이다"라고 썼다 ([GamesRadar, 2023](https://www.gamesradar.com/bethesda-fan-adds-up-the-unique-points-of-interest-in-starfield-and-skyrim-reigniting-debate-over-encounter-quality-and-quantity-in-rpgs/)). 냉동 연구소처럼 쪽지, 시체, 전리품 방, 경비가 같고 세력만 바뀐다 ([Starfield Wiki](https://starfieldwiki.net/wiki/Starfield:Abandoned_Cryo_Lab)). 되풀이된 관심 지점에 다른 전리품, 잡동사니, 적 배치를 넣는 모드도 나왔다 ([모드 페이지](https://allmods.net/starfield-mods/starfield-environment/poi-variations-no-more-duplicates-v0-12-alpha/) (검색 요약)). 전 베데스다 개발자 둘이 이를 핵심 실수로 꼽는다. 퍼키파일은 "손으로 배치한 행성 몇 개만 했을 것"이라며, 수천 행성을 할 거면 노 맨즈 스카이처럼 끝까지 가야지 "조금씩 다르게 꿰매 붙이는 것은 절차 생성이 아니다"라고 했다 ([PC Gamer, 2026](https://www.pcgamer.com/games/rpg/the-designer-of-diamond-city-little-lamplight-and-starfields-neon-thinks-bethesdas-galaxy-was-just-too-big-i-would-have-done-a-handful-of-planets-with-bespoke-layouts/)). 네스미스는 행성들이 "아주 비슷하게 느껴지기 시작한다"고 했다 ([GamesRadar](https://www.gamesradar.com/games/rpg/starfield-designer-admits-bethesdas-space-epic-isnt-the-same-caliber-as-fallout-and-elder-scrolls-because-its-full-of-procedural-generation-the-planets-start-to-feel-very-samey) (검색 요약)). 교훈은 "절차 생성이 나쁘다"가 아니다. **1인칭 플레이어가 기억하는 손으로 쓴 층(쪽지, 시체, 보물 방, 경비)은 고정하고 지형과 세력만 바꾼 것**이 들켰다. 설계 150개가 네다섯 개처럼 느껴졌으므로, 템플릿 수만큼 **나오는 빈도**의 상한이 중요하다(추론).

## 11. 시대에 따른 변화: 공간마다 지은 사람이 늘면 칭찬받고, 줄면 욕먹었다

| 해 | 게임 | 팀과 방식 | 던전과 거점의 모양 | 결과 |
|---|---|---|---|---|
| 1992 | UU1 | 6명 모두가 디자인. 규칙도 문서도 없이 즉흥. 층마다 한 사람 | 8층, 층마다 사회의 영역. 빛이 그리는 자동 지도 | 비용 40만 달러, 50만 장 가까이. "진짜 장소에 있는 느낌" |
| 1993 | UU2 | 전담 디자이너 4명, 9개월, 플레이 테스트 약 2개월 반 | 성 허브와 포털 여덟. UU1의 3~4배 | 호평. 그러나 처치 스스로 욕심이 지나쳤고 초점과 마감이 모자랐다고 봄 |
| 2002 | 모로윈드 | 디자이너 3명, 전체 약 24명. "던전은 모두 아티스트가 손으로" | 하위 문화마다 고유 건축과 "장소를 지키는 방식" | "우리 모두 흔한 던전과 흔한 마을을 싫어한다" |
| 2002 | Arx | 10명이 안 되는 팀, "정신으로는 UU3" | 깊이가 곧 종족의 땅. 일하는 방들로 된 고블린 궁정 | 메타크리틱 77(PC), 상업적 실패, 버그와 인터페이스 불만 |
| 2006 | 오블리비언 | 스카이림과 비슷한 분량을 절반쯤 되는 팀으로 | 꾸민 "창고" 칸을 복사해 재배열. 동굴 96, 요새 55, 아일리드 유적 54, 광산 24 | "판에 박힌" 던전 |
| 2006 | 다크 메시아 | 프랑스 스튜디오 35→45명, Source 엔진 | 일직선, 방마다 발차기로 쓰는 물리 함정 | 메타크리틱 72(PC). 발차기는 칭찬, 일직선과 가시 되풀이는 불만 |
| 2008 | 폴아웃 3 | 레벨 디자인 팀과 도구, 반복 패스 공정을 이때 만듦 | 로딩으로 나뉜 바깥 "정원"과 닫힌 던전 | 공정이 스카이림으로 이어짐 |
| 2011 | 스카이림 | 디자이너 8 + 키트 아티스트 2, 스튜디오 약 90~100명, 신뢰와 자유 | 키트 7벌로 400칸 이상, 래디언트, 일정에 없던 블랙리치 | 던전이 세계와 이어진다는 칭찬, 같은 꼴과 같은 끝이라는 불만 |
| 2015 | 폴아웃 4 | 전체 약 125명, 환경 인력 스카이림의 약 2배 | 키트 14벌, 프리팹, 재질 교체, "슈퍼 던전" 실패 뒤 작은 모듈 | 일정 약 1년 지연 |
| 2016 | 엔데랄 | 스카이림 전면 개조 모드 | 손으로 지은 빽빽한 던전, 두꺼운 장식 | 생김새는 칭찬, 밀도와 가짜 잡동사니는 비판 |
| 2018 | 폴아웃 76 | 사람 NPC 없이 출시 | "모두 플레이어가 이끄는" 세계, 뒤에 데일리 옵스 | 2020년 Wastelanders로 NPC 추가 |
| 2018 | KCD1 | — | 약 16km², 실제 성과 마을, 하드코어 모드(패치 1.6) | — |
| 2019 | 아우터 월드 | 케인이 17번 플레이 | 어려운 길에는 늘 다른 길 | — |
| 2023 | 스타필드 | 일정을 어기면 "곤란해지는" 공정 | 절차 생성 지형 위의 관심 지점 150개 | "늘 보던 네다섯 개" |
| 2025 | KCD2, 아바우드 | Warhorse 약 250명 / 열린 세계를 구역으로 바꿈 | NPC 약 2,400명, 도시 하나에 절반 / 빽빽하고 높은 구역 | 메타크리틱 77~81(아바우드) |

출처: UU1 ([Wikipedia](https://en.wikipedia.org/wiki/Ultima_Underworld:_The_Stygian_Abyss); [Games That Changed the World: Church](https://pixsoriginadventures.co.uk/othercrap/underworld/church.htm); [Filfre](https://www.filfre.net/2019/01/life-off-the-grid-part-1-making-ultima-underworld)), UU2 ([Wikipedia](https://en.wikipedia.org/wiki/Ultima_Underworld_II:_Labyrinth_of_Worlds); [Game Bytes, 1992](https://www.ultimacodex.com/archive/ftp/text/intrview/lglass.txt)), 모로윈드 ([UESP: Voodoo Extreme 인터뷰](https://en.uesp.net/wiki/General:Voodoo_Extreme_Morrowind_Interview); [Game Developer, Kerr 2017](https://gamedeveloper.com/design/breaking-down-the-shifting-design-philosophies-of-i-the-elder-scrolls-i-); [DTF](https://dtf.ru/gamedev/3788796-modulnyi-dizain-fallout-4)), Arx ([Wikipedia](https://en.wikipedia.org/wiki/Arx_Fatalis); [GameBanshee: Making of](https://www.gamebanshee.com/quku)), 오블리비언 ([Kotaku](https://kotaku.com/an-incredibly-in-depth-look-at-the-making-of-skyrim-481342214); [UESP Oblivion:Places](https://en.uesp.net/wiki/Oblivion:Places)), 다크 메시아 ([Game Developer, 2006](https://www.gamedeveloper.com/business/the-passion-of-raphael-colantonio-arkane-studios-transatlantic-touch); [Wikipedia](https://en.wikipedia.org/wiki/Dark_Messiah_of_Might_and_Magic)), 폴아웃 3·4 ([Kotaku](https://kotaku.com/an-incredibly-in-depth-look-at-the-making-of-skyrim-481342214); [DTF](https://dtf.ru/gamedev/3788796-modulnyi-dizain-fallout-4)), 스카이림 ([Game Developer, GDC 2013](https://gamedeveloper.com/design/skyrim-s-modular-approach-to-level-design)), 폴아웃 76 ([GamesRadar](https://www.gamesradar.com/wastelanders-wasnt-even-on-our-radar-the-fallout-76-community-is-the-reason-were-getting-human-npcs) (검색 요약); [PC Gamer](https://www.pcgamer.com/games/fallout/fallout-76s-design-director-is-still-defending-its-original-absence-of-npcs-at-the-beginning-we-wanted-it-all-to-be-player-driven) (제목)), KCD ([Shacknews](https://shacknews.com/article/103324/how-big-is-kingdom-come-deliverances-map) (검색 요약); [Vávra의 실제 장소 목록](https://id.foursquare.com/vavradav/list/kingdom-come-deliverance--tour-guide) (검색 요약); [Wikipedia: KCD2](https://en.wikipedia.org/wiki/Kingdom_Come:_Deliverance_II); [GDC Vault 2026](https://gdcvault.com/play/1035718/Supporting-Thousands-of-NPCs-in)), 아우터 월드 ([Game Developer, 2019](https://gamedeveloper.com/design/tim-cain-and-leonard-boyarsky-s-design-lessons-from-i-the-outer-worlds-i-)), 스타필드 ([PC Gamer, GDC 2025](https://www.pcgamer.com/games/rpg/by-the-time-bethesda-was-on-starfield-youd-basically-get-in-trouble-for-breaking-schedule-says-former-dev-a-lot-of-the-great-stuff-within-skyrim-came-from-having-the-freedom-to-do-what-you-want) (검색 요약)), 아바우드 ([Wikipedia](https://en.wikipedia.org/wiki/Avowed)).

흐름은 한 줄로 정리된다. **잘된 걸음(폴아웃 3, 스카이림)은 공간마다 레벨 디자이너와 저자를 더했고, 욕먹은 걸음(오블리비언의 창고, 폴아웃 76의 빈 출시, 스타필드의 관심 지점)은 공간 안의 손으로 쓴 삶을 줄였다**(추론). 스카이림의 레벨 디자인 방식 자체가 버지스의 오블리비언 곁가지 작업에서 나왔다. 새 코드나 대사 없이 그와 친구가 지을 수 있는 가장 큰 던전을 만들었고, 그 뒤 레벨 디자인 부서가 생겼다 ([inkl, Maher 2022](https://www.inkl.com/news/how-oblivion-sparked-a-level-design-revolution-that-gave-us-skyrim-s-blackreach) (일부 검색 요약)). 같은 기사는 그가 오블리비언 던전 약 20개를 2주에 만들라는 요청을 받았고 뒤에 약 12개를 한 달에 고쳤다고 전한다 (검색 요약). 공정의 자유도 갈렸다. 퍼키파일은 스카이림 때는 "팀에 대한 신뢰가 많았고" 스카이림의 좋은 것 상당수가 하고 싶은 것을 할 자유에서 나왔다고, 스타필드 때는 일정을 어기면 "곤란해졌다"고 회고한다 ([PC Gamer, GDC 2025](https://www.pcgamer.com/games/rpg/by-the-time-bethesda-was-on-starfield-youd-basically-get-in-trouble-for-breaking-schedule-says-former-dev-a-lot-of-the-great-stuff-within-skyrim-came-from-having-the-freedom-to-do-what-you-want) (검색 요약)). 버지스도 "최고의 설계는 끝에 나온다"며 늦은 시기의 여유를 일정에 넣으라 했다 ([GDC 2014 슬라이드](https://www.slideshare.net/slideshow/3-10gdc2014-iterativeleveldesignprocess/34994256)). 친척 쪽의 흐름도 같다. UU2는 9개월에 3~4배로 커졌다가 다듬지 못했고 ([Games That Changed the World: Church](https://pixsoriginadventures.co.uk/othercrap/underworld/church.htm)), 워런 스펙터는 지나치게 복잡한 전투 체계와 벽에 부딪히면 받던 피해를 걷어 내며 플레이어의 재미를 마지막 심판으로 삼았다 ([Filfre](https://www.filfre.net/2019/01/life-off-the-grid-part-1-making-ultima-underworld)).

## 12. 평가와 비판: 방 하나의 솜씨보다 같은 꼴과 같은 끝이 욕을 먹는다

칭찬은 분위기, 세계와 이어진 던전, 천천히 걷게 하는 함정, 작은 장면, 그리고 블랙리치와 드워프 유적의 놀라움에 모인다. GamesBeat는 던전이 역사와 비밀과 이야기로 세계에 의미를 갖고, 시체 장면이 흐름을 끊지 않고 이야기한다고 썼다 ([GamesBeat, 2011](https://gamesbeat.com/olde-skyrim/)). 스카이림이 "꽉 짜이고 상상력 있는 실내 레벨 디자인의 힘"을 보여 준다는 평이 있고 ([GamesBeat](https://gamesbeat.com/?p=55771) (검색 요약)), 천재적이지는 않아도 싸우고 털 만족스러운 까닭을 준다는 평도 있다 ([Shamus Young](https://www.shamusyoung.com/twentysidedtale/?p=30572) (검색 요약)).

비판은 **종류와 끝의 같음**을 겨눈다. 던전이 드라우그 지하 묘지, 드워프 유적, 흡혈귀나 산적 소굴 몇 가지로 뭉개진다는 글이 있고, 한 댓글은 186개 던전에 두 종류보다 100개 던전에 열 종류가 낫다고 했다 ([TheGamer](https://www.thegamer.com/skyrim-dungeons-need-variety/) (검색 요약)). "너무 일직선", "복도 걷기 시뮬레이터"([RPGHQ](https://rpghq.org/forums/viewtopic.php?p=301974) (검색 요약)), 끝의 "긴 국숫발 통로"([Doomworld](https://www.doomworld.com/forum/post/1840108) (검색 요약)), 첫 데스로드를 만나면 드라우그가 쉬워진다는 불만이 있다 ([Reddit 글타래](https://nyc1.lr.ggtyler.dev/r/Games/comments/1m1l3c/weekly_rgames_game_discussion_the_elder_scrolls_v/cc4y4dy) (검색 요약)). 블랙리치는 닮은 랜드마크로 길을 잃게 하고 ([PC Gamer, Morton 2020](https://www.pcgamer.com/skyrims-blackreach-broke-my-spirit-and-now-the-elder-scrolls-online-is-going-there-too/)), 오블리비언의 던전은 "판에 박혔다" ([Kotaku](https://kotaku.com/an-incredibly-in-depth-look-at-the-making-of-skyrim-481342214)). PC Gamer는 "오블리비언의 던전은 형편없고, 스카이블리비언이 고치고 있다"는 제목을 달았다 ([PC Gamer](https://www.pcgamer.com/games/the-elder-scrolls/oblivions-dungeons-suck-skyblivion-is-making-them-better-thats-where-the-power-of-a-proper-remake-comes-from) (제목)). 부정적인 평의 대부분은 포럼과 목록 기사의 검색 요약이며, 스카이림 던전을 다룬 긴 비평은 읽지 못했다.

친척 게임의 평도 같은 선을 따른다. UU1은 "진짜 장소에 있다는 느낌"을 준 첫 게임이라는 말을 들었지만 정지 화면은 울티마 7 옆에서 초라해 마케팅이 애먹었다 ([Filfre](https://www.filfre.net/2019/01/life-off-the-grid-part-1-making-ultima-underworld)). 처치는 꾸미지 않은 창발을 게임의 가장 좋은 부분으로 꼽았다. 화염구를 피해 달아나다 자물쇠 따기에 실패하고, 도끼로 문을 부수고, 마법사와 해골 사이 강으로 뛰어드는 플레이어의 예다 ([Games That Changed the World: Church](https://pixsoriginadventures.co.uk/othercrap/underworld/church.htm)). UU2는 PC Format 93%, PC Zone 94점, PC Review 9점을 받았지만 길이, 일직선, 대화 나무를 비판받았고, 처치와 뉴래스 스스로 너무 크고 급했다고 했다 ([Wikipedia: UU2](https://en.wikipedia.org/wiki/Ultima_Underworld_II:_Labyrinth_of_Worlds)). Arx는 Computer Gaming World가 그해 가장 짜증 나는 인터페이스로 꼽았다 ([Wikipedia: Arx](https://en.wikipedia.org/wiki/Arx_Fatalis)). 다크 메시아의 근접전은 크로스가 본 1인칭 근접전 중 최고였지만 플랫폼은 거의 익힐 수 없었다 ([Game Developer, 2010](https://www.gamedeveloper.com/game-platforms/analysis-paradoxes-in-i-dark-messiah-of-might-magic-i-)). 릭 레인은 오블리비언이 열린 세계를 표준으로 만든 때에 대체로 일직선이었지만 근접전이 훌륭하고 물리와 환경 사용이 디스아너드의 바탕이 됐다고 봤다 ([bit-tech, 2016](https://bit-tech.net/reviews/gaming/ten-years-on-dark-messiah/1)). 엔데랄은 어느 게임에서도 본 적 없는 최고의 던전이라는 평과 ([Enderal 리뷰 블로그](https://reindeer-pomegranate-pk38.squarespace.com/blog/2016/09/12/enderal-skyrim-mod-review) (검색 요약)) 레벨 디자인이 가장 큰 약점이라는 양의 평을 함께 받았다 ([Radiator Blog](https://www.blog.radiator.debacle.us/2021/05/open-world-rpg-design-notes-from.html)). **플레이어는 생김새와 솜씨를 기억하고, 디자이너는 읽히는 신호와 움직일 자리를 본다**(추론). 아바우드는 Game Informer에게 "평방피트당 재미가 높다"는 평을 받았다. 높이와 깊이가 작은 공간을 커 보이게 하고, 숨은 동굴이 유적으로 열리지만, 생물 종류가 적어 싸움이 되풀이된다 ([Game Informer](https://www.gameinformer.com/review/avowed/high-fun-per-square-foot)). 첫 놀라움이 가시면 지도가 갇혀 보인다는 평도 있다 ([ESPN](https://africa.espn.com/gaming/story/_/id/43825835/avowed-review-obsidian-new-release) (검색 요약)).

## 13. 1인칭이 아닌 게임에서 가져올 요소만: 엘든 링과 고딕

이 장의 두 게임은 3인칭이다. 시점이 다르므로 거리, 시야, 잡동사니의 수치는 옮기지 않고 **요소만** 가져온다.

**엘든 링 (요소만).** 미야자키 히데타카는 지역을 설계할 때 적어도 주요 보스는 어떤 보스가 나올지 설정 단계에서 일찍 정하고, 그 보스의 게임플레이를 지역 설계의 전제로 삼는다고 했다 ([Xbox Wire, 2022](https://news.xbox.com/en-us/2022/05/27/from-softwares-hidetaka-miyazaki-on-the-secrets-of-elden-rings-development/)). 황금 나무의 그림자의 지도는 열린 들판도 레거시 던전도 아닌, 다크 소울의 촘촘히 맞물린 지도를 일부 담은 섞음으로, 더 빽빽하고 풍성한 레벨 디자인을 노렸다 ([PC Gamer](https://pcgamer.com/games/rpg/with-shadow-of-the-erdtree-fromsoftware-wanted-to-build-a-map-thats-not-quite-open-field-and-not-quite-legacy-dungeon-but-instead-blends-the-two-together) (검색 요약)). 가장 흔한 불만은 되풀이되는 보스다. Screen Rant는 작은 던전이 대체로 재미있어도 반복 보스는 눈에 띄는 문제라 했고, 한 집계는 주요 보스 165명 중 되풀이가 많다고 했다 ([Screen Rant](https://screenrant.com/elden-ring-repeated-bosses-dungeons-fights-bad-repetitive/) (검색 요약)). 지하 묘지가 다 똑같다는 플레이어들이 있고, 스톰빌 성은 교본이라는 평을 받는다 ([Tech4Gamers](https://tech4gamers.com/fromsoftware-biggest-problem-shadow-of-the-erdtree) (검색 요약)). 한 리뷰는 레거시 던전이 빈 바다의 섬이라 예전 작품의 고리가 약해졌다고 본다 ([Backloggd](https://backloggd.com/u/evaltus/review/354309) (검색 요약)). 가져올 요소는 둘이다. **보스와 그 싸움을 먼저 정하고 꼭대기 층을 그 싸움에 맞춰 짓는다.** 그리고 **방을 바꿔도 같은 보스, 같은 마지막 방이 판마다 오면 지하 묘지처럼 들킨다**(추론). 스톰빌, 지하 묘지, 지름길 설계에 대한 프롬소프트웨어의 말은 찾지 못했다.

**고딕 (요소만).** 구 야영지는 서열이 곧 자리다. 광석 남작들(고메즈, 레이븐, 바르톨로, 아르토, 스카)은 성문 맞은편 신전 곁의 본관에 살며 바깥과의 거래를 쥐고, 토루스 아래의 경비는 성문에 서는 야영지의 싸움꾼이다. 디에고 아래의 그림자(첩자, 상인, 사냥꾼, 도둑, 정찰)는 광부보다 높고 경비보다 낮으며, 광부는 가장 낮은 계급으로 구 광산에서 왕에게 바칠 마법 광석을 캔다 ([Colony Guide: Old Camp](https://colony-guide.com/gothic-1/factions/old-camp/); [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Characters/Gothic) (검색 요약)). 구 광산은 다른 광산이 무너진 뒤 야영지의 주 광산이 됐고, 층마다 옆 굴이 갈라지는데 일부는 **마인크롤러가 광부를 몰아내** 버려졌다. 리메이크에서는 크롤러 둥지가 봉인된 쇠문 뒤 깊은 곳에 있다 ([Colony Guide: Old Mine](https://colony-guide.com/gothic-1/locations/old-mine/); [Colony Guide: Old Mine (리메이크)](https://colony-guide.com/gothic-1-remake/locations/old-mine/) (검색 요약)). 피라냐 바이츠는 옛 울티마의 전통을 따르려 했고, 플레이어들은 NPC의 일과에 놀랐으며, 구 야영지는 새로 온 사람이 먼저 얻어맞고 규칙은 나중에 배우는 곳으로 기억된다 ([RPG Codex](https://rpgcodex.net/article.php?id=7745); [VG Times](https://vgtimes.com/articles/157005-the-soul-of-gothic.html) (검색 요약)). 리메이크는 선택형 미니맵을 논의했다가 "맞는 느낌이 아니라" 버렸고, 읽고, 요리하고, 훈련하고, 벽에 볼일을 보는 일과는 지켰다(2026-04-27 보도, 게임 디렉터 라인하르트 폴리체) ([PC Games Hardware](https://www.pcgameshardware.de/Gothic-Remake-Spiel-73829/News/Aenderungen-zum-Original-1529516/)). 가져올 요소는 셋이다. **누가 어디 서 있는지가 누가 중요한지 말한다.** **일하는 광산의 버려진 옆 굴은 포식자의 땅이다.** 그리고 **규칙은 먼저 맞고 나서 배운다**(추론). 구 야영지를 어떻게 배치했는지에 대한 피라냐 바이츠의 1차 자료는 없다.

## 14. 고블린 소굴에 바로 쓸 교훈과 수치

대상은 NPC 사회가 있는 1인칭 협동 잠입·사회 샌드박스다. 옛 광산의 고블린 소굴이고, 지도가 없고, 1~4명이 하고, 고블린은 수십 마리다(기획 20). 20은 이미 이 계열의 좋은 선례와 같은 자리에 서 있다. "훔치는 것은 죄가 아니고 들키는 것이 죄"는 Arx의 "들어가도 되지만 집다 들키면 적"과 같고, 왕관을 쓴 놈이 두목인 규칙은 오블리비언의 토템처럼 사회를 장소가 아니라 물건에 묶는다. "아무도 설명하지 않는다"(20 §2.9)는 고딕의 "먼저 맞고 나중에 배운다"와 블리크 폴스의 "보여 주고 시험한다"를 합친 꼴이다. 아래는 이 계열이 **더해 주는** 것이다. 수치는 모두 원 게임의 값이며 `data/constants.yaml`의 초기값 후보로만 쓴다. 20 §6이 뺀 것(가스, 저절로 무너지는 갱도, 코볼드 함정, 비명과 나팔, 소란 숫자)은 되살리지 않는다.

### 14.1 굴의 모양: 하나로 이어진 큰 굴, 입이 여럿인 허브, 층 사이에 끊긴 시선

**큰 굴은 하나로 짓고 방은 주머니로 단다.** 베데스다는 블랙리치와 카스스파이어처럼 트이고 멀리 보이는 굴을 문 없는 하나의 공간으로, 건물과 옆방은 따로 들어가는 칸으로 지었다(7장). 20 §5의 큰 굴(약 60m)은 앞쪽이고, 잠자리 굴, 보관함 벽, 먹이 창고는 주머니다. 블랙리치는 **입이 여럿인 허브**의 본보기다. 들어오는 길이 셋, 안에서만 열리고 한 번 열면 지름길이 되는 승강기가 셋이다. 20 §5의 고리 갱도와 벽 틈이 그 입이 된다. 안에서만 여는 지름길은 스카이림이 입구로 걸어 돌아가는 수고를 없앤 장치지만, **탐욕 게임에서는 돌아가는 길이 곧 놀이**다(20 §5, "무거운 것을 들고 나오는 길도 재미있는가"). 그래서 지름길은 빠른 대신 가벼운 짐만 지나는 좁은 길이어야 한다는 것이 이 계열에서 끌어낸 후보다. 광차는 레일로만 나가고, 많이 실으면 경비 자리를 지나야 하고, 무거울수록 크게 울린다는 20 §5의 규칙과 맞물린다. 스카이림의 "끝마다 국숫발 통로"라는 비판은 고리가 답한다. 스미스와 워치가 권한 둥근 공간이면 넷이 제가 흘린 금화와 쓰러뜨린 놈 곁을 다시 지나며 이야기가 생긴다.

**층이 곧 서열이다.** Arx는 깊이를, 고딕은 서 있는 자리를 서열로 썼다(9장, 13장). 20 §5의 높이 표(위는 궁수, 가운데는 마을과 더미, 아래는 두더지)가 이미 그렇다. 더할 것은 **층 사이 시선을 끊는 것**이다. 카스스파이어는 모든 보초가 서로를 보아 "야영지 전체를 깨우지 않고" 다가가기가 극히 어렵다(4장). 그레이무어는 바깥 수비의 절반을 높은 곳에 둔다. 19 §5.2의 시야는 30m에서 앞 40°이고 불빛 안에서도 30m까지다. 그러면 60m 굴 가장자리 턱의 궁수 하나가 보는 것은 굴 가운데(30m)에서 폭 약 22m, 곧 너비의 3분의 1쯤까지이고, 그 너머는 시야 밖이다(계산). 궁수 자리 하나하나가 설계할 시선 하나이며, 위로 가는 길, 가로지르는 길, 뒤로 가는 길(20 §5)을 한 턱에서 모두 보지 못하게 발판, 가죽 가림막, 광차 더미로 시선을 자르는 것이 다음 할 일이다.

**60m 굴의 반지름은 불빛 시야와 같다.** 19 §5.2는 불빛 안 30m, 고블린의 어둠눈 18m를 쓴다. 스카이림의 거리 감쇠는 27m에서 6%, 36m에서 0이고, 오블리비언의 실내 최대 거리는 약 21m다(5장, 계산). 그러니 더미가 가운데라면 더미 곁의 고블린은 밝을 때 벽 틈까지 겨우 닿는다. 20 §5의 질문 "구경하는 턱이 더미보다 충분히 높고 먼가"의 기준선은 **그쪽을 보는 고블린에게서 불빛 안이면 30m, 어둠이면 18m, 아니면 가림**이다. 어둠만으로는 18m 안의 고블린을 속이지 못하므로 많은 고블린 사이에서 주된 도구는 가림이다. 엠버샤드의 벽 횃불 빼기(5장)는 우리에게 거래가 된다. 화덕 불을 끄면 고블린의 시야가 30m에서 18m로 줄지만 사람의 눈은 1.5m가 된다.

**치수는 키트를 지을 때 먼저 못 박는다.** 가장 좁은 통로는 캐릭터 둘의 폭이라 고블린 둘이나 고블린과 플레이어가 비켜 간다. 경사는 보기 좋은 30~45°, AI 한계 60°다. 넓이는 서로의 배수(방 512유닛 약 7.3m, 복도 256유닛 약 3.7m)이고, 피벗, 바닥 두께, 문 치수는 처음에 정한다(2장). 로버트 양의 경고대로 잡동사니와 높이 차를 줄여 고블린 수십 마리와 두더지의 길 찾기를 믿을 수 있게 하고, 지형을 NPC를 위해 먼저 짓는다. 아바우드는 탐험용 여러 층 공간이 전투를 넣자 싸우기 어려워졌다고 했다(4장). **막다른 길은 두지 않는다.** 플레이어가 닿는 턱과 막힌 곳마다 무언가(보관함 벽, 마을이 보이는 틈, 지름길)가 있어야 한다(아바우드). 뒷문 문제(3장)도 같은 결론이다. 밧줄과 발차기가 있는 게임에서는 닿지 못하게 둔 곳에 반드시 닿으니, 막지 말고 보상한다.

### 14.2 사는 놈: 수십 마리 모두에게 자리와 일과 보이는 걸침

**선례의 위 끝을 넘는다.** 작은 거점은 엠버샤드 9명(1구역), 여러 층 야영지는 카스스파이어 약 13명과 하그레이븐, 오블리비언의 고블린 굴은 9~26마리다(4장, 9장). "수십 마리"는 베데스다의 가장 큰 부족(샤프 투스 26)보다 많다. 그래서 한 마리 한 마리에게 엠버샤드처럼 일을 줘야 군중이 아니라 마을로 보인다. 킹덤 컴은 라타이 경비만 약 60명이고 주민 일정을 바꾸는 모드가 손 대신 스크립트를 써야 할 만큼 많았지만, 소굴 하나는 손으로 놓고 일정을 줄 수 있는 크기다(4장, 추론). 20 단계 1의 방 하나, 졸개 다섯은 엠버샤드의 절반쯤이다.

**탐지 비용이 고블린 수의 천장을 정한다.** 오블리비언은 0.3초마다 범위 안 모든 쌍을 쟀고, 배우 30이면 한 바퀴 약 900번이었다(5장). 고블린 40에 플레이어 4를 모든 쌍으로 재면 한 바퀴 약 1,900번(0.3초 주기면 초당 약 6,300번)이지만, 늘 재는 것을 고블린과 플레이어 사이로 줄이면 160쌍이다(계산). 고블린끼리는 19 §5.2처럼 사건이 날 때 곁의 놈만 잰다. 20 §7의 "큰 굴에서 컴퓨터가 버티는 만큼"을 가르는 손잡이가 이것이다.

**역할 표는 엠버샤드를 옮긴다.** 바깥에서 손을 흔드는 놈(20 §1), 해 질 녘 모닥불가에서 걸친 것을 자랑하는 짝(20 §2.7), 자는 놈들, 제 은닉처를 지키는 놈(엠버샤드의 열쇠 든 경비), 일터의 일꾼, 높은 발판의 궁수다. 오블리비언 부족의 궁수는 4분의 1에서 2분의 1이다. 우리 궁수는 경비의 손짓을 받아야 쏘므로 비율보다 자리(14.1의 시선)가 먼저다. **고블린은 한 종이라 다양함을 종이 아닌 것에서 낸다.** 엔데랄(언데드 50%)과 아바우드(생물 종류 부족)는 같은 적의 되풀이로 지쳤다. 버지스의 발견대로 1인칭에서는 눈높이의 잡동사니가 먼저 들키므로(2장), **판마다 다른 장물을 고블린 몸에 걸치는 20 §2.1의 규칙이 곧 되풀이를 막는 장치**다. 성격 값(19 §4.1)과 일이 나머지를 맡는다.

**사회를 물건에 묶고, 플레이어 앞에서 터지게 한다.** 쿨먼의 "Find" 패키지는 토템이 어디 있든 고블린이 그리로 가게 해 어느 굴에서나 돌았다. 왕관도 같다. 고블린이 왕관이 있는 곳을 향하게 하면 판마다 바뀌는 굴에서도 돈다. 오블리비언의 주술사처럼 대체할 수 없는 지도자가 사라지면 무리 전체가 바뀌는 규칙은 3초 안에 읽힌다. 20 §2.2의 "두목이 없으면 말릴 놈이 없다"가 그 꼴이다. 반대로 오블리비언의 부족 전쟁은 거리 제한과 플레이어 근처에서만 도는 스크립트 때문에 보통 플레이에서 거의 터지지 않았다(9장). 고블린끼리 훔치기, 단짝과 원수, 되훔치기는 **머무는 18~26분(21 §2) 안에 넷 중 누군가의 눈앞에서 적어도 한 번** 일어나야 값이 있다. 20 단계 1의 "플레이어 없이 50번"에 플레이어 시야 안에서 일어난 횟수를 함께 세는 것이 후보다.

**"보여 주고 시험한다"를 대사 없이 한다.** 블리크 폴스는 함정마다 NPC를 먼저 다치게 했고, 엠버샤드는 엿들은 대화로 함정을 알렸다(1장, 8장). 20 §2.9는 설명을 금하므로 엿들은 설명은 맞지 않고, 보여 주는 쪽만 가져온다. 고블린 도둑이 줄에 엮여 끌려 나가는 모습(20 단계 2의 통과 기준)과 두더지가 오면 굳는 고블린(20 §3.2)이 첫 시험보다 **먼저, 판마다 반드시 지나는 입구 쪽에서** 보이게 놓는다. 생물마다 한 줄짜리 신호도 이 계열의 공통점이다. 먹이를 건드리면 덤비는 UU의 쥐, 소리로 사냥하는 팔머, 옷 입은 시체만 일어나는 드라우그가 그렇다.

**일과는 쌓아서 길게 보이게 한다.** 패키지 더미의 맨 밑에는 배회를 안전장치로 두고(반경 100유닛 약 1.4m 초과), 일정 단위는 최소 1시간이다(4장). 우리 시계로 1시간은 실제 2분이고(21 §0), 한 번 머무는 동안 9~13시간이 흐른다(21 §2). 순찰 길은 플레이어가 핑퐁을 눈치채지 못할 만큼 길게 잡고, 순찰자에게 불을 들려 움직임을 읽게 한 것이 베데스다의 요령이다. 우리 경비에게 등불을 들리면 경비의 길이 곧 "법이 다니는 길"로 읽힌다(제안 후보). 킹덤 컴의 솥과 잠(4장)처럼 고블린이 함께 먹는 화덕과 함께 자는 낮은 협동 플레이어가 읽고 노릴 계획이 된다. 20 §2.7이 이미 그 틀이다.

### 14.3 지도 없는 길 찾기: 구역마다 하나뿐인 모양, 쓰임으로 부르는 이름

**랜드마크는 크기가 아니라 생김새가 달라야 한다.** 블랙리치에서 굴 대부분에서 보이는 강한 랜드마크는 구체 하나였고, 버섯과 탑은 서로 닮아 한 시간을 헤매게 했다(7장). 소굴의 구역마다 실루엣이나 색이 다른 것 하나를 두고, 큰 굴 어디서나 보이게 한다. 왕관 쓴 놈이 자는 더미, 화덕, 레일과 광차, 궁수 턱이 후보다. **이름은 쓰임으로 붙인다.** 쿠텐베르크의 시장 구역과 직업 거리, UU의 층별 영토처럼 "화덕", "더미", "궁수 턱", "레일"은 근접 음성으로 친구에게 곧바로 전해진다. 지도 없는 협동에서는 이것이 지도의 대신이다(추론).

**기울기가 방향을 준다.** 20 §5의 "가까울수록 시끄럽고 밝다"와 입구로 새어 드는 빛(20 §2.7)은 굴 전체의 나침반이다. UU의 지도가 밝게 본 곳만 그렸듯, 지도가 없는 우리에게는 **플레이어가 들고 다니고 놓고 가는 불이 빵 부스러기**가 된다(추론). 킹덤 컴에서도 위치와 나침반이 없는 것은 어려움 모드이고 NPC에게 길을 물을 수 있으며, 고딕 리메이크는 미니맵을 버렸다(7장, 13장). 지도가 없는 것이 기본이라면 랜드마크는 도전이 아니라 기본 플레이를 버틸 만큼 강해야 한다.

**신호는 거짓말하지 않는다.** 엔데랄의 열리지 않는 문과 가짜 빵은 눈으로 길을 읽는 플레이어를 속였다(7장). 열 수 있어 보이는 것은 모두 열리고(20 §2.8의 보관함 600개가 그렇다), 지나갈 수 있어 보이는 틈은 지나갈 수 있어야 한다. 20 §2.9의 "같은 짓에는 늘 같은 결과"가 공간에도 걸린다.

### 14.4 소리와 울림: 스카이림의 식을 두더지의 바닥으로 옮긴다

스카이림의 소리 항은 움직임(갑옷이 무거울수록 크다) × 달리기 2배 × 시선 막힘 0.3배이고, 거리 제곱으로 줄어 36m에서 0이 된다(5장). 두더지(20 §3.1)는 같은 꼴에 **시선 대신 바닥 재질을 곱하면** 된다. 뛰는 발, 떨어진 짐, 광차, 싸움이 울림을 내고, 흙은 1, 돌바닥과 위층 발판은 0에 가깝게 두면 "돌바닥에서는 누구나 뛴다"(20 §3.1)와 "위층은 두더지에게 안전하다"(20 §5)가 식 하나에서 나온다. 이 값은 화면에 보이지 않는 내부 값이다. 20 §6이 뺀 "소란 숫자"는 보이는 게이지이고, 이것은 두더지가 실제로 느끼는 거리를 정하는 감쇠일 뿐이다. 달리기 배수는 스카이림 2, 오블리비언 1.3이 기준선이다. 팔머는 눈먼 청각 포식자가 곧바로 읽힌다는 것을 보였다("곁에서는 천천히"). "땅이 불룩해지면 움직이지 마라"가 우리 팔머다. **뼈 풍경**은 끌 수 없고 자는 놈을 깨우는 소리 장치다(6장). 고블린이 잠자리 굴(20 §5의 뒷길) 어귀에 훔친 숟가락을 줄에 꿰어 다는 식으로 쓰면 낮의 소굴(20 §2.7, 작은 소리도 들린다)에 맞는다. 공기로 나는 소리라 고블린만 깨우고 두더지는 모른다(제안 후보). 오블리비언의 문턱(−20에 알아채고 −50에야 놓침)은 **빨리 돌아보고 늦게 포기한다**는 뜻이며, 20 §2.11의 20초 수색과 같은 방향이다.

### 14.5 끝맺음: 더미에 손대는 순간이 용언 벽이다

스카이림은 플레이어가 목표에 손대는 순간 보스를 깨운다(3장). 20 §2.1의 제안대로 두목이 장물 더미에서 자면, **더미에 손대는 순간이 용언 벽**이 된다. 보스와 그 싸움을 먼저 정하고 꼭대기를 그 싸움에 맞춰 짓는다는 엘든 링의 요소도 같은 자리에 쓴다(13장). 엘든 링 지하 묘지의 불만은 마지막이 판마다 같으면 방을 아무리 바꿔도 들킨다는 경고다. 20 §5가 판마다 바꾸는 것(더미와 먹이 창고의 자리, 훔쳐 온 물건과 그것을 걸친 놈)과 주인이 바뀌는 왕관(20 §2.1)에 마지막 장면이 포함되므로 이미 맞다. 베데스다의 "고유한 것 하나"는 우리에게는 **판마다 훔쳐 온 물건 하나**다(20 §0, §4).

### 14.6 판마다 바꾸는 층과 고정하는 층

스타필드가 들킨 까닭은 지형과 세력은 바꾸고 쪽지, 시체, 보물 방, 경비는 고정했기 때문이다(10장). 소굴은 반대로 사는 층(누가 무엇을 걸쳤나, 누가 왕관을 썼나, 은닉처가 어디인가)을 바꾸고 벽을 돌려 쓴다. 그래도 손으로 쓴 장면은 되풀이된다. 금 자루를 껴안은 옛 주인의 해골과 줄에 묶인 고블린 벽화(20 §1)는 첫 판에는 이야기이지만 열 번째 판에는 같은 쪽지다. **손으로 쓴 장면은 적게, 깊은 곳에 두고, 나오는 빈도에 상한을 둔다.** 설계 150개가 "네다섯 개"로 느껴진 것이 그 상한이 없을 때의 결과다.

### 14.7 공정: 못생긴 그레이박스를 먼저, 놀이 방식마다 길 하나

베데스다의 순서는 배치(그레이박스) → 게임플레이(적, 순찰, 전리품, 장면, 내비메시) → 빠짐없음 → 아티스트의 조명과 잡동사니 → 다듬기이고, 키트 증명은 1~3주, 그레이박스는 1~4주다(1장, 2장). 20 단계 5 "상자로 만든 광산 전체"가 1패스다. 아우터 월드의 케인은 총, 근접, 과학 무기, 땜장이, 말하기 전에 다 죽이는 캐릭터처럼 놀이 방식마다 시험 경로를 써서 게임을 17번 했다 ([Game Developer, 2019](https://gamedeveloper.com/design/tim-cain-and-leonard-boyarsky-s-design-lessons-from-i-the-outer-worlds-i-)). 소굴은 던져서 따라가기, 은닉처 털기, 두더지 부르기, 왕관 훔치기, 크게 싸우기 길을 하나씩 적어 시드마다 다시 걷는 것이 그 방법이다. 버지스의 "최고의 설계는 끝에 나온다"대로 마지막에 여유를 남긴다.

### 수치 한눈에

| 무엇 | 원 게임 값 | 소굴에서 |
|---|---|---|
| 작은 거점 인원 | 엠버샤드 9명(1구역), 카스스파이어 약 13 + 하그레이븐 | 20 단계 1의 졸개 5는 그 절반 |
| 고블린 굴 하나 | 9~26마리(오블리비언 부족). 주술사에게 가려면 약 10마리를 지난다 | 수십 마리는 선례 위 끝을 넘는다. 모두에게 일과 자리 |
| 궁수 | 부족의 4분의 1~2분의 1, 레벨 목록 3명 중 1명 | 수보다 궁수 자리마다의 시선 |
| 높은 곳 수비 | 그레이무어 바깥 수비의 절반 | 위층 궁수 턱 |
| 대체 못 하는 지도자 | 주술사 1, 다시 나지 않음, 죽으면 부족이 얌전 | 왕관 쓴 놈. 없으면 말릴 놈이 없다 |
| 보물 자리 | 토템은 가장 깊은 곳, 빼앗은 토템은 3분의 2 지점 | 두목이 자는 더미 |
| 시야 거리 | 스카이림 36m에서 0(9m 56%, 18m 25%, 27m 6%), 오블리비언 실내 약 21m | 19 §5.2의 불빛 30m, 어둠 18m. 60m 굴의 반지름 |
| 30m에서 보는 폭 | — | 앞 40°면 약 22m(계산) |
| 막힌 소리 | 스카이림 ×0.3, 오블리비언 ×1.0 | 19 §5.2의 닫힌 문마다 반 |
| 달리기 소리 | 스카이림 ×2, 오블리비언 ×1.3 | 두더지 울림에서 달리기 배수의 기준선 |
| 알아챔과 놓침 | −20에 알아채고, 전투 중에는 −50에야 놓침 | 빨리 돌아보고 늦게 포기 |
| 탐지 주기와 비용 | 0.3초마다 모든 쌍, 30명이면 한 바퀴 약 900번 | 40 + 4명 모든 쌍 약 1,900번, 고블린과 플레이어만 160쌍(계산) |
| 가장 좁은 통로 | 캐릭터 둘의 폭 | 고블린 둘, 고블린과 플레이어가 비켜 간다 |
| 경사 | 30~45° 권장, 60° 한계 | 발판과 비탈 |
| 방과 복도 | 512유닛 약 7.3m, 256유닛 약 3.7m, 넓이는 배수 | 맵 관리자의 키트 넓이 |
| 순찰 | 끝점 512유닛(약 7.3m) 안 도착, 핑퐁이 안 보일 만큼 긴 길, 불을 든다 | 경비의 길에 등불(제안 후보) |
| 일정 단위 | 최소 1시간 | 실제 2분(21 §0). 한 번 머물면 9~13시간 |
| 배회 반경 | 100유닛(약 1.4m) 초과 권장, 맨 밑의 안전장치 | 할 일 고리의 바닥 |
| 함정 신호 | 압력판은 복도 가운데, 맞는 레버는 모퉁이 너머, 뼈 풍경은 끌 수 없음 | 소리 장치는 고블린이 만든 것으로 |
| 되풀이 | 동굴 키트 200회 이상은 통했고, 스타필드 설계 150개는 "네다섯 개" | 벽은 돌려 쓰고 손으로 쓴 장면은 빈도 상한 |

## 15. 연구의 빈 곳

베데스다가 스카이림용으로 쓴 Creation Kit 레벨 디자인 튜토리얼(Layout 1·2, World Hookup, Clutter, Encounters, Lighting, Optimization, Dungeon Wrapup)은 봇 차단으로 읽지 못했다. 던전 하나의 플레이 시간, 방과 전투 수, 버블 다이어그램이나 비트 차트 사용, 고리 출구의 까닭, 스카이림의 Sandbox 패키지 값과 빛 설정값이 모두 거기 있을 가능성이 크다. 적 수는 네 곳(엠버샤드, 그레이무어, 블리크 폴스, 카스스파이어)과 오블리비언 부족을 손으로 센 것이고, 게임 전체의 평균은 없다. 블랙리치의 크기와 팔머 수, 높이 설계의 말, UU의 고블린 영토 배치와 층별 생물 수, Arx 고블린 도시의 배치와 수, 아바우드와 아우터 월드의 야영지와 던전 구조도 찾지 못했다. 폴아웃 4의 수치는 러시아어 제3자 정리로만 읽었다. 굴에서 소리를 길잡이로 쓰는 연구는 이 묶음에 없다. 부정적인 평의 대부분은 포럼과 목록 기사의 검색 요약이다.

## 결론

이 계열의 진짜 기술은 키트도 탐지 식도 아니다. **같은 벽 위에 다른 삶을 얹는 일**이다. 베데스다의 역사에서 공간마다 지은 사람이 늘어난 게임은 칭찬받았고, 그 층을 얇게 하거나 얼린 게임은 욕먹었다. 소굴은 이 층을 사람이 아니라 고블린 사회가 판마다 만들어 낸다. 스타필드는 사는 세력만 바꾸고 그 안의 쪽지, 시체, 보물 방, 경비를 얼렸다. 소굴은 그 안쪽까지, 곧 누가 무엇을 훔쳐 걸쳤고 누가 왕관을 썼고 은닉처가 어디인지를 판마다 바꾼다. 그래서 소굴의 위험은 되풀이에서 **읽힘**으로 옮겨 간다. 카스스파이어처럼 한 놈이 보면 모두가 보는 굴, 블랙리치처럼 닮은 것만 가득한 굴, 오블리비언 부족 전쟁처럼 아무도 보지 못하는 사회가 실패의 세 모양이다.

그러니 소굴을 걸어 볼 때 세 가지를 잰다. 각 궁수 턱에서 세 길 가운데 몇 개가 보이는가. 지도 없이 친구에게 "지금 어디야"에 구역 이름 하나로 답할 수 있는가. 고블린 사회의 규칙마다 머무는 동안 넷 중 누군가의 눈앞에서 한 번은 터지는가. 셋 모두 숫자로 셀 수 있고, 이 계열이 남긴 실패는 모두 이 셋 중 하나에서 났다.
