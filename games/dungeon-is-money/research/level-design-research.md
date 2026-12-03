# 레벨 디자인 연구: 1인칭 근접 전투 + 협상 + 협동 공포

> 작성 2026-12-03 · 상태: 연구 메모(결정 전) · 짝 시안: 게임 저장소 `docs/previews/level/v2-wage-cave.html`
> 질문: 스카이림식 1인칭 전투와 협상이 함께 돌아가는 협동 공포 게임에서, 던전 공간을 어떻게 짜야 하나. 긴 복도는 어떻게 작용하나.
> 출처는 끝에 있다. 웹 검색으로 확인한 것과, 출처 없이 디자이너 상식으로 적은 것(**[추론]**)을 나눠 적었다.

## 1. 참고한 게임과 배울 점

| 게임 | 공간 구조 | 우리에게 |
|------|---------|---------|
| **스카이림** (베데스다) | 손으로 만든 조각(킷)을 이어 붙인 던전. 디자이너는 먼저 박자와 흐름을 적은 순서도 같은 지도를 그린다[1][2]. 많은 던전이 끝에서 입구 근처로 나오는 지름길을 둔다(왔던 길을 다시 걷지 않게)[3]. 조각 던전은 격자가 드러나 밋밋해 보이기 쉽다[4] | 층마다 **박자 순서도**를 먼저 정하고 조각을 채운다. 숨 6분이 있으니 지름길은 "시간을 버는 보상"이 된다 |
| **다크 앤 다커** | 조각(모듈)의 배치는 판마다 섞이지만 조각 안의 내용은 늘 같아 알아볼 수 있다. 플레이어는 조각 안의 고정 길잡이로 길을 익힌다[5]. 좁은 복도와 큰 석실이 번갈아 나온다. 탈출구(파란 포털, 계단)를 찾는 압박이 있다[6] | 무작위여도 **조각을 외울 수 있게** 한다. 원정을 거듭할수록 "아, 이 방은 광차 무덤이다"를 알아보는 것이 실력이 된다 |
| **리썰 컴퍼니** | 타일을 이어 만든 실내. 구조가 어긋나고 맥락 없는 것이 불안을 만든다[7]. 무작위여도 방 종류마다 규칙이 고정이다[8]. 어둠 속 위협, 웃긴 죽음, 무거운 고철을 들고 정문까지 돌아가는 길이 핵심이다[9] | 공포는 **돌아가는 길**에서 나온다. 들어갈 때보다 나올 때(무겁고, 숨이 짧고, 위협이 깨어난) 공간이 더 무섭게 짠다 |
| **근접 전투 게임 일반** | 전투 공간은 매번 따로 짜지 않고 치수 규칙으로 맞춘다. 허리 높이 벽이 콤보를 끊는 것이 큰 불만이다[10]. 플레이어는 열린 곳이 위험하면 문간으로 물러나 버틴다("문 문제"). 문을 넓힌다고 풀리지 않는다[11]. 기어즈 오브 워는 넓은 전투장(전투 그릇)을 좁은 복도로 잇고, 복도는 가벼운 접전과 분위기에 쓴다[12]. 큰 길은 작은 길의 두 배 폭으로 해 한눈에 구분되게 한다[13] | **치수 규칙**을 먼저 정한다. 문간 버티기는 막지 말고 대가를 준다(아래 3장) |
| **공포 게임 일반** | 긴장을 쌓은 뒤 반드시 풀어 준다. 풀기는 짧고 불완전하게[14][15]. 안전한 방은 숨 돌리는 곳이고, 나서기가 무섭게 만든다. 나중에 안전한 곳을 깨뜨려 놀라게 한다[16][17]. 적 없이도 공간만으로 긴장을 만들 수 있다[18] | 층마다 **긴장 → 풀기** 박자를 지도에 적는다. 코볼드 좌판, 광부 휴게소가 풀기다 |

**[추론] 출처 없이 더한 참고:** Thief와 Dishonored(빛과 그림자가 길이 된다, 길이 여러 갈래라 숨기와 싸우기를 고른다), Kingdom Come(1인칭 칼싸움은 둘러싸이면 진다, 그래서 공간이 곧 전술이다), Deep Rock Galactic(협동 동굴에서 소리와 빛으로 길을 찾는다).

## 2. 우리 게임에서 공간이 하는 일

우리 게임의 한 원정은 이 다섯 가지 결정의 연속이다. 공간은 결정을 **보이게** 해야 한다.

1. **들킬까 말까:** 빛을 든 채 다가가면 들킨다(07 §1.3). 멀리서 상대를 먼저 보는 곳이 있어야 숨기를 고를 수 있다.
2. **싸울까 말할까:** 고블린과 코볼드는 협상한다(07 §3.3). 말을 걸 거리와 시간이 필요하다. 협상이 깨지면(자연 1) 바로 싸움이 된다.
3. **어디서 싸울까:** 4명이 1인칭 근접으로 싸우고 아군 피해가 50%다. 좁은 곳은 한 줄, 넓은 곳은 에워싸기.
4. **얼마나 들고 갈까:** 가방 무게와 부피 큰 물건이 걸음을 늦춘다. 다크맨틀과 꿀꺽이 무게에 걸려 있다.
5. **언제 돌아갈까:** 숨 6분. 돌아가는 길의 거리와 위험이 곧 욕심의 값이다.

## 3. 긴 복도는 어떻게 작용하나

### 3.1 좋은 점

| 작용 | 왜 |
|------|---|
| **다가가기 긴장** | 끝에 불 켜진 방이 보이는 긴 복도는 "저기 뭔가 있다"를 먼저 보여 준다. 숨을지, 말을 걸지, 빛을 끌지 고를 시간이 생긴다 |
| **협상의 무대** | 고블린이 복도 끝을 막고 통행료를 부르는 "길목"이 된다. 이 게임 제목 그대로 **돈으로 길을 산다** |
| **한 줄 협동** | 폭 2m 복도에서는 앞의 한 명만 칼을 휘두를 수 있다. 방패 든 파이터가 앞, 클레릭이 뒤에서 돕는 역할이 저절로 생긴다 |
| **추격** | 클로커와 꿀꺽의 벽은 곧은 길에서 가장 무섭다. 뒤를 돌아보면 따라온다 |
| **욕심의 값** | 무거운 가방을 메고 긴 복도를 되돌아가는 시간이 곧 "너무 많이 들었다"의 벌이다 |
| **소리** | 메아리가 커서 발소리와 웅얼거림이 멀리 간다. 위협의 소리 단서가 잘 들린다 |

### 3.2 나쁜 점

| 작용 | 왜 |
|------|---|
| **지루함** | 빈 복도 10m는 아무 결정도 없는 시간이다. 숨 6분에서 이건 그냥 손해다 |
| **아군 피해 짜증** | 한 줄로 서서 뒤에서 휘두르면 앞사람을 친다. 몇 번이면 웃기지만 매번이면 짜증이다 |
| **문간 버티기** | 플레이어가 복도 입구에 서서 적이 한 명씩 오게 하면 모든 싸움이 같아진다[11] |
| **되돌아가기** | 막다른 긴 복도는 왕복 두 배의 시간이다 |
| **[추론] 칼과 벽** | 좁은 곳에서 가로 베기가 벽에 걸리는지 정해야 한다. 걸리게 하면 찌르기 무기(숏소드, 단검)가 복도에서 유리해져 직업 차이가 생긴다. 안 걸리게 하면 벽을 뚫는 칼이 어색하다 |

### 3.3 그래서 복도 규칙

1. **곧은 구간은 12m까지.** 넘으면 꺾거나 넓어지거나 무언가 놓인다. 예외는 일부러 만든 "다가가기 복도"와 "도망 복도"뿐이다.
2. **모든 복도는 할 일 하나를 가진다:** 길목(협상), 함정, 숨는 틈, 소리 단서, 전리품 하나, 전망(멀리 보기) 중 하나.
3. **폭 세 가지:** 1.2m 틈(싸움 없음, 기어가기, 무거우면 못 지남), 2m 갱도(한 줄 싸움), 3m 본갱(둘이 나란히).
4. **문간 버티기에는 대가를 준다.** 고블린은 복도로 따라오지 않고 방 안에서 활을 쏘거나 다른 길로 돌아온다(날랜 도주, 07 §3.1). 둘레길이 있어 등 뒤에서 나타난다.
5. **막다른 복도는 보상으로 갚는다.** 숨은 보관함이나 비싼 물건이 있어야 들어갈 값이 있다. 대신 다크맨틀이 좋아하는 어두운 구석이다.

## 4. 공간 종류 (치수 규칙)

| 공간 | 크기 | 결정 | 규칙 |
|------|------|-----|------|
| 전투 그릇 | 8~14m, 출입구 2개 이상 | 에워싸기와 빠지기 | 기둥, 광차 같은 엄폐물 2~4개. 허리 높이 벽은 두지 않는다[10]. 한쪽에 높은 곳(바위 턱) |
| 대치 거리 | 다가가는 복도 끝 6~9m | 말할까 싸울까 | 무리의 불(모닥불, 횃불)이 보인다. 바닥에 "넘지 마라" 표식(뼈 토템, 밧줄). 넘으면 경계가 공격으로 바뀐다 |
| 길목 | 복도 중간의 좁은 문, 폭 2m | 통행료를 낼까 | 고블린 2~3이 막는다. 뇌물, 설득, 위협, 싸움. 싸우면 한 줄 싸움 |
| 전망 | 바위 턱, 무너진 천장 위 | 먼저 보기 | 아래 방을 내려다본다. 들키지 않고 무리의 수와 물건을 센다 |
| 풀기 방 | 4~8m | 숨 돌리기 | 벽 횃불이 켜져 있다. 코볼드 좌판, 광부 휴게소. 사냥감 무리가 놓이지 않는다. 나중 원정에서 다크맨틀이나 임프가 여기 앉아 있어 깨뜨릴 수 있다[17] |
| 숨는 틈 | 1 × 1.5m 벽 틈, 광차 뒤 | 위협 피하기 | 빛을 끄고 들어가면 위협이 지나친다. 15m마다 하나 |
| 둘레길 | 층마다 2개 이상 | 앞지르기 | 하나는 기어가는 틈. 무거우면 못 지난다 |
| 지름길 | 안쪽에서만 여는 문, 사다리 | 시간 벌기 | 2층 깊은 곳에서 1층 가까이로. 한 번 열면 그 원정 동안 열린다 |

## 5. 박자 순서도 (스카이림식)

층마다 무작위 배치 전에 **정해진 박자 순서**가 있고, 생성기는 그 칸을 방 조각으로 채운다. 이것이 다크 앤 다커식 "섞이지만 알아보는" 구조다.

- **1층 (안전 → 첫 결정):** 입구 → 광부 휴게소(풀기, 줍기) → 코볼드 좌판(첫 협상) → 본갱 → **고블린 길목**(통행료) → 갈래: 광차 무덤(전투 그릇) / 막다른 갱도(보관함, 다크맨틀) → 둘레길 → 수직갱
- **2층 (길을 잃기 시작):** 수직갱 아래 → 짧은 본갱 끝 → 금맥 동굴 갈림 → **전망**(아래 큰 동굴을 내려다봄) → 금빛 큰 동굴(전투 그릇 또는 대치) → 임프의 판 → 지하수 줄기(소리 길잡이) → **지름길 문**(1층 수직갱 옆으로) → 내려가는 굴
- **3층 (돌 작업장):** 벽 구멍 → 꺼진 대장간 → **다가가기 복도**(끝에 두목 방의 불) → 고블린 두목 방(대치, 통행료 30gp 또는 싸움) → 깊은 작업장(뛰는 금덩이) → **도망 복도**(꿀꺽이 깨면 곧은 길로 밀려온다)

## 6. 생성기에 주는 것 (요약)

1. 층마다 박자 순서도 하나를 고른다(층마다 2~3종을 두고 섞는다).
2. 순서도의 칸마다 맞는 방 조각을 조각 모음에서 고른다. 조각은 손으로 만들고, 안의 길잡이와 소품은 고정이다.
3. 칸 사이 복도는 3.3절 규칙으로 만든다. 길이, 폭, 할 일을 정해 놓는다.
4. 가지(막다른 갱도, 보관함)와 둘레길, 숨는 틈을 덧붙인다.

## 출처

1. Joel Burgess, Nathan Purkeypile, "Modular Level Design for Skyrim", GDC 2013. https://www.slideshare.net/JoelBurgess/gdc2013-kit-buildingfinal
2. Joel Burgess, iterative level design (GDC 2014) 슬라이드. https://www2.slideshare.net/JoelBurgess/3-10gdc2014-iterativeleveldesignprocess · Game Developer 영상 소개 https://gamedeveloper.com/design/video-using-iterative-level-design-to-ship-i-skyrim-i-and-i-fallout-i-
3. 스카이림 던전 지름길에 대한 플레이어 논의(공식 설명 아님). https://gamesbeat.com/olde-skyrim/ · https://lemmy.dormedas.com/post/195284
4. 80.lv, 모듈 킷의 단점. https://80.lv/articles/building-huge-open-worlds-modularity-kits-art-fatigue
5. MetaBot, Dark and Darker 길 찾기 가이드(팬 가이드). https://metabot.gg/en/darkanddarker/guides/map-awareness-and-dungeon-navigation
6. Dark and Darker 지도 설명(팬 위키). https://shapes.inc/fandom/dark-and-darker/maps
7. TV Tropes, Lethal Company. https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/LethalCompany
8. Lethal Company 실내 구조 가이드(팬 가이드, 검증 안 됨). https://dungeonpath.com/posts/lethal-company/interior-layouts-guide/
9. Lethal Company 소개 기사. https://sg.news.yahoo.com/lethal-companys-co-op-horror-182857583.html
10. Game Developer, Level Design for Melee Combat Systems. https://gamedeveloper.com/design/level-design-for-melee-combat-systems
11. Game Developer, The Door Problem of Combat Design. https://gamedeveloper.com/design/the-door-problem-of-combat-design
12. Game Developer, The Art of War: Gears of War. https://www.gamedeveloper.com/design/the-art-of-war-gears-of-war-knock-knock
13. 레벨 디자인 치수 가이드(학생 문서). https://docs.google.com/document/d/1fAlf2MwEFTwePwzbP3try1H0aYa9kpVBHPBkyIq-caY/mobilebasic
14. Game Developer, The Balancing Act of Tension in Horror Game Design. https://www.gamedeveloper.com/design/the-balancing-act-of-tension-in-horror-game-design
15. GameDev.net, How to use pacing and build tension in a horror game. https://gamedev.net/blogs/entry/2274395-how-to-use-pacing-and-build-tension-in-a-horror-game
16. PC Gamer, The art of crafting the perfect videogame safe room. https://www.pcgamer.com/the-art-of-crafting-the-perfect-videogame-safe-room
17. Game Developer, Creating Horror through Level Design. https://gamedeveloper.com/design/creating-horror-through-level-design-tension-jump-scares-and-chase-sequences
18. SMU Guildhall 논문, 적 없이 공간으로 긴장 만들기. https://scholar.smu.edu/guildhall_leveldesign_etds/34
