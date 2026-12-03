# 감지 시스템 연구: 불편함 대신 공포와 즐거움

> 작성 2026-12-03 · 상태: 연구 메모와 제안(결정 전) · 짝 문서: `research/level-design-research.md`
> 질문: 우리 게임의 감지(플레이어가 숨은 것을 찾기, 몬스터가 플레이어를 알아채기)를 어떻게 풀어야 답답하지 않고 무섭고 재미있나.
> 웹에서 확인한 것은 출처 번호, 출처 없이 디자이너 판단으로 적은 것은 **[추론]**.

## 1. 지금 규칙 요약

| 방향 | 지금 규칙 | 문서 |
|------|---------|------|
| 플레이어 → 숨은 것 | 수동 지각이 숨김 DC 이상이면 윤곽선. 못 찾으면 [살피기](지각 판정, 반경 3m, 횟수 제한 없음, 시간과 소리) | 03 §3, 08 §5, §10.4 |
| 몬스터 → 플레이어 (눈) | 정면 120도, 어둠에서도 18m를 본다. 빛을 든 사람은 30m 밖에서도 보인다 | 07 §1.3 |
| 몬스터 → 플레이어 (은신) | 은신 판정 값을 감시자의 수동 지각과 비교. 지면 바로 들킨다. 소리를 내면 감시자 지각 +5 | 04 §5 |
| 몬스터 → 플레이어 (소리) | 소리 반경 안이면 "?" 의심 → 3초 두리번 → 소리 난 곳으로 | 07 §1.3, §1.4 |
| 플레이어가 보는 것 | 사람은 빛 없이 1.5m만 본다. 은신 눈(감김, 반쯤, 뜸) | 08 §6, 13 §3.2 |

## 2. 조사한 게임과 배운 점

| 게임 | 무엇을 하나 | 배울 점 |
|------|-----------|--------|
| **발더스 게이트 3** | 함정은 가까이 가면 저절로 굴리는 지각 판정으로 찾는다[1][2]. 불만: 실패한 굴림이 보여서 "넷이 상자 옆에서 실패했다 = 뭔가 있다"가 되어 숨김이 깨진다[3]. 찾았다는 파란 빛이 너무 짧아 놓친다[4]. 찾은 함정인데 파티가 멈추지 않고 밟는다[5] | 수동 판정은 **굴림을 보이지 않는다**(우리는 이미 그렇다). 찾은 것은 **오래, 모두에게** 보인다. 찾은 순간을 소리와 몸짓으로 크게 알린다 |
| **패스파인더: 의로운 자의 분노** | 수동 지각은 걸으며 저절로 한다[6]. 길 찾기가 함정을 피해 주길 바라는 요구와, 그러면 함정이 의미 없다는 반론이 맞선다[7] | 함정은 플레이어가 **보고 피하는 것**이어야 한다(우리는 0.5초 피하기, 08 §5.5) |
| **Thief, 스플린터 셀** | 1인칭에서는 내가 얼마나 보이는지 알기 어려워 빛 보석을 만들었다[8][9]. 스플린터 셀은 소리 크기도 주변 소음과 비교해 보여 줬다[10]. 경비의 알아챔은 **차오르는 게이지**다. 거리, 어둠, 웅크림이 차오르는 속도를 늦춘다[11]. 시뮬레이션보다 플레이어가 읽을 수 있는 것이 중요하다[11]. 현대 조명은 오히려 읽기 어렵게 만든다[12] | 들킴은 **한순간이 아니라 몇 초에 걸쳐** 오게 한다. 그 사이에 숨을 기회를 준다. 내가 얼마나 밝은지 읽을 수 있게 한다 |
| **에일리언: 아이솔레이션** | AI가 둘이다. 전체 긴장을 맞추는 감독과, 실제로 냄새 맡고 듣는 괴물[13]. 감독은 긴장을 **늘 중간**에 둔다. 계속 최고면 지치고 짜증 나기 때문이다[14]. 공포의 대부분은 소리와 동작 추적기에서 온다. 괴물보다 추적기 삑 소리가 더 무섭다[15][16]. 뛰면 빠르지만 소리가 괴물을 부른다[17] | 공포는 **정보**에서 나온다. 괴물이 안 보여도 들리고 짐작할 수 있어야 한다. 긴장에 **숨 돌릴 틈**을 넣는다 |
| **헌트: 쇼다운** | 까마귀, 쇠사슬, 깨진 유리, 개 같은 **소리 함정**이 지도에 깔려 있다[18]. 소리는 반드시 누군가의 행동에서 나온다. 그래서 소리를 믿을 수 있다[19]. 배경음이 중요한 소리를 덮지 않게 한다[20] | 갱도에 **밟으면 울리는 것**(매달린 쇠사슬, 광석 부스러기, 뼈 풍경)을 둔다. 피하는 것이 실력이고, 누가 건드리면 다 들린다 |
| **리썰 컴퍼니, R.E.P.O.** | 근접 음성과 소리에 반응하는 괴물, 물리 장난이 공포와 웃음을 오간다[21][22]. 귀여워 보이는 괴물이 무섭다[22] | 감지는 **웃긴 사고**를 만들어야 한다. 동료의 비명, 깨진 물건, 엉뚱한 소리가 괴물을 부른다 |
| **비밀과 발견 설계** | 비밀은 단서가 있어야 "운"이 아니라 "영리했다"가 된다[23]. 아주 작은 곳을 정확히 찾게 하는 것은 이미 실패한 설계다(픽셀 찾기)[24]. 보상은 크지 않아도 들인 수고만큼이면 된다[23] | [살피기]를 아무 데나 누르게 하지 말고 **단서가 있는 곳을 살피게** 한다 |

## 3. 지금 규칙에서 답답해질 곳

1. **어둠은 불공평하다.** 사람은 빛 없이 1.5m를 보는데 몬스터는 18m를 본다. 빛을 끄면 내가 못 보고, 켜면 30m에서 들킨다. 정보 없이 맞기만 하면 공포가 아니라 짜증이다(에일리언의 교훈과 반대).
2. **들킴이 한순간이다.** 은신 값과 수동 지각을 한 번 비교해 바로 들킨다. 숨을 기회가 없다. 은신 판정의 주사위가 나쁘면 그 판 내내 나쁘다.
3. **[살피기]를 아무 데나 누르게 된다.** 횟수 제한이 없고 단서가 없으면, 모든 방에서 살피기를 반복하는 일이 된다(픽셀 찾기). 숨 6분이 있어 지루함이 곧 손해다.
4. **찾음을 놓친다.** 윤곽선만으로는 1인칭에서 발밑 함정을 놓치기 쉽다(발더스 게이트 3의 짧은 파란 빛).
5. **내 소리를 모른다.** 소리 반경은 숨은 숫자다. 내가 얼마나 시끄러운지 모르면 들킨 이유를 모른다.
6. **긴장이 쉬지 않는다.** 위협 다섯 종이 각자 규칙대로 움직이면 운에 따라 한 원정 내내 최고 긴장이거나 아무 일도 없다.

## 4. 제안 (결정 전)

### 4.1 들킴은 몇 초에 걸쳐 온다 (알아챔 게이지)

- 몬스터마다 보이지 않는 **알아챔 값**(0~100)이 있다. 플레이어가 시야나 소리 안에 있으면 차오른다.
- 차오르는 속도: 빛을 들었으면 빠르고, 어둠이면 느리다. 가까울수록, 움직일수록, 소리를 낼수록 빠르다. 웅크리고 멈추면 느리다. **은신 판정 값이 높을수록 느리다**(주사위 결과가 한 번에 정하지 않고 속도를 바꾼다).
- 단계마다 보이고 들리는 것:

| 값 | 몬스터가 하는 것 | 플레이어가 아는 법 |
|----|---------------|----------------|
| 0~30 | 그대로 | 없음 |
| 30~60 | 고개를 돌린다, 웅얼거림이 멈춘다 | 웅얼거림이 끊기는 소리. 은신 눈이 반쯤 뜬다 |
| 60~100 | "?" 의심. 그쪽으로 걸어온다 | "?"와 두리번 소리 |
| 100 | 들킴. 경계(협상 가능) 또는 전투 | "!" 소리. 은신 눈이 빨갛게 뜬다 |

- 시야에서 사라지면 천천히 내려간다. 이 시간 동안 숨는 틈에 들어가거나 빛을 덮으면 산다.
- 근거: 스플린터 셀의 차오르는 게이지[11], 에일리언의 소리[15].

### 4.2 어둠 속에서도 정보를 준다

- **몬스터의 눈빛은 어둠에서도 보인다.** 사냥감은 모두 눈빛이 있다(14 §7.2). 빛 없이도 눈빛 두 점이 최대 18m에서 보인다. 몬스터가 나를 보는 거리에서 나도 그 눈을 본다. 공정하고 무섭다.
- 위협은 이 규칙을 어긴다. 되돌이는 눈빛이 없다(이미 그렇다). 그래서 **어둠 속에서 눈빛 없는 무엇인가**가 가장 무섭다.
- **소리:** 모든 사냥감은 쉬지 않고 소리를 낸다(웅얼거림, 발톱, 뼈 덜그럭). 소리는 벽을 지나면 작아진다(07 §1.3과 같은 규칙). 플레이어는 소리로 방향과 거리를 안다.
- 근거: 에일리언의 정보가 주는 공포[15][16], 헌트의 믿을 수 있는 소리[19].

### 4.3 [살피기]는 단서가 있는 곳에서

- 숨은 것 근처에는 **단서**가 있다. 수동 지각이 숨김 DC보다 5 이하로 모자라면 단서만 보인다(윤곽선은 아니다).

| 숨은 것 | 단서 |
|--------|------|
| 함정 | 바닥의 긁힌 자국, 벽의 작은 구멍, 쓰러진 해골, 먼지가 없는 바닥 한 칸 |
| 숨은 보관함 | 벽돌 하나의 색이 다름, 바닥의 동전 하나 |
| 숨은 틈 | 바람에 흔들리는 횃불, 바람 소리(08 §7 숨구멍 바람 3m) |
| 지름길 빗장문 | 쇠 녹물 자국, 문틀 모양의 금 |

- 캐릭터가 한 마디 한다: "여기 뭔가 이상한데." 방향은 알려 주지 않는다. 그다음 [살피기]를 하면 이점이다.
- 단서가 없는 곳의 [살피기]는 그대로 되지만, 거의 늘 헛수고다. 아무 데나 누르는 일이 줄어든다.
- 근거: 단서가 있는 비밀[23], 픽셀 찾기는 실패한 설계[24].

### 4.4 찾은 순간을 크게

- 찾은 숨은 것은 **그 원정 동안** 윤곽선이 남고, 모든 동료에게 보인다(이미 그렇다).
- 찾은 순간: 짧은 소리 하나, 캐릭터가 멈칫하며 한 마디("함정이다!"), 그 사람 머리 위 작은 표시 1초. 근접 음성으로 동료에게도 들린다.
- 발밑 함정은 찾으면 그 자리에서 0.3초 느려진다(밟기 직전에 알아챘다는 몸짓). 멈추지는 않는다.
- 근거: 발더스 게이트 3의 짧은 빛과 멈추지 않는 파티[4][5].

### 4.5 내 소리와 밝기를 읽을 수 있게

- 은신 눈 옆에 작은 **발소리 고리**: 걷기, 뛰기, 웅크리기, 물속에 따라 고리 크기가 바뀐다. 숫자는 없다.
- 내 빛: 덮개 랜턴과 횃불을 들면 화면 가장자리가 따뜻하게 물든다. 어둠이면 가장자리가 검다. 빛 보석을 화면 효과로 바꾼 것이다.
- 근거: Thief 빛 보석[8], 스플린터 셀 소리 비교[10].

### 4.6 소리 함정 (갱도의 경보)

- 품삯 굴 전용 요소(08 §8.3)를 소리 함정으로 쓴다.

| 소리 함정 | 건드리면 | 피하는 법 |
|---------|--------|---------|
| 매달린 쇠사슬 (도르래) | 철렁, 반경 12m | 웅크려 지난다 |
| 광석 부스러기 바닥 | 바삭, 반경 6m (뛰면 9m) | 걸어서 지난다 |
| 고블린 뼈 풍경 | 딸랑, 반경 18m, 고블린 무리가 깬다 | 손으로 잡고 지난다(손재주 없이, 1초) |
| 물웅덩이 | 철벅, 발소리 두 배(08 §7) | 돌아간다 |

- 소리는 반드시 누군가의 행동에서 난다. 그래서 들리면 **누가 지나갔다**는 정보다. 동료, 몬스터, 경쟁 파티 모두.
- 근거: 헌트의 소리 함정[18][19].

### 4.7 긴장을 맞추는 감독 (숨은 규칙)

- 원정마다 보이지 않는 **긴장 값**이 있다. 위협이 가까이 오거나, 전투, 동료가 쓰러지면 오른다.
- 긴장이 오래 높으면 위협이 잠깐 물러난다(불끄개가 다른 층으로, 노름꾼이 판을 접음). 쉬는 틈이 생긴다.
- 긴장이 오래 낮으면 소리 단서가 늘어난다(먼 곳의 쿵 소리, 웅얼거림). 실제 위험은 늘리지 않는다.
- 숨(6분)은 감독이 바꾸지 않는다. 막을 수 없는 꿀꺽도 바꾸지 않는다.
- 근거: 에일리언의 감독이 긴장을 중간에 둔다[13][14].

### 4.8 웃긴 사고를 일부러

- 비명(고함)은 몬스터가 듣는다(이미 그렇다). 그래서 놀란 동료의 비명이 괴물을 부르는 사고가 난다.
- 깨지기 쉬운 물건, 소리 함정, 물웅덩이가 "누구 때문에"를 남긴다. 정산 화면에 "도윤이 쇠사슬을 3번 울렸다" 같은 한 줄을 남긴다(13 §8에 넣을지 결정).
- 근거: 리썰 컴퍼니와 R.E.P.O.의 공포와 웃음[21][22].

## 5. 지금 규칙에서 바뀌는 곳 (제안이 채택되면)

| 문서 | 바뀌는 곳 |
|------|---------|
| 04 §5 은신 | 한 번 비교 → 알아챔 게이지의 차오르는 속도 |
| 07 §1.3 감지 | 게이지 단계, 눈빛 보이는 거리, 사냥감이 늘 내는 소리 |
| 03 §3 살피기 | 단서 규칙, 단서가 있으면 이점 |
| 08 §5, §7, §8.3 | 찾은 순간 연출, 소리 함정 표 |
| 13 §3.2 은신 눈 | 발소리 고리, 빛 가장자리 |
| 새 절 | 긴장 감독 (07 또는 08) |

## 출처

1. bg3.wiki, Trap. https://bg3.wiki/wiki/Trap
2. bg3.wiki, Passive Perception. https://bg3.wiki/wiki/Passive_Perception
3. Steam 토론, BG3 수동 지각과 보이는 실패. https://steamcommunity.com/app/1086940/discussions/0/4034728215971097804
4. Dexerto, BG3 발견 표시가 너무 빨리 사라짐. https://dexerto.com/baldurs-gate/one-baldurs-gate-3-feature-is-so-fast-that-players-miss-it-entirely-2732977
5. Dot Esports, BG3 함정 시스템 불만. https://dotesports.com/baldurs-gate/news/baldurs-gate-3s-frustrating-traps-system-has-players-asking-for-a-simple-fix
6. Pro Game Guides, Wrath of the Righteous 함정 해제. https://progameguides.com/pathfinder-wrath-of-the-righteous/how-to-disarm-traps-in-pathfinder-wrath-of-the-righteous/
7. Steam 토론, Wrath of the Righteous 함정 길 찾기. https://steamcommunity.com/app/1184370/discussions/0/3044985340422692508
8. Game Developer, Thief 은신 시스템(빛 보석). https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system
9. TV Tropes, Visibility Meter. https://tvtropes.org/pmwiki/pmwiki.php/Main/VisibilityMeter
10. Giant Bomb, Stealth. https://giantbomb.com/wiki/Concepts/Stealth
11. GMTK "School of Stealth" 1부 자막. https://amara.org/subtitles/4SwBdOk0E4LH/en/1/download/How%20Stealth%20Game%20Guards%20See%20and%20Hear%20%20School%20of%20Stealth%20Part%201.en.txt · Game Design Skills, Stealth. https://gamedesignskills.com/game-design/stealth/
12. PC Gamer, 클린트 호킹의 현대 조명과 은신. https://pcgamer.com/games/sim/the-director-of-the-best-splinter-cell-game-reckons-that-modern-lighting-engines-are-making-stealth-games-so-much-harder-to-read
13. Game Developer, The Perfect Organism: The AI of Alien: Isolation. https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation
14. Game Developer, Revisiting the AI of Alien: Isolation. https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation
15. TechRadar, Alien Isolation 공포의 기술. https://techradar.com/news/gaming/the-technology-of-fear-how-alien-isolation-will-scare-you-back-to-the-1970s-1267946/2
16. Automaton, 보이지 않을 때 더 무서운 제노모프. https://automaton-media.com/en/reviews/why-alien-isolation-xenomorph-is-far-scarier-when-you-cant-see-it/
17. TechRadar, Alien Isolation 괴물의 지능. https://techradar.com/news/gaming/design-nightmare-just-how-smart-is-alien-isolation-s-monster-1268919
18. PC Gamer, Hunt: Showdown 소리 설계. https://www.pcgamer.com/lets-hear-it-for-hunt-showdowns-incredible-sound-design
19. Superjump, The Thrill of the Hunt. https://www.superjumpmagazine.com/the-thrill-of-the-hunt/
20. Hunt: Showdown 개발 글, 뇌우 기술 설계(2025). https://huntshowdown.com/news/behind-the-storm-technical-design-of-thundershower-in-hunt-showdown
21. PC Gamer, R.E.P.O. 리뷰. https://www.pcgamer.com/games/horror/r-e-p-o-is-my-new-favourite-co-op-horror-game-which-combines-lethal-companys-looting-loop-with-content-warnings-zany-monsters
22. Earlygame, R.E.P.O. 몬스터 가이드. https://earlygame.com/guides/gaming/how-to-handle-every-monster-in-r-e-p-o
23. Bugnet, How to design secrets and hidden areas. https://bugnet.io/blog/how-to-design-secrets-and-hidden-areas
24. TV Tropes, Pixel Hunt. https://tvtropes.org/pmwiki/pmwiki.php/Main/PixelHunt
