# 경쟁작·참고작 RPG 시스템 분석: "던전은 돈이다"가 빌려온 시스템들

> 조사 시점: 2026-12-01. 대상: BG3, 솔라스타(1·2), 다크 얼라이언스(2021), 스카이림(+UI 모드), DOS2·야숨, 다키스트 던전 1·2, 이머시브 심(Prey·Dishonored·Thief), 2023~2026 실시간 1인칭 D&D류(Dark and Darker, Shadows of the Dungeon).
> 비교 기준 문서: 우리 기획 03(판정과 주사위), 04(전투), 05(자유도), 08(던전), 02(캐릭터) 문서. 우리 규칙을 인용할 때는 "우리 문서 NN"으로 표기한다.
> 표기: 사실 주장에는 모두 출처를 붙였다. "Inferences"는 출처를 바탕으로 한 우리 게임용 판단이며, 출처가 없는 주장은 "Gaps"로 옮겼다.

---

## Q0. 게임별 핵심 시스템 분해와 "적용 / 변형 / 회피" (조사 목표)

### Takeaway
BG3는 "대화에서만 보이는 d20 + 실패 후 재굴림 자원(영감) + 굴림 전 보너스 단계"로 주사위를 재미있게 만들었지만, 깊은 협동 대화는 분기 폭발로 잘라냈다. 다크 얼라이언스는 D&D 이름만 쓰고 마법·판정의 정체성을 버려 "D&D 같지 않다"는 평을 받았다. 우리 게임의 "보이는 d20을 NPC가 쳐다보는 연출"은 이 두 게임 사이의 빈자리를 정확히 노린다. 단, 2026년 11월 킥스타터를 시작한 Shadows of the Dungeon(SRD 5.2.1 기반 1인칭 실시간 던전 크롤러)이 같은 틈새에 들어왔으므로 "협동 + 주사위 관객 연출 + 돈 루프"로 차별화해야 한다.

### Cited Findings

#### 1) 발더스 게이트 3 (Larian, 2023)

**주사위와 판정 UI**
- 대화에서 설득 같은 기술 선택지를 고르면 실제로 d20을 굴리는 화면이 뜬다. PC Gamer 기자는 큰 결정을 주사위로 내리게 하는 이 방식을 호평했다 — [PC Gamer](https://pcgamer.com/i-love-that-baldurs-gate-3-makes-you-roll-a-die-for-big-decisions)
- 대화 판정의 DC는 대체로 게임이 미리 정해 둔다. 판정 전에 화면 하단에 "보너스 추가(Add Bonus)" 버튼이 떠서, 파티가 주문(인도 Guidance 등)이나 아이템으로 굴림을 미리 강화할 수 있다. 자물쇠 따기와 함정 해제 같은 물체 상호작용에도 같은 버튼이 뜬다 — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)
- 함정·숨은 물체·매복 근처에서는 일부 지각 판정이 자동으로 일어난다. 숨은 캐릭터가 비우호 생명체의 시야 안에 있으면 은신 판정을 그 생명체의 수동 지각과 비교한다 — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)
- 내성 굴림은 자연 1/20에서 자동 성공·실패가 없지만, 집중 내성과 대화 중 내성은 예외다. 사망 내성은 항상 DC 10이고 능력치 보정이 없다. 쓰러진 캐릭터에 대한 근접 공격은 치명타로 처리되어 사망 내성 실패 2회가 된다 — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)
- 이점·불리는 겹쳐지지 않으며, 여러 보너스·페널티는 하나의 수정치로 합산해 표시한다 — [bg3.wiki: Dice rolls 검색 결과](https://bg3.wiki/wiki/Dice_rolls)

**영감(Inspiration) = 실패 후 재굴림 자원**
- 영감은 캐릭터 배경(background)에 맞는 행동을 하면 얻는다(도움이 필요한 사람 돕기, 특정 인물과 대화, 관련 기술로 문제 해결 등). 같은 배경의 캐릭터 둘이 같은 행동으로 동시에 얻을 수 있다 — [bg3.wiki: Inspiration](https://bg3.wiki/wiki/Inspiration)
- 파티 전체 공유 상한은 4점이다. 4점일 때 조건을 채우면 경험치만 받고 점수는 받지 못한다. 영감 하나당 20~275 XP도 준다 — [bg3.wiki: Inspiration](https://bg3.wiki/wiki/Inspiration)
- 쓰임: 실패한 d20 굴림을 다시 굴린다. 대상은 주로 "d20 굴림 메뉴"를 거치는 판정(대부분 대화)이다. 전투 공격·전투 내성, 탐험 중 자동 기술 판정, 손재주 소매치기에는 쓸 수 없다 — [bg3.wiki: Inspiration](https://bg3.wiki/wiki/Inspiration)
- 실패 직후 "다시 굴리기(남은 점수)" 버튼이 뜨고, 성공하거나 점수가 떨어질 때까지 반복할 수 있다. 이점·인도 같은 원래 수정치는 그대로 유지된다. 자물쇠·함정 판정에서는 도구 세트와 함께 제시되며, 영감을 쓰면 함정이 발동하지 않는다(다른 도구를 쓰면 발동) — [bg3.wiki: Inspiration](https://bg3.wiki/wiki/Inspiration)

**카르마 주사위(Karmic Dice)**
- 옵션 설명은 "연속 실패를 피하면서 결과는 대체로 무작위로 유지"이며, 예전 이름은 "가중 주사위(Weighted Dice)"였다 — [The Escapist](https://www.escapistmagazine.com/how-do-karmic-rolls-work-in-baldurs-gate-3/)
- D&D를 안 해 본 사람에게 진입 장벽을 낮추려는 장치로 보도되었다 — [Inverse](https://www.inverse.com/gaming/baldurs-gate-3-karmic-dice)
- Larian은 카르마 주사위 논쟁에 대해 "친절한 DM처럼 생각하라"고 말했다(기사 제목 기준, 본문 미확인) — [PC Gamer](https://pcgamer.com/if-youre-stuck-in-the-middle-of-baldurs-gate-3s-karmic-dice-debate-larian-says-you-should-think-of-it-like-a-friendly-dm)
- 테이블탑에 가까운 경험을 원하면 끄라는 가이드가 있고, 적에게도 적용된다는 설명이 있다 — [VideoGamer](https://www.videogamer.com/guides/baldurs-gate-3-karmic-dice)
- 비판: Kotaku는 BG3의 주사위가 기회를 만들기보다 막는다고 주장했다 — [Kotaku](https://kotaku.com/baldurs-gate-3-larian-rpg-pc-steam-dice-rolls-d20-1850729004)
- BG3 작가는 동료 호감도(승인) 시스템이 NPC를 완전히 망가뜨리는 것을 막고, 로맨스를 자연스럽게 하려고 일부 지점에서는 주사위 굴림이 된다고 설명했다(기사 제목 기준) — [PC Gamer](https://www.pcgamer.com/games/baldurs-gate/baldurs-gate-3-writer-says-its-dragon-agey-rep-system-is-there-to-stop-you-totally-breaking-the-npcs-but-it-becomes-a-dice-roll-at-points-to-keep-romance-natural/)

**테이블탑에서 바꾼 규칙**
- 5e의 붙잡기(grapple)는 통째로 빠지고 보너스 행동 "밀치기(shove)"로 대체되었다. Larian의 목표는 "무엇을 할 수 있나"를 최대한 넓히는 것이었다 — [PC Gamer](https://pcgamer.com/how-baldurs-gate-3-and-bloodlines-2-are-rewriting-the-rules-of-the-tabletop-games-theyre-adapting)
- Larian은 포럼의 인기 하우스룰(homebrew)을 직접 찾아 읽고 규칙 변경에 참고했다. "우리가 미친 게 아니구나, 이렇게 하는 사람들이 있으니 우리도 해 보자"는 취지의 발언 — [PC Gamer](https://pcgamer.com/games/baldurs-gate/larian-looked-to-popular-homebrew-d-d-rules-for-baldur-s-gate-3-we-were-like-okay-we-re-not-crazy-some-people-do-it-so-maybe-we-can-try-it-as-well)
- 화염 화살 같은 주문 사거리가 5e의 120피트에서 18m(60피트)로 줄었고, 멀티클래스에 능력치 전제 조건이 없으며, 물약을 보너스 행동으로 마실 수 있다 — [Dot Esports](https://dotesports.com/baldurs-gate/news/baldurs-gate-3-vs-dungeons-dragons-5e-whats-different)
- 능력치는 퀘스트·아이템·주문으로 20을 넘어 30까지 오를 수 있다 — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)

**협동 대화**
- 출시판에는 최대 4인(호스트 + 3) 협동이 있다. 플레이어 캐릭터끼리는 서로 말을 걸거나 조종할 수 없고, 동료(companion)는 한 번에 한 플레이어만 조종하며 그 플레이어만 대화할 수 있다. 동료 호감도는 플레이어마다 따로 계산된다 — [bg3.wiki: Multiplayer](https://bg3.wiki/wiki/Multiplayer)
- 개발 중에는 DOS1처럼 협동 파트너끼리 대화를 롤플레이하는 더 깊은 시스템이 있었으나 잘렸다. 스벤 빈케: "대화 트리가 너무 심하게 폭발해서 더는 관리할 수 없었다. 그래서 전부 잘라야 했다." "아직 야망으로 남아 있다" — [80.lv](https://80.lv/articles/baldur-s-gate-3-cut-its-deeper-but-uncontrolled-co-op-conversation)
- Steam 토론에서는 협동이 "대화에서 특히 몰입이 떨어진다", 협동에서 로맨스가 매우 답답하다, 모든 플레이어가 함께 참여하는 대화를 원한다는 요청이 나온다(일화적 의견) — [Steam 토론](https://steamcommunity.com/app/1086940/discussions/0/3808408328768633392)

**규모**
- Larian 인원은 2014년 약 50명에서 BG3 개발 중 470명으로 늘었다. 빈케 추산으로 DOS1은 약 40명, DOS2는 약 120명이 만들었다 — [GamesRadar](https://gamesradar.com/after-baldurs-gate-3s-unexpected-success-larian-boss-says-the-studio-is-good-for-quite-a-number-of-years); [PC Gamer](https://pcgamer.com/larians-baldurs-gate-3-team-is-10-times-bigger-than-when-it-made-divinity-original-sin)
- 판매량은 2천만 장을 넘었다(블룸버그 인용 보도) — [Outlook Respawn](https://respawn.outlookindia.com/gaming/gaming-news/baldurs-gate-3-hits-20-million-sales-as-larian-details-divinity)
- 빈케는 위험이 실패할 경우를 대비해 개인 투자를 포함한 "여러 단계의 대비책"이 있었다고 말했다 — [GameSpot](https://www.gamespot.com/articles/baldurs-gate-3-dev-had-fallback-plans-if-the-games-risks-didnt-pan-out/1100-6522301/)

#### 2) 솔라스타: 마지스터의 왕관 (Tactical Adventures, 2021) / 솔라스타 II (2026 앞서 해보기)

- Wizards of the Coast가 2019년 Tactical Adventures에 D&D SRD 5.1 라이선스를 공식 부여했다 — [That VideoGame Blog](https://thatvideogameblog.com/solasta-crown-of-the-magister-receives-official-licensing-of-dungeons-dragons-srd-5-1/); [Worthplaying](https://worthplaying.com/article/2019/9/24/news/116270/)
- SRD 라이선스로 규칙은 충실히 옮겼지만 D&D 세계관(신화)은 쓸 수 없어서, 개발사가 신, 배경, 성격 특성, 언어를 직접 만들었다 — [3DNews 리뷰](https://3dnews.ru/1040275/solasta-crown-of-the-magister-review)
- PC Gamer는 "네버윈터 나이츠 이후 가장 충실한 D&D 규칙 디지털 구현"이라 평하면서도 글(시나리오)을 비판했다 — [PC Gamer](https://www.pcgamer.com/solasta-crown-of-the-magister-review)
- RPGFan은 수직 지형(높낮이)을 활용한 전술을 독특한 강점으로 꼽았다 — [RPGFan](https://www.rpgfan.com/review/solasta-crown-of-the-magister/)
- Sprites and Dice는 WotC가 라이선스를 허락한 것이 좋은 결정이었고, 충실한 디지털 D&D라고 평했다 — [Sprites and Dice](https://spritesanddice.com/reviews/solasta-crown-magisters-review/)
- Steam 영어 사용자 리뷰는 약 13,500건이며 대부분 긍정적이다(검색 시점 스토어 집계) — [Steam](https://store.steampowered.com/app/1096530/Solasta_Crown_of_the_Magister/)
- 솔라스타 II는 2024년 12월 "2025년 앞서 해보기"로 발표되었다가 2025년 10월 "2026년 초"로 미뤄졌고, 2026년 3월 12일 PC 앞서 해보기(€39.99)로 출시되었다 — [Wccftech](https://wccftech.com/tactical-rpg-solasta-ii-early-access-debut-q1-2026/amp/); [RPG Site](https://www.rpgsite.net/news/19869-crpg-solasta-ii-now-available-on-steam-in-early-access)
- 앞서 해보기 범위: 1막 일부, 레벨 상한 4, 클래스 6개·하위 클래스 13개·종족 4개. 약 1년 앞서 해보기 후 1.0에서 레벨 상한 10과 메인 퀘스트 완결 예정 — [RPG Site](https://www.rpgsite.net/news/19869-crpg-solasta-ii-now-available-on-steam-in-early-access); [PC Gamer](https://www.pcgamer.com/games/rpg/solasta-2-release-date-launch-time/)
- 솔라스타 II 팀은 40명 미만이라는 보도가 있다(검색 요약 기준, 원문 미확인) — [Gamepressure](https://www.gamepressure.com/newsroom/fans-wanted-one-mechanic-so-badly-in-the-sequel-to-the-classic-rp/zd8b12)

**SRD 5.2 라이선스(우리 게임에 직접 해당)**
- SRD 5.2(현재 5.2.1)는 2025년 4월 공개되었고 CC-BY-4.0으로 제공된다. CC-BY-4.0이 허용하는 모든 방식으로 쓸 수 있되, 지정된 귀속 문구를 작품에 반드시 넣어야 한다 — [D&D Beyond SRD](https://dndbeyond.com/srd); [SRD 5.2 Legal 사본](https://nemo-illusionist.github.io/ttrpg_srd_markdown/en/dnd/srd-5.2/00_Legal); [Tribality](https://www.tribality.com/2025/04/23/dd-system-reference-document-v5-2/)
- D&D Beyond 크리에이터 FAQ는 출처를 밝히면 CC-BY-4.0 범위에서 자유롭게 쓸 수 있다고 하지만, 비디오게임 전용 조항은 따로 없다 — [D&D Beyond Creator FAQ](https://www.dndbeyond.com/creator-faq)

#### 3) 던전 앤 드래곤: 다크 얼라이언스 (Tuque Games, 2021)

- 비평은 엇갈렸다. 점수는 매체별로 대략 60~82점이다. PC Gamer는 82점("정신없는 속도를 따라갈 수 있다면 훌륭하게 작동"), Gaming Trend는 60점("처음부터 끝까지 버그 투성이")을 줬다 — [PC Gamer](https://www.pcgamer.com/dungeons-and-dragons-dark-alliance-review); [Gaming Trend](https://gamingtrend.com/feature/reviews/best-left-forgotten-dd-dark-alliance-review/); [OpenCritic 리뷰 모음](https://opencritic.com/game/11567/-/reviews)
- 가장 칭찬받은 것은 온라인 협동("이 게임을 할 이유")이고, 가장 비판받은 것은 실망스러운 솔로 캠페인과 다듬어지지 않은 메커니즘이다 — [RPGamer](https://rpgamer.com/review/dungeons-dragons-dark-alliance-review/); [Gamereactor](https://www.gamereactor.eu/?p=70269)
- Windows Central: D&D 게임 같은 느낌이 별로 없다. 마법은 D&D의 큰 부분인데 다크 얼라이언스에는 거의 없다 — [Windows Central](https://www.windowscentral.com/dungeons-dragons-dark-alliance-review)
- Game Informer 리뷰 제목은 "빠진 재료들(Missing Ingredients)" — [Game Informer](https://www.gameinformer.com/review/dungeons-dragons-dark-alliance/dungeons-dragons-dark-alliance-review-missing-ingredients)
- LaptopMag은 엔드게임을 "가장 매력 없는 엔드게임 중 하나"라고 했다 — [LaptopMag](https://www.laptopmag.com/reviews/dark-alliance-dungeons-and-dragons)
- NME: "그럭저럭인 난투 액션, Xbox 360 시절 같은 매력"(제목) — [NME](https://www.nme.com/reviews/dungeons-dragons-dark-alliance-review-a-so-so-brawler-with-a-certain-xbox-360-charm-2975436)
- WotC는 2019년 10월 Tuque Games를 인수했고, 스튜디오는 2022년 말 Invoke Studios로 이름을 바꿨으며, 다크 얼라이언스는 2025년 2월 판매 중단·서버 종료되었다 — [Wikipedia: Tuque Games](https://wikipedia.com/wiki/Tuque_Games); [PR Newswire](https://www.prnewswire.com/news-releases/wizards-of-the-coast-acquires-tuque-games-300946810.html)
- 2023년 1월 WotC는 미발표 게임 최소 5개를 취소했다(블룸버그 보도 인용) — [Game Developer](https://gamedeveloper.com/business/wizards-of-the-coast-reportedly-canceled-5-games-in-development)

#### 4) 스카이림 (+ SkyUI, Nordic UI, TrueHUD)

**범죄·현상금**
- 범죄 목록과 현상금(골드): 무단 침입 5, 소매치기 25, 영주의 평화 방해 10, 폭행 40, 말 절도 50, 절도 = 물건 가치의 절반, 탈옥 100, 살인 1,000, 변신(늑대인간·흡혈귀 군주) 1,000. 정당방위는 범죄가 아니지만 경비에 대한 정당방위는 범죄다 — [Fextralife Skyrim Wiki: Crime](https://skyrim.wiki.fextralife.com/Crime)
- 현상금은 9개 영지(hold)별로 따로 쌓이며, 범죄를 저지른 영지에서만 생긴다 — [UESP: Skyrim Crime (검색 요약)](https://en.uesp.net/wiki/Skyrim:Crime)
- 목격자가 신고하기 전에 목격자를 모두 죽이면 현상금이 사라지고 "현상금이 제거되었다"는 메시지가 뜬다. 동물도 목격자가 될 수 있다 — [UESP: Skyrim Crime (검색 요약)](https://en.uesp.net/wiki/Skyrim:Crime)
- 체포 시 선택지: 현상금 지불(훔친 물건 전부 압수, 감옥 증거 상자로), 감옥, 저항(전투). 현상금 100 미만이면 설득으로 넘어갈 수 있고, 도적 길드원은 뇌물, 영주의 세인(Thane)이면 3,000 미만 현상금을 즉시 해소. 지불 대화를 취소하면 벌금 선택 없이 바로 공격받는다 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime); [UESP (검색 요약)](https://en.uesp.net/wiki/Skyrim:Crime)
- 저항 중 무기를 집어넣으면 평판에 따라 공격을 멈추기도 하지만 체포는 된다 — [UESP (검색 요약)](https://en.uesp.net/wiki/Skyrim:Crime)
- 어느 영지든 현상금이 1,000을 넘으면 현상금 사냥꾼이 찾아와 현상금 + 20%를 요구한다 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- 감옥: 감방 침대에서 자면 형기를 채우고, 탈옥하면 현상금이 남는다. 형기에 비례해 기술 진척이 사라지며, 현상금 700 이상이면 최대 7일 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime); [UESP: Jail](https://app.uesp.net/wiki/Skyrim:Jail)
- 훔친 물건에는 "훔친 물건" 태그가 붙어 일반 상인이 사지 않는다. 장물아비(도적 길드)에게 팔거나, 화술 "장물(Fence)" 특성으로 투자한 상인에게 팔 수 있다. 훔친 재료로 제작한 물건은 태그가 없지만, 훔친 물건을 강화·마법부여해도 태그는 남는다. 훔친 골드는 모든 상인이 받는다 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- 소매치기: 은신 상태여야 하며, 기술이 높을수록 들킬 확률이 낮다. 들키면 범죄로 신고되고 물건도 얻지 못한다. 상대 소지품을 보기만 하는 것은 범죄가 아니다 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)

**조작**
- PC 기본 조작에서 Z는 외침/권능(Shout/Power) 키다. 상호작용은 E이며, E를 누른 채 마우스를 움직여 물체를 옮긴다. 은신은 Ctrl 토글이다 — [Fextralife: Controls](https://skyrim.wiki.fextralife.com/Controls); [UESP: Skyrim talk:Controls](https://en.uesp.net/wiki/Skyrim_talk:Controls)

**UI 모드(패턴만)**
- SkyUI는 다른 UI 모드가 의존하는 기반 모드다. Nordic UI는 "모든 것을 교체하는" 전체 개편이며 SkyUI와 SkyHUD를 요구한다. TrueHUD는 True Directional Movement에서 분리된 독립 HUD 모드로, 모듈식이고 사용자 설정이 가능하다. TrueHUD 위젯은 바닐라 스타일이라 Nordic UI와 시각적으로 충돌해 별도 프리셋이 나와 있다 — [Nolvus UI 가이드](https://www.nolvus.net/guide/asc/ui); [Skyrim SE 모딩 가이드: UI](https://sites.google.com/view/skyrimsemoddingguide/the-guide/mod-recommendations/ui-upgrades)

#### 5) DOS2와 야생의 숨결: 표면·원소 상호작용

**DOS2 (Larian, 2017)**
- 시스템 디자이너 Nick Pechenin은 아레나 프로토타입으로 새 원소 조합을 탐색했고, 플레이어 대부분이 보지 못할 조합도 많을 것이라 예상했다. DOS2는 축복·저주 표면을 추가해 1편의 원소 시스템을 확장했다 — [PC Gamer: The making of DOS2](https://www.pcgamer.com/the-making-of-divinity-original-sin-2)
- 1편부터 "물에 선 적에게 번개를 쏘면 물이 감전되어 모두 감전"이 대표 예시였다 — [Larian FAQ](https://larian.com/support/faqs/what-is-environment-interaction_35)
- 저주받은 독은 중독시키고 물리 방어구를 파괴한다(원소 + 축복/저주 변형 예) — [Gamepressure DOS2 가이드](https://www.gamepressure.com/originalsinii/environmental-effects-and-combinations/zea274)
- 원소 친화(Elemental Affinity) 특성은 같은 원소 표면 위에 서 있으면 주문 AP 비용을 1 줄인다(표면을 일부러 만들 이유를 줌) — [Fextralife DOS2: Elemental Affinity](https://divinityoriginalsin2.wiki.fextralife.com/Elemental+Affinity)
- 칭찬: 전장이 "아군이자 적"이 된다(TechRadar), "샌드박스라기보다 도구상자 게임"(PC Powerplay) — [TechRadar](https://techradar.com/gaming/pc-gaming/im-playing-divinity-original-sin-ii-at-last-i-cant-get-enough-of-its-terrain-based-tactical-battles); [PC Powerplay](https://www.pressreader.com/australia/pcpowerplay/20171001/282690457403883)
- 2026년 1월 기사는 Larian이 "모든 게 항상 불타는" 메타에서 벗어나 위치와 캐릭터 기술이 환경 위험보다 중요해지는 방향으로 간다고 보도했다(DOS2 자체인지 차기작인지 불분명) — [In-Game News](https://ingamenews.com/2026/01/larian-is-killing-chaos-why-new.html)

**야생의 숨결 (Nintendo, 2017)**
- GDC 2017에서 후지바야시 히데마로, 타키자와 사토루, 도타 타쿠히로가 발표했다. 화학 엔진은 "규칙 기반 상태 계산기", 물리 엔진은 "규칙 기반 움직임 계산기"로 구분된다. 상태가 일정하지 않은 불·물·얼음 등은 "원소(element)", 나무·바위·플레이어 같은 고체는 "재질(material)"로 분류한다 — [GamesBeat](https://gamesbeat.com/the-legend-of-zelda-breath-of-the-wild-makes-chemistry-just-as-important-as-physics/); [Engadget](https://www.engadget.com/2017/03/12/breath-of-the-wild-gdc-talk/)
- 발표는 "곱셈식 게임플레이(multiplicative gameplay)" 접근을 다뤘고, 물리 시뮬레이션은 Havok으로 만들었다 — [Thumbsticks](https://www.thumbsticks.com/gdc-17-breath-of-the-wild-science-lies)
- 화학 엔진 프로토타입은 8비트(2D) 형태로 먼저 만들었다 — [GameRevolution](https://www.gamerevolution.com/?p=13738)
- 시작의 대지(Great Plateau)는 요리, 날씨·온도 관리, 기력, 물체 물리를 가르치며, 정답을 떠먹이지 않고 힌트만 준다는 평으로 "최고의 튜토리얼 지역 중 하나"로 꼽힌다 — [Wikipedia: Great Plateau](https://en.wikipedia.org/wiki/Great_Plateau); [Game Developer](https://gamedeveloper.com/design/the-maturity-breath-of-the-wild-brings-to-nintendo-s-game-design); [GMTK](https://gmtk.substack.com/p/how-nintendo-solved-zeldas-open-world)
- 반대로 왕국의 눈물의 하늘섬 튜토리얼은 시작의 대지보다 난해하고 압도적이라는 비교 평이 있다 — [The Escapist](https://escapistmagazine.com/?p=144243)

#### 6) 다키스트 던전 1·2 (Red Hook)

- GDC 2016 "Darkest Dungeon: A Design Postmortem"(Tyler Sigman)은 고전 파티 CRPG, 보드게임, 로그라이크, 워게임을 섞고 그 위에 고통(Affliction)·스트레스를 얹었다고 소개되었다 — [GDC Vault](https://gdcvault.com/play/1023089/Darkest-Dungeon-A-Design)
- 고통 시스템의 영감은 게임이 아니라 인간 경험이었고, HBO 〈밴드 오브 브라더스〉가 영향을 줬다 — [PC Gamer](https://www.pcgamer.com/how-darkest-dungeon-got-inspiration-from-band-of-brothers-and-aliens)
- 고통이 플레이어의 조작권(agency)을 빼앗는다는 점(보통은 설계 결함으로 보는 것)을 인정하고 그 균형 잡기의 어려움을 다뤘다 — [Game Developer: Affliction 시스템](https://gamedeveloper.com/design/game-design-deep-dive-i-darkest-dungeon-s-i-affliction-system)
- 두 화폐 구조: 골드는 영웅 유지(치료·스트레스 해소), 가보(heirloom)는 마을 성장(건물 업그레이드) — [Gamenguides](https://www.gamenguides.com/how-to-earn-and-save-gold-in-darkest-dungeon)
- 요양원 치료 도서관 업그레이드는 랭크당 10%, 최대 50% 치료비를 낮춘다. 건물마다 필요한 가보 종류가 다르다 — [SegmentNext](https://segmentnext.com/darkest-dungeon-building-upgrades); [SegmentNext: 골드·가보](https://segmentnext.com/darkest-dungeon-gold-heirlooms)
- 플레이어 불만: 저레벨에서는 치료비를 감당할 방법이 없다. 마을 100% 완성 후 가보를 쓸 곳이 없다는 요청(2015)도 있었다(일화적) — [Steam 토론](https://steamcommunity.com/app/262060/discussions/0/412446292764217701)
- DD2에서 마을(햄릿)을 없앤 이유, Sigman: "햄릿은 1편 구조에 핵심이었지만, 또 다른 마을이나 요새, 캠프로 후속작을 만드는 건 밋밋해 보였다." 대신 갈림길이 있는 구불구불한 길 구조를 택했다 — [NME](https://www.nme.com/features/darkest-dungeon-2-how-redhook-studios-are-reinventing-their-roguelike-classic-3085987)
- 팬 반응은 갈렸다. Nintendo Life는 "꽤 논란이 된 변화", PC Gamer는 "1편만큼 캐릭터에 정이 들지 않는다"고 평했다 — [Nintendo Life](https://www.nintendolife.com/reviews/switch-eshop/darkest-dungeon-ii); [PC Gamer](https://pcgamer.com/darkest-dungeon-2-review)
- 이후 무료 "킹덤즈(Kingdoms)" 모드(Inhuman Bondage DLC와 함께 공개)가 여관 재료를 모아 업그레이드하는 햄릿식 구조를 되살렸다. 여관마다 5개 기술 트리가 있다 — [Epic Games Store 뉴스](https://store.epicgames.com/news/darkest-dungeon-2-inhuman-bondage-dlc-kingdoms-mode-bring-ruin); [VideoGamer](https://www.videogamer.com/?p=1136443)
- 킹덤즈 불만(Steam): 무작위성이 언제든 런을 망치고, 다시 죽을 때까지 오래 반복해야 하며, 역마차 이동이 시간 낭비 — [Steam 토론](https://steamcommunity.com/app/1940340/discussions/0/594013930994537590)

#### 7) 이머시브 심: Dishonored, Prey(2017), Thief

- Dishonored 경비 경계 단계: "전혀 의심 안 함 → 의심 → 인지 → 수색 → 고경계 수색 순찰로 식지만 처음 상태로는 돌아가지 않음"(2012 개발자 발언) — [Softpedia](https://games.softpedia.com/blog/Dishonored-Diary-The-Hit-and-Miss-A-I-299764.shtml)
- 하비 스미스: 경비가 무언가를 들었지만 확신이 없어서 확인하러 간다. "인식의 가장자리를 서핑하는 것" — [Gameranx](https://gameranx.com/updates/id/8728/article/dishonored-co-creative-director-harvey-smith-discusses-bringing-back-stealth-values/)
- 적은 경계 상태를 동료에게 전달해 임무 전체의 경계 수준을 올린다 — [Wikipedia: Dishonored](https://en.wikipedia.com/wiki/Dishonored)
- Dishonored 2 GDC 2017 AI 발표: 여러 NPC 협조, 은신·수색을 위한 공간 추론, 대사·애니메이션용 데이터 기반 규칙 시스템. 중앙 "마스터마인드"가 누가 뒤에서 쏘고 누가 측면을 돌지, 시체 수를 보고 추격 경로가 안전한지 결정 — [GDC Vault](https://gdcvault.com/play/1024159/contactUs); [PC Gamer](https://www.pcgamer.com/dishonored-2s-guards-are-driven-by-a-left-4-dead-like-mastermind-ai)
- Prey 리드 디자이너 Ricardo Bare: 시스템을 고정된 결과가 아니라 "루프"로 생각하라. "몰입형이 꼭 사실적이어야 하는 건 아니다. 규칙이 일관되면 얼마든지 기묘해도 된다" — [Game Developer](https://gamedeveloper.com/design/get-some-design-advice-from-i-prey-i-lead-designer-ricardo-bare); [Game Developer](https://gamedeveloper.com/design/-i-prey-i-devs-explore-the-tenets-of-immersive-sim-design)
- 시스템 리드 Seth Shain: "이 능력은 이 짧은 목록과만 상호작용한다" 식 설계를 피했다. Prey에는 Dishonored식 이진 카오스 미터가 없고 Bare는 이를 "자연스러운 결과"라 부른다. 팀은 "탁상공론 설계를 별로 하지 않고 그냥 게임을 플레이한다" — [PC Gamer](https://pcgamer.com/is-prey-the-bioshock-successor-weve-been-waiting-for)
- GLOO 캐논은 인간을 무력화하는 무기지만 설계자가 계획하지 않은 곳을 오르는 데 쓰인다(즉흥 플레이의 대표 예) — [PlayStation Blog](https://blog.playstation.com/2017/03/02/the-developers-of-prey-love-when-players-improvise/)
- Thief의 빛 보석(Light Gem): 캐릭터의 밝기에 따라 밝아지고 어두워지며 경비가 얼마나 잘 볼 수 있는지 보여 준다. 1인칭에서 플레이어가 자기가 얼마나 밝은지 판단하기 어려워 플레이테스트에서 나온 해결책이며 소리 요소도 있다 — [Thief Wiki](https://thief.fandom.com/wiki/Light_Gem); [Game Developer](https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system); [Game Design Skills](https://gamedesignskills.com/game-design/stealth/)
- Mark of the Ninja는 빛을 이진(밝음/어둠)으로 단순화하고 경비 시야 한계를 화면에 그렸다. Sumo는 HUD 피드백이 다른 플레이어가 실제로 보는 것과 다를 수 있다는 이유도 있어 Thief식 게이지를 뺐다 — [Game Developer](https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules); [PC Gamer](https://www.pcgamer.com/uk/the-unseen-art-of-invisibility-in-games)

#### 8) 2023~2026 실시간·1인칭 D&D류

**Dark and Darker (Ironmace)**
- 시전자는 고정 주문 슬롯 대신 "주문 기억" 시스템을 쓴다. 주문마다 티어만큼 기억 비용이 있고, 앞에 장착한 주문이 우선이며 용량을 넘기는 주문부터 "잊힌다" — [Dark and Darker Wiki: Spell](https://darkanddarker.wiki.spellsandguns.com/Spell); [Dot Esports](https://dotesports.com/indies/news/how-does-spell-capacity-work-in-dark-and-darker)
- 주문은 휴식으로 회복하고, 모닥불 옆에서는 체력과 주문을 더 빨리 회복한다. 워락은 예외, 바드는 다른 클래스의 주문 회복을 돕는다. 위저드의 명상은 24초 동안 주문을 회복한다 — [Dark and Darker Wiki: Spell Restoration](https://darkanddarker.wiki.spellsandguns.com/Spell_Restoration)
- 멀티클래스를 "당분간" 폐기했다 — [MMOs.com](https://mmos.com/news/dark-and-darker-scraps-multi-classing)
- Hotfix #129는 전투 밸런스 기반을 세우는 첫 단계로 소개되었다 — [Patchbot](https://patchbot.io/games/dark-and-darker/articles/1913-early-access-hotfix-129)
- 법적 분쟁: 2025년 2월 1심은 저작권 침해는 아니지만 영업비밀 침해로 85억 원 배상을 명했고, 항소심에서 57억 원으로 줄었으며, 2026년 4월 30일 대법원이 양측 상고를 기각해 확정되었다. 게임은 2023년 Steam에서 내려갔다가 2024년 복귀했다 — [PC Gamer](https://www.pcgamer.com/gaming-industry/south-korean-supreme-court-orders-dark-and-darker-dev-ironmace-to-pay-usd3-84-million-to-nexon/); [PC Gamer (1심)](https://pcgamer.com/gaming-industry/dark-and-darker-developer-did-not-commit-copyright-infringement-court-rules-but-has-to-pay-nexon-nearly-usd6-million-anyway); [GameMeca](https://www.gamemeca.com/en/mv.php?gid=1774678)

**Shadows of the Dungeon (직접 경쟁 후보)**
- 5.5e SRD(SRD 5.2.1 호환) 규칙을 실시간으로 돌리는 1인칭 다크 판타지 던전 크롤러. AC 대비 공격 굴림, 내성, 주문 슬롯, 메타매직, 야생 변신이 실시간으로 처리된다고 소개한다. 4~6명 영웅 파티, 격자 이동 또는 자유 이동, 일시정지 가능한 실시간 전투 — [RPG Codex](https://rpgcodex.net/article.php?id=12983); [RPG Codex](https://rpgcodex.net/article.php?id=12994)
- 2026년 11월 9일 킥스타터 시작, 던전 1~2층 데모 공개, Steam 출시일 미정. 협동 멀티플레이 언급은 확인되지 않았다 — [RPG Codex](https://rpgcodex.net/article.php?id=12994)

**참고: 네버윈터 나이츠(2002)**
- D&D 3판 규칙의 1라운드 = 6초를 실시간으로 돌리고(일시정지 가능), DM이나 싱글플레이어는 언제든 멈추고 행동을 지정할 수 있다. 팬 포럼은 이를 "실시간처럼 보이는 연속 턴제"라 부른다(출처 권위 낮음) — [NWN Wiki](https://nwn.fandom.com/wiki/Neverwinter_Nights); [GOG 포럼](https://static01.gog.com/forum/neverwinter_nights_series/neverwinter_nights_2_is_it_worth_it)

### Inferences (게임별 적용 / 변형 / 회피)

**발더스 게이트 3**
- 적용: "굴림 전 보너스 단계"는 우리 "돕기"(1.5m 안 동료가 두 번째 주사위를 직접 던짐)와 같은 역할이다. BG3는 주문·아이템도 이 단계에 넣는다. 우리도 꺼내기 0.3초 단계에 "인도(Guidance) 소마법이 걸려 있으면 d4 주사위도 함께 꺼내 같이 굴린다"처럼 보너스 주사위를 눈에 보이게 하면 관객 연출이 더 강해진다.
- 변형: 영감 재굴림은 그대로 가져오면 우리 세계관 규칙("주사위 눈은 베스가 정한 운이고 아무도 토를 달지 않는다")과 충돌한다. 대안은 BG3처럼 범위를 좁히는 것이다. ① 도구 판정(자물쇠, 함정)에만 재굴림 허용, 영감을 쓰면 함정이 발동하지 않는 BG3 규칙도 같이 가져온다. ② 사회 판정(흥정, 설득, 기만)은 재굴림 불가. NPC가 이미 주사위 눈을 소리 내 읽었기 때문이다. ③ 파티 공유 상한 4점, 획득은 "의뢰 목표 달성"이나 "자연 20" 같은 공개 이벤트로 한다.
- 변형: 카르마 주사위는 호스트가 결과를 정하는 우리 구조에서 기술적으로 쉽다. 하지만 협동에서는 "누구 주사위를 보정했나"가 공정성 시비가 된다. 기본값은 꺼 두고, 켜면 모든 플레이어 HUD에 표시되는 호스트 옵션(접근성)으로만 둔다.
- 회피: Kotaku 비판처럼 실패가 기회를 막으면 세이브 로드로 도망치게 된다. 우리는 로그라이트라 세이브 로드가 없으므로 모든 판정 실패는 막다른 길이 아니라 다른 경로(전투, 뇌물, 다른 입구)를 열어야 한다. 우리 문서 05의 "판정 실패 시 [설득][뇌물][기만]이 사라지고 세 선택지만 남는" 구조는 이 원칙과 맞다.
- 회피: BG3가 잘라낸 "협동 파트너끼리의 대화 분기"는 만들지 않는다. 우리 문서 05 2.4절(한 상대와는 한 명만 대화, 근처 동료는 웅얼거림과 말풍선을 봄)은 BG3 출시판보다 오히려 낫다. 근접 음성으로 동료가 옆에서 훈수를 둘 수 있기 때문이다. 분기 대신 음성이 롤플레이를 맡게 한다.
- 적용: BG3의 규칙 수정(붙잡기를 보너스 행동 밀치기로, 물약을 보너스 행동으로, 주문 사거리 18m)은 "D&D의 액션 경제를 비디오게임 템포에 맞추는 하우스룰"의 선례다. 1인칭 실시간인 우리에게는 사거리 단축이 더 중요하다. 18m 이상은 조준과 가시성 문제가 생긴다.

**솔라스타**
- 적용: SRD 규칙만 쓰고 신·배경·언어를 직접 만든 방식은 우리 오리지널 세계관(01 세계관 문서)과 같은 방향이다. 솔라스타가 법적 모범 사례다.
- 적용(필수): SRD 5.2.1은 CC-BY-4.0이므로 크레딧, 스토어 페이지, 게임 내 법적 고지에 WotC가 정한 귀속 문구를 그대로 넣는다. CC-BY는 저작권 라이선스라서 "D&D" 상표나 로고 사용은 따로 따져야 한다(일반 원칙, 법률 검토 필요).
- 회피: 솔라스타의 가장 큰 비판은 글이다. 우리는 대사량이 적은 다크 소울식 간접 서사라 이 약점을 피하기 쉽지만, 여관 NPC 대사 품질은 따로 검수해야 한다.
- 범위 교훈: 40명 미만 팀의 솔라스타 II도 레벨 상한 4, 1막 일부로 앞서 해보기를 시작했고 1.0 목표도 레벨 10이다. 우리 "레벨 1~15, 3클래스, 굴 3티어 전부"를 첫 범위로 잡은 것은 소규모 팀 기준으로 크다.

**다크 얼라이언스**
- 회피: D&D 브랜드를 쓰면서 마법과 판정을 빼면 "D&D 같지 않다"는 평을 듣는다. 우리는 클레릭 주문, 내성 주사위, 보이는 판정이 D&D 정체성을 지키는 핵심이다. 이 부분을 범위 축소 대상으로 삼으면 안 된다.
- 회피: 솔로 경험 부실이 주요 감점 요인이었다. 1~4인 협동 게임이라도 1인 플레이(예: 1인일 때 무게 한도, 입장료, 쓰러짐 처리)를 별도로 조율해야 한다. 우리 문서 03의 "출혈 시간 30초 동안 동료가 응급처치"는 혼자일 때 의미가 없으므로 1인 규칙이 필요하다.
- 적용: 협동은 유일하게 일관되게 칭찬받은 요소다. 우리 핵심 방향(친구끼리 하는 협동 코미디)이 맞다는 근거다.
- 회피: 버그와 빈약한 엔드게임. 로그라이트 반복 구조인 우리에게 "같은 굴을 반복해도 새로운가"가 엔드게임이다.

**스카이림**
- 적용: 우리 문서 05의 경비 3지선다(벌금, 감옥, 저항) + 조건부 [설득][뇌물][기만]은 스카이림 구조와 거의 같다. 스카이림의 "목격자를 다 없애면 현상금 소멸"도 우리 6.4 입막음과 같다. 검증된 구조다.
- 적용: 훔친 물건 태그와 장물아비. 우리는 "주인 있는 물건은 붉은 '훔치기'로 표시"(우리 문서 05 6.1)까지 있다. 다음 단계로 "훔친 물건은 일반 상인이 안 사고, 장물아비는 낮은 배율로 산다"를 06 경제 문서에 넣으면 "던전은 돈이다"의 돈 루프와 범죄 루프가 연결된다.
- 변형: 스카이림 감옥은 기술 진척 손실(혼자 하는 게임의 시간 처벌)이다. 우리 감옥은 "다음 원정 1회 결장 + 관전"이다. 협동에서 한 명이 15~20분 관전만 하는 건 그 사람에게 가장 재미없는 처벌이다. 결장한 사람에게 감옥 안 미니 활동(감방 동료에게 소문 듣기, 탈옥 판정)을 주거나, 보석금 선택지를 추가하는 걸 검토한다.
- 회피: 스카이림에서 지불 대화를 취소하면 바로 공격받는다. 실수로 ESC를 눌러 전투가 나는 일은 억울한 처벌이다. 우리 강제 대화창은 ESC로 닫히지 않게 하거나, 닫기를 "벌금 낸다"가 아닌 "다시 생각한다"로 처리한다.
- 회피: 동물 목격자처럼 플레이어가 예측할 수 없는 목격자는 좌절을 부른다. 우리 목격 조건(정면 120도, 밝은 곳 15m, 어두운 곳 5m)은 명확하니 유지하고, 목격자가 생긴 순간 시각 신호(NPC 머리 위 표시)를 준다.
- 확인 필요(조작): 스카이림 PC 기본값에서 Z는 외침 키이고, 물체 들기는 E를 누른 채 움직이는 방식이다. 우리 기획에서 "Z 키로 들기"를 스카이림식이라고 적었다면 사실과 다르다. 키 배치를 정할 때 다시 확인한다.
- 적용(UI 패턴): SkyUI→Nordic UI→TrueHUD 생태계는 "기반 UI 프레임워크 + 교체 가능한 스킨 + 모듈식 HUD 위젯" 구조다. 우리 13 UI 문서도 HUD 위젯을 모듈로 나누면(체력, 무게, 숨 시간, 주사위 기록) 접근성 설정과 이후 모드 지원이 쉬워진다. 에셋은 복사하지 않고 구조만 참고한다.

**DOS2 / 야생의 숨결**
- 적용: 야숨의 "원소(상태가 변하는 것) vs 재질(고정된 물체)" 2분류는 우리 문서 08의 12.2 재질 / 12.3 상태 / 12.4 반응 표와 사실상 같은 구조다. 야숨처럼 반응을 "상태 계산기"로 구현해 스크립트 예외를 만들지 않는다.
- 적용: 야숨이 8비트 프로토타입으로 화학 규칙을 먼저 검증했고, DOS2는 아레나 프로토타입으로 조합을 탐색했다. 우리도 엔진 결정 전에 2D 격자 프로토타입으로 반응 표 12개 항목의 연쇄(불+기름+포자 폭발+물 소화)를 먼저 검증할 수 있다. 싸고 빠르다.
- 적용(가르치기): 시작의 대지처럼 텍스트 없이 첫 원정 1층에 "기름 웅덩이 + 횃불 든 고블린", "물웅덩이" 같은 학습용 방 템플릿을 고정 배치한다. 왕국의 눈물 하늘섬처럼 한꺼번에 너무 많이 보여 주면 압도된다.
- 회피: DOS2의 "모든 게 항상 불타는" 상황은 1인칭 협동에서 더 나쁘다. 아군 오사(우리 문서 04 10장)와 연기·불꽃으로 시야가 가려져 화면이 혼란스러워진다. 반응 표는 지금 규모(12행)를 넘기지 않는 걸 원칙으로 하고, 반응 지속 시간(불바다 18초)을 짧게 유지한다.
- 변형: DOS2 원소 친화(같은 원소 표면 위에서 비용 감소)는 클레릭 주문과 표면을 엮는 아이디어로 쓸 수 있다. 예: 물웅덩이에 서 있으면 화염 피해 절반.

**다키스트 던전 1·2**
- 적용: 두 화폐 분리(골드는 소모, 가보는 영구 성장)는 우리 "런 금고 vs 메타 해금"과 같다. 메타 해금 화폐가 "다 해금한 뒤 쓸 곳 없음"이 되지 않게 끝없는 소모처(치장, 여관 꾸미기)를 둔다.
- 변형: 우리 입장료 15% 인상은 다키스트의 치료비처럼 강제 돈 소모처다. DD1에서 "초반 치료비를 감당할 수 없다"는 불만이 나왔다. 초반 2~3회 원정은 인상률을 낮추거나 첫 원정 보상을 보장하는 완충이 필요하다(10 런과 성장 문서에서 검토).
- 적용: DD2가 마을을 없앴다가 논란이 되었고, 결국 무료 킹덤즈 모드로 여관 업그레이드를 되살렸다. 우리 "여관 주점 허브"를 유지하는 판단이 옳다는 근거다.
- 회피: 킹덤즈의 "역마차 이동이 시간 낭비" 불만. 여관→관문→던전 사이 이동은 몇 초 안에 끝나야 한다.
- 회피: 고통 시스템이 조작권을 빼앗는 것은 다키스트도 인정한 위험이다. 우리 자연 1 사고 표가 캐릭터 조작을 길게 빼앗으면(예: 몇 초 이상 넘어짐) 실시간 협동에서는 턴제보다 훨씬 답답하다. 사고는 짧고 웃긴 결과(물건 떨어뜨림, 소리)로 한다.

**이머시브 심**
- 변형: 우리 목격은 사실상 이진(시야 안이면 목격)이고 소리를 들으면 2초 돌아보기 단계가 하나 있다. Dishonored처럼 "의심" 단계를 하나 더 두어 NPC가 다가와 확인하게 하면 플레이어가 대응할 시간(숨기, 핑계)이 생긴다. "처음 상태로는 돌아가지 않는" 규칙은 우리 6.2절의 "시체 발견 시 이번 런 경비 +1, 수동 지각 +2"와 같은 발상이다.
- 적용: Prey의 "능력이 짧은 목록하고만 상호작용하지 않게"는 우리 원칙 "규칙은 적게, 자유는 크게"와 같다. 상호작용 동사(05 문서 4장)를 대상 종류별로 나누지 말고 재질·상태로 판정한다.
- 변형: Prey는 카오스 미터 대신 "자연스러운 결과"를 쓴다. 우리 악명은 수치지만, 플레이어에게 숫자 대신 세계 반응(NPC가 피함, 가격 인상, 경비 증가)으로 보여 주면 같은 효과를 낸다.
- 변형(협동 은신 표시): Thief 빛 보석은 1인칭에서 자기 밝기를 모르는 문제를 풀었다. 하지만 Sumo가 지적했듯 HUD 표시가 다른 플레이어가 보는 것과 어긋날 수 있다. 우리 은신은 "NPC 수동 지각 vs 내 은신 값"이라 시점과 무관하게 일관되니, HUD에 내 은신 상태(숨음/보임 2단계 정도)를 보여 줘도 안전하다.

**2023~2026 실시간 D&D류**
- 적용: Dark and Darker는 멀티클래스를 보류했고 클래스 정체성을 우선한다. 우리도 3클래스에 멀티클래스 없음을 유지한다.
- 적용: Dark and Darker의 "휴식/모닥불로 주문 회복"은 우리 "짧은 휴식 원정당 1회, 60초 정지"와 같은 축이다. 모닥불처럼 "휴식하기 좋은 장소"를 던전 방 템플릿에 넣으면 휴식이 위치 선택이 된다.
- 회피(법적): Ironmace는 저작권 침해는 인정되지 않았지만 영업비밀 침해로 배상이 확정되었다. 팀원이 이전 직장에서 가져온 코드, 기획서, 에셋은 절대 쓰지 않는다. 기획 문서에 작성 출처와 날짜를 남겨 둔다.
- 경쟁: Shadows of the Dungeon은 "SRD 5.2 + 1인칭 + 실시간"이라는 같은 틈새를 차지한다. 차이점은 우리가 ① 1~4인 협동, ② 무기 공격은 조준(주사위 숨김), 판정만 보이는 d20, ③ NPC가 주사위를 쳐다보는 관객 연출, ④ 입장료·파산 돈 루프라는 점이다. 마케팅에서 "D&D 규칙 충실도"로 경쟁하지 말고 "친구와 굴리는 주사위의 웃음"으로 경쟁해야 한다.

### Gaps
- 다크 얼라이언스 판매량과 동시 접속자: 검색 결과 간 수치가 크게 엇갈렸다(Steam 최고 동시 접속 9,821명이라는 보도와 41명이라는 트래커 수치가 충돌). 출시 당일 Game Pass 포함이라 Steam 수치만으로 판단하기 어렵다. 공식 판매량, 실패 원인에 대한 개발자 회고는 찾지 못했다.
- 다크 얼라이언스의 구체 메커니즘(기력 기반 전투, 짧은 휴식·야영 체크포인트, 주사위 표시 여부)은 리뷰 발췌에서 확인되지 않았다.
- BG3 대화 주사위 화면이 DC를 굴리기 전에 숫자로 보여 주는지 1차 출처로 확인하지 못했다. 카르마 주사위의 정확한 알고리즘도 Larian이 공개한 자료를 찾지 못했다.
- 스카이림 은신 "눈" 표시의 단계(감은 눈→반쯤 뜬 눈→뜬 눈)와 소매치기 성공 확률 공식은 UESP 접근 차단(403)으로 확인하지 못했다.
- Nordic UI, TrueHUD의 구체 기능(적 체력바, 인벤토리 검색·정렬 등)은 Nexus 페이지 본문을 확인하지 못했다.
- DOS2가 표면 조합을 플레이어에게 어떻게 가르치는지(튜토리얼, 툴팁)에 대한 자료는 찾지 못했다. DOS2 전체 표면 상호작용 표도 원문을 읽지 못했다.
- 야숨 GDC 발표의 "곱셈식 게임플레이" 정확한 인용은 2차 출처뿐이라 검증하지 못했다.
- Dark and Darker의 2025~2026 클래스 변경 내역과 Ironmace의 클래스 설계 원칙 원문은 확인하지 못했다.
- 2023~2026년에 출시된 "1인칭 실시간 + 협동 + D&D 규칙" 게임은 확인된 것이 없다. Shadows of the Dungeon은 킥스타터 단계이고 협동 여부가 불명확하다.

---

## Q1. 주사위와 판정을 실시간·협동에서 공정하고 재미있게 만드는 법

### Takeaway
성공한 사례의 공통점은 "주사위를 아무 데나 굴리지 않는다"는 것이다. BG3는 전투 굴림은 자동으로 처리하고 대화·도구 판정에서만 d20 화면을 띄우며, 굴리기 전에 보너스를 더할 기회와 실패 뒤 제한된 재굴림 자원을 준다. 협동에서는 "모두가 같은 결과를 본다"와 "누가 보정을 받았는지 숨기지 않는다"가 공정성의 핵심이다.

### Cited Findings
- BG3는 대화 기술 선택지에서 d20 굴림 화면을 띄우고, 이것이 큰 결정에 긴장감을 준다는 호평을 받았다 — [PC Gamer](https://pcgamer.com/i-love-that-baldurs-gate-3-makes-you-roll-a-die-for-big-decisions)
- BG3 영감은 전투 공격·전투 내성, 탐험 중 자동 판정, 소매치기에는 쓸 수 없고 "d20 굴림 메뉴"의 판정에만 쓴다. 즉 재굴림은 템포가 끊겨도 괜찮은 판정에만 허용된다 — [bg3.wiki: Inspiration](https://bg3.wiki/wiki/Inspiration)
- BG3는 굴리기 전 "보너스 추가" 단계에서 파티가 주문·아이템으로 판정을 강화한다 — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)
- BG3는 지각 판정 일부를 자동으로, 은신은 상대의 수동 지각과 비교해 처리한다(플레이어가 굴리지 않는 판정은 수동 값) — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)
- 카르마 주사위는 "연속 실패를 피하되 대체로 무작위"를 목표로 하며 진입 장벽을 낮추는 장치로 소개된다. 테이블탑 충실도를 원하는 사람은 끄라는 의견이 있다 — [The Escapist](https://www.escapistmagazine.com/how-do-karmic-rolls-work-in-baldurs-gate-3/); [Inverse](https://www.inverse.com/gaming/baldurs-gate-3-karmic-dice); [VideoGamer](https://www.videogamer.com/guides/baldurs-gate-3-karmic-dice)
- Kotaku는 BG3 주사위가 기회를 만들기보다 막는다고 비판했다 — [Kotaku](https://kotaku.com/baldurs-gate-3-larian-rpg-pc-steam-dice-rolls-d20-1850729004)
- 로맨스 같은 관계 결과는 호감도 시스템이 주로 다루고 일부 지점에서만 주사위로 넘긴다(기사 제목) — [PC Gamer](https://www.pcgamer.com/games/baldurs-gate/baldurs-gate-3-writer-says-its-dragon-agey-rep-system-is-there-to-stop-you-totally-breaking-the-npcs-but-it-becomes-a-dice-roll-at-points-to-keep-romance-natural/)
- Shadows of the Dungeon은 AC 대비 공격 굴림과 내성을 실시간으로 처리하지만 일시정지를 허용한다(혼자 하는 파티 게임이라 가능) — [RPG Codex](https://rpgcodex.net/article.php?id=12994)
- Sumo는 HUD 피드백이 다른 플레이어가 보는 것과 어긋날 수 있다는 이유로 가시성 게이지를 뺐다(협동에서 정보 불일치 문제) — [PC Gamer](https://www.pcgamer.com/uk/the-unseen-art-of-invisibility-in-games)
- 다크 얼라이언스는 마법과 D&D 느낌이 거의 없다는 비판을 받았다 — [Windows Central](https://www.windowscentral.com/dungeons-dragons-dark-alliance-review)

### Inferences
- 우리 문서 03의 대원칙("내 주사위는 내가 고른 행동으로만", "무기 공격에는 주사위가 보이지 않음", "고르지 않은 판정은 수동 값")은 BG3가 실제로 쓰는 경계선과 같다. 검증된 선택이므로 유지한다.
- 2초 정지(꺼내기~결과)는 실시간 협동에서 비용이 크다. BG3처럼 "템포가 끊겨도 되는 판정"에만 보이는 주사위를 쓰는 지금 규칙은 맞다. 다만 전투 중 주문 시전(시전 동작 = 주사위 투척)은 예외적으로 템포를 끊으니, 주문 주사위는 별도 측정이 필요하다. 플레이 테스트에서 "전투 중 주문 2초 정지가 답답한가"를 첫 항목으로 확인한다.
- 공정성: 호스트가 결과를 정하고 모두에게 같은 면이 보이는 우리 구조(03 문서 6.4)는 협동 공정성의 기본을 갖췄다. 추가로 ① 굴림 기록(최근 10회, 누구·무엇·눈·DC 결과)을 모두가 볼 수 있게 하고, ② 보정 옵션(연속 실패 완화)을 켜면 전원에게 표시한다.
- DC 숨김: BG3는 DC를 미리 정해 두고 판정한다. 우리는 DC를 숨기고 초록/빨강만 보여 준다. 숨김은 긴장을 주지만 "왜 실패했지"라는 불신을 만들 수 있다. 결과 후에 NPC가 눈을 소리 내 읽는 우리 연출(03 문서 6.5)이 이 불신을 웃음으로 바꾸는 장치이니, 실패 시 "필요했던 눈"을 대략적으로라도(예: "조금 모자랐다 / 한참 모자랐다") 대사에 담는 것을 검토한다.
- 재미: 주사위가 기회를 막는다는 비판을 피하려면 모든 판정에 "실패해도 재미있는 결과"가 있어야 한다. 우리 자연 1 사고 표는 이 점에서 강점이다. 일반 실패(자연 1이 아닌)에도 짧은 결과(소리, 시간 소모, 의심)를 꼭 붙인다.
- 관객 연출(NPC가 주사위를 쳐다보고 눈을 읽음)은 조사한 어떤 게임에도 없는 우리만의 장치다. BG3·솔라스타·Shadows of the Dungeon과 차별화되는 마케팅 포인트로 쓴다.

### Gaps
- BG3에서 DC를 굴리기 전에 보여 주는지, 굴림 화면에 수정치를 항목별로 보여 주는지 1차 출처로 확인하지 못했다.
- 실시간 게임에서 "판정 중 몇 초 정지"를 쓴 사례의 플레이어 반응 데이터는 찾지 못했다.
- 협동 게임에서 주사위 결과를 공유 화면에 띄웠을 때의 공정성 인식에 대한 연구나 개발자 발언은 찾지 못했다.

---

## Q2. 턴제 규칙(턴당 행동, 내성, 집중)을 실시간으로 바꾸는 법

### Takeaway
선례는 크게 세 갈래다. ① 네버윈터 나이츠식 "1라운드 = 6초 실시간 + 일시정지", ② BG3식 "턴제 유지하되 액션 경제를 하우스룰로 손봄", ③ Dark and Darker식 "슬롯을 버리고 주문 기억·휴식 회복으로 재설계". 순수 실시간 액션으로 가면서 D&D 고유 요소를 버린 다크 얼라이언스는 "D&D 같지 않다"는 비판을 받았다. 우리 문서 02의 "1라운드 = 6초, 보너스 행동 6초 공유 쿨다운, 집중은 수동 CON 내성" 표는 ①을 일시정지 없이 확장한 형태다.

### Cited Findings
- 네버윈터 나이츠는 D&D 3판의 6초 라운드를 실시간으로 돌리고, 싱글플레이어나 DM은 일시정지 중 행동을 지정할 수 있다(출처 권위 낮음) — [NWN Wiki](https://nwn.fandom.com/wiki/Neverwinter_Nights); [GOG 포럼](https://static01.gog.com/forum/neverwinter_nights_series/neverwinter_nights_2_is_it_worth_it)
- Shadows of the Dungeon은 공격 굴림, 내성, 주문 슬롯, 메타매직, 야생 변신을 실시간으로 처리하되 일시정지를 둔다 — [RPG Codex](https://rpgcodex.net/article.php?id=12994)
- BG3: 붙잡기를 빼고 보너스 행동 밀치기로, 물약을 보너스 행동으로, 주문 사거리를 18m로 줄였다 — [PC Gamer](https://pcgamer.com/how-baldurs-gate-3-and-bloodlines-2-are-rewriting-the-rules-of-the-tabletop-games-theyre-adapting); [Dot Esports](https://dotesports.com/baldurs-gate/news/baldurs-gate-3-vs-dungeons-dragons-5e-whats-different)
- BG3: 일반 내성은 자연 1/20 자동 결과가 없지만 집중 내성은 예외로 둔다. 사망 내성은 고정 DC 10이고, 쓰러진 대상에 대한 근접 공격은 실패 2회 — [bg3.wiki: Ability checks](https://bg3.wiki/wiki/Ability_checks)
- Dark and Darker: 주문 기억(티어 = 비용, 우선순위, 용량 초과분 망각), 휴식·모닥불 회복, 위저드 명상 24초 — [Dark and Darker Wiki: Spell](https://darkanddarker.wiki.spellsandguns.com/Spell); [Spell Restoration](https://darkanddarker.wiki.spellsandguns.com/Spell_Restoration)
- 다크 얼라이언스: 마법이 거의 없어 D&D 같지 않다는 평 — [Windows Central](https://www.windowscentral.com/dungeons-dragons-dark-alliance-review)
- Larian은 규칙 변경 근거로 포럼의 인기 하우스룰을 찾아 참고했다 — [PC Gamer](https://pcgamer.com/games/baldurs-gate/larian-looked-to-popular-homebrew-d-d-rules-for-baldur-s-gate-3-we-were-like-okay-we-re-not-crazy-some-people-do-it-so-maybe-we-can-try-it-as-well)

### Inferences
- 우리 변환 표(02 문서 2장)는 네버윈터 나이츠의 "6초 = 1라운드"를 계승하면서 일시정지를 없앤 형태다. 일시정지가 없는 협동 1인칭에서는 "턴당 1회" 능력을 "6초 쿨다운"으로 바꾸는 게 유일하게 현실적인 선택이고, 이미 그렇게 되어 있다.
- 보너스 행동 6초 공유 쿨다운은 BG3의 "물약 = 보너스 행동"과 결합하면 좋다. 물약을 보너스 행동으로 두면 전투 중 회복이 빨라져 실시간 템포에 맞는다. 06 경제 문서에서 물약 사용 동작 시간을 확인한다.
- 집중을 "수동 CON 내성"(주사위 없음, 같은 상황이면 같은 결과)으로 처리한 것은 실시간에서 좋은 판단이다. BG3도 집중 내성은 특별 취급한다. 다만 수동 값은 "작은 피해는 항상 버티고 큰 피해는 항상 끊김"이라 결과가 결정론적이다. 플레이어가 그 경계를 알 수 있도록 집중 중인 주문 아이콘에 "다음 X 이상 피해면 끊김" 같은 힌트를 표시하는 걸 검토한다.
- 붙잡기: BG3도 뺐다. 우리 04 문서에 붙잡기가 없다면 그대로 두고, 필요하면 "밀치기"만 둔다.
- 주문 회복: Dark and Darker처럼 "휴식 장소"를 만들면 짧은 휴식이 위치 판단이 된다. 우리는 짧은 휴식을 원정당 1회 60초로 제한했으니, 휴식하기 좋은 방(문 잠금 가능, 막다른 방)을 방 템플릿으로 둘 수 있다.
- 피해야 할 것: 범위 축소를 이유로 클레릭 주문이나 내성 주사위를 빼면 다크 얼라이언스와 같은 비판을 받는다.

### Gaps
- 순수 실시간(일시정지 없음) D&D 5e 게임에서 집중·반응(reaction)·기회 공격을 어떻게 처리했는지에 대한 개발자 자료는 찾지 못했다.
- 다크 얼라이언스가 내성과 주문을 실시간에서 어떻게 처리했는지 구체 자료는 확인하지 못했다.
- Shadows of the Dungeon이 반응(reaction)과 기회 공격을 실시간에서 어떻게 처리하는지는 공개 정보로 확인하지 못했다.

---

## Q3. 범죄·목격 시스템이 결과는 유지하면서 좌절을 피하는 법

### Takeaway
스카이림은 "목격자가 있어야 범죄", "목격자를 제거하면 현상금 소멸", "지불/감옥/저항 + 조건부 설득·뇌물", "훔친 물건 태그와 장물아비"로 결과를 플레이어가 관리할 수 있는 자원으로 만들었다. Dishonored는 경계 단계를 여러 개 두어 "들킬 뻔한 순간"에 대응할 시간을 줬다. 좌절은 예측 불가능한 목격(동물), 대화 취소 즉시 공격, 시간만 빼앗는 처벌(감옥 기술 손실)에서 나온다.

### Cited Findings
- 스카이림은 현상금을 영지별로 따로 계산한다 — [UESP (검색 요약)](https://en.uesp.net/wiki/Skyrim:Crime)
- 목격자를 신고 전에 모두 죽이면 현상금이 사라지며, 동물도 목격자가 될 수 있다 — [UESP (검색 요약)](https://en.uesp.net/wiki/Skyrim:Crime)
- 범죄별 현상금: 침입 5, 소매치기 25, 폭행 40, 살인 1,000, 절도 = 물건 가치 절반 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- 체포 선택지: 지불(훔친 물건 압수), 감옥, 저항. 현상금 100 미만은 설득, 도적 길드원은 뇌물, 세인은 3,000 미만 즉시 해소. 지불 대화 취소 시 즉시 공격 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- 현상금 1,000 초과 시 현상금 사냥꾼이 현상금 + 20%를 요구 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- 감옥은 형기에 비례해 기술 진척을 잃고 최대 7일(현상금 700 이상). 탈옥하면 현상금 유지 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime); [UESP: Jail](https://app.uesp.net/wiki/Skyrim:Jail)
- 훔친 물건 태그, 일반 상인 거부, 장물아비 판매, 제작 시 태그 제거 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- 소지품 보기는 범죄가 아니고, 소매치기는 은신 중에만 가능하며 들키면 물건 없이 범죄 신고 — [Fextralife](https://skyrim.wiki.fextralife.com/Crime)
- Dishonored 경계 단계: 무경계→의심→인지→수색→고경계 순찰(초기 상태로 복귀 안 함). 경계는 동료에게 전파된다 — [Softpedia](https://games.softpedia.com/blog/Dishonored-Diary-The-Hit-and-Miss-A-I-299764.shtml); [Wikipedia](https://en.wikipedia.com/wiki/Dishonored)
- 하비 스미스: "확신이 없으니 확인하러 간다. 인식의 가장자리를 서핑하는 것" — [Gameranx](https://gameranx.com/updates/id/8728/article/dishonored-co-creative-director-harvey-smith-discusses-bringing-back-stealth-values/)
- Dishonored 2는 중앙 AI가 시체 수 등을 보고 추격 경로 안전을 판단한다 — [PC Gamer](https://www.pcgamer.com/dishonored-2s-guards-are-driven-by-a-left-4-dead-like-mastermind-ai)
- Prey는 이진 카오스 미터 대신 "자연스러운 결과"를 택했다 — [PC Gamer](https://pcgamer.com/is-prey-the-bioshock-successor-weve-been-waiting-for)
- Thief 빛 보석은 1인칭에서 자기 가시성을 판단하기 어렵다는 플레이테스트 결과로 만들어졌다 — [Game Developer](https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system)

### Inferences
- 우리 문서 05의 구조(목격 조건 명시, 입막음, 경비 3지선다, 판정 실패 시 선택지 축소, 시체 숨기기, 시체 발견 시 경비 강화)는 스카이림과 Dishonored의 검증된 요소를 이미 담고 있다. 큰 구조 변경은 필요 없다.
- 좌절 방지 체크리스트(우리 게임에 바로 적용):
  1. 목격 순간 신호: 목격이 성립하면 해당 NPC 머리 위 표시 + 짧은 효과음. 플레이어가 "언제 들켰는지" 알아야 입막음(05 6.4)을 시도할 수 있다.
  2. 의심 단계 추가: 소리를 들은 NPC가 2초 돌아보기 뒤 "?" 상태로 다가와 확인하는 단계를 둔다. Dishonored의 "가장자리 서핑"이 은신의 재미다.
  3. 강제 대화창 실수 방지: 스카이림처럼 대화 취소 = 즉시 전투가 되지 않게 한다.
  4. 감옥 처벌 재설계: 협동에서 1명 결장은 그 사람에게 15~20분 관전이다. 감옥 안 활동(소문 듣기, 탈옥 판정 = 보이는 주사위)이나 보석금 선택지를 준다.
  5. 영지별 현상금처럼 범위 제한: 우리는 마을 하나 + 던전이므로 "던전 안 범죄는 목격한 NPC 파티가 살아서 돌아가야 신고"(05 6.6)라는 규칙이 같은 역할을 한다. 플레이어에게 "그 파티를 던전에서 막을 기회"라는 선택을 준다. 좋다.
- 주사위와 범죄의 연결: 우리 소매치기는 주사위가 상대 발밑까지 굴러가고, 주사위 소리가 반경 3m 다른 NPC의 수동 지각을 자극한다(03 문서 6.3). 스카이림에는 없는 고유 위험 요소라 재미있지만, "판정 성공했는데 소리로 들킴"이 반복되면 억울하다. 소매치기처럼 몰래 하는 판정의 주사위 소리 반경은 플레이 테스트에서 따로 조정할 값으로 표시한다.
- 악명은 Prey식 "자연스러운 결과"로 보여 준다. 숫자 대신 NPC 태도, 가격 배율, 경비 수 변화로 체감하게 한다.
- 장물 경제: 스카이림의 "훔친 물건 태그 + 장물아비"를 06 경제 문서에 넣으면 "훔친 것도 돈이다"라는 핵심 원칙과 연결된다.

### Gaps
- 스카이림 소매치기 성공률 공식, 은신 눈 표시의 단계와 감지 계산은 UESP 접근 차단으로 확인하지 못했다.
- 협동 게임에서 한 플레이어의 범죄가 파티 전체를 처벌하는 구조(우리 여관주인 목격 시 전원 추방)에 대한 플레이어 반응 자료는 찾지 못했다. 이 규칙은 친구 간 갈등(트롤링) 위험이 있으니 플레이 테스트에서 따로 확인해야 한다.
- Thief, Dishonored 원작의 목격자 신고 시간(신고까지 걸리는 시간) 수치는 찾지 못했다.

---

## Q4. 개발 범위와 제작비 교훈

### Takeaway
BG3는 470명 규모로 커지고서도 깊은 협동 대화를 "관리 불가"로 잘라냈다. 40명 미만인 솔라스타 II는 레벨 상한 4로 앞서 해보기를 시작했다. 다크 얼라이언스는 WotC 인수 스튜디오의 작품이었지만 엇갈린 평가 뒤 2025년 판매 중단되었다. 소규모 팀이 레벨 1~15, 3클래스, 굴 3티어, 4인 협동, 물리·원소 반응, 범죄 시스템을 한꺼번에 첫 범위로 잡는 것은 비교 대상 중 가장 큰 축에 속하는 야망이다.

### Cited Findings
- Larian: 2014년 약 50명 → BG3 개발 중 470명. DOS1 약 40명, DOS2 약 120명 — [GamesRadar](https://gamesradar.com/after-baldurs-gate-3s-unexpected-success-larian-boss-says-the-studio-is-good-for-quite-a-number-of-years)
- BG3 판매 2천만 장 이상 — [Outlook Respawn](https://respawn.outlookindia.com/gaming/gaming-news/baldurs-gate-3-hits-20-million-sales-as-larian-details-divinity)
- BG3는 깊은 협동 대화를 "대화 트리가 폭발해서" 통째로 잘랐다 — [80.lv](https://80.lv/articles/baldur-s-gate-3-cut-its-deeper-but-uncontrolled-co-op-conversation)
- 빈케는 개인 투자를 포함한 여러 대비책을 두었다 — [GameSpot](https://www.gamespot.com/articles/baldurs-gate-3-dev-had-fallback-plans-if-the-games-risks-didnt-pan-out/1100-6522301/)
- 솔라스타 II: 2025년 목표에서 2026년 3월로 연기, 앞서 해보기 레벨 상한 4·1막 일부, 1.0 레벨 상한 10, 약 1년 앞서 해보기 — [Wccftech](https://wccftech.com/tactical-rpg-solasta-ii-early-access-debut-q1-2026/amp/); [RPG Site](https://www.rpgsite.net/news/19869-crpg-solasta-ii-now-available-on-steam-in-early-access)
- 다크 얼라이언스: 2019년 WotC가 스튜디오 인수, 2025년 2월 판매 중단·서버 종료. WotC는 2023년 1월 미발표 게임 최소 5개 취소 — [Wikipedia: Tuque Games](https://wikipedia.com/wiki/Tuque_Games); [Game Developer](https://gamedeveloper.com/business/wizards-of-the-coast-reportedly-canceled-5-games-in-development)
- 다키스트 던전 1: 앞서 해보기 1년 동안 고통·스트레스 시스템은 크게 바뀌지 않았다(GDC 2016 포스트모템 보도) — [PC Gamer](https://www.pcgamer.com/how-darkest-dungeon-got-inspiration-from-band-of-brothers-and-aliens); [GDC Vault](https://gdcvault.com/play/1023089/Darkest-Dungeon-A-Design)
- DD2: 마을을 뺐다가 논란 뒤 무료 모드로 되살림 — [NME](https://www.nme.com/features/darkest-dungeon-2-how-redhook-studios-are-reinventing-their-roguelike-classic-3085987); [Epic Games Store 뉴스](https://store.epicgames.com/news/darkest-dungeon-2-inhuman-bondage-dlc-kingdoms-mode-bring-ruin)
- 야숨: 화학 엔진을 8비트 프로토타입으로 먼저 검증 — [GameRevolution](https://www.gamerevolution.com/?p=13738)
- DOS2: 아레나 프로토타입으로 원소 조합 탐색 — [PC Gamer](https://www.pcgamer.com/the-making-of-divinity-original-sin-2)
- Prey 팀: "탁상공론 설계를 별로 하지 않고 그냥 게임을 플레이한다" — [PC Gamer](https://pcgamer.com/is-prey-the-bioshock-successor-weve-been-waiting-for)
- Dark and Darker: 멀티클래스 보류. 영업비밀 침해로 57억 원 배상 확정(2026년 4월) — [MMOs.com](https://mmos.com/news/dark-and-darker-scraps-multi-classing); [PC Gamer](https://www.pcgamer.com/gaming-industry/south-korean-supreme-court-orders-dark-and-darker-dev-ironmace-to-pay-usd3-84-million-to-nexon/)

### Inferences
- 첫 출시 범위 축소 제안(근거: 솔라스타 II 레벨 4 앞서 해보기, Dark and Darker 멀티클래스 보류): 레벨 1~15 전부 대신 앞서 해보기에서 레벨 1~5 + 굴 1티어로 시작하고, 레벨 6~15와 2·3티어는 업데이트로 연다. 기획 문서는 15까지 써 두되, 구현과 밸런싱은 단계적으로 한다. 레벨이 오를수록 주문·특성 조합과 밸런스 검증 비용이 급격히 늘어난다.
- 잘라도 되는 것과 안 되는 것: BG3가 협동 대화 분기를 잘랐듯 우리도 "다중 플레이어 대화 분기"는 처음부터 만들지 않는다(근접 음성으로 대체). 반면 보이는 주사위, 클레릭 주문, 돈 루프는 다크 얼라이언스 교훈상 정체성이므로 자르지 않는다.
- 프로토타입 순서: 야숨·DOS2처럼 시스템(반응 표, 목격 규칙, 주사위 판정)을 엔진·아트 결정 전에 2D나 회색 박스로 검증한다. 우리 README의 "엔진: 결정 보류" 상태는 이 순서에 오히려 유리하다.
- 앞서 해보기 활용: 다키스트 1은 앞서 해보기 1년 동안 핵심 시스템이 안정적이었다. 핵심(주사위 연출, 입장료 루프)을 먼저 확정하고 콘텐츠를 앞서 해보기 동안 늘리는 순서가 맞다.
- 허브를 지키는 판단: DD2 사례로 보아 여관 허브는 팬이 기대하는 "정 붙일 곳"이다. 범위 축소 시에도 여관은 남긴다.
- 법적 위생: CC-BY 귀속 문구, 오리지널 세계관, 팀원 이전 직장 자산 배제(Ironmace 사례)를 개발 초기 체크리스트에 넣는다.

### Gaps
- BG3, 솔라스타, 다크 얼라이언스의 개발 예산 공식 수치는 찾지 못했다.
- 솔라스타 1편의 팀 규모와 판매량 공식 수치는 찾지 못했다.
- 다크 얼라이언스의 실패 원인에 대한 Tuque/Invoke 측 공식 회고나 포스트모템은 찾지 못했다.
- 4인 협동 + 물리 + 실시간 판정을 동시에 만든 인디 팀의 제작 기간·인원 사례(예: R.E.P.O., Lethal Company 개발 규모)는 이 조사 범위에서 확인하지 않았다.
