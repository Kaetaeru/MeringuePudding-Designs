# 협동 루팅·공포·익스트랙션 경쟁작 기능별 분석 (던전은 돈이다 기준)

> 조사일: 2026-12-01. 대상: Lethal Company, R.E.P.O., Content Warning, PEAK, Deep Rock Galactic, Sea of Thieves, Dark and Darker, Escape from Tarkov(인벤토리·루팅만), Phasmophobia.
> 출처 등급 표기: [공식] 개발사·스토어, [위키] Wikipedia·게임 위키, [언론] 리뷰·뉴스, [가이드] 공략 사이트, [유저] Steam 토론·모드 페이지. 가이드·유저 출처는 버전이 지났을 수 있어 그렇게 표시했다.
> 우리 게임 기준 문서: README, 08 던전, 10 런과 성장, 11 멀티플레이. 각 게임 섹션의 Inferences 끝에 **적용 / 변형 / 회피** 메모를 붙였다.
> Fandom 위키 일부(Lethal Company, Tarkov)는 접속이 막혀(HTTP 402) 검색 스니펫과 다른 출처로 대신했다.

## 1. Lethal Company (Zeekerss, 2023 EA)

### Takeaway
"3일마다 오르는 할당량 + 4칸 손 인벤토리 + 근접 음성 + 소리에 반응하는 몬스터"라는 단순한 규칙 몇 개로 "죽음을 비웃는" 이야기를 만들어 낸 장르의 원형이다. 약점은 호스트 이탈 시 세션 종료, 중간 참여 부재, 공개 로비 치터, 그리고 1년에 가까운 업데이트 공백이다. 이 빈자리 상당 부분을 모드가 메웠다.

### Cited Findings

**코어 루프·할당량·런 종료**
- 1~4인 1인칭 협동. 2023-10-23 Steam 얼리 액세스, Unity 엔진, 1인 개발자 Zeekerss. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]
- 3일 주기가 끝날 때 폐품(scrap)을 팔아 할당량(profit quota)을 채워야 한다. 주기마다 목표가 오르고, 못 채우면 우주로 방출되어 게임 오버다. 폐품은 회사 위성 71-Gordion에서 팔아 크레딧을 받는다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]
- 첫 할당량은 항상 130이고, 증가폭은 2차 함수라서 회차가 갈수록 더 크게 오른다(정확한 계수는 원문 미확인). — [Lethal Company Fandom 위키 검색 스니펫](https://lethal-company.fandom.com/wiki/Profit_Quota) [위키]
- 회사 매입률: 할당량 마감일(남은 0일)에 팔면 100%이고, 그 전에는 낮다. 터미널의 Moons 화면에서 "Buying at x%"로 확인한다. 마감 전 비율은 가이드마다 다르다(2일 전 53%·1일 전 77% vs 첫날 30%·둘째 날 77%). 팔지 않은 폐품을 배에 오래 들고 있을수록 전멸로 잃을 위험이 커진다. — [Dot Esports](https://dotesports.com/indies/guides/how-to-sell-scrap-and-items-in-lethal-company); [Prima Games](https://primagames.com/tips/how-to-sell-scrap-items-in-lethal-company) [가이드, 수치 불일치]
- 배가 위성을 떠날 때 배 안에 살아 있는 플레이어가 하나도 없으면 모은 폐품을 전부 잃는다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]

**루팅·운반**
- 폐품은 4칸에 든다. Tab으로 여는 장비 칸을 쓰면 5칸이다. 양손 물건을 들면 사다리를 못 오르고 다른 물건도 못 줍는다. 가장 비싼 폐품은 금전등록기, 벌집, 금괴, Zed-Dog다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]
- v80 보도에서 새 utility slot이 언급됐다(위 장비 칸과 같은 것으로 보인다). — [Icy Veins](https://wp-prod.icy-veins.com/?p=129445) [언론]

**근접 음성·통신**
- 근접 음성과 근접 텍스트 채팅을 쓴다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]
- 음성은 기본 내장이고 거리로 제한된다. 워키토키로 범위를 늘린다. 계속 대화하려면 붙어 있어야 한다. 이것이 바이럴 요인으로 꼽혔다. — [PushToTalk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies) [언론]
- 리뷰어들은 근접 음성의 오디오 믹싱을 칭찬했다. 플레이어 목소리가 있는 방에 맞게 울린다. — [PC Gamer](https://www.pcgamer.com/lethal-companys-co-op-horror-comedy-is-like-phasmophobia-but-immediately-more-chaotic-and-deadly) [언론]
- 워키토키를 슬롯 없이 모두에게 줘야 하느냐는 토론이 있다. 무전 공백(dead air)이 긴장의 일부라는 반론, 그리고 "핵심은 워키토키를 꺼내는 게 아니라 배에 남아 안의 사람과 소통할 사람을 두는 것"이라는 의견이 나왔다. — [Steam 토론](https://steamcommunity.com/app/1966720/discussions/0/4034727918503359594) [유저]

**목소리를 듣는 몬스터**
- Eyeless Dog는 플레이어 음성 채팅을 듣고 반응한다. 큰 소리를 내면 공격적으로 사냥한다. 대부분의 다른 몬스터는 말소리에 신경 쓰지 않는다. 발소리도 소리로 감지한다. — [GameRevolution](https://www.gamerevolution.com/guides/956348-lethal-company-can-monster-hear-talking-speaking-mic); [The Nerd Stash](https://thenerdstash.com/can-monsters-hear-you-in-lethal-company-answered) [가이드]
- 일부 마이크는 배경 소음 때문에 Eyeless Dog 근처에서 불리하다는 유저 불만이 있다(메커니즘은 미확인). 가이드는 마이크 문제 때문에 PTT를 권한다. — [GameRevolution](https://www.gamerevolution.com/guides/956348-lethal-company-can-monster-hear-talking-speaking-mic) [가이드/유저]
- 몬스터 예: Jester는 특히 위험하다. Spore Lizard, Backwater Gunkfish, Hoarding Bug는 건드리기 전까지 수동적이다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]

**죽음·관전**
- 바닐라에서 죽은 플레이어는 별도 음성 채널에 있다. 죽은 사람끼리는 들리고 산 사람은 못 듣는다. 죽은 상태에서 PTT가 안 된다는 보고도 있다. — [Steam 토론](https://steamcommunity.com/app/1966720/discussions/0/4034727918503359594) [유저]
- 모드가 빈자리를 메웠다. SpectatorChat은 죽은 사람에게 텍스트 채팅을 주고, LethalSpectator는 말하는 사람 쪽으로 관전 카메라를 옮긴다. Enhanced Spectator는 관전자 음성에 위치감을 준다. — [Thunderstore SpectatorChat](https://thunderstore.io/c/lethal-company/p/Kaguya/SpectatorChat/changelog); [LethalSpectator](https://thunderstore.io/c/lethal-company/p/gugger/LethalSpectator/); [Enhanced Spectator](https://thunderstore.io/c/lethal-company/p/Aueser/EnhancedSpectator/) [유저]

**호스트·로비**
- 호스트가 나가면 세션이 모두에게 끝난다. 유저들은 Unity NGO 네트워킹이 호스트 이전을 지원하지 않기 때문이라고 본다(공식 발표는 아님). — [Steam 토론](https://steamcommunity.com/app/1966720/discussions/0/4038103682226821807/?l=dutch); [Unity 포럼: Relay 위 호스트 이전](https://discussions.unity.com/t/does-anyone-figured-out-how-to-implement-host-migration-on-relay/936075) [유저]
- 중간 참여는 바닐라에 없고 LobbyControl, LateCompany 같은 모드가 맡는다. 공개 로비 목록에 오류 로비가 남는 문제도 있다. — [Thunderstore LobbyControl](https://thunderstore.io/c/lethal-company/p/mattymatty/LobbyControl/) [유저]
- 공개 로비에서 하루에 치터 5명쯤을 만났다는 보고(돈 추가, 투명화)가 있다. 트롤이 더 문제라는 의견, 친구 전용 로비에는 치터가 못 들어온다는 의견도 있다. — [Steam 토론](https://steamcommunity.com/app/1966720/discussions/0/4038103682226821807/?l=dutch) [유저]

**업데이트·가격·성과·평가**
- v70은 2025-06, v80은 2026-03-30 베타로 나왔고 2026-04-05 무렵 정식 배포됐다. 숲 위성 March 리워크, 신규 생물 3종, Kidnapper Fox 복귀가 들어갔다. Zeekerss는 다음 v85를 "콘텐츠 중심"으로 예고했다(일정 미정). — [GamesRadar](https://www.gamesradar.com/games/horror/after-nearly-1-year-viral-steam-horror-hit-lethal-company-is-back-with-another-big-update-boasting-3-new-creatures-that-are-sure-to-leave-my-pals-and-me-screaming/); [Automaton](https://automaton-media.com/articles/newsjp/20260331-433699/); [Patched.gg](https://patched.gg/games/lethal-company/version-80-the-blooming-update); [Icy Veins](https://wp-prod.icy-veins.com/?p=129445) [언론]
- 가격은 약 $10이다. 리뷰 수 기반(Boxleiter) 추정으로 1,000만 장 이상, 매출 1억 달러 이상이다. 동시접속은 출시일 약 611명, 1주 뒤 3,200명, 2주 뒤 12,220명, 3주 뒤 43,268명으로 입소문을 타고 늘었다. — [PushToTalk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies) [언론, 추정치]
- 2023년 11월 동접 10만 명을 넘었다. Golden Joystick 최우수 얼리 액세스, Streamer Awards 올해의 스트림 게임을 받았다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]
- Zeekerss: "Lethal Company는 사실 죽음을 비웃는 게임이다." Forest Willard(Among Us)는 "겨우 작동할 만큼의 인디 잔버그"가 결함을 웃음으로 바꾼다고 말했다. 게임이 "이야기를 만드는 상호작용 시스템"이라는 점이 입소문의 이유로 꼽혔다. — [PushToTalk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies) [언론]
- Zeekerss는 업데이트가 "외계 동물원에 침입해 동물들을 다 풀어 준 느낌"이기를 바란다. — [Wikipedia](https://en.wikipedia.org/wiki/Lethal_Company) [위키]

### Inferences
- 할당량이 주기마다 2차 함수로 오르는 구조는 우리 입장료 1.15^n 복리와 기능이 같다. "언젠가는 반드시 끝난다"를 보장한다. LC는 3일 주기 안에 "언제 팔까"(매입률)라는 두 번째 결정 층을 둔다. 우리는 그 자리를 감정(INT)과 흥정(CHA)이 맡는다.
- LC가 목소리를 듣는 몬스터를 사실상 Eyeless Dog 하나로 제한한 것은 친구끼리 떠드는 재미를 지키는 장치로 보인다. 우리는 모든 몬스터가 목소리 소음을 듣는다(11 멀티플레이 2.2절). 장르 기준선보다 훨씬 엄격하다.
- 죽은 사람끼리만 들리는 채널은 LC와 우리가 같다. 다만 LC 커뮤니티가 관전 모드를 여럿 만든 것은 "죽은 뒤 할 일이 없다"는 수요가 있다는 신호다.
- **적용:** 방 크기에 따른 음성 잔향을 넣는다(우리 문서에는 벽 50%, 문 30% 감쇠만 있다). 리뷰가 직접 칭찬한 포인트다. 할당량 실패 = 전체 초기화라는 짧고 명확한 런 종료도 가져온다(우리 파산 규칙과 같은 방향).
- **적용:** "배에 남는 사람" 역할. LC에서는 터미널을 맡아 남는 사람이 전략이 된다. 우리도 부분 입장(10장 7.1절)으로 여관에 남은 사람이 관전만 하지 말고 할 일이 있으면 좋다. 예를 들어 정보상과 대화해 던전 단서를 전달한다.
- **변형:** 목소리 듣기는 몬스터마다 다르게 둔다. "목소리에 특히 예민한" 몬스터 1~2종을 정해 그 몬스터의 한 줄 규칙("이 녀석 앞에서는 말하지 마")으로 가르친다. 나머지는 경계나 추적 상태에서만, 또는 고함에만 반응하게 한다. 이 안을 플레이테스트 비교 대상으로 둔다.
- **변형:** 원거리 통신이 MVP에 없는 것은 LC의 무전 공백 긴장과 같은 효과를 노린 것이다. 다만 LC도 워키토키를 사서 쓸 수는 있다. SRD 캔트립 Message나 주문 Sending을 원거리 통신 수단(유료, 소음 발생)으로 두면 D&D 규칙 안에서 같은 효과를 낸다.
- **회피:** 호스트 이탈 = 세션 종료, 중간 참여 없음, 공개 로비 치터. 우리 문서의 호스트 넘기기와 여관 단계 참여, 친구 초대 전용은 LC의 주요 불만을 피해 간다. 업데이트 공백(v70→v80 약 10개월)도 피한다.

### Gaps
- 바닐라 할당량 공식의 정확한 계수(증가폭 기본값, 난수 곡선), 초과 달성 보너스(overtime) 공식: Fandom 접속 불가로 확인하지 못했다.
- 마감 전 매입률의 실제 일정: 가이드끼리 수치가 다르다.
- 개발자가 직접 설명한 근접 음성이나 죽은 사람 음성 설계 의도: 인터뷰를 찾지 못했다.
- Coil-Head(보면 멈춤), Bracken(보면 물러남), Hoarding Bug(폐품 훔침) 같은 "몬스터당 한 규칙" 사례는 널리 알려져 있지만 이번 조사에서 출처를 확보하지 못했다.
- 현재(v80 이후) 중간 참여나 공개 로비 사양이 바뀌었는지는 확인하지 못했다.

## 2. R.E.P.O. (semiwork, 2025 EA)

### Takeaway
LC의 회수 루프에 "물리로 들어 나르는 깨지기 쉬운 귀중품"을 더해 슬랩스틱을 만들었다. 부딪히면 가치가 즉시 떨어지는 규칙 하나가 웃음과 긴장의 핵심이다. 0.3.0 Monster 업데이트부터 죽은 플레이어가 머리로 말하고 움직일 수 있어 관전 지루함을 크게 줄였다. 주요 불만은 맵 반복, 깊이 부족, 솔로 난이도, 0.4 이후 진행·난이도 조정이다.

### Cited Findings

**코어 루프·런 종료·메타**
- 최대 6인 온라인 협동이다. 2025-02-26 Steam 얼리 액세스, Unity, 스웨덴 스튜디오 semiwork가 직접 퍼블리싱한다. — [Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.) [위키]
- 귀중품과 "웃긴 물건"을 찾아 추출 지점(extraction point)으로 가져간다. 추출 지점마다 채워야 할 할당량이 있고, 다 채우면 트럭으로 탈출한다. 수입 화폐는 SURPLUS다. 레벨 사이의 Service Station에서 영구 업그레이드, 무기, 폭발물, 도구, 체력과 에너지를 산다. 레이아웃은 모듈식 무작위다. — [Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.) [위키]
- 레벨이 갈수록 생성과 적이 어려워진다. 이를 상쇄하려고 캐릭터를 영구 업그레이드한다. — [IIT TechNews 비교 기사](https://technews.iit.edu/?p=966) [언론]

**루팅·운반·가치**
- 물건을 거칠게 다루면 깨지거나 손상되어 가치가 떨어진다. — [Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.) [위키]
- 추출 지점 안에서는 귀중품이 보호되지만, 몬스터는 C.A.R.T.(카트)나 추출 지점 위의 귀중품도 손상시킬 수 있다. Animal과 Gnome은 일부러 귀중품을 노린다. — [Dot Esports](https://dotesports.com/indies/news/how-to-extract-in-r-e-p-o) [가이드]
- Cursed Doll은 피해를 줄 수 있고 만질수록 가치가 떨어진다. — [Dot Esports 귀중품 목록](https://vip-develop.dotesports.com/?p=1522275) [가이드]
- 손상으로 잃은 가치를 가리는 모드(ObfuscatedValues)가 있다. 바닐라에서는 손실액이 보인다는 뜻이다. — [Thunderstore](https://thunderstore.io/c/repo/p/OrigamiCoder/ObfuscatedValues/) [유저]
- 현장에서 죽으면 운반하던 것을 잃는다. 가이드는 "들 수 있는 만큼만, 욕심내지 말라"고 권한다. — [Sportskeeda](https://www.sportskeeda.com/esports/all-valuable-items-repo) [가이드]

**죽음·머리·부활**
- 동료가 죽은 플레이어의 머리를 추출 지점으로 가져가고 할당량까지 채워야 부활한다. 실패하면 다음 라운드나 팀 전멸까지 기다린다. — [GamesRadar](https://gamesradar.com/games/horror/repo-revive) [가이드]
- v0.3.0 Monster 업데이트(2025-10-30): 적 10종, "tumble-grab" 메커니즘, 귀중품 54종을 추가했다. 죽은 뒤에도 잘린 머리로 말하고 움직이는 기능이 들어갔다. 새 적 Head Grabber는 죽은 플레이어의 머리를 훔치면 훨씬 빠르고 위험해진다. — [Destructoid](https://www.destructoid.com/r-e-p-o-v0-3-0-monster-update-full-patch-notes-listed/); [Game*Spark](https://www.gamespark.jp/article/2025/10/31/158968.html); [Automaton](https://automaton-media.com/articles/newsjp/coop-horror-20251031-364236/) [언론]
- 머리는 충전되면 E로 조종해 맵을 돌아다닐 수 있다. Death Head Battery 업그레이드로 조종 시간이 늘어난다. 머리의 목소리도 근접 음성 규칙을 따른다. 시끄러운 머리에는 Huntsman 같은 몬스터가 꼬인다. — [GamerBlurb](https://gamerblurb.com/articles/repo-how-to-move-when-dead-death-head-guide); [Destructoid](https://www.destructoid.com/how-does-death-head-battery-work-in-r-e-p-o) [가이드]
- 커뮤니티 모드 DeadVoiceChat은 "죽은 사람이 산 사람을 듣기", "산 사람이 죽은 사람을 듣기", 관전자 격리, 거리 감쇠 같은 옵션을 준다. — [Thunderstore](https://thunderstore.io/c/repo/p/3udahcoolteam/DeadVoiceChat/v/3.0.2/) [유저]

**음성**
- 가이드에 따르면 근처 몬스터는 근접 음성의 말소리를 듣는다. 물건 깨지는 소리와 무거운 발소리도 끌어들인다. 속삭여도 소용없다는 주장도 있다(단일 출처, 공식 확인 없음). — [GamerBlurb](https://gamerblurb.com/articles/repo-can-monsters-hear-you) [가이드]
- 게임 안에 워키토키 아이템이 있다(사용법 가이드 존재). — [Destructoid](https://www.destructoid.com/how-to-use-the-walkie-talkie-in-r-e-p-o/) [가이드]

**업데이트·가격·성과·평가**
- 0.4.0(2026-05-07): 코스메틱 시스템, 상점 개편, 레이싱 모드, 신규 아이템을 넣었다. — [Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.) [위키]
- 0.4.2(2026-05-13): 탈것 조작 수정, 저장 백업을 추가했다. 0.4.3(2026-05-16): 아이템 밸런스를 조정했다. — [17173](https://news.17173.com/content/05132026/071107480.shtml); [17173](https://news.17173.com/content/05162026/072116995.shtml) [언론]
- 0.5.0 Sunstone 업데이트(2026-10-29, 네 번째 대형 업데이트): 새 맵 Sunstone Valley Resort, 적 Pony, 게임패드 지원, 21개 언어, 코스메틱 10종을 추가했다. — [PlayNews](https://www.playnews.gg/en/updates/r-e-p-o-sunstone-update-new-sunstone-valley-resort-map-pony-enemy-and-gamepad-support) [언론, 공식 패치노트 미대조]
- 업데이트 직후 동접이 오랜만의 최고치로 올랐고 Steam 평가는 96% 긍정이다. — [Mein-MMO](https://mein-mmo.de/en/hit-on-steam-is-at-96-percent-positive-now-has-as-many-players-as-it-hasnt-in-a-long-time-thanks-to-a-new-update,1566802/) [언론]
- Steam 가격은 $9.99다. 개발자 Pontus Sundström: "F2P로 바꿀 계획은 없다. 소액결제나 돈으로 사는 코스메틱을 넣고 싶지 않다." — [Steambase](https://steambase.io/games/repo/info); [GamesRadar](https://gamesradar.com/games/co-op/repo-dev-says-there-are-no-plans-to-make-the-game-free-to-play-because-we-dont-want-to-add-microtransactions-or-have-cosmetics-that-you-buy) [언론]
- 2025-03-11 기준 활성 플레이어 14.5만 명. 2025-03-11~18 주간 Steam 최고 매출 유료 게임(전체 2위, 1위는 CS2). Golden Joystick 최우수 얼리 액세스(2025-11-20). Switch 2판은 2027년 예정. — [Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.) [위키]
- 시작은 저택을 청소하는 싱글플레이 게임이었다(쫓아오는 머리 달린 적 포함). LC에서 영감을 받은 것은 아니라고 한다. 첫 게임에 6년을 쓰고도 잘 팔리지 않아 "이번엔 빨리 실패하자"는 태도로 만들었다. — [PC Gamer](https://pcgamer.com/games/horror/repo-dev-says-it-wasnt-actually-inspired-by-lethal-company-and-started-as-a-singleplayer-cleaning-game-it-was-nice-but-far-from-what-repo-is-now); [PC Gamer](https://www.pcgamer.com/games/horror/lets-just-fail-quickly-this-time-semiwork-took-a-big-risk-on-repo-after-its-first-game-took-6-years-to-make-and-didnt-sell-very-well) [언론]
- Zeekerss(LC 개발자)는 R.E.P.O.가 "공포 게임 중 가장 웃긴 목표"를 가졌다고 말했다. — [GamesRadar](https://www.gamesradar.com/games/horror/lethal-company-creator-shouts-out-another-viral-co-op-hit-that-already-has-28-000-steam-reviews-says-it-has-the-most-funny-objective-for-a-horror-game) [언론]
- 불만: 맵과 미션이 반복되고 깊이가 부족하다. 솔로가 어렵고, 인위적인 고난이도와 버그, 물리 문제가 있다(AI 요약 출처). "맵 3개, 적 다양성 부족으로 LC만큼 재플레이 가치가 없다"는 Steam 리뷰가 있다. 한 평론가는 0.4 이후 진행과 난이도 문제로 추천을 철회했다. — [Vaporlens 요약](https://vaporlens.app/app/3241660/r_e_p_o); [OpenCritic(Glit)](https://opencritic.com/glit/review/18190/r-e-p-o-) [유저 요약, 약한 근거]

### Inferences
- R.E.P.O.의 웃음은 "물리 + 가치 손실 표시"에서 나온다. 우리 문서에는 물리 들기·던지기와 유리 깨짐이 있지만 "부딪히면 값이 떨어지고 그 금액이 바로 보인다"는 규칙은 없다. 우리는 이미 피해 숫자를 화면에 띄우므로(README 2장) 같은 UI 문법으로 붙일 수 있다.
- 죽은 사람에게 머리라는 "약한 몸"을 준 것은 관전 지루함 해소와 부활 운반 미션을 한 번에 해결한다. 우리 시체 끌기(150lb) 규칙과 신전 부활(마을)은 이와 비슷한 동기를 가지고 있지만, 던전 안에서 죽은 사람이 할 수 있는 일이 없다.
- 맵 반복 불만은 "모든 굴이 같은 에셋을 돌려 쓴다"는 우리 원칙(08 던전 1장)에 직접적인 위험 신호다.
- **적용:** 깨지는 귀중품의 가치 손실과 즉시 표시. "−3gp" 같은 손실 숫자를 띄우고 금액이 클수록 소리를 크게 한다. 추출 지점 안은 안전 구역으로 두되, 탐욕형 몬스터(Animal, Gnome에 해당)는 짐을 노린다. 우리 고블린의 "떨어진 가방 훔치기"와 같은 계열이다.
- **적용:** 가격 $9.99 수준, 소액결제 없음. 코스메틱은 게임 안 화폐로만 산다.
- **변형:** 죽은 뒤 행동권. 우리 규칙(죽은 사람끼리만 들림)은 유지하되, 시체와 대화 주문 외에 아주 약한 개입 수단을 준다. 예를 들어 죽은 사람이 시체 위치에 "유령 불빛"을 켜서 동료가 시체(가방)를 찾게 돕는다. R.E.P.O.는 머리의 소음이 몬스터를 부른다는 위험까지 붙였다.
- **변형:** 부활을 마을 신전 비용만으로 두지 말고, 시체를 입구나 종착점 귀환으로 가지고 나오면 부활비를 깎아 준다. 머리를 들고 추출 지점으로 가는 R.E.P.O.의 운반 미션 구조를 경제로 옮긴 것이다.
- **회피:** 맵 반복. 굴마다 조명, 특수 템플릿, 환경 규칙만으로는 부족할 수 있다. 굴마다 "보기만 해도 다른" 시각 요소를 최소 2~3개 확보해야 한다. 0.4 같은 진행·난이도 일괄 조정은 기존 플레이어의 반발을 부를 수 있다.

### Gaps
- 공식 패치노트 원문(특히 0.3.0 죽은 머리 기능의 정확한 규칙, 0.5.0 세부)은 직접 대조하지 못했다.
- 업그레이드가 팀 공유인지 개인인지, 호스트 저장 방식, 호스트 이전이나 중간 참여 지원 여부는 출처를 찾지 못했다.
- 몬스터가 목소리를 듣는지, 어느 음량에서 듣는지에 대한 공식 확인이 없다(가이드 하나뿐).
- 가치 손실 공식(충격량 대비 % 감소)은 확인하지 못했다.

## 3. Content Warning (Landfall, 2024)

### Takeaway
"친구가 무서운 일을 당하는 장면을 찍어 조회수로 돈을 번다"는 목표 하나로 공포를 콘텐츠로 바꿨다. 출시 24시간 무료 배포로 620만 명이 받아 가는 바이럴 실험에 성공했지만, 재플레이성이 약하다는 평이 지배적이다.

### Cited Findings
- 최대 4인 1인칭 협동이다. 다이빙 벨로 지하 폐허 "Old World"에 내려가 몬스터를 촬영하고 SpöökTube에 올린다. 조회수와 광고 수익은 몬스터의 위험도, 화면에 얼마나 크게 잡혔는지, 플레이어와의 상호작용에 따라 오른다. — [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning_(video_game)) [위키]
- 3일 안에 조회수 할당량을 채워야 한다. 하루에 한 번 잠수하고, 녹화본은 한 번만 올릴 수 있다. 실패하면 게임이 끝나고 장비와 돈을 잃으며, 할당량은 시작값으로 돌아간다. — [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning_(video_game)) [위키]
- 산소는 Old World에서 약 500초 동안 줄고, 다이빙 벨 안에서는 멈춘다. Defibrillator로 쓰러진 동료를 되살린다. Old World에 두고 온 물건은 영구히 사라진다. 스폰서 과제를 끝내면 Metacoin을 받아 섬 꾸미기와 모자 같은 코스메틱을 산다. — [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning_(video_game)) [위키]
- 죽으면 카메라가 시체에 떨어진다. 동료가 회수해 마지막 클립을 쓸 수 있다. 친구가 죽는 장면이 조회수를 많이 끈다. — [Dot Esports](https://dotesports.com/content-warning/news/how-to-get-more-views-in-content-warning); [Insider Gaming](https://insider-gaming.com/content-warning-how-to-get-more-views-guide/) [가이드]
- 전멸해도 카메라를 회수할 수 있다. 시체를 찍으면 소폭 보너스가 있을 수 있다(작성자도 확신하지 못함). — [Steam 토론](https://steamcommunity.com/app/2881650/discussions/0/4416425212223739968) [유저]
- Steam 소개 문구: "친구들이 무서운 일을 하는 걸 찍어 SpöökTube 스타가 되자! (혼자 가지 말 것을 강력히 권고)". — [Steam](https://store.steampowered.com/app/2881650) [공식]
- 개발자 5명이 2024년 2~4월 서울의 사내 게임잼에서 주로 만들었다. 2024-04-01 출시 후 24시간 무료였다. 약 620만 명이 받아 갔고, 24시간 안에 동접 20만 명을 넘었다. 2024년 4월 중순까지 유료 판매 100만 장. — [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning_(video_game)) [위키]
- 2024년 5월 업데이트로 몬스터가 32종이 됐다. 2025년 11월 업데이트로 도전과제 48개, 로비 코드, 최적화가 들어갔다. 2026-04-01 콘솔판 출시(크로스플레이). — [Wikipedia](https://en.wikipedia.org/wiki/Content_Warning_(video_game)) [위키]
- 불만: 재플레이성이 부족하고 맵이 제한적이다. "재밌는 친구 없이는 남는 게 적다", "오래 남는 인상이 없다"는 평이 있다. 클리어 시간은 약 4시간이다. 반론으로, 매일 다른 몬스터가 나와서 재플레이성이 생긴다는 의견도 있다. — [eXputer](https://exputer.com/reviews/content-warning/); [OpenCritic](https://opencritic.com/game/16564/content-warning); [Game8](https://game8.co/articles/reviews/content-warning-review); [Gaming.net](https://www.gaming.net/reviews/content-warning-review-pc/) [언론]

### Inferences
- "숫자 없는 시간 제한(산소) + 안전 공간에서 멈춤"은 우리 숨(숫자 타이머 없음, 소리·빛 신호)과 같은 계열이다. CW는 다이빙 벨이라는 명확한 안전지대를 뒀다.
- 친구의 죽음을 그 자체로 보상(조회수)으로 만든 구조는 "죽음 = 손실"인 우리 게임과 반대지만, 기록 화면(10장 7.3절)의 아군 오사, 죽은 횟수 기록과 정신이 같다.
- **적용:** 출시 마케팅 실험. 무료 기간이나 친구 패스(1장 구매로 친구 초대)처럼 진입 장벽을 낮추는 장치를 검토한다. 친구 초대가 필수인 우리 구조와 특히 잘 맞는다.
- **적용:** 로비 코드. 우리 초대 코드와 같다. CW도 출시 1년 반 뒤에야 넣었으니 처음부터 넣어야 한다.
- **변형:** "웃긴 순간 자동 포착". 자연 1, 아군 오사, 숨에 삼켜지는 순간 같은 사건을 런 기록 화면에 스냅샷으로 남겨 공유하게 한다(CW의 .webm 저장 기능에 대응).
- **회피:** 4시간이면 끝나는 얕은 콘텐츠. 우리 파산까지 이어지는 런, 런을 넘는 이야기 단계, 3티어 굴은 이 문제를 겨냥한다. 단, 굴 3개뿐인 MVP는 CW와 같은 비판을 받을 수 있다.

### Gaps
- SpöökTube 조회수 공식, 몬스터별 가중치: 공식 문서가 없다.
- 근접 음성 여부와 사양, 죽은 플레이어 음성 규칙: 이번 조사에서 확인하지 못했다(Wikipedia에 언급 없음).
- 현재 가격(출시가 $7.99로 알려졌으나 출처 미확보).

## 4. PEAK (Aggro Crab × Landfall, 2025)

### Takeaway
"스태미나 바 하나"가 모든 판단을 지배하는 협동 등반 게임이다. 죽은 사람은 유령으로 남아 근접 음성으로 계속 참여하고, 아이템이나 생물군 끝 제단으로 부활한다. 1개월 게임잼에서 나와 1,000만 장 이상 팔렸지만, 솔로는 공허하다는 비판을 받는다.

### Cited Findings
- 1인칭, 최대 4인이다. 비행기 추락 생존자들이 절차 생성 산을 오른다. 근접 채팅으로 소통한다. 24시간마다(17:00 UTC) 환경과 레이아웃이 바뀐다. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- 스태미나 바는 배고픔, 부상, 든 물건의 무게, 독, 극한 온도 같은 상태이상만큼 줄어든다. 상태이상이 스태미나를 완전히 덮으면 의식을 잃고, 빨리 회복하지 못하면 죽는다. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- 아이템은 맵과 여행가방(luggage)에서 얻는다. 배낭은 인벤토리를 늘리고, 로프와 피톤이 등반을 돕는다. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- 생물군은 6개다. Shore가 늘 1단계이고, 2~5단계는 변형이 번갈아 나온다(Tropics/Roots, Alpine/Mesa, Caldera/Kiln, Gloom/Citadel). 정상 Peak을 오르면 높은 난이도가 열린다. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- Scoutmaster는 한 플레이어가 무리보다 약 200m 위로 앞서 나가면(또는 아이템으로 소환하면) 나타나는 적이다. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- 유령은 산 동료를 관전하고 근접 음성으로 대화할 수 있다. 환경과 상호작용하거나 물건을 들거나 다른 사람을 부활시킬 수는 없다. Scout Effigy(일회용, 가방에서 드물게 나옴)는 유령 한 명을 되살린다. 각 생물군 끝의 Ancient Statue는 쓰러진 동료 전원을 되살린다. — [PEAK wiki.gg](https://peak.wiki.gg/wiki/Scouts); [Sportskeeda](https://www.sportskeeda.com/esports/how-become-ghost-peak); [GamerBlurb](https://gamerblurb.com/articles/peak-how-to-be-a-ghost) [위키/가이드]
- 커뮤니티 모드 NoMoreGhost4Real은 다른 플레이어 유령의 음성을 음소거하거나 켠다. 유령 음성이 때로 방해가 된다는 수요로 볼 수 있다. — [Thunderstore](https://thunderstore.io/c/peak/p/xammen/NoMoreGhost4Real/) [유저]
- 업데이트: Mesa(2025-08-11), Roots(2025-11-05), The Final Ascent(2026-08-11, 보석 4개를 모으면 가는 대체 엔딩 Nadir). 콘솔판 2026-10-22. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- 1주년(2026-06-17) 기준 플레이어 2,000만 명. 2026년 안에 마지막 새 생물군을 낼 예정이다. — [Game*Spark](https://www.gamespark.jp/article/2026/06/17/168090.html) [언론]
- 2025년 2월 한국에서 열린 1개월 게임잼 프로젝트였다. 판매는 24시간 10만 장, 1주 100만, 9일 200만, 1개월 500만, 2025년 8월 중순 1,000만 장 이상이다. Metacritic 82. Steam Awards "Better With Friends" 수상. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game)) [위키]
- 반대 수치: 2026-06-09에 갱신된 기사는 판매량을 450만 장, 가격을 $5~8로 적었다. Wikipedia의 1,000만 장 이상과 충돌하므로 갱신되지 않은 수치로 보인다. — [games.gg](https://games.gg/ja/news/peak400万本超の販売を達成した方法/) [언론, 충돌]
- 기원: Content Warning과 Another Crab's Treasure의 리드가 "더 많이 판 쪽이 상대 치료비를 내기"로 내기를 했고, 그 합작이 두 게임 합계보다 많이 팔렸다. 개발진은 "작은 프로젝트도 통한다는 깨달음이 스튜디오의 방향을 바꿨다"고 말했다. — [GamesRadar](https://www.gamesradar.com/games/co-op/whoever-sells-more-copies-pays-for-the-others-therapy-peak-came-about-after-a-bet-between-content-warning-and-another-crabs-treasure-leads-and-ironically-the-friendslop-collab-that-followed-sold-more-than-both-games-combined/); [PC Gamer](https://www.pcgamer.com/games/sim/peak-developers-react-to-selling-1m-copies-after-suffering-a-lot-of-burnout-from-making-bigger-games-the-realization-that-smaller-projects-like-this-can-work-has-set-our-studio-in-a-new-direction) [언론]
- 솔로 비판: 분명히 협동용으로 설계됐고, 솔로는 지루하고 훨씬 어렵다. "혼자 하면 완전히 텅 빈 느낌"이라는 평이 있다. 스태미나 바가 얼마나 오를지를 결정하는 유일한 요소라서, 혼자서는 짧은 등반 구간을 찾아 산을 빙빙 돈다. 반면 "혼자서도 명상적인 등반이 좋았지만 여럿이 최고"라는 평도 있다. — [Aftermath](https://aftermath.site/peak-climbing-impressions-review/); [PC Gamer](https://www.pcgamer.com/games/adventure/peak-review); [GamesRadar](https://www.gamesradar.com/games/co-op/forget-elden-ring-nightreign-or-expedition-33-the-toughest-boss-fight-ive-faced-this-year-is-a-slippery-rock-face-on-an-empty-stomach) [언론]

### Inferences
- PEAK의 Scoutmaster는 "혼자 앞서가지 마라"를 몬스터 한 마리로 가르치는 한 줄 규칙의 모범이다. 우리 근접 음성 20m 한계("흩어지면 정말 혼자가 된다")는 같은 목표를 소통 단절로만 처벌한다.
- 무게가 스태미나를 깎는 구조는 우리 과적 → 이동 속도 감소와 같다. PEAK은 그 결과를 하나의 바에 모아 보여 준다.
- 유령의 근접 음성은 R.E.P.O.의 머리와 같은 방향이다. 두 최신 히트작이 모두 "죽은 사람이 산 사람에게 말할 수 있다"를 택했다. LC와 Phasmophobia의 "죽은 사람끼리만"과 대비된다.
- **적용:** "무리에서 떨어지면 오는 위협" 규칙을 몬스터 하나로 만든다. 우리 세계관에서는 숨 신호와 연결해 "혼자 남은 사람 쪽으로 숨이 먼저 기운다" 같은 연출이 가능하다. 단, 새 시스템보다 기존 몬스터(예: 구울)의 행동 우선순위로 처리하는 편이 문서 원칙(규칙은 적게)에 맞다.
- **적용:** 일일 시드. 하루 동안 모든 사람이 같은 굴 구조를 받으면 커뮤니티끼리 비교하고 공략을 공유하게 된다(선택 모드).
- **변형:** 부활. PEAK처럼 "생물군 끝 제단 = 전원 부활"을 우리 종착점에 그대로 넣으면 신전 부활 경제가 무너진다. 종착점 귀환 시 시체를 함께 데려오면 부활비 할인 정도가 안전하다.
- **회피:** 솔로 공허함. 1~4인을 표방하므로 솔로 보조 수단(DRG의 Bosco에 해당하는 고용 NPC나 코볼드 짐꾼)이 필요하다. 우리 세계에는 이미 NPC 모험가 파티와 코볼드 거래 상대가 있어 데이터로 만들 수 있다.

### Gaps
- 공식 가격(출시 $7.99로 알려졌으나 출처는 위 $5~8 기사뿐).
- 호스트 이전, 중간 참여, 공개 로비 지원 여부: 출처를 찾지 못했다.
- 유령 음성이 산 사람 기준 근접 감쇠를 받는지 세부 규칙.

## 5. Deep Rock Galactic (Ghost Ship Games, 2018 EA → 2020 정식)

### Takeaway
협동 PvE 루팅의 "정석 운영" 사례다. 쓰러진 동료를 6초 부활, 팀 공동 자원으로 보급 호출, 솔로용 드론 Bosco, 하자드 레벨, 무료 시즌 업데이트를 갖췄다. 장수 비결은 공정한 수익 모델과 안정적인 업데이트다. 반면 호스트가 나가면 미션이 끝나고 재접속이 안 되는 문제는 오래된 불만이다.

### Cited Findings
- 절차 생성되는 파괴 가능한 동굴에 들어가 목표를 달성하고, 외계 생물 떼와 싸우고, 제한된 탄약을 관리하다가 탈출 포드로 돌아와 추출한다. 선택 목표는 추가 크레딧과 XP를 준다. — [Wikipedia](https://en.wikipedia.org/wiki/Deep_Rock_Galactic) [위키]
- 클래스 4개(Scout, Engineer, Gunner, Driller)가 서로를 보완한다. 예: 엔지니어가 플랫폼을 깔고 스카우트가 그래플로 올라간다. 혼자(드론 Bosco 동반)부터 4인까지 한다. 미션 유형 10개, 하자드 레벨 6개, 무작위 변수가 있다. Deep Dive는 미션 3개 연속이다. — [Wikipedia](https://en.wikipedia.org/wiki/Deep_Rock_Galactic) [위키]
- 하자드 레벨이 오르면 적의 체력, 피해, 스폰 규모와 빈도가 오른다. — [Wikipedia(검색 스니펫)](https://en.wikipedia.org/wiki/Deep_Rock_Galactic) [위키]
- 보급 포드(Resupply Pod): 팀 자원 Nitra 80을 쓴다. 랙 4개가 있고, 랙 하나가 탄약의 50%와 체력 절반을 채운다. — [DRG wiki.gg](https://deeprockgalactic.wiki.gg/wiki/Resupply_Pod) [위키]
- 다운: 체력이 0이 되면 쓰러진다. 장비를 못 쓰지만 외치기(Shout)를 할 수 있고, 3인칭으로 동료를 본다. 부활은 가까이서 E를 6초 누른다. 여러 명이 함께 누르면 진행이 합쳐지고 횟수 제한은 없다. 부활 후 체력은 하자드 1~5에서 60/50/40/20/10%다. Bosco 부활은 40%이고 미션당 충전 횟수가 제한된다. 전원이 동시에 쓰러지면 즉시 실패다. Iron Will 퍽이 있으면 10초 유예가 생긴다. — [DRG wiki.gg Health](https://deeprockgalactic.wiki.gg/wiki/Health) [위키]
- 2018-02-28 얼리 액세스, 2020-05-13 정식. 2021년부터 무료 배틀패스형 시즌. 판매는 2021-01 200만, 2024-01 800만 장. Metacritic 85. 연결 문제가 흔한 비판이었다. — [Wikipedia](https://en.wikipedia.org/wiki/Deep_Rock_Galactic) [위키]
- 2026년 6월 인터뷰 기준 "1,200만 명이 넘는 드워프". — [Game*Spark](https://www.gamespark.jp/article/2026/06/06/167526.html) [언론]
- 스핀오프 Rogue Core(2026-05 인터뷰): 난이도는 원작 "하자드 3" 근처에서 시작해 오른다. Gauntlet 모드는 시리즈 최고 난이도다. 각 레벨은 원작과 달리 조용하게 시작한다. 개발사는 "혁신을 위한 혁신은 생존하기에 너무 비싸다. 우리는 청구서를 내야 하는 50명짜리 스튜디오"라고 말했다. — [GamingBolt](https://gamingbolt.com/?p=647686); [GamesRadar](https://gamesradar.com/games/fps/deep-rock-galactic-roguelike-dev-says-innovation-for-innovations-sake-is-too-expensive-to-survive-were-a-studio-of-50-people-with-bills-to-pay) [언론]
- 호스트가 나가면 미션이 갑자기 끝나고 재접속 수단이 없다는 오래된 유저 불만이 있다. Steam 오버레이로 다시 들어가는 우회책이 보고됐다. — [Steam 토론](https://steamcommunity.com/app/548430/discussions/1/6982351509010586895) [유저]

### Inferences
- DRG의 다운→부활(6초, 협력 가속, 난이도별 회복량)은 우리 응급처치(WIS DC 10)와 사망 내성 주사위 구조와 대응한다. DRG는 판정 실패가 없고 시간 비용만 있다. 우리는 d20 실패 가능성이 있어서 긴장은 더 크지만, 반복되면 불공정하게 느껴질 수 있다.
- 공동 Nitra로 보급을 부르는 구조는 공동 금고 경제와 같은 정신이다. "누가 돈을 썼나"가 팀 대화를 만든다.
- **적용:** 솔로 지원은 DRG의 Bosco를 참고한다(부활 충전 횟수 제한, 회복량 고정). 우리에게는 여관에서 고용하는 NPC 짐꾼이나 견습 클레릭이 같은 역할을 하고, 그 고용비를 공동 금고에서 낸다.
- **적용:** 다운 상태에서 외치기와 3인칭 관전. 우리 출혈 시간 동안 쓰러진 플레이어가 할 수 있는 일(사망 내성 주사위 외에 "도와줘" 외침, 단 소음 발생)을 명시한다.
- **적용:** 하자드 레벨처럼 굴 티어별 회복량과 부활 페널티를 차등한다. 우리 08장 8.0 티어 보정에 "응급처치 후 HP" 항목을 추가하는 정도로 충분하다.
- **회피:** 호스트 종료 = 미션 종료, 재접속 불가. 우리 문서의 호스트 넘기기(최대 5초 정지)와 "나간 사람은 쓰러진 자리에서 다시 일어난다" 규칙은 DRG의 오래된 불만을 정확히 피한다. 구현 비용이 크므로 MVP 우선순위를 확인해야 한다.

### Gaps
- DRG 원작의 인원수별 적 스폰 스케일링 공식: 출처를 찾지 못했다.
- 중간 참여(진행 중인 미션에 합류) 공식 사양: 유저 보고뿐이다.
- "Rock and Stone" 같은 의례적 소셜 행동(경례, 맥주 같은 우주정거장 허브 활동)이 커뮤니티를 만든 효과는 널리 알려져 있지만 이번에 출처를 확보하지 못했다.
- Rogue Core의 얼리 액세스 일정과 가격.

## 6. Sea of Thieves (Rare, 2018)

### Takeaway
보물을 "몸으로 들고 옮기는" 원조 격이다. 보물을 든 사람은 무방비가 되고, 남에게 빼앗길 수 있다. 확성기(Speaking Trumpet)로 목소리 크기 자체를 게임 도구로 만들었다. 출시 때 콘텐츠 부족으로 혹평받았지만 장기 운영으로 회복했다.

### Cited Findings
- Gold Hoarders, Order of Souls 같은 무역 회사에서 항해(voyage)를 받는다. 회수한 보물을 전초기지에서 팔아 골드와 평판을 얻는다. 골드는 코스메틱만 산다(진행은 코스메틱 위주). — [Wikipedia](https://en.wikipedia.org/wiki/Sea_of_Thieves) [위키]
- 보물은 든 사람이 몸으로 나르고, 그동안 "무방비"이며 다른 플레이어가 빼앗을 수 있다. — [Wikipedia](https://en.wikipedia.org/wiki/Sea_of_Thieves) [위키]
- 보물은 크기와 상관없이 한 번에 하나만 든다. 들고 있는 동안 싸우거나 장비와 자원을 쓸 수 없다. 컨테이너 상자에 넣으면 보물이 내는 빛, 반짝임, 소리가 가려진다. — [Sea of Thieves wiki.gg](https://seaofthieves.wiki.gg/wiki/Transportable_Items) [위키]
- Speaking Trumpet은 해적의 목소리를 키우거나 줄인다. 이후 반대쪽 끝으로 말하는 속삭임 기능이 생겼다. 근접 음성 게임에 잘 어울린다는 평이다. 디자인 디렉터 Mike Chapman은 나팔이 배끼리 만날 때 전략 층을 더하고, 해골선 공동 공격 같은 협력을 돕는다고 설명했다. — [SoT wiki.gg](https://seaofthieves.wiki.gg/wiki/Speaking_Trumpet); [PC Gamer](https://www.pcgamer.com/sea-of-thieves-will-now-let-you-bury-your-booty); [Game Informer](https://gameinformer.com/interview/2018/07/04/rare-on-rpg-elements-battle-royale-potential-and-the-future-of-sea-of-thieves) [위키/언론]
- 근접 음성이 온라인 게임의 가장 흥미로운 진화라는 칼럼에서 Sea of Thieves를 대표 사례로 들었다. — [GamesRadar](https://www.gamesradar.com/friday-the-13th-sea-of-thieves-and-how-proximity-chat-continues-to-be-online-gamings-most-exciting-evolution-in-years/) [언론]
- 배 크기는 인원에 따라 Sloop(1~2인), Brigantine(3인), Galleon(4인)이다. 쓰러지면 정해진 시간 안에 동료가 살릴 수 있고, 아니면 Ferry of the Damned(사후 대기 배)로 갔다가 자기 배에서 부활한다. 승무원끼리는 서로 피해를 주지 못한다. — [Wikipedia](https://en.wikipedia.org/wiki/Sea_of_Thieves) [위키]
- PvE 모드 Safer Seas가 2023년 12월에 추가됐다(Wikipedia 기준. 발표일과 출시일이 섞였을 수 있다). — [Wikipedia](https://en.wikipedia.org/wiki/Sea_of_Thieves) [위키]
- 출시 때 Metacritic 67(PC), 69(Xbox One). 배 전투, 멀티플레이, 물리는 칭찬받았지만 콘텐츠와 진행 시스템 부족은 비판받았다. 이후 업데이트로 평가가 좋아졌다. 플레이어는 2024년 4월 4,000만 명. 2020년 12월 월간 업데이트에서 약 3개월 시즌제로 바꿨고, 2025년 7월부터 매달 조금씩 내는 방식으로 바꿨다. — [Wikipedia](https://en.wikipedia.org/wiki/Sea_of_Thieves) [위키]

### Inferences
- "보물을 들면 손이 묶여 무방비"라는 규칙은 우리 10lb 이상 부피 물건 손 운반, 5lb 초과 양손, 무기 자동 수납(08장 12.5절)과 같다. SoT는 "한 번에 하나"로 더 단순하다.
- 컨테이너가 보물의 소리와 빛을 가린다는 규칙은 우리 소음 시스템과 잘 맞는 아이디어다(우리에게는 아직 시끄러운 전리품 개념이 없다).
- **적용:** 소리 나는 전리품과 그것을 가리는 도구. 예를 들어 "속삭이는 해골", "방울 달린 성물"은 들고 다니는 동안 소음을 내고, 두꺼운 자루(상점 판매)에 넣으면 조용해진다. 욕심 = 위험 원칙을 소리 축으로 넓힌다.
- **적용:** 목소리 크기 도구. SRD 캔트립 Thaumaturgy(목소리를 세 배로 키움)를 클레릭이 쓰면 목소리가 커지고 소음 반경도 커지는 규칙으로 연결한다. SoT 확성기의 D&D식 대응물이다.
- **변형:** Ferry of the Damned 같은 사후 대기 공간. 우리 관전자 채널에 세계관 연출(예: "숨의 뱃속"에서 기다림)을 입힌다. 기능은 같고 아트 비용은 작다.
- **회피:** 출시 시 콘텐츠 부족. 얼리 액세스 MVP 범위(굴 3개)가 "할 게 없다"로 읽히지 않도록 런 반복 동기(이야기 단계, 도감)를 출시 때부터 보이게 한다.

### Gaps
- Sea of Thieves 근접 음성의 정확한 거리와 벽 감쇠 사양, 죽은 사람(Ferry)의 음성 규칙: 출처를 찾지 못했다.
- 쓰러진 뒤 부활 가능 시간(초): 출처를 찾지 못했다.
- Wikipedia 본문 후반부(약 6만 자)는 읽지 못했다.

## 7. Dark and Darker (Ironmace, 2023 EA)

### Takeaway
우리와 테마(1인칭 판타지 던전, Fighter·Rogue·Cleric 등 D&D풍 클래스)가 가장 가까운 PvPvE 익스트랙션이다. 시간이 갈수록 좁혀 오는 위험 지역, 죽으면 전부 잃는 규칙, Soul Heart를 제단으로 옮기는 부활이 참고할 만하다. 반면 PvP 중심, 치터, F2P 전환 논란, 넥슨 소송은 반면교사다.

### Cited Findings
- PvPvE다. 몬스터와 싸워 전리품을 얻으면서 다른 플레이어를 경계한다. 시간이 갈수록 환경이 위험해져 탈출하지 못한 사람을 결국 죽인다. 살아서 나가면 전리품을 다음에 쓰고, 죽으면 소지품과 장비를 전부 잃는다. 보관함, 거래, 마켓플레이스, 장비 기반 매칭, 종교(던전 내 보너스), 멀티클래스가 있다. 클래스는 10개다. — [Wikipedia](https://en.wikipedia.org/wiki/Dark_and_Darker) [위키]
- 2023년 2월 Next Fest 데모 → 2023-03-26 넥슨 DMCA로 Steam에서 내려감 → 2023-08-07 자체 런처로 얼리 액세스 → 2024년 6월 Steam에 F2P로 복귀(유료 계정은 기능 추가). 무료판이 데모 같다는 비판을 받았다. — [Wikipedia](https://en.wikipedia.org/wiki/Dark_and_Darker) [위키]
- 2025년 2월 서울 법원은 저작권 침해는 아니지만 내부 데이터 유출로 영업비밀 침해라고 판단하고 85억 원(약 590만 달러) 배상을 명령했다. — [Wikipedia](https://en.wikipedia.org/wiki/Dark_and_Darker) [위키]
- 음성: 옵션에서 음성을 끄거나 파티 전용으로 제한할 수 있고 PTT도 된다. 몇 미터 떨어지면 목소리가 닿지 않는다. 음성은 인기 데모에는 있었지만 얼리 액세스 출시 때 빠졌다가 서버 와이프와 함께 돌아왔다. — [Gamepressure](https://www.gamepressure.com/newsroom/push-to-talk-in-dark-and-darker-how-to-use-voice-chat/z1506f); [MMOexp](https://www.mmoexp.com/News/mastering-proximity-voice-chat-in-dark-and-darker.html); [Digistatement](https://digistatement.com/dark-darker-voip-and-text-chat-release-date-when-it-is-coming-out/) [가이드]
- 부활: 죽으면 시체에 Soul Heart가 생긴다. 가슴 갑옷을 벗겨야 꺼낼 수 있다. 하트를 Altar of Sacrifice로 가져가 20초와 HP 15%를 바치면 되살아난다. 공격받거나 움직이면 의식이 끊긴다. 하트를 든 사람이 가는 길에 죽으면 둘 다 끝이다. 클레릭은 Requiem 퍽으로 하트가 몸에 있는 동안 직접 부활시킬 수 있다. — [Gamepressure](https://www.gamepressure.com/newsroom/dark-and-darker-how-to-revive-teammates/z54e75); [TheGamer](https://www.thegamer.com/dark-and-darker-how-to-revive-party-members/); [Dot Esports](https://dotesports.com/indies/news/what-is-a-soul-heart-in-dark-and-darker-and-how-do-you-use-it) [가이드, 2023~24 기준]
- 치터 유입 때문에 캐릭터 진행을 와이프한 적이 있다. — [PC Gamer](https://www.pcgamer.com/dark-and-darker-wiped-character-progress-today-due-to-an-influx-of-cheaters/) [언론]
- 모바일판은 2025년 2월 북미 얼리 액세스를 발표했고 2025년 5월 "Abyss of Dungeons"로 이름을 바꿨다. — [Wikipedia](https://en.wikipedia.org/wiki/Dark_and_Darker) [위키]

### Inferences
- "좁혀 오는 위험 → 탈출 못 하면 죽음"은 우리 숨과 같은 압박 장치다. 차이는 DaD가 공간을 줄이고, 우리는 시간을 재고 감각 신호를 준다는 점이다.
- Soul Heart(작고 들 수 있는 부활 토큰) + 제단 + 운반 중 사망 위험은 R.E.P.O. 머리와 같은 설계 패턴이다. 우리 시체 150lb 끌기는 같은 목적에 무거운 비용을 매긴다.
- 테마가 겹치는 만큼 시장에서 DaD와 비교될 가능성이 높다. 차별점(PvE 협동, 코미디, 실물 d20, 협상)을 마케팅 첫 문장에 둬야 한다.
- **적용:** 클레릭만 현장 부활(Requiem)을 쓰는 클래스 고유 역할. SRD의 Revivify(3레벨, 300gp 다이아몬드 소모)를 클레릭 5레벨부터 던전 안 부활 수단으로 쓰면, D&D 규칙 그대로 "돈으로 사는 현장 부활"이 된다. 우리 경제 주제와 잘 맞는다.
- **변형:** 시체 대신 가벼운 "영혼 토큰"(예: 유골 목걸이)을 줍게 해서 끌기 부담을 선택 사항으로 만든다. 시체 끌기는 시체와 대화 주문 대상이나 NPC 시체 숨기기용으로 남긴다.
- **회피:** PvP 중심 설계, 치터 와이프, F2P 데모화 논란. IP도 반면교사다. 넥슨 판결은 저작권이 아니라 영업비밀 유출이 쟁점이었으니, 우리 SRD CC-BY 원칙과 별개로 팀원의 이전 직장 자료 반입 금지 같은 내부 위생이 필요하다.

### Gaps
- 사망 후 관전 가능 여부와 죽은 사람의 음성 규칙: 출처를 찾지 못했다.
- 현재 인벤토리 그리드 크기와 아이템 크기 규칙, 탈출 포털(blue/red portal)의 2026년 기준 사양: 2026년 패치노트를 확인하지 못했다.
- 2025~2026 동접과 평가 추이.

## 8. Escape from Tarkov (Battlestate Games), 인벤토리와 루팅만

### Takeaway
"뒤지는 시간 자체가 위험"이라는 설계다. 컨테이너를 열면 아이템이 하나씩 드러나고, 처음 보는 물건은 "Unknown Item"으로 가려져 감정해야 한다. 그리드 인벤토리는 깊이를 주지만 복잡도 비용이 크다.

### Cited Findings
- 컨테이너와 시체를 뒤지는 데 시간이 걸린다. 뒤지는 동안 아이템이 하나씩 드러난다. — [Wikipedia](https://en.wikipedia.org/wiki/Escape_from_Tarkov) [위키]
- 상자부터 걸린 재킷 같은 작은 것까지 모든 루팅 장소는 레이드마다 같은 위치에 있다(다만 매번 모두 쓰이지는 않는다). — [Tom's Guide](https://www.tomsguide.com/news/escape-from-tarkov-loot-guide) [가이드]
- Search 스킬 Elite(51레벨): 리그와 배낭 같은 컨테이너 두 개를 동시에 뒤진다. 검색 속도는 실제로 Attention 스킬이 좌우한다는 지적이 있다(출처끼리 엇갈림). — [TarkovForge](https://tarkovforge.com/skills/search) [가이드]
- 처음 보는 물건은 "Unknown Item"으로 보인다. 게임 안이나 상인 인벤토리, 플리마켓에서 Examine하면 영구히 식별되고 소량의 XP를 준다. 2023년에 Examine 기능을 없앤다는 보도가 있었다(실제 적용 여부는 미확인). — [ClutchPoints](https://clutchpoints.com/gaming/escape-from-tarkov-losing-barter-examine) [언론, 상충 가능]
- 에어드롭 아이템이 다시 Found in Raid 판정을 받게 된 업데이트가 있었다(FIR 규칙이 경제 균형의 손잡이로 쓰인다는 뜻). — [TechRadar](https://www.techradar.com/gaming/consoles-pc/escape-from-tarkov-update-makes-airdrops-items-found-in-raid-again-and-snow-quieter) [언론]
- 1.0.5.0(2026-05 보도): 퀘스트 아이템 스폰 위치에 다가가면 방향 표시를 확장해 아이템 찾기를 단순하게 했다. 1.1.0 패치노트도 나와 있다. — [iXBT](https://ixbt.games/en/news/2026/05/26/v-escape-from-tarkov-dobavili-ledokol-i-uprosili-poisk-predmetov-v-reide-vyslo-obnovlenie-1050.html); [Insider Gaming](https://insider-gaming.com/escape-from-tarkov-1-1-0-patch-notes-explained-full/) [언론]

### Inferences
- Tarkov의 "하나씩 드러나는 수색"은 루팅의 쾌감(무엇이 나올까)과 위험(그동안 무방비)을 한 동작에 묶는다. 우리 상자와 관 뚜껑 열기(소음 6m)에 같은 리듬을 줄 수 있다.
- "Unknown Item → Examine → 영구 식별"은 우리 감정(INT) 시스템과 거의 같은 구조다. Tarkov는 한 번 식별하면 영구적이라 메타 진행 역할을 한다.
- 1.0 이후에도 퀘스트 아이템 찾기를 단순화한 것은 "숨은 물건 찾기 피로"가 하드코어 층에서도 불만이라는 신호다.
- **적용:** 상자를 뒤질 때 물건이 0.3~0.5초 간격으로 하나씩 드러나는 연출과 효과음. 비싼 물건일수록 다른 소리와 빛을 쓴다. 뒤지는 동안 손이 묶이고 소음이 난다.
- **변형:** 감정 결과를 런을 넘어 남는 "물건 도감"에 기록한다. 한 번 감정한 종류는 다음 런부터 진짜 가치가 보인다. 우리 메타(단서 도감)에 칸 하나를 더하는 정도로 끝나고, 초반 런의 감정 판정 피로를 줄인다. 대신 처음 보는 고가품의 긴장은 유지된다.
- **회피:** 그리드 테트리스. 우리 무게(STR × 15lb) + 10lb 이상 손 운반 규칙만으로 욕심의 비용이 충분히 표현된다. 그리드를 더하면 협동 코미디 템포가 깨진다.

### Gaps
- 1.0 정식 출시일과 1.0에서 인벤토리나 수색 규칙이 바뀌었는지: 출처를 확보하지 못했다(2025년 11월 Steam 출시로 알려져 있으나 미확인).
- 컨테이너별 그리드 크기와 수색 시간 수치: Fandom 위키 접속 불가로 확인하지 못했다.

## 9. Phasmophobia (Kinetic Games, 2020 EA)

### Takeaway
"목소리가 게임 입력"인 장르의 기준점이다. 음성 인식으로 장비와 유령이 특정 단어에 반응하고, 사냥(hunt) 중에는 마이크 음량으로 위치가 드러난다. 다만 음성 감지는 사냥 중에만 엄격하게 적용되고 평소에는 대화를 장려한다. 죽은 사람은 산 사람과 말할 수 없어서 Discord로 우회하는 것이 일반적이다. 5년 넘게 얼리 액세스이고 1.0은 2027년으로 밀렸다.

### Cited Findings
- 1~4인이다. 계약 장소에서 증거 3종으로 유령 종류를 알아내고 사냥에서 살아남는다. 증거와 선택 목표로 돈과 XP를 받아 맵, 장비, 업그레이드를 연다. 밴으로 돌아가 문을 닫으면 끝난다. — [Wikipedia](https://en.wikipedia.org/wiki/Phasmophobia_(video_game)) [위키]
- 음성 인식으로 장비, Cursed Possession, 유령이 핵심 단어에 반응한다. 사냥 중에는 유령이 마이크로 플레이어를 들어서, 근처에서 말하면 위치가 드러난다. 근거리는 음성 채팅, 원거리는 워키토키로 말한다. — [Wikipedia](https://en.wikipedia.org/wiki/Phasmophobia_(video_game)) [위키]
- 유령 이름을 부르거나 인식 가능한 문구를 말하면 잠시 유령 활동이 늘어날 확률이 있다. 콘솔(PS5, PS VR2, Xbox)에는 VOSK 음성 인식을 넣었다. — [Kinetic Games 블로그](https://kineticgames.co.uk/blog/phasmophobia-voice-recognition-update) [공식]
- "I'm scared", "panic" 같은 말에 반응해 더 빨리 공격적이 된다. — [Screen Rant](https://screenrant.com/phasmophobia-ghost-voice-recognition-phrases-talking-microphone-chat/) [언론]
- 사냥 중 음성 감지는 마이크 음량 기반이라 속삭이면 들키지 않는다. 일정 음량을 넘으면 유령이 그쪽으로 가서 수색한다. — [OpenCritic 뉴스](https://opencritic.com/news/2055/phasmophobia-has-introduced-a-new-mechanic-for-ghosts); [Voicebot.ai](https://voicebot.ai/2021/01/13/speak-too-loudly-while-playing-phasmophobia-and-video-game-ghosts-will-hunt-you-down/) [언론, 2021 기준]
- 죽은 사람: 돌아다니며 관전할 수 있지만 산 사람은 죽은 사람의 음성을 못 듣는다. Discord 같은 외부 채팅으로 우회한다. 패치로 죽은 사람이 물건을 던져 산 사람을 놀래킬 수 있게 됐다. 던진 물건은 산 사람에게 소리가 나지 않아 유령 흉내는 못 낸다. 동작 센서를 건드려 산 사람을 속일 수 있다. — [GameRevolution](https://www.gamerevolution.com/guides/662045-what-to-do-when-dead-in-phasmophobia-pc); [Phasmophobia Fandom](https://phasmophobia.fandom.com/wiki/Death); [PC Gamer](https://pcgamer.com/phasmophobia-now-lets-dead-players-throw-stuff-and-a-prison-level-is-coming) [가이드/위키/언론]
- 2020-09-18 얼리 액세스($14). 2020년 10~11월 Steam 판매 1위 3주 연속. 2024년 12월 누적 약 2,200만 장. 콘솔판 2024-10-29. TGA 2020 최우수 데뷔작. 2025년 6월 Chronicle 업데이트로 미디어 시스템 도입. — [Wikipedia](https://en.wikipedia.org/wiki/Phasmophobia_(video_game)) [위키]
- 2026년 1월 로드맵은 1.0("Horror 2.0", 공포 시스템 전면 재구상)을 2026년에 낸다고 했다. 2026-07-21에 13 Willow Street 리워크. 이후 1.0과 Switch 2판은 2027년 하반기로 밀렸다. — [PC Gamer](https://www.pcgamer.com/games/horror/phasmophobias-roadmap-includes-evidence-of-a-1-0-launch-in-2026-the-player-character-overhaul-a-new-event-and-horror-2-0); [All Things How](https://allthings.how/phasmophobia-1-0-now-targets-the-second-half-of/); [Fangoria](https://www.fangoria.com/phasmophobia-release-date-updates/) [언론]

### Inferences
- 우리 "목소리는 소음이다"(속삭임 1.5m, 보통 6m, 고함 15m, 마이크 맞추기)는 Phasmophobia의 사냥 중 음량 감지와 거의 같다. 핵심 차이는 시점이다. Phasmophobia는 사냥이라는 짧은 위기 구간에만 적용해 평소 수다를 허용한다. 우리는 원정 내내 적용한다.
- 음성 단어 인식은 몰입감이 크지만, 언어별 인식 엔진(Windows 인식, VOSK)을 따로 붙여야 하는 기술 부담이 있다. 한국어와 영어를 함께 지원하려면 비용이 더 든다.
- **적용:** 마이크 음량 기반 소음과 "속삭이면 안전". 이미 설계에 있다. Phasmophobia가 증명한 공식이니 유지한다. 마이크 맞추기를 첫 실행 튜토리얼에 넣는다.
- **변형:** 몬스터가 목소리를 들을 때 "평시 반경 축소 / 경계·추적 시 반경 확대"로 나눈다. 원정 내내 속삭여야 하는 피로를 막고, 위기 순간의 "쉿!"을 살린다.
- **변형:** 단어 인식은 MVP에서 빼고, 나중 후보로 "몬스터 이름 부르기"나 협상 주문 발동 같은 좁은 용도만 검토한다(언어별 비용 확인 후).
- **적용:** 죽은 사람이 산 사람에게 말할 수 없는 규칙은 우리와 같다. Phasmophobia 플레이어는 결국 Discord로 우회한다. 우리 "시체와 대화" 주문처럼 게임 안에서 허용된 짧은 통로를 주면 우회 동기를 줄일 수 있다. 물건 던지기 같은 약한 개입(소리 없음)도 참고한다.
- **회피:** 5년 넘는 얼리 액세스와 1.0 연기. 우리 얼리 액세스 계획에 1.0 기준(굴 수, 클래스 수)을 미리 공개해 두는 편이 신뢰에 유리하다.

### Gaps
- 사냥 중 음성 감지 음량 임계값과 거리 수치, 2025~2026년 변경 여부: 공식 수치를 찾지 못했다.
- 현재 가격(2024년 콘솔 출시 무렵 인상된 것으로 알려졌으나 출처 미확보).
- 호스트 이전이나 공개 로비 사양.

## 10. 교차 분석: 기능별 비교와 우리 게임 결정 제안

### Takeaway
장르 히트작들은 "규칙 몇 개 + 근접 음성 + 친구의 실패"로 이야기를 만든다는 점에서 우리 설계와 같은 방향이다. 우리가 장르 기준보다 엄격하거나 빠진 곳은 세 군데다. (1) 모든 몬스터가 원정 내내 목소리를 듣는다. (2) 죽은 사람의 던전 내 행동권과 현장 부활이 없다. (3) 솔로 보조가 없다. 반대로 호스트 넘기기, 재접속, 초대 코드는 LC와 DRG의 대표 불만을 피하는 강점이다.

### Cited Findings

**기능 비교표** (각 칸의 출처는 위 게임별 섹션에 있다)

| 기능 | Lethal Company | R.E.P.O. | Content Warning | PEAK | DRG | Phasmophobia | 우리 설계 |
|---|---|---|---|---|---|---|---|
| 압박 장치 | 3일마다 2차 함수로 오르는 할당량 | 추출 지점 할당량 + 레벨 난이도 상승 | 3일 조회수 할당량 | 스태미나 + 생물군 | 하자드, 탄약 | 사냥 | 원정마다 입장료 +15% 복리, 숨 12분 |
| 런 종료 | 할당량 실패 → 전체 리셋 | 전멸 시 운반품 손실 | 할당량 실패 → 리셋 | 정상 도달 | 미션 실패 | 계약 실패 | 파산 |
| 운반 | 4칸(+1), 양손 물건 제약 | 물리 빔으로 운반, 파손 시 가치 하락 | 카메라 | 배낭 칸, 무게가 스태미나를 깎음 | 자원 자동 | 장비 | 무게 STR×15, 10lb 이상 손 운반 |
| 몬스터가 목소리를 들음 | Eyeless Dog만 | 가이드상 예 | 미확인 | 미확인 | 아니오(확인 안 됨) | 사냥 중만, 음량 기반 | 모든 몬스터, 원정 내내 |
| 원거리 통신 | 워키토키 | 워키토키 아이템 | 미확인 | 없음(근접) | 팀 음성 | 워키토키 | 없음(MVP) |
| 죽은 사람 → 산 사람 음성 | 불가(모드로 보완) | 가능(머리, 근접) | 미확인 | 가능(유령, 근접) | 다운 중 외치기 | 불가 | 불가(시체와 대화 주문 60초만) |
| 현장 부활 | 없음 | 머리를 추출 지점으로 | Defibrillator | Effigy(1명), 생물군 끝 석상(전원) | 6초 홀드, 무제한 | 없음 | 응급처치(쓰러진 상태)뿐, 사망 후는 마을 신전 |
| 솔로 보조 | 없음 | 없음(솔로 어렵다는 불만) | 없음 | 없음(솔로 공허 비판) | Bosco 드론 | 없음 | 몬스터 수 보정만 |
| 호스트 이탈 | 세션 종료 | 미확인 | 미확인 | 미확인 | 미션 종료, 재접속 불가 불만 | 미확인 | 자동 넘기기, 최대 5초 정지 |
| 가격 | 약 $10 | $9.99, 소액결제 없음 | 출시 24시간 무료 | $5~8(보도) | 미확인 | 출시 $14 | 미정 |

**업데이트 주기 사례**
- Lethal Company: v70(2025-06) → v80(2026-04), 약 10개월 공백. — [GamesRadar](https://www.gamesradar.com/games/horror/after-nearly-1-year-viral-steam-horror-hit-lethal-company-is-back-with-another-big-update-boasting-3-new-creatures-that-are-sure-to-leave-my-pals-and-me-screaming/)
- R.E.P.O.: 0.3.0(2025-10) → 0.4.0(2026-05) → 0.5.0(2026-10), 대형 업데이트 약 5~7개월 간격에 소규모 패치. — [Wikipedia](https://en.wikipedia.org/wiki/R.E.P.O.); [PlayNews](https://www.playnews.gg/en/updates/r-e-p-o-sunstone-update-new-sunstone-valley-resort-map-pony-enemy-and-gamepad-support)
- PEAK: Mesa(2025-08) → Roots(2025-11) → Final Ascent(2026-08), 생물군 단위. — [Wikipedia](https://en.wikipedia.org/wiki/Peak_(video_game))
- DRG: 2021년부터 무료 시즌. Sea of Thieves: 3개월 시즌 → 2025-07부터 월간 분할 배포. — [Wikipedia DRG](https://en.wikipedia.org/wiki/Deep_Rock_Galactic); [Wikipedia SoT](https://en.wikipedia.org/wiki/Sea_of_Thieves)

**바이럴과 소규모 개발 사례**
- Lethal Company(1인), Content Warning(5인, 게임잼), PEAK(1개월 게임잼), R.E.P.O.("빨리 실패하자")가 모두 작은 규모에서 나왔다. — [PushToTalk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies); [Wikipedia CW](https://en.wikipedia.org/wiki/Content_Warning_(video_game)); [Wikipedia PEAK](https://en.wikipedia.org/wiki/Peak_(video_game)); [PC Gamer](https://www.pcgamer.com/games/horror/lets-just-fail-quickly-this-time-semiwork-took-a-big-risk-on-repo-after-its-first-game-took-6-years-to-make-and-didnt-sell-very-well)

### Inferences

**우리 게임에 대한 적용 / 변형 / 회피 종합 (우선순위 순)**

1. **[변형, 최우선] 목소리 = 소음의 강도.** 장르 히트작 중 원정 내내 모든 적이 목소리를 듣는 사례는 없다(LC는 한 종만, Phasmophobia는 사냥 중만). 플레이테스트에서 비교할 안: (a) 현행 그대로, (b) 평시에는 고함만 소음, 경계·추적 상태에서 보통 말소리도 소음, (c) "귀 밝은" 몬스터 1~2종만 보통 말소리를 듣는다. 검증 질문 2번("친구들 사이에서 사건을 만드는가")에 직접 영향을 준다.
2. **[적용] 파손 = 가치 하락 + 즉시 손실 표시.** R.E.P.O.의 핵심 웃음 장치이고, 우리 물리 던지기, 유리 깨짐, 피해 숫자 표시와 바로 결합된다. 06 경제 문서에 "깨지기 쉬움" 속성과 충격별 감가율을 추가한다.
3. **[변형] 죽은 사람의 행동권.** 죽은 사람끼리만 들리는 채널은 유지한다(LC, Phasmophobia와 같음). 대신 약한 개입 수단 하나를 준다. 후보: 자기 시체 위치 표시 불빛, Phasmophobia식 소리 없는 작은 물건 밀기. R.E.P.O.와 PEAK은 아예 말할 수 있게 해서 칭찬받았지만, 우리 시체와 대화 주문의 가치를 지키려면 음성은 막는 편이 낫다.
4. **[변형] 던전 안 부활 수단.** 거의 모든 경쟁작(R.E.P.O., PEAK, DRG, DaD, CW)에 현장 부활이 있다. SRD Revivify(클레릭 5레벨, 300gp 다이아몬드)를 2티어부터 쓰는 "비싼 현장 부활"로 두면 D&D 규칙과 돈 테마를 모두 지킨다. 1티어(레벨 1~4)는 현행대로 마을 신전만 쓴다.
5. **[적용] 솔로 보조.** PEAK과 R.E.P.O. 솔로 비판, DRG Bosco의 성공 사례를 보면 1~4인을 표방하는 이상 고용 NPC(짐꾼이나 견습 클레릭)가 필요하다. 공동 금고에서 고용비를 내는 데이터 콘텐츠로 만든다.
6. **[적용] 원거리 통신은 유료로.** LC와 Phasmophobia의 워키토키, SoT의 확성기처럼, 흩어짐의 긴장은 유지하되 돈으로 사는 통신 수단(SRD Message, Sending, Thaumaturgy)을 둔다. 쓸 때 소음이 나게 한다.
7. **[적용] 수색 연출.** Tarkov식으로 하나씩 드러나는 상자 수색, 값에 따라 다른 효과음, 감정 결과의 메타 도감화.
8. **[적용] 무리 이탈 경고 규칙.** PEAK Scoutmaster처럼 혼자 떨어진 사람을 노리는 행동 규칙을 기존 몬스터 하나에 붙인다.
9. **[유지·강점] 호스트 넘기기, 재접속, 초대 코드, 여관 단계 참여.** LC와 DRG의 대표 불만을 피한다. 구현 비용이 크니(LC는 Unity NGO Relay 한계로 못 했다) Godot·GodotSteam에서 가능한지 기술 검증을 먼저 한다.
10. **[회피] 콘텐츠 반복.** R.E.P.O.(맵 3개)와 Content Warning(4시간) 비판은 굴 3개, 에셋 공유 MVP에 직접적인 위험이다. 굴마다 시각 정체성을 확보하고, 대형 업데이트는 5~7개월보다 짧은 간격(R.E.P.O. 수준 이상)을 목표로 한다.
11. **[적용] 가격과 출시.** 장르 가격대는 $5~14다(LC 약 $10, R.E.P.O. $9.99, Phasmophobia 출시 $14). 소액결제 없음이 호평받는다. 친구 초대가 필수이므로 CW식 무료 기간이나 친구 패스를 검토한다.
12. **[회피] 공개 로비.** LC 공개 로비 치터와 트롤 문제를 보면 친구 전용 방침은 맞다. 다만 혼자 사는 구매자를 위한 Discord LFG나 Steam 그룹 연결 같은 대체 경로를 출시 때 마련한다.

### Gaps
- 경쟁작별 Steam 리뷰 원문 표본(상위 리뷰 인용)은 Steam 리뷰 페이지를 직접 크롤링하지 못해 주로 언론과 가이드, 요약 서비스에 의존했다.
- Game Maker's Toolkit 같은 영상 디자인 분석, GDC 포스트모템: 이번 조사에서 해당 게임 대상 자료를 찾지 못했다.
- R.E.P.O., PEAK, Content Warning의 호스트 이전과 중간 참여 사양, CW 근접 음성 사양: 미확인이다.
- 바이럴 클립을 만드는 물리 시스템의 정량 근거(어떤 장면이 가장 많이 공유되는가): 정성적 언급만 있다(LC "인디 잔버그", R.E.P.O. "물건이 다 깨진다").
