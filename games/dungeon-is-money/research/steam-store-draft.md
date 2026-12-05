# 스팀 상점 페이지 초안 (Steam Store Page Draft)

> 상태: 초안 (2026-12-01 작성, 2026-12-02 결정 반영) · 근거: [README](../README.md), [01 세계관](../01-world.md), [03 판정과 주사위](../03-checks-and-dice.md) 6.5절, [05 자유도](../05-freedom.md), [08 던전](../08-dungeon.md) 12장, [14 아트 디렉션](../14-art-direction.md), 그 밖에 02·10·11·12·13 문서의 수치
> 이 문서는 기획 문서를 고치지 않는다. 기획과 다른 점이 생기면 기획 문서가 맞다.
> 2026-12-02 대화와 주사위 결정 반영: NPC는 주사위 눈을 소리 내어 읽지 않는다. 고블린 눈 읽기("…넷.", "하나.")를 빼고, 고개로 주사위를 따라 보기, 주사위 위의 결과 판, 자연 1 뒤 무리 돌격으로 바꿨다(1장 B, 2장, 5장, 6장). 녹음 대사는 없다.
> 2026-12-02 반영: 레벨 1~10과 서브클래스 카드, 캐릭터 만들기 없음, 런의 끝(파산, 감옥, 최종 보스와 결말 두 개), 전원 입장, 입장료 인상 30%, 깨지는 전리품, 매입소 [전부 팔기], 내성 굴림 없음, 새 목소리 소음 규칙, 가격 9.99달러, 영어 이름, 출시 언어 계획, 일정 보류(입대). 근거는 [퀘스처네어](questionnaire.md) 맨 끝 세 절과 README 16장.

> **2026-12-02 출시 결정 반영:** 2027-02-16(화) **정식 출시**(얼리 액세스 아님). 기본 출시판은 품삯 굴(3층 + 고블린 두목 방), 레벨 1~3, 2~4인(1인도 막지 않음)이다. 확장 1(송장 창고, 레벨 4~6)과 확장 2(악마의 항문, 결말 두 개, 레벨 7~10)는 1/10, 1/17에 정한다(README 14.5절). 그래서 짧은 설명, 게임 소개, 기능 목록을 기본 출시판에 맞추고 확장이 들어가면 바꿀 줄에 `[확장 1]`, `[확장 2]` 표시를 했다. 얼리 액세스 FAQ는 지웠다(3장). 일정은 [출시 계획](dev-plan.md)을 따른다(8장).

## 0. 먼저 읽을 것

### 0.1 이 초안의 규칙

- **카피의 톤:** 세계는 진지하고, 플레이는 웃기다. 카피 자체가 웃기려 하지 않는다. 건조한 문장으로 상황을 적고, 웃음은 상황이 만든다. 느낌표는 쓰지 않는다(01 세계관 11장과 같은 규칙).
- **다른 게임 이름을 상점 카피에 쓰지 않는다.** 스카이림, Lethal Company, R.E.P.O. 같은 이름은 태그 조사(4장)에만 쓴다. 상점 페이지, 트레일러, 캡슐에는 쓰지 않는다. 남의 상표를 빌리면 제휴처럼 보이고, 아류처럼 읽힌다.
- **"D&D", "Dungeons & Dragons"를 어디에도 쓰지 않는다.** 규칙 출처는 7장의 SRD 출처 문구와 "5E 호환(5E compatible)" 표현으로만 밝힌다.
- **숨겨진 진실(01 세계관 8장)은 상점에 쓰지 않는다.** 오르마, "갱은 몸속이다" 같은 내용은 금지. "갱은 숨을 쉰다"까지만 공개된 사실이다.
- **최종 보스도 이름을 쓰지 않는다.** 아우렌 왕, 카노푸스 단지는 상점에 쓰지 않는다. "가장 깊은 굴 끝에 무언가가 있다"와 "결말은 두 개"까지만 쓴다.
- **출시 규칙:** 상점에는 출시 빌드에 실제로 있는 것만 쓴다. 다음 업데이트를 약속하지 않는다(스팀 규칙: 미래에 대해 구체적인 약속을 하지 않는다). 관문의 회색 "곧 열림" 굴은 게임 안에 보이는 것이지만, 상점 글에서는 언제 열린다고 쓰지 않는다.
- `[확인]` 표시는 출시 빌드나 팀 결정으로 채울 자리다.

### 0.2 고유명사 영어 표기 (가안)

상점과 트레일러에 나오는 이름만 정한다. 최종 표기는 번역 CSV(12 문서 2.3절)와 맞춘다. 일본어는 모두 가안이고 일본어 원어민 검수가 필요하다 `[확인]`.

| 한국어 | 영어 | 일본어 (가안) | 비고 |
|--------|------|-------------|------|
| 던전은 돈이다 | Dungeon Is Money | 미정 (가안: ダンジョンは金なり) | 영어 제목은 2026-12-02 결정(Q49). 상표 검색(KIPRIS, USPTO, 스팀 안 같은 이름)은 아직 하지 않았다. 일본어 제목을 따로 둘지 영어 제목을 그대로 쓸지는 미정 |
| 브람홀트 | Bramholt | ブラムホルト | |
| 하르그 갱 | the Harg Mine | ハーグ坑 | |
| 오스윈 펜델 남작 | Baron Oswin Pendel | オズウィン・ペンデル男爵 | |
| 여관 "기울어진 저울" | The Tilted Scale | 酒場「傾いた天秤」 | |
| 품삯 굴 | the Wage Pit | 日銭の穴 | 1티어 |
| 송장 창고 | the Corpse Cellar | 死体倉庫 | 2티어 |
| 악마의 항문 | the Devil's Arsehole | 悪魔のケツの穴 | 3티어. 2026-12-02 결정(Q49). 광부의 상스러운 별명이라는 설정을 살린다. 스팀 콘텐츠 설문에 상스러운 굴 이름을 적는다. 순화가 꼭 필요한 곳에만 the Devil's Backside |
| 주사위 결과 판 "성공 ✓" / "실패 ✗" / "자연 1" | "Success ✓" / "Fail ✗" / "Natural 1" | 「成功 ✓」/「失敗 ✗」/「出目1」 | UI 문구. 주사위 위와 대화창에 뜬다(14 아트 디렉션 8장). 녹음 대사는 없다 |
| 짐꾼 투사 | Porter (가안) | 荷運び闘士 | 파이터 오리지널 서브클래스(02 캐릭터 12.4절) |
| 협잡꾼 | Swindler (가안) | ペテン師 | 로그 오리지널 서브클래스(12.6절) |
| 장례 영역 | Funeral Domain (가안) | 葬送の領域 | 클레릭 오리지널 서브클래스(12.8절). "Grave Domain"은 다른 D&D 책의 서브클래스 이름이라 쓰지 않는다(README 15장) |

---

## 1. 짧은 설명 (Short Description) — 3종

스팀의 짧은 설명 칸은 약 300자다. 아래 글자 수는 공백 포함이다. 세 가지는 서로 다른 훅이다. 상점 공개 때는 A, 출시 주에는 B(트레일러 첫 컷과 맞춘다), 첫 업데이트 때 C로 바꿔 쓰는 안을 권한다.

**출시 언어 (2026-12-02 결정, 로드맵 6장 K1):** 영어와 일본어로 낸다. 한국 지역은 출시 때 팔지 않고, 한국어 글은 한국어 출시 때 쓴다. 일본어 글은 일본어 테스터와 디자이너가 검수한다(유료 검수 없음).

### A. 돈과 입장료 (경제 훅) — 추천: 상점 첫 공개

**KR (150자)**

> 입장료를 내고 던전에 들어간다. 녹슨 경첩, 고블린 이빨, 벽에 박힌 횃불걸이까지 뜯어 나와 전부 판다. 원정이 끝날 때마다 남작은 입장료를 올린다. 욕심낸 만큼 무겁고, 무거운 만큼 느리다. 파산하기 전까지 몇 번을 버틸 수 있을까. 2~4인 협동 1인칭 던전 루터.

`[확장 2]` 마지막 두 문장 앞에 "파산하기 전에 갱 맨 밑바닥까지 가라."를 되살릴 수 있다.

**EN (296 chars)**

> Pay the toll, walk in, and strip the place bare: rusty hinges, goblin teeth, the torch brackets off the walls. Everything sells. After every expedition the Baron raises the toll. Greed makes you heavy, and heavy makes you slow. How long can you last before you go broke? 2–4 player co-op looting.

**JA (139字)**

> 通行料を払ってダンジョンに入る。錆びた蝶番、ゴブリンの歯、壁の松明掛けまで剥がして持ち帰り、全部売る。遠征が終わるたびに男爵は通行料を引き上げる。欲張るほど重く、重いほど遅い。破産するまで、何回の遠征を生き延びられるか。2～4人協力プレイ、一人称視点のダンジョンお宝漁りゲーム。

### B. 고블린이 따라 보는 주사위 (판정 훅) — 추천: 출시 주 (트레일러 첫 컷과 맞춘다)

**KR (181자)**

> 이 세계에서는 모두가 주사위를 들고 다닌다. 고블린에게 거짓말을 하면 당신의 d20이 고블린 발밑으로 굴러가고, 고블린은 고개를 돌려 멈출 때까지 주사위를 따라 본다. 주사위 위에 뜬 글자는 "자연 1". 무리 전체가 달려든다. 진지한 세계, 대놓고 굴리는 판정. 5E 호환 규칙으로 즐기는 2~4인 협동 1인칭 던전 루터.

**EN (298 chars)**

> Everyone in this world carries a die. Lie to a goblin and your d20 rolls to its feet. It follows the die with its head until it stops. Natural 1. The whole pack charges. A serious world where every check is a real roll everyone watches. 2-4 player first-person co-op looting on 5E compatible rules.

**JA (153字)**

> この世界では誰もがサイコロを持ち歩いている。ゴブリンに嘘をつけば、あなたのd20はゴブリンの足元へ転がっていく。ゴブリンは止まるまでサイコロを目で追う。浮かんだ文字は「出目1」。群れが一斉に襲いかかる。世界は大真面目、判定は目の前で振る。5E互換ルールで遊ぶ、2～4人協力の一人称ダンジョンお宝漁りゲーム。

### C. 목소리, 목격, 숨 (자유도 훅)

**KR (150자)**

> 떠들어도 된다. 몬스터는 고함만 듣는다. 하지만 당신을 눈치챈 놈은 말소리까지 듣는다. 소매치기, 뇌물, 시체 숨기기. 범죄는 누가 봤을 때만 범죄다. 숨을 쉬는 갱도가 안에 남은 자를 삼키기 전에, 들 수 있는 건 전부 들고 나와라. 2~4인 협동 1인칭 던전 루터.

**EN (299 chars)**

> Talk all you want. Monsters only hear you shout, until one notices you. Then it hears every word. Pick pockets, bribe guards, hide bodies. It's only a crime if someone sees it. Carry out everything you can before the mine breathes and swallows whoever is still inside. 2-4 player first-person co-op.

**JA (143字)**

> おしゃべりは自由だ。モンスターが聞きつけるのは叫び声だけ。ただし、こちらに気づいたやつには普通の声も聞こえている。スリ、賄賂、死体隠し。罪は見られたときだけ罪になる。息をする坑道が中に残った者を呑み込む前に、持てるものは全部持ち出せ。2～4人協力プレイの一人称ダンジョンお宝漁りゲーム。

---

## 2. 게임 소개 (About This Game)

- 스팀 편집기는 BBCode(`[h2]`, `[list]`, `[*]`, `[img]`)를 쓴다. 아래 마크다운을 옮길 때 바꾼다.
- 각 제목 아래에 3~5초짜리 움짤(GIF 또는 WebM)을 하나씩 넣는 것을 권한다. `▶ 움짤:` 줄이 그 자리다. 움짤은 실제 플레이 화면만 쓴다.
- 기능 목록은 "스트리머가 클립으로 자를 장면" 순서다. 위에 둘수록 클립이 잘 나오는 장면이다.
- 출시 언어 계획(1장 머리)에 따라 영어판(2.2절)을 먼저 쓰고, 일본어판은 영어판에서 옮긴다 `[번역]`. 한국어판(2.1절)은 한국어 출시 때 공개한다 `[미정]`.

### 2.1 KR

#### 던전은 돈이다

변경의 양치기 마을 브람홀트. 7년 전 산사태로 뒷산에 갱도가 드러났다. 갱도는 매일 밤 한 번 숨을 쉬고, 숨이 지나가면 털어 간 방에 보물이 다시 차 있다. 마을은 돈 냄새를 맡은 사람들로 가득 찼고, 남작은 갱 입구에 관문을 세웠다.

들어가려면 입장료를 내야 한다.

#### 주사위는 숨기지 않는다

▶ 움짤: 고블린이 굴러가는 주사위를 고개로 따라 보고, 주사위 위에 "자연 1"이 뜨자 뒤의 무리가 달려드는 장면

- 설득, 기만, 흥정, 소매치기, 자물쇠 따기. 판정할 때마다 캐릭터가 주머니에서 실제 d20을 꺼내 눈앞에 던진다.
- 상대도 그 주사위를 본다. 고블린은 굴러가는 주사위를 멈출 때까지 고개로 따라간다. 결과는 주사위 위에 "성공 ✓", "실패 ✗"로 뜬다.
- 협상 중에 "자연 1"이 뜨면 이야기는 끝이다. 무리 전체가 달려든다.
- 소매치기 주사위가 굴러가면 옆 테이블 손님까지 고개를 돌려 따라 본다. 실패가 뜨면 손님이 돌아서서 경비를 부른다.
- 주문도 주사위로 쓴다. 클레릭이 고블린에게 "엎드려"라고 명령했는데 1이 나오면, 바닥에 엎드리는 건 클레릭이다.
- 주사위 소리도 소음이다. 조용히 하려던 일일수록 크게 들린다.

#### 바닥에 굴러다니는 것도 전부 돈이다

▶ 움짤: 벽의 횃불걸이를 뜯어 내고, 가격 표시 "녹슨 경첩 · 2cp"가 뜨는 장면

- 촛대, 녹슨 못, 고블린 이빨, 깨진 방패. 던전 안의 모든 물건에 가격이 있다.
- 벽에 박힌 횃불걸이는 뜯어서 판다. 문을 통째로 부수면 문짝도 판다.
- 깨지는 물건도 있다. 항아리를 벽에 부딪히면 잃은 값이 그 자리에 뜬다. "−3gp". 비싼 것일수록 깨지는 소리도 크다.
- 가방 한도는 근력으로 정해진다. 무거운 석상과 융단은 손으로 들고 나가야 한다. 욕심낸 만큼 느려진다.
- 반짝인다고 다 돈은 아니다. 비싸 보이는 상자가 이빨을 드러내기도 한다. 감정하기 전까지는 모른다.

#### 꽉 잡아 (2026-12-05 새로)

▶ 움짤: 전속력 마차, 길 사건 하나, 굴 입구 앞에서 꺾여 넷이 날아가 착지하고 한 명이 구르는 장면

- 파티의 로비는 덮개 짐마차의 짐칸이다. 마부에게 행선지를 말하고 모두 따봉을 들면 채찍이 내려온다.
- 마부는 미친 속도로 몬다. 짐칸이 출렁이고 바퀴가 뜨고 풍경이 녹아 흐른다.
- 길에서는 일이 생긴다. 산적, 남작의 검문소, 다친 나그네, 늑대, 우리 마차와 경주하는 다른 파티의 마차, 빠지는 바퀴, 가끔은 마부 자신의 사고. `[확인: 길 사건은 15 흐름 문서에 아직 없다. 문서와 출시 빌드에 맞춘다]`
- 마부는 입구 앞에서 서지 않는다. 마지막 순간에 확 꺾고, 파티는 짐칸에서 통째로 튕겨 나가 입구 앞에 착지한다. 대개는 발부터.
- 마차에 실은 것은 안전하다. 굴 안의 사람이 안전하지 않아도.

#### 입장료는 오르기만 한다

▶ 움짤: 관문 게시판에 새 칙령이 붙고, 공동 금고의 숫자가 줄어드는 장면

- 원정을 한 번 마칠 때마다 남작이 관문세를 35% 올린다. `[확장 1이 들어가면 30%]`
- 원정에는 파티 전원이 함께 들어간다. 입장료도 전원 몫을 낸다.
- 돌아오면 관문 출구 매입소에서 [전부 팔기] 한 번으로 판다. 흥정은 파티가 함께, 매입소 저울잡이와 테이블 위에서 주사위를 굴린다.
- 판매 수익, 입장료, 부활 벌금이 모두 파티의 공동 금고 하나로 오간다. 전원의 입장료를 낼 돈이 없으면 파산이다. 파산도 다 함께 한다.
- 런은 파산하거나 감옥에 가면 끝난다. 한 판은 원정 10번 안팎, 약 3시간이다. `[확장 2: "가장 깊은 굴 끝의 무언가를 쓰러뜨려도 끝난다. 결말은 두 개다."를 더한다]`
- 버틴 원정 수가 점수이고, 같으면 번 돈이 가른다. 기록에는 가장 비싸게 판 물건과, 누가 누구를 죽였는지가 남는다.

#### 몬스터도 당신 목소리를 듣는다

▶ 움짤: 어둠 속 노란 눈 두 개가 소리친 플레이어 쪽으로 돌아서는 장면

- 근접 음성. 가까이 있어야 동료와 말할 수 있다. 흩어지면 정말로 혼자가 된다.
- 평소에는 마음껏 떠들어도 된다. 몬스터는 고함만 듣는다. 하지만 당신을 눈치챈 몬스터는 보통 말소리까지 듣는다. 그 순간 "쉿" 하는 것이 기술이다.
- 죽은 사람의 목소리는 산 사람에게 들리지 않는다. 클레릭이 시체와 대화 주문을 걸어 주면, 60초 동안 시체가 당신 목소리로 말한다. `[확장 1: 시체와 대화는 3레벨 주문(클레릭 5레벨)이라 기본 출시판에는 없다. 기본만 나가면 둘째 문장을 뺀다]`

#### 몰래 하면 괜찮다. 들키면 값을 치른다

▶ 움짤: 여관에서 소매치기, 옆 테이블 손님이 주사위 소리에 돌아보는 장면

- 원정 사이에 파티는 "기울어진 저울"에 묵는다. 싸움 구덩이를 둘러싸고 지은 3층 여관이라, 모든 자리가 구덩이를 본다. 술 창고 아래 어딘가에 노름굴이 있다.
- 대화창의 공통 동사: 설득, 위협, 기만, 뇌물, 거래. 사람에게도, 고블린과 코볼드에게도 똑같이 통한다.
- 여관 손님의 지갑을 털 수 있다. 의뢰인을 죽이면 의뢰는 사라지지만 품속의 지도는 남는다.
- 범죄는 누가 봤을 때만 범죄다. 시체를 통 뒤로 끌어다 두면 아무도 모른다.
- 여관주인에게 들키면 파티 전원이 쫓겨난다. 쇼핑도 레벨업도 못 하고 그대로 던전에 들어간다.
- 경비에게 잡히면 벌금을 내거나, 감옥에 가거나, 저항한다. 감옥에 가면 그 런은 끝이다.
- 악명이 오르면 상인은 값을 올리고, 남작은 입장료를 올린다.
- 마을 범죄는 로비 설정으로 끄거나 "확인 후"로 바꿀 수 있다.
- 고블린은 반짝이는 것을 좋아한다. 뇌물로 주면 길을 비켜 주고, 던져 주면 잠시 정신이 팔린다.

#### 고정되지 않은 건 다 들고, 던진다

▶ 움짤: 기름 병과 횃불을 던져 불바다를 만들고 고블린을 그 위로 유인하는 장면

- 상자, 통, 의자, 떼어 낸 문짝, 시체, 쓰러진 동료까지 들거나 끈다. 무거운 석상은 둘이 같이 든다.
- 기름 병을 던지고 횃불을 던지면 불바다가 된다. 그 위로 고블린을 유인한다.
- 함정은 피할 장애물이자 쓸 도구다. 미리 터뜨리고, 몬스터를 유인하고, 해제한 부품은 팔거나 다시 설치한다.
- 썩은 나무 다리는 과적한 사람을 버티지 못한다.

#### 쓰러져도 아직 죽은 건 아니다 (2026-12-05 새로)

▶ 움짤: 화살 맞고 쓰러진 친구 위에서 사망 내성 주사위가 저절로 굴러 20이 나오고, 친구가 벌떡 일어나는 장면

- HP가 0이 되면 쓰러진다. 사망 내성이 6초마다 저절로 굴러간다. 성공 3번이면 일어나고, 실패 3번이면 죽는다.
- 자연 20은 성공 2번, 자연 1은 실패 2번이다. 쓰러진 채 맞아도 실패 1번이다.
- 동료가 제때 오면 상자 뒤로 끌고 가 응급처치를 해 준다.
- 모두가 동시에 쓰러지면 눈이 감긴다. 몇 시간 뒤 실눈을 뜨면 횃불 든 남작의 사람들이 몸들을 마차로 끌어내고 있다. 산 사람은 가방을 잃고 돌아오고, 죽은 사람은 벌금에 구출비를 더 낸다.
- 들어간 사람이 모두 죽으면 마부는 겁먹고 빈 마차로 달아나고, 남작의 사람들이 짐칸을 비운다.

#### 갱은 숨을 쉰다

▶ 움짤: 횃불 불꽃이 갱 안쪽으로 기울고, 파티가 짐을 든 채 출구로 뛰는 장면

- 화면에 타이머는 없다. 먼 들숨 소리가 들리고 횃불 불꽃이 갱 안쪽으로 기울면 서둘러야 한다.
- 숨이 올 때 안에 남은 사람은 삼켜진다. 가방도 함께 사라진다. 다음 원정에 데려가려면 금고에서 부활 벌금을 낸다.
- 관문 안쪽에는 굴이 여럿 있다. 공식 이름은 번호지만 아무도 그렇게 부르지 않는다. 지금 관문이 들여보내는 곳은 광부들이 품삯 굴이라 부르는 굴이다. `[확장 1·2: 들어간 굴 이름(송장 창고, 악마의 항문)을 더한다]`

#### 직업, 종족, 배경 셋만 고르고 들어간다

▶ 움짤: 레벨 3이 되는 긴 휴식에서 서브클래스 카드 3장이 펼쳐지고 하나를 고르는 장면

- 직업(파이터, 로그, 클레릭), 종족(인간, 드워프, 하플링), 배경(시종, 범죄자, 학자, 병사)을 차례로 고르면 바로 마차에 선다. 나머지는 추천으로 채워져 있고, 지난번에 고른 것이 기본이다. 처음에는 인간과 병사로 시작하고, 다른 종족과 배경은 도전 과제와 런마다 받는 조합 패로 연다. 드워프는 어둠 속 3m를 흑백으로 보고, 하플링은 기어가는 틈을 서서 지난다. 같은 직업을 고른 친구와는 망토 색과 문양으로 구분한다(2026-12-05 디자이너 결정).
- 레벨은 1부터 3까지. 레벨 2에는 클래스 특성을, 레벨 3에는 서브클래스와 카드 3장 중 1장을 받는다. 그 뒤로 커지는 것은 장비와 금고다. `[확장 1: 레벨 1~6, 확장 2: 레벨 1~10과 홀수 레벨마다 카드]`
- 런이 끝나면 레벨과 돈은 사라진다. 기록과 단서는 남는다.

#### 출시 버전에 들어 있는 것 `[확인: 출시 빌드 기준]`

- 2~4인 온라인 협동(친구 초대 전용). 혼자서도 시작할 수 있다.
- 클래스 3종(파이터, 로그, 클레릭), 레벨 1~3, 클래스마다 서브클래스 1개 `[확장 1: 레벨 1~6] [확장 2: 레벨 1~10]`
- 굴 1곳: 품삯 굴(3층과 고블린 두목 방) `[확장 1: + 송장 창고] [확장 2: + 악마의 항문, 가장 깊은 굴 끝의 최종 보스와 결말 두 개]`
- 종족 3종(인간, 드워프, 하플링), 배경 4종(시종, 범죄자, 학자, 병사)과 출신 재주
- 여관 "기울어진 저울"(3층, 싸움 구덩이와 노름굴)과 이름 있는 NPC 12명, 은저울 매입소
- 로비가 되는 덮개 짐마차와 그 사이의 길
- 5E 호환 규칙: 능력치, d20 판정, 이점과 불리, 사망 내성. 그 밖의 내성 굴림은 없다. 범위 공격과 함정은 움직여서 피한다.
- 지원 언어: 영어, 일본어(인터페이스와 자막). 키보드와 마우스.

(이 아래에 7.1절의 SRD 출처 문구를 붙인다.)

### 2.2 EN

> 이 절은 2026-12-02 판이다. 2026-12-05에 바뀐 것(캐릭터 만들기, 종족과 배경, 조합 패, 마차와 길 사건, 사망 내성, 전원 기절과 전멸, 실제 여관)을 넣은 영어·일본어 상점 글은 게임 저장소의 `launch/store/`에 있다. 상점에 붙일 때는 그쪽을 쓴다.

#### Dungeon Is Money

Bramholt was a shepherds' village on the frontier until a landslide opened a mine shaft in the hill behind it. The mine breathes once every night. When the breath passes, the rooms you emptied are full again. The village filled up with people who smelled money, and the Baron built a gate across the mine entrance.

Going in costs a toll.

#### Nobody hides their dice

▶ GIF: a goblin follows the rolling die with its head, "Natural 1" pops up over the die, and the pack behind it charges

- Persuade, deceive, haggle, pick a pocket, pick a lock. Every check, your character pulls a real d20 from a pouch and throws it on the ground in front of you.
- The other side watches it too. A goblin follows the rolling die with its head until it stops. The result pops up over the die: "Success ✓" or "Fail ✗".
- If "Natural 1" comes up mid-negotiation, the talking is over. The whole pack charges.
- When a pickpocket die rolls, even the next table turns to watch it. If it shows a fail, your mark turns around and calls the guard.
- Spells are rolls too. When a cleric orders a goblin to grovel and rolls a 1, the cleric is the one who hits the floor.
- Dice make noise. The quieter the job, the louder they sound.

#### If it's on the floor, it's money

▶ GIF: prying a torch bracket off the wall, price label "Rusty Hinge · 2cp" popping up

- Candlesticks, rusty nails, goblin teeth, cracked shields. Everything in the dungeon has a price.
- Torch brackets come off the wall and sell. Break a door clean off its hinges and the door sells too.
- Some of it breaks. Bump a vase into a wall and the lost value pops up right there: "−3gp". The pricier it is, the louder it cracks.
- Your bag is limited by Strength. Statues and rugs don't fit in a bag, so you carry them out by hand, slowly.
- Not everything that glitters is money. Some expensive-looking chests have teeth. You won't know until you appraise them.

#### The toll only goes up

▶ GIF: a new decree nailed to the gate board while the party coffer drains

- Every time you finish an expedition, the Baron raises the toll by 35%. `[Expansion 1: 30%]`
- The whole party goes in together, and the whole party pays.
- Back outside, the buyer's counter at the gate takes everything with one "Sell All". Haggling is one roll for the whole party, dice on the table against the buyer's.
- Sales, tolls and resurrection fines all go through one shared party coffer. If it can't cover everyone's toll, you're bankrupt. Bankruptcy is a group activity.
- A run ends when you go broke or go to jail. A run is about ten expeditions, around three hours. `[Expansion 2: add "or kill whatever waits at the bottom of the deepest shaft. There are two endings."]`
- Your score is how many expeditions you survived, with total earnings as the tiebreaker. The record also keeps the most expensive thing you sold, and who killed whom.

#### Monsters can hear you

▶ GIF: two yellow eyes in the dark turning toward the player who just shouted

- Proximity voice chat. You have to be close to talk. Split up and you really are alone.
- Talk all you want. Monsters only hear you shout. But once a monster is onto you, it hears normal talk too. Knowing when to say "shh" is the skill.
- The dead can't talk to the living. Unless your cleric casts speak with dead, and your corpse gets sixty seconds to talk in your voice. `[Expansion 1 only: speak with dead is a 3rd-level spell. Cut the second sentence for the base launch]`

#### It's fine if nobody sees

▶ GIF: pickpocketing in the tavern while a patron at the next table turns at the sound of the die

- Every conversation has the same verbs: persuade, intimidate, deceive, bribe, trade. They work on people, goblins and kobolds alike.
- Rob the tavern regulars. Kill a quest giver and the quest is gone, but the map in their coat isn't.
- A crime only counts if someone saw it. Drag the body behind a barrel and nobody knows.
- Get caught by the innkeeper and the whole party is thrown out. No shopping, no leveling up. Straight into the dungeon.
- Get caught by the guard and you pay the fine, go to jail, or resist. Jail ends the run.
- The more notorious you are, the more merchants charge and the higher the Baron sets your toll.
- Town crime can be switched off, or set to ask first, in the lobby settings.
- Goblins like shiny things. Bribe them and they let you pass. Throw them something and they get distracted.

#### Pick it up. Throw it.

▶ GIF: throwing an oil flask, then a torch, and luring goblins into the fire

- Crates, barrels, chairs, doors you broke off, corpses, your downed friend. If it isn't fixed in place, you can carry it or drag it. Heavy statues go faster with two.
- Throw a flask of oil, then a torch. Then lure the goblins across.
- Traps are obstacles and tools. Set them off early, lead monsters into them, or disarm them and sell the parts.
- Rotten wooden bridges don't hold an overloaded adventurer.

#### The mine breathes

▶ GIF: torch flames leaning deeper into the mine as the party runs for the exit, arms full

- There's no timer on screen. When you hear a distant inhale and the torch flames start leaning deeper into the mine, it's time to leave.
- Anyone still inside when the mine breathes is swallowed. So is their bag. Bringing them back next expedition costs a fine from the coffer.
- Past the gate there are several shafts. They have official numbers, but nobody uses them. Right now the gate only lets you into the one the miners call the Wage Pit. `[Expansions 1–2: name the shafts that are in]`

#### Pick a class and go

▶ GIF: on the long rest that reaches level 3, three subclass cards fan out and one gets picked

- No character creation. Pick Fighter, Rogue or Cleric and you're standing in the tavern. Friends on the same class get their own cloak color and mark.
- Levels 1 to 3. Level 2 gives a class feature, level 3 gives your subclass and one card out of three. After that, what grows is your gear and your coffer. `[Expansion 1: levels 1–6. Expansion 2: levels 1–10, a card every odd level]`
- When a run ends, your levels and money are gone. Your records and clues stay.

#### What's in the game `[confirm against the launch build]`

- 2–4 player online co-op (friends and invite codes only). You can also start alone.
- 3 classes (Fighter, Rogue, Cleric), levels 1–3, one subclass per class `[Expansion 1: levels 1–6] [Expansion 2: levels 1–10]`
- 1 shaft: the Wage Pit, three levels and the goblin boss's room `[Expansion 1: + the Corpse Cellar] [Expansion 2: + the Devil's Arsehole, a final boss at the bottom and two endings]`
- The tavern The Tilted Scale with 12 named NPCs, and the buyer's counter at the gate
- 5E compatible rules: ability scores, d20 checks, advantage and disadvantage, death saves. No other saving throws: you dodge area attacks and traps by moving.
- Languages: English and Japanese (interface and subtitles). Keyboard and mouse.

(Paste the SRD attribution from 7.1 below this.)

---

## 3. 출시 형태와 가격

- 2026-12-02 결정으로 **정식 출시**다. 얼리 액세스 FAQ(옛 3.1, 3.2절)는 필요 없어 지웠다. 옛 글은 git 기록에 있다.
- 정식 출시 상점에는 업데이트 계획을 쓰지 않는다. 업데이트는 나온 뒤 공지와 상점 글 고침으로 알린다. 출시 공지(EN/JA)에도 다음 업데이트 날짜를 약속하지 않는다.
- 커뮤니티 문장 하나는 게임 소개 맨 끝에 둘 수 있다: "버그와 의견은 디스코드와 스팀 토론장에서 받습니다. 밸런스를 바꾸면 패치 노트에 숫자로 적습니다." / "We take bug reports and feedback on Discord and the Steam forums. Balance changes go in the patch notes with the actual numbers."

### 3.1 가격 메모

- **정한 것 (Q46):** $9.99, 소액결제 없음. 코스메틱이 생기면 게임 안 화폐로만 판다.
- **다시 묻는 것:** Q46은 MVP 전체(굴 3개, 레벨 1~10)를 보고 정했다. 출시판이 작아져 다시 본다. 추천은 1/17에 확장 2가 들어가면 $9.99, 아니면 $7.99다(출시 계획 11장 질문 1).
- 국내 가격(11,000~12,000원 안)은 한국어 출시 때 정한다.
- **Steam 할인 규칙 (Steamworks 할인 문서, 2026-12-02 확인):**
  - 출시 할인은 출시 전에 걸어야 하고, 7~14일, 40% 이하다.
  - 할인과 할인 사이에는 30일을 쉰다. 계절 할인은 이 규칙에서 빠진다. 하지만 출시 뒤 30일 안과 값을 올린 뒤 30일 안에는 계절 할인에 들어갈 수 없다.
  - 어느 통화든 값을 올리면 30일 동안 할인할 수 없다. 내리는 것은 괜찮다.
  - 그래서 낮게 시작해 큰 업데이트 때 올리는 편이, 높게 시작해 할인으로 버티는 편보다 일정이 덜 막힌다.

---

## 4. 태그, 장르, 카테고리

### 4.1 비교 게임의 태그 (2026-12-01 스팀 상점에서 확인)

| 게임 | 상위 태그 (상점 표시 순서) | 장르 |
|------|-------------------------|------|
| Lethal Company | Online Co-Op, Horror, First-Person, Co-op, Survival Horror, Funny, Exploration, Psychological Horror, Sci-fi, PvE, Atmospheric, Procedural Generation, Aliens, Time Management, Adventure, Dungeon Crawler, Action, Early Access, Action-Adventure, Perma Death | Action, Adventure, Indie, Early Access |
| R.E.P.O. | Horror, Online Co-Op, Multiplayer, Comedy, Co-op, Physics, First-Person, 3D, Stealth, Survival, Funny, Robots, Exploration, Action, Action Roguelike, Procedural Generation, Post-apocalyptic, Sci-fi, Perma Death, Early Access | Action, Early Access |
| PEAK | Multiplayer, Online Co-Op, Co-op, Adventure, Physics, Exploration, First-Person, Comedy, 3D, Procedural Generation, Atmospheric, Action Roguelike, Character Customization, Action, Time Management, Platformer, Horror, Mystery, Survival Horror, Investigation | Action, Adventure, Indie |
| Content Warning | Online Co-Op, Horror, Procedural Generation, Exploration, Action Roguelike, Multiplayer, Comedy, Physics, Co-op, Funny, First-Person, Psychological Horror, Survival Horror, Atmospheric, Adventure, Post-apocalyptic, 3D, Time Management, Investigation, Mystery | Action, Adventure, Indie |
| Dark and Darker | Early Access, Dungeon Crawler, Multiplayer, Loot, Medieval, Extraction Shooter, PvP, RPG, Online Co-Op, PvE, Battle Royale, First-Person, Fantasy, Survival, Class-Based, Magic, Swordplay, Exploration, Dark, Team-Based | Action, RPG, Free To Play, Early Access |

읽는 법:
- **5개 모두:** Online Co-Op, First-Person, Exploration. 이 장르의 바닥이다.
- **협동 코미디 4종 공통:** Co-op, Multiplayer, Horror, Procedural Generation. 코미디 계열은 Comedy, Funny, Physics, Action Roguelike를 나눠 갖는다.
- **Dark and Darker만:** Dungeon Crawler, Loot, Medieval, Fantasy, Class-Based. 이 게임이 협동 코미디 쪽 관객과 판타지 던전 쪽 관객 사이에 서는 자리다.
- 스팀 문서 기준: 태그는 순서대로 가중치가 붙고, 상위 5개가 게임을 설명해야 하며, 일부 필터는 상위 15개를 본다. "비슷한 게임" 추천은 순서보다 겹치는 태그가 중요하고, 흔한 태그(Action)보다 드문 태그가 무겁다.

### 4.2 추천 태그 20개 (우선순위 순)

| # | 태그 | 비교 게임 | 이유 |
|---|------|----------|------|
| 1 | Online Co-Op | 5/5 | 핵심. 친구끼리 하는 게임이다. |
| 2 | Dungeon Crawler | LC, DaD | 장르 정체성. 협동 코미디 중 판타지 던전은 드물다. |
| 3 | Comedy | REPO, PEAK, CW | "웃긴 플레이"의 장르 표시. |
| 4 | Loot | DaD | "던전의 모든 것은 돈이다." 1순위 약속. |
| 5 | First-Person | 5/5 | 상위 5개 안에 시점을 넣는다. |
| 6 | Co-op | 4/5 | Online Co-Op과 함께 검색 필터에 걸린다. |
| 7 | Physics | REPO, PEAK, CW | 들기, 던지기, 깨지는 전리품("−3gp"), 불바다, 무너지는 다리. |
| 8 | Fantasy | DaD | SF가 대부분인 비교군과 갈라지는 점. |
| 9 | Roguelite | — | 런 구조. 파산이나 감옥이면 초기화되고 기록과 단서만 남는다. README의 장르 정의. |
| 10 | Procedural Generation | 4/5 | 원정마다 새로 생성되는 던전. |
| 11 | Multiplayer | 4/5 | 겹침 확보. |
| 12 | Funny | LC, REPO, CW | 분위기 태그. Comedy와 함께 쓴다. |
| 13 | Dice | — | 이 게임만의 차별점. 드문 태그라 가중치가 크다. |
| 14 | Stealth | REPO | 은신, 소매치기, 눈치챈 몬스터 앞의 "쉿". |
| 15 | Immersive Sim | — | 규칙이 부딪혀 사건을 만드는 구조(불, 기름, 목격). 상위 15 필터 안에 넣는다. |
| 16 | Economy | — | 입장료, 매입소, 흥정, 공동 금고. |
| 17 | Exploration | 5/5 | 겹침 확보. 하위에 둬도 추천에는 기여한다. |
| 18 | Class-Based | — | 2026-12-05: 직업·종족·배경을 고르는 화면이 생겼다. Medieval을 교체 후보로 내렸다. |
| 19 | Action Roguelike | REPO, PEAK, CW | 비교군 3개와 겹친다. 실시간 조준 전투라 틀리지 않는다. |
| 20 | Horror | 4/5 | `[플레이 테스트로 확인]` 어둠 속 눈, 숨의 소리가 실제로 무섭다면 유지. 아니면 Time Management(숨 제한, LC·PEAK·CW)로 바꾼다. |

**교체 후보:** Time Management, PvE, Medieval, Tabletop, Dark Fantasy, Perma Death, Atmospheric, RPG.

**붙이지 않는 태그:**
- Extraction Shooter, PvP, Battle Royale: PvP가 없고 총이 없다. 잘못 들어온 손님은 부정 평가를 남긴다.
- Sci-fi, Robots, Aliens, Post-apocalyptic: 해당 없음.
- "Dungeons & Dragons"류 태그: 스팀 태그 목록에 없고(2026-12-01 확인), 있어도 쓰지 않는다. "Proximity Chat" 태그도 목록에 없다. 근접 음성은 설명문으로 알린다.
- Early Access: 정식 출시라 붙지 않는다(2026-12-02 결정).

### 4.3 장르와 카테고리

| 항목 | 선택 | 이유 |
|------|------|------|
| 장르 | Action, Adventure, RPG, Indie | 비교군의 Action, Adventure, Indie에 RPG를 더한다. 클래스, 레벨, 서브클래스 카드, 5E 호환 규칙이 있다. 정식 출시라 Early Access는 고르지 않는다. |
| 플레이어 | Online Co-op. Single-player는 체크하지 않는 안을 권한다 | 혼자서도 시작할 수 있지만(11 문서 1장, README 14.5) 2~4인용으로 맞췄다. 혼자 하려고 산 손님이 실망해 부정 평가를 남길 수 있다. 체크하지 않아도 설명에 "혼자서도 시작할 수 있다"를 쓴다. 공개 매칭이 없으므로 "Online PvP", "MMO"는 고르지 않는다. 디자이너가 정한다(9장). |
| 기능 | Steam Cloud `[구현 시]`, Steam Achievements `[구현 시]` | 저장은 JSON 파일이라 클라우드에 맞다(12 문서 2.4절). |
| 컨트롤러 | 없음 (키보드와 마우스) | 게임패드는 출시판에 없다(README 14.5, 나중 후보). 컨트롤러 지원은 체크하지 않는다. Steam Deck 목표(12 문서 2.6절)는 출시판에서 확인하지 않는다. |
| 언어 | 영어, 일본어: 인터페이스와 자막. 한국 지역은 팔지 않는다(로드맵 6장 K1) | NPC 대사는 영어 TTS 목소리와 자막이다(2026-12-04, 2026-12-05 모두 TTS). 영어는 "전체 음성"을 체크할 수 있다(디자이너 확인). 일본어는 자막만. AI 생성 음성 사용을 밝힌다. |

---

## 5. 캡슐 아트 브리프

### 5.1 규격과 스팀 규칙 (Steamworks 문서, 2026-12-01 확인)

| 자산 | 크기 | 규칙 |
|------|------|------|
| 헤더 캡슐 | 920 × 430 | 필수. 제목 외 글자 금지. 로고가 배경 위에서 잘 읽혀야 한다. |
| 작은 캡슐 | 462 × 174 | 필수. 가장 작게 줄여도 읽히도록 로고가 거의 꽉 차야 한다. 다른 캡슐과 그림이 달라도 된다. |
| 메인 캡슐 | 1232 × 706 | 필수. 대문 노출용. 제목 외 글자 금지. |
| 세로 캡슐 | 748 × 896 | 필수. 제목 외 글자 금지. |
| 라이브러리 캡슐 | 600 × 900 | 필수. 제목 외 글자 금지. |
| 라이브러리 헤더 | 920 × 430 | 필수. 없으면 헤더 캡슐을 쓴다. |
| 라이브러리 히어로 | 3840 × 1240 | 필수. **글자 금지.** 핵심 요소는 가운데 860 × 380 안전 영역에. |
| 라이브러리 로고 | 가로 1280 그리고/또는 세로 720 | 필수. 투명 PNG. 로고 외 글자 금지. 히어로 위에서 읽혀야 한다. |
| 페이지 배경 | 1438 × 810 | 선택. 없으면 마지막 스크린샷으로 만든다. |
| 스크린샷 | 1920 × 1080 이상, 16:9 | 최소 5장. 게임 플레이 화면만. 4장 이상을 "모든 연령 적합"으로 표시해야 일부 노출 자리에 나온다. |

- "얼리 액세스", "넥스트 페스트", 할인, 수상, 리뷰 문구를 캡슐에 넣지 않는다. 이벤트용 글자는 기간이 정해진 아트워크 덮어쓰기(Artwork Override)로만 쓴다.
- 영어 로고 캡슐을 기본으로 올린다. 일본어 제목을 따로 정하면 일본어 상점에 일본어 로고 캡슐을, 한국어 출시 때 한국어 상점에 한국어 로고 캡슐을 올린다. 그림은 같고 로고만 바꾼다.

### 5.2 공통 시각 규칙 (14 아트 디렉션에서)

- **한 문장:** "어둠 속에서 반짝이는 것은 모두 돈이거나, 미끼다."
- 화면 대부분은 깊은 그림자 `#0B1220`과 남색 그림자 `#142235`. 따뜻한 색은 빛(횃불 `#FFD08A` → `#FF9A3C` → `#C8562A`)과 돈(금 `#E8B64C`, `#FFE08A`)에만 쓴다.
- 채도 높은 색은 빛, 돈, 마법, 위험 네 가지뿐이다.
- 가장 밝은 점은 금화의 반짝임이어야 한다.
- 인물과 몬스터는 둥글고 두툼한 로우폴리. 조명은 진지한 공포 영화. 이 어긋남이 이 게임의 맛이다.
- 캡슐도 게임 모델로 연출해서 렌더한다. 게임과 동떨어진 일러스트로 기대를 부풀리지 않는다.

### 5.3 키 아트 콘셉트 3안

**A안 "주사위를 보는 고블린" (추천, 주력 키 아트)**
- 돌바닥 위 횃불 빛의 둥근 웅덩이. 가운데에 d20 하나가 막 멈췄다. 눈이 보이는 각도.
- 고블린 한 마리가 쪼그려 앉아 주사위를 내려다본다. 뼈 가면을 쓰고 고개를 한쪽으로 기울인 "의심" 자세. 가면 눈구멍 안의 노란 눈빛 두 점이 가늘다(14 아트 디렉션 7.2절, 얼굴과 표정은 그리지 않는다).
- 빛 반경 바로 바깥 어둠 속에 노란 눈 여러 쌍. 무리가 결과를 기다린다.
- 화면 가장자리에 플레이어의 1인칭 손. 한 손에 횃불, 다른 손은 방금 주사위를 던진 모양.
- 바닥에 흩어진 금화 몇 개가 반짝인다. 고블린 허리춤에도 반짝이는 잡동사니.
- 웃음 포인트: 고블린이 너무 진지하다.

**B안 "욕심"**
- 좁은 갱도. 플레이어 캐릭터가 등에 떼어 낸 문짝을 메고, 팔에 촛대 다발, 허리에 냄비를 매달고 횃불은 겨드랑이에 끼워 간신히 들고 간다(얼굴은 투구와 두건으로 가려져 있다).
- 뒤에서 동료 둘이 석상을 같이 들고 있다.
- 발밑은 썩은 나무 다리. 판자 하나에 금이 갔다.
- 앞쪽 어둠 속, 반짝이는 보물 상자 하나. 뚜껑 틈으로 이빨 한 줄(미믹).

**C안 "관문"**
- 노을(`#2B2A4A` → `#C8562A`). 남작의 석조 관문과 칙령 게시판. 그 뒤로 산에 검은 입처럼 벌어진 갱 입구.
- 마차가 관문 앞 공터에 막 섰다. 남작 초소의 창살 아래에 동전이 쌓인다.
- 횃불 불꽃이 갱 쪽으로 살짝 기울어 있다(숨의 단서, 아는 사람만 안다).
- 라이브러리 히어로나 페이지 배경에 맞는 넓은 구도.

### 5.4 자산별 구도

| 자산 | 구도 |
|------|------|
| 헤더 캡슐 920×430 | A안. 왼쪽 60%에 고블린과 주사위, 오른쪽 40%에 로고. 주사위 눈과 고블린의 뼈 가면이 작게 줄여도 보이도록 크게. |
| 작은 캡슐 462×174 | 그림은 거의 빼고 로고가 꽉 찬다. 배경은 어둠에 횃불 빛 한 덩어리와 금화 반짝임 몇 점. 로고의 "돈"/"MONEY"가 금색으로 빛나는 것이 이 크기에서 읽히는 유일한 장치다. |
| 메인 캡슐 1232×706 | A안 확장. 빛 반경 밖 눈 여러 쌍까지 보이는 넓은 구도. 로고는 위쪽 가운데. |
| 세로 캡슐 748×896 | A안 세로. 위에 로고, 가운데 내려다보는 고블린, 아래 주사위와 금화. 시선이 위에서 아래로 떨어진다. |
| 라이브러리 캡슐 600×900 | 세로 캡슐과 같은 그림, 비율만 맞춘다. |
| 라이브러리 히어로 3840×1240 | C안 또는 B안의 넓은 판. 글자 없음. 안전 영역 860×380 안에 관문과 갱 입구(또는 욕심 많은 캐릭터). 로고가 들어갈 왼쪽 아래나 가운데 아래를 비운다. |
| 라이브러리 로고 | 로고만, 투명 PNG. 어두운 히어로 위에서 읽히도록 밝은 테두리나 그림자. |
| 페이지 배경 1438×810 | 아주 어두운 갱도 벽. 거의 검정에 가까워서 상점 글자를 방해하지 않는다. 오른쪽 위에 횃불 빛 하나. |

### 5.5 제목 로고 메모

- **한국어 "던전은 돈이다":** "돈" 한 글자를 금색(`#E8B64C`에서 `#FFE08A`로 그라데이션)으로, 나머지는 돌색이나 뼈색(`#C9D1D9` 계열). "돈"의 받침 ㄴ 자리를 동전 테두리처럼 처리하는 안을 검토.
- **영어 "DUNGEON IS MONEY":** "MONEY"를 금색. "MONEY"의 O를 위에서 본 d20(20 면)이나 아우렌 금화로 바꾸는 안. 금화로 할 때는 가장자리에 이빨 자국 홈을 넣는다(01 세계관 단서 1. 아는 사람만 알아본다).
- 로고에 주사위 장식을 넣으면 한 군데만. 주사위와 금화를 둘 다 넣으면 작은 캡슐에서 뭉개진다.
- 획은 두껍고 각지게. 로우폴리의 평평한 면과 맞춘다. 가는 세리프는 작은 캡슐에서 사라진다.
- 글꼴은 직접 그린 레터링이나 OFL 글꼴을 바탕으로 한다(7.3절). 맑은 고딕, 바탕, 궁서 같은 Windows 시스템 글꼴은 쓰지 않는다.
- OFL 글꼴은 이미지 안에 써도 되고, 이미지에는 출처 표시가 필요 없다. 글꼴 파일을 게임에 넣을 때만 라이선스 의무가 생긴다.

---

## 6. 트레일러 스토리보드 (약 86초)

> **2026-12-05:** 새 트레일러 세 편(85초, 세로 30초, 15초 루프), 찍기 계획, 갱신한 스크린샷·움짤 목록은 [트레일러 콘셉트](trailer-concepts.md)에 있다. 아래 옛 스토리보드의 "둘이서 석상을 같이 든다"(같이 들기를 뺐다), "기름 병과 불바다"(쏟아지는 액체를 뺐다), "관문지기 탁자로 빠져나가는 금고"(관문 화면이 없어지고 입장료는 마차 출발 때 빠진다, 15 §3.1)는 지금 규칙과 맞지 않는다. 홍보 전체 계획은 [마케팅 전략](marketing-strategy.md).

원칙:
- 첫 5초 안에 가장 잘 잘리는 장면(고블린이 주사위를 따라 보고 자연 1이 뜨는 장면)을 둔다. 로고, 회사 이름 화면으로 시작하지 않는다.
- 게임 화면만 쓴다. 근접 음성은 팀원이 실제로 플레이하며 녹음한다(녹음 동의를 받는다).
- 많은 사람이 소리 없이 본다. 핵심 대사는 자막을 단다. 자막은 게임 안 대화 자막 스타일로(대화에는 말풍선이 없다).
- 언어판은 같은 컷에 자막, 결과 판 글자, 플레이어 음성만 바꾼다. 고블린과 NPC는 영어 TTS 하나라 바꿀 것이 없다. 영어판과 일본어판을 먼저 만들고(일본어 자막은 영어판에서 옮긴다 `[번역]`), 한국어판은 한국어 출시 때 만든다. 아래 표는 KR / EN 자막만 적었다.
- 트레일러 v1은 상점 공개 주(1/18~1/22)에 올린다. 넥스트 페스트는 하지 않는다(8.1절).
- 2026-12-02에 바뀐 규칙을 반영했다: 치유 주문의 1이 고블린에게 가던 컷은 명령 주문의 역류(03 판정 문서 7장)로, "한 명만 들여보내는" 마지막 컷은 전원 입장과 파산으로, 속삭임 컷은 새 목소리 소음 규칙(11 멀티플레이 2.2절)으로 바꿨다. 입장료 숫자는 인상 30%(10 런과 성장 5장)를 따른다.

| 시간 | 화면 | 소리 | 자막 / 문구 (KR / EN) |
|------|------|------|---------------------|
| 0:00–0:04 | 검은 화면. 돌바닥에 d20이 떨어져 횃불 빛 안으로 굴러 들어간다. 뼈 가면을 쓴 고블린이 고개를 돌려 주사위를 끝까지 따라 본다. 주사위가 멈추고 그 위에 작은 판이 뜬다. "1 · 자연 1". | 주사위 구르는 소리. 1의 금 가는 소리. 정적. | 없음 |
| 0:04–0:08 | 고블린이 고개를 든다. 뒤의 어둠에서 노란 눈들이 일어서고, 무리가 한꺼번에 달려든다. | 플레이어(근접 음성): "아니, 잠깐만…" / "No, no, wait..." | 모두가 주사위를 본다. / Everyone watches the roll. |
| 0:08–0:13 | 관문 바깥, 노을. 공동 금고에서 동전이 남작 초소의 창구로 빠져나간다. 칙령 게시판. | 동전 소리. 바람. | 입장료를 낸다. / Pay the toll. |
| 0:13–0:23 | 빠른 컷 몽타주. 횃불걸이를 2초 동안 뜯어 냄 → 가격 표시 "녹슨 경첩 · 2cp" → 고블린 이빨을 가방에 → 문을 부수고 문짝을 들고 감 → 들고 가던 도자기 항아리가 문틀에 부딪혀 "−3gp" → 둘이서 석상을 같이 든다. | 경쾌하지 않은 낮은 타악. 물건마다 동전 짤랑. 항아리에서는 금 가는 소리. | 바닥에 굴러다니는 것도 전부 돈이다. / If it's on the floor, it's money. |
| 0:23–0:28 | 어둠 속에서 가장 밝은 반짝임, 보물 상자. 손을 뻗는 순간 뚜껑이 이빨을 드러낸다. | 정적 → 이빨 소리. 플레이어 비명. | 없음 |
| 0:28–0:36 | 어두운 복도. 둘이 평범하게 떠든다(근접 음성, 트레일러 자막). 어둠 속 눈들은 움직이지 않는다. 셋째가 멀리서 소리친다. "금이다" / "Gold" (고함). 어둠 속 눈들이 일제히 그쪽으로 돈다. 첫째가 "쉿" 하고 입을 막는다. | 수다 → 고함 → 정적. | 몬스터도 당신 목소리를 듣는다. / Monsters hear your voice. |
| 0:36–0:43 | 기름 병을 던진다. 횃불을 던진다. 불바다. 반짝이는 숟가락을 던져 고블린을 불 위로 유인. 불붙은 고블린이 비명을 지르며 달아난다. | 유리 깨짐, 불 붙는 소리, 고블린 비명. | 없음 |
| 0:43–0:49 | 클레릭이 고블린을 가리키며 명령 주문. "엎드려." 주사위가 금이 가며 "1". 클레릭이 그 자리에 납작 엎드린다. 고블린이 엎드린 클레릭을 내려다본다. | 성가 → 끊김. 바닥에 몸 부딪히는 소리. 정적. 클레릭: "엎드려." / "Grovel." | 없음 (장면만으로 웃긴다) |
| 0:49–0:55 | 여관. 손님 뒤에서 소매치기. 주사위가 손님 발밑으로 굴러간다. 손님과 옆 테이블 사람들이 고개를 돌려 주사위를 따라 본다. 주사위 위에 "3 · 실패 ✗". 손님이 돌아서서 경비를 부른다. | 여관 소음 → 주사위 소리 → 정적. 손님: "경비." / "Guard." | 몰래 하면 괜찮다. / It's fine if nobody sees. |
| 0:55–1:01 | 썩은 나무 다리. 문짝과 촛대를 잔뜩 든 캐릭터가 건너다 다리가 무너진다. | 나무 갈라지는 소리. 동료들 웃음(근접 음성). | 욕심의 대가. / Greed has a weight limit. |
| 1:01–1:07 | 관전 화면 "관전 중 · 이름". 시체와 대화 주문. 시체가 말한다. `[확장 1: 시체와 대화는 3레벨 주문이라 기본 출시판에 없다. 기본만이면 관전 화면에서 죽은 두 사람이 서로 탓하는 컷(죽은 사람끼리만 들리는 음성)으로 바꾼다]` | 시체(플레이어 목소리): "내 가방 챙겨." / "Take my bag." | 죽은 친구에게는 60초가 있다. / Dead friends get sixty seconds. |
| 1:07–1:14 | 숨. 횃불 불꽃이 갱 안쪽으로 기울고 먼지가 안쪽으로 흐른다. 파티가 짐을 든 채 출구로 뛴다. 한 명이 금 촛대를 떨어뜨리고 멈칫, 돌아간다. | 먼 들숨 소리가 점점 커진다. | 갱은 숨을 쉰다. / The mine breathes. |
| 1:14–1:20 | 관문 게시판에 새 칙령. 1인 입장료 숫자가 5gp → 9.1gp → 40.9gp → 74.5gp로 바뀐다(원정 1, 3, 8, 10. 기본 출시판 35%, 10 문서 10.4절. 확장 1이 들어가면 30%의 5 → 8.5 → 31.4 → 53). 금고 숫자가 넷의 입장료에 모자란다. 관문지기가 고개를 젓고 관문이 닫힌다. | 칙령 못 박는 소리. 동전 몇 개 떨어지는 소리. 관문 닫히는 소리. | 파산할 때까지. / Until you go broke. `[확장 2: "Or reach the very bottom."을 되살린다]` |
| 1:20–1:26 | 로고. 주사위 하나가 굴러 "20"으로 멈추고 금빛으로 빛난다. 그 옆에 "던전은 돈이다" / "DUNGEON IS MONEY". | 짧은 금속음. | 2~4인 온라인 협동 · 2027년 2월 16일 · 지금 찜하기 / 2–4 Player Online Co-op · February 16, 2027 · Wishlist Now (출시 뒤에는 "지금 구매" / "Available Now") |

추가 편집본:
- **30초판(소셜):** 0:00–0:08, 0:23–0:28, 0:43–0:49, 0:49–0:55, 1:20–1:26.
- **세로 15초판(쇼츠, 릴스):** 고블린 컷 하나만. 주사위 → 고블린이 고개로 따라 봄 → "자연 1" → 무리 돌격 → 로고.
- 출시 주에는 상점의 첫 트레일러를 게임 플레이 트레일러(이 스토리보드)로 둔다.

---

## 7. 법적 고지와 출처 문구

> 이 장은 초안이다. README 15장대로 상업 출시 전에 법률 검토를 받는다.

### 7.1 SRD 출처 문구 (상점 페이지와 크레딧)

2026-12-01 기준, Wizards of the Coast가 SRD PDF의 "Legal Information" 쪽에 적어 둔 문구다. 고치지 않고 그대로 쓴다. 실제로 가져온 SRD 버전의 문구만 쓰고, 둘 다 썼으면 둘 다 넣는다.

**SRD 5.2.1 (현재 최신. 06 문서의 "SRD 5.2" 가격 기준은 5.2.1로 맞추는 것을 권한다)**

```
This work includes material from the System Reference Document 5.2.1 ("SRD 5.2.1") by Wizards of the Coast LLC, available at https://www.dndbeyond.com/srd. The SRD 5.2.1 is licensed under the Creative Commons Attribution 4.0 International License, available at https://creativecommons.org/licenses/by/4.0/legalcode.
```

**SRD 5.1 (5.1에서만 가져온 내용이 있을 때)**

```
This work includes material taken from the System Reference Document 5.1 ("SRD 5.1") by Wizards of the Coast LLC and available at https://dnd.wizards.com/resources/systems-reference-document. The SRD 5.1 is licensed under the Creative Commons Attribution 4.0 International License available at https://creativecommons.org/licenses/by/4.0/legalcode.
```

- 5.1 문구 속 주소는 지금 D&D Beyond로 넘어가지만(301 리디렉션), 문구는 공식 문구 그대로 둔다.
- 5.2.0 판(이전 판)을 썼다면 그 PDF의 Legal Information 쪽 문구를 쓴다.

**한국어 상점 페이지:** 위 영어 공식 문구를 그대로 넣고, 그 아래에 비공식 번역을 덧붙일 수 있다.

```
(비공식 번역) 이 저작물에는 Wizards of the Coast LLC의 System Reference Document 5.2.1("SRD 5.2.1")의 내용이 포함되어 있으며, 원문은 https://www.dndbeyond.com/srd 에서 볼 수 있습니다. SRD 5.2.1은 크리에이티브 커먼즈 저작자표시 4.0 국제 라이선스(https://creativecommons.org/licenses/by/4.0/legalcode)에 따라 이용할 수 있습니다.
```

**변경 표시 (법률 검토에서 결정):** CC-BY-4.0은 원저작물을 고쳤으면 고쳤다고 밝히라고 한다. 이 게임은 실시간 전투용으로 규칙을 바꿨다(AC를 튕김 확률로 해석 등). 아래 한 줄을 출처 문구 다음에 두는 안.

```
SRD material has been adapted for real-time play.
(SRD의 내용은 실시간 플레이에 맞게 바꿔 사용했습니다.)
```

### 7.2 규칙 출처를 안전하게 말하는 법

SRD의 Legal Information은 출처 문구 외에 Wizards에 대한 다른 출처 표시를 넣지 말라고 하고, 대신 "compatible with fifth edition" 또는 "5E compatible"이라는 문장은 써도 된다고 한다.

| 쓴다 | 쓰지 않는다 |
|------|-----------|
| 5E compatible / compatible with fifth edition | Dungeons & Dragons, D&D, DnD |
| 5E 호환 규칙 / 5판 호환 | "D&D 5e 규칙 기반", "D&D식", "공식", "라이선스 받은" |
| 7.1절의 SRD 출처 문구(상점 하단, 크레딧) | "Dungeons & Dragons is a trademark of Wizards…" 같은 상표 고지. 출처 문구 외 Wizards 언급이 되고, D&D 이름이 페이지에 오른다. |
| SRD에 실린 이름 그대로의 몬스터, 주문, 물건(그 SRD 판의 표기를 따른다) | Wizards 로고, 앰퍼샌드 드래곤, 공식 세계관 이름, SRD에 없는 몬스터 |

- 상점 카피, 태그, 트레일러, 캡슐, 보도자료, 패치 노트, 게임 안 문자열 전부에 같은 규칙을 쓴다. 기획 문서 안의 "D&D식 XP", "D&D 운반 규칙" 같은 표현은 내부용이고, UI 문자열로 옮기지 않는다.
- SRD 5.2는 상표 때문에 일부 이름을 바꿨다. 5.2.1을 출처로 밝히면, 몬스터와 주문 이름을 5.2.1 표기에 맞춘다(Wizards의 "Converting to SRD 5.2.1" 안내를 참고).
- SRD는 글만 허락한다. 공식 책의 그림이나 몬스터 디자인을 참고해 따라 그리지 않는다.
- CC-BY-4.0은 원저작자의 보증이나 제휴를 암시하는 것을 허락하지 않는다. "Wizards가 인정한" 같은 인상을 주는 문장, 배치, 로고를 쓰지 않는다.

### 7.3 글꼴 라이선스 (크레딧과 게임 폴더에 넣을 것)

| 글꼴 | 라이선스 | 쓰는 곳 | 크레딧 / 동봉 |
|------|---------|--------|-------------|
| Pretendard | SIL Open Font License 1.1 | 게임 UI 전체(13 UI 문서 2.2절) | 아래 저작권 줄 전부와 OFL.txt 전문을 게임 폴더에 동봉 |

Pretendard 라이선스 파일의 저작권 줄(그대로 옮긴다):

```
Copyright (c) 2021, Kil Hyung-jin (https://github.com/orioncactus/pretendard), with Reserved Font Name 'Pretendard'.
Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'.
Copyright (c) 2016 The Inter Project Authors (https://github.com/rsms/inter), with Reserved Font Name 'Inter'.
Copyright 2021 The M+ FONTS Project Authors (https://github.com/coz-m/MPLUS_FONTS), with Reserved Font Name 'M PLUS 1'.
This Font Software is licensed under the SIL Open Font License, Version 1.1.
```

- "Reserved Font Name"이 있다. 글꼴 파일을 고쳐서(용량 줄이려고 글자를 잘라 낸 서브셋 포함) 게임에 넣으면 그 파일 이름에 "Pretendard"를 쓸 수 없다. 원본 파일을 그대로 넣는 것이 가장 간단하다.
- 글꼴 파일만 따로 팔 수 없다. 게임에 넣어 배포하는 것은 된다.

UI 테마 시안(`ui/themes/`)에 쓰인 글꼴. 채택하면 위와 같이 각 글꼴의 OFL.txt 저작권 줄을 옮겨 적는다:

| 글꼴 | 라이선스 |
|------|---------|
| Black Han Sans, East Sea Dokdo, Gaegu, Gowun Batang, Gowun Dodum, Nanum Myeongjo, Nanum Pen Script, Song Myung, Noto Sans KR | SIL OFL 1.1 (Google Fonts 배포본. 채택할 때 각 파일의 라이선스를 다시 확인) |
| Malgun Gothic(맑은 고딕), Batang(바탕), Gungsuh(궁서) | Windows 시스템 글꼴. **게임에 넣거나 마케팅 아트에 쓰지 않는다.** 시안의 대체 글꼴로만 적혀 있다. |

### 7.4 그 밖의 크레딧 고지 (엔진과 라이브러리)

판을 고정할 때(12 문서 2.1절) 각 LICENSE 파일의 저작권 줄을 그대로 옮긴다.

| 구성 요소 | 라이선스 | 할 일 |
|----------|---------|------|
| Godot Engine | MIT | Godot 라이선스 전문과 서드파티 고지를 크레딧이나 "라이선스" 화면에 넣는다. `Engine.get_license_text()`, `Engine.get_copyright_info()`로 게임 안에서 띄울 수 있다. |
| Jolt Physics | MIT | Godot 모듈로 들어 있으면 Godot 서드파티 고지에 포함된다. 따로 확장으로 넣으면 그 LICENSE를 넣는다. |
| GodotSteam | MIT | LICENSE 저작권 줄을 크레딧에 넣는다. |
| Steamworks SDK | Valve SDK 이용 약관 | 약관의 재배포 조건을 따른다. |
| gdUnit4 | — | 테스트 전용. 출시 빌드에 넣지 않으면 고지 불필요. |

---

## 8. 상점 페이지 체크리스트와 준비 순서

### 8.1 Steam 일정 규칙 (Steamworks 문서, 2026-12-02 확인)

- 공개 예정(Coming Soon) 페이지는 출시 **2주 이상** 전에 공개되어 있어야 한다.
- 상점 페이지 검토는 보통 영업일 3~5일이다. 고칠 일이 생길 수 있으니 공개 희망일 7일 전에 낸다. 상점 페이지를 먼저 내고 빌드를 낸다.
- 출시 빌드도 검토를 받는다. 기본 브랜치의 빌드를 본다. 상점에 보인 기능이 들어 있어야 하지만 완전히 최종일 필요는 없다.
- 검토를 통과해도 자동으로 출시되지 않는다. "Release App" → 요약 확인 → "Publish Now" → 확인 → "Release Now".
- 공개 예정 페이지 공개와 출시에는 "앱 변경 게시"와 "가격·할인 관리" 두 권한이 필요하다.
- 앱 등록비를 낸 뒤 출시까지 대기 기간이 있다. 언어판마다 21일, 30일로 달라 30일로 잡는다.
- **넥스트 페스트:** 2027년 2월 회차는 취소됐다(원래 2/22~3/1). 6월 회차(6/14~6/21)는 출시 전 게임만 참가할 수 있어 해당이 없다. 넥스트 페스트와 데모는 계획에서 뺐다.

### 8.2 준비 순서 (출시 계획 기준)

| 순서 | 날짜 | 할 일 | 누가 | 산출물 |
|------|------|------|------|-------|
| 1 | 12/3~12/13 | Steamworks 가입, 세금과 은행 정보, 본인 확인 | 운영자 | 계정 |
| 2 | 12/15까지 | Steam Direct 앱 등록비 → App ID. 디자이너를 제한 권한 사용자로 추가 | 운영자 | App ID |
| 3 | 12/22까지 | 제목 상표 검색(KIPRIS, USPTO, J-PlatPat, 스팀 안). 일본어 제목을 따로 둘지 | 출시·사업 매니저, 디자이너 | 확정 제목 |
| 4 | 12/18까지 정함 | SRD 사용 범위 법률 검토를 할지. 쓸 SRD 판(5.2.1 권장) | 디자이너, 운영자 | 7장 문구 |
| 5 | 1/4~1/10 | 짧은 설명, 게임 소개, 태그, 장르, 언어(1~4장) EN/JA 초안 | 출시·사업 매니저 | 상점 글 |
| 6 | 1/10~1/17 | 품삯 굴 최종 그림의 스크린샷 5장 이상, 키 아트·로고·캡슐 전부(게임 모델 렌더, 5장) | 아트 매니저, 디자이너 | 캡슐 세트 |
| 7 | 1/17 | 확장 결정에 맞춰 `[확장]` 줄 정리. 가격 결정 | 디자이너 | 최종 글 |
| 8 | 1/17 | 콘텐츠 설문(폭력: NPC를 죽일 수 있음, 상스러운 굴 이름, 음성 채팅), AI 공개(에셋 목록 6.2절), 시스템 요구 사항 | 출시·사업 매니저, 디자이너 | 설문 |
| 9 | **1/18(월)** | 공개 예정 페이지 검토 제출 | 운영자(디자이너가 준비) | 접수 |
| 10 | 1/19~1/26 | 공개. 반려되면 바로 고쳐 다시 낸다. 2/2까지는 공개되어야 한다 | 운영자 | 공개 상점 페이지 |
| 11 | 1/18~1/22 | 트레일러 v1(6장)을 공개 페이지에 올린다 | 출시·사업 매니저, 디자이너 | 트레일러 |
| 12 | 1/22까지 | 가격 입력 | 운영자 | 가격 |
| 13 | 1/25~1/29 | 디스코드 열기, 크리에이터 첫 메일, 프레스 키트 | 디자이너, 출시·사업 매니저 | 프레스 키트 |
| 14 | 1/29까지 | 한국 지역 판매 제외 설정, 출시일 표시 확인 | 운영자 | 설정 |
| 15 | **2/1(월)** | 출시 빌드 검토 제출 | 운영자(디자이너가 준비) | 접수 |
| 16 | 2/2~2/9 | 크리에이터 키(4개 묶음), Curator Connect | 디자이너 | 키 |
| 17 | 2/10 | 출시 시각, 출시 할인, 출시 공지 확정 | 운영자, 디자이너 | 기록 |
| 18 | **2/16(화)** | 출시. 짧은 설명을 B안으로 바꾼다 | 운영자 | 출시 |

- 공개 뒤 상점 글과 그림을 고칠 때 다시 검토를 받는지는 확인하지 못했다(로드맵 10장). 확장 결정을 1/17로 둔 것도 그래서다.

### 8.3 상점 페이지 체크리스트

**글**
- [ ] 짧은 설명 EN, JA (300자 이내). KR은 한국어 출시 때
- [ ] 게임 소개 EN, JA (BBCode로 변환, 움짤 자리 채움). `[확장]` 표시 줄을 결정대로 정리
- [ ] 일본어 글 검수(일본어 테스터, 디자이너)
- [ ] SRD 출처 문구(게임 소개 맨 아래)
- [ ] "D&D", "Dungeons & Dragons", 다른 게임 이름이 어디에도 없는지 검색
- [ ] 숨겨진 진실(오르마)과 최종 보스 이름(아우렌 왕, 카노푸스 단지)이 어디에도 없는지 검색
- [ ] 옛 규칙과 옛 형태가 남아 있지 않은지 검색: "15%", "30%"(기본만 나갈 때), "레벨 1~15", "13명", "한 명만 들여보낸다", 치유 주문이 고블린에게 가는 장면, "얼리 액세스", "Early Access", "1~4인", "1-4 player"
- [ ] 기본 출시판에 없는 것이 없는지: 시체와 대화(3레벨 주문), 서브클래스 해금, 고용 동료, 게임패드, 송장 창고·악마의 항문 장면(확장이 빠졌을 때)
- [ ] 느낌표 없는지, 미래를 약속하는 문장 없는지

**그림과 영상**
- [ ] 헤더 920×430, 작은 462×174, 메인 1232×706, 세로 748×896 (EN 로고. 일본어 제목을 따로 두면 JA 로고)
- [ ] 라이브러리 캡슐 600×900, 헤더 920×430, 히어로 3840×1240(글자 없음), 로고(투명 PNG)
- [ ] 페이지 배경 1438×810 (선택)
- [ ] 스크린샷 5장 이상, 4장 이상 모든 연령 적합 표시
- [ ] 트레일러 1개 이상 (상점 공개 주)
- [ ] 캡슐에 제목 외 글자 없음

**설정**
- [ ] 태그 20개, 순서(4.2절)
- [ ] 장르: Action, Adventure, RPG, Indie
- [ ] 카테고리: Online Co-op (+ 구현된 것만 Cloud, Achievements). Single-player는 4.3절 결정대로
- [ ] 언어: 영어, 일본어 (인터페이스, 자막)
- [ ] 한국 지역 판매 제외
- [ ] 콘텐츠 설문, AI 공개 항목
- [ ] 시스템 요구 사항 (Windows. 목표 GTX 1060급, 12 문서 2.6절. Steam Deck은 확인하지 않는다)
- [ ] 크레딧과 라이선스 화면(7.3, 7.4절)
- [ ] 가격, 출시 할인(할지), 출시일 2/16

---

## 9. 결정이 필요한 것

| 항목 | 이 문서의 가안 | 상태 (2026-12-02) |
|------|-------------|----------------|
| 출시 형태와 날짜 | 정식 출시, 2027-02-16(화) | 정함 |
| 출시 범위 | 기본 출시판 + 확장 1·2 | 확장 1은 1/10, 확장 2는 1/17에 정한다 |
| 영어 제목 | Dungeon Is Money | 정함(Q49). 상표 검색은 아직 |
| 굴 영어 이름, 특히 악마의 항문 | the Devil's Arsehole | 정함(Q49). 확장 2가 들어갈 때만 상점에 나온다 |
| 일본어 제목과 고유명사 | 0.2절 가안 (ダンジョンは金なり) | 미정. 일본어 테스터와 디자이너가 검수 |
| 오리지널 서브클래스 영어 이름 | Porter, Swindler, Funeral Domain | 가안. 출시판에는 없다 |
| 출시 언어 | 영어, 일본어. 한국 지역은 팔지 않는다 | 정함(로드맵 6장 K1) |
| 가격 | $9.99 (Q46) | 다시 묻는다. 추천: 확장 2가 빠지면 $7.99. 1/17에 정한다 |
| 출시 할인 | $7.99면 하지 않음, $9.99면 10% 7일 (추천) | 미정. 2/10까지 |
| Single-player 카테고리 | 체크하지 않음 (추천, 4.3절) | 미정 |
| 출처로 밝힐 SRD 판 | 5.2.1 (5.1에서만 가져온 것이 있으면 5.1도) | 미정 |
| 변경 표시 한 줄 | 법률 검토에서 결정 | 미정. 법률 검토를 할지부터 정한다 |
| Horror 태그 | PT-B 뒤 유지 또는 Time Management로 교체 | 미정 |
| AI 공개 문구 | 에셋 목록 6.2절 초안 | 상점 제출 때 설문 문구로 확인 |
| 넥스트 페스트, 데모 | — | 하지 않는다(2월 회차 취소, 6월 회차는 출시 뒤) |

## 10. 확인한 출처 (2026-12-01)

- 스팀 상점 페이지(태그, 장르, 카테고리): Lethal Company(1966720), R.E.P.O.(3241660), PEAK(3527290), Content Warning(2881650), Dark and Darker(2016590)
- 스팀 태그 목록: https://store.steampowered.com/tag/browse/
- Steamworks 문서: 상점 그래픽 자산 `partner.steamgames.com/doc/store/assets/standard`, 라이브러리 자산 `.../doc/store/assets/libraryassets`, 태그 `.../doc/store/tags`, 얼리 액세스 `.../doc/store/earlyaccess`, 넥스트 페스트 `.../doc/marketing/upcoming_events/nextfest`, 2027년 2월 `.../nextfest/feb_2027`, 2027년 6월 `.../nextfest/june_2027`
- SRD: https://www.dndbeyond.com/srd, SRD 5.2.1 PDF와 SRD 5.1 (Creative Commons) PDF의 Legal Information 쪽
- Pretendard 라이선스: https://github.com/orioncactus/pretendard (LICENSE)
