# 목격자가 걸어가야 경비가 안다: 오픈월드 사회 시스템 역기획

> 작성 2026-12-09 · 역기획서 · 기획 19 §5~§5.3과 20 §2.3, §2.4, §2.10, §2.11을 설계할 때 옆에 두고 본다. 이 문서는 그 문서들을 고치지 않는다.

아홉 게임을 겹쳐 보면 결론은 하나다. 잘 만든 사회 시스템은 **보기, 알리기, 알기를 세 단계로 나누고, 단계마다 NPC가 플레이어 눈앞에서 하는 행동 하나를 둔다.** GTA V는 범죄마다 목격이 필요한지, 전화가 필요한지를 데이터 칸으로 따로 적는다. RDR2는 목격자가 보안관에게 달려가야 신고가 된다. GTA VI는 경찰이 아는 사실 하나하나에 출처와 지우는 법을 붙였다. 반대로 시리즈마다 가장 큰 불만은 이 단계를 건너뛴 지름길에서 나왔다. 다 아는 경찰, 아무도 안 봤는데 붙는 현상금, 모두 도망쳐 텅 빈 거리, 몇 초 만에 잊는 경비가 그렇다. 19와 20은 이미 옳은 쪽에 서 있다. 어림으로 범인을 고르지 않고, 소식은 걸어서 퍼지고, 체포가 먼저다. 이 게임들보다 약하지 않으려면 다섯이 더 필요하다. **차고 빠지는 알아챔 게이지와 "살피러 간다" 문턱, 멀수록 좁아지는 시야와 방을 따라 재는 소리, 사건마다 자리 수가 정해진 상황 객체, 출처가 붙은 인상착의 기록, "목격자가 없으면 경비는 모른다"를 모든 범죄 경로에 거는 테스트**다. 마지막 것이 가장 싸고 가장 급하다. GTA VI가 출시 열하루 만에 고쳤다고 발표하고도 보고가 그치지 않은 버그가 바로 그것이다.

## 이 문서를 읽는 법

다룬 게임은 GTA V, GTA VI(2026-11-19 출시), Red Dead Redemption 2(RDR2, 온라인판은 RDO), Skyrim(조상인 Oblivion 포함), Kingdom Come: Deliverance 1과 2(KCD1, KCD2)다. 지각과 군중 기법은 Splinter Cell: Blacklist, The Last of Us(TLOU), Hitman(2016 이후), Watch Dogs 2(WD2)에서 가져왔다. 장은 게임이 아니라 시스템으로 나눈다. 각 장은 비교표, 칭찬과 불만, 가져올 것과 피할 것의 순서다. 마지막 12장이 우리 문서의 절마다 할 일을 모은다.

| 확실도 | 뜻 |
|---|---|
| **공** | 개발사 사람의 말, 개발자가 쓴 책의 장(Game AI Pro 2), 공식 패치 노트 |
| **파** | 게임 데이터에서 읽은 값. GTA V는 데이터마이닝 프로젝트, Skyrim은 Creation Kit(CK) 문서다. 값은 믿을 만하고, 값의 뜻은 읽은 사람의 해석이다. Skyrim 문서는 사이트가 자동 접근을 막아 검색 발췌로만 읽었다 |
| **가** | 위키, 공략, 리뷰, 개발 강연을 요약한 기사 |
| **소** | 포럼 일화, 검색 요약만 본 것, 출처끼리 어긋나는 것 |

GTA VI의 2022년 유출 영상과 그에 기댄 주장은 쓰지 않았다. KCD 위키, UESP, Fandom은 자동 접근을 막았다. 그래서 KCD의 벌금표와 값의 범위는 거의 비어 있다. 숫자는 모두 원 게임의 값이다. 우리에게 옮길 때는 `data/constants.yaml`의 초기값 후보로만 쓴다.

## 1. 지각: "봤다"는 1~2초 차오르는 게이지가 정한다

가장 잘 기록된 두 게임(Blacklist, TLOU)은 같은 꼴에 닿았다. **기하의 문**(모양 안, 몸이 충분히 보임, 빛을 받음)이 열리면 **게이지**가 차고, 닫히면 빠진다. 가득 차야 "봤다"다. 중간 문턱은 "살피러 간다"다. 오픈월드 셋은 이 계산을 감추거나(RDR2), 숫자 하나로 합치거나(Skyrim), 범죄 쪽 규칙으로 대신한다(GTA V).

### 게임별 비교

| 게임 | "봤다"를 정하는 방식 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|
| GTA V | 보행자 공통 감각 하나. 경찰만 따로 "즉시 발견" 거리가 있다. 어둠, 날씨 보정은 데이터에서 찾지 못했다 | 시야 60m, 주변시 5m, 청각 60m, 좌우 −90°~+90°, 중심 시선 60°. 경찰은 25m 안이면 즉시, 화면에 보이면 45m | 파 | [GTA5 지각](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/combat-and-perception.md), [GTA5 경찰](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/police-and-services.md) |
| GTA V | 범죄마다 목격이 필요한지 따로 적는다. 소리로 알 수 있는 범죄는 셋뿐이고 나머지는 눈으로 봐야 한다 | 범죄 42개 중 25개가 `MustBeWitnessed`. 들리는 범죄는 폭발, 총 쏘기, 사람 쏘기. `MaxDistanceToHear` 50m | 파 | [GTA5 수배](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/wanted-level-and-police.md) |
| RDR2 | 계산은 공개되지 않았다. 결과만 지도에 보인다. 흰 눈은 범죄를 봤지만 누군지 모르는 목격자, 빨간 눈은 알아본 목격자다 | 거리, 시야각, 어둠 보정 미공개 | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/) |
| Skyrim | 관찰자와 숨는 사람 한 쌍마다 점수를 낸다. 소리와 시각과 관찰자 기술을 더하고 거리 제곱으로 줄인 뒤 기술 차를 더한다. 시선이 막히면 소리가 줄어든다 | `−15 + (소리 + 시각 + 관찰자 기술) × (1 − d/2500)² + (관찰자 기술 − 숨는 사람 기술)`. `fSneakSoundLosMult` 0.3 | 파 | [UESP Muffled Movement](https://en.uesp.net/wiki/Skyrim:Muffled_Movement), [UESP Light Foot](https://en.uesp.net/wiki/Skyrim:Light_Foot) |
| Skyrim | 눈 아이콘 세 단계(의심, 수색, 발견). 단계가 바뀔 때마다 대사 종류가 따로 있다 | `NormalToAlert`, `AlertToCombat`, `CombatToLost`, `AlertToNormal`, `LostIdle` | 파 | [CK Detection Tab](https://ck.uesp.net/wiki/Detection_Tab) |
| KCD1·2 | 옷이 세 값을 정한다. Visibility는 보이는지, Noise는 들리는지, Conspicuousness는 들킨 뒤 알아보는지다. 색 있는 옷은 Visibility와 Conspicuousness를 함께 올린다. KCD2는 때가 쌓이면 냄새로 근처 NPC에게 존재를 알린다 | 값의 범위 미공개 | 가, 냄새는 공 | [Escorenews](https://escorenews.com/en/article/66212-how-stealth-and-conspicuousness-work-in-kingdom-come-deliverance-2-why-are-you-getting-wanted-or-arrested-by-guards-in-kcd2), [VideoGamer](https://www.videogamer.com/?p=129677), [PC Gamer](https://pcgamer.com/games/rpg/ugh-kingdom-come-deliverance-2-has-a-body-odour-broadcasting-system-where-your-stink-can-alert-nearby-npcs) |
| Blacklist | 문(모양 안, 몸의 뼈 8개 가운데 충분히 보임, 빛)이 열리면 타이머가 돈다. 자세마다 보여야 하는 뼈 수가 다르다. 모양은 앞의 짧은 원뿔, 멀어지며 넓어졌다 다시 좁아지는 "coffin" 상자, 옆의 주변시 셋이다. 거리, 밝기, NPC 상태가 타이머를 늘리고 줄인다. 중간에 "살피러 간다" 단계가 있다 | 모양 안이면 길어야 2초쯤. 각도, 문턱 비율 미공개 | 공 | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf) |
| Blacklist 소리 | 소리 거리를 직선이 아니라 방과 통로를 잇는 그래프(TEAS)로 잰다. 같은 방에서만 직선이다. 화면 밖에 있고 충분히 먼 NPC는 몇몇 사건을 절반 거리로만 듣는다 | ½ | 공 | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf) |
| TLOU | 시야각이 거리에 반비례한다. 가까우면 넓고 멀면 좁다. 보이는 프레임마다 타이머가 오르고, 안 보이면 내린다. 광선은 한 점이다. 은신 중에는 가슴, 전투가 시작되면 머리 | 문턱 보통 1~2초. 전투 중엔 훨씬 짧고, 한 번도 못 본 NPC는 훨씬 길다. 관절마다 가중치를 둔 합(문턱 60%)은 버렸다 | 공 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| Hitman | 시각과 청각 센서에 더해, 주기적으로 갱신되는 공유 "서비스"가 있다(47이 들켰나, 이 옷이 수상한가, 근처에서 시체가 나왔나). 얼굴을 돌리면 의심이 풀리고, 거울로도 보이고, 군중과 수풀이 가린다 | 미공개 | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |

### 칭찬과 불만

Blacklist의 Martin Walsh는 정확한 시뮬레이션보다 **플레이어가 "저 NPC가 나를 볼 수 있다"고 믿는 것이 이겨야 한다**고 적었다. 크리에이티브 디렉터가 이유 없이 들켰다고 불평하자 팀은 자유 카메라로 그를 들은 NPC의 자리를 보여 줬다. 탐지는 옳았다. 그래도 설계를 바꿨다. 플레이어는 자유 카메라를 쓸 수 없다. 화면 밖의 먼 NPC가 듣는 거리를 절반으로 줄이자 불평이 그쳤다 ([Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf)). 같은 글은 굳은 모서리를 대가로 인정한다. 모양에서 1cm 밖이면 절대 못 보고, 1cm 안이면 2초 안에 본다.

TLOU는 처음에 단순한 원뿔을 썼다. 시험해 보니 바로 옆의 플레이어는 못 보고 먼 플레이어는 봤다. 그래서 각을 거리에 반비례하게 바꿨다. 관절마다 광선을 쏘는 방식도 해 봤다. 손끝만 보여도 들키는 일은 사라졌지만, 플레이어는 어느 엄폐가 안전한지 짐작하지 못했다. 그래서 한 점으로 돌아갔다 ([McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)).

GTA는 다른 쪽 불만을 들었다. GTA IV는 반경 안이면 경찰이 위치를 알았고, GTA V의 시야 원뿔은 그것을 고친 것으로 받아들여졌다 ([NeoGAF](https://www.neogaf.com/threads/any-word-on-gta-v-wanted-level-has-r-changed-it-or-is-it-the-same-as-gta-iv.628271/)). 그래도 모더들은 GTA V에서 소음기 총과 주먹질이 벽 너머 사람을 깨운다며 거리를 줄였다 ([FTFR](https://www.gta5-mods.com/misc/fine-tuned-felony-response-lite-v3-1)). Oblivion 시절부터 Bethesda 게임의 플레이어는 "경비가 다 안다"와 "경비가 다 잔다"로 갈렸다 ([Steam](https://steamcommunity.com/app/22330/discussions/0/142261027575968380)). 특기 몇 개면 적 사이를 투명인간처럼 걷는다는 말도 있다 ([STEP](https://stepmodifications.org/forum/topic/14624-realistic-ai-detection-se-by-olivierdoorenbos/)). 상인 머리에 양동이를 씌우고 터는 요령은 의도한 것이 아니다. 물리 물체와 시선 검사가 우연히 겹친 결과이고, 언론은 이것을 창발의 예로 칭찬했다 ([PC Gamer](https://www.pcgamer.com/tragic-skyrims-ultra-sneaky-bucket-trick-doesnt-work-in-starfield/)). KCD2 공략은 Conspicuousness가 숨는 데는 거의 상관없고 들킨 뒤 알아보는 데만 중요하다고 정리한다 ([Escorenews](https://escorenews.com/en/article/66212-how-stealth-and-conspicuousness-work-in-kingdom-come-deliverance-2-why-are-you-getting-wanted-or-arrested-by-guards-in-kcd2)).

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **문과 게이지를 나눈다.** 모양, 광선, 빛이 문을 연다. 게이지는 문이 열린 동안 차고 닫히면 빠진다. 가득 차면 "봤다", 중간 문턱이면 "살피러 간다" | Blacklist, TLOU | 19 §5.2의 고정 시간(앞 0.3초, 옆 1초)을 게이지가 가득 차는 시간으로 바꾼다. 중간 문턱은 `?`와 "있었음"이다 |
| **멀수록 좁은 시야.** 원뿔은 멀수록 옆으로 넓어져 먼 옆의 것까지 본다. 그래서 두 스튜디오가 버렸다 | Blacklist(coffin), TLOU(각이 거리에 반비례) | 19 §5.2의 "앞 120도"를 거리마다 좁힌다 |
| **예측할 수 있는 광선.** 점이 적고 뜻이 분명해야 플레이어가 제 화면에서 짐작한다 | TLOU | 머리, 가슴, 손 셋은 뜻이 나뉘어 있어 괜찮다. 가중 합으로 섞지 않는다 |
| **보이기와 알아보기를 나눈다** | KCD(Visibility와 Conspicuousness), RDR2(흰 눈과 빨간 눈) | 19 §5.2의 "범행은 손, 누구인지는 머리나 가슴"과 같은 틀이다 |
| **소리 거리를 방으로 잰다** | Blacklist(TEAS) | 문 하나, 벽 하나가 줄이는 값을 둔다 |
| **시선이 막힌 소리는 약하다** | Skyrim(×0.3) | 닫힌 문 너머의 발소리 |
| **소리로 알 수 있는 범죄를 정해 둔다** | GTA V(셋, 50m) | 나머지 범죄는 반드시 눈이다 |
| **바뀐 물건이 사건이 된다.** 문, 창, 불이 마지막으로 안 상태와 다르면 수명이 있는 사건을 만든다. Walsh는 가장 싼 승리라고 했다 | Blacklist | 19 §3.2(치우기), §9(해골이 열린 문을 본다) |
| **알아챔을 몸으로 보인다.** 고개 → 멈추고 둘러보기 → 혼잣말. 혼잣말은 처음 몇 번만 구체적이고 그 뒤로는 일반적이다 | Blacklist | 19 §5.2의 "고개가 확 돌고 0.3초 멈춘다" |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 카메라 기준 판정. 화면에 보이면 경찰이 45m에서 안다 | GTA V | 4인이라 화면이 넷이다. NPC 하나와 플레이어 하나마다 잰다 |
| 거리만 보는 소리 | GTA V | 방 그래프 |
| 기술 값 하나가 빛과 소리를 모두 이김 | Skyrim | 은신 값은 차오르는 속도만 바꾼다. 빛, 자세, 가림을 이기지 못한다 |
| 우연한 광선 가림(양동이) | Skyrim | 눈을 가리는 짓을 일부러 넣을지 정한다. 넣으면 규칙으로, 아니면 막는다 |
| 굳은 모서리 | Blacklist | 옆에 느리게 차는 띠를 둔다. 우리의 "옆 1초"가 그것이다 |
| 아무도 못 보는 NPC에게 들킴 | Blacklist | 화면 밖 감쇠는 "어느 플레이어도 그 NPC를 못 볼 때"만 쓴다 |

## 2. 목격과 신고: 신고는 몸이 날라야 하고, 그 길이 놀이가 된다

보기와 알기 사이에 **보이고 끊을 수 있는 행동** 하나가 있느냐가 갈림길이다. RDR2의 달려가는 목격자, GTA V의 전화, KCD2의 경비에게 뛰는 시민이 그 행동이다. Skyrim은 이것을 타이머로 대신했고, 그래서 신고가 추격이 아니라 시계와의 경주가 됐다.

### 게임별 비교

| 게임 | 본 것이 법에 닿는 길 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|
| GTA V | 목격이 필요한 범죄는 대개 유효한 목격자가 본 순간 기록된다. 다섯(총 쏘기, 차 훔치기, 탈것 훔치기, 시체에서 차 빼앗기, 시비)은 목격자가 전화해야 별이 뜬다. 경찰을 상대로 한 범죄 대부분은 목격이 필요 없다 | 전화가 필요한 범죄 5개(`MustNotifyLawEnforcement`). 목격이 필요 없는 범죄 17개. 전화 시간 미공개 | 파 | [GTA5 수배](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/wanted-level-and-police.md) |
| GTA V | 충격 사건마다 경찰을 부를 수 있는지(`CanCallPolice`)가 따로 있다. `Player`와 `Animal` 유형은 목격하지 못한다 | 총격, 총소리, 폭발, 불은 부른다. 차 사고, 시체, 보이는 무기, 주먹 싸움은 안 부른다 | 파 | [GTA5 사건](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/perception-and-events.md) |
| GTA VI | 누가 보거나 경보가 울려야 경찰이 온다. 상점 CCTV가 강도를 녹화하고, 어떤 차에는 추적기가 있다. 목격자는 생김새와 혼자였는지 둘이었는지 말한다 | 미공개 | 공(원칙), 가(세부) | [SVG](https://www.svg.com/2246084/gta-6-wanted-system-explained-rockstar/), [Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842), [ViceVaulted](https://www.vicevaulted.com/d/gta6-police-description-disguises-split-up) |
| RDR2 | 목격자가 보안관에게 닿아야 "신고됨"이다. 가는 길에 다가가 위협하면 확률로 입을 다물고, 총을 겨누거나 경고 사격을 해도 된다. 죽일 수도 있지만 그것을 또 누가 보면 더 무거워진다. 보안관이 현장을 직접 보면 신고 없이 "조사 중"이 된다 | 달리는 시간, 위협 성공률 미공개 | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/), [Twinfinite](https://twinfinite.net/guides/red-dead-redemption-2-intimidate-witness-how/) |
| RDR2 | 범행 뒤 현장 근처에서 플레이어를 본 사람도 목격자로 친다 | — | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/) |
| Skyrim | 범죄는 기록 하나다. 범인, 피해자, 세력, 종류, 목격자 목록, 지난 시간을 가진다. 신고는 걸음이 아니라 타이머다. 타이머가 끝나기 전, 그리고 체포에 저항하기 전에 목격자를 모두 죽이면 현상금이 지워진다. 아이는 가까운 어른에게 알리고, 동물도 목격자다 | `fKillWitnessesTimer` 기본값 미확인 | 파 | [UESP Crime](https://en.uesp.net/wiki/Skyrim:Crime), [UESP Save](https://en.uesp.net/wiki/Skyrim_Mod:Save_File_Format/Process_Lists) |
| Skyrim | 새는 곳이 셋이다. 위키는 목격자가 없어도 경비가 알 수 있다고 적는다. 이미 수색 중인 경비는 못 본 범죄도 신고한다(모드가 고친 바닐라 버그). 도둑질이나 살인 뒤에는 들켰든 안 들켰든 청부 깡패 셋이 올 수 있다 | Crime Gold에 걸린 퀘스트는 범행 약 20초 뒤 시작 | 파·가 | [UESP Crime](https://en.uesp.net/wiki/Skyrim:Crime), [Stealth Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/195418), [Hired Thugs](https://en.uesp.net/wiki/Skyrim:Revenge,_Hired_Thugs), [CK OnStoryCrimeGold](https://ck.uesp.net/wiki/OnStoryCrimeGold_-_Quest) |
| KCD1·2 | 본 NPC는 덤비거나 가까운 경비에게 뛴다. 어느 쪽인지는 그 NPC의 값, 플레이어의 값, 생김새, 평판이 정한다. 경비가 오기 전에 떠나면 그 마을 사람들이 전보다 경계한다 | — | 공(2차 보도), 가 | [80.lv](https://80.lv/articles/kingdom-come-deliverance-2-brings-reactive-world-more-ethnicities), [Fextralife KCD](https://kingdomcomedeliverance.wiki.fextralife.com/Crime+System) |
| KCD2 | 녹음한 대사의 절반쯤이 이야기가 아니라 반응이다. 훔치기, 들어가면 안 될 곳, 시체를 찾음, 상자가 빈 것을 앎이 들어 있다. 무엇을 가져갔느냐에 따라 반응이 다르다 | 약 절반 | 공 | [Wccftech](https://wccftech.com/kingdom-come-deliverance-2-qa-half-of-the-voiced-lines-arent-related-to-the-story-at-all/) |
| TLOU | NPC가 플레이어를 실제로 보면 위치와 시각을 담은 기록을 만들어 다른 NPC에게 알린다. 아무도 못 보면 믿는 위치는 바뀌지 않는다 | — | 공 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| Hitman | 시체 서비스가 근처 사람에게 최근 여기서 시체가 나왔다고 알린다. 서비스는 주기적으로만 갱신되어 낡고, 플레이어가 그 틈을 이용한다 | — | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |
| WD2 | 임무 구역의 시민은 경비와 같은 인지 체계를 쓰고 수상한 것을 경비에게 알린다 | — | 가 | [Thompson, WD2](https://www.gamedeveloper.com/design/how-spreadsheets-power-civilian-ai-in-watch-dogs-2) |

### 칭찬과 불만

GTA VI의 Rob Nelson은 어디서 왔는지 모를 수배를 원하지 않았다고 말했다. 바탕은 RDR2다. RDR2에서는 못 본 범죄가 신고되지 않았고, 목격자가 경찰에게 방향을 알려 줄 수 있었다. 그는 원칙을 두 문장으로 줄였다. "Somebody has to see it. Somebody has to call it in." ([GamesBeat](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/)). 그런데 출시 열하루 뒤인 11월 30일 패치 1.003이 목격자 없이 수배가 붙는 문제를 고쳤다고 적었고, 그 뒤에도 같은 보고가 남았다 ([MP1st](https://mp1st.com/title-updates-and-patches/gta-6-update-1-003-released-on-november-30), [Consolyte](https://consolyte.gg/articles/gta-6-patch-1-003-what-it-fixed-next-update-status)). 원칙이 분명해도 스크립트 어딘가에 남은 직접 신고 경로 하나가 신뢰를 깬다.

GTA V에는 목격과 신고를 강제하는 모드가 여럿 있다. 바닐라가 너무 자동이라고 느낀 사람이 많다는 뜻이다. 동네 주먹다짐에 경찰이 오는 것도 대표 불만이었다 ([Crime Witness](https://www.gta5-mods.com/scripts/crime-witness), [FTFR](https://www.gta5-mods.com/misc/fine-tuned-felony-response-lite-v3-1)). KCD2 포럼에서는 아무도 못 봤는데 게임이 마법처럼 안다는 글이 되풀이된다. 같은 글타래에 목격자가 없으면 범인도 없다는 반론도 있다 ([Steam](https://steamcommunity.com/app/1771300/discussions/0/601896014188674927/?ctp=4)). Skyrim의 인기 범죄 모드들은 하나하나 바닐라가 새는 곳을 막는다. Living Reputation은 아이, 동물, 동료를 목격자에서 뺀다. Stealth Fixes는 수색 중인 경비가 못 본 범죄를 신고하지 못하게 한다 ([Living Reputation](https://www.nexusmods.com/skyrimspecialedition/mods/198143), [Stealth Fixes](https://www.nexusmods.com/skyrimspecialedition/mods/195418)). Witness Indicator 같은 모드는 누가 목격자인지 보여 준다. 플레이어가 그것을 보고 싶어 한다는 뜻이다 ([Witness Indicator](https://www.nexusmods.com/skyrimspecialedition/mods/177592)). RDR2에서는 2026년에 "숨은 3층 기억"이 있다는 글이 퍼졌다. 실제 장치는 수배 계량 하나였다. 플레이어가 없는 기억을 지어낼 만큼 세상이 살아 보였다는 뜻이다 ([Shazoo](https://shazoo.ru/2026/07/18/187421/igroki-sporiat-o-skrytoi-sisteme-pamiati-v-rdr2-no-ee-mexanika-proshhe-legendy)).

공통된 결론이 있다. 플레이어가 "누가 봤고 어떻게 알렸나"를 따라갈 수 있으면 벌은 받아들여지고 이야깃거리가 된다. 따라갈 수 없으면 같은 벌이 버그로 읽힌다.

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **신고는 몸이 나른다.** 보기와 알기 사이에 보이고 끊을 수 있는 행동 하나 | RDR2(달려가기), GTA V(전화), KCD2(경비에게 뛰기) | 19 §5와 20 §2.4, §2.10에 이미 있다. 20 §2.3의 "꽥"도 이 틀로 맞춘다(12장) |
| **목격자는 성격대로 덤비거나 뛴다** | KCD2 | 19 §4.1의 용기와 양심 |
| **범죄는 목격자 목록을 가진 기록이다** | Skyrim | 목격자마다 본 것의 사본을 가진다. 누가, 무엇을, 어디서, 언제, 얼마나 확실히 |
| **사실에 출처를 붙인다.** "직접 봄"과 "X에게 들음" | TLOU(위치와 시각 기록) | 경비는 "직접 봄"이나 "목격자에게 직접 들음"으로만 움직인다. 19 §5.2와 같다 |
| **범죄마다 칸을 둔다.** 목격이 필요한가, 소리로 알 수 있나, 신고가 필요한가 | GTA V(`crimeinformation.meta`) | `disturbance.acts`의 열로 둔다 |
| **사람이 아닌 목격자** | GTA VI(경보, CCTV) | 나팔과 종이다. 소리는 "어디"만 나른다(12장) |
| **피해자 목록을 데이터로** | KCD2 1.4(산적이 피해자에서 빠짐) | 누가 피해자가 될 수 있는지 표로 정한다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 피해자가 곧 법이라 목격이 필요 없음 | GTA V(경찰 상대 범죄 17개) | 피해자도 봤을 때만 안다. 뒤에서 맞은 경비는 누가 쳤는지 모른다 |
| 수색 중이면 다 안다 | Skyrim | 경계 상태는 앎을 늘리지 않는다 |
| 목격 없는 보복 | Skyrim(청부 깡패) | 보복은 실제로 본 NPC에게서만 나온다 |
| 근처에 있던 사람이 목격자 | RDR2 | 19 §5.2의 "있었음"이다. `?`로 다가갈 뿐이다 |
| 주기적으로 갱신되는 공유 지식 | Hitman | NPC마다 사실을 가진다 |
| 목격자 죽이기가 정답 | Skyrim, KCD | 죽이는 것도 범행이다. 다른 막는 법(붙잡기, 던져서 홀리기)이 더 싸야 한다 |
| 남아 있는 직접 신고 경로 | GTA VI 1.003 | 모든 범죄 경로에 "목격자 없음 → 경비는 모름" 테스트 |

## 3. 범죄 기록과 수배: 쫓기는 상태와 남는 빚을 나눈다

수배는 두 일을 한다. 지금의 추격을 만들고, 범죄를 나중까지 남긴다. RDR2는 이 둘을 두 숫자로 나눴다. 쫓김(Wanted)은 짧고 공간적이며 벗어날 수 있다. 현상금(bounty)은 길고 지역적이며 갚을 수 있다. GTA V는 쫓김만 있고, Skyrim은 빚만 숫자로 있다.

### 게임별 비교

| 게임 | 쫓기는 상태 | 남는 것 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|---|
| GTA V | 숨은 범죄 점수가 별 1~5가 된다. 끝나려면 시야를 벗어나고, 별마다 다른 반경을 벗어나고, 숨은 채 정해진 시간을 버텨야 한다. 그 뒤 9초 "가석방" | 없다. 별이 꺼지면 끝 | 별 문턱 50/180/550/1,200/3,800점. 반경 145/227.5/340/510/850m. 숨는 시간 30/37.5/45/56.25/82.5초 | 파 | [GTAMods](https://gtamods.com/wiki/Dispatch.meta), [GTA5 경찰](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/police-and-services.md) |
| GTA V 수색 | 마지막으로 본 자리가 중심이다. 걸어서 찾는 경찰은 작은 반경을 넓히고, 차와 헬기는 큰 반경을 좁힌다 | — | 도보 0~15초, 반경 3→7m. 차 0~60초, 100→15m. 헬기 0~120초, 150→50m | 파 | [GTA5 경찰](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/police-and-services.md) |
| GTA V 증원 | 시야 밖 출동 지점에서 시간마다 온다 | — | 20~30초(느림), 10~20초(보통, 빠름). 사건에서 약 250m. 카메라 125m 안의 보이는 지점은 피한다 | 파 | [GTA5 경찰](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/police-and-services.md) |
| GTA VI | 별 6개. 별의 색이 경찰의 앎을 보여 준다. 흰색 채움은 보고 있음, 흰색 깜빡임은 놓침, 빨강은 현장 근처지만 위치를 모름, 속 빈 별은 범죄는 알지만 생김새를 모름. 경찰은 미니맵에 안 보인다. 수배된 곳에 돌아가면 다시 오른다 | heat(10장). Criminal Profile: 민간인을 마구 죽이는 버릇이 평판을 바꾼다. 임무 중 범죄는 벌하지 않는다 | 수치 미공개 | 공·가 | [Engadget](https://www.engadget.com/2322564/gta-6-wanted-level-star-system-details/), [SVG](https://www.svg.com/2246084/gta-6-wanted-system-explained-rockstar/), [GamesBeat](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/) |
| RDR2 | 신고됨 → 조사 → 미확인 용의자(Unknown Suspect) → 신원 확인 → 현상금. 빨간 원을 벗어나면 계량이 빨강에서 회색으로 빠진다 | 주(州)마다 현상금. 우체국에서 낸다. 안 내면 현상금 사냥꾼. 같은 마을에서 거듭하면 Dead or Alive(보자마자 쏨). 짧은 시간에 여러 번이면 봉쇄(가게와 집이 닫힘) | 사냥꾼은 게임 시간 12시간 뒤부터. 봉쇄는 60분에 12번, 약 6시간(커뮤니티 한 곳) | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/) |
| Skyrim | 수색과 전투 놓침 타이머 | 지역(hold)마다 현상금 숫자. 다른 지역 경비는 모른 척한다 | 폭행 40, 살인 1000, 소매치기 25, 절도는 물건 값의 절반, 무단 침입 5, 말 도둑 50, 탈옥 100. 1000이 넘으면 징수인이 20%를 더 받으러 온다 | 가 | [Fextralife](https://skyrim.wiki.fextralife.com/Crime) |
| KCD2 | 지도에 빨간 감옥문 아이콘. 경비가 보면 공격한다. 무거운 죄일수록 경비가 오래 쫓는다 | 수배는 대개 게임 시간 며칠이면 풀린다. 평판은 더 오래 간다. 칼(pillory), 매질, 낙인, 처형 | 도둑질 벌금 60그로셴 또는 감옥 18시간(검색 발췌). 류트 하나로 2,000그로셴 빚이 된 기사 | 가·소 | [GamerBlurb](https://gamerblurb.com/articles/wanted-status-and-crime-explained-kcd2-kingdom-come-deliverance-2), [TheGamer](https://www.thegamer.com/kingdom-come-deliverance-2-crimes-punishment-guide/), [Fandom](https://kingdom-come-deliverance.fandom.com/wiki/Crime), [GamesRadar](https://gamesradar.com/games/rpg/i-underestimated-kingdom-come-deliverance-2-and-now-ive-got-to-find-2-000-groschen-or-live-as-a-criminal-forever-all-because-of-a-stupid-lute) |

### 칭찬과 불만

공략들은 GTA V의 수배를 시야로 설명한다. 경찰이 보는 동안 별이 남고, 시선을 끊으면 별이 깜빡인다 ([allthings.how](https://allthings.how/gta-5-how-to-lose-cops-without-cheats/)). 읽히니까 도망이 놀이가 된다. 반면 한 모더는 GTA V 경찰이 무전도 없이 서로 다 아는 육감을 가졌다고 비판했다. 그의 모드는 숨은 플레이어에게 한 명만 다가가고 나머지는 마지막 자리를 확인하게 바꿨다 ([FTFR](https://www.gta5-mods.com/misc/fine-tuned-felony-response-lite-v3-1)). GTA Online에서는 차만 바꾸면 경찰이 시야 안에서도 놓친다는 불만이 나왔다 ([GameFAQs](https://gamefaqs.gamespot.com/boards/733724-grand-theft-auto-online/67437427?page=2)). GTA VI 리뷰는 경찰이 훨씬 똑똑해졌다고 칭찬했고, 다친 경찰이 물러서는 것도 짚었다 ([Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842)). Nelson은 사고를 너무 세게 벌하지 않으려 했다고 말했다 ([GamesBeat](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/)).

KCD2는 벌이 이야기를 만든다. 기자들이 낙인 찍혀 몇 시간째 따돌림당한 이야기, 류트 하나로 2,000그로셴을 갚아야 하는 이야기를 1인칭 기사로 썼다 ([PC Gamer](https://www.pcgamer.com/games/rpg/i-messed-up-so-bad-in-kingdom-come-deliverance-2-that-i-was-literally-branded-a-criminal-and-hours-later-im-still-shunned-by-society/), [GamesRadar](https://gamesradar.com/games/rpg/i-underestimated-kingdom-come-deliverance-2-and-now-ive-got-to-find-2-000-groschen-or-live-as-a-criminal-forever-all-because-of-a-stupid-lute)). 불만은 상태가 깨끗하게 풀리지 않는 데서 나온다. 벌금을 냈는데 다시 생긴 경비가 공격했다는 글이 있다 ([Steam](https://steamcommunity.com/app/1771300/discussions/0/601896014188674927/?ctp=6)). 범행 전 저장을 불러도 죄가 남는 문제는 핫픽스 1.5.2에서 고쳤다 ([DSOGaming](https://www.dsogaming.com/patches/kingdom-come-deliverance-2-hotfix-1-5-2-released-full-patch-notes/)).

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **쫓김과 빚을 나눈다** | RDR2 | 소굴의 "빚"은 개인 현상금이 아니라 장소의 경계(검문 단계)와 개인의 원수다. 20 §2.5, §2.10에 이미 있다 |
| **쫓김의 끝을 문 몇 개로.** 시야 밖 → 반경 밖 → 숨은 시간 → 짧은 유예 | GTA V | 20 §2.11의 "20초 뒤지고 나가는 길을 지킨다"에 짧은 유예를 더한다 |
| **수색은 마지막 본 자리에서 시간에 따라 넓힌다** | GTA V(도보 3→7m, 15초) | 걸어서 찾는 고블린 |
| **앎의 상태를 보인다** | GTA VI(별 색) | 화면 글자 대신 몸이다. 궁수가 섬은 보고 있음, 두리번은 놓침, 짧은 나팔은 끝 |
| **거듭하면 단계가 오른다** | RDR2(Dead or Alive, 봉쇄) | 신고 수 → 검문 단계(20 §2.10) |
| **사고가 아니라 버릇을 벌한다** | GTA VI(Criminal Profile) | 4인 물리 게임은 사고가 끊이지 않는다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 숨은 점수 | GTA V(범죄 점수는 실행 파일 안에 있다) | 20 §2.10의 "숨은 숫자는 없다"를 지킨다 |
| 안 보이는 곳에서 생기는 증원과 사냥꾼 | GTA V, RDR2 | 증원은 플레이어가 볼 수 있는 문과 초소에서 온다 |
| 모든 단위가 한 상태를 바로 나눠 가짐 | GTA V | 앎은 외침, 달리기, 나팔로 시간을 들여 퍼진다 |
| 기간이 안 읽히는 벌 | KCD2(낙인) | 벌마다 보이는 끝이나 보이는 출구 |
| 풀리지 않는 상태 | KCD2 | 호스트 넘기기와 불러오기에서도 범죄 상태가 같아야 한다 |

## 4. 경비와 체포: 체포가 먼저이고, 거부는 한눈에 읽히는 사건 하나다

Skyrim의 범죄 세력 데이터에는 우리 20 §2.11과 같은 꼴이 이미 있다. Arrest 깃발은 말을 먼저 걸게 하고, Attack on Sight 깃발은 보자마자 칼을 뽑게 한다. 저항이 하나를 다른 하나로 뒤집는다. 빠진 것은 그 사이의 보이는 경고다.

### 게임별 비교

| 게임 | 말이 먼저냐 칼이 먼저냐 | 플레이어가 고를 것 | 거부하면 | 확실도 | 출처 |
|---|---|---|---|---|---|
| Skyrim | 깃발 둘. Arrest만 켜면 늘 체포부터, Attack on Sight는 현상금이 "충분히 크면" 보자마자 공격. 그 문턱이 1000이라는 말은 근거가 약하다. Oblivion 예시는 500이고, 재구현 프로젝트도 출처를 못 찾았다 | 낸다. 감옥(현상금 700 이상이면 최대 7일, 기술 진척을 잃음). 설득(100 이하, 경비마다 따로). 뇌물(도둑 길드). Thane 선언(3000 미만을 지움) | 경비와 책임감 높은 주변 NPC가 적이 된다. 무기를 넣으면 평판에 따라 멈출 수 있지만 체포는 된다 | 파·가 | [CK 범죄 세력](https://skyrimck.uesp.net/wiki/Creating_a_Custom_Crime_Faction), [Fextralife](https://skyrim.wiki.fextralife.com/Crime), [OpenSky](https://github.com/jjgroenendijk/opensky/pull/576) |
| RDR2 | 무단 침입은 경비가 경고하고, 머물면 쏜다 | 항복하면 감옥에 가고 현상금이 지워지지만 일부를 뗀다 | 저항하면 현상금이 오른다 | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/) |
| KCD2 | 경비가 아무 때나 세워 몸을 뒤진다. 목격은 필요 없다 | 벌금, 말솜씨(Speech) 판정, 벌 받기, 도망. 판정에 지고 가벼운 죄면 칼(pillory) | 경비와 일부 시민이 보자마자 공격한다. 그 마을에서 나중에도 알아본다. 경비를 죽이면 더 무거운 죄 | 가 | [TheGamer](https://www.thegamer.com/kingdom-come-deliverance-2-crimes-punishment-guide/) |
| GTA VI | 총을 겨누면 NPC가 맞쏘거나, 대치하거나, 항복한다. 화를 잘 내는 성격은 의도한 것이다 | — | — | 공 | [GamesBeat](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/) |
| TLOU | 조정자가 역할을 나눈다. 쏘는 놈은 한 번에 한 명이면 되고 나머지는 엄폐하거나 돌아 들어간다 | — | — | 공 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| Hitman | 가장 가까운 경비가 혼자 먼저 확인하고, 못 찾으면 나머지가 흩어진다 | — | — | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |

### 칭찬과 불만

Skyrim의 경비는 말을 걸거나 싸운다. 경고 사격 같은 중간 단계가 없다. 무기를 넣는 것이 유일한 진정이고 그마저 평판을 탄다 ([Fextralife](https://skyrim.wiki.fextralife.com/Crime)). 큰 범죄 모드는 사소한 죄를 무시하는 문턱을 더했다 ([Crime Overhaul](https://www.nexusmods.com/skyrim/mods/71531)). Skyrim의 중립 NPC는 빗나간 주문이나 화살 한 번에 적이 된다. 그래서 우호 사격을 막는 모드가 따로 있다 ([Nexus](https://www.nexusmods.com/skyrimspecialedition/mods/41764)). 엔진에는 이미 허용 횟수가 있다. 친구는 싸움 중 3번, 싸움 밖 0번을 참는다 ([CK Friendly Fire](https://ck.uesp.net/wiki/Friendly_Fire)).

KCD2 공략은 자수하기 전에 값진 것과 장물부터 숨기라고 권한다 ([GamerBlurb](https://gamerblurb.com/articles/wanted-status-and-crime-explained-kcd2-kingdom-come-deliverance-2)). 벌금보다 몰수가 진짜 값이라는 뜻이다. 패치 1.4 전까지는 산적을 털거나 죽여도 범죄였다 ([MP1st](https://mp1st.com/title-updates-and-patches/kingdom-come-deliverance-update-1-040-sept-9-hundreds-improvements-patch-1-4)). GTA V에서는 동네 주먹다짐에 경찰이 오는 것이 대표 불만이었다 ([FTFR](https://www.gta5-mods.com/misc/fine-tuned-felony-response-lite-v3-1)).

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **체포는 켜고, 보자마자 공격은 끈다.** 거부가 전투로 뒤집는다 | Skyrim 깃발 | 20 §2.11의 두 단계와 같다 |
| **경고가 보인다.** 말 → 다가옴 → 행동 | RDR2(경고 뒤 사격) | 올가미 돌리기와 3초. 19 §8의 세 걸음 |
| **항복이 진짜 출구다** | RDR2, Skyrim(무기 넣기) | 20 §2.11의 "무기를 넣고 손을 들면 체포로" |
| **몰수가 진짜 값이다** | KCD | 20 §2.3의 다섯 칸 몰수 |
| **사실은 함께, 너그러움은 따로** | Skyrim(경비마다 설득) | 19 §6.1의 사이는 사람마다 |
| **사소한 일의 문턱** | Crime Overhaul, GTA V 불만 | 친구끼리 차기와 빗맞음은 체포 거리가 아니다 |
| **우호 사격 허용 횟수** | Skyrim `iFriendHitCombatAllowed` 3, `iFriendHitNonCombatAllowed` 0, `iAllyHitCombatAllowed` 1000, `iAllyHitNonCombatAllowed` 3 | 4인 물리 휘두르기는 빗맞음이 늘 있다. 고블린마다 작은 허용치를 둔다 |
| **역할을 나눈 체포** | TLOU, Hitman | 묶는 놈 하나, 옆에 서는 놈 하나(20 §2.11) |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 말 아니면 칼, 중간이 없음 | Skyrim | 3초 유예와 몸짓 |
| 너무 큰 경보 반경 | Skyrim(모드들이 줄였다) | 소식은 걸어서 |
| 중립 NPC의 허용 0 | Skyrim | 허용치 |
| 숨은 피해자 목록 | KCD2(산적) | 표 |

## 5. 장물과 몸수색: 물건이 증거면 누명이 생기지 않는다

KCD의 무작위 몸수색은 앎이 아니라 **주머니 속 물건**으로 유죄를 정한다. 목격자가 필요 없는데도 공정하다. 증거가 플레이어 몸에 있기 때문이다. Skyrim의 "Stolen" 꼬리표는 반대다. 물건에 붙은 전역 사실이라서 어느 경비든 읽는다.

### 게임별 비교

| 게임 | 장물 표시 | 누가 읽나 | 식는 법 | 확실도 | 출처 |
|---|---|---|---|---|---|
| Skyrim | 물건마다 "Stolen" 꼬리표 | 어느 경비든. 보통 상인은 안 사고 장물아비(도둑 길드)는 산다 | 장물아비에게 팔고 되사면 풀린다. 강화와 마법 부여로는 안 풀린다. 붙잡히거나 현상금을 내면 몰수. 훔친 금화는 어디서나 쓴다 | 가 | [Fextralife](https://skyrim.wiki.fextralife.com/Crime) |
| KCD1 | 빨간 손 아이콘 | 수색하는 경비 | 시간이 지나거나 충분히 멀리 가면 풀린다. 값에 따라 하루에서 며칠. 방앗간 주인(장물아비)에게 팔고 되사기 | 가·소 | [dtgre](https://www.dtgre.com/2018/03/stealth-thievery-and-crime-system-in-kc.html?m=1), [GosuNoob](https://www.gosunoob.com/kingdom-come-deliverance/how-to-steal-sell-make-money/) |
| KCD2 | 빨간 꼬리표 | 수색하는 경비. 보통 상인은 안 산다 | 며칠. 먼 마을에서 팔면 탈이 없다. 말 짐에 넣고 빠른 이동, 내 침대 상자, Trafficker 특기. 1.4부터 Thief's Eye로 훔친 것은 훔친 곳 밖에서는 몰수하지 않는다 | 가·공 | [Gameranx](https://gameranx.com/features/id/528127/article/kingdom-come-deliverance-2-how-to-sell-stolen-items/), [MP1st](https://mp1st.com/title-updates-and-patches/kingdom-come-deliverance-update-1-040-sept-9-hundreds-improvements-patch-1-4) |
| KCD2 | 경비의 무작위 몸수색 | 증거는 주머니 속 물건. 걸리면 값을 치르거나 bailiff 앞에 서고 평판을 잃는다 | 수색 확률 미공개. Hidden Pockets 특기면 몇 개를 지킨다 | 가 | [TheGamer](https://www.thegamer.com/kingdom-come-deliverance-2-crimes-punishment-guide/), [Gameranx](https://gameranx.com/features/id/528127/article/kingdom-come-deliverance-2-how-to-sell-stolen-items/), [wiki.gg](https://kingdomcomedeliverance.wiki.gg/wiki/Stolen_goods) |
| KCD2 | 주인이 알아본다는 발상. 옷 시스템은 Daniel Vávra가 성에서 NPC들의 옷을 살펴 장화 도둑을 찾아낸 일화에서 왔다. 취해 쓰러진 Henry의 신발을 NPC가 훔쳐 간다 | — | — | 공(검색 발췌) | [PC Gamer](https://www.pcgamer.com/games/rpg/if-youve-ever-had-your-shoes-stolen-in-kingdom-come-deliverance-2-that-was-apparently-pc-gamers-fault-sorry/) |
| Hitman | 개인 지식으로 없어진 물건과 손댄 흔적을 알아챈다 | 그 NPC | — | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |

### 칭찬과 불만

KCD의 빈틈은 잘 알려져 있다. 말 짐과 빠른 이동으로 경비를 피하고, 내 상자로 꼬리표를 빨리 식히고, 장물아비에게 팔았다가 되산다 ([Gameranx](https://gameranx.com/features/id/528127/article/kingdom-come-deliverance-2-how-to-sell-stolen-items/), [GosuNoob](https://www.gosunoob.com/kingdom-come-deliverance/how-to-steal-sell-make-money/)). KCD2의 패치는 공정성을 좁히는 쪽으로 움직였다. 산적을 피해자에서 빼고, 장물이 뜨거운 곳을 훔친 곳으로 좁혔다 ([MP1st](https://mp1st.com/title-updates-and-patches/kingdom-come-deliverance-update-1-040-sept-9-hundreds-improvements-patch-1-4)). 두 패치 모두 세상이 알아야 할 것보다 더 아는 것을 줄였다.

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **물건이 증거다.** 수색은 앎이 아니라 주머니의 물건으로 유죄를 정한다 | KCD | 20 §2.10. "들킨 놈"이 아니라 "든 놈"이 범인이라 누명이 없다 |
| **장물은 장소에 묶인다** | KCD2 1.4 | 소굴의 물건은 소굴의 검문에서만 장물이다 |
| **주인이 제 물건을 알아본다** | KCD2(Vávra의 장화), Hitman(개인 지식) | 19 §5.2의 "장물" 줄 |
| **도둑맞은 주인은 "내 것이 없다"만 안다** | KCD2(상자가 빈 것을 아는 반응) | 20 §2.10의 신고. 용의자는 없다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 무작위 수색 | KCD2 | 20 §2.9는 같은 짓에 같은 결과를 요구한다. 신고 수로 정한 검문이 맞다 |
| 아무 경비나 읽는 꼬리표 | Skyrim | 검문 경비가 소굴 물건을 아는 까닭이 보여야 한다(12장) |
| 수색이 건너뛰는 그릇 | KCD(말 짐, 내 상자) | 친구가 그 그릇이다. 막지 말고 노름으로 만든다. 20 §2.10의 던져 넘기기가 이미 그렇다 |

## 6. NPC의 하루: 우선순위 더미가 끊기면 하던 데서 다시 시작한다

모든 게임의 하루는 같은 뼈대 위에 있다. 할 일 가운데 지금 가장 급한 하나만 돈다. 사건이 끊으면 사건을 처리하고, 끝나면 다시 고른다. 차이는 "다시 고를 때 어디서 잇느냐"와 "끊길 때 무엇을 말하느냐"에서 난다.

### 게임별 비교

| 게임 | 하루를 굴리는 법 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|
| Oblivion·Skyrim | 패키지 더미. 때와 조건이 맞는 것 가운데 우선순위가 가장 높은 하나만 돈다. 끝나거나 끊기면 다시 고른다. Skyrim은 패키지를 절차 트리 템플릿으로 바꾸고, 빈 시간은 Sandbox(가구, 음식, 작업대)로 채운다 | — | 가 | [paavohtl](https://blog.paavo.me/radiant-ai/) |
| Oblivion | 화면 밖 NPC는 낮은 처리 단계라 이동만 의미가 있다. 길에서 싸우다 죽는 일은 화면 밖에서 일어나지 않는다 | — | 가 | [paavohtl](https://blog.paavo.me/radiant-ai/) |
| Oblivion Radiant AI | 목표를 쫓는 AI가 퀘스트를 깨고, 플레이어 물건을 훔쳐 버그처럼 보였다. 출시 전에 줄였다 | — | 가 | [paavohtl](https://blog.paavo.me/radiant-ai/) |
| Skyrim 모드 Immersive Citizens | 바닐라의 빈 곳을 메운다. 직업별 일, 하루 2~3끼, 6시간 이상 잠(21시~3시 취침), 날씨에 따라 실내로, 위험을 재고 도망 | 결정 트리 574개, NPC 601명, 성능 약 1% | 가 | [Immersive Citizens](https://ai4egames.com/skyrim/ic-se/) |
| RDR2 | NPC 약 1,000명에 성격과 기분 상태. 팬이 하루를 따라간 영상: 8시에 방을 나와 2시간 걸어 농장에 가고, 0시 5분쯤 집에 와 잔다 | 애니메이션 약 30만 | 가·소 | [rdr2.org NPC](https://www.rdr2.org/wiki/nonplayable-characters-npcs/), [Mein-MMO](https://mein-mmo.de/en/3-npcs-red-dead-redemption-2-einen-tag,286499) |
| RDR2 | 봉쇄되면 가게와 집이 닫히고 일과가 멈춘다 | — | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/) |
| GTA V | 시나리오 지점과 대기 동작과 대화 조건. 총소리 뒤에는 대기 동작을 쉰다. 비가 오면 한꺼번에가 아니라 무리로 나눠 비 행동으로 바뀐다 | 지점 111,898개. 대기 동작 기본 4초마다. 총소리 뒤 40초(플레이어 근처 20초) 쉼. 대화는 2m 안, 서로 5° 안으로 마주 보고 최대 30초 기다림. 5초마다 둘러봄. 비는 3초마다 8명씩 | 파 | [GTA5 생활](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/ambient-life.md) |
| GTA VI | 한 전철역에서 100명 넘는 NPC가 따로 움직인다. 행인 애니메이션 60만 개라는 보도가 있다(숫자의 출처는 기사에서 보이지 않음) | — | 가·소 | [Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842), [Creative Bloq](https://www.creativebloq.com/news/rockstar-art-directed-600-000-animations-so-that-gta-6s-passers-by-feel-like-real-people) |
| KCD2 | 집과 일과가 있다. 새 잡담 시스템은 카메라를 돌리지 않고 NPC의 일을 멈추지 않는 짧은 주고받기다. 지나가는 사람 인사로 넓혔다 | — | 공 | [Wccftech](https://wccftech.com/kingdom-come-deliverance-2-qa-half-of-the-voiced-lines-arent-related-to-the-story-at-all/) |
| Blacklist | 둘이 하던 대화가 사건으로 끊기면 끼어드는 줄을 말한다. 돌아오면 돌아오는 줄을 말하고 그 덩어리 처음부터 다시 한다 | — | 공 | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf) |
| TLOU | 조사를 맡은 NPC는 아무것도 못 찾으면 돌아와 멈춘 자리에서 스크립트를 잇는다 | — | 공 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| Hitman | 일과를 일부러 예측할 수 있게 둔다. 은신 플레이어가 그것에 기댄다 | — | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |

### 칭찬과 불만

Immersive Citizens가 고친 목록이 곧 바닐라 Skyrim의 불만이다. 일과가 적고, 퀘스트를 주는 사람은 한 자리에 하루 종일 박혀 있고, NPC가 순간 이동하고, 자거나 기다려도 NPC 자리가 갱신되지 않는다 ([Immersive Citizens](https://ai4egames.com/skyrim/ic-se/)). 화살을 맞고 미친 듯이 찾던 산적이 곧 순찰로 돌아가는 장면은 의도하지 않은 웃음이 됐다 ([Shamus Young](https://www.shamusyoung.com/twentysidedtale/?p=33557)). RDR2의 일과는 누군가 따라가 볼 때 값이 드러났다. 팬이 하루를 따라간 영상이 기사가 됐다 ([Mein-MMO](https://mein-mmo.de/en/3-npcs-red-dead-redemption-2-einen-tag,286499)). Kotaku는 GTA VI의 24시간 가게가 엉뚱한 시각에 텅 비어 있다고 지적했다 ([Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842)). Oblivion의 Radiant AI는 가장 큰 경고다. 플레이어가 창발을 버그로 읽어서 줄였다 ([paavohtl](https://blog.paavo.me/radiant-ai/)).

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **우선순위 더미. 끝나면 다시 고르고, 멈춘 자리에서 잇는다** | Skyrim, TLOU | 19 §3.1의 할 일 고리, 20 §2.11의 급한 일 순서 |
| **끼어드는 줄과 돌아오는 줄** | Blacklist | 19 §7의 대사 묶음에 둔다 |
| **멈추지 않는 잡담** | KCD2 | 고블린은 떠들면서 일한다 |
| **상태 전환을 무리로 나눈다** | GTA V(비: 3초마다 8명) | 20 §2.7의 "하나둘 일어나면 해가 지는 것"을 이 규칙으로 만든다 |
| **법이 일과를 멈춘다** | RDR2(봉쇄) | 사살 단계에서 졸개가 굴로 들어간다(20 §2.11) |
| **NPC가 먼저 플레이어에게 손댄다** | KCD2(신발 훔치기) | 20 §2.2의 고블린이 내 것을 훔친다. 보이게 한다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 버그처럼 읽히는 창발 | Oblivion Radiant AI | 모든 행동에 몸짓과 까닭 한 줄(20 §2.11 규칙 6) |
| 하루 종일 한 자리 | Skyrim | 할 일 고리 |
| 끊긴 일을 처음부터 다시 함 | Skyrim 패키지(다시 고름) | 멈춘 자리에서 잇는다. 대화는 덩어리 처음부터 |

## 7. 따로따로 반응하기: 칼군무는 지연이 아니라 자리 수와 몸짓 순서로 막는다

먼저 눈여겨볼 숫자가 있다. 우리 지금 코드(`Minds.cs`의 `Stir`)는 소식을 0.1~0.6초 안에 퍼뜨린다(19 §5.3). **GTA V의 반응 지연도 0.1~0.6초다.** 그런데 우리는 칼군무가 났고 GTA V는 그렇지 않다. 차이는 지연이 아니라 그 위의 층에 있다. GTA V는 사건마다 닿는 거리와 수명이 다르고, 사람마다 결정 규칙과 성격이 다르고, 확률 문이 있다. 그리고 GTA V가 받은 비판은 타이밍이 아니라 **모두 같은 짓(도망)을 한다는 단조로움**이었다. 경비를 다루는 게임들(Hitman, TLOU, Blacklist)은 여기에 하나를 더한다. 사건 하나가 **자리 수가 정해진 상황**을 만들고, 그 자리만큼만 움직인다.

### 게임별 비교

| 게임 | 같은 사건에 다르게 반응하게 하는 법 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|
| GTA V | 충격 사건 48종마다 보이는 거리, 들리는 거리, 수명, 크기, 우선순위가 다르다. 멀리 있는 사람은 사건을 아예 받지 않고, 짧은 사건은 딴 데 보던 사람이 놓친다 | 총격 60/140m, 15초. 총소리 45/100m, 7초. 폭발 80/80m. 차 사고 35/35m, 3초. 시체 14/3m. 보이는 무기 10m. 주먹 싸움 20/4m, 3초. 이상한 사람 4m | 파 | [GTA5 사건](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/perception-and-events.md) |
| GTA V | 반응 지연. 2m 안의 총소리는 한 사건으로 합친다 | 총 겨눔 0.1~0.15초, 총소리 0.2~0.5초, 근접 0.2~0.5초, 도움 요청 0.1~0.4초, 도와 달라는 외침 5~50m에 0.3~0.6초, 위협 대응 0.3~0.6초 | 파 | [GTA5 사건](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/perception-and-events.md) |
| GTA V | 사람마다 결정자와 성격과 용기 유형. 같은 사건에 도망, 구경, 촬영, 대들기, 무시가 갈린다. 확률 문이 있다 | 결정자 25종, 성격 95종, 용기 유형 18종. 구경하던 사람이 휴대폰으로 찍을 확률 0.5, 4~8초 | 파 | [GTA5 성격](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/decisions-and-personalities.md), [GTA5 사건](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/perception-and-events.md) |
| GTA V | 군중 관리자는 자료에 없다. 총소리가 들리면 새 행인을 만들지 않는다 | — | 파·가 | [Bystanders 모드](https://www.gta5-mods.com/misc/bystanders-ignore-melee-fistfights) |
| Skyrim | 경보 반경 안의 모두가 같은 틱에 같은 규칙을 평가한다. Oblivion에는 대응 경비 수의 상한이 있다 | `iNumberGuardsCrimeResponse` | 파 | [CS wiki](https://cs.uesp.net/wiki/INumberGuardsCrimeResponse) |
| Hitman | 사건이 "상황"을 만들고 상황이 역할을 나눈다. NPC끼리 직접 상의하지 않는다. 가장 가까운 경비 혼자 먼저 확인하고, 못 찾으면 나머지가 퍼진다. 군중은 반경과 각도가 있는 파동을 받아 쳐다봄, 피함, 경계, 겁먹음, 엎드림 가운데 고르고, 파동이 겹치면 가장 센 것을 따른다. 한 번 놀란 군중은 진정하지 않는다 | 군중 1,000명 넘게와 행동 트리 300명 넘게(2016), 2,000명 넘게(Hitman 2) | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |
| TLOU | 전역 조정자가 역할을 나눈다. Investigator는 한 번에 한 명. Flanker는 경로 비용으로 가장 알맞은 한 명을 매 프레임 고른다. 쏘는 놈은 한 명이면 된다 | — | 공 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| Blacklist | 무리 행동이 사건을 먼저 받는다. 대화를 멈추고, 둘이 조사하고, 다시 잇는다. 바뀐 물건 사건은 처음 본 NPC 하나가 차지한다. 방마다 들어갈 NPC 수가 정해져 있다. 조사하던 동료가 죽으면 조금 기다렸다가 남은 하나를 보낸다. 10초 동안 소리가 들리던 동료가 5초 조용하면 살피러 간다 | 10초, 5초, 긴 재사용 대기 | 공 | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf) |
| WD2 | 자극 → 반응 표에 지금 하던 일, 감정, NPC 종류, 사건 종류와 세기, 자세가 조건으로 붙는다. 감정 넷(편함, 기쁨, 불안, 화남)은 정해진 방향으로만 옮겨 가고 식는다. 성격 다섯(폭력, 비관, 낙관, 중립, 영웅)을 퍼지 가중으로 섞는다. 반응마다 사건과 지키는 최소 거리(comfort zone)와 방향이 있다 | 반응 규칙 700개 넘게, 대사 규칙 200개 넘게, 애니메이션 규칙 200개 넘게 | 가 | [Thompson, WD2](https://www.gamedeveloper.com/design/how-spreadsheets-power-civilian-ai-in-watch-dogs-2) |
| WD2 | 옆 사람의 반응에 반응하는 연쇄. 짧은 반응(돌아보기, 쳐다보기, 짧은 말) | 전파 수치는 슬라이드에 있으나 읽지 못했다 | 소 | [GDC 2017 슬라이드](https://media.gdcvault.com/gdc2017/Presentations/Blouin_Payer_Helping_It_all.pdf) |
| 실무 글(Ocio Barriales) | 사람 반응 시간으로 지연을 흩는다. 같은 반응을 하는 수에 상한을 둔다. 모양은 달라도 종류와 세기는 같게 둔다 | 0.2~0.4초 | 가 | [Ocio Barriales](https://www.gamedeveloper.com/design/you-had-me-at-aaaahhh-on-the-importance-of-reactions-in-game-ai) |
| RDR2, KCD | 군중 반응을 어떻게 흩는지 자료가 없다 | — | — | — |

### 칭찬과 불만

GTA V의 행인은 싸움과 총소리에서 거의 다 도망치고, 동네가 빈다. 인기 모드는 주먹다짐 구경꾼이 계속 떠들고, 담배 피우고, 찍고, 구경하게 바꿨다 ([Bystanders 모드](https://www.gta5-mods.com/misc/bystanders-ignore-melee-fistfights)). 다른 모더는 행인이 제 하루를 사는 대신 플레이어의 몸짓 하나하나에 매달린다고 썼다 ([FTFR](https://www.gta5-mods.com/misc/fine-tuned-felony-response-lite-v3-1)). Skyrim은 반대로 너무 먼 데서 한꺼번에 반응해서, 여러 모드가 범죄 반응 거리를 줄였다 ([RAID](https://www.nexusmods.com/skyrim/mods/74355), [Crime Overhaul SE](https://www.nexusmods.com/skyrimspecialedition/mods/19647)). 실무 글은 같은 프레임에 무리가 함께 반응하면 로봇처럼 보인다고 정리한다 ([Ocio Barriales](https://www.gamedeveloper.com/design/you-had-me-at-aaaahhh-on-the-importance-of-reactions-in-game-ai)). Blacklist는 대사를 플레이어에게 외치는 말이 아니라 NPC끼리의 의논으로 썼고, 그래서 훨씬 자연스러워 보였다고 적었다 ([Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf)). GTA VI의 Nelson은 행동을 겹으로 쌓았다고 말했다. 비켜 가고, 너무 가까이 오면 반응하고, 종류에 따라 사나워진다 ([GamesBeat](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/)).

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **사건 종류마다 닿는 거리와 수명** | GTA V | `disturbance.acts`에 보이는 거리, 들리는 거리, 수명, 크기, 급함의 열 |
| **사건 합치기** | GTA V(2m 안의 총소리는 하나) | 같은 자리, 같은 종류의 소란은 한 사건 |
| **지연을 둘로 나눈다.** 쳐다보기는 사람 반응 시간, 움직이기는 하던 일이 끝나는 때 | GTA V(0.1~0.6초), Ocio(0.2~0.4초) | 19 §5.3의 0.5~6초는 움직이기에만 쓴다 |
| **상황 객체와 자리 수** | Hitman, TLOU, Blacklist | 19 §5.3의 일반 규칙으로(12장) |
| **차례로 키운다.** 가까운 하나가 먼저, 못 찾으면 다음 | Hitman | 은닉처 확인 |
| **작은 반응부터, 겹치면 센 것** | Hitman(쳐다봄 < 피함 < 경계 < 겁 < 엎드림), WD2(짧은 반응) | 19 §5.1의 넷째 질문 |
| **감정이 행동보다 오래 남고 식는다** | WD2 | 끝난 뒤 하나둘 돌아오기 |
| **의논으로 보이는 무리 행동** | Blacklist | 고블린 둘이 "들었어?" 하고 하나가 간다 |
| **조용해진 동료** | Blacklist(10초, 5초) | 20 §2.5의 단짝 |
| **대부분은 남아서 반응한다** | GTA V 불만의 반대 | 19 §5.1의 "모른 척은 없다" |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 한 반경, 한 틱, 한 규칙 | Skyrim | 사건마다 거리, 사람마다 규칙 |
| 모두 도망쳐 텅 빔 | GTA V | 쳐다보고, 수군대고, 가리키는 쪽이 기본 |
| 순수 무작위 | Ocio, WD2 | 종류와 세기는 성격에 묶고 모양만 흔든다 |
| 낡는 공유 서비스 | Hitman | 앎은 NPC마다 |
| 숫자로 안 재는 다양성 | — | 19 §5.3의 통과 기준처럼 센다 |

## 8. 관계, 평판, 세력: 사고 하나가 아니라 버릇을 벌한다

관계를 다루는 단위는 세 가지다. 사람 한 쌍(Skyrim의 사이 단계), 장소나 무리(KCD의 마을 평판, RDR2의 갱 결속), 플레이어 하나의 버릇(GTA VI의 Criminal Profile, RDO의 Hostility). 잘된 것은 짧은 법과 긴 사이를 다른 시계에 둔다.

### 게임별 비교

| 게임 | 단위 | 단계와 숫자 | 무엇을 바꾸나 | 확실도 | 출처 |
|---|---|---|---|---|---|
| Skyrim | NPC와 특정 상대 한 쌍 | −4(Archnemesis)~+4(Lover), 기본 0. 동료가 되면 Ally로 오른다 | 싸움 편, 도움. 퀘스트 밖에서 플레이어를 기억하는 유일한 긴 값이다 | 파 | [CK GetRelationshipRank](https://ck.uesp.net/wiki/GetRelationshipRank), [UESP Disposition](https://en.uesp.net/wiki/Skyrim:Disposition) |
| Skyrim | 행동 값 넷 | Aggression 0~3, Confidence(Fallout 4 기준 0~4), Morality 0~3, Assistance(세력 데이터로 친구·동맹을 돕나) | Morality는 주로 동료가 시킨 범죄를 하느냐다. 신고와는 거의 상관없다 | 파 | [CK AI Data](https://ck.uesp.net/wiki/AI_Data_Tab) |
| Skyrim | 세력 | 친구, 동맹, 적. 범죄 세력은 "다른 세력 피해자는 신고하지 않음" 깃발이 있다. 같은 세력원 하나를 "폭행당한 것처럼" 만들 수 있다 | 싸움에 끼어들기 | 파 | [CK Faction](https://ck.uesp.net/wiki/Faction), [CK Faction Script](https://ck.uesp.net/wiki/Faction_Script) |
| Oblivion | 사람마다 0~100 호감. Responsibility가 높으면 신고하고, 30 이하면 목표를 위해 범죄를 저지른다 | — | — | 가 | [paavohtl](https://blog.paavo.me/radiant-ai/) |
| RDR2 | 명예(honor) 하나와 갱 결속 | 말 걸기의 답은 옷, 피, 진흙, 장소, 하던 일, 명예, 무기, 술로 고른다. 같은 선택에도 답이 매번 다를 수 있다. 갱에게 계속 시비 걸면 결국 쫓겨난다 | 인사와 대화 | 공·가 | [Wccftech](https://wccftech.com/rockstar-explains-npc-interaction-rdr2/), [rdr2.org NPC](https://www.rdr2.org/wiki/nonplayable-characters-npcs/) |
| RDO | Hostility(괴롭힘 점수)는 착하게 굴면 내려간다. 표시된 공격자에게 맞서거나 점수 높은 사람을 죽이면 현상금이 없다 | 2019-05-14 업데이트 | 법이 괴롭힘에 쓰이지 않게 | 가(검색 발췌) | [GTABase](https://www.gtabase.com/news/red-dead-redemption-2/guides/pvp-red-dead-online-crime-bounties-playing-styles-hostility-system-honor) |
| KCD1·2 | 마을마다 평판. KCD2는 더 잘게 나눴다 | 낮으면 장사와 대화를 거절, 높으면 친절과 할인. 면죄부로 되찾는다 | — | 공·가 | [Wccftech](https://wccftech.com/kingdom-come-deliverance-2-qa-half-of-the-voiced-lines-arent-related-to-the-story-at-all/), [TheGamer](https://www.thegamer.com/kingdom-come-deliverance-2-crimes-punishment-guide/) |
| KCD2 | 낙인. 목에 보이는 표시라서 사람들이 업신여긴다 | 영구라는 공략과 시한이라는 기사가 엇갈린다 | 모든 NPC의 태도 | 가 | [Prima](https://primagames.com/tips/kingdom-come-deliverance-2-branded-and-other-punishments-effects), [PC Gamer](https://www.pcgamer.com/games/rpg/i-messed-up-so-bad-in-kingdom-come-deliverance-2-that-i-was-literally-branded-a-criminal-and-hours-later-im-still-shunned-by-society/) |
| GTA VI | Criminal Profile. 도덕 계량이 아니다. 민간인을 계속 죽이면 "psycho" 꼬리표가 붙고 사람과 경찰의 태도가 바뀐다. 무릎만 쏘면 피한다 | — | 사람들의 반응, 경찰의 사나움 | 공·가 | [GamesBeat](https://gamesbeat.com/rockstars-rob-nelson-explains-how-gta-vi-became-a-living-world/), [Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842) |

### 칭찬과 불만

RDR2의 말 걸기(Greet, Antagonize)는 총을 뽑지 않고도 상인, 보안관, 말 탄 사람과 일을 풀게 했다. 개발진과 기자 모두 이것을 창발 이야기의 도약으로 봤다 ([Wccftech](https://wccftech.com/rockstar-explains-npc-interaction-rdr2/)). 이 동사는 애니메이션 쪽에서 만든 작은 시제품(버튼을 누른 채 인사하거나 시비 걸기)에서 시작했다 ([Insider Gaming](https://insider-gaming.com/rockstars-npc-tech-was-prototyped-as-early-as-2014/)). 버튼은 둘이고 답은 많은 입력에서 고른다. KCD1 플레이어는 현상금은 시간이 지우지만 나쁜 평판은 남는다고 말했다 ([Steam](https://steamcommunity.com/app/379430/discussions/0/1640919103670431807)). RDO에서는 법 체계가 괴롭힘의 도구로 쓰였고, 그래서 Hostility와 정당방위 규칙이 들어왔다 ([GTABase](https://www.gtabase.com/news/red-dead-redemption-2/guides/pvp-red-dead-online-crime-bounties-playing-styles-hostility-system-honor)).

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **사이는 사람마다, 사실은 함께** | Skyrim(쌍마다 단계, 경비마다 설득) | 19 §6.1에 이미 있다 |
| **법과 사이는 다른 시계** | KCD(수배는 며칠, 평판은 오래) | 19 §6.1의 "벌금은 경비와의 일만 끝낸다"와 같다 |
| **버릇을 벌한다** | GTA VI(Criminal Profile) | 한 번의 사고는 넘어가고, 되풀이가 태도를 바꾼다 |
| **먼저 친 사람이 죄를 진다** | RDO(정당방위) | 4인에서 누가 시작했는지가 죄를 정한다 |
| **작은 동사, 많은 입력** | RDR2 | 반응은 지금 보이는 것(피, 뽑은 무기, 걸친 장물)으로 고른다. 기억이 필요 없고 틀릴 수 없다 |
| **몸에 보이는 표시** | KCD2(낙인) | "다 안다"를 텔레파시가 아니라 눈에 보이는 것으로 설명한다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 숫자 호감도 화면 | — | 19 §12에서 이미 뺐다 |
| 세력 전체가 바로 아는 평판 | Skyrim(지역 현상금) | 평판도 본 사람과 들은 사람에게서만 |
| 기간이 흐린 낙인 | KCD2 | 보이는 끝 |

## 9. 기억과 잊기: 짧은 기억은 쫓기에, 긴 기억은 사람과 장소에 둔다

기억에는 두 시계가 있다. **짧은 시계**는 놓친 사람을 얼마나 오래 찾느냐다. **긴 시계**는 일이 끝난 뒤 무엇이 남느냐다. Skyrim은 짧은 시계가 너무 짧아 놀림감이 됐다. GTA V는 긴 시계가 없어서 차만 바꾸면 끝났다. GTA VI와 KCD2는 긴 시계를 사람이 아니라 **사실과 장소**에 달았다.

### 게임별 비교

| 게임 | 짧은 기억 | 긴 기억 | 숫자 | 확실도 | 출처 |
|---|---|---|---|---|---|
| Skyrim·Oblivion | 놓치면 혼잣말 뒤 포기 | 지역 현상금, 사이 단계, 퀘스트 상태. 범죄 기록에 지난 시간 | 놓친 뒤 약 6초에 포기한다는 Oblivion Remastered 플레이어 보고. `fCombatDetectionLostTimeLimit` 300초(모드 제작자 말) | 소·가 | [Steam](https://steamcommunity.com/app/2623190/discussions/0/604154904653600585), [Immersive Citizens](https://ai4egames.com/skyrim/ic-se/) |
| GTA V | 마지막 본 자리, 반경, 숨은 시간 | 없다. 얼굴, 옷, 차의 기억이 자료에 없다 | 별마다 줄어드는 시간 60/90/120/180/300초(뜻은 해석) | 파 | [GTA5 수배](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/wanted-level-and-police.md) |
| GTA VI | 별 | heat. 옷, 차, 둘이 같이인지, CCTV. 별이 꺼져도 남고, 옷을 바꾸면 지워진다 | 지속 시간 미공개 | 공 | [SVG](https://www.svg.com/2246084/gta-6-wanted-system-explained-rockstar/) |
| RDR2 | 수배 원 | 주마다 현상금, 같은 옷과 가면의 기록. 세상 NPC의 기억은 얇다. 또 말썽 부리지 말라는 바텐더, 예전에 친 개 이야기를 꺼내는 마을 사람, 명예에 따라 바뀌는 인사 | 기억 기간 미공개 | 공·가·소 | [Wccftech](https://wccftech.com/rockstar-explains-npc-interaction-rdr2/), [rdr2.org NPC](https://www.rdr2.org/wiki/nonplayable-characters-npcs/), [Mein-MMO](https://mein-mmo.de/en/red-dead-redemption-2-liebt-hunde,284727) |
| KCD1·2 | 수배는 게임 시간 며칠 | 평판은 더 오래. 풀리지 않은 범죄 뒤 마을이 더 경계한다. "NPC가 얼마나 오래 기억하나"가 데이터 값이라 모드가 바꾼다 | — | 공·가 | [80.lv](https://80.lv/articles/kingdom-come-deliverance-2-brings-reactive-world-more-ethnicities), [Nexus](https://nexusmods.com/kingdomcomedeliverance2/mods/367) |
| Hitman | 한 번 놀란 군중은 진정하지 않는다 | 개인 지식. 없어진 물건을 알고, 죽은 줄 아는 사람은 더 찾지 않는다 | — | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |
| WD2 | 감정이 식는 시간과 속도가 사람마다 다르다 | — | — | 가 | [Thompson, WD2](https://www.gamedeveloper.com/design/how-spreadsheets-power-civilian-ai-in-watch-dogs-2) |
| TLOU | 놓친 뒤 10초 넘으면 한 명이 마지막 자리로 간다. 믿는 위치 격자가 시간에 따라 이웃 칸으로 번지고, NPC가 지금 보는 칸은 지운다. 플레이어가 믿는 자리에서 5m 넘게 움직이면 바로 한 명을 보내는 속임수도 썼다 | — | 속임수로 전투에서 수색까지의 주기가 약 2분에서 30초로 줄었다 | 공 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) |
| Blacklist | 혼잣말 세 단계. 처음 몇 번은 구체적인 말, 그 뒤로는 일반적인 말 | — | — | 공 | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy%27s_Splinter_Cell_Blacklist.pdf) |

### 칭찬과 불만

화살을 맞고 찾던 산적이 금세 순찰로 돌아가는 장면이 Bethesda AI의 대표 놀림감이다 ([Shamus Young](https://www.shamusyoung.com/twentysidedtale/?p=33557)). RDR2는 반대 쪽 교훈을 준다. Rockstar는 갱 단원에게 더 좋은 기억을 주고 그 생각을 세상 전체로 넓혔다고 말했다 ([Wccftech](https://wccftech.com/rockstar-explains-npc-interaction-rdr2/)). 실제로 기록된 세상 NPC의 기억은 몇 마디뿐이다. 그런데도 마을 사람이 예전에 친 개를 꺼낸 한 번의 순간이 기사가 됐고 ([Mein-MMO](https://mein-mmo.de/en/red-dead-redemption-2-liebt-hunde,284727)), 플레이어는 없는 기억 체계를 지어냈다 ([Shazoo](https://shazoo.ru/2026/07/18/187421/igroki-sporiat-o-skrytoi-sisteme-pamiati-v-rdr2-no-ee-mexanika-proshhe-legendy)). **진짜이고 구체적인 몇 마디가 큰 숨은 점수보다 낫다.**

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **두 시계** | KCD, RDR2 | 짧은 것은 수색, 긴 것은 사이와 장소의 경계 |
| **장소의 기억.** 누가 했는지 몰라도 무슨 일이 있었는지는 남는다 | KCD2(더 경계하는 마을), GTA VI(속 빈 별) | 20 §2.11의 "아무도 못 본 시체 → 검문이 세진다" |
| **믿는 위치 지도.** NPC가 본 칸만 지운다 | TLOU | 20 §2.11의 20초 수색을 "아직 안 본 곳"으로 |
| **진짜이고 구체적인 몇 마디** | RDR2 | 19 §7.1의 "지난 원정" 줄 |
| **혼잣말 단계** | Blacklist | 19 §7.1의 "한 문장은 한 번"이 더 엄격하다. 그대로 둔다 |
| **계층마다 식는 법을 정한다** | Hitman(안 식음), WD2(식음) | 졸개와 경비를 따로 정한다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 몇 초 만에 잊음 | Skyrim | 19 §1의 "맞은 사람은 잊지 않는다"를 지킨다 |
| 위치를 몰래 알려 주는 속임수 | TLOU(5m 규칙) | 우리 원칙과 맞지 않는다. 쓰지 않는다 |
| 지워지지 않는 기억 | KCD2(벌금을 내도 공격) | 끝난 일은 몸짓으로 끝난다(짧은 나팔 등) |

## 10. 신원과 변장: 경비가 아는 인상착의를 목록으로 들고 다닌다

GTA VI가 가장 깨끗한 답을 냈다. 경찰은 **사실 목록**을 가진다. 생김새, 옷, CCTV, 동료, 차다. 하나하나에 출처가 있고, 하나하나를 지우는 법이 있다. RDR2는 목격자를 두 색으로 나눴지만, 옷 이력을 전역으로 찾고 가까이 오면 가면을 뚫어서 비판받았다.

### 게임별 비교

| 게임 | 무엇으로 알아보나 | 지우는 법 | 확실도 | 출처 |
|---|---|---|---|---|
| GTA V | 얼굴과 옷의 기억이 자료에 없다. 차를 바꾸면 경찰이 시야 안에서도 놓치는 일이 있다. 옛 시리즈의 도색소(Pay 'n' Spray)는 경찰의 기억을 지우는 곳으로 묘사된다 | 시야와 반경 | 파·소 | [GTA5 수배](https://raw.githubusercontent.com/Goodvibes74/gta5-under-the-hood/main/docs/ai/wanted-level-and-police.md), [GameFAQs](https://gamefaqs.gamespot.com/boards/733724-grand-theft-auto-online/67437427?page=2), [Man of Many](https://manofmany.com/entertainment/gaming/gta-6-new-wanted-system) |
| GTA VI | 경찰이 아는 인상착의. 별 아래 빨간 아이콘으로 보인다(사람 생김새, 옷걸이, 카메라. 동료와 차는 추정) | 옷을 갈아입는다(가게, 차 트렁크). 안경과 모자만으로는 안 된다. 경찰이 둘인 줄 알면 갈라진다. 녹화를 지운다. 가면은 공략의 말 | 공·가 | [SVG](https://www.svg.com/2246084/gta-6-wanted-system-explained-rockstar/), [Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842) |
| RDR2 | 흰 눈(모름)과 빨간 눈(앎). 반다나나 가면을 쓰면 흰 눈이다 | 처음 한 번만 통한다. 같은 옷과 가면으로 전에 죄를 지었으면 바로 알아본다. 그 마을에서 전에 죄를 지었으면 가면을 써도 바로 현상금. 옷, 머리, 수염을 바꾸면 도움이 된다. 법 집행관이 따라잡으면 가면과 상관없이 알아본다 | 가 | [rdr2.org](https://www.rdr2.org/wiki/wanted-system/) |
| RDR2 | 겉모습 반응. 조금 더러우면 뒤에서 수군대고, 많이 더러우면 피하고, 피 냄새가 나면 말을 꺼린다 | 목욕 | 소 | [SegmentNext](https://segmentnext.com/red-dead-redemption-2/mechanics/hygiene) |
| KCD1·2 | Conspicuousness가 알아보기를 정한다. 색 있는 옷이 올린다 | 옷 | 가 | [VideoGamer](https://www.videogamer.com/?p=129677) |
| KCD2 | 낙인은 몸에 보이는 표시다. 그래서 모두가 아는 것이 설명된다 | 기간 불명 | 가 | [TheGamer](https://www.thegamer.com/kingdom-come-deliverance-2-crimes-punishment-guide/) |
| Hitman | 변장 서비스가 이 옷이 수상한지 알려 준다. 얼굴을 돌리면 의심이 풀린다 | 옷 | 가 | [Thompson, Hitman](https://www.gamedeveloper.com/design/the-ai-of-hitman-2016-) |

### 칭찬과 불만

RDR2 플레이어는 가면을 써도 법 집행관이 가까이 오면 알아본다고 불평한다 ([Steam](https://steamcommunity.com/app/1174180/discussions/0/3714936444652561251)). 장면 안에 까닭이 없어서 텔레파시로 읽힌다. "같은 옷이면 바로 안다"는 규칙은 플레이어가 제 옷을 보고 바꿀 수 있어서 덜 억울하다. GTA VI는 경찰이 무엇을 아는지 보여 주고, 그것을 지우는 법을 하나하나 줬다. 리뷰가 경찰을 칭찬한 까닭과 겹친다 ([Kotaku](https://kotaku.com/grand-theft-auto-6-the-kotaku-review-2000757842)). 세 게임의 불만은 같은 뿌리에서 나온다. **NPC가 장면 안에 보이는 까닭 없이 무언가를 안다.**

### 가져올 것

| 가져올 것 | 어디서 | 우리에게 |
|---|---|---|
| **인상착의는 출처가 붙은 사실 목록이고, 사실마다 지우는 법이 있다** | GTA VI | 목격자가 본 것(종족, 두건, 든 물건, 둘이었나)만 목록에 들어간다 |
| **두 색 목격자** | RDR2 | 범행은 봤지만 누군지 모름과 알아봄. 19 §5.2의 손과 머리·가슴 |
| **보이기와 알아보기를 나눈다** | KCD | 같은 틀 |
| **변장은 다시 써야 하는 값이다** | RDR2 | 그 변장으로 범행을 본 목격자가 생기면 그 목격자에게만 소용이 없다 |
| **몸에 보이는 표시** | KCD2 | 소굴에서 쫓겨난 사람에게 무엇이 남는다면, 고블린 모두가 볼 수 있는 것이어야 한다 |

### 피할 것

| 피할 것 | 어디서 | 대신 |
|---|---|---|
| 가까이 오면 가면을 뚫음 | RDR2 | 알아본다면 까닭을 보인다(두건이 벗겨짐, 목소리, 아는 무기) |
| 옷 이력의 전역 조회 | RDR2 | 예전 범행을 본 NPC만 그 옷을 잇는다 |
| 생김새가 맞으면 곧 범인 | — | 생김새가 맞는 사람에게는 `?`로 다가가 다시 알아본다(12장) |

## 11. 종합: 우리 법은 지각 규칙 자체라서, 지각 버그가 곧 법 버그다

20의 법("훔치는 것은 죄가 아니다. 들키는 것이 죄다")은 아홉 게임 어디에도 없는 가장 깨끗한 목격 원칙이다. 다른 게임에서 목격은 범죄를 법에 잇는 통로다. 우리 소굴에서는 **목격이 곧 범죄**다. 그래서 19 §5.2의 지각 하나가 틀리면 법이 틀린다. GTA VI는 개발진이 인터뷰마다 목격 원칙을 앞세우고도 목격 없는 수배로 패치를 냈다. 우리는 지각을 한 군데(C# 하나)에서만 재고, 그 위에 "목격 없음 → 앎 없음" 테스트를 모든 범죄 경로에 걸어야 한다. 또 화면 글자가 없다는 20 §2.9의 규칙은 이 게임들의 가장 좋은 장치 절반을 막는다. GTA VI의 별 색, RDR2의 눈 아이콘, Skyrim의 눈, Blacklist의 게이지는 모두 HUD다. 남는 길은 Blacklist와 WD2가 보인 몸과 말이다. 고개, 멈칫, 가리키기, 올가미, 나팔, 일어서는 궁수가 HUD의 일을 대신한다. 그래서 "본 것은 몸으로 보인다"(19 §5.2)는 꾸밈이 아니라 공정성의 기둥이다. *(2026-12-09 디자이너: 봤다는 신호는 고개, 혼잣말, 머리 위의 `?`와 `!` 셋으로 정했다. 화면 표시도 쓴다. 19 §5.2.)*

칼군무는 두 문제다. **누가 소식을 받나**(거리, 벽, 수명)와 **누가 움직이나**(자리 수)다. 지연만 흩는 것으로는 안 된다는 증거가 우리 코드에 있다. GTA V와 같은 0.1~0.6초 지연으로도 칼군무가 났다. 그리고 4인 협동은 어느 게임도 풀지 않은 문제를 만든다. 목격자 하나 앞에 비슷한 차림의 플레이어 넷이다. 개발자 자료는 없다. 여기서 19 §5의 장치가 빛난다. 던지는 것을 실제로 본 플레이어만 [저 사람이야]를 고를 수 있다. 친구가 친구를 진실로만 고발하는 순간이 법 체계에서 나온다. 다른 게임에 없는 장치이고, 프렌드슬롭의 "서로 탓하기"를 누명 없이 만든다. 같은 엄격함이 궁수의 표적에도 필요하다. 인상착의가 맞는다고 쏘면, 같은 두건을 쓴 친구가 맞는다.

## 12. 우리 문서에 옮기기: 절마다 따를 장치와 바꿀 곳

아래는 제안이다. 문서끼리 어긋나거나 기획의 선택이 필요한 곳은 **(디자이너)**로 표시했다.

*(2026-12-09 디자이너: 19 §5.2와 §5.3을 이 장의 추천 다섯대로 고쳤다. 차고 빠지는 게이지, 멀수록 좁은 시야, 방을 따라 재는 소리, 상황과 자리 수, "목격자 없음 → 경비는 모름" 테스트다. 19 §5 1단계의 3초 규칙도 게이지로 바꿨다.)*

*(2026-12-09 디자이너: 고블린 소굴에는 비명이 없다. 두더지 때문이다. 같은 까닭으로 나팔도 뺐다(제안). 이 문서에서 소굴의 "외침"은 본 놈이 경비를 데려오는 걸음으로, "나팔"은 경비의 손짓과 줄줄이 일어서는 궁수로 읽는다. 20 §2.3, §2.4, §3.1.)*

*(2026-12-09 정리: 디자이너가 하나씩 묻지 말고 한 번에 정하라고 했다. 이 장에 남은 **(디자이너)** 표시는 코디네이터가 정해 20 §2와 19 §5.1에 넣었다(제안). 전체는 20 §2.11의 "한눈에"다.)*

### 19 §5 보고, 듣고, 찾는다

이미 맞는 것: 아무나 붙잡지 않는다. 본 NPC는 본 대로 말한다. 모르면 그 단계 내내 경계한다(KCD2의 더 경계하는 마을과 같다).

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 경계 단계마다 몸짓과 말이 있는 사다리. "놓침" 단계를 포함한다 | Skyrim(`CombatToLost`, `LostIdle`), GTA VI(깜빡이는 별) | 세 단계(모른다, `?`, `!`)에 "알았는데 놓쳤다"를 더한다. 몸짓은 두리번과 마지막 본 자리로 가기 |
| 문과 게이지 | Blacklist, TLOU | 1단계의 "05 §6.2의 3초 규칙 그대로"는 §5.2 표 4줄이 약하다고 꼽은 3초 규칙과 같은 것으로 읽힌다. §5.2의 문과 게이지로 맞춘다. 같은 문서 안에서 어긋난다 **(디자이너)** *(2026-12-09 고침: 1단계를 게이지로)* |
| 믿는 위치 지도. 놓친 뒤 후보 자리가 번지고, NPC가 본 자리만 지운다 | TLOU | 2단계 "그쪽으로 가서 둘러본다"를 이 규칙으로. 벽난로 뒤와 문 너머는 아직 안 본 자리라서 간다 |
| 거짓 없는 거절 | 19 §0 원칙 | 3단계의 "못 봤소"는 거절이다. 남을 가리키는 거짓은 없다. 그대로 둔다 |
| 조용해진 동료 | Blacklist(10초 들리다 5초 조용) | 맞은 사람의 일행이 갑자기 조용하면 찾으러 간다. 긴 재사용 대기를 둔다 |

### 19 §5.1 따로따로 반응한다

이미 맞는 것: 한 사람씩 묻는 네 질문, 가장 작은 몸짓부터, 남이 하면 안 함, 모른 척 없음. GTA V와 WD2가 쓴 꼴과 같다.

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 지연을 둘로 나눈다 | GTA V(0.1~0.6초), Ocio(0.2~0.4초) | "한참 뒤에 '응?'"이 눈앞의 폭행에도 6초 걸리면 "모른 척은 없다"가 깨진다. 쳐다보기는 0.1~0.6초, 움직이기만 §5.3의 0.5~6초 |
| 사건 종류마다 보이는 거리, 들리는 거리, 수명, 크기, 급함 | GTA V `shockingevents.ymt` | `disturbance.acts`에 열을 둔다. 19 §2의 "이상함 등급은 기록만 남는다"는 아주 짧은 거리의 작은 사건으로 잇는다(GTA V는 이상한 사람 4m) |
| 남의 반응도 사건이다. 원래 사건보다 작다 | GTA V(도와 달라는 외침 5~50m), WD2(연쇄) | "옆 사람의 반응을 보고 안다"를 이 규칙으로. 반응을 본 사람은 "저기서 뭔가 났다"만 안다. 누군지는 모른다 |
| 반응 사다리와 겹칠 때 센 것 | Hitman(쳐다봄 < 피함 < 경계 < 겁 < 엎드림) | 넷째 질문의 사다리 |
| 반응표 × 감정 × 성격 | WD2 | 성격 값 넷(19 §4.1)이 표의 줄을 고른다. 종류와 세기는 성격에 묶고, 모양만 흔든다 |
| 식는 감정 | WD2(식음), Hitman(안 식음) | "조금씩 평소로"의 속도를 사람마다. 어느 계층이 안 식는지 정한다 **(디자이너)** *(2026-12-09 정함(제안): 놀람, 겁, 경계는 식고 원수와 낙서는 안 식는다. 20 §2.11 규칙 7)* |

### 19 §5.2 봤다는 기준

이미 맞는 것: 범행, 장물, 있었음의 셋. 손과 머리·가슴의 분리. 고개로 보이는 알아챔. 들은 것과 본 것의 분리. 한 군데에서 재기. "고개가 안 돌았는데 체포 0"이라는 통과 기준. Walsh의 "플레이어가 믿는 것이 이긴다"와 같은 생각이다.

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 차고 빠지는 게이지 | Blacklist, TLOU | 조건 4의 고정 시간을 게이지로. 문이 열린 동안 차고 닫히면 빠진다. 가득 차면 봤다, 중간이면 `?`(있었음). **범행은 손이 문 안에 있는 동안 가득 차야 한다** |
| 알아보는 시간의 크기 | TLOU 1~2초, Blacklist 2초쯤 | 앞 0.3초는 두 스튜디오가 공정하다고 본 값보다 훨씬 빠르다. 그들은 숨어 다니는 사람을 찾는 값이고 우리는 짧은 범행을 보는 값이라 바로 비교할 수는 없다. 0.3초로 시작하되, 시험에서 "한순간에 들켰다"가 나오면 늘린다 |
| 멀수록 좁은 시야 | Blacklist(coffin), TLOU | "앞 120도"를 거리마다 좁힌다. 지금은 30m 끝에서도 좌우 60도씩을 다 본다. 멀고 옆에 있는 것까지 알아채는 것이 Walsh가 원뿔을 버린 까닭이다 |
| 방 그래프 소리 | Blacklist(TEAS), Skyrim(×0.3) | §5.3의 "벽이 막는다"를 §5.2로 올려 한 규칙으로 둔다. 문과 벽마다 줄이는 값 |
| 범죄마다 목격, 소리, 신고 칸 | GTA V | 어느 짓이 눈으로만 되고 어느 짓이 소리로도 되는지 표로 |
| 4인 공정성 | Blacklist(화면 밖 절반), GTA V(카메라 기준) | 카메라 기준 규칙은 쓰지 않는다. 화면 밖 감쇠는 "어느 플레이어도 그 NPC를 못 볼 때"만 |
| 그림과 까닭 장부 | Blacklist(모양 그리기), WD2(되감기 녹화) | 모양과 게이지를 디버그로 그리고, NPC마다 "언제, 무엇을, 어떻게 알았나"를 남긴다 |
| 테스트 더하기 | GTA VI 1.003 | "목격자 없음 → 경비는 모름"을 모든 범죄 경로에. 스크립트 사건과 위협(두더지 등)이 일으키는 사건도 |
| 눈 가리기 | Skyrim 양동이 | 광선이 셋이라 우연한 가림은 줄었다. 고블린 머리에 자루를 씌우는 짓을 일부러 넣을지 정한다 **(디자이너)** *(2026-12-09 정함(제안): 넣지 않는다. 20 §6)* |

### 19 §5.3 칼군무를 막는다

이미 맞는 것: 소식은 소리로, 성격이 고르는 다른 일, 가장 작은 몸짓, 바쁘면 미룸, 숫자로 재는 통과 기준.

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 상황 객체와 자리 수 | Hitman(상황), TLOU(역할), Blacklist(먼저 본 놈이 차지, 방마다 인원) | 지금 자리 수는 20 §2.11에만 있다. 19 §5.3의 일반 규칙으로 올린다. 사건 하나가 상황 하나를 만들고, 상황이 자리를 센다. "제 은닉처 확인"은 1~2자리 |
| 앎은 나누지 않는다 | 19 §0 원칙, Hitman 서비스의 반면교사 | 상황은 이미 안 NPC 가운데서 누가 움직일지만 정한다. 모르는 NPC에게는 아무것도 알리지 않는다. 이것을 규칙 문장으로 적는다 |
| 가장 알맞은 후보 | TLOU(경로 비용으로 고른 Flanker) | 먼저 손든 놈이 아니라 은닉처가 가깝거나 겁 많은 놈. 다만 자리를 준 뒤에는 바꾸지 않는다. TLOU처럼 매 프레임 다시 고르면 20 §2.11의 "5초 안에 역할을 두 번 넘게 바꾸지 않는다"를 어긴다 |
| 차례로 키우기 | Hitman(가까운 놈 먼저, 못 찾으면 퍼짐), Blacklist(조금 기다렸다가) | 첫 확인자의 은닉처가 멀쩡하면 거기서 끝. 비었으면 그것이 새 사건이다 |
| 사건 합치기 | GTA V(2m 안의 총소리는 하나) | 같은 자리, 같은 종류의 소란은 한 사건 |
| 지연은 시뮬레이션에서 | Blacklist(방 그래프), 19 §5.3 4항 | 0.5~6초를 순수 무작위로 뽑지 말고, 소리가 닿는 시간과 하던 일이 끝나는 때에서 나오게 한다 |

### 20 §2.3 훔치다 들키면

이미 맞는 것: 들킨 사람만 쫓긴다(RDO의 정당방위 규칙과 같은 생각이다). 올가미가 보인다(경고가 보이는 체포). 몰수가 값이다(KCD). 끌려 나간 뒤 다시 들어올 수 있다.

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 외침은 "어디"만 나른다 | 19 §5.2, RDR2(달려가는 목격자) | 1단계 "본 놈이 꽥 소리친다" 뒤에 경비는 소리 난 곳으로 온다. 목격자가 범인을 가리켜야(`point_report`) 경비가 직접 들은 것이 된다. 외침과 가리키기 사이가 끊을 틈이다. 지금 글로는 경비가 외침만 듣고 누군지 아는 것처럼 읽힌다 **(디자이너)** *(2026-12-09 정함: 가리켜야 안다. 20 §2.3, 19 §5.2)* |
| 인상착의 | GTA VI, RDR2(흰 눈) | 경비가 오기 전에 범인이 시야를 벗어나면 목격자는 생김새만 말한다. 경비는 생김새가 맞는 사람에게 `?`로 다가가 게이지로 다시 알아본다 |
| 피해자 목록과 허용치 | KCD2 1.4, Skyrim 우호 사격 | 던진 장물이 고블린에게 맞거나 휘두르기가 스치는 것이 범죄인지 표로 정한다 **(디자이너)** *(2026-12-09 정함: 때리기와 차기는 경비가 상관하지 않는다. 20 §2.1)* |
| 거듭하면 오르는가 | RDR2, KCD2(오른다) | 20은 "그걸로 끝"이다. 그대로 두되, 잡힌 도둑질도 2.10의 신고 수에 넣을지 정한다 **(디자이너)** *(2026-12-09 정함(제안): 넣는다. 경비가 아는 도둑질 하나가 신고 하나다. 20 §2.10)* |

### 20 §2.4 죽이다 들키면

이미 맞는 것: 신고가 닿아야 나팔(RDR2). 나팔 → 궁수 일어섬 → 사격(보이는 경고). 시체를 보고 어림하지 않는다(RDR2의 "근처에 있던 사람이 목격자"를 피함). 아무도 못 본 시체는 장소의 경계만 올린다(KCD2, GTA VI 속 빈 별, 20 §2.11 어긋나는 상황 표).

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 나팔은 "어디와 사살"만 나른다 | 19 §5.2, GTA VI(속 빈 별) | 궁수는 제 눈으로 범행을 봤거나, 본 경비가 쫓으며 가리키는 사람만 쏜다. 아니면 같은 차림의 친구가 맞는다. 20 §2.11의 "나머지는 아무 죄가 없다"를 지키려면 꼭 적어야 한다 |
| 목격자 성격 | KCD2(덤비거나 뛰거나) | 2.6의 예(굳는다, 턴다, 뛴다)와 같다. 누가 뛰는지는 용기와 양심이 정한다 |
| 목격자 죽이기가 정답이 되지 않게 | Skyrim, KCD의 반면교사 | 2.4는 이미 붙잡기와 던지기를 준다. 신고자를 죽이는 것은 또 하나의 죽이기라서 또 누가 보면 또 신고가 난다. 겁 많은 신고자가 뛰면서 소리치게 할지 정한다. 조용히 끝낼 길을 남기려면 소리치지 않는 쪽이다 **(디자이너)** *(2026-12-09 정함: 소굴에서는 소리치지 않는다. 두더지 때문이다. 20 §2.3, §3.1)* |
| 시체를 문맥으로 읽는다 | Blacklist(같은 시체도 수색 중이면 다급, 전쟁터면 무시) | 고블린은 시체를 먼저 턴다(2.4). 단짝의 시체는 털지 않는다(2.5). 같은 사건이 관계에 따라 다른 줄로 읽히게 표에 둔다 |
| 놓침의 몸짓 | Skyrim(`CombatToLost`), GTA VI(깜빡이는 별) | 궁수가 활을 든 채 두리번거린다. 수색이 끝나면 짧은 나팔 |

### 20 §2.10 나가는 길의 검문

이미 맞는 것: 물건이 증거(KCD). 숨은 숫자가 없는 단계(RDR2 봉쇄처럼 보이는 판). 신고자를 홀리면 신고가 없다(RDR2 달려가기). 가지고 들어온 장비는 그대로(KCD2 1.4 장소 묶기). 신고 수로 정해지고 무작위가 아니다(2.9의 같은 짓, 같은 결과).

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 검문 경비가 소굴 물건을 아는 까닭이 보인다 | Skyrim 꼬리표의 반면교사 | 무엇을 가지고 들어왔는지 경비가 어떻게 아는지가 글에 없다. 입구 경비가 들어오는 사람을 1~2초 훑어보는 몸짓을 두거나, 소굴 물건에 보이는 표(고블린 끈, 그을음)를 둔다 **(디자이너)** *(2026-12-09 정함: 고블린 표식. 20 §2.10)* |
| 단계가 풀리는 때 | RDR2(봉쇄 약 6시간), KCD2(며칠) | 신고 수가 언제 줄어드는지 없다. 21의 하루(새벽에 약탈꾼이 돌아옴)에 묶을지 정한다 **(디자이너)** *(2026-12-09 정함: 새벽마다 한 단계. 20 §2.10)* |
| 주인의 신고는 "내 것이 없다"뿐 | KCD2 | 용의자를 말하지 않는다. 주인이 나중에 제 물건을 누군가에게서 보면 그때 19 §5.2의 장물이다 |
| 친구가 그릇이다 | KCD(말 짐)의 반면교사를 놀이로 | "여럿"에서 지나는 사람을 다 세우는 것은 맞다. "한둘"에서 짐 든 사람만 세울 때 빈손 친구에게 넘기는 것을 노름으로 남긴다 |

### 20 §2.11 범죄 체계

이미 맞는 것: Arrest와 Attack on Sight의 두 깃발과 같은 두 단계. 3초로 읽히는 거부. 항복하면 체포로(Skyrim 무기 넣기, RDR2 항복). 자리 수(TLOU, Hitman). 급한 일 순서(Skyrim 패키지, TLOU 우선순위). 까닭 한 줄(WD2 녹화기의 우리 판). 영상을 처음 보는 사람에게 보여 주는 통과 기준(TLOU는 결정의 절반을 플레이 영상을 보고 내렸다).

| 따를 장치 | 근거 | 바꿀 곳 |
|---|---|---|
| 급한 일은 동작 중간에 끊는다 | TLOU(OpportunisticShooter는 애니메이션 중간에 섞어 쏜다. 느린 전환은 달려드는 플레이어를 놓친다) | 규칙 4 "시작한 동작은 마친다"는 체포 이하에만 쓴다. 사살과 두더지는 끊고 섞는다 |
| 쫓김 끝의 문 | GTA V(시야 → 반경 → 숨은 시간 → 9초 유예), TLOU(믿는 위치 지도) | "20초쯤 뒤진다"를 "아직 안 본 곳을 20초 뒤진다"로. 끝난 뒤 짧은 유예를 두고, 그동안 다시 보이면 체포가 아니라 사살을 잇는다 |
| 다시 알아보기 | 19 §5.2(머리·가슴), TLOU(위치와 시각 기록) | "숨었다가 다시 눈에 띈다 → 고블린을 죽였으면 바로 쏜다"는 다시 알아보는 게이지를 넘은 뒤에만. 생김새만 맞춰 쏘면 같은 두건의 친구가 누명을 쓴다 |
| 우연한 접촉은 거부가 아니다 | Skyrim 허용치, RDR2(부딪힘이 폭행이 됨) | "경비를 차거나 친다"에 의도의 문턱을 둔다. 친구의 휘두르기가 경비를 스친 것은 그 친구의 일이고, 묶인 사람의 거부가 아니다 |
| 테스트 더하기 | GTA VI 1.003, KCD2 1.5.2 | "목격자 없음 → 체포도 사살도 없음"을 스크립트 사건까지. 호스트를 바꿔도 체포, 사살, 신고, 검문 단계가 같은지 |

### 연구의 빈 곳

1. **군중 반응을 흩는 법**: RDR2, KCD, GTA VI 모두 자료가 없다. 확인된 기법은 Hitman, TLOU, Blacklist, WD2, GTA V 데이터뿐이다.
2. **WD2의 전파 수치**(거리에 따른 감쇠, 한 사람 건너는 지연, 성격별 확률, 경찰을 부르는 사람이 하나인지)는 10MB가 넘는 GDC 2017 슬라이드에 있어 읽지 못했다. 사람이 [슬라이드](https://media.gdcvault.com/gdc2017/Presentations/Blouin_Payer_Helping_It_all.pdf)나 [영상](https://www.youtube.com/watch?v=LHEcpy4DjNc)을 훑어야 한다.
3. **신고에 걸리는 시간**: GTA V의 전화 시간, RDR2의 달리는 시간, Skyrim `fKillWitnessesTimer`의 기본값이 모두 미확인이다. 우리의 "나르기" 시간에는 기준값이 없다. 시험으로 정한다.
4. **시야 모양의 숫자**: Blacklist의 각도와 자세별 뼈 수, TLOU의 각도는 공개되지 않았다.
5. **4인 협동의 범인 지목**: 개발자 자료가 없다. Payday 2는 커뮤니티 자료뿐이고, GTA Online, RDO, Sea of Thieves의 규칙도 찾지 못했다. 우리가 처음 길을 낸다.
6. **게임별 빈 숫자**: GTA VI(heat 지속, 반경, 증원 수, PC판이 없어 데이터도 없음), KCD(벌금표, 값 범위, 수색 확률, 장물이 식는 공식), Skyrim(Attack on Sight 문턱, Confidence와 Assistance의 단계 이름).
7. **위협과 매수**: RDR2의 위협 성공률과 그것을 바꾸는 것, KCD2에서 목격자를 말로 달랠 수 있는지, GTA V 경찰이 체포와 사격을 가르는 규칙이 미확인이다.
8. **Hitman 최신작의 목격 사슬**: 목격자가 경비에게 실제로 걸어가는지, 특정 변장을 알아보는 경비(enforcer)의 규칙은 1차 자료로 확인하지 못했다.
