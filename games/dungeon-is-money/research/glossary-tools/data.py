# key|ko|en|ja|memo   ("?" at the end of a JA cell = not sure of the established JA term)
S = []
def sec(h2, h3, block):
    S.append((h2, h3, [l.split("|") for l in block.strip().splitlines() if l.strip()]))

H1 = "1. 세계·장소"
sec(H1, "1.1 제목과 지역", """
title|던전은 돈이다|Dungeon Is Money|ダンジョンは金なり|EN은 작업 제목, 상표 검색 전(questionnaire Q49). JA는 속담 「時は金なり」 패러디라 제목 뜻이 그대로 산다. 대안 ダンジョンはカネだ. JA 제목도 상표 검색 필요
rules.5e_compatible|5E 호환|5E compatible|5E互換|규칙 출처는 이 말과 SRD 출처 문구로만 밝힌다. "D&D", "Dungeons & Dragons"는 어느 언어에도 쓰지 않는다
realm.loben|로벤 왕국|the Kingdom of Loben|ローベン王国|원어 철자가 문서에 없다. 01 이름 규칙(독일어풍)으로 Loben 가안
realm.grenmark|그렌마르크 변경령|the Grenmark Marches|グレンマルク辺境領|변경령 = march. 짧게 쓸 땐 Grenmark
place.capital|왕도|the Royal Capital|王都|
place.bramholt|브람홀트|Bramholt|ブラムホルト|스팀 초안 0.2와 같다
place.mt_harg|하르그 산|Mount Harg|ハルグ山|
place.harg_mine|하르그 갱|the Harg Mine|ハルグ坑|스팀 초안 0.2. JA 坑은 짧고 음침하다. 더 쉬운 대안 ハルグ鉱山
place.tilted_scale|여관 "기울어진 저울"|The Tilted Scale|宿屋「傾いた天秤亭」|간판 이름은 뜻을 옮긴다(01 10장). JA 〜亭은 여관·주점 이름 관례. HUD 등 짧은 곳은 天秤亭
place.gate|관문|the Gate|関門|남작의 석조 관문. 화면 제목으로도 쓴다
place.temple|베스 신전|the Temple of Vess|ヴェス神殿|세력 이름과 같은 키를 쓴다
place.market|시장 거리|Market Street|市場通り|MVP에 없음
place.quarantine|격리소|the Quarantine|隔離所|얀의 형 이야기(09 5.3절)
place.buying_office|은저울 조합 매입소|the Silver Scale Weighhouse|銀天秤組合の買取所|EN "buyback"은 '되사기' 뜻이라 피했다. Weighhouse(계량소, 네덜란드 Waag)가 저울 조합과 맞는다. 버튼·안내에서는 Buying Office도 된다. JA 買取所는 일본에서 흔한 말
realm.auren|아우렌 왕국|the Kingdom of Auren|アウレン王国|형용사도 Auren(Auren coin)
""")
sec(H1, "1.2 갱과 굴", """
tunnel.generic|굴|shaft|坑|스팀 초안이 shaft. JA는 번호 굴을 〜番坑, 광부 별명을 〜穴처럼 거칠게 구분
tunnel.numbered|{n}번 굴|Shaft No. {n}|{n}番坑|칙령과 공식 문서에서만 쓴다(01 10장)
tunnel.wage_pit|품삯 굴|the Wage Pit|日銭穴|1티어. 품삯 = 하루 품값 = 日銭. 덜 거친 대안 日銭坑
tunnel.corpse_cellar|송장 창고|the Corpse Cellar|死骸蔵|2티어. 송장(시체의 낮춤말)의 거친 맛을 死骸로. 대안 死体置き場
tunnel.devils_arsehole|악마의 항문|the Devil's Arsehole|悪魔のケツ穴|3티어. 상스러움 유지(Q49 A 결정). JA 肛門은 의학 용어라 덜 상스럽다. 순화안: EN the Devil's Backside, JA 悪魔の尻. 스팀 콘텐츠 설문에 적는다
tunnel.playpen|유치원생들의 놀이터|the Playpen|ガキの遊び場|업데이트 굴. 얕보는 별명. 순화안 EN the Kindergarten, JA 幼稚園の砂場
tunnel.ankle_collector|발목 수집가|the Ankle Collector|足首集め|업데이트 굴
tunnel.damp_armpit|축축한 겨드랑이|the Damp Armpit|湿った脇の下|업데이트 굴. 더 거칠게: the Sweaty Armpit, 蒸れ脇
tunnel.fart_cave|방귀 동굴|the Fart Cave|屁の洞窟|업데이트 굴. 순화안 the Stink Cave, 臭い洞窟
tier|{n}티어|Tier {n}|ティア{n}|
floor|{n}층|Floor {n}|第{n}層|Level은 캐릭터 레벨과 겹쳐 쓰지 않는다. HUD는 {n}層
terminus|종착점|the Terminus|最奥部|굴 맨 끝의 보스·보물 방. EN 대안 the Bottom
terminus.goblin_boss|고블린 두목 방|the Goblin Boss's Den|ゴブリン・ボスの部屋|품삯 굴 종착점
terminus.royal_ossuary|왕실 납골당|the Royal Ossuary|王家の納骨堂|송장 창고 종착점
terminus.auren_tomb|아우렌 왕의 무덤|the Tomb of the Auren King|アウレン王の墓所|악마의 항문 종착점, 최종 보스
terminus.vein_end|무너진 광맥 끝|the Collapsed Vein|崩れた鉱脈の果て|놀이터 종착점(업데이트)
terminus.kobold_market|코볼드 시장|the Kobold Market|コボルド市場|발목 수집가 종착점(업데이트)
terminus.flooded_store|침수 창고|the Flooded Storehouse|水没した倉庫|축축한 겨드랑이 종착점(업데이트)
terminus.shrieker_garden|비명버섯 정원|the Shrieker Garden|シュリーカーの庭|방귀 동굴 종착점(업데이트)
""")
sec(H1, "1.3 던전의 방과 오브젝트", """
room.corridor|통로|Corridor|通路|
room.small|작은 방|Small Room|小部屋|
room.large|큰 방|Large Room|大部屋|
room.storeroom|창고|Storeroom|倉庫|
room.dead_end|막다른 방|Dead End|行き止まり|
room.trap_corridor|함정 복도|Trap Corridor|罠の回廊|
room.stair|계단 방|Stairwell|階段部屋|
room.cache|숨은 보관함|Hidden Cache|隠し物入れ|
room.auren_workshop|아우렌 작업장|Auren Workshop|アウレンの作業場|품삯 굴 특수 방
room.ossuary_gallery|납골 회랑|Ossuary Gallery|納骨回廊|송장 창고 특수 방
room.breathing|숨 쉬는 방|the Breathing Room|息づく部屋|악마의 항문 특수 방. EN 관용구 breathing room(여유)과 겹쳐 웃기지만 톤 규칙(글은 진지, 웃음은 우연)에 맞아 둔다
room.miners_rest|광부 휴게소|Miners' Rest|坑夫の休憩所|런 첫 원정의 고정 방 1
room.kobold_stall|코볼드 좌판|Kobold Stall|コボルドの露店|런 첫 원정의 고정 방 2
room.collapsed_rest|무너진 광부 휴게실|Collapsed Miners' Rest|崩れた坑夫の休憩所|놀이터 특수 방
room.kobold_nest|코볼드 둥지|Kobold Nest|コボルドの巣|
room.flooded_cellar|침수 저장고|Flooded Cellar|水没した貯蔵庫|
room.mushroom_grove|버섯 숲|Mushroom Grove|キノコの森|
obj.door|문|Door|扉|
obj.chest|상자|Chest|箱|미믹일 수 있다
obj.barrel|통|Barrel|樽|
obj.coffin|관|Coffin|棺|
obj.weak_pillar|약한 기둥|Weak Pillar|脆い柱|
obj.rotten_bridge|썩은 나무 다리|Rotten Bridge|朽ちた木橋|
obj.wall_lamp|벽 기름 램프|Wall Oil Lamp|壁の油ランプ|
obj.water_barrel|물통|Water Barrel|水樽|
obj.lever|레버|Lever|レバー|
obj.rope_anchor|밧줄 걸이|Rope Anchor|ロープ掛け|
obj.wall_fixture|벽 고정물|Wall Fixture|壁の金具|횃불걸이, 경첩 등. 떼어서 판다
obj.shelf|선반|Shelf|棚|
obj.corpse|시체|Corpse|死体|
obj.chalk_mark|분필 표시|Chalk Mark|チョークの印|
obj.thieves_mark|도둑 표식|Thieves' Mark|盗賊の目印|도둑 은어로만 읽힌다
obj.decree_board|칙령 게시판|Decree Board|布告板|관문 화면
obj.depart_bell|출발 종|Departure Bell|出発の鐘|여관 정문. 누구든 치면 10초 뒤 관문으로
""")
sec(H1, "1.4 함정", """
trap.pressure_plate|압력판|Pressure Plate|感圧板|발동 방식
trap.tripwire|줄|Tripwire|仕掛け糸|발동 방식
trap.trig_open|열기|On Open|開けると作動|발동 방식
trap.trig_lift|들기|On Lift|持ち上げると作動|발동 방식
trap.trig_enter|들어가기|On Entry|入ると作動|발동 방식
trap.needle_plate|독침 압력판|Poison Needle Plate|毒針の感圧板|
trap.covered_pit|덮인 구덩이|Covered Pit|落とし穴|
trap.falling_net|떨어지는 그물|Falling Net|落ちてくる網|
trap.alarm_bells|경보 방울줄|Bell Line|鳴子|JA 鳴子 = 줄에 매단 딸랑이 경보, 딱 맞는 옛말
trap.blade_pendulum|칼날 진자|Swinging Blade|振り子の刃|
trap.arrow_wall|화살 벽|Arrow Wall|矢の壁|
trap.flame_jet|불꽃 분사구|Flame Jet|火炎の噴出口|
trap.oil_floor|기름 바닥|Oil Slick|油の床|
trap.rolling_boulder|굴러오는 바위|Rolling Boulder|転がる大岩|
trap.collapsing_ceiling|무너지는 천장|Collapsing Ceiling|崩れる天井|
trap.portcullis|내리닫이 쇠창살|Portcullis|落とし格子|
trap.rotating_wall|회전 벽|Rotating Wall|回転壁|맛을 내려면 どんでん返し
trap.false_treasure|거짓 보물|False Treasure|偽の財宝|
trap.gas_room|가스 방|Gas Room|ガス部屋|
trap.flooding_room|물 차는 방|Flooding Room|水攻めの部屋|
trap.parts|함정 부품|Trap Parts|罠の部品|물건으로도 나온다(7장)
""")

H2 = "2. 인물·세력"
sec(H2, "2.1 세력", """
faction.pendel|펜델 남작가|House Pendel|ペンデル男爵家|
faction.silver_scale|은저울 조합|the Silver Scale Guild|銀天秤組合|대안 銀秤ギルド
faction.miners_guild|광부 조합|the Miners' Guild|鉱夫組合|하르그 갱 광부 조합(the Harg Miners' Guild, ハルグ鉱夫組合). 골드러시 전부터 있던 광부 형제회. 짐꾼을 보내고 조합 패와 그 장부를 쥔다(01 6장, 2026-12-05). 상인 조합인 은저울 조합과 다르다. 대안 坑夫組合
faction.guard|경비대|the Baron's Guard|衛兵隊|
faction.prospectors|탐광꾼과 모험가|prospectors and adventurers|山師と冒険者|JA 山師는 탐광꾼이자 사기꾼이라는 뜻도 있어 세계관과 맞는다
faction.red_hammers|붉은 망치단|the Red Hammers|赤槌団|경쟁 파티. 대안 赤いハンマー団
faction.harz|하르츠 가문|House Harz|ハルツ家|
faction.auren_royal|아우렌 왕실|the Auren royal house|アウレン王家|
faction.undertakers|장의사 사제단|the Undertaker Priests|葬儀司祭団|장례 영역 설정(02 12.8절)
""")
sec(H2, "2.2 이름 있는 인물", """
npc.oswin|오스윈 펜델 남작|Baron Oswin Pendel|オズウィン・ペンデル男爵|스팀 초안 0.2. 칙령 서명은 "— 오스윈 펜델"
npc.greta|그레타|Greta|グレータ|여관주인. JA 직함은 女将(おかみ)가 자연스럽다
npc.otto|오토 베르크|Otto Berg|オットー・ベルク|은저울 조합 서기, 의뢰인
npc.leon|레온 폰 하르츠|Leon von Harz|レオン・フォン・ハルツ|귀족 가문 대리인. von은 소문자
npc.jan|얀|Jan|ヤン|취객. 형 피트와 네덜란드식 이름 짝
npc.piet|피트|Piet|ピート|얀의 형. 칼집의 이름도 Piet. 영어식 Pete 아님
npc.hagen|하겐|Hagen|ハーゲン|대장장이
npc.lilian|릴리안|Lilian|リリアン|약재상
npc.edmund|에드문트 클라이스|Edmund Kleis|エドムント・クライス|골동품상. 독일식 발음 エドムント
npc.ulf|울프|Ulf|ウルフ|붉은 망치단 리더. Wolf 아님. JA ウルフ는 늑대로도 읽혀 성격과 어울린다
npc.sera|세라|Sera|セラ|붉은 망치단
npc.dominik|도미닉|Dominik|ドミニク|붉은 망치단
npc.karl|카를|Karl|カール|경비(원칙주의)
npc.lutz|루츠|Lutz|ルッツ|경비(뇌물 좋아함)
npc.agnes|아그네스|Agnes|アグネス|베스 신전 사제
npc.weighmaster|조합 저울잡이|the Weighmaster|秤番|이름 없는 매입소 주인
""")
sec(H2, "2.3 역할과 직함", """
role.innkeeper|여관주인|Innkeeper|宿の主人|그레타 개인에게는 女将
role.blacksmith|대장장이|Blacksmith|鍛冶屋|
role.apothecary|약재상|Apothecary|薬種商|짧게 薬屋
role.antiquarian|골동품상|Antiquarian|骨董商|
role.clerk|서기|Clerk|書記|
role.quest_giver|의뢰인|Quest Giver|依頼人|스팀 초안이 quest giver
role.guard|경비|Guard|衛兵|
role.tax_collector|세리|Tax Collector|徴税吏|
role.priest|사제|Priest|司祭|
role.drunk|취객|Drunk|酔っ払い|
role.patron|손님|Patron|客|
role.commoner|일반인|Commoner|一般人|NPC 템플릿
role.hireling|고용 동료|Hireling|雇われ人|
role.porter|짐꾼|Porter|荷運び|고용 동료
role.acolyte|견습 클레릭|Acolyte|見習いクレリック|고용 동료
role.rival_party|경쟁 파티|Rival Party|ライバルパーティー|
""")

H3 = "3. 클래스·서브클래스·카드"
sec(H3, "3.1 클래스와 서브클래스", """
class.fighter|파이터|Fighter|ファイター|
class.rogue|로그|Rogue|ローグ|
class.cleric|클레릭|Cleric|クレリック|
sub.champion|챔피언|Champion|チャンピオン|SRD. 처음부터 열림
sub.hauler|짐꾼 투사|Hauler|荷担ぎ闘士|오리지널. 해금
sub.thief|도둑|Thief|シーフ?|SRD. 일반명사 盗賊과 겹치지 않게 가타카나
sub.swindler|협잡꾼|Swindler|ペテン師|오리지널. 기술 ペテン(기만)과 어울린다
sub.life|생명 영역|Life Domain|生命の領域|SRD
sub.burial|장례 영역|Burial Domain|葬送の領域|오리지널. EN Grave Domain은 SRD 밖 공식 서브클래스라 피했다
""")
sec(H3, "3.2 파이터 특성", """
feat.fighting_style|전투 방식|Fighting Style|戦闘スタイル|
feat.style_defense|방어|Defense|防御|전투 방식
feat.style_gwf|대형 무기 전투|Great Weapon Fighting|大型武器戦闘?|전투 방식
feat.style_twf|쌍수 전투|Two-Weapon Fighting|二刀流戦闘?|전투 방식
feat.second_wind|재기|Second Wind|復調?|
feat.action_surge|행동 쇄도|Action Surge|アクション・サージ|
feat.tactical_mind|전술적 사고|Tactical Mind|戦術的思考?|5.2 신규 용어
feat.extra_attack|추가 공격|Extra Attack|追加攻撃|
feat.tactical_shift|전술적 이동|Tactical Shift|戦術的移動?|5.2 신규 용어
feat.indomitable|불굴|Indomitable|不屈|화면 버튼 이름도 같다
feat.tactical_master|전술의 달인|Tactical Master|戦術の達人?|5.2 신규 용어
feat.asi|능력치 상승|Ability Score Improvement|能力値上昇|
""")
sec(H3, "3.3 로그 특성", """
feat.expertise|특기|Expertise|習熟強化?|주의: KO 특기 = Expertise, JA 特技 = Feat. 일본어판에 特技를 쓰면 안 된다
feat.sneak_attack|은밀 공격|Sneak Attack|急所攻撃|
feat.thieves_cant|도둑 은어|Thieves' Cant|盗賊の符丁|
feat.cunning_action|교활한 행동|Cunning Action|巧妙な行動?|
feat.ca_dash|질주|Dash|早足|교활한 행동 선택지
feat.ca_disengage|이탈|Disengage|離脱|교활한 행동 선택지
feat.ca_hide|숨기|Hide|隠れ身|교활한 행동 선택지. KO 숨(Breath)과 혼동 주의
feat.steady_aim|정조준|Steady Aim|狙い澄まし?|
feat.cunning_strike|교활한 일격|Cunning Strike|巧妙な一撃?|5.2 신규 용어
feat.cs_poison|독|Poison|毒|교활한 일격 효과
feat.cs_trip|넘어뜨리기|Trip|足払い?|교활한 일격 효과. 무기 기술 넘어뜨리기(Topple)와 EN·JA가 다르다
feat.cs_withdraw|빠지기|Withdraw|退避?|교활한 일격 효과
feat.cs_stealth_attack|은밀함 유지|Stealth Attack|隠密攻撃?|교활한 일격 효과(도둑 카드)
feat.uncanny_dodge|불가사의한 회피|Uncanny Dodge|直感回避|
feat.evasion|회피|Evasion|身かわし|
feat.reliable_talent|믿음직한 재능|Reliable Talent|頼れる才能?|
feat.improved_cs|향상된 교활한 일격|Improved Cunning Strike|巧妙な一撃強化?|
""")
sec(H3, "3.4 클레릭 특성", """
feat.spellcasting|주문 시전|Spellcasting|呪文発動|
feat.divine_order|신성한 직무|Divine Order|神聖なる務め?|5.2 신규 용어
feat.order_protector|수호자|Protector|守護者?|신성한 직무. KO 수호자는 갑옷 수호자, 신앙의 수호자, 영혼 수호자와 겹친다
feat.order_thaumaturge|이적가|Thaumaturge|奇跡術師?|신성한 직무
feat.channel_divinity|신성 변환|Channel Divinity|チャネル・ディヴィニティ?|
feat.divine_spark|신성한 불꽃|Divine Spark|神聖なる火花?|5.2 신규 용어
feat.turn_undead|언데드 퇴치|Turn Undead|アンデッド退散|
feat.sear_undead|언데드 그을리기|Sear Undead|アンデッド焼却?|5.2 신규 용어
feat.blessed_strikes|축복받은 일격|Blessed Strikes|祝福されし一撃?|
feat.divine_strike|신성한 일격|Divine Strike|神聖なる一撃?|축복받은 일격 선택지
feat.potent_spellcasting|강력한 주문|Potent Spellcasting|強力な呪文発動?|축복받은 일격 선택지
feat.divine_intervention|신성한 개입|Divine Intervention|神の介入?|
""")
sec(H3, "3.5 서브클래스 핵심 특성과 카드", """
core.improved_critical|향상된 치명타|Improved Critical|クリティカル強化?|챔피언 핵심
card.remarkable_athlete|뛰어난 운동선수|Remarkable Athlete|卓越した運動能力?|챔피언
card.additional_style|추가 전투 방식|Additional Fighting Style|追加の戦闘スタイル?|챔피언
card.defy_death|죽음 거부|Defy Death|死の拒絶?|챔피언. SRD 5.2 생존자(Survivor)의 앞부분
card.heroic_warrior|영웅 전사|Heroic Warrior|英雄の戦士?|챔피언
card.superior_critical|우월한 치명타|Superior Critical|上級クリティカル?|챔피언
card.heroic_rally|영웅의 재기|Heroic Rally|英雄の奮起?|챔피언. SRD 5.2 생존자의 뒷부분
core.heavy_hands|무거운 손|Heavy Hands|剛腕|짐꾼 투사 핵심(오리지널)
card.throwing_arm|던지기 명수|Throwing Arm|投擲の名手|짐꾼 투사
card.shield_rush|방패 돌진|Shield Rush|盾の突進|짐꾼 투사
card.shoulder_carry|동료 들쳐 메기|Shoulder Carry|仲間担ぎ|짐꾼 투사
card.strong_back|등짐 근육|Strong Back|背負い筋|짐꾼 투사
card.doorkeeper|문지기|Doorkeeper|門番|짐꾼 투사
card.brace|버팀목|Brace|つっかえ棒|짐꾼 투사
core.fast_hands|빠른 손|Fast Hands|早業?|도둑 핵심(SRD)
card.second_story|담타기|Second-Story Work|屋根伝い?|도둑(SRD 5.2 이름)
card.nimble_fingers|날랜 손가락|Nimble Fingers|器用な指|도둑(오리지널)
card.purse_reader|주머니 감별|Purse Reader|懐の目利き|도둑(오리지널)
card.supreme_sneak|최고의 은밀함|Supreme Sneak|至高の隠密?|도둑(SRD)
card.use_magic_device|마법 도구 사용|Use Magic Device|魔法の道具使用?|도둑(SRD)
card.thiefs_reflexes|도둑의 반사신경|Thief's Reflexes|盗賊の反射神経?|도둑(SRD)
core.change_of_tune|말 바꾸기|Change of Tune|言い直し|협잡꾼 핵심(오리지널)
card.sleight_of_die|주사위 손장난|Sleight of Die|イカサマ賽|협잡꾼. EN은 Sleight of Hand 말장난
card.haggler|흥정꾼|Haggler|値切り上手|협잡꾼
card.flattery|아첨|Flattery|おべっか|협잡꾼. 대화 선택지 [아첨]도 같은 말
card.forged_appraisal|가짜 감정서|Forged Appraisal|偽の鑑定書|협잡꾼
card.false_identity|위장 신분|False Identity|偽りの身分|협잡꾼
card.backstab|뒤통수|Backstab|寝首掻き|협잡꾼. EN Backstab은 '배신'과 '뒤에서 찌르기' 두 뜻이라 KO 뒤통수와 같다
core.disciple_of_life|생명의 사도|Disciple of Life|生命の使徒?|생명 영역 핵심(SRD)
core.domain_spells|영역 주문|Domain Spells|領域呪文?|
card.preserve_life|생명 보존|Preserve Life|生命保存?|생명 영역(SRD)
card.swift_touch|재빠른 손길|Swift Touch|素早い手当て|생명 영역(오리지널)
card.rousing_touch|일으키는 숨|Rousing Touch|起こしの手|생명 영역(오리지널). EN·JA에서 Breath/息를 피했다. 이 세계에서 숨은 사람을 삼키는 것이다
card.blessed_healer|축복받은 치유사|Blessed Healer|祝福されし癒し手?|생명 영역(SRD)
card.warding_prayer|수호의 기도|Warding Prayer|守りの祈り|생명 영역(오리지널)
card.supreme_healing|최상의 치유|Supreme Healing|至高の癒し?|생명 영역(SRD)
core.guide_of_dead|망자의 길잡이|Guide of the Dead|死者の導き手|장례 영역 핵심(오리지널)
card.corpse_bearer|시신 수습|Corpse Bearer|遺体運び|장례 영역
card.last_rites|임종 기도|Last Rites|臨終の祈り|장례 영역
card.bereavement_discount|장례 할인|Bereavement Discount|葬儀割引|장례 영역. 건조하게 웃긴 이름이라 그대로
card.undead_envoy|언데드 중재자|Undead Envoy|不死者の仲裁人|장례 영역
card.mourning_black|검은 상복|Mourning Black|黒い喪服|장례 영역
card.last_words|마지막 말|Last Words|末期の言葉|장례 영역. JA 末期(まつご)の言葉는 딱 맞는 관용구
""")

H4 = "4. 규칙 용어"
sec(H4, "4.1 능력치와 기술", """
ability.str|근력 (STR)|Strength (STR)|筋力|UI 약어 STR 등은 세 언어 공통으로 써도 된다
ability.dex|민첩 (DEX)|Dexterity (DEX)|敏捷力|
ability.con|건강 (CON)|Constitution (CON)|耐久力|
ability.int|지능 (INT)|Intelligence (INT)|知力|
ability.wis|지혜 (WIS)|Wisdom (WIS)|判断力|
ability.cha|매력 (CHA)|Charisma (CHA)|魅力|
ability.score|능력치|Ability Score|能力値|
ability.mod|보정치|Modifier|修正値|
prof|숙련|Proficiency|習熟|02 1장 용어 규칙
prof.bonus|숙련 보너스|Proficiency Bonus|習熟ボーナス|
mastery|무기 기술|Weapon Mastery|武器マスタリー?|5.2 신규 용어. 예전 문서의 "무기 숙련"
feat.feat|재주|Feat|特技|MVP에서는 쓰지 않는다. JA 特技 = Feat라 KO 특기(Expertise)와 반대로 겹친다
skill.athletics|운동|Athletics|運動|
skill.acrobatics|곡예|Acrobatics|軽業|
skill.sleight|손재주|Sleight of Hand|手先の早業|
skill.stealth|은신|Stealth|隠密|
skill.appraisal|감정|Appraisal|鑑定|이 게임 전용 기술(SRD 역사+조사 대신). KO 감정(感情)과 동음
skill.religion|종교|Religion|宗教|
skill.perception|지각|Perception|知覚|
skill.insight|통찰|Insight|看破|
skill.medicine|의학|Medicine|医術|
skill.persuasion|설득|Persuasion|説得|
skill.deception|기만|Deception|ペテン|
skill.intimidation|위협|Intimidation|威圧|
tool.thieves|도둑 도구|Thieves' Tools|盗賊道具|
tool.healers_kit|치료사 도구|Healer's Kit|治療用キット?|
""")
sec(H4, "4.2 판정과 주사위", """
check|판정|Check|判定|
check.ability|능력 판정|Ability Check|能力値判定|
check.contest|대결 판정|Contest|対抗判定|
dc|DC|DC|難易度|UI에서 DC는 숨긴다
dc.easy|쉬움|Easy|易しい|DC 10. 가격 표시 보통/쌈과 다른 키
dc.medium|보통|Medium|普通|DC 15. KO 보통이 가격·소음에도 쓰여 키를 나눴다
dc.hard|어려움|Hard|難しい|DC 20
dc.very_hard|매우 어려움|Very Hard|非常に難しい|DC 25
adv|이점|Advantage|有利|
disadv|불리|Disadvantage|不利|
nat1|자연 1|Natural 1|出目1|JP TRPG 관례로 ファンブル이라고도 한다. 대화체 알림은 出目1이 덜 낯설다
nat20|자연 20|Natural 20|出目20|대안 クリティカル(치명타와 겹쳐 비권장)
nat1.mishap|자연 1 사고|Natural 1 Mishap|出目1の事故|03 8장
nat20.luck|자연 20 행운|Natural 20 Windfall|出目20の幸運|03 9장
die.d20|d20|d20|d20|주사위 표기는 세 언어 공통
die.pip|주사위 눈|pips|出目|KO 눈과 JA 目는 '눈'과 '주사위 눈' 두 뜻이 같다(베스의 눈 참고)
die.result_plate|결과 판|result plate|結果プレート|주사위가 멈추면 그 위에 뜨는 작은 판. 눈과 성공·실패(자연 20, 자연 1). 2026-12-02 결정으로 눈 읽기 대신
die.result_ok|성공 ✓|Success ✓|成功 ✓|결과 판과 대화창 결과 줄
die.result_fail|실패 ✗|Fail ✗|失敗 ✗|결과 판과 대화창 결과 줄
vess_mercy|베스의 자비|Vess's Mercy|ヴェスの慈悲|3번 연속 실패 뒤 다음 판정 이점, 금빛 주사위
inspiration|영감|Inspiration|インスピレーション|파티 공용, 최대 4. HUD가 좁으면 JA 閃き(비공식)
help|돕기|Help|援護|
passive|수동 값|Passive Score|受動値?|
passive.perception|수동 지각|Passive Perception|受動知覚?|
passive.appraisal|수동 감정|Passive Appraisal|受動鑑定|게임 전용
passive.save|수동 내성|Passive Save|受動セーヴ|게임 전용
save|내성|Saving Throw|セーヴィング・スロー|UI 짧게 セーヴ
save.death|사망 내성|Death Saving Throw|死亡セーヴィング・スロー|UI 짧게 Death Save / 死亡セーヴ
cast_die|시전 주사위|Casting Die|詠唱ダイス|슬롯 주문 시전 때 보이는 d20 하나
backfire|역류|Backfire|跳ね返り|시전 주사위 자연 1. JA 逆流는 '역류성 식도염'이 떠올라 피했다
amplify|증폭|Amplified|増幅|시전 주사위 자연 20
search|살피기|Search|調べる|적극 수색(X). 시체 뒤지기(Loot)와 구분
doubt|의심하기|Doubt|疑う|대화 선택지 [의심하기], 통찰 판정
retry|다시 시도|Retry|再挑戦|사회 판정은 다시 굴리지 않고 새로 시도(DC +3)
reroll|다시 굴리기|Reroll|振り直し|도구 판정의 영감
""")
sec(H4, "4.3 전투", """
action|행동|Action|アクション|
bonus_action|보너스 행동|Bonus Action|ボーナス・アクション|
reaction|반응|Reaction|リアクション|
concentration|집중|Concentration|精神集中|
attack.heavy|강공격|Heavy Attack|強攻撃|누르고 있다 떼는 공격
attack.offhand|보조손 공격|Off-Hand Attack|オフハンド攻撃|
block|막기|Block|ガード|
crit|치명타|Critical Hit|クリティカル・ヒット|숫자 표시는 짧게 クリティカル
deflect|튕김|Deflected|弾かれた|갑옷에 튕긴 공격. 회색 글자
ac|AC|AC|AC|Armor Class / アーマー・クラス
hp|HP|HP|HP|Hit Points / ヒット・ポイント
hp.temp|임시 HP|Temporary HP|一時的HP|
hit_die|히트 다이스|Hit Die|ヒット・ダイス|
friendly_fire|아군 피해|Friendly Fire|味方への被害|로비 설정. JA는 フレンドリーファイア도 통한다
teamkill|아군 오사|Teamkill|味方殺し|기록 화면
cr|도전 등급|Challenge Rating (CR)|脅威度|
dmg.slashing|베기|Slashing|斬撃|
dmg.piercing|찌르기|Piercing|刺突|
dmg.bludgeoning|타격|Bludgeoning|殴打|
dmg.radiant|광휘|Radiant|光輝|
dmg.necrotic|사령|Necrotic|死霊|
dmg.force|역장|Force|力場|
dmg.fire|화염|Fire|火|
dmg.cold|냉기|Cold|冷気|
dmg.lightning|번개|Lightning|電撃|
dmg.thunder|천둥|Thunder|雷鳴|
dmg.acid|산|Acid|酸|
dmg.poison|독|Poison|毒|
dmg.psychic|정신|Psychic|精神|
resistance|저항|Resistance|抵抗|KO 저항(경비에게 저항)과 같은 글자, 키를 나눴다
immunity|면역|Immunity|完全耐性|
vulnerability|취약|Vulnerability|脆弱性|
""")
sec(H4, "4.4 무기, 갑옷, 무기 기술", """
weapon.simple|단순 무기|Simple Weapons|単純武器|
weapon.martial|군용 무기|Martial Weapons|軍用武器|
armor.light|가벼운 갑옷|Light Armor|軽装鎧|
armor.medium|중간 갑옷|Medium Armor|中装鎧|
armor.heavy|무거운 갑옷|Heavy Armor|重装鎧|
weapon.dagger|단검|Dagger|ダガー|
weapon.shortsword|숏소드|Shortsword|ショートソード|
weapon.scimitar|시미터|Scimitar|シミター|
weapon.rapier|레이피어|Rapier|レイピア|
weapon.longsword|롱소드|Longsword|ロングソード|
weapon.mace|메이스|Mace|メイス|
weapon.warhammer|워해머|Warhammer|ウォーハンマー|
weapon.handaxe|한손도끼|Handaxe|ハンドアックス|
weapon.battleaxe|전투도끼|Battleaxe|バトルアックス|
weapon.greatsword|그레이트소드|Greatsword|グレートソード|
weapon.spear|창|Spear|スピア|
weapon.club|곤봉|Club|クラブ|
weapon.quarterstaff|쿼터스태프|Quarterstaff|クォータースタッフ|
weapon.javelin|투창|Javelin|ジャヴェリン|
weapon.shortbow|숏보우|Shortbow|ショートボウ|
weapon.light_crossbow|경석궁|Light Crossbow|ライト・クロスボウ|
weapon.net|그물|Net|ネット|
weapon.unarmed|맨손|Unarmed|素手|
ammo.arrows|화살 20개|Arrows (20)|矢（20本）|
ammo.bolts|석궁 볼트 20개|Crossbow Bolts (20)|クロスボウ・ボルト（20本）|
armor.leather|가죽 갑옷|Leather Armor|レザー・アーマー|
armor.chain_shirt|체인 셔츠|Chain Shirt|チェイン・シャツ|
armor.chain_mail|체인 메일|Chain Mail|チェイン・メイル|
armor.shield|방패|Shield|シールド|
prop.finesse|기교|Finesse|妙技|무기 성질
prop.light|가벼움|Light|軽武器?|무기 성질. 빛(Light 주문)과 EN이 같다
prop.heavy|무거움|Heavy|重武器?|무기 성질
prop.two_handed|양손|Two-Handed|両手用|
prop.versatile|양손 가능|Versatile|汎用|
prop.thrown|투척|Thrown|投擲|
prop.ammunition|탄약|Ammunition|矢弾|
prop.loading|장전|Loading|装填|
mastery.cleave|쪼개기|Cleave|薙ぎ払い?|무기 기술. JA는 5.2 일본어판 용어 확인 필요(이 표의 무기 기술 모두)
mastery.graze|스치기|Graze|かすり傷?|
mastery.nick|연타|Nick|連撃?|
mastery.push|밀치기|Push|押しのけ?|
mastery.sap|약화|Sap|弱体化?|
mastery.slow|둔화|Slow|減速?|상태 둔화(Slowed)와 같은 말
mastery.topple|넘어뜨리기|Topple|転倒?|교활한 일격 넘어뜨리기(Trip)와 EN·JA를 나눈다
mastery.vex|괴롭힘|Vex|翻弄?|
""")
sec(H4, "4.5 상태", """
cond.prone|넘어짐|Prone|伏せ状態|아이콘 짧게 JA 転倒
cond.grappled|붙잡힘|Grappled|組みつかれ状態|그물, 촉수에도 쓴다
cond.poisoned|중독|Poisoned|毒状態|
cond.frightened|겁먹음|Frightened|恐怖状態|
cond.paralyzed|마비|Paralyzed|麻痺状態|
cond.incapacitated|무력화|Incapacitated|行動不能状態|KO 무력화는 XP의 '무력화(Subdued)'와 같은 글자, 키를 나눴다
cond.blinded|실명|Blinded|盲目状態|
cond.deafened|귀먹음|Deafened|聴覚喪失状態|
cond.stunned|기절|Stunned|朦朧状態|고스트 빙의(혼자일 때)
cond.slowed|둔화|Slowed|減速|
cond.invisible|투명|Invisible|不可視状態|
cond.possessed|빙의|Possessed|憑依|
cond.downed|쓰러짐|Downed|ダウン|HP 0. 5e 気絶状態(Unconscious) 대신 게임 말
cond.stable|안정|Stable|安定|
cond.dead|사망|Dead|死亡|
cond.bleedout|출혈 시간|Bleed-out|失血まで|쓰러진 뒤 30초
cond.maxhp_down|최대 HP 감소|Max HP Reduced|最大HP減少|
cond.ability_drain|능력치 감소|Ability Drained|能力値減少|
cond.burning|불붙음|Burning|炎上|
cond.wet|젖음|Wet|濡れ|
cond.oiled|기름 묻음|Oiled|油まみれ|
cond.acid|산 묻음|Acid-Covered|酸まみれ|
cond.burdened|느려짐|Burdened|重い|과적 1단계(근력 × 5 초과). 상태 둔화(Slowed)와 다른 말을 쓴다
cond.overburdened|크게 느려짐|Overburdened|重すぎる|과적 2단계(근력 × 10 초과)
cond.encumbered|과적|Encumbered|重量超過|
""")
sec(H4, "4.6 재질과 반응", """
mat.cloth|천|Cloth|布|
mat.paper|종이|Paper|紙|
mat.leather|가죽|Leather|革|
mat.wood|나무|Wood|木|
mat.fungus|버섯|Fungus|キノコ|
mat.food|음식|Food|食料|
mat.bone|뼈|Bone|骨|
mat.metal|금속|Metal|金属|
mat.stone|돌|Stone|石|
mat.glass|유리·도자기|Glass and Ceramic|ガラス・陶器|
mat.flesh|살|Flesh|肉|
react.blaze|불바다|Blaze|火の海|기름 바닥에 불
react.explosion|폭발|Explosion|爆発|가스·포자에 불
react.corrosion|부식|Corrosion|腐食|
react.spore_zone|포자 구역|Spore Zone|胞子地帯|
fragile.shatter|깨짐|Shatters|割れる|깨지기 쉬운 물건 종류
fragile.scuff|흠집|Scuffs|傷つく|깨지기 쉬운 물건 종류
""")
sec(H4, "4.7 대화, 태도, 범죄, 악명", """
verb.persuade|[설득]|[Persuade]|［説得］|대괄호는 주사위를 굴리는 선택지에만. JA는 전각 괄호
verb.intimidate|[위협]|[Intimidate]|［威圧］|
verb.deceive|[기만]|[Deceive]|［ペテン］|
verb.bribe|[뇌물]|[Bribe]|［賄賂］|05는 대괄호, 13 UI 5장은 "판정이 없어 대괄호 없음". 문서가 다르다
verb.trade|거래|Trade|取引|
verb.doubt|[의심하기]|[Doubt]|［疑う］|
verb.flatter|[아첨]|[Flatter]|［おべっか］|협잡꾼 카드
verb.farewell|작별|Farewell|立ち去る|
verb.topic|화제|Topics|話題|
req.let_pass|통과시켜 줘|"Let us through."|「通してくれ」|요청
req.info|정보를 줘|"Tell us something."|「何か教えてくれ」|요청
req.back_off|물러나|"Back off."|「下がれ」|요청
req.discount|값을 깎아 줘|"Knock the price down."|「まけてくれ」|요청. JA まける = 값을 깎다
req.raise_pay|보수를 올려 줘|"Raise the pay."|「報酬を上げてくれ」|요청
req.hand_over|그거 내놔|"Hand it over."|「それをよこせ」|요청
req.didnt_see|못 본 걸로 해|"You saw nothing."|「見なかったことにしろ」|요청. 입막음
lie.distract|주의 돌리기 ("저쪽에 뭔가 있어")|Distraction ("Something's over there.")|気をそらす（「あっちに何かいるぞ」）|거짓말
lie.impersonate|신분 사칭 ("우리는 남작이 보냈다")|Impersonation ("The Baron sent us.")|身分詐称（「男爵の使いだ」）|거짓말
lie.misvalue|가치 속이기 ("이건 진짜 아우렌 금화야")|Inflated Value ("This is real Auren gold.")|値打ちの偽装（「本物のアウレン金貨だ」）|거짓말
lie.excuse|핑계 ("나는 안 했어")|Excuse ("I didn't do it.")|言い逃れ（「俺はやってない」）|거짓말
att.friendly|우호|Friendly|友好|태도
att.neutral|중립|Neutral|中立|
att.wary|경계|Wary|警戒|몬스터만. KO 경계는 '경계 시간'에도 쓴다
att.hostile|적대|Hostile|敵対|
att.wary_timer|경계 시간|Wary Timer|警戒時間|
crime.trespass|무단 침입|Trespassing|不法侵入|
crime.theft|절도|Theft|窃盗|
crime.pickpocket|소매치기|Pickpocketing|スリ|
crime.assault|폭행|Assault|暴行|
crime.murder|살인|Murder|殺人|
crime.body|시체 끌기|Moving a Body|死体の移動|
crime.resist|저항|Resisting Arrest|抵抗|
witness|목격|Witnessed|目撃|
silencing|입막음|Silencing|口止め|
expelled|추방|Thrown Out|出入り禁止|여관에서 쫓겨남. 추방(Banishment) 주문과 EN·JA를 나눴다
report|신고하기|Report|通報する|
fine|벌금|Fine|罰金|
jail|감옥|Jail|牢獄|
guard.pay|벌금을 낸다|Pay the fine.|罰金を払う|경비 3지선다
guard.jail|감옥에 간다|Go to jail.|牢に入る|경비 3지선다
guard.resist|저항한다|Resist.|抵抗する|경비 3지선다
notoriety|악명|Notoriety|悪名|
noto.clean|깨끗함|Clean|潔白|악명 0
noto.suspicious|수상함|Suspicious|不審|1~4
noto.watched|요주의|Watched|要注意|5~9
noto.wanted|수배|Wanted|手配中|10~19
noto.most_wanted|현상수배|Most Wanted|賞金首|20 이상
noise.whisper|속삭임|Whisper|ささやき|목소리 크기
noise.normal|보통|Normal|普通|목소리 크기. KO 보통 동음 주의
noise.shout|고함|Shout|叫び|목소리 크기
gesture|손짓|Gestures|ジェスチャー|
gesture.point|가리키기|Point|指差し|
gesture.come|이리 와|Come here|こっちへ|명령 주문 "이리 와"(Approach)와 같은 KO, 다른 키
gesture.stop|멈춰|Stop|止まれ|명령 주문 "멈춰"(Halt)와 같은 KO, 다른 키
gesture.quiet|조용히|Quiet|静かに|
""")
sec(H4, "4.8 런과 돈", """
run|런|Run|ラン|
expedition|원정|Expedition|遠征|
phase.tavern|여관 단계|Tavern Phase|宿屋フェーズ|
tally|정산|Tally|精算|EN Settlement는 '마을' 뜻과 겹쳐 피했다. 문서·파일 이름(settlement.svg)은 그대로 둬도 된다
coffer|금고|Coffer|金庫|파티 공동 금고(스팀 초안 party coffer)
toll|입장료|Toll|入場料|UI는 이 말로 통일
toll.gate|관문세|the Baron's toll|関銭|대사와 칙령용. JA 関銭(せきせん)은 중세 일본의 실제 통행세 이름
toll.raise|관문세 인상|Toll Increase|関銭の値上げ|
permit|허가증|Permit|許可証|
permit.second|2급 허가증|Second-Class Permit|二級許可証|2티어
permit.first|1급 허가증|First-Class Permit|一級許可証|3티어
lodging|숙박비|Lodging|宿代|긴 휴식마다 1인 5sp
revive_fine|부활 벌금|Resurrection Fine|蘇生の罰金|스팀 초안은 resurrection fees. 세계관 말은 벌금이라 Fine 권장
hire_fee|고용비|Hiring Fee|雇用費|
bribe.base|뇌물 기준가|Going Rate|賄賂の相場|
base_value|기준가|Base Value|基準価格|
buy_category|매입 분류|Buying Category|買取分類|
special_buy|특수 매입|Premium Purchase|特別買取|
haggle|흥정|Haggle|駆け引き|매입소에서 정산마다 한 번. 몬스터 협상(交渉)과 JA를 나눴다
negotiate|협상|Negotiation|交渉|몬스터·NPC 협상
appraise|감정|Appraise|鑑定|
wipe|전멸|Wipe|全滅|
bankrupt|파산|Bankrupt|破産|
milestone|마일스톤|Milestone|マイルストーン|
xp.kill|처치|Slain|撃破|
xp.subdue|무력화|Subdued|無力化|상태 무력화(Incapacitated)와 다른 키
party_level|파티 레벨|Party Level|パーティーレベル|
party_xp|파티 XP|Party XP|パーティーXP|
level|레벨|Level|レベル|
level_up|레벨업|Level Up|レベルアップ|
rest.short|짧은 휴식|Short Rest|小休憩|
rest.long|긴 휴식|Long Rest|大休憩|
rec_level|권장 레벨|Recommended Level|推奨レベル|
clue|단서|Clue|手がかり|
codex|도감|Codex|図鑑|
story_stage|이야기 단계|Story Stage|物語の段階|
quest|의뢰|Quest|依頼|스팀 초안이 quest. 톤을 더 건조하게 하려면 Job
quest_board|의뢰 게시판|Quest Board|依頼掲示板|
reward|보수|Reward|報酬|
quest.gather|모아 오기|Gathering|収集|템플릿 의뢰
quest.item|특정 물건|Fetch|品物探し|템플릿 의뢰
quest.proof|처치 증거|Proof of Kill|討伐の証|템플릿 의뢰
quest.keepsake|유품 회수|Recover Keepsake|遺品の回収|템플릿 의뢰
quest.terminus|종착점|Terminus Clear|最奥部踏破|템플릿 의뢰
quest.delivery|배달|Delivery|配達|템플릿 의뢰
quest.steal|훔치기|Theft Job|盗みの依頼|템플릿 의뢰
proximity_voice|근접 음성|Proximity Voice|近接ボイス|
spectate|관전|Spectate|観戦|
host_migration|호스트 넘기기|Host Migration|ホスト移行|
suspend_save|중단 저장|Suspend Save|中断セーブ|
sleeping_body|잠든 몸|Sleeping Body|眠る体|연결이 끊긴 캐릭터
""")

H5 = "5. 주문"
sec(H5, "5.1 소마법과 1·2레벨", """
spell.guidance|인도|Guidance|ガイダンス|소마법
spell.sacred_flame|신성한 불길|Sacred Flame|セイクリッド・フレイム|소마법
spell.spare_the_dying|죽어 가는 자 안정|Spare the Dying|スペア・ザ・ダイイング|소마법
spell.light|빛|Light|ライト|소마법
spell.thaumaturgy|기적술|Thaumaturgy|ソーマタージー|소마법
spell.mending|수선|Mending|メンディング|소마법
spell.message|전언|Message|メッセージ|소마법(두루마리로만)
spell.bless|축복|Bless|ブレス|1레벨. JA ブレス는 용의 숨(ブレス)과 같은 글자. 화염 숨은 火炎の吐息로 나누기를 권장
spell.command|명령|Command|コマンド|1레벨. 명령어: 이리 와 Approach 来い / 떨어뜨려 Drop 落とせ / 도망쳐 Flee 逃げろ / 엎드려 Grovel ひれ伏せ / 멈춰 Halt 止まれ
spell.cure_wounds|상처 치료|Cure Wounds|キュア・ウーンズ|1레벨
spell.guiding_bolt|유도 화살|Guiding Bolt|ガイディング・ボルト|1레벨
spell.healing_word|치유의 말|Healing Word|ヒーリング・ワード|1레벨
spell.inflict_wounds|상처 입히기|Inflict Wounds|インフリクト・ウーンズ|1레벨
spell.sanctuary|성역|Sanctuary|サンクチュアリ|1레벨
spell.shield_of_faith|신앙의 방패|Shield of Faith|シールド・オヴ・フェイス|1레벨
spell.detect_magic|마법 탐지|Detect Magic|ディテクト・マジック|1레벨
spell.prot_evil_good|선악 보호|Protection from Evil and Good|プロテクション・フロム・イーヴル・アンド・グッド|1레벨. 가장 긴 이름. 휠과 HUD에는 짧은 이름 키가 필요하다(0.2절)
spell.aid|원조|Aid|エイド|2레벨
spell.hold_person|인간형 속박|Hold Person|ホールド・パースン|2레벨
spell.lesser_restoration|하급 회복|Lesser Restoration|レッサー・レストレーション|2레벨
spell.silence|침묵|Silence|サイレンス|2레벨
spell.spiritual_weapon|영체 무기|Spiritual Weapon|スピリチュアル・ウェポン|2레벨
spell.augury|점술|Augury|オーギュリー|2레벨
spell.zone_of_truth|진실의 구역|Zone of Truth|ゾーン・オヴ・トゥルース|2레벨
spell.calm_emotions|감정 진정|Calm Emotions|カーム・エモーションズ|2레벨. KO 감정(感情)이지 감정(鑑定)이 아니다
spell.blind_deaf|실명/청각 상실|Blindness/Deafness|ブラインドネス/デフネス|2레벨
spell.prot_poison|독 보호|Protection from Poison|プロテクション・フロム・ポイズン|2레벨
""")
sec(H5, "5.2 3~5레벨", """
spell.spirit_guardians|영혼 수호자|Spirit Guardians|スピリット・ガーディアンズ|3레벨
spell.revivify|소생|Revivify|リヴィヴィファイ|3레벨. 300gp 다이아몬드
spell.mass_healing_word|대량 치유의 말|Mass Healing Word|マス・ヒーリング・ワード|3레벨
spell.beacon_of_hope|희망의 등불|Beacon of Hope|ビーコン・オヴ・ホープ|3레벨
spell.speak_with_dead|시체와 대화|Speak with Dead|スピーク・ウィズ・デッド|3레벨
spell.daylight|일광|Daylight|デイライト|3레벨
spell.dispel_magic|마법 해제|Dispel Magic|ディスペル・マジック|3레벨
spell.remove_curse|저주 해제|Remove Curse|リムーヴ・カース|3레벨
spell.sending|전송|Sending|センディング|3레벨
spell.animate_dead|시체 조종|Animate Dead|アニメイト・デッド|3레벨. 명령: 따라와 Follow ついて来い / 지켜 Guard 守れ / 들어 Carry 運べ
spell.water_walk|수상 보행|Water Walk|ウォーター・ウォーク|3레벨
spell.death_ward|죽음 방비|Death Ward|デス・ウォード|4레벨
spell.aura_of_life|생명의 오라|Aura of Life|オーラ・オヴ・ライフ|4레벨
spell.freedom_of_movement|이동의 자유|Freedom of Movement|フリーダム・オヴ・ムーヴメント|4레벨
spell.stone_shape|바위 모양 바꾸기|Stone Shape|ストーン・シェイプ|4레벨
spell.control_water|물 조종|Control Water|コントロール・ウォーター|4레벨
spell.banishment|추방|Banishment|バニッシュメント|4레벨. KO 추방(여관에서 쫓겨남)과 같은 글자
spell.guardian_of_faith|신앙의 수호자|Guardian of Faith|ガーディアン・オヴ・フェイス|4레벨
spell.locate_creature|생물 찾기|Locate Creature|ロケート・クリーチャー|4레벨
spell.mass_cure_wounds|대량 상처 치료|Mass Cure Wounds|マス・キュア・ウーンズ|5레벨
spell.greater_restoration|상급 회복|Greater Restoration|グレーター・レストレーション|5레벨
spell.flame_strike|화염 기둥|Flame Strike|フレイム・ストライク|5레벨
spell.raise_dead|사자 소생|Raise Dead|レイズ・デッド|5레벨
spell.legend_lore|전승 지식|Legend Lore|レジェンド・ロア|5레벨
spell.insect_plague|곤충 떼|Insect Plague|インセクト・プレイグ|5레벨
spell.fireball|화구|Fireball|ファイアーボール|화구 목걸이 효과
""")
sec(H5, "5.3 6~8레벨 (보류)", """
spell.heal|치유|Heal|ヒール|6레벨, 보류
spell.harm|해악|Harm|ハーム|6레벨, 보류(아우렌 왕이 쓴다)
spell.blade_barrier|칼날 장벽|Blade Barrier|ブレード・バリアー|6레벨, 보류
spell.find_the_path|길 찾기|Find the Path|ファインド・ザ・パス|6레벨, 보류
spell.true_seeing|진시야|True Seeing|トゥルー・シーイング|6레벨, 보류
spell.word_of_recall|귀환의 말|Word of Recall|ワード・オヴ・リコール|6레벨, 보류
spell.heroes_feast|영웅의 연회|Heroes' Feast|ヒーローズ・フィースト|6레벨, 보류
spell.regenerate|재생|Regenerate|リジェネレート|7레벨, 보류
spell.resurrection|부활|Resurrection|リザレクション|7레벨, 보류
spell.divine_word|신성한 말|Divine Word|ディヴァイン・ワード|7레벨, 보류
spell.fire_storm|화염 폭풍|Fire Storm|ファイアー・ストーム|7레벨, 보류
spell.symbol|상징|Symbol|シンボル|7레벨, 보류
spell.antimagic_field|반마법장|Antimagic Field|アンティマジック・フィールド|8레벨, 보류
spell.earthquake|지진|Earthquake|アースクエイク|8레벨, 보류
spell.sunburst|태양 폭발|Sunburst|サンバースト|8레벨, 보류
spell.holy_aura|신성한 오라|Holy Aura|ホーリー・オーラ|8레벨, 보류
""")
sec(H5, "5.4 주문 용어", """
spell|주문|Spell|呪文|
cantrip|소마법|Cantrip|初級呪文|
spell.prepared|준비 주문|Prepared Spells|準備呪文|
spell.slot|주문 슬롯|Spell Slot|呪文スロット|
spell.level|주문 레벨|Spell Level|呪文レベル|
holy_symbol|성표|Holy Symbol|聖印|
material|주문 재료|Material Component|物質要素?|
spell_wheel|주문 휠|Spell Wheel|呪文ホイール|Q 키
""")

H6 = "6. 몬스터"
sec(H6, "6.1 1티어 (품삯 굴과 업데이트 굴)", """
mon.goblin|고블린|Goblin|ゴブリン|
mon.goblin_minion|고블린 졸개|Goblin Minion|ゴブリン・ミニオン?|SRD 5.2 이름
mon.goblin_warrior|고블린 전사|Goblin Warrior|ゴブリン・ウォリアー?|SRD 5.2 이름
mon.goblin_boss|고블린 두목|Goblin Boss|ゴブリン・ボス|
mon.kobold|코볼드|Kobold|コボルド|
mon.kobold_warrior|코볼드 전사|Kobold Warrior|コボルド・ウォリアー?|SRD 5.2 이름
mon.kobold_trader|코볼드 장사꾼|Kobold Trader|コボルドの商人|게임 전용(수치는 코볼드 전사)
mon.kobold_trapper|코볼드 함정꾼|Kobold Trapper|コボルドの罠師|게임 전용 무리 이름
mon.skeleton|스켈레톤|Skeleton|スケルトン|
mon.mimic|미믹|Mimic|ミミック|안내 줄에서 빨간 "미믹"
mon.giant_rat|거대 쥐|Giant Rat|ジャイアント・ラット|
mon.rat_swarm|쥐 떼|Swarm of Rats|スウォーム・オヴ・ラッツ?|JA 대안 ネズミの大群(짧고 쉬움)
mon.stirge|스티르지|Stirge|スタージ|
mon.rust_monster|러스트 몬스터|Rust Monster|ラスト・モンスター|
mon.gelatinous_cube|젤라틴 큐브|Gelatinous Cube|ゼラチナス・キューブ|
mon.shrieker|비명버섯|Shrieker Fungus|シュリーカー|SRD 5.2 이름은 Shrieker Fungus(srd-verification). JA 짧은 이름 유지
mon.violet_fungus|보라버섯|Violet Fungus|ヴァイオレット・ファンガス|
mon.zombie|좀비|Zombie|ゾンビ|
mon.ghoul|구울|Ghoul|グール|
mon.shadow|그림자|Shadow|シャドウ|KO·EN 모두 일반명사 '그림자'와 겹친다. JA 가타카나로 구분된다
mon.animated_armor|애니메이티드 아머|Animated Armor|アニメイテッド・アーマー|
mon.rug|러그 오브 스머더링|Animated Rug of Smothering|ラグ・オヴ・スマザリング?|SRD 5.2 이름 앞에 Animated가 붙는다. EN UI 짧게 Rug of Smothering
mon.rival_adventurers|NPC 모험가 파티|Rival Adventurers|ライバル冒険者|
""")
sec(H6, "6.2 2티어 (송장 창고)", """
mon.ghast|가스트|Ghast|ガスト|
mon.wight|와이트|Wight|ワイト|
mon.mummy|미라|Mummy|マミー|
mon.minotaur_skeleton|거인 해골|Minotaur Skeleton|ミノタウロス・スケルトン|KO 화면 이름은 거인 해골. 세계에 미노타우로스를 안 내려면 EN Giant Skeleton, JA 巨人の骸骨(SRD 이름 아님)
mon.ogre_zombie|오거 좀비|Ogre Zombie|オーガ・ゾンビ|
mon.specter|스펙터|Specter|スペクター|
mon.ghost|고스트|Ghost|ゴースト|
mon.wraith|레이스|Wraith|レイス|
mon.vampire_spawn|뱀파이어 스폰|Vampire Spawn|ヴァンパイア・スポーン|
""")
sec(H6, "6.3 3티어 (악마의 항문)", """
mon.black_pudding|블랙 푸딩|Black Pudding|ブラック・プディング|
mon.roper|로퍼|Roper|ローパー|
mon.shield_guardian|갑옷 수호자|Shield Guardian|シールド・ガーディアン|KO 화면 이름은 갑옷 수호자(01 표는 실드 가디언). 세계관 이름이 필요하면 EN Armor Warden, JA 鎧の守護者
mon.clay_golem|클레이 골렘|Clay Golem|クレイ・ゴーレム|
mon.stone_golem|스톤 골렘|Stone Golem|ストーン・ゴーレム|
mon.young_red_dragon|영 레드 드래곤|Young Red Dragon|ヤング・レッド・ドラゴン|
mon.purple_worm|퍼플 웜|Purple Worm|パープル・ワーム|
mon.auren_king|아우렌 왕 (머미 로드)|the Auren King (Mummy Lord)|アウレン王（マミー・ロード）|화면은 아우렌 왕만. 머미 로드는 도감 부제
""")
sec(H6, "6.4 몬스터 능력", """
ab.nimble_escape|날랜 도주|Nimble Escape|すばやい逃走?|고블린
ab.ambush|기습|Ambush|奇襲|고블린(게임 전용 이름)
ab.redirect_attack|대신 맞히기|Redirect Attack|身代わり?|고블린 두목
ab.pack_tactics|무리 전술|Pack Tactics|群れの戦術?|코볼드, 거대 쥐
ab.swarm|무리 몸|Swarm|群体|쥐 떼
ab.stench|악취|Stench|悪臭|가스트
ab.life_drain|생명 흡수|Life Drain|生命力吸収|와이트, 스펙터, 레이스
ab.create_specter|원령 만들기|Create Specter|スペクター作成?|레이스
ab.possession|빙의|Possession|憑依|고스트
ab.mummy_rot|미라 부패|Mummy Rot|ミイラ腐れ病?|미라, 아우렌 왕
ab.dreadful_glare|무서운 눈길|Dreadful Glare|恐ろしい凝視?|미라, 아우렌 왕
ab.undead_fortitude|언데드의 끈기|Undead Fortitude|アンデッドの不屈?|좀비
ab.engulf|삼키기|Engulf|飲み込み|젤라틴 큐브
ab.swallow|삼키기|Swallow|丸呑み|퍼플 웜. KO는 큐브와 같은 말, EN·JA는 다르다
ab.corrosive_form|부식 몸|Corrosive Form|腐食性の体?|블랙 푸딩
ab.split|분열|Split|分裂|블랙 푸딩
ab.acid_absorption|산 흡수|Acid Absorption|酸吸収|클레이 골렘
ab.berserk|폭주|Berserk|暴走|클레이 골렘
ab.haste|서두르기|Haste|加速|클레이 골렘
ab.slow|둔화|Slow|スロウ|스톤 골렘(감속 주문)
ab.fire_breath|화염 숨|Fire Breath|火炎の吐息|영 레드 드래곤. ブレス는 축복(Bless) 주문과 같은 글자라 피했다
ab.legendary_actions|전설적 행동|Legendary Actions|伝説的アクション|아우렌 왕
ab.legendary_resistance|전설 저항|Legendary Resistance|伝説的抵抗|
ab.magic_resistance|마법 저항|Magic Resistance|魔法抵抗|
ab.negative_energy|부정 에너지 방출|Channel Negative Energy|負のエネルギー放射?|아우렌 왕
ab.dread_command|공포의 명령|Dread Command|恐怖の命令?|아우렌 왕
ab.whirlwind_sand|모래 회오리|Whirlwind of Sand|砂の旋風?|아우렌 왕
ab.canopic_jar|카노푸스 단지|Canopic Jar|カノプス壺|아우렌 왕의 심장. 부수면 진 엔딩
""")

H7 = "7. 물건"
sec(H7, "7.1 화폐, 분류, 희귀도", """
cur.cp|동화 (cp)|copper piece (cp)|銅貨 (cp)|1gp = 10sp = 100cp. 숫자 뒤 약어는 세 언어 공통(3gp). 문장 속 JA는 金貨3枚도 된다
cur.sp|은화 (sp)|silver piece (sp)|銀貨 (sp)|
cur.gp|금화 (gp)|gold piece (gp)|金貨 (gp)|
cat.metal|금속|Metal|金属|대장장이가 산다
cat.monster_parts|몬스터 부위|Monster Parts|モンスター素材|JA 素材는 일본 게이머에게 익숙한 말. 약재상
cat.herbs|약초|Herbs|薬草|약재상
cat.relics|유물|Relics|遺物|골동품상. JA 遺物와 遺品(유품)은 한 글자 차이
cat.jewelry|장신구|Jewelry|装身具|골동품상
cat.junk|잡동사니|Junk|ガラクタ|골동품상 50%
cat.food_drink|음식과 술|Food and Drink|飲食物|여관주인
cat.documents|문서|Documents|文書|골동품상
cat.fallen_gear|유품 장비|Fallen Gear|遺品装備|대장장이, SRD 가격 50%. 물건 이름 접두어는 Fallen {item} / 遺品の{item}
cat.monster_gear|몬스터 장비|Monster Gear|モンスター装備|
cat.story|이야기 물건|Story Items|物語の品|
cat.magic|마법 물건|Magic Items|マジック・アイテム|
cat.gems|보석|Gems|宝石|
cat.art|예술품|Art Objects|美術品|
tag.fragile|깨지기 쉬운 물건|Fragile|割れ物|JA 割れ物는 택배 '취급 주의' 말이라 바로 읽힌다
tag.bulky|부피 큰 물건|Bulky|かさばる物|10lb 이상, 가방에 안 들어간다
tag.owned|주인이 있는 물건|Owned|持ち主あり|"줍기" 대신 빨간 "훔치기"
rarity|희귀도|Rarity|レア度|
rarity.common|흔함|Common|コモン?|감정 DC 10
rarity.uncommon|드묾|Uncommon|アンコモン?|감정 DC 15
rarity.rare|희귀|Rare|レア?|감정 DC 20
rarity.very_rare|매우 희귀|Very Rare|ベリー・レア?|
attune|조율|Attunement|同調|
""")
sec(H7, "7.2 던전 전리품 (자주 나오는 것과 단서 물건)", """
item.rusty_nails|녹슨 쇠못 한 줌|Handful of Rusty Nails|錆びた釘ひとつかみ|
item.rusty_hinge|녹슨 경첩|Rusty Hinge|錆びた蝶番|문서 예시 키 str.item.rusty_hinge.name
item.torch_bracket|벽 횃불걸이|Torch Bracket|壁の松明掛け|스팀 초안 GIF
item.broken_blade|부러진 칼날|Broken Blade|折れた刃|
item.dented_pot|찌그러진 구리 냄비|Dented Copper Pot|へこんだ銅鍋|
item.chain_length|쇠사슬 토막|Length of Chain|鎖の切れ端|
item.rusty_helm|녹슨 투구|Rusty Helmet|錆びた兜|
item.bronze_candlestick|청동 촛대|Bronze Candlestick|青銅の燭台|
item.iron_padlock|철제 자물쇠|Iron Padlock|鉄の錠前|
item.silver_spoon|은 숟가락|Silver Spoon|銀の匙|
item.silver_candlestick|은촛대|Silver Candlestick|銀の燭台|
item.trap_needles|함정 독침 (3회분)|Trap Needles (3 doses)|罠の毒針（3回分）|
item.rat_tails|쥐 꼬리 묶음|Bundle of Rat Tails|ネズミの尻尾の束|
item.bat_wing|동굴 박쥐 날개|Cave Bat Wing|洞窟コウモリの翼|
item.goblin_tooth|고블린 이빨|Goblin Tooth|ゴブリンの歯|단서 5와 연결
item.kobold_scale|코볼드 비늘|Kobold Scale|コボルドの鱗|
item.skeleton_femur|스켈레톤 대퇴골|Skeleton Femur|スケルトンの大腿骨|
item.skeleton_skull|스켈레톤 두개골|Skeleton Skull|スケルトンの頭蓋骨|
item.mimic_gland|미믹 접착샘|Mimic Glue Gland|ミミックの粘着腺|
item.cave_moss|동굴 이끼|Cave Moss|洞窟苔|
item.glowcap|빛버섯|Glowcap|ヒカリダケ|JA 버섯 이름 관례(〜ダケ). 환경의 빛버섯도 같은 이름
item.black_toadstool|검은 독버섯|Black Toadstool|クロドクダケ|
item.bloodroot|피뿌리풀|Bloodroot|血根草|
item.auren_copper|아우렌 동화|Auren Copper Coin|アウレン銅貨|화폐가 아니라 유물
item.auren_silver|아우렌 은화|Auren Silver Coin|アウレン銀貨|
item.auren_gold|아우렌 금화|Auren Gold Coin|アウレン金貨|단서 1
item.auren_gold_notched|홈 있는 아우렌 금화|Notched Auren Gold Coin|刻み目のあるアウレン金貨|골동품상 특수 매입 120%. UI 장식 모티프
item.royal_button|왕실 문장 단추|Royal Crest Button|王家の紋章ボタン|
item.tablet_fragment|깨진 석판 조각|Broken Tablet Fragment|割れた石板の欠片|
item.verdigris_chalice|녹청 낀 성배|Verdigris Chalice|緑青の浮いた聖杯|
item.headless_statue|머리 없는 왕의 석상|Headless King Statue|首のない王の石像|
item.auren_signet|아우렌 인장 반지|Auren Signet Ring|アウレンの印章指輪|안쪽 글자 "더 많이" = "More" / 「もっと」
item.glass_bead|깨진 유리 구슬|Cracked Glass Bead|割れたガラス玉|감정 전에는 "비쌈"으로 보인다
item.copper_ring|구리 반지|Copper Ring|銅の指輪|
item.silver_necklace|은 목걸이|Silver Necklace|銀の首飾り|
item.pearl_earring|진주 귀걸이 한 짝|Single Pearl Earring|片方だけの真珠の耳飾り|
item.rough_garnet|거친 석류석|Rough Garnet|ガーネットの原石|
item.candle_stub|양초 토막|Candle Stub|ろうそくの燃えさし|
item.cloth_scrap|낡은 천 조각|Old Rag|古い布切れ|
item.wooden_spoon|나무 숟가락|Wooden Spoon|木の匙|
item.chair_leg|의자 다리|Chair Leg|椅子の脚|
item.broken_jar|깨진 항아리|Broken Jar|割れた壺|
item.single_boot|가죽 장화 한 짝|Single Leather Boot|片方だけの革長靴|
item.rope_end|밧줄 토막 (3m)|Rope End (3m)|ロープの切れ端（3m）|EN 화면은 10ft로 바꿀지 결정 필요
item.water_crock|광부의 물독|Miner's Water Crock|坑夫の水甕|깨짐
item.ceramic_jar|멀쩡한 도자기 항아리|Intact Ceramic Jar|無傷の陶器の壺|깨짐. 알림 예시 "도자기 항아리"
item.ash|재 한 줌|Handful of Ash|ひとつかみの灰|탄 물건
item.dried_meat|말린 고기|Jerky|干し肉|
item.dusty_wine|먼지 낀 포도주 병|Dusty Wine Bottle|埃をかぶったワイン瓶|
item.auren_wine|아우렌 시대 포도주|Auren-Era Wine|アウレン時代のワイン|
item.journal|모험가 일지|Adventurer's Journal|冒険者の日誌|
item.map_scrap|지도 조각|Map Scrap|地図の切れ端|
item.ledger_scrap|은저울 조합 장부 조각|Silver Scale Ledger Scrap|銀天秤組合の帳簿の切れ端|단서 6
item.engraved_longsword|이름이 새겨진 롱소드|Engraved Longsword|名の刻まれたロングソード|얀의 형 피트의 칼
item.goblin_dagger|고블린 단검|Goblin Dagger|ゴブリンのダガー|
item.goblin_scimitar|고블린 시미터|Goblin Scimitar|ゴブリンのシミター|
item.goblin_shortbow|고블린 숏보우|Goblin Shortbow|ゴブリンのショートボウ|
item.kobold_dagger|코볼드 단검|Kobold Dagger|コボルドのダガー|
item.rusty_shortsword|녹슨 숏소드|Rusty Shortsword|錆びたショートソード|
item.boss_helm|두목의 뿔 투구|Boss's Horned Helm|ボスの角兜|
item.rat_pelt|거대 쥐 가죽|Giant Rat Pelt|ジャイアント・ラットの毛皮|
item.stirge_proboscis|스티르지 주둥이|Stirge Proboscis|スタージの口吻|
item.shrieker_cap|비명버섯 갓|Shrieker Cap|シュリーカーの傘|
item.violet_mycelium|보라 균사|Violet Mycelium|ヴァイオレットの菌糸|
item.zombie_ring|좀비 손가락 반지|Zombie's Finger Ring|ゾンビの指輪（指付き）|
item.ghoul_claw|구울 손톱|Ghoul Claw|グールの爪|
item.rust_antenna|러스트 몬스터 더듬이|Rust Monster Antenna|ラスト・モンスターの触角|
item.shadow_ash|그림자 재|Shadow Ash|シャドウの灰|
item.cube_jelly|큐브 젤리 한 병|Jar of Cube Jelly|キューブのゼリー瓶|
item.plate_shard|부서진 판금 조각|Broken Plate Shard|砕けた板金|
item.fine_rug|값진 융단|Fine Rug|上等な絨毯|
item.rust_lump|녹 덩어리|Lump of Rust|錆の塊|
""")
sec(H7, "7.3 2·3티어 전리품", """
item.funeral_jewelry|장례 장신구|Funeral Jewelry|葬儀の装身具|
item.linen_wraps|아마포 붕대 뭉치|Linen Wrappings|亜麻布の包帯|
item.funeral_mask|은 장례 가면|Silver Funeral Mask|銀の葬儀仮面|
item.noble_jewelry|귀족 장신구|Noble's Jewelry|貴族の装身具|
item.ectoplasm|엑토플라즘 병|Jar of Ectoplasm|エクトプラズムの瓶|
item.vampire_fang|뱀파이어 송곳니|Vampire Fang|ヴァンパイアの牙|
item.giant_bone|거인 뼈|Giant's Bone|巨人の骨|
item.great_axe|대형 도끼 (유품 장비)|Fallen Great Axe|遺品の大斧|srd-verification: 미노타우로스 스켈레톤에 도끼가 없다
item.wight_weapon|와이트의 무기 (유품 장비)|Wight's Weapon|ワイトの武器|
item.gem|보석|Gem|宝石|
item.pudding_acid|푸딩 산 한 병|Jar of Pudding Acid|プディングの酸の瓶|
item.roper_tendril|로퍼 촉수|Roper Tendril|ローパーの触手|
item.worm_sac|웜의 독주머니|Worm Venom Sac|ワームの毒袋|
item.golem_heart|골렘의 심장석|Golem Heartstone|ゴーレムの心臓石|
item.guardian_plating|수호자의 판금|Guardian Plating|守護者の板金|
item.dragon_scale|용 비늘|Dragon Scale|竜の鱗|
item.dragon_tooth|용의 이빨|Dragon Tooth|竜の牙|
item.hoard|보물 더미 한 줌|Handful of Hoard|財宝ひとつかみ|
item.art_object|예술품|Art Object|美術品|
""")
sec(H7, "7.4 이야기 물건과 이 게임만의 물건", """
item.piet_journal|피트의 일지|Piet's Journal|ピートの日誌|
item.otto_pen|오토의 장부 펜|Otto's Ledger Pen|オットーの帳簿ペン|
item.harz_dagger|하르츠 가문 단검|Harz Family Dagger|ハルツ家のダガー|
item.ulf_hammer|울프의 워해머|Ulf's Warhammer|ウルフのウォーハンマー|
item.eye_of_vess|베스의 눈 (주사위)|Eye of Vess|ヴェスの目|KO 눈과 JA 目는 '주사위 눈'도 뜻해 말장난이 산다. EN은 잃는다(대안 Vess's Pips)
item.auren_crown|아우렌 왕관|Crown of Auren|アウレンの王冠|저주받은 물건
item.auren_scepter|아우렌 왕의 홀|Scepter of the Auren King|アウレン王の笏|
item.control_amulet|조종 부적|Control Amulet|制御の護符|갑옷 수호자가 떨어뜨린다
item.crown|왕관|Crown|王冠|기록의 노멀 엔딩 표시
item.gold_crown|금 왕관|Gold Crown|金の王冠|기록의 진 엔딩 표시
""")
sec(H7, "7.5 상점 물건과 주문 재료", """
shop.torch|횃불|Torch|たいまつ|
shop.candle|양초|Candle|ろうそく|
shop.chalk|분필|Chalk|チョーク|
shop.water_flask|물병|Flask of Water|水の瓶|
shop.hourglass|모래시계|Hourglass|砂時計|숨까지 남은 시간
shop.hooded_lantern|덮개 랜턴|Hooded Lantern|フード付きランタン?|
shop.lamp_oil|램프 기름|Lamp Oil|ランプの油|
shop.rope|밧줄 (15m)|Rope (15m)|ロープ（15m）|EN 화면 50ft 여부 결정 필요
shop.crowbar|쇠지렛대|Crowbar|バール|
shop.message_rings|전언의 고리 (한 쌍)|Message Rings (pair)|伝言の指輪（一対）|
shop.scroll_message|전언 두루마리|Scroll of Message|メッセージのスクロール|
shop.scroll_sending|전송 두루마리|Scroll of Sending|センディングのスクロール|
shop.potion_healing|치료 물약|Potion of Healing|ポーション・オヴ・ヒーリング?|짧은 대안 回復薬
shop.antitoxin|해독제|Antitoxin|解毒剤|
shop.bag|가방|Bag|鞄|장비 칸 '가방'과 같은 말
mat.holy_water|성수|Holy Water|聖水|
mat.augury_tokens|점술 패|Divination Tokens|占いの札|
mat.diamond|다이아몬드|Diamond|ダイヤモンド|
mat.diamond_dust|다이아몬드 가루|Diamond Dust|ダイヤモンドの粉|
mat.incense|전승 향|Incense|香|
mat.ivory|상아 조각|Ivory Strip|象牙片|
mat.reliquary|성물함|Reliquary|聖遺物箱|
""")
sec(H7, "7.6 마법 물건 (SRD)", """
magic.potion_greater|상급 치료 물약|Potion of Greater Healing|ポーション・オヴ・グレーター・ヒーリング?|
magic.potion_superior|우월 치료 물약|Potion of Superior Healing|ポーション・オヴ・スーペリア・ヒーリング?|
magic.potion_giant|힘의 물약 (언덕 거인)|Potion of Giant Strength (Hill)|ポーション・オヴ・ジャイアント・ストレングス（ヒル）?|길다. 짧은 JA 대안 巨人力の薬
magic.potion_invis|투명 물약|Potion of Invisibility|ポーション・オヴ・インヴィジビリティ?|
magic.oil_slip|미끄러짐 기름|Oil of Slipperiness|オイル・オヴ・スリッパリネス?|
magic.dust_disappear|사라짐의 가루|Dust of Disappearance|ダスト・オヴ・ディサピアランス?|
magic.spell_scroll|주문 두루마리|Spell Scroll|スペル・スクロール|
magic.weapon_plus|+1 무기|+1 Weapon|+1ウェポン|+2, +3도 같은 꼴
magic.ammo_plus|+1 화살·볼트 (10개)|+1 Ammunition (10)|+1矢弾（10本）|
magic.shield_plus|+1 방패|+1 Shield|+1シールド|
magic.armor_plus|+1 갑옷|+1 Armor|+1アーマー|
magic.flame_tongue|불꽃 혀|Flame Tongue|フレイム・タン|
magic.armor_resist|저항의 갑옷|Armor of Resistance|アーマー・オヴ・レジスタンス?|
magic.mithral|미스릴 갑옷|Mithral Armor|ミスラル・アーマー|
magic.bag_holding|보관 가방|Bag of Holding|バッグ・オヴ・ホールディング|
magic.cloak_elven|엘프 망토|Cloak of Elvenkind|クローク・オヴ・エルヴンカインド?|
magic.boots_elven|엘프 장화|Boots of Elvenkind|ブーツ・オヴ・エルヴンカインド?|
magic.cloak_prot|보호의 망토|Cloak of Protection|クローク・オヴ・プロテクション|
magic.gauntlets_ogre|오우거 힘의 건틀릿|Gauntlets of Ogre Power|ガントレット・オヴ・オーガ・パワー|
magic.belt_hill|언덕 거인 힘의 허리띠|Belt of Hill Giant Strength|ベルト・オヴ・ヒル・ジャイアント・ストレングス?|길다. 짧은 JA 대안 丘巨人の力帯
magic.lantern_reveal|폭로의 랜턴|Lantern of Revealing|ランタン・オヴ・リヴィーリング?|
magic.slippers_spider|거미 등반 슬리퍼|Slippers of Spider Climbing|スリッパーズ・オヴ・スパイダー・クライミング?|길다. 짧은 JA 대안 蜘蛛歩きの靴
magic.ring_feather|깃털 낙하 반지|Ring of Feather Falling|リング・オヴ・フェザー・フォーリング?|
magic.periapt_wound|상처 봉합 부적|Periapt of Wound Closure|ペリアプト・オヴ・ウーンド・クロージャー?|
magic.necklace_adapt|적응의 목걸이|Necklace of Adaptation|ネックレス・オヴ・アダプテーション?|
magic.boots_speed|신속의 장화|Boots of Speed|ブーツ・オヴ・スピード|
magic.necklace_fireballs|화구 목걸이|Necklace of Fireballs|ネックレス・オヴ・ファイアーボールズ?|
magic.ring_prot|보호의 반지|Ring of Protection|リング・オヴ・プロテクション|
magic.bag_devouring|탐식의 가방|Bag of Devouring|バッグ・オヴ・ディヴァウアリング?|저주. 감정 전 이름은 보관 가방
magic.dust_sneezing|재채기 가루|Dust of Sneezing and Choking|ダスト・オヴ・スニージング・アンド・チョーキング?|저주. 길다
magic.potion_poison|독 물약|Potion of Poison|ポーション・オヴ・ポイズン?|저주
magic.berserker_axe|광전사의 도끼|Berserker Axe|バーサーカー・アックス|저주
magic.armor_vuln|취약의 갑옷|Armor of Vulnerability|アーマー・オヴ・ヴァルナラビリティ?|저주
magic.shield_missile|화살 끄는 방패|Shield of Missile Attraction|シールド・オヴ・ミサイル・アトラクション?|저주. 길다
""")

H8 = "8. UI 문구"
sec(H8, "8.1 시작 메뉴와 설정", """
ui.menu.new_run|새 런|New Run|新しいラン|
ui.menu.continue|이어 하기|Continue|つづける|
ui.menu.resume_exp|원정 이어 하기|Resume Expedition|遠征を再開|
ui.menu.invite|친구 초대|Invite Friends|フレンドを招待|
ui.menu.join_code|초대 코드로 들어가기|Join with Code|招待コードで参加|
ui.menu.codex|도감|Codex|図鑑|
ui.menu.records|기록|Records|記録|
ui.menu.settings|설정|Settings|設定|
ui.menu.quit|끝내기|Quit|終了|
ui.set.graphics|그래픽|Graphics|グラフィック|
ui.set.brightness|밝기 맞추기|Calibrate Brightness|明るさ調整|
ui.set.stream_mode|방송 모드|Streamer Mode|配信モード|
ui.set.sound|소리|Sound|サウンド|
ui.set.mic|마이크|Microphone|マイク|
ui.set.mic_calibrate|마이크 맞추기|Calibrate Mic|マイク調整|
ui.set.ptt|눌러서 말하기|Push to Talk|プッシュトゥトーク|
ui.set.controls|조작|Controls|操作|
ui.set.rebind|키 재설정|Key Bindings|キー設定|
ui.set.mouse_sens|마우스 감도|Mouse Sensitivity|マウス感度|
ui.set.gamepad|게임패드|Gamepad|ゲームパッド|
ui.set.hold|누르기|Hold|長押し|"누르기 / 전환"
ui.set.toggle|전환|Toggle|切り替え|
ui.set.fov|시야각|Field of View|視野角|
ui.set.hud_preset|HUD 묶음|HUD Preset|HUDプリセット|
ui.set.hud_min|간단|Minimal|シンプル|
ui.set.hud_std|표준|Standard|標準|
ui.set.hud_full|전부|Full|フル|
ui.set.ui_scale|UI 크기|UI Scale|UIサイズ|
ui.set.sub_size|자막 크기|Subtitle Size|字幕サイズ|
ui.set.breath_subs|숨 신호 자막|Breath Cue Subtitles|息の合図の字幕|
ui.set.colorblind|색약 모드|Colorblind Mode|色覚サポートモード|
ui.set.reduce_shake|카메라 흔들림 줄이기|Reduce Camera Shake|画面の揺れを軽減|
ui.set.language|언어|Language|言語|언어 이름은 각 언어 자기 이름으로: 한국어 / English / 日本語
ui.lobby.friendly_fire|아군 피해|Friendly Fire|味方への被害|로비 설정 100% / 50% / 0%
ui.lobby.town_crime|마을 범죄|Town Crimes|町での犯罪|
ui.lobby.on|켬|On|オン|
ui.lobby.ask_first|확인 후|Ask First|確認する|
ui.lobby.off|끔|Off|オフ|
ui.lobby.voice_noise|목소리 소음|Voice Noise|声の騒音|
ui.lobby.voice_rule|평소에는 고함만 몬스터가 듣는다. 경계하거나 쫓아오는 몬스터는 보통 말소리도 듣는다.|Normally, monsters only hear shouting. Wary or chasing monsters also hear normal speech.|普段、モンスターが聞きつけるのは叫び声だけだ。警戒中や追跡中のモンスターは普通の話し声も聞きつける。|
""")
sec(H8, "8.2 HUD와 안내 줄", """
ui.hud.compass|나침반|Compass|コンパス|
ui.hud.party|파티 패널|Party Panel|パーティーパネル|
ui.hud.exp_info|원정 정보|Expedition Info|遠征情報|
ui.hud.bag_value|가방 약 {amount} · 입장료 {toll}|Bag ~{amount} · Toll {toll}|鞄 約{amount}・入場料 {toll}|값 모르는 물건이 있으면 약(~)을 붙인다
ui.hud.speed|{state} · 속도 {pct}%|{state} · Speed {pct}%|{state}・速度 {pct}%|예: "느려짐 · 속도 67%"
ui.hud.dot|·|·|・|구분자. JA는 中黒(U+30FB)
ui.hud.price_pricey|비쌈|Pricey|高い|값을 모를 때 금색. 가치 정렬은 대역 경계값으로 아는 값과 섞는다(13 4장)
ui.hud.price_fair|보통|Fair|並|DC '보통', 소음 '보통'과 다른 키
ui.hud.price_cheap|쌈|Cheap|安い|
ui.hud.mark_suspect|?|?|？|금색. 의심
ui.hud.mark_seen|!|!|！|빨강. 목격 성립. 느낌표 금지 규칙의 예외(기호)
ui.eye.hidden|숨어 있다|Hidden|潜伏中|은신 눈(감김)
ui.eye.suspected|의심받는다|Suspected|怪しまれている|은신 눈(반쯤)
ui.eye.spotted|들켰다|Spotted|見つかった|은신 눈(뜸)
ui.prompt.take|줍기|Take|拾う|
ui.prompt.steal|훔치기|Steal|盗む|빨강
ui.prompt.lift|들기|Lift|持ち上げる|
ui.prompt.open|열기|Open|開ける|
ui.prompt.disarm|해제|Disarm|解除|
ui.prompt.talk|말 걸기|Talk|話しかける|
ui.prompt.first_aid|응급처치|First Aid|応急手当|
ui.prompt.drag|끌기|Drag|引きずる|
ui.prompt.pry|떼어 내기|Pry Off|引き剥がす|벽 고정물
ui.prompt.loot|뒤지기|Loot|漁る|시체
ui.prompt.help|돕기|Help|手を貸す|동료 판정 알림에서 E
ui.prompt.hold|[{key} 길게]|[Hold {key}]|［{key}長押し］|
ui.prompt.trap|[E] 해제 · {trap} · 도둑 도구 필요|[E] Disarm · {trap} · Needs Thieves' Tools|［E］解除・{trap}・盗賊道具が必要|
ui.prompt.monster|[E] 말 걸기 · {monster} · 경계 {sec}초|[E] Talk · {monster} · Wary {sec}s|［E］話しかける・{monster}・警戒 {sec}秒|
ui.prompt.downed_ally|[E] 응급처치 · [E 길게] 끌기|[E] First Aid · [Hold E] Drag|［E］応急手当・［E長押し］引きずる|
ui.prompt.reroll|[{key}] 영감으로 다시 굴리기 · 남은 {n}|[{key}] Reroll with Inspiration · {n} left|［{key}］インスピレーションで振り直す・残り{n}|JA가 길다. 閃き로 줄일 수 있다
ui.prompt.mimic|미믹|Mimic|ミミック|빨강. 대상 이름 자리
""")
sec(H8, "8.3 가방과 장비 칸", """
ui.bag.title|가방|Bag|鞄|
ui.bag.tab_items|물건|Items|アイテム|
ui.bag.tab_quests|의뢰|Quests|依頼|
ui.bag.tab_map|지도|Map|地図|
ui.bag.tab_ledger|장부|Ledger|帳簿|
ui.bag.col_name|이름|Name|名前|
ui.bag.col_weight|무게|Weight|重さ|EN lb, KO·JA kg
ui.bag.col_value|가치|Value|価値|
ui.bag.col_category|분류|Category|分類|
ui.bag.sort_vpw|무게당 가치|Value per Weight|重さあたりの価値|좁으면 Value/lb, 価値/kg
ui.bag.coins|동전|Coins|硬貨|
ui.bag.total_value|가방 가치 합계|Bag Value|鞄の総額|
ui.bag.appraise|감정|Appraise|鑑定|
ui.bag.lift|들기|Lift|持ち上げる|
ui.bag.to_quick|빠른 칸에|To Quick Slot|クイックスロットへ|
ui.bag.drop|버리기|Drop|捨てる|
ui.bag.equip|장착|Equip|装備|
ui.bag.attune|조율|Attune|同調|
ui.bag.read|읽기|Read|読む|
ui.bag.use|쓰기|Use|使う|
ui.bag.apply|바르기|Apply|塗る|독침, 기름
ui.bag.keep|남기기|Keep|残す|매입소에서 팔지 않음 표시
ui.slot.main|주손|Main Hand|利き手|
ui.slot.off|보조손|Off Hand|もう片方の手|짧게 オフハンド
ui.slot.armor|갑옷|Armor|鎧|
ui.slot.neck|목|Neck|首|
ui.slot.belt|허리|Belt|腰|
ui.slot.quick|빠른 칸|Quick Slot|クイックスロット|
ui.slot.attune|조율 칸|Attunement Slots|同調枠|
ui.bag.quest_progress|{item} {n} / {max}|{item} {n} / {max}|{item} {n} / {max}|예: "고블린 이빨 3 / 5"
""")
sec(H8, "8.4 대화창", """
ui.dlg.retry_note|다시 시도 · 더 어렵다 · 태도가 한 단계 내려간다|Retry · Harder · Attitude drops one step|再挑戦・難しくなる・態度が一段階下がる|
ui.dlg.state|{attitude} · 경계 시간 멈춤|{attitude} · Timer paused|{attitude}・警戒時間停止|예: "경계 · 경계 시간 멈춤"
ui.dlg.give|주기|Give|渡す|주기 창
ui.dlg.ask_back|돌려받기|Ask for It Back|返してもらう|주기 창
ui.dlg.listen|[E] 대화 듣기|[E] Listen In|［E］会話を聞く|다른 플레이어의 대화를 10m 안에서 듣는다. 어깨 너머 카메라, 선택지는 흐리게(11 2.5절)
ui.dlg.talking|대화 중|Talking|会話中|대화하는 두 사람 머리 위 표시. 밖에서는 자막이 안 보인다
ui.dlg.view_lock|시선 고정|View Lock|視線固定|대화를 열거나 경비가 붙잡으면 시야가 상대에게 고정된다. 경비 앞에서는 Esc로 닫히지 않는다
""")
sec(H8, "8.5 관문, 매매, 매입소, 정산", """
ui.gate.enter|입장|Enter|入場|
ui.gate.buy_permit|허가증 사기|Buy Permit|許可証を買う|
ui.gate.coffer_after|낸 뒤 남는 금고|Coffer After Toll|支払い後の金庫|
ui.gate.wipe_fine|전멸하면 낼 벌금|Fine If Wiped|全滅時の罰金|
ui.gate.too_easy|쉽다 · XP가 적다|Easy · Less XP|楽・XP少なめ|
ui.gate.right_level|맞음|Right Level|適正|
ui.gate.coming_soon|곧 열린다|Coming Later|今後開放|업데이트 굴 회색 카드. EA 규칙상 약속처럼 보이지 않게
ui.trade.buy|사기|Buy|買う|
ui.trade.approve|승인|Approve|承認|
ui.trade.premium|{item}은(는) {pct}%|{item}: {pct}%|{item}は{pct}%|예: "홈 있는 아우렌 금화는 120%". KO 조사 처리 필요
ui.office.sell_all|전부 팔기|Sell All|すべて売る|
ui.office.sell_selected|골라 팔기|Sell Selected|選んで売る|
ui.office.haggle|흥정|Haggle|駆け引き|
ui.office.better_at_stall|좌판에서 더 쳐 줌|Pays More at the Stall|露店のほうが高値|
ui.tally.title|정산|Tally|精算|
ui.tally.brought|가져온 것|Brought Back|持ち帰った物|
ui.tally.lost|못 가져온 것|Left Behind|持ち帰れなかった物|
ui.tally.net|순이익|Net Profit|純利益|
ui.tally.next|다음 원정|Next Expedition|次の遠征|
ui.tally.result_return|귀환|Returned|帰還|
ui.tally.result_clear|종착점 클리어|Terminus Cleared|最奥部踏破|
""")
sec(H8, "8.6 직업 고르기, 레벨업, 귀환", """
ui.lv.confirm|확인|Confirm|決定|
ui.lv.retrain|바꾸기|Retrain|入れ替え|긴 휴식의 탭. 무기 기술, 준비 주문, 전투 방식, 신성한 직무, 기술 숙련
ui.lv.recommended|추천으로 고르기|Use Recommended|おすすめで決定|
ui.lv.roll_hd|히트 다이스 굴리기|Roll Hit Die|ヒット・ダイスを振る|
ui.lv.average|평균값|Take Average|平均値|
ui.lv.new_feature|새 특성|New Feature|新たな特徴|
ui.return.return|귀환|Return|帰還|
ui.return.cancel|취소|Cancel|キャンセル|
""")
sec(H8, "8.7 쓰러짐, 관전, 게임 오버, 엔딩, 기록", """
ui.down.roll_death|사망 내성 굴리기|Roll Death Save|死亡セーヴを振る|
ui.down.stable|안정 · {sec}초 뒤 일어난다|Stable · Up in {sec}s|安定・{sec}秒後に起き上がる|
ui.spec.watching|관전 중 · {name}|Spectating · {name}|観戦中・{name}|
ui.spec.returns|다음 원정에 돌아온다|Returns next expedition|次の遠征で戻る|
ui.party.dead|관전 중 · 다음 원정에 돌아옴|Spectating · Back next expedition|観戦中・次の遠征で復帰|파티 패널
ui.party.asleep|잠듦 · {time}|Asleep · {time}|睡眠中・{time}|연결 끊김
ui.end.game_over|게임 오버|Game Over|ゲームオーバー|
ui.end.bankrupt|파산 · 원정 {n}번|Bankrupt · Expedition {n}|破産・遠征{n}回目|
ui.end.jailed|감옥 · 원정 {n}번 · {name}의 {crime}|Jailed · Expedition {n} · {name}'s {crime}|投獄・遠征{n}回目・{name}の{crime}|예: "도윤의 폭행". EN 소유격 's 뒤 범죄명은 명사형(Assault)
ui.end.normal|노멀 엔딩|Normal Ending|ノーマルエンド|
ui.end.true|진 엔딩|True Ending|真エンド|KO 진 엔딩은 JA 真エンド에서 온 말이라 JA가 가장 자연스럽다
ui.end.normal_text|아우렌 왕을 쓰러뜨렸다.|The Auren King has fallen.|アウレン王を倒した。|
ui.end.true_title|갱의 주인|Master of the Mine|坑の主|진 엔딩 글과 기록 칭호
ui.end.view_records|기록 보기|View Records|記録を見る|
ui.rec.ending|결말|Ending|結末|
ui.rec.survived|버틴 원정 수|Expeditions Survived|生き延びた遠征数|
ui.rec.total|총 수익|Total Earnings|総収益|
ui.rec.best_exp|가장 많이 번 원정|Best Expedition|最も稼いだ遠征|
ui.rec.priciest|가장 비싸게 판 물건|Priciest Sale|最高値で売れた品|
ui.rec.termini|클리어한 종착점|Termini Cleared|踏破した最奥部|
ui.rec.max_level|최고 레벨|Highest Level|最高レベル|
ui.rec.deaths|죽은 횟수|Deaths|死亡回数|
ui.rec.max_noto|최고 악명|Peak Notoriety|最高悪名|
ui.crime.confirm|범죄다. 들키면 파티 전체가 책임진다.|This is a crime. If seen, the whole party pays.|これは犯罪だ。見つかればパーティー全員が責任を負う。|마을 범죄 확인 창
ui.crime.do|한다|Do It|やる|
ui.crime.stop|그만둔다|Never Mind|やめる|
ui.guard.no_funds|금고 부족|Coffer Too Low|金庫が足りない|
ui.guard.ends_run|런이 끝난다|Ends the Run|ランが終わる|감옥 선택지, 빨강
""")
sec(H8, "8.8 알림과 시스템 메시지", """
msg.item_get|{item} ×{n} 획득|{item} ×{n}|{item} ×{n} 入手|EN은 동사를 빼는 편이 짧고 자연스럽다
msg.coins|동전 +{amount}|Coins +{amount}|硬貨 +{amount}|예: "동전 +3sp"
msg.value_loss|−{amount} · {item}|−{amount} · {item}|−{amount}・{item}|예: "−3gp · 도자기 항아리". 마이너스는 U+2212, 글꼴에 있는지 확인
msg.value_loss_unknown|값이 떨어졌다 · {item}|Value lost · {item}|価値が下がった・{item}|
msg.value_loss_first|−2sp|−2sp|−2sp|첫 원정 고정 방의 예시. 숫자와 약어는 번역하지 않는다
msg.xp|+{xp} 파티 XP · {target} 처치 ({base} ÷ 4)|+{xp} Party XP · {target} slain ({base} ÷ 4)|+{xp} パーティーXP・{target}撃破（{base} ÷ 4）|
msg.notoriety|목격됨 · 악명 +{n} ({tier})|Witnessed · Notoriety +{n} ({tier})|目撃された・悪名 +{n}（{tier}）|
msg.quest_done|의뢰 완료 · {item} {n}개|Quest complete · {n} {item}|依頼達成・{item} ×{n}|EN은 복수형 처리가 필요하다(Goblin Teeth)
msg.inspiration|영감 +1 · 자연 20 ({n} / 4)|Inspiration +1 · Natural 20 ({n}/4)|インスピレーション +1・出目20（{n}/4）|
msg.vess_mercy|베스의 자비 · 다음 판정은 이점|Vess's Mercy · Next check has Advantage|ヴェスの慈悲・次の判定は有利|
msg.approve_req|{name}이(가) {item}({price})을(를) 사려 한다 · [E] 승인|{name} wants to buy {item} ({price}) · [E] Approve|{name}が{item}（{price}）を買おうとしている・［E］承認|KO 조사 자동 처리 필요. JA が는 이름과 상관없이 고정이라 편하다
msg.disconnected|{name}의 연결이 끊겼다 · 잠든 몸 {time}|{name} disconnected · Sleeping body {time}|{name}の接続が切れた・眠る体 {time}|
msg.joined_mid|1층 입구에서 합류 · 파티 레벨 {n}|Joined at the Floor 1 entrance · Party level {n}|第1層の入口から合流・パーティーレベル{n}|
msg.emergency_return|긴급 귀환|Emergency Return|緊急帰還|
msg.level_reached|레벨 {n} 달성. 긴 휴식 때 레벨업한다.|Level {n} reached. Level up at the next long rest.|レベル{n}に到達。次の大休憩でレベルアップする。|느낌표 쓰지 않는다
msg.setting_changed|{setting}: {value}|{setting}: {value}|{setting}：{value}|로비 설정 변경 알림
msg.breath_sub_far|[멀리서 들숨 소리]|[A distant inhale]|［遠くで息を吸う音］|숨 2분의 1. 자막
msg.breath_sub_louder|[들숨 소리가 커진다]|[The inhale grows louder]|［息を吸う音が大きくなる］|숨 4분의 1. 문서에 자막 문구는 없다(가안)
msg.breath_sub_wind|[바람이 안쪽으로 빨려 든다]|[Air rushes inward]|［風が奥へ吸い込まれていく］|숨 10초 전. 가안
""")
sec(H8, "8.9 처음 하는 동작 안내", """
tip.first_dark|어둡다. 빛을 들면 보이지만, 보이기도 한다.|Dark. Carry a light to see. And to be seen.|暗い。明かりを持てば見える。だが、見られもする。|
tip.crouch|C 길게: 숨기|Hold C: Hide|C長押し：隠れる|
tip.heavy|E 길게: 들기 · 왼쪽 클릭: 던지기|Hold E: Lift · Left Click: Throw|E長押し：持ち上げる・左クリック：投げる|
tip.take_all|[모두 담기] 한 번이면 비싼 것부터 담긴다.|[Take All] grabs the most valuable first.|［すべて取る］で高い物から順に取る。|
tip.fragile|부딪히면 값이 떨어진다.|Knocks cost value.|ぶつけると価値が下がる。|
tip.encumbered|무거우면 느리다. 느리면 도망칠 수 없다.|Heavy is slow. Slow can't run.|重ければ遅い。遅ければ逃げられない。|
tip.unknown_value|가방에서 감정하면 진짜 값을 안다.|Appraise it in the bag to learn its true value.|鞄で鑑定すれば本当の価値がわかる。|
tip.suspect|의심받고 있다. 아직 들키지는 않았다.|Under suspicion. Not caught yet.|怪しまれている。まだ見つかってはいない。|
tip.wary|Z: 무기 넣기 · E: 말 걸기|Z: Sheathe · E: Talk|Z：武器をしまう・E：話しかける|
tip.downed|E: 응급처치 · E 길게: 끌기|E: First Aid · Hold E: Drag|E：応急手当・E長押し：引きずる|
tip.reroll|영감이 있으면 다시 굴릴 수 있다.|Inspiration allows a reroll.|インスピレーションがあれば振り直せる。|
tip.breath|숨이 오기 전에 입구로 나오거나 종착점에서 귀환해야 산다.|Leave by the entrance or return from the Terminus before the Breath comes. Anyone left inside dies.|息が来る前に入口から出るか、最奥部から帰還しなければ死ぬ。|EN이 길다(폭 기준 약 1.9배)
ui.loot.take_all|모두 담기|Take All|すべて取る|상자, 시체, 선반, 관
""")
sec(H8, "8.10 자막 대사 (첫 안내)", """
vo.greta_first|"관문세는 금고에서 나가. 첫 굴은 품삯 굴. 들숨이 들리면 나와."|"The toll comes out of the coffer. Start with the Wage Pit. When it breathes in, get out."|「関銭は金庫から出すよ。最初は日銭穴。息を吸う音が聞こえたら出てきな。」|그레타 첫 안내. JA는 여관 女将 말투
vo.kobold_wary|"칼 내려. 내려. 아니면 함정."|"Blade down. Down. Or trap."|「刃、下ろせ。下ろせ。でないと、罠。」|코볼드 말투: 짧은 명사문
vo.kobold_trade|"산다. 판다. 싸게 안 판다."|"Buy. Sell. No cheap selling."|「買う。売る。安くは売らない。」|
vo.kobold_bribed|"좋은 쇠. 저쪽 바닥 밟지 마."|"Good iron. Don't step on that floor."|「いい鉄。あっちの床、踏むな。」|
vo.goblin_share|"숨에게 몫을 줘야 해. 안 주면 숨이 우리를 가져가."|"The Breath gets its share. If not, the Breath takes us."|「息に分け前をやる。やらないと、息がおれたちを持っていく。」|단서 5
""")
sec(H8, "8.11 캐릭터 만들기, 해금, 마차와 길, 전원 기절 (2026-12-05 추가)", """
cc.title|캐릭터 만들기|Character Creation|キャラクター作成|런 시작 화면 (13 §9.1). 직업, 종족, 배경 순서
cc.class|직업|Class|クラス|
cc.species|종족|Species|種族|SRD 5.2는 race 대신 species를 쓴다
cc.background|배경|Background|背景|
cc.origin_feat|출신 재주|Origin Feat|出自の特技?|SRD 5.2 새 용어. 게임 문자열과 같다
species.human|인간|Human|人間|
species.dwarf|드워프|Dwarf|ドワーフ|
species.halfling|하플링|Halfling|ハーフリング|
background.acolyte|시종|Acolyte|侍祭|
background.criminal|범죄자|Criminal|犯罪者|
background.sage|학자|Sage|賢者|
background.soldier|병사|Soldier|兵士|
feature.darkvision|암시야|Darkvision|暗視|이 게임은 3m 안 흐린 흑백 (02 §1.1). 상점 글은 "sees 3 m in grayscale"로 풀어 쓴다
meta.unlock|해금|Unlock|解放|
meta.locked|잠김|Locked|ロック中|
meta.challenge|도전 과제|Challenge|チャレンジ?|해금 조건을 말한다. Steam 도전 과제(Achievement, 実績)와 섞지 않는다
meta.guild_tally|조합 패|Guild Tally (복수 Guild Tallies)|組合の割符?|하르그 갱 광부 조합의 쪼갠 나무 품삯 패, 메타 화폐 (02 §1.4). JA 割符는 쪼개어 나눠 갖는 증표라 뜻이 맞다. UI가 좁으면 割符만. 대안 組合札?. EN 주의: 정산(Tally, 9장 3번)과 단어가 겹친다. 바꾸면 Wage Tally 또는 Tally Stick. 게임 문자열은 Guild Tally와 組合の割符를 쓴다
wagon.wagon|마차|the Wagon|荷馬車|덮개 짐마차, 파티의 로비 (15 §3.1)
wagon.bed|짐칸|Cargo Bed|荷台|게임 문자열과 같다
wagon.driver|마부|the Driver|御者|게임 문자열과 같다
wagon.thumbs_up|따봉 (레디)|Thumbs-up|サムズアップ?|상점 글은 풀어 쓴다: 親指を立てる
wagon.guard|짐칸 지킴이|Wagon Guard|荷台の番?|굴 입구 공터에 남는 사람
road.event|길 사건|Road Event|道中の出来事?|KO 이름부터 가안. 15 §3.1에 아직 없다(2026-12-05). 아래 일곱 줄도 같다
road.bandits|산적|Bandits|山賊|
road.checkpoint|남작의 검문소|the Baron's Checkpoint|男爵の検問所|
road.stranger|다친 나그네|Wounded Stranger|傷ついた旅人?|
road.wolves|늑대 떼|Wolves|狼の群れ|
road.race|경주|Race|競走?|상대(다른 파티의 마차 등)는 문서 대기
road.lost_wheel|빠진 바퀴|Lost Wheel|外れた車輪?|
road.driver_accident|마부의 사고|the Driver's Accident|御者の事故?|
down.all_down|전원 기절|All Down|全員気絶?|굴 안의 산 사람이 모두 동시에 쓰러짐 (15 §3.1-7)
down.hours_later|몇 시간 뒤|Hours later|数時間後|게임 문자열 str.scene.hours_later와 같다
npc.barons_men|남작의 사람들|the Baron's Men|男爵の手下?|전원 기절과 전멸 장면에서 몸과 짐을 거둬 가는 사람들. 대안 男爵の配下?
fee.rescue|구출비|Rescue Fee|救出料?|전원 기절 때 죽은 사람마다 1인 입장료 (15 §3.1-7, 초기값)
""")
