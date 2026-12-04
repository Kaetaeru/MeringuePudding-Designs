# 협동·던전·호러 게임 재미와 이탈의 교차 데이터 (cross-game quantitative evidence)

조사일: 2026-12-04. 모든 수치 옆에 출처 날짜를 적었다. "데이터"(측정값)와 "해설"(의견)은 표시로 구분한다. 2차 보도를 거친 수치는 [2차]로 표시했다.

## 1. Steam 리뷰 마이닝 / NLP: 긍정·부정 리뷰와 연관된 주제

### Takeaway
대규모 Steam 리뷰 연구는 일관되게 "부정 리뷰는 버그보다 설계 문제를, 긍정 리뷰는 분위기·미학을 말한다"는 방향을 보인다. 다만 협동·호러·로그라이크·익스트랙션 장르만 따로 잘라 본 공개 학술 연구는 찾지 못했다.

### Cited Findings
- [데이터, 2018/2019] Lin, Bezemer, Zou, Hassan "An Empirical Study of Game Reviews on the Steam Platform" (Empirical Software Engineering): 6,224개 게임 리뷰 분석. — [Springer DOI](https://link.springer.com/10.1007/s10664-018-9627-4)
- [데이터, 2차] 위 연구에서 부정 리뷰의 57%가 게임 설계를 언급, 버그 언급은 17%. 버그를 언급한 리뷰의 42%는 오히려 긍정 리뷰. — [Game Developer](https://gamedeveloper.com/business/steam-reviews-study-suggests-bad-design-not-bugs-irks-players-most); [mein-mmo](https://mein-mmo.de/en/bugs-stoeren-kaum-gamedesign-schon,233013)
- [데이터, 2차] 같은 연구: 리뷰는 보통 약 13시간 플레이 후 작성되지만, 부정 리뷰의 대다수는 첫 7시간 안에 작성된다. 부정 리뷰를 부르는 버그는 진행을 막는 심각한 버그인 경우가 많다. — [PC Gamer](https://www.pcgamer.com/steam-study-finds-users-leave-negative-reviews-more-quickly-than-positive-ones); [Kotaku](https://kotaku.com/deep-study-of-10-million-steam-reviews-is-absolutely-fa-1825908713)
- [데이터, 2025] Guzsvinecz (MDPI Computers 14(8):339): 소울라이크 21종의 Steam 리뷰 993,932건을 LDA로 분석. 긍정 리뷰는 미학·분위기, 부정 리뷰는 게임플레이 메커니즘·기술 문제에 집중. 감정 톤도 유의하게 다름. — [MDPI](https://www.mdpi.com/2073-431X/14/8/339) (본문 403으로 직접 열람 실패, 초록/검색 스니펫 기준)
- [데이터] Robocraft 리뷰를 BERTopic+사전기반 감성분석으로 추적: 진행(progression) 시스템 개편에 맞춰 지속적인 부정 감성 전환이 나타남. — [Atlantis Press](https://www.atlantis-press.com/article/126028676.pdf)
- [방법론] LDA·NMF·BERTopic 비교 연구(No Man's Sky 사례)에서 BERTopic 응집도 0.279. — [Tong, Willcock, Sun (UHRA)](https://uhra.herts.ac.uk/id/eprint/11234/1/accepted_version.pdf)
- [데이터, 2025] Abdelqader "Using Generative AI to Uncover What Drives Player Enjoyment in PC and VR Games" (arXiv, v5 2025-11-29): Phi-4 소형 LLM으로 Steam·Meta Quest 리뷰를 구조화해 설계 요소·수익모델과 즐거움의 관계를 분석. 초록에 구체 특징명은 없음. — [arXiv](https://arxiv.org/abs/2508.16596)

### Inferences
- 첫 7시간 안의 부정 리뷰 집중은 협동 던전 게임에서 "첫 세션~첫 주말" 경험(로비 연결, 첫 사망, 첫 수익)이 리뷰 점수를 결정한다는 뜻으로 읽힌다.
- "버그는 용서되지만 설계는 안 된다"는 결과는 프렌드슬롭 계열이 거친 물리·버그에도 매우 긍정 리뷰를 받는 현상(아래 4절 Zukowski의 "jank 허용")과 맞는다. 단, 진행을 막는 버그(접속 실패, 세이브 손실)는 예외로 봐야 한다.
- 분위기·미학이 긍정 리뷰의 중심이라는 소울라이크 결과는 던전 분위기 투자 근거가 되지만, 장르가 달라 직접 일반화는 조심해야 한다.

### Gaps
- 협동/호러/로그라이크/익스트랙션 장르별 Steam 리뷰 키워드 상관 연구는 찾지 못했다. 위 연구들은 전체 Steam 또는 단일 장르(소울라이크) 대상이다.
- Lin et al. 수치는 2차 보도 기준이며 원문 표를 직접 확인하지 못했다. 데이터 수집 시기는 2010년대라 2020년 이후 시장과 차이가 있을 수 있다.
- arXiv 2508.16596의 PDF 본문 텍스트를 추출하지 못해 구체적 특징·효과크기는 없다.

## 2. Quantic Foundry 게이머 동기 데이터

### Takeaway
Quantic Foundry는 12개 동기 모델을 공개했지만 협동 서바이벌·호러·로그라이크 장르별 동기 프로필은 공개 자료에서 찾지 못했다. 공개된 것 중 쓸 만한 것은 "협동 모드의 매력은 성별·연령에 걸쳐 안정적"이라는 2016년 데이터다.

### Cited Findings
- [모델] 12개 동기: Destruction, Excitement, Competition, Community, Challenge, Strategy, Completion, Power, Fantasy, Story, Design, Discovery. Excitement = 빠른 템포·액션·놀람·스릴, Community = 팀 소속·채팅·상호작용. — [Gamer Motivation Model Reference](https://quanticfoundry.com/wp-content/uploads/2019/04/Gamer-Motivation-Model-Reference.pdf)
- [방법] 장르는 설문에서 직접 묻지 않고, 응답자가 즐기는 타이틀 목록과 IGDB 태그로 추론. 장르 리포트는 45만+ 응답 기반(유료). 샘플은 자기선택(약 80%가 SNS 공유로 유입). — [Quantic Foundry reports](https://quanticfoundry.com/reports); [Notes on v2.4 sample](https://quanticfoundry.com/?p=7844)
- [해설, QF] 슈터 장르 기대 동기는 Destruction·Excitement·Community. — [Quantic Foundry 블로그](https://quanticfoundry.com/?p=1912)
- [데이터, 2016-07-21] 1,200명+ 설문: 협동이 경쟁보다 인기. 같은 방 로컬 협동이 온라인 협동보다 약간 높음. 모르는 사람과의 온라인 플레이는 친구와보다 전반적으로 낮음. 로컬 협동은 "연령에 따라 매력이 안정적인 유일한 모드". — [Game Developer](https://gamedeveloper.com/design/survey-co-op-more-popular-than-competitive-multiplayer-especially-if-it-s-local); [MCV/UK](https://mcvuk.com/development-news/co-operative-multiplayer-more-appealing-than-competitive-modes-research-finds/)
- [데이터, QF] 연령 상관: 경쟁 모드 약 -.28~-.29, 협동 모드(온라인·로컬) 약 -.05~-.09. Community 동기의 연령 상관 -.18. Community는 12개 동기 중 성별 차이가 가장 작음. — [Quantic Foundry ?p=4681](https://quanticfoundry.com/?p=4681); [Gender differences in gaming (2015)](https://quanticfoundry.com/2015/08/28/gender-differences-in-gaming/)

### Inferences
- "친구와 하는 협동"은 연령·성별을 가리지 않는 넓은 매력 축이고, "모르는 사람과"는 확연히 약하다. 친구 그룹 전제 설계(공개 매칭 비중 낮춤)와 맞는다.
- 협동 호러/던전 플레이어의 동기를 QF 언어로 매핑하면 Excitement·Community·Discovery가 후보지만, 이는 데이터가 아니라 추론이다.

### Gaps
- 협동 서바이벌·호러·로그라이크·익스트랙션 장르의 QF 동기 프로필은 공개 자료에 없음(유료 리포트 영역).
- 2016년 협동 설문의 모드별 수치(차트)는 텍스트로 확보하지 못함.

## 3. 협동 플레이·사회적 실재감·음성/근접 음성, 바이럴·스트리머 효과

### Takeaway
학술 근거는 "음성은 사회적 강도와 실재감을 높인다"는 정성·소표본 연구가 대부분이고, 근접 음성 자체를 통제실험한 연구는 찾지 못했다. 시장 쪽 근거는 근접 음성·슬랩스틱 실패·클립 가능한 순간이 스트림/짧은 영상으로 퍼지며 판매 급등을 만든다는 해설이 다수이고, 저가·그룹 구매 구조가 수치로 뒷받침된다.

### Cited Findings
- [연구] Wadley, Carter, Gibbs (Human-Computer Interaction, 2015): 음성은 온라인 게임을 "더 강하게 사회적으로" 만들지만 정체성 놀이·멀티태스킹 여지는 줄인다. — [Taylor & Francis](https://www.tandfonline.com/doi/10.1080/07370024.2014.987346)
- [연구] DiGRA "From text to talk": VoIP는 높은 실재감(presence)을 통해 독특하고 즐거운 사회적 경험을 지원. — [DiGRA](https://dl.digra.org/index.php/dl/article/view/52)
- [연구] Portal 2 실험(Waterloo): 플레이어는 음성을 선호했지만, 상호의존 행동 조율에는 게임 내 협동 의사소통 메커니즘(핑 등)도 필요하다고 봄. 둘 다 있을 때 수행이 가장 좋음. — [UWSpace](https://uwspace.uwaterloo.ca/handle/10012/11479)
- [데이터, 2026-03] AppMagic: 2025년 Steam 프리미엄 판매 상위 R.E.P.O. 1,850만, PEAK 1,540만, RV There Yet? 570만 카피. 누적: Lethal Company(2023-10, $9.99) 1,900만+ 카피·$2.25억+, R.E.P.O.(2025-02, $9.99) 1,900만·$1.52억+, PEAK(2025-06, $7.99) 1,650만+·약 $0.98억, Content Warning(2024-04, $7.99) 1,300만·$0.776억+, RV There Yet?(2025-10, $7.99) 660만+·$0.453억+, Phasmophobia(2020-09, $19.99) $2.85억+. 대부분 $5~20, 4인 그룹 구매 합계 $20~80. — [AppMagic](https://appmagic.rocks/blog/friendslop-steam-games-2025)
- [해설, AppMagic] 성공 요인: 저마찰(싸고 짧은 약속), 2~4인 설계로 1구매가 여러 구매로 번짐, 짧은 세션, TikTok/YouTube/스트림에 잘 퍼지는 혼돈·웃긴 장면, 세션 기반이라 제작·밸런스가 단순. — [AppMagic](https://appmagic.rocks/blog/friendslop-steam-games-2025)
- [데이터, 2024-04] Content Warning 무료 배포 24시간 동안 620만 명 보유, 최고 동접 204,439. — [GamesRadar](https://gamesradar.com/a-24-hour-free-giveaway-sent-steams-new-viral-co-op-mega-hit-to-the-moon-with-62-million-owners-after-its-first-day); [PC Gamer](https://pcgamer.com/games/horror/april-fools-phenom-content-warning-draws-in-more-than-204000-concurrent-players)
- [해설] Lethal Company는 근접 음성이 만든 혼돈, 예상치 못한 몬스터 조우, 슬랩스틱 집단 실패를 보여주는 Twitch/YouTube 스트리머 덕에 폭발. 협동 호러는 "하는 것"이 아니라 "보고·스트리밍하고·클립 따고·공유하는 것"이 됨. — [dev.ua (2026-08-07)](https://dev.ua/en/news/the-friendslope-phenomenon-how-friendly-chaos-and-ukrainian-indie-hits-took-over-the-gaming-industry); [Inkl](https://www.inkl.com/news/what-is-friendslop-and-why-is-it-taking-over-gaming-in-2026)
- [해설, Zukowski 2026-07-30] 프렌드슬롭 성공에는 다듬어진 조작·물리보다 "웃긴 판타지"가 중요하고, 플레이어는 잦은 신작에 보상한다. 장르 팬층은 "jank" 허용도가 높다. — [How To Market A Game](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated)
- [해설, 비판] 이 하위장르 일부는 적은 콘텐츠를 다 보고 나면 신선함이 빨리 사라진다. — [Superjump](https://www.superjumpmagazine.com/the-loneliness-of-friendslop/); 반론: 친구용 설계가 곧 "slop"은 아님 — [AV Club](https://www.avclub.com/not-every-co-op-game-is-friendslop)

### Inferences
- 근접 음성은 "실재감·사회적 강도"를 올리는 쪽으로 근거가 모이지만, Portal 2 결과처럼 음성만으로는 조율이 부족하다. 음성 + 최소한의 게임 내 신호(핑, 손짓)를 같이 두는 편이 근거와 맞다.
- 바이럴 성공작 대부분이 $8~10 가격대에 4인 구매를 전제로 한다. 가격은 "친구 3명을 설득하는 비용"으로 작동한다.
- "공유된 실패가 재미"라는 주장은 해설 수준 근거만 있고, 통제 연구는 없다.

### Gaps
- 근접 음성 vs 전역 음성의 즐거움 차이를 측정한 통제 실험은 찾지 못함.
- 관전(사망 후 관전) 효과, "공유된 실패" 효과의 정량 연구는 찾지 못함.
- 스트리머 노출과 판매/동접의 정량 상관(예: Twitch 시청시간 대비 CCU)은 이번 조사에서 확보하지 못함.

## 4. 리텐션·이탈: 첫 몇 주 이후 플레이어를 붙잡는 깊이와 감쇠 곡선

### Takeaway
프렌드슬롭 계열은 극단적인 "급등 후 급락"을 보인다: D30 리텐션 약 3%(Content Warning 3%), 반면 콘텐츠 깊이가 있는 비대칭/수사형 호러(Dead by Daylight 11.3%, Phasmophobia 5.3%)는 더 높다. 장르 전체 관점에서는 1위 게임이 니치 동접의 50%를 잡았다가 3~9개월 안에 약 10%로 떨어지고, 수요는 다음 신작으로 이동한다. 장기 생존작(Phasmophobia)은 대형 업데이트마다 동접이 크게 반등했다.

### Cited Findings
- [데이터, AppMagic 2026-03] D1/D7/D14/D30 리텐션: Content Warning(2025) 19.8% / 4.4% / 3.6% / 3%; Phasmophobia 28.5% / 11.2% / 8.9% / 5.3%; Dead by Daylight 36.7% / 18.5% / 15.5% / 11.3%; 비교용 Ball x Pit 68.1% / 28.2% / 14.3% / 4.7%. 프렌드슬롭 평균 D30 약 3%. — [AppMagic](https://appmagic.rocks/blog/friendslop-steam-games-2025)
- [데이터, AppMagic 2025 평균] Phasmophobia 일 활성 약 19.2만, 월 활성 약 180만. — [AppMagic](https://appmagic.rocks/blog/friendslop-steam-games-2025)
- [데이터, Zukowski 2026-07-30] 16개 협동 파티 게임(2021-10~2026-07) 주간 동접 합산: 니치 동접 피크 2023-12 Lethal Company 출시 시 약 19.7만 → 2025-03 R.E.P.O. 출시 시 약 28.1만(신기록) → MECCHA CHAMELEON(2026-06) 약 35만. 피크 점유율: Content Warning 47%, Chained Together 48%, PEAK 50%, RV There Yet 50%, Mage Arena 11.75%. 일반화: 상위작은 50%+ 점유 후 3~9개월 내 약 10%로 하락. — [How To Market A Game](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated)
- [데이터] Mage Arena 첫 주 62.4만 카피, 순매출 $3,698,080(GameDiscoverCo 인용). 점유율 11.75%로도 수익성 있음. — [How To Market A Game](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated) (원문 링크가 다른 기사를 가리켜 인용 오류 가능성 있음)
- [해설, Zukowski] 니치는 포화가 아니라 "몇 달마다 새 게임을 원하는 굶주린" 관객이고, 관객 총량은 오르내리며 증가 추세. — [How To Market A Game](https://howtomarketagame.com/2026/07/30/is-friendslop-saturated); [Game World Observer 2026-08-03](https://gameworldobserver.com/2026/08/03/analyst-there-are-many-games-in-the-friendslap-niche-but-it-is-not-oversaturated)
- [데이터] Lethal Company 최고 동접 240,817(2023-12-03, 출시 약 6주 후). — [SteamDB](https://steamdb.info/app/1966720/charts); 이후 스냅샷 2025-06 약 5,407명(날짜 표기 불명확) — [검색 스니펫, dotesports](https://dotesports.com/?p=1186497)
- [데이터] Phasmophobia 최고 동접 112,717(2020-10-31 전후). Apocalypse 업데이트 후 56,305로 급등(동접 3배), Exposition 업데이트 후 62,448(당시 출시 후 최고). — [NME](https://www.nme.com/news/phasmophobia-update-surges-player-count-to-highest-since-launch-3034692); [GamesRadar](https://gamesradar.com/phasmophobia-player-count-triples-after-apocalypse-update)
- [데이터, 2025-02] Phasmophobia 2025 로드맵(리워크, 새 도구, 시즌 이벤트, 새 맵) 발표, 콘솔 판매 200만+. — [Gematsu](https://www.gematsu.com/2025/02/phasmophobia-2025-updates-roadmap-announced)
- [데이터, 2025-11, 신뢰도 낮음] R.E.P.O.가 출시 급등 후 자연 감소, 약 4.4만 동접 유지. 홍보성 기사이며 기준점 없음. — [Technosports](https://technosports.co.in/repos-frightening-success-inside-the-player/)

### Inferences
- 친구 그룹 대상 협동 게임의 기본값은 "한두 주말 소비 후 이탈"이다. D30 3% 수준이 이 장르의 정상치이므로, 장기 리텐션이 목표라면 Phasmophobia(5.3%)·DbD(11.3%)처럼 숙련·지식 축적(증거 판별, 맵 숙지, 빌드)이 있는 깊이가 필요하다.
- 장르 수요가 다음 신작으로 이동하는 구조이므로, 소규모 팀이라면 "장기 운영형"보다 "출시 피크 + 주기적 대형 업데이트로 재점화(Phasmophobia 패턴)"가 데이터와 맞는다.
- 11.75% 점유로도 첫 주 $3.7M 사례는 1위가 아니어도 이 니치에서 상업적으로 성립할 수 있음을 보여준다.

### Gaps
- PEAK, R.E.P.O., Lockdown Protocol의 동일 기간 기준(예: 출시 후 30/90/180일) 동접 감쇠 비율은 확보하지 못함. SteamDB 차트에서 직접 뽑아야 함.
- Lockdown Protocol 관련 데이터는 어떤 출처에서도 찾지 못함.
- "어떤 콘텐츠 깊이(맵 수, 몬스터 수, 메타 진행)가 리텐션을 얼마나 올렸나"를 게임 간 비교한 연구는 없음.

## 5. 공포·긴장 설계와 게임 필(juice)의 효과

### Takeaway
공포와 즐거움은 역U자 관계다(너무 약해도 너무 강해도 재미가 떨어짐). 게임 필(juice)도 같은 모양으로, 없음과 극단은 모두 플레이 시간·경험·동기를 낮추고 중간~높음이 가장 좋다. 피드백은 "성공에 따라 달라질 때" 동기를 올린다.

### Cited Findings
- [데이터, 2020] Andersen, Schjoedt, Price, Rosas, Scrivner, Clasen "Playing With Fear: A Field Study in Recreational Horror" (Psychological Science): 덴마크 상업 귀신의 집(Dystopia Haunted House)에서 110명(12~57세) 심박 측정·영상 기록. 즐거움과 자가보고 공포는 역U자 관계. 공포 체감은 큰 규모 심박 변동과 선형, 즐거움은 작은 규모 심박 변동과 역U자. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7734554); [APS Observer](https://www.psychologicalscience.org/observer/playing-with-fear)
- [데이터, 2020] Kao "The effects of juiciness in an action RPG" (Entertainment Computing): N=3,018, juice 수준만 다른 4버전(없음/중간/높음/극단). 없음과 극단 모두 플레이 시간·플레이어 경험·내적 동기·수행이 중간·높음보다 낮음. — [X-MOL 초록](https://www.x-mol.com/paper/1307980428882448384); [Improbable Research](https://improbable.com/tag/rpg/)
- [데이터, CHI 2024] Kao, Ballou, Gerling, Breitsohl, Deterding "How does juicy game feedback motivate?": 2x2+통제 설계. 성공 의존(success-dependent) 피드백은 효능감·유능감·호기심을 모두 높였고, 증폭(amplification)은 예상과 달리 낮춤(통제감 저해 가능성). 불확실한 성공이 호기심을 만드는 순간 단위 몰입 요인이라고 주장. — [Imperial Spiral](https://spiral.imperial.ac.uk/entities/publication/253c32f5-d124-4a23-88b5-9aaaf114608d)
- [해설, 개발자] 협동 호러에서 플레이어는 "숫자의 안전"을 느끼며, 팀원이 흩어지거나 죽을 때 긴장이 오른다. — [Game Developer, Cursed Companions](https://gamedeveloper.com/design/how-we-developed-the-co-op-horror-game-cursed-companions)

### Inferences
- 공포 강도는 "최대"가 아니라 "조절 가능한 중간"을 목표로 해야 하며, 긴장-이완 리듬(작은 변동의 반복)이 즐거움과 연관된다는 근거가 있다.
- 던전 전투·수집 피드백은 화려함 자체보다 "플레이어 행동의 성공/실패에 따라 달라지는" 피드백이어야 동기를 올린다. 무조건 화면 흔들림·파티클 증폭은 역효과 가능.
- 협동에서는 "함께 있음"이 공포를 낮추므로, 분리(흩어짐)와 팀원 손실이 긴장의 주요 레버라는 개발자 해설과 맞는다.

### Gaps
- Phasmophobia 등 협동 호러 게임 자체의 생리 측정·공포 곡선 연구는 찾지 못함.
- 귀신의 집 결과는 오프라인·단체 관람 맥락이라 1인칭 협동 게임에 직접 적용은 추론이다.
- 근접 음성과 공포(웃음이 공포를 깎는지, 증폭하는지)의 상호작용 연구는 찾지 못함.
