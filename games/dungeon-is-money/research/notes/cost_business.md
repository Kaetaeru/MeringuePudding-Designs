# 던전은 돈이다 — 개발비, 제작 계획, 비즈니스 모델 (숫자 중심 메모)

> 조사일: 2026-12-01. 환율은 **1 USD = 1,400 KRW로 가정**했다(출처 없음, 예산을 짤 때 그때 환율로 바꿀 것). "추정"이라고 적힌 숫자는 인용한 근거로 계산한 것이고, 출처가 직접 말한 숫자가 아니다.
> 기획 범위 참고(README 14장, 07, 12, 14 문서): 클래스 3개 레벨 1~15, 몬스터 약 33종(뼈대 묶음 6개와 따로 만드는 2종), 아이템 약 120개, 굴 3개가 에셋 한 벌을 같이 씀, 이름 있는 NPC 13명과 관문지기·사제, 근접 음성, 물리로 잡고 던지기, 호스트 넘기기, Godot 4 + GodotSteam + Jolt, Windows Steam 얼리 액세스.

## 1. 한국 인디 개발 인건비(연봉, 계약 단가)와 비교작의 팀 규모·기간

### Takeaway
2025년 국내 개발자 평균 연봉은 연차에 따라 약 3,200만 원(신입)에서 5,700만 원(10년 차)이고 전체 평균은 4,288만 원이다. 4대보험과 퇴직금을 더하면 1인당 월 약 360만~430만 원이 든다(추정). 비교작 셋은 모두 이미 출시 경험이 있는 개발자가 만들었고, 얼리 액세스에 들고 나온 범위도 이 기획보다 훨씬 작았다.

### Cited Findings
**국내 연봉과 인건비 기준**
- 2025년 개발자 연차별 평균 연봉: 0년 차 3,159만 원, 1년 차 3,243만, 2년 차 3,445만, 3년 차 3,670만, 4년 차 3,904만, 5년 차 4,212만, 6년 차 4,486만, 7년 차 4,792만, 8년 차 5,116만, 9년 차 5,433만, 10년 차 5,704만 원. 전체 평균 4,288만 원, 평균 인상률 6.08%. 통계청, 워크피디아, 잡코리아·사람인·원티드·잡플래닛 자료를 합쳤다고 하며 표본 수는 밝히지 않았다. 게임 직군만 따로 본 수치는 아니다(2025-09-02) — [그룹바이 2025 개발자 연봉](https://groupby.kr/blog/%EC%A7%81%EB%AC%B4%EB%B3%84-%EC%84%B8%EB%B6%80-%EC%97%B0%EB%B4%89-%EB%B6%84%EC%84%9D-1%ED%83%84-2025-%EA%B0%9C%EB%B0%9C%EC%9E%90-%EC%97%B0%EB%B4%89-%ED%98%84%EC%8B%A4-%EC%97%B0%EC%B0%A8%EB%B3%84)
- 같은 글은 "게임 클라이언트", "게임 서버"를 세부 직군으로 나눴지만 금액은 그림 차트에만 있어 텍스트로 확인하지 못했다 — [그룹바이](https://groupby.kr/blog/%EC%A7%81%EB%AC%B4%EB%B3%84-%EC%84%B8%EB%B6%80-%EC%97%B0%EB%B4%89-%EB%B6%84%EC%84%9D-1%ED%83%84-2025-%EA%B0%9C%EB%B0%9C%EC%9E%90-%EC%97%B0%EB%B4%89-%ED%98%84%EC%8B%A4-%EC%97%B0%EC%B0%A8%EB%B3%84)
- 2026년 최저임금은 시급 10,320원, 월 환산(209시간) 2,156,880원 — [비즈폼 2026 최저임금 환산표](https://www.bizforms.co.kr/guide365/254)
- 2026년 4대보험 사업주 부담: 국민연금 9.5%의 절반인 4.75%(블로그마다 9%와 9.5%가 엇갈림), 건강보험 7.19%의 절반인 3.595%(장기요양 별도), 고용보험 0.9%에 규모별 추가분. 산재보험은 업종별로 다르다 — [위키독스 4대보험 요율 2026](https://wikidocs.net/blog/@insightbridge/19542/); [잡가이버 2026 최저임금](https://jab-guyver.co.kr/1102)
- KOSA(한국소프트웨어산업협회)의 2025년 적용 SW기술자 일평균임금은 396,307원으로 2024년(380,435원)보다 4.2% 올랐다. 공공 SW 사업에서 인건비를 정할 때 쓰는 평균값이다 — [바이라인네트워크](https://byline.network/2024/12/4-249/)
- 2026년 적용 SW기술자 평균임금은 전년보다 4.7% 올랐다. 일평균임금은 월평균임금을 20.6일로 나눈 값이고, 기본급, 수당, 상여금, 퇴직급여충당금, 4대보험 회사 부담분이 모두 들어 있다. 직무별 금액은 표 그림에만 있어 확인하지 못했다(2026-02-12 게시) — [04noti 2026 SW기술자 노임단가](https://04noti.com/2026%EB%85%84-%EC%86%8C%ED%94%84%ED%8A%B8%EC%9B%A8%EC%96%B4-%EA%B8%B0%EC%88%A0%EC%9E%90-%ED%8F%89%EA%B7%A0%EC%9E%84%EA%B8%88-%EB%85%B8%EC%9E%84%EB%8B%A8%EA%B0%80/)
- 콘진원 2024 게임산업 종사자 노동환경 실태조사(1,510명): 포괄임금제를 적용받는 비율 69.9%, 50인 미만 기업은 90% 이상. 평균 주 44.4시간, 크런치 때 주 최대 56.1시간 — [디지털데일리 2025-01](https://m.ddaily.co.kr/page/view/2025010309115769143)
- 해외 참고: GDC 2025 연봉 조사에서 미국 게임업계 평균은 14만 2천 달러, 중간값은 12만 9천 달러 — [GamesBeat](https://gamesbeat.com/?p=310265)

**비교작의 팀 규모와 기간**
- *Lethal Company*: Zeekerss 혼자 만들었다. Roblox에서 시작해 여러 게임에 수만 시간을 쓴 뒤 Unity로 옮겼다 — [GamesRadar](https://gamesradar.com/lethal-company-was-made-by-one-person-and-now-its-up-there-with-baldurs-gate-3-and-starfield-as-one-of-the-best-selling-steam-games-of-2023); [Push to Talk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies)
- *Lethal Company* 판매 추정치는 계산 방법마다 크게 다르다. 2023년 11월 중순 64.2만 장(총매출 570만 달러, GameDiscoverCo), VG Insights 540만 장(4,300만 달러), Push to Talk는 Boxleiter 방식으로 1,000만 장 이상(1억 달러 이상) — [Game World Observer](https://gameworldobserver.com/2023/11/16/lethal-company-sales-640k-copies-57k-ccu-new-indie-hit-zeekerss); [Push to Talk](https://www.pushtotalk.gg/p/how-lethal-company-sold-10-million-copies). Game Developer는 총매출 1억 1,390만 달러, 순매출 3,360만 달러로 적었다. 이 둘의 차이는 Steam 수수료 30%로는 설명되지 않아 정의를 확인해야 한다 — [Game Developer](https://gamedeveloper.com/business/lethal-company-sold-an-estimated-10-million-copies)
- *R.E.P.O.*(semiwork, 스웨덴 웁살라): 전작 *Voidigo*는 만드는 데 6년이 걸렸고 잘 팔리지 않았다. 그래서 "빨리 실패해 보자"는 생각으로 시작했고, 처음에는 1인용 청소 게임이었다 — [PC Gamer](https://www.pcgamer.com/games/horror/lets-just-fail-quickly-this-time-semiwork-took-a-big-risk-on-repo-after-its-first-game-took-6-years-to-make-and-didnt-sell-very-well); [PC Gamer](https://pcgamer.com/games/horror/repo-dev-says-it-wasnt-actually-inspired-by-lethal-company-and-started-as-a-singleplayer-cleaning-game-it-was-nice-but-far-from-what-repo-is-now). 스튜디오 소개 페이지는 "10명 미만"이라고 적었다(검색 요약 기준, 원문은 확인하지 못함) — [Playnews semiwork](https://www.playnews.gg/en/studios/semiwork-studios)
- *R.E.P.O.*는 2025-02-26 얼리 액세스로 나왔다. 3주가 안 돼 약 310만 장, 총매출 약 2,550만 달러(Gamalytic 추정)라는 수치와 약 150만 장(VG Insights)이라는 수치가 엇갈린다 — [WN Hub](https://wnhub.io/news/indie/item-47358). 2026년에만 670만 장, 4,470만 달러를 팔았다는 추정도 있다 — [Otakukart](https://otakukart.com/r-e-p-o-has-sold-6-7-million-copies-on-steam-in-2026-generating-44-7-million-in-revenue/)
- *Content Warning*(Landfall): 약 10명 팀이 2024년 2~3월 서울에 한 달 머무는 동안 대부분을 만들었다. 개발사는 "실제 개발 기간은 그보다 조금 길다"고 덧붙였다 — [GamesRadar](https://www.gamesradar.com/the-mega-viral-co-op-horror-hit-that-was-free-for-its-first-24-hours-was-mostly-developed-in-a-single-month)

### Inferences
- **1인당 실제 인건비(추정):** 회사가 내는 4대보험(약 9.5~10.5%)과 퇴직금 적립(연봉의 12분의 1, 약 8.3%)을 더하면 연봉의 약 1.19배다. 퇴직금 비율은 법정 일반 기준이고, 이번 조사에서 출처를 따로 찾지는 않았다.
  | 기준 | 연봉 | 실제 비용(×1.19) | 월 | USD/월 |
  |---|---|---|---|---|
  | 최저임금 | 2,588만 | 3,080만 | 257만 | 약 1,830 |
  | 3년 차 | 3,670만 | 4,367만 | 364만 | 약 2,600 |
  | 전체 평균 | 4,288만 | 5,103만 | 425만 | 약 3,040 |
  | 7년 차 | 4,792만 | 5,702만 | 475만 | 약 3,390 |
- **외주 개발자 단가의 상한선:** KOSA 2025 일평균 396,307원 × 20.6일 = 월 약 816만 원이다. 2026년 값(+4.7%)은 일 약 41.5만 원, 월 약 855만 원으로 추정한다. 공공 SW 사업 기준이라 인디 프리랜서 시장보다 높고, 정부지원사업 인건비를 짤 때의 상한으로 쓰는 편이 맞다.
- **팀 시나리오(얼리 액세스까지의 인건비, 추정):**
  - A. 혼자 + AI 코딩, 18개월: 최저임금 수준으로 자기 급여를 환산하면 257만 × 18 = **약 4,620만 원**. 실제 현금으로는 0일 수도 있다.
  - B. 2인(프로그래머 겸 기획 1명, 3D 모델·애니 1명), 18개월: 425만 × 2 × 18 = **약 1억 5,300만 원**.
  - C. 4인(프로그래머 2명, 3D 1명, 애니·테크아트 1명), 24개월: 425만 × 4 × 24 = **약 4억 800만 원**.
- 세 비교작은 모두 ① 앞선 게임을 내 본 경험이 있었고 ② 얼리 액세스 범위가 맵 몇 개와 몬스터 십여 종 수준이었다(제품 이해 기준의 추정). 이 기획의 첫 범위(레벨 1~15, 굴 3개, 몬스터 33종, 호스트 넘기기)는 그보다 훨씬 크다. 작은 팀이라면 얼리 액세스 1.0 범위를 1티어 굴과 레벨 1~4 정도로 줄이고, 나머지를 업데이트로 미루는 편이 비용 위험을 크게 줄인다.
- 포괄임금제가 흔하고(69.9%) 크런치가 늘고 있어서, 인원이 적을수록 일정이 밀릴 때 인건비가 바로 늘어난다. 예산에 15~25% 예비비를 두는 것을 권한다(경험칙, 출처 없음).

### Gaps
- 게임 클라이언트 프로그래머, 3D 아티스트, 애니메이터, 사운드 디자이너, UI 디자이너의 **직군별 국내 연봉**은 찾지 못했다. 게임잡, 원티드, 사람인 페이지는 그림이나 로그인 뒤에 있어 텍스트로 확인할 수 없었다.
- KOSA 2026년 직무별 금액(응용SW개발자, UI/UX 디자이너)은 PDF 표가 그림이라 읽지 못했다.
- 국민연금 2026년 요율(9%와 9.5%)은 공식 고시로 확인하지 못했다.
- *Content Warning*이 "게임잼에서 시작했다"는 설명은 이번에 찾은 출처로 확인되지 않았다. 출처들은 "한 달 동안 집중 개발"이라고만 적었다.
- *R.E.P.O.* 누적 판매에 대해 "2026-10-30 Alinea 추정 약 2,870만 장, 2억 1,350만 달러"라는 검색 요약이 있었지만 원문 링크를 확인하지 못해 뺐다.
- *Lethal Company*의 실제 개발 기간(첫 작업부터 얼리 액세스까지 몇 개월)은 출처마다 달라 확인하지 못했다.

## 2. 외주 단가(로우폴리 캐릭터, 몬스터, 소품, 리깅·애니, 효과음, 음악, UI 아이콘, 캡슐 아트, 트레일러)

### Takeaway
글로벌 마켓의 3D 모델러와 애니메이터는 시간당 중간값 17~30달러, 숙련자는 35~60달러다. 국내 크몽 예시는 캐릭터 한 명(모델, 텍스처, 리깅)에 50만 원, 애니메이션까지 넣으면 100만 원이다. 기획 범위를 모두 외주로 돌리면 약 4,300만~1억 8,400만 원으로 추정된다. 캡슐 아트는 250달러부터 수천 달러, 트레일러는 500달러에서 6,000달러 사이가 인디 범위다.

### Cited Findings
- Upwork 자체 집계: 3D 모델러 시간당 중간값 17~30달러, 3D 애니메이터 17~30달러, 고급 애니메이터 60달러, 미국 3D 모델러 35~45달러. 날짜는 적혀 있지 않다 — [Upwork 3D artists cost](https://www.upwork.com/hire/3d-artists/cost/); [Upwork 3D animators cost](https://www.upwork.com/hire/3d-animators/cost/); [Upwork US 3D modelers](https://www.upwork.com/hire/3d-modelers/us/)
- Upwork의 게임 에셋 의뢰 예산은 시간당 5~35달러, 리깅·애니 의뢰는 10~20달러였다. 의뢰하는 쪽이 제시하는 단가는 시장 중간값보다 낮다 — [Upwork 의뢰 예시](https://www.upwork.com/freelance-jobs/apply/Game-Asset-Artist-Low-Poly-Models-for-Unity-Unreal-Engines_~021988696538871012764); [Upwork 리거 의뢰](https://www.upwork.com/freelance-jobs/apply/Character-Artist-Rigger-for-Pixel-Art-Game-Blender-Mixamo_~022077999181264925763/)
- Fiverr의 로우폴리 캐릭터 상품은 보통 기본(텍스처·리깅 없음), 중간(텍스처), 프리미엄 세 단계이고, 리깅은 위 단계에 포함되는 경우가 많다. 리뷰에서 보이는 가격은 50~100달러 정도였지만 자료가 적고 날짜도 불분명하다 — [Fiverr 예시 1](https://www.fiverr.com/kayabynifty/model-3d-low-poly-character-for-game-animation-and-rig); [Fiverr 예시 2](https://fiverr.com/lexa_studio/create-low-poly-3d-character-modeling-with-rigging-and-animation-for-games)
- 크몽 국내 예시(코넛스튜디오): STANDARD 10만 원(단순한 형태, 3일, 수정 없음), DELUXE 50만 원(새 모델, 텍스처, 리깅, 7일, 수정 2회), PREMIUM 100만 원(애니메이션 포함, 14일, 수정 2회). 모든 단계에 상업적 이용이 포함되고, 난이도에 따라 견적이 바뀔 수 있다 — [크몽 gig 451418](https://kmong.com/gig/451418)
- 캡슐 아트: 최소 250달러에서 수천 달러(Chris Zukowski 가이드 요약). 1,000달러 마케팅 예산 예시에서는 메인 캡슐 한 벌에 400달러를 잡았다 — [Steam Page Analyzer 마케팅 예산](https://www.steampageanalyzer.com/blog/indie-game-marketing-budget); [Steam Page Analyzer 1,000달러 예산](https://www.steampageanalyzer.com/blog/indie-game-marketing-1000-budget)
- 트레일러(Derek Lieu의 등급 요약): 신인 편집자 500~1,000달러, 혼자 일하는 전문가 3,000~6,000달러, 인디 편집자와 외주 협업 1만~2만 달러, AAA 트레일러 하우스 4만~10만 달러 이상. 선금 50%가 일반적이다 — [Steam Page Analyzer 개발비](https://www.steampageanalyzer.com/blog/indie-game-development-costs)

### Inferences
- **기획 범위로 센 에셋 수(추정, 14 아트 디렉션 7.3~7.4절과 07 몬스터 도감 기준):**
  - 사람형 캐릭터 약 22개: 플레이어 클래스 3, 이름 있는 NPC 13, 관문지기·사제 2, 손님 변형 약 4. 각 2,000~3,000 삼각형.
  - 몬스터 약 33종. 그중 언데드 사람형(스켈레톤, 좀비, 구울, 가스트, 와이트, 미라, 뱀파이어 스폰, 아우렌 왕)은 사람형 뼈대를 같이 쓰므로 모델만 새로 만들면 된다. 영 레드 드래곤과 퍼플 웜은 6,000~8,000 삼각형에 뼈대와 애니메이션을 따로 만들어야 한다.
  - 소품: 손에 드는 물건과 전리품 약 120개(50~500 삼각형), 가구·상자·관 약 40개, 던전 타일 킷 약 80조각.
  - 애니메이션: 뼈대 묶음 6개 × 12~20클립과 1인칭 손·무기 약 25클립을 합쳐 약 100~150클립.
- **전부 외주할 때 비용(추정, 크몽과 Upwork 단가를 대입):**
  | 항목 | 수량 | 단가 근거 | 합계(KRW) |
  |---|---|---|---|
  | 사람형 캐릭터(모델, 텍스처, 리깅) | 22 | 크몽 DELUXE~PREMIUM 50만~100만 | 1,100만~2,200만 |
  | 몬스터 | 33 | 50만~150만(큰 몬스터는 위쪽) | 1,650만~4,950만 |
  | 소품·가구 | 160 | 1~3시간 × 17~35달러 = 2.4만~14.7만 | 380만~2,350만 |
  | 던전 킷 | 80 | 같은 단가 | 190만~1,180만 |
  | 애니메이션 | 약 120클립 | 2~6시간 × 17~50달러 | 570만~5,040만 |
  | UI 아이콘(아이템, 능력) | 약 180 | 0.5~1.5시간 × 17~35달러(근거 약함) | 210만~1,330만 |
  | 캡슐 아트 한 벌 | 1 | 400~3,000달러 | 56만~420만 |
  | 트레일러 | 1~2 | 500~6,000달러 | 70만~840만 |
  | **합계** | | | **약 4,300만~1억 8,400만 원(약 3만~13만 달러)** |
- 소품, 던전 킷, 일부 몬스터를 기성 팩으로 바꾸면(3장) 위 표에서 소품, 킷, 아이콘 비용이 크게 줄어 외주비를 2,000만~6,000만 원 수준으로 낮출 수 있다(추정). 다만 14 아트 디렉션 문서가 정한 "팔레트 텍스처 256 × 256 한 장, 각진 로우폴리, 6.5등신"에 맞는 팩을 고르거나 고쳐 써야 한다.
- 모든 모델이 팔레트 텍스처 한 장을 같이 쓰므로 모델마다 텍스처를 그릴 필요가 없다. 외주 견적을 받을 때 "텍스처 없음, 팔레트 UV만"으로 범위를 좁히면 크몽 기준 DELUXE와 STANDARD 사이 단가로 협상할 여지가 있다(추정).
- 단가는 결과물 하나 기준보다 시간 기준(17~50달러)으로 견적 범위를 잡고, 시범 작업 1~2개로 실제 걸린 시간을 재서 다시 맞추는 방식을 권한다.

### Gaps
- **음악 분당 단가, 효과음 맞춤 제작 단가, 성우(주사위 눈 읽기 목소리 4종 × 20줄 = 80줄, NPC 웅얼거림) 단가**는 출처를 찾지 못했다.
- 2D UI 아이콘 한 개당 시장 단가는 찾지 못했다. 위 표의 아이콘 비용은 시간당 단가를 대입한 추정이다.
- 크몽 단가는 판매자 한 명의 예시다. 국내 3D 외주 단가의 분포는 확인하지 못했다.
- ArtStation 마켓의 외주 단가는 조사하지 못했다.

## 3. 기성 에셋(Synty 류 로우폴리 팩, 사운드 라이브러리)과 상업 라이선스 제한

### Takeaway
Synty 구독(All Access Pass)은 상업 게임에 쓸 수 있고 한 라이선스에 5석이다. 다만 생성형 AI에 쓰는 것, 재판매하는 것은 따로 라이선스가 필요하다. Unity 에셋 스토어 에셋은 다른 엔진에서도 쓸 수 있다고 Unity가 밝혔다. Sonniss GDC 번들은 무료이고 로열티가 없지만 AI 학습에는 쓸 수 없다. Pretendard(OFL)와 Godot(MIT)는 무료이고, 라이선스 문구만 넣으면 된다.

### Cited Findings
- Synty All Access Pass: 상업적 이용이 가능하고 비디오 게임, 보드게임, VR/AR, 콘텐츠·마케팅에 쓸 수 있다. 한 라이선스에 5석, 라이선스마다 매달 10달러 스토어 크레딧이 나온다. 3개월 선불과 12개월 선불(25% 할인)이 있다. 생성형 AI, 상업 인쇄, 재판매, 에이전시 작업에는 따로 라이선스가 필요하다. 개발하는 동안 구독하고 끝나면 해지할 수 있다 — [Synty All Access Pass](https://syntystore.com/products/all-access-pass); [Synty 라이선스 개요](https://syntystore.com/pages/licences-overview); [Synty FAQ](https://syntystore.com/community/faq)
- Synty 가격: 한 페이지에 3개월 선불 월 40달러, 월 30달러가 함께 보인다. 30달러가 연간 요금으로 보이지만 페이지가 직접 그렇게 적지는 않았다. 2024년 Sidekicks 전용 구독은 5석에 월 20달러 — [Synty 스토어 페이지](https://syntystore.com/XjULtz); [Synty Sidekicks 업데이트](https://syntystore.com/blogs/blog/sidekicks-community-update)
- Synty 팩을 한 번 사면 로열티 없이 쓴다 — [Synty One Time Purchase Licence](https://syntystore.com/pages/one-time-purchase-licence)
- Unity 지원 문서: 에셋 스토어 에셋은 EULA를 지키면 다른 엔진에서도 쓸 수 있다. 에셋을 원본 그대로 내려받을 수 있게 배포하는 것은 금지다. Unity가 직접 만든 에셋은 Unity Companion License를 따를 수 있다. SDK 에셋은 판매자 허락 없이 실행 파일에 넣을 수 없다 — [Unity Support](https://support.unity.com/hc/en-us/articles/34387186019988-Can-I-use-assets-from-the-Asset-Store-with-other-engines); [GameFromScratch](https://gamefromscratch.com/using-asset-store-assets-in-other-engines-is-it-legal/); [Unity EULA FAQ](https://assetstore.unity.com/browse/eula-faq)
- Sonniss GDC 게임 오디오 번들: 2015년부터 해마다 무료로 나온다. 2026 번들은 347개 이상 파일, 7.47GB WAV — [Bedroom Producers Blog 2026](https://bedroomproducersblog.com/2026/03/16/sonniss-gdc-2026-bundle/); [Rekkerd](https://rekkerd.org/sonniss-releases-gdc-2026-game-audio-bundle/)
- Sonniss 라이선스: 상업적 이용에 로열티가 없고 출처 표기도 필요 없다(2019년 소개 글). 2024년부터 AI 학습에는 쓸 수 없다. 소리를 고치지 않은 채 다시 배포할 수 없다. 라이선스 원문은 sonniss.com/gdc-bundle-license — [Bedroom Producers Blog 2019](https://bedroomproducersblog.com/2019/03/27/sonniss-gdc-2019-audio-bundle/); [Freesound 포럼](https://freesound.org/forum/legal-help-and-attribution-questions/42190)
- Pretendard: SIL Open Font License. 상업적 이용, 수정, 재배포가 허용되고, 폰트 파일만 따로 파는 것은 금지다. 예약 글꼴 이름이 "Pretendard"라서 고친 판은 다른 이름을 써야 한다 — [Pretendard GitHub](https://github.com/orioncactus/pretendard); [Pretendard 1.3.9 Notice](https://office.dooray.com/cloud-office/help/Hcell/ko_kr/oss/Pretendard-1.3.9_Notice.txt); [OFL 원문](https://opensource.org/license/ofl/)
- Godot: MIT 라이선스. 게임 안 어딘가에 라이선스 문구를 넣기만 하면 되고, 상업 게임도 만들 수 있다. 엔진에 들어간 서드파티 라이브러리도 MIT와 충돌하지 않는다 — [Godot License](https://godotengine.org/license/); [Godot 문서: Complying with licenses](https://docs.godotengine.org/en/stable/about/complying_with_licenses.html)
- Steam의 AI 공개 규칙: 2024년부터 개발자는 생성형 AI 콘텐츠가 미리 만든 것인지 실시간으로 만드는 것인지 공개한다. 2026년 1월 개정으로 공개 대상이 "플레이어가 보고 듣는 AI 생성물"로 좁혀졌고, 코드 어시스턴트 같은 개발 도구는 공개하지 않아도 된다 — [PC Gamer](https://www.pcgamer.com/software/ai/steam-updates-ai-disclosure-form-to-specify-that-its-focused-on-ai-generated-content-that-is-consumed-by-players-not-efficiency-tools-used-behind-the-scenes/); [VGC](https://www.videogameschronicle.com/news/valve-has-significantly-rewritten-steams-rules-for-how-developers-much-disclose-ai-use)

### Inferences
- **비용(추정):** Synty 구독을 18개월 유지하면 월 30~40달러 × 18 = 540~720달러, 약 75만~100만 원이다. 한 번 사는 팩을 고르면 구독을 끊은 뒤에도 출시와 업데이트 걱정이 적다. 반대로 구독으로 받은 에셋을 해지한 뒤 업데이트에 써도 되는지는 라이선스 원문을 다시 확인해야 한다.
- AI 코딩 지원만 쓰면 Steam AI 공개 대상이 아니다(2026년 1월 개정 기준). AI로 만든 그림, 목소리, 음악을 게임에 넣으면 공개해야 하고, Synty 에셋을 AI 도구에 넣는 일은 맞춤 라이선스가 필요하므로 작업 흐름에서 피해야 한다.
- 효과음은 Sonniss 번들(무료)을 바탕으로 쓰고, 주사위 재질별 구르는 소리처럼 이 게임에만 있는 소리는 직접 녹음하거나 따로 맡기는 조합이 가장 싸다.
- 출시 빌드의 라이선스 고지 화면에는 Godot(MIT), Pretendard(OFL 전문), SRD(CC-BY-4.0, 4장), 사운드·에셋 라이선스를 한곳에 모은다.

### Gaps
- Synty 라이선스가 **Godot 엔진 사용을 명시적으로 허용하는지**와 해지 뒤 업데이트에 써도 되는지는 원문을 확인하지 못했다. 가격 페이지 접속이 429 오류로 실패했다.
- GodotSteam과 Jolt Physics의 라이선스는 이번 검색으로 확인하지 못했다. 사전 지식으로는 둘 다 MIT이지만 저장소에서 확인해야 한다.
- Kenney, Quaternius 같은 CC0 로우폴리 팩과 유료 사운드 라이브러리(BOOM, Soundly 등)의 가격과 조건은 조사하지 않았다.
- Steamworks SDK 사용료는 따로 확인하지 않았다.

## 4. 고정비와 법·규제(Steam 수수료, 지역 가격, 부가세, 라이선스, SRD, 등급분류, 음성 채팅, 서버)

### Takeaway
Steam 출시 고정비는 작다. 등록비 100달러(매출 1,000달러에 돌려받음)와 수수료 30%가 전부다. 국내에서 큰 항목은 **게임위 등급분류 수수료**(기본 36만 원, PC·콘솔 한 편에 324만 원까지 나온 사례)다. SRD는 CC-BY-4.0 출처 문구만 넣으면 상업적으로 써도 되지만 상표(D&D)는 쓸 수 없다.

### Cited Findings
**Steam**
- Steam Direct 등록비는 제품마다 한 번 100달러이고, 조정 총매출이 1,000달러가 되면 돌려받는다. 한 출처는 100달러라고 적어 엇갈리지만 1,000달러가 다수설이다 — [presskit.gg](https://presskit.gg/field-guides/how-much-does-steam-take); [Steam Fee Calculator](https://www.steampageanalyzer.com/tools/steam-fee-calculator)
- 수익 배분: 조정 총매출 1,000만 달러까지 Valve가 30%, 1,000만~5,000만 달러 구간은 25%, 5,000만 달러 초과분은 20%. 구간별로 따로 계산하고 게임마다 따로 센다(2018년 도입) — [Fortune](https://fortune.com/2018/12/01/steam-valve-developer-revenue-agreement/); [Neowin](https://www.neowin.net/news/valve-introduces-new-revenue-share-tiers-for-steam-promising-bigger-cuts-for-studios/)
- KRW 가격은 1,000원 단위로만 정할 수 있다(예: 1,599원이나 1,600원은 안 되고 2,000원은 된다) — [Steamworks 통화 문서](https://partner.steamgames.com/doc/store/pricing/currencies?l=koreana)
- 한국 부가세 10%는 가격에 포함되고 Valve가 걷는다. 걷지 않는 나라에서는 Valve가 국경 간 판매로 판다 — [Steamworks Tax FAQ](https://partner.steamgames.com/doc/finance/taxfaq)
- Valve의 지역 가격 권장안은 따르지 않아도 된다. 2025년 권장안 갱신 때 한국과 일본은 59.99달러 기준 3%로 가장 적게 올랐다 — [Steamworks 가격 문서](https://partner.steamgames.com/doc/store/pricing); [PC Gamer](https://pcgamer.com/steams-recommended-prices-go-way-up-in-many-countries-18-in-europe-485-in-argentina)

**D&D SRD**
- SRD 5.2 출처 문구(커뮤니티 사본 기준): "This work includes material from the System Reference Document 5.2 ("SRD 5.2") by Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd." 이어서 CC-BY-4.0 라이선스를 적는다 — [SRD 5.2 Legal 사본](https://nemo-illusionist.github.io/ttrpg_srd_markdown/en/dnd/srd-5.2/00_Legal)
- SRD v5.2.1 영문은 2025-05-01, v5.2.0은 2025-04-22에 나왔다. CC-BY-4.0은 철회할 수 없다. 상업적 이용이 가능하고 출처 표기가 조건이다. "Dungeons & Dragons", "D&D", "Wizards of the Coast" 같은 이름, 로고, 캠페인 세계관은 상표로 남는다. Forgotten Realms는 DMsGuild를 통해서만 쓸 수 있다. 일부 이름은 바뀌었다(Deck of Many Things → Mysterious Deck, Orb of Dragonkind → Dragon Orb). Strahd, Orcus, Tiamat 같은 이름은 SRD에 없다. 비디오 게임을 따로 다룬 안내는 없다(2026-03-02 갱신) — [D&D Beyond SRD](https://www.dndbeyond.com/srd)
- CC 라이선스는 저작권 라이선스라서 "Patent and trademark rights are not licensed" — [EN World 토론](https://enworld.org/threads/cc-is-for-use-with-5th-edition-dungeons-and-dragons-allowed.695946/); [D&D SRD 공식](https://DnD.wizards.com/resources/systems-reference-document)

**국내 등급분류(게임위)**
- 등급분류 수수료는 기본 36만 원에 이용 형태 개수, 장르 계수, 한글화 여부를 곱해 늘어난다. 2025년 10월 국정감사에서 PC·콘솔 게임 한 편에 부가세 제외 324만 원(포함 356만 4천 원)을 받는다는 지적이 나왔다. 300MB 용량 기준은 20년 전 방식이라는 비판도 있었다 — [디지털데일리 2025-10-23](https://www.ddaily.co.kr/page/view/2025102314322989663)
- 인디 개발자는 사업자등록증이 있어야 등급분류를 신청할 수 있고, 심의료가 부담이라고 말한다. 게임위는 개인에게 수수료 면제를 검토하겠다고만 했다 — [디지털데일리](https://www.ddaily.co.kr/page/view/2025102314322989663)
- 심의는 보통 10~15일 걸리고 끝나면 등급분류증명서가 나온다. 모바일 스토어 기준 안내다 — [토스 앱인토스 블로그](https://toss.im/apps-in-toss/blog/game_rating_classification)
- Steam(Valve)은 자체등급분류사업자가 아니다. 구글, 애플, 소니, 에픽 등은 이 제도에 참여한다. Valve가 한국어를 지원하는 게임의 개발사에 국내 심의가 필요하다고 안내했다는 보도가 있다(날짜 미확인) — [게임메카 532470](https://www.gamemeca.com/view.php?gid=532470); [ZDNet 2021](https://zdnet.co.kr/view/?no=20210104110646)
- 2025년 3월 게임산업법 개정으로 내용수정신고 의무가 완화되고 자체등급분류사업자 자격 요건이 낮아졌다. 2026년 11월부터 민간 등급분류기관의 심의 범위가 모바일 게임까지 넓어졌다 — [비즈워치 2026-11-03](https://news.bizwatch.co.kr/article/mobile/2026/11/03/0019)

### Inferences
- **고정비 표(추정):**
  | 항목 | 금액 | 비고 |
  |---|---|---|
  | Steam Direct | 100달러(약 14만 원) | 매출 1,000달러에 돌려받음. 데모를 따로 페이지로 내도 추가 등록비가 드는지는 확인 필요 |
  | 게임위 등급분류 | 36만~357만 원 | 한국어를 지원하는 PC 게임은 사실상 필요. 사업자등록이 먼저다 |
  | 엔진, 폰트, SRD | 0원 | 고지 문구만 넣음 |
  | 서버 | 0원 | 호스트가 결과를 정하는 Steam P2P 구조. 전용 서버 없음(12 문서 2.2절) |
  | IP·법률 검토 | 미확인 | README 15장 "상업 출시 전 법률 검토"에 쓸 비용 |
  | Synty 등 구독 | 75만~100만 원 | 3장 |
- 가격 예시: 9.99달러로 정하면 KRW는 1,000원 단위라 11,000원이나 12,000원 같은 값을 고른다. 한국 가격에는 부가세 10%가 들어 있으므로 11,000원이면 부가세를 뺀 값은 10,000원이고, 다시 Steam 30%를 빼면 개발사 몫은 약 7,000원이다(추정).
- SRD 쓰기 체크리스트: ① 사용한 SRD 버전(5.1 또는 5.2.1)에 맞는 출처 문구를 크레딧과 Steam 페이지 법적 고지에 넣는다. ② 스토어 페이지와 마케팅에 "D&D" 표기를 하지 않는다. "5e 호환" 같은 표현도 상표 위험이 있으니 법률 검토 대상이다. ③ SRD에 없는 몬스터와 고유명사를 쓰지 않는다. 07 문서의 몬스터 33종이 모두 SRD 5.2.1에 있는지 다시 대조한다(문서 1.1절에 이미 계획돼 있음).
- 근접 음성은 P2P로 보내고 저장하지 않는 구조라 서버를 운영하는 쪽보다 법적 부담이 작아 보인다. 그래도 음소거, 차단, 신고 버튼과 신고했을 때 Steam 신고로 이어지는 흐름을 출시 조건으로 두는 것을 권한다. 등급분류 설문에서 "사용자 간 상호작용" 항목에 영향을 줄 수 있다(추정).

### Gaps
- **IARC가 Steam PC 게임에 쓰이는지, 국내 등급을 대신할 수 있는지**는 확인하지 못했다.
- 2025~2026년 현재 Valve가 국내 등급이 없는 한국어 게임을 실제로 막는지, 게임위 PC 게임 수수료표 원본, 인디 감면 여부는 확인하지 못했다.
- 국내 개발사의 Steam 매출에 대한 **국내 부가세 처리(영세율 여부)**, 미국 원천징수(W-8BEN, 한미 조세조약) 비율, 법인세와 종합소득세 영향은 조사하지 않았다. 세무사 확인이 필요하다.
- 음성 채팅의 국내 법적 쟁점(통신비밀보호법, 청소년 보호, 신고 대응 의무)은 출처를 찾지 못했다.
- GameDiscoverCo의 "Steam 실효 수수료 24%(2025)" 기사는 확인하지 못했다(유료 구독).
- SRD 5.2.1 출처 문구의 공식 원문은 커뮤니티 사본으로만 확인했다. PDF 서문과 대조해야 한다.

## 5. 2026년 한국 정부·지자체 게임 개발 지원사업

### Takeaway
2026년 콘진원 게임 제작 지원은 모두 236억 원, 약 82개 과제였다. 이 게임에 가장 맞는 것은 **코리아 인디게임 데브캠프**(60억 원, 처음 130개를 뽑아 최종 20개, 법인 최대 1억 4천만 원, 개인 최대 8,500만 원)다. 2026년 공고는 모두 2~4월에 마감됐으므로 2027년 공고는 2027년 2~3월에 맞춰 준비해야 한다(추정).

### Cited Findings
- 콘진원 2026 게임 제작 지원은 모두 236억 원, 약 82개. 일반형 193억 원, 약 66개(PC, 모바일, 콘솔, 아케이드, 보드). 접수 2026-02-10~03-03, 협약 기간 2026-04-01~11-30. PC·콘솔·모바일은 2~3년 다년 지원으로 바뀌었고, 80점 이상이면 다음 해로 이어진다 — [게임메카 2026-02-24](https://www.gamemeca.com/en/mv.php?gid=1771898)
- AI 게임 콘텐츠 제작지원(신설): 9개, 과제당 최대 3억 원. 국내 법인이어야 하고, 2026-11-30까지 상용 버전을 끝낼 수 있어야 한다. AI가 실제 게임플레이(지능형 NPC, 적응형 난이도 등)에 들어가야 한다 — [게임메카](https://www.gamemeca.com/en/mv.php?gid=1771898)
- 코리아 인디게임 데브캠프(옛 인디게임 제작지원): 예산 38억에서 60억 원으로 늘었다. 처음에 130개(법인 70, 개인 60)를 서류 심사만으로 뽑고, 4단계를 거쳐 최종 20개를 고른다. 최종 단계 지원은 법인 최대 1억 4천만 원, 개인 최대 8,500만 원. 대상은 창업 7년 이내 법인, 개인사업자, 예비창업자. 접수 2026-02-23~03-23 — [게임메카](https://www.gamemeca.com/en/mv.php?gid=1771898); [헤럴드경제 2026-02-22](https://www.heraldk.com/article/2026022216110223057)
- 데브캠프에 낸 프로젝트로는 콘진원이나 다른 부처의 제작·창업 지원에 동시에 지원할 수 없다(검색 요약 기준) — [KOCCA 공고](https://www.kocca.kr/shortUrl/M6Bq)
- 게임더하기: 인센티브 24억 원. 회사 부담이 15%에서 5%로 줄었다. 기본 5,000만 포인트 중 5%를 현금으로 낸다 — [게임메카](https://www.gamemeca.com/en/mv.php?gid=1771898)
- 경기콘텐츠진흥원 2026 게임 상용화 지원(공고 제2026-023호): 경기도에 있는 게임 개발사(개인·법인) 15개. 해외에 직접 진출하는 게임의 마케팅 지원금으로 1위 3,500만 원, 2~3위 2,000만 원, 4~15위 1,000만 원을 준다. 지원금의 10%를 현금으로 함께 내야 한다. 2026-11-14까지 해외 출시가 조건이고, 지원금 100%만큼 이행보증보험이 필요하다. 접수 2026-03-17~04-01(e나라도움). 평가 항목은 개발 완성도, 콘텐츠 경쟁력, 제작 역량(출시 경험), 해외 진출 전략, 매출 역량이 각 20점. 같은 해에 다른 공공 제작지원을 받는 과제는 지원할 수 없다 — [경기콘텐츠진흥원 공고 PDF](https://grant-documents.thevc.kr/292836_01.+%EA%B3%B5%EA%B3%A0%EB%AC%B8_2026%EB%85%84+%EA%B2%8C%EC%9E%84+%EC%83%81%EC%9A%A9%ED%99%94+%EC%A7%80%EC%9B%90.pdf)
- 같은 공고는 2024년 콘진원 신성장 게임제작 지원을 받아 개발 인건비에만 쓴 게임도 상용화(마케팅) 지원을 받을 수 있다고 답했다. 제작 지원과 마케팅 지원은 순서대로 이어 받을 수 있다 — [경기콘텐츠진흥원 공고 PDF](https://grant-documents.thevc.kr/292836_01.+%EA%B3%B5%EA%B3%A0%EB%AC%B8_2026%EB%85%84+%EA%B2%8C%EC%9E%84+%EC%83%81%EC%9A%A9%ED%99%94+%EC%A7%80%EC%9B%90.pdf)
- 2026 예비창업패키지 일반형은 평균 4천만 원 사업화 자금이라고 한 블로그가 정리했다. "최대 8천만 원" 안내는 근거가 약하다고 같은 글이 지적했다 — [eopla](https://eopla.net/magazines/38574)

### Inferences
- **이 게임에 맞는 정도(추정):**
  | 사업 | 맞는 정도 | 이유 |
  |---|---|---|
  | 인디게임 데브캠프 | 높음 | 개인 또는 7년 이내 법인. 최종까지 가면 8,500만~1억 4천만 원으로 2인 팀 인건비(1억 5,300만 원)의 대부분을 덮는다. 다만 처음 130개 중 최종 20개(약 15%) |
  | 일반형 제작지원 | 중간 | 다년 지원이 생겼지만 경쟁이 세고 협약 기간 안에 결과물을 내야 한다 |
  | AI 게임콘텐츠 제작 | 낮음 | 지금 기획에는 게임플레이 AI가 없다. AI 코딩 지원만으로는 해당하지 않는다. 지능형 NPC 협상(고블린·코볼드)을 LLM으로 만든다면 검토할 수 있지만 Steam AI 실시간 생성 공개 의무가 따른다 |
  | 지역 진흥원 상용화(경기 등) | 출시 직전에 높음 | 1,000만~3,500만 원 마케팅 현금. 소재지 요건과 해당 연도 출시 조건이 있다 |
  | 예비·초기창업패키지 | 중간 | 법인을 세울 계획이면 평균 4천만 원 수준. 데브캠프와 중복되는지 확인해야 한다 |
- 2026년 공고가 2~4월에 몰렸으므로, 2027년에 지원하려면 2026년 12월부터 2027년 1월 사이에 사업자등록, 실행 빌드, 발표 자료(8분)를 미리 준비해야 한다(추정).
- 경기 상용화 지원은 "Steam 등 공식 마켓 출시 경험"과 "해외 매출 실적"이 각 20점이라 첫 작품에는 불리하다. 첫 해에는 데브캠프, 그다음 해에는 지역 상용화로 이어지는 순서가 현실적이다(추정).
- 정부 지원금은 별도 계좌, 전용 카드, 회계감사, 이행보증보험 같은 행정 부담이 있다. 1~2인 팀이면 행정 업무에 월 수일이 든다는 점을 일정에 넣어야 한다(추정).

### Gaps
- 2027년 콘진원 공고 일정과 예산은 아직 확인되지 않는다.
- 데브캠프 단계별 금액(1~3단계)과 평가 기준 원문은 확인하지 못했다.
- 서울, 부산, 경북 등 다른 지역 진흥원과 글로벌게임허브센터의 2026 인디 지원 금액은 조사하지 못했다.
- 초기창업패키지 2026 금액은 확인하지 못했다.

## 6. 마케팅 비용과 방법(Steam 넥스트 페스트, 언론·인플루언서, 스트리머 키, 유료 광고, 데모)

### Takeaway
넥스트 페스트에서 얻는 위시리스트는 들어가기 전에 쌓은 위시리스트에 크게 좌우된다. 1,000~9,999개로 들어가면 중간값 약 1,500개를 더 얻는다. 들어가기 전에 2,000개 이상을 권한다. 출시 때 인기 출시 예정작에 오르려면 약 7,000개가 필요하다. 유료 광고는 위시리스트 하나에 1~2달러이고, 10달러짜리 게임이면 광고만으로 본전을 찾기 어렵다(추정). *Content Warning*처럼 친구끼리 퍼지는 구조가 이 장르의 주된 확산 경로다.

### Cited Findings
- 넥스트 페스트에 참여한 데모 수: 2023년 6월 약 900개, 2024년 6월 약 1,800개, 2025년 6월 2,600개 이상(GameDiscoverCo). 2025년 2월 회차에는 2,244개 게임이 참여했다 — [GameDiscoverCo 2025년 6월](https://newsletter.gamediscover.co/p/who-won-june-2025s-steam-next-fest); [How To Market A Game](https://howtomarketagame.com/2025/03/26/archive-january-2026-benchmarks-how-many-wishlists-can-i-get-from-steam-next-fest/)
- 2025년 2월 넥스트 페스트 설문(208개 게임, 전체의 9.2%). 들어가기 전 위시리스트별로 페스트 기간에 얻은 중간값은 0~999개 → 462개(+150%), 1,000~9,999개 → 1,513개(+45%), 1만~9만 9,999개 → 6,360개(+28%), 10만 개 이상 → 23,731개(+13%). 2,000개를 넘긴 게임부터 효과가 뚜렷해서 2,000개 이상으로 들어가기를 권한다. 출시 때 인기 출시 예정작에 오르려면 약 7,000개가 필요하다. 데모는 페스트 몇 달 전에 내고, 작은 페스트로 먼저 다듬으라고 한다. 데모를 별도 페이지로 내면 리뷰를 받을 수 있다 — [How To Market A Game](https://howtomarketagame.com/2025/03/26/archive-january-2026-benchmarks-how-many-wishlists-can-i-get-from-steam-next-fest/)
- Valve는 페스트가 끝나면 게임마다 데모를 하고 위시리스트한 사람 수, 데모만 한 사람 수를 알려 준다 — [GameDiscoverCo 2025년 6월](https://newsletter.gamediscover.co/p/who-won-june-2025s-steam-next-fest)
- 유료 광고: 잘 다듬은 광고는 위시리스트 하나에 1~2달러이고, 3달러를 넘으면 멈추고 광고 소재나 타깃을 고치라는 가이드가 있다. 이 장르별 수치 대부분은 출처가 없다는 경고도 있다 — [Clout 위시리스트당 비용 기준](https://findclout.com/blog/cost-per-wishlist-benchmarks); [Steam Page Analyzer 광고비](https://www.steampageanalyzer.com/blog/video-game-advertising-costs)
- Reddit 광고 사례: 7,000달러를 써서 위시리스트 하나에 1.79~1.94달러, 클릭당 0.15~0.20달러. 실제 위시리스트는 추적된 값의 1.2~1.3배 — [Danchi Days 사례](https://buttondown.com/melodicambient/archive/danchi-days-3600-wishlists-through-reddit-ads-was); [Reddit 광고 1,000달러 후기](https://ernesernesto.github.io/writes/howispend1000onredditads)
- *This Grand Life 2*: 혼자 만든 개발자가 4,365달러를 광고에 써서 인기 출시 예정작에 올랐다. 위시리스트당 평균 1.1달러(0.8~2.5달러) — [WN Hub](https://wnhub.io/news/investment/item-43597)
- *Content Warning*: 2024-04-01 출시 후 24시간 무료. 620만~660만 명이 받아 갔고, 그 뒤 8달러로 100만 장을 팔았다. 다른 보도는 두 달 동안 220만 장을 더 팔았다고 한다 — [PC Gamer](https://pcgamer.com/games/horror/steam-smash-hit-content-warning-has-sold-over-700000-copies-after-giving-away-6-million-free-copies); [Game Developer](https://gamedeveloper.com/business/content-warning-sells-1-million-copies-following-launch-giveaway); [GamesRadar](https://www.gamesradar.com/games/co-op/turns-out-you-can-give-away-66-million-copies-of-your-game-add-a-price-later-and-still-sell-22-million-more-in-just-2-months)
- 넥스트 페스트를 "누가 이겼는지" 분석하는 글은 회차마다 나온다(2025년 10월에는 *YAPYAP* 같은 협동 파티 게임이 상위권) — [Kotaku](https://kotaku.com/steam-next-fest-october-2025-might-magic-yapyap-half-sword-2000637407); [GameDiscoverCo 2025년 10월](https://newsletter.gamediscover.co/p/who-won-october-2025s-steam-next)

### Inferences
- **유료 광고의 손익(추정):** 위시리스트 하나에 1.5달러를 쓰고, 첫 주 전환이 0.15배, 한 장당 개발사 몫이 약 5.5달러(7장)라면 광고 1.5달러로 얻는 첫 주 순매출은 약 0.83달러다. 광고만으로는 손해이고, 인기 출시 예정작(약 7,000개)에 오르기 위한 마지막 추진 용도로만 쓰는 편이 맞다. 예산은 3,000~5,000달러(420만~700만 원) 정도.
- **마케팅 예산 시나리오(추정):**
  | 항목 | 최소 | 기준 |
  |---|---|---|
  | 캡슐 아트 | 400달러 | 1,500달러 |
  | 트레일러 | 500달러(직접 + 신인 편집자) | 3,000~6,000달러 |
  | 유료 광고 | 0 | 3,000~5,000달러 |
  | 스트리머 키와 행사 | 0(Steam 키는 무료) | 행사 참가비 미확인 |
  | 합계 | 약 900달러(약 130만 원) | 약 7,500~12,500달러(약 1,050만~1,750만 원) |
- **데모 전략(추정):** 이 게임의 재미 검증 질문(README 14.2절)이 "친구끼리 사건이 생기는가"이므로, 데모는 1티어 굴 1개와 2~4인 협동, 근접 음성, 주사위 판정을 담는다. 페스트 몇 달 전에 별도 페이지로 내서 리뷰를 쌓고, 넥스트 페스트에는 위시리스트 2,000개 이상으로 들어간다.
- 이 장르는 친구 무리가 함께 사는 구조라서, 스트리머 여럿이 같이 하는 방송 한 번의 효과가 크다. 스트리머 키를 "4인 파티 묶음"으로 보내는 것을 권한다(추정). *Content Warning*의 첫날 무료는 회사 브랜드와 앞선 히트작(Landfall)이 있었다는 맥락이 있어 처음 출시하는 팀에 그대로 옮기기는 위험하다.

### Gaps
- 언론·인플루언서 접촉 서비스(Keymailer, Lurkit, Woovit)의 비용과 효과, 국내 스트리머(치지직, 숲) 협찬 단가는 찾지 못했다.
- 2026년 2월 넥스트 페스트의 새 기준값(How To Market A Game 개정판)은 보지 못했다.
- 위시리스트당 비용을 장르별로 나눈 근거 있는 자료는 없다(출처들이 직접 경고함).
- 국내 게임 행사(BIC, 인디크래프트, G-STAR 인디관) 참가비와 효과는 조사하지 않았다.

## 7. 수익 모델(장르 가격, Boxleiter 비율, 위시리스트 전환, 얼리 액세스 기간과 가격 변화)

### Takeaway
장르의 기준 가격은 8~10달러다(*Lethal Company* 10달러, *Content Warning* 8달러, *R.E.P.O.* 9.75유로). 출시 위시리스트 대비 첫 주 판매 중간값은 0.15배이고, 10달러를 넘으면 0.10배로 떨어진다. 리뷰 하나당 판매는 약 30~58장이다. 얼리 액세스 중간값은 14개월이고, 2025년 정식 출시작의 80%는 1.0에서 얼리 액세스 첫 달보다 덜 벌었다. 따라서 **얼리 액세스 출시가 매출의 중심**이다. 2인 팀(약 2억 원)이 본전을 찾으려면 약 2만 5천~3만 1천 장, 출시 위시리스트 약 5만~6만 개가 필요하다(추정).

### Cited Findings
**가격**
- *Lethal Company* 10달러 — [PC Gamer](https://pcgamer.com/co-op-horror-game-lethal-company-costs-dollar10-and-is-outselling-call-of-duty-on-steam); *Content Warning* 24시간 무료 뒤 8달러 — [Game Developer](https://gamedeveloper.com/business/content-warning-sells-1-million-copies-following-launch-giveaway); *R.E.P.O.* 얼리 액세스 9.75유로, 최고 동시 접속 266,908명 — [Mein-MMO](https://mein-mmo.de/en/sweden-wants-to-botch-their-new-game-quickly-creating-the-hit-of-the-year-on-steam,1252095)
- *R.E.P.O.* 약 310만 장에 총매출 약 2,550만 달러(Gamalytic 추정). 한 장당 약 8.2달러 — [WN Hub](https://wnhub.io/news/indie/item-47358)

**위시리스트 전환**
- GameDiscoverCo(2024년 9월~2025년 8~9월, 출시 위시리스트 2만 5천 개 이상 게임): 첫 주 판매 ÷ 출시 위시리스트의 중간값 0.15배(위시리스트 10만 개당 약 1만 5천 장). 같은 기간을 0.17로 적은 출처도 있다. 10달러를 넘는 게임은 0.10배, 성인 게임을 빼면 0.14배. 게임마다 중간값의 10분의 1에서 20배까지 흩어진다 — [GameDiscoverCo](https://newsletter.gamediscover.co/p/the-state-of-steam-wishlist-conversions); [GameDev Reports 요약](https://gamedevreports.substack.com/p/gamediscoverco-the-state-of-steam); [Automaton](https://automaton-media.com/en/news/steam-wishlist-to-sales-study-shows-how-genre-release-timing-and-reviews-affect-success-nsfw-games-show-unusually-high-conversion-rate/)
- 예전 GameDiscoverCo 분석에서는 새 게임의 위시리스트 대비 판매 중간값이 10.5%였다. 기간과 범위가 달라 바로 비교할 수는 없다 — [WN Hub](https://wnhub.io/news/marketing/item-46449)
- 위시리스트가 실제 판매와 약하게만 연결된다는 분석, 위시리스트 하나의 가치가 절반으로 떨어졌다는 분석도 있다 — [TechSpot](https://www.techspot.com/news/109938-steam-wishlists-have-little-impact-game-success-new.html); [Inven Global](https://www.invenglobal.com/articles/27273/steam-wishlist-inflation-value-of-1-wishlist-cut-in-half-but-predictive-power-remains-unchanged)

**Boxleiter(리뷰 하나당 판매)**
- GameDiscoverCo(2023-08-28, Gamalytic 데이터): 리뷰 100개 미만 게임은 36배, 1,000~1만 개 게임은 52.8배. 할인을 크게 한 게임은 리뷰가 적고, 압도적으로 긍정적이거나 대체로 부정적인 게임, 플레이 시간이 긴 게임은 리뷰가 많다(비율이 낮다). Steam이 2019년에 리뷰 요청을 넣으면서 비율이 내려갔다 — [GameDiscoverCo](https://newsletter.gamediscover.co/p/what-steam-review-count-tells-us)
- 실제 판매 237개 게임의 평생 중간값은 58배, 2020년 출시작은 38배라는 2차 인용. 7~8년 전 약 90배에서 지금 약 30배로 내려왔다는 언급, 2022년 이후 약 30배(20~40배)라는 업체 주장도 있다 — [Steam Page Analyzer](https://www.steampageanalyzer.com/blog/boxleiter-method-explained); [GameDiscoverCo](https://newsletter.gamediscover.co/p/help-needed-whats-the-real-steam); [Steam Page Analyzer](https://www.steampageanalyzer.com/blog/steam-review-to-sales-multiplier)

**얼리 액세스**
- GameDiscoverCo(2025-12-09): 2025년에 얼리 액세스를 졸업한 225개(얼리 액세스 판매 5천 장 이상). 얼리 액세스 기간 중간값 437일(약 14개월), 평균 643일(약 21개월). 1.0 첫 30일 매출이 얼리 액세스 첫 30일보다 많았던 게임은 20%(45개). 1.0 첫 30일 매출 중간값은 얼리 액세스의 약 40%다(2015~2023년 데이터 기준 추정은 70%였다). 자주 할인한 게임은 1.0이 "또 하나의 업데이트"처럼 된다(*Supermarket Simulator* -95%, *Backpack Battles* -87%) — [GameDiscoverCo](https://newsletter.gamediscover.co/p/the-state-of-steam-early-access-graduates)
- 얼리 액세스 동안의 가격 변화는 평균 약 5.82달러, 중간값 4.00달러(2023년 How To Market A Game 분석) — [How To Market A Game](https://howtomarketagame.com/2023/09/19/early-access-tips-part-3/)
- Valve는 최종 가격에 규칙이나 공식 권장이 없다고 밝힌다. 올린 개발사도 내린 개발사도 많다 — [Steamworks Early Access](https://partner.steamgames.com/doc/store/earlyaccess)
- 얼리 액세스 게임 중 정식 출시까지 간 비율은 25%라는 오래된 EEDAR 조사가 있다 — [PC Gamer](https://pcgamer.com/only-25-percent-of-early-access-games-have-made-it-to-full-release-eedar-says)

### Inferences
- **한 장당 개발사 몫(추정):** 정가 9.99달러 → 지역 가격과 할인 때문에 실제 평균 가격은 약 8~8.5달러(*R.E.P.O.* 8.2달러/장 참고) → 부가세와 환불을 약 10% 뺀다(가정) → Steam 30%를 뺀다 → **약 5.0~5.4달러, 기준값 약 5.5달러(약 7,700원)**. 12,000원 가격대(약 8.6달러)도 비슷하다. 법인세와 원천징수 전 금액이다.
- **판매 시나리오(추정).** 첫 해 판매는 첫 주 판매의 3~4배로 가정했다. 이 배수는 출처가 없는 가정이니 따로 검증해야 한다.
  | 시나리오 | 출시 위시리스트 | 첫 주(0.10~0.15배) | 첫 해 판매 | 순매출(5.5달러) | KRW |
  |---|---|---|---|---|---|
  | 비관 | 7,000 | 700~1,050 | 2,100~3,150(×3) | 1.2만~1.7만 달러 | 1,620만~2,430만 |
  | 기준 | 30,000 | 3,000~4,500 | 10,500~15,750(×3.5) | 5.8만~8.7만 달러 | 8,090만~1.21억 |
  | 낙관 | 100,000 | 10,000~15,000 | 40,000~60,000(×4) | 22만~33만 달러 | 3.08억~4.62억 |
  | 바이럴 | — | — | 수백만 장(*Lethal*, *R.E.P.O.*, *Content Warning*) | 계획에 넣을 수 없음 | — |
- **Boxleiter로 다시 보기:** Steam 리뷰 1,000개면 약 3만~5만 8천 장(30~58배), 리뷰 300개면 약 9천~1만 7천 장이다.
- **본전 판매량(추정):**
  | 예산 시나리오 | 총비용(인건비, 외주·에셋, 고정비, 마케팅) | 본전 판매량(7,700원/장) | 필요한 출시 위시리스트(0.15 × 3.5 = 0.525장/위시리스트) |
  |---|---|---|---|
  | A. 혼자 + AI, 에셋 구매 위주, 18개월 | 약 6,700만~9,500만 원 | 약 8,700~12,300장 | 약 1만 7천~2만 4천 |
  | B. 2인 18개월 | 약 1억 9,400만~2억 3,700만 원 | 약 25,200~30,800장 | 약 4만 8천~5만 9천 |
  | C. 4인 24개월 | 약 4억 5천만~5억 원 | 약 58,400~64,900장 | 약 11만 1천~12만 4천 |
  - 총비용 구성(추정): A = 자기 인건비 4,620만 + 외주·에셋 1,500만~3,000만 + 고정 100만~400만 + 마케팅 500만~1,500만. B = 1억 5,300만 + 3,000만~6,000만 + 100만~400만 + 1,000만~2,000만. C = 4억 800만 + 2,000만~5,000만 + 고정 + 2,000만~4,000만.
  - 정부 지원(데브캠프 최종 8,500만~1억 4천만 원)을 받으면 B의 본전 판매량이 약 1만~1만 4천 장으로 내려간다.
- **가격 권장(추정):** 얼리 액세스는 9.99달러, 국내 11,000~12,000원으로 시작한다. 10달러를 넘기면 전환 중간값이 0.15에서 0.10으로 떨어지는 데이터가 있고, 장르 기준 가격도 8~10달러다. 1.0에서 2~5달러를 올리는 선택지를 남겨 둔다. 얼리 액세스 동안 가격 변화 중간값이 4달러였다.
- **얼리 액세스 기간(추정):** 기획의 업데이트 5단계(README 14.4절)를 14~21개월(중간값~평균) 안에 마친다고 계획한다. 1.0 매출은 얼리 액세스 첫 달의 약 40%로 잡는다. 얼리 액세스 동안 할인을 자주 하면 1.0 효과가 사라지므로 할인은 시즌 세일 위주로만 한다.
- 협동 게임은 친구 한 명이 사면 나머지 친구도 사는 구조라 바이럴 확률이 다른 장르보다 높다. 그래도 위 기준 시나리오는 바이럴이 없다고 보고 계획하는 것이 안전하다.

### Gaps
- 첫 주 판매 대비 첫 해 판매 배수, 위시리스트의 평생 전환율에 대한 근거 있는 2025~2026 수치를 찾지 못했다. 시나리오 표의 배수는 가정이다.
- 2024~2026년 출시 협동 "프렌드슬롭" 장르(예: *PEAK*, *YAPYAP*)의 가격 분포와 판매 중간값은 이 조사에서 모으지 않았다. 경쟁작 조사와 겹친다.
- Steam 판매 총액에서 부가세, 환불, 차지백이 차지하는 실제 비율은 확인하지 못했다(위 10%는 가정).
- 2025~2026년 Boxleiter 비율의 GameDiscoverCo 1차 수치(유료 구독)는 확인하지 못했다.
- 1.0 출시 때의 가격 인상률(%)은 믿을 만한 출처가 없다. voxbooster의 "+24.8%"는 내부 표가 서로 맞지 않아 뺐다.
