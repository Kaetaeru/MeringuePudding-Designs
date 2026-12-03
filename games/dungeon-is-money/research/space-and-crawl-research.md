# 멀티플레이 공간과 던전 탐험 흐름 연구

> 작성 2026-12-03 · 상태: 연구 메모와 제안(결정 전)
> 짝 문서: `research/level-design-research.md`(복도와 박자), `research/detection-research.md`(감지), `research/genre-praise-criticism.md`(칭찬과 불만)
> 두 질문으로 나눴다. **A.** 리썰 컴퍼니와 R.E.P.O.처럼 여럿이 함께 다닐 때 공간은 얼마나 넓고 어떻게 쓰여야 하나. **B.** 스카이림과 다크 앤 다커처럼 재미있는 던전 탐험은 어떤 흐름이어야 하나.
> 웹에서 확인한 것은 출처 번호, 디자이너 판단은 **[추론]**.

## A. 여럿이 다니는 공간

### A.1 조사한 것

| 게임 | 공간이 하는 일 | 배울 점 |
|------|-------------|--------|
| **리썰 컴퍼니** | 정문 말고 비상구가 있어, 흩어져서 고철을 더 빨리 모을 수 있다[1]. 비상구 위치를 외우는 것이 실력이다[2]. 저택(맨션)은 더 트여 있어 무언가에게서 도망칠 길이 많다는 평이다[3]. 같은 모양 복도가 고리처럼 돌아 표시를 남기라는 조언이 나온다[4] | **흩어질 이유와 다시 모일 곳**이 함께 있어야 한다. 출구가 둘 이상이면 흩어짐이 전략이 된다 |
| **리썰 컴퍼니 광산(Mineshaft)** | 우리와 가장 닮은 실내다. 동굴이 서로 똑같이 생기고 고리로 돌아 길을 잃는다[5][6]. 지형에 걸리고 물길에서 빠져 죽는 것이 불만이다[5]. 반면 "100시간 만에 처음 불안했다"는 칭찬도 같은 글에 있다[5]. 고철 더미를 표시로 남겨 길을 익힌다[6]. 승강기는 분위기용일 뿐 할 일이 없다는 평[7] | 동굴은 무섭지만 **모두 같은 모양이면 짜증**이다. 수직 이동 장치에는 **할 일**이 있어야 한다 |
| **R.E.P.O.** | 층이 여러 개인 저택에서 카트를 층 사이로 옮길 수 있다[8]. 큰 물건을 옮기기 전에 길을 먼저 걸어 보라는 조언[9], 카트는 주 통로와 방 출입구에서 비켜 두라는 조언[9]. 탈출 지점이 트럭 옆에 하나, 레벨이 오르면 늘어난다[10] | 무거운 것을 나르는 길에는 **넓이와 장애물**이 같이 있어야 한다. 웃음은 좁은 문과 계단에서 난다 |
| **레프트 4 데드** | 네 명이 함께 탈출하는 맵. 감독 AI가 긴장을 맞춘다[11][12]. "거리가 곧 난이도", 잘하는 팀에게는 더 긴 길을 준다[13]. 길을 잃으면 빛을 찾게 했다[13] | **빛이 길을 이끈다.** 위험은 거리로 조절한다 |
| **협동 설계 일반** | 둘 다 막혀야 협력하는 "관문" 유형, 역할을 바꿔 맡을 수 있는 "일" 유형[14]. 4인 협동은 쉽게 혼란스러워진다[15]. 가기는 어렵고 열쇠를 들고 돌아오기는 더 어렵게[16] | 협력이 **필요한** 곳을 일부러 둔다(무거운 문, 함께 드는 물건) |

### A.2 우리 게임의 공간 치수 (제안)

| 공간 | 넓이 | 4명이 할 수 있는 것 | 근거 |
|------|------|-----------------|------|
| 틈 | 폭 1.2m, 높이 1.4m | 한 명씩 기어간다. 싸움 없음. 부피 큰 물건 못 지남 | 레벨 디자인 연구 3.3 |
| 갱도 | 폭 2m, 높이 2~2.4m | 한 줄. 앞 한 명만 베기 없이 싸운다(04 §3.6). 두 명이 부피 큰 물건을 앞뒤로 든다 | 레벨 디자인 연구 |
| 본갱 | 폭 3m | 둘이 나란히. 광차가 지난다 | — |
| 문 | 폭 1.6m | 부피 큰 물건을 혼자 들고 지난다. 둘이 함께 든 물건은 기울여야 지난다(웃음) | R.E.P.O.[8][9] **[추론]** 치수 |
| 작은 방 | 4~6m | 두 명이 일한다(줍기, 해제) | — |
| 전투 그릇 | 8~14m | 넷이 에워싸고 빠진다 | 레벨 디자인 연구 |
| 모이는 곳 | 갈림길마다 6m 넘는 넓은 곳 하나 | 흩어졌다 모인다. 길잡이가 보인다 | 리썰[1][4] |

### A.3 흩어짐과 모임 (제안)

1. **흩어질 이유:** 층마다 물건이 한쪽에 몰리지 않고 가지 둘 이상에 나뉜다. 숨 6분 때문에 둘씩 나누면 더 많이 턴다.
2. **흩어지면 무섭다:** 근접 음성은 거리가 멀면 안 들린다(11 §2). 둘씩 나뉜 짝이 서로 소리를 못 듣는 거리(갈래 끝)에 가장 좋은 물건과 위협 자리를 둔다.
3. **모이는 곳:** 갈림길마다 넓고 길잡이가 있는 곳. 분필 표시가 여기 모인다.
4. **출구 둘:** 1층 입구와 2층 지름길(08 §10.4). 리썰의 비상구처럼 "어느 출구로 나갈지"가 결정이 된다.
5. **함께 해야 하는 곳:** 무거운 쇠창살(08 §5.2, 함께 들면 이점), 둘이 드는 부피 큰 물건, 지름길 빗장(돕기 이점). 혼자 오면 어렵고 둘이면 쉽다.

### A.4 무거운 것을 나르는 길 (제안)

- 수직갱에 **도르래 승강대**를 둔다. 사다리는 부피 큰 물건을 들고 오르지 못한다. 도르래에 물건을 싣고 위에서 누가 감는다(10초, 소리 반경 12m). 리썰의 "할 일 없는 승강기" 불만[7]을 피하고, 나르는 협동을 만든다. **[추론]**
- 금덩이(꿀꺽 미끼)는 도르래에 실을 수 있지만 실은 순간 꿀꺽이 깬다(규칙 그대로). 도르래를 감는 10초가 공포가 된다.
- 계단과 문턱에서 부피 큰 물건이 벽에 걸린다(04 §3.6처럼 물건에도 길이가 있다). 깨지기 쉬운 물건이면 값이 깎인다. 웃음과 욕심의 값. **[추론]**

## B. 재미있는 던전 탐험의 흐름

### B.1 조사한 것

| 게임 | 흐름 | 칭찬 | 불만 | 배울 점 |
|------|------|-----|------|--------|
| **스카이림** | 대부분 한 줄기 길에 짧은 가지가 조금 붙는다[17][18]. 좁게 감긴 통로, 함정과 퍼즐, 끝의 보스 방과 보물[17][19]. 끝에서 입구로 나오는 지름길(앞 연구). 블리크 폴스 무덤은 두 구역을 문으로 잇는 한 줄기다[20] | 좁고 상상력 있는 공간, 매 던전마다 하나씩 있는 퍼즐과 장면[17] | 너무 곧고 단순하다[18]. 고생에 비해 보물이 시시하다[19] | **한 줄기 + 짧은 가지**는 박자를 지키기 좋다. 대신 **끝의 보상이 커야** 하고, 가지마다 작은 이유가 있어야 한다 |
| **다크 앤 다커** | 층마다 내려가는 길(붉은 포털, 계단)과 나가는 길(파란 포털, 고정 계단)이 있다[21]. 묘지 층은 좁고 답답하며 계단과 사다리로 층이 이어진다[22]. 폐허는 5 × 5 격자 구역[23]. 조각 배치가 섞인다[21][24] | 분위기, 긴장, 소리 | 배치가 무작위가 되자 특정 장소를 못 찾는 불만[25] | 나가는 길과 내려가는 길이 **찾을 수 있어야** 한다. 무작위가 "찾을 수 없음"이 되면 안 된다 |
| **리썰 광산** | 승강기로 내려가 광산 갱도 → 동굴 | 긴장, 불안[5] | 동굴이 다 같아 길을 잃음, 물길 사망, 지형 걸림[5][6] | 동굴 구역은 **방마다 다르게**, 물은 피할 수 있게 |

### B.2 우리 던전 흐름 규칙 (제안, 레벨 디자인 연구 5장의 박자 순서도를 보강)

1. **층마다 한 줄기 길 + 가지.** 올라가는 길에서 내려가는 길까지 한 줄기(본갱 또는 금맥)가 있고, 가지는 2~4개, 각 가지 끝에 이유(보관함, 전망, 이야기 방)가 있다. 스카이림의 박자 장점.
2. **가지는 짧고 고리가 된다.** 막다른 가지는 층마다 하나까지. 나머지 가지는 다시 줄기로 돌아오는 고리다. 스카이림의 "너무 곧다"와 리썰 광산의 "미로"를 함께 피한다.
3. **끝의 보상이 크다.** 3층 종착점은 그 층 가치의 절반(08 §9.1). 1·2층도 가장 깊은 가지 끝에 그 층에서 가장 비싼 방을 둔다. 스카이림의 "시시한 보물" 불만을 피한다.
4. **층마다 장면 하나.** 1층 고블린 길목, 2층 금빛 큰 동굴, 3층 두목 방과 뛰는 금덩이. 스카이림의 "던전마다 퍼즐과 장면" 장점.
5. **나가는 길은 늘 찾을 수 있다.** 수직갱은 도르래 소리(삐걱임, 반경 18m)로 어둠 속에서도 방향을 준다. 지름길은 숨어 있지만(08 §10.4) 입구로 가는 길은 늘 줄기를 따라간다. 다크 앤 다커의 "못 찾음" 불만을 피한다.
6. **동굴은 방마다 다르다.** 2층 금맥 동굴의 방은 모양, 크기, 길잡이(금맥 굵기, 물소리, 무너진 바위)가 모두 다르다. 같은 모양 동굴을 두 번 쓰지 않는다. 리썰 광산 불만을 피한다.
7. **물은 피할 수 있다.** 물 고인 방은 돌아가는 길이 있고, 물속은 발소리 두 배(08 §7)일 뿐 빠져 죽지 않는다.
8. **빛이 이끈다.** 벽 횃불은 줄기 위에만, 띄엄띄엄 둔다. 길을 잃으면 빛을 찾는다. 레프트 4 데드의 장점[13].

### B.3 1차 시안에 주는 수정

| 1차 추천 | 수정 |
|---------|------|
| 2층 금맥 동굴(방향 2) | 동굴은 방마다 다르게(B.2-6), 미로처럼 같은 고리를 반복하지 않는다. 줄기는 금맥이 보여 준다 |
| 1층 수직갱 | 사다리 + **도르래 승강대**(A.4). 나르는 협동과 공포 |
| 갈림길 | 갈림길마다 모이는 곳(A.3-3) |
| 출구 | 1층 입구 + 2층 지름길. 어느 출구로 나갈지가 결정 |

## 출처

1. Prima Games, Lethal Company 비상구 위치. https://primagames.com/tips/all-fire-exit-locations-in-lethal-company
2. Game8, Lethal Company 비상구. https://game8.co/games/Lethal-Company/archives/439178
3. Steam 토론, 저택과 시설 비교. https://steamcommunity.com/app/1966720/discussions/0/4034727291141732921
4. Destructoid, Lethal Company 비상구와 저택 길 찾기. https://www.destructoid.com/all-fire-exit-locations-for-every-map-in-lethal-company/
5. Steam 토론, 광산 실내 불만과 긴장. https://steamcommunity.com/app/1966720/discussions/0/4848778527772444478
6. Itemlevel, Lethal Company 광산 가이드. https://itemlevel.net/lethal-company-mineshaft-complete-guide-new-interior-v60/
7. Reddit(redlib) 광산 의견. https://redlib.belloworld.it/r/lethalcompany/comments/1g9afxa/i_want_yall_opinion_on_mineshaft
8. Dot Esports, R.E.P.O. 모든 지도. https://dotesports.com/indies/news/all-maps-in-r-e-p-o
9. Destructoid, R.E.P.O. 돈 버는 팁. https://www.destructoid.com/repo-tips-to-make-money/
10. Dot Esports, R.E.P.O. 탈출하는 법. https://dotesports.com/indies/news/how-to-extract-in-r-e-p-o
11. Michael Booth, Replayable Cooperative Game Design: Left 4 Dead (GDC 2009). https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ReplayableCooperativeGameDesign_Left4Dead.pdf
12. Valve Developer Wiki, Left 4 Dead Design Theory. https://developer.valvesoftware.com/wiki/Left_4_Dead_Design_Theory
13. Prima Games, Chet Faliszek 인터뷰. https://primagames.com/news/interview-valves-chet-faliszek
14. Game Developer, The Four Atoms of Cooperative Video Games. https://gamedeveloper.com/design/the-four-atoms-of-cooperative-video-games
15. Engadget, Ratchet & Clank: All 4 One 미리보기. https://www.engadget.com/2011-04-13-ratchet-and-clank-all-4-one-preview.html
16. Critical Gaming, (P)layered Level Design. https://critical-gaming.squarespace.com/blog/2009/11/11/playered-level-design.html
17. GamesBeat, Embrace the dank: Skyrim does dungeons right. https://gamesbeat.com/olde-skyrim/
18. Game Rant, 엘더스크롤 6 던전. https://gamerant.com/the-elder-scrolls-6-dungeons-oblivions-similar-skyrim-different/
19. TheGamer, 블리크 폴스 무덤 안내. https://www.thegamer.com/skyrim-bleak-falls-barrow-dungeon-guide-enemies-loot-secrets-more/
20. UESP, Bleak Falls Temple. https://content3.m.uesp.net/wiki/Skyrim:Bleak_Falls_Temple
21. Dark and Darker 지도 설명(팬 위키). https://shapes.inc/fandom/dark-and-darker/maps
22. 하울링 묘지 지도 설명(팬 글). https://xc5.baer.com/news/2025/dark-and-darker-howling-crypts-map
23. Gfinity, 다크 앤 다커 폐허 지도. https://www.gfinityesports.com/guides/dark-and-darker-ruins-map
24. MetaBot, 묘지 대화형 지도. https://metabot.gg/en/darkanddarker/map/crypts
25. Gamepressure, 다크 앤 다커 옛 무덤 찾기. https://www.gamepressure.com/newsroom/where-to-find-old-tomb-in-dark-and-darker/z56efd
