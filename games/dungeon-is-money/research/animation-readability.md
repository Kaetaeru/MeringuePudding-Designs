# 자세가 먼저 말하고 칼은 늦게 온다: 캐릭터 애니메이션 직관성 역기획

> 작성 2026-12-09 · 연구 보고서 · 몬스터, NPC, 친구의 몸을 만들고 검사할 때 옆에 두고 본다. 기획 문서는 고치지 않는다. 기획이나 코드와 다르게 보이는 곳은 8.6절에 디자이너가 정할 일로 적었다.

글도 UI도 없이 몸만 보고 읽히는 캐릭터는 네 가지 규칙으로 만든다. 첫째, **역할마다 실루엣 하나와 소리 하나를 주고, 검게 칠한 그림자만으로도 누가 누구인지 갈리게 한다**(TF2, 오버워치, 발로란트). 둘째, **플레이어가 대응해야 하는 상태는 모두 몸에 드러낸다.** 헤일로 팀은 2002년 발표 슬라이드에 "Discarded: Hidden States"라고 적고 AI의 속을 말, 자세, 몸짓, 시선으로만 보였다 ([헤일로 GDC 2002 슬라이드](https://www.jmeiners.com/shamans/papers/ai/the_illusion_of_intelligence.pdf)). 지각은 멈추고, 그쪽을 보고, 그다음에 움직이는 순서로 보인다. 셋째, **공격 예고의 공정함은 클립의 길이보다 고유한 자세가 얼마나 일찍 나오느냐가 정한다.** 사람은 예상한 자극 하나에 0.16~0.27초 만에 반응하므로, 읽는 자세를 첫 몇 프레임에 내고 잡아 두며 그 자세부터 맞기까지 숙련자에게 0.3초, 초보나 선택지가 여럿인 경우에는 0.45~0.75초를 준다 ([Infil, 반응 시간](https://ki.infil.net/reaction.html), 요소만). 넷째, **무리는 같은 동작을 같은 때에 하지 않는다.** 이웃끼리 0.2~0.5초씩 엇갈리고, 가장 관련 있는 하나가 가장 읽히는 동작을 맡는다 ([Dawe, Game AI Pro 2 6장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter06_Preventing_Animation_Twinning_Using_a_Simple_Blackboard.pdf)). 호스트가 판정하는 협동에서는 클라이언트가 예고의 앞부분을 지연만큼 잃는다. 포 아너는 지연 100ms에서 공격의 첫 100ms가 사라진다고 밝혔고, 남은 233ms의 반응 창을 고수에게도 어렵다고 보았다 ([Ubisoft, For Honor Testing Grounds](https://ubisoft.com/en-gb/game/for-honor/news-updates/9OPowoU28h2YRO8zSvw5z/testing-grounds-how-attacks-are-changing), 요소만). 그래서 지금 우리 게임의 최소 예비 동작 0.5초는 핑 0.15초인 친구에게 읽을 시간을 0.25초쯤만 남긴다(추론). 고블린 사회의 신고, 손짓, 굳기는 한순간의 몸짓이 아니라 그 상태가 이어지는 내내 몸에 남는 자세여야 한다. 그래야 고개를 돌렸다 돌아온 플레이어도 3초 안에 무슨 일인지 읽는다. 읽힘은 검은 실루엣, 실제 조명의 어둠, 거리, 가장 바쁜 순간, 인위 지연, 처음 보는 사람의 녹화 영상으로 시험한다.

## 이 문서를 읽는 법

연구 노트 하나를 정리했다. 근거의 등뼈는 1인칭 게임이다. 1장은 원칙(게임 속 열두 원칙, 실루엣, 읽힘과 반응성의 맞바꿈, 연출), 2장은 1인칭 몬스터의 공격 예고, 3장은 NPC의 상태와 사회 신호, 4장은 협동에서 친구의 3인칭 몸이다. 1인칭이 아닌 게임은 본문에서 쓸 때마다 **요소만**으로 표시하고 5장에 따로 모았다. 6장은 수치, 7장은 시험법과 흔한 실패, 8장은 다음 게임에 바로 쓰는 규칙, 시작값, 장면별 박자표, 검사 목록, 디자이너가 정할 일이다. 8장은 16 §2.4.1(말 탄 강도), 19 §5.1~5.3(따로따로 반응하기, 봤다는 기준, 칼군무 막기), 20 §2.3~2.11과 3장(고블린 소굴과 두더지), 그리고 `data/constants.yaml`의 지금 값에 맞췄다. 출처의 문장은 옮기지 않고 풀어 썼다.

| 표시 | 뜻 |
|---|---|
| 표시 없음 | 1인칭 게임의 근거다. 개발자 발표, 개발 블로그, 논문, Game AI Pro의 장 |
| **요소만** | 1인칭이 아닌 게임(3인칭, 2D, 탑다운, 전략)에서 왔다. 요소 하나만 빌리고 1인칭 규칙의 근거로 쓰지 않는다 |
| **일반** | 장르와 상관없는 애니메이션 원칙, 지각 연구, AI 실무 |
| **추론** | 출처의 규칙이나 수치에서 이 보고서가 끌어냈다 |
| **팬 자료** | 위키, 공략, 커뮤니티 글, 플레이어 의견이다. 개발사의 말이 아니다 |
| **검색 발췌** | 검색 결과의 발췌만 보고 본문은 열지 못했다 |
| **공개 수치 없음** | 찾은 출처에 수치가 없다. 우리가 정하고 잰다 |

## 1. 원칙: 열두 원칙은 남고, 예비 동작은 플레이어에게서 덜어 적에게 몰아 준다

조너선 쿠퍼의 책 *Game Anim*의 발췌는 디즈니의 열두 원칙이 게임에서 어떻게 휘는지를 가장 짧게 보여 준다(일반). **예비 동작은 디자이너와 애니메이터가 가장 많이 다투는 원칙이다.** 플레이어가 조작하는 동작에서는 디자이너가 예비 동작을 최대한 줄이려 하고, 길면 조작이 굼떠진다. **적에게는 규칙이 뒤집힌다.** NPC의 예비 동작, 곧 예고는 플레이어가 읽고 막거나 피하도록 길어야 하고, 크고 아픈 공격일수록 길어서 플레이어와 NPC 모두에게 위험과 보상의 맞바꿈이 생긴다. 후속 동작은 애니메이터가 조작이 돌아오는 프레임을 표시하고, 새 입력이 없으면 끝까지 재생하는 방법으로 푼다. 이 장치가 없는 엔진에서는 애니메이터가 동작을 잘라 낼 수밖에 없다. 타이밍은 2프레임에 걸친 주먹이 5프레임짜리보다 빨라 보이고, 칼을 휘두른 뒤 자세를 잡아 두어야 플레이어가 그 동작을 실제로 본다는 데서 출발한다. 과장은 초현실을 노린다. 자세를 실제보다 더 밀고 더 오래 잡으며, 카메라가 멀면 더 민다(플러싱). 과장의 정도를 게임 전체에서 고르게 맞추는 것은 리드의 일이다. 애니메이터가 게임 카메라를 쥐지 못하므로 연출은 레벨 디자인과 조명이 눈을 끄는 일로 넘어간다. 실루엣은 캐릭터를 가르는 첫 수단이고, 단순한 자세가 동작을 읽히게 하며, 실루엣을 바꾸는 천이나 머리카락은 값싸게 질을 올린다 ([Cooper 발췌, Game Developer](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)). 발췌에는 예비 동작이나 후속 동작의 프레임 수가 없다.

우리 게임은 이미 이 분업 위에 있다. 플레이어의 휘두르기는 누르는 순간 나가는 물리 동작이다(04 §3.0). 몬스터와 NPC의 공격은 손으로 키를 잡은 클립마다 방향 추적을 멈추는 `lock` 프레임과 맞는 `contact` 프레임을 `game/assets/models/monsters/attack_marks.json`에 적는다. 쿠퍼가 말한 애니메이터가 정하는 프레임이 이미 있는 셈이다. 여기에 **읽는 자세가 완성되는 프레임(`read`)을 하나 더 적으면** 예고의 길이를 클립 시작이 아니라 읽는 자세부터 잴 수 있다(추론). 6장에서 보듯 공정함을 정하는 것은 그 길이다.

### 실루엣: 검은 그림자만으로 누구인지, 무엇을 들었는지, 어디를 보는지 갈린다

밸브는 TF2의 요구를 여러 거리와 각도에서 다른 플레이어를 아주 빨리 알아보고 위협을 가늠하는 것으로 적었다. 아홉 병과의 실루엣을 서로 크게 다르게 만들었고, 콘셉트 단계에서 안쪽 음영 없는 새까만 실루엣만 보여 주어도 병과가 갈리는지로 캐릭터 디자인을 통과시켰다. 몸의 비율, 무기, 신발, 모자, 옷 주름이 실루엣을 가르고, 안쪽 주름도 실루엣의 모양을 되풀이한다. 실루엣을 살리는 테두리 빛은 위를 향한 면에만 더했다. 빛이 위에서 온다는 본능을 쓴 지각적 결정이다. 수천 번 하는 플레이어는 세부보다 큰 형태와 음영을 보므로 잔 세부는 될 수 있는 대로 뺐다 ([Valve, NPAR 2007](https://cdn.cloudflare.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf)).

오버워치의 영웅은 대부분 대기 자세부터 공격할 태세를 취한다. 서 있는 모습이 곧 위협이다. **실패 사례는 1인칭에 특히 아프다.** 우양의 첫 전투 대기 자세는 지팡이를 몸과 같은 방향, 곧 상대 쪽으로 겨눠서 정면에서 실루엣이 읽히지 않았고, 사람들에게 막대기를 겨누는 것처럼 보였다. 지팡이를 몸 옆으로 빼서 든 새 대기 자세를 만들고, 공격 자세로 들어가는 움직임을 기본 공격 동작 안에 넣어 고쳤다. 가늘고 가벼운 지팡이는 라인하르트의 망치처럼 땅에 머물지 않고 튀어 오르게 다시 만들어 무게가 소품에 맞게 읽혔고, 3인칭 휘두르기에는 회전을 더해 빠른 지원형 성격을 보였다 ([Blizzard, Animation Station](https://overwatch.blizzard.com/en-us/news/24239492/weekly-recall-animation-station/)). 스킨은 실루엣을 크게 바꾸면 안 된다. 실루엣이 상대가 누구인지 아는 방법이기 때문이다 ([Blizzard, 콘셉트 아티스트 인터뷰](https://overwatch.blizzard.com/en-gb/news/23537427)). 데이비드 깁슨은 GDC 2016에서 검게 칠한 모델로 자세를 찾고, 자세를 균형에서 살짝 벗어나게, 보통보다 조금 더 밀었다고 했다 ([웁살라 대학의 GDC 요약](https://babel.speldesign.uu.se/?p=113918), [80.lv](https://80.lv/articles/david-gibson-animating-mei-in-overwatch)). 매슈 봄의 GDC 2017 발표는 1인칭 화면에서 성격을 전하면서 볼거리와 조작성을 맞추는 법을 다뤘다 ([GDC Vault](https://www.gdcvault.com/play/1024319/), [Game Developer 요약](https://gamedeveloper.com/design/how-i-overwatch-i-communicates-character-from-a-first-person-perspective)).

발로란트는 같은 생각을 렌더링까지 밀었다. 캐릭터는 늘 배경에서 떠야 하고, 목표는 그래픽의 충실함이 아니라 읽힘이다. 낮은 설정의 플레이어가 정보를 잃지 않도록 플레이 공간에서 동적 그림자를 뺐다. 깊이가 읽힘을 좌우하므로 멀리 있는 캐릭터는 밝히고, 적의 프레넬 테두리는 거리에 따라 커지게 했다(상한 있음). 적은 빨강, 아군은 중립적인 파랑 테두리를 받고, 테두리는 위를 향한 면과 상체를 더 살린다. 어두운 곳이 덜 어둡게 반 램버트 조명을 쓰고, 피부 셰이더가 어둠에서 빛을 더해 캐릭터가 납작해지지 않게 한다. 그림자는 1인칭 손과 무기에만 드리운다 ([Riot, 발로란트 셰이더와 게임플레이 명료성](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity)). 새 요원마다 멀리서도 누구인지 아는 고유한 실루엣이 디자인의 큰 몫이고, 요원이 늘수록 어려워진다 ([Riot, Vyse](https://playvalorant.com/en-gb/news/dev/vyse-adapt-or-die/)). TF2의 아트 리드였던 모비 프랑케가 발로란트의 아트 디렉터로서 아트가 게임플레이를 덮지 않게 했다 ([Inverse 인터뷰](https://inverse.com/gaming/valorant-art-style-interview-moby-francke)). 같은 사람이 두 팀에 실루엣 먼저를 옮긴 셈이므로, **고블린의 역할마다 검은 실루엣 한 장을 먼저 뽑아 보는 것이 우리가 할 수 있는 가장 싼 첫 시험이다**(추론).

### 읽힘과 반응성의 맞바꿈은 양쪽으로 무너진다

맞바꿈은 어느 쪽으로든 실패한다. 더 라스트 오브 어스의 인간 적은 전환 동작이 느리자 플레이테스터가 그냥 달려들어 다치지 않고 이겼다. 팀은 어떤 동작이든 중간에 끊고 사격으로 넘어가게 했다 (요소만, [McIntosh, Game AI Pro 2 34장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)). 같은 게임에서 플레이어가 총에 맞을 때마다 조작을 빼앗는 전신 반응을 틀었는데, 플레이어에게 가장 크게 와닿은 것은 조작을 잃는 일이었다 (요소만, 같은 출처). 반대로 파트 II는 언차티드 4와 1편에서 짧아서 거의 늘 맞던 적의 근접 예고를 더 길고 뚜렷하게 바꾸고 피하기를 더해, 근접전이 총격전만큼의 무게와 깊이를 갖게 했다 (요소만, [Game Developer, TLOU2 근접](https://gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-)). 둠 이터널은 영광의 처치 동안 플레이어를 무적으로 두지만, 움직임이 생명인 게임에서 그 긴 프레임이 독이 될 수 있다는 비평도 있다 ([Doom Wiki](https://doomwiki.org/wiki/Glory_kill), [GamesRadar](https://www.gamesradar.com/why-i-love-doom-glory-kill)). 정리하면 **플레이어의 동작은 짧게, 적의 예고는 길게, 그러나 예고하는 적도 굼떠 보이면 안 된다.** 우리 쪽 장치로 옮기면, 플레이어는 누르는 순간 나가고(04 §3.0), 적은 `lock` 뒤로는 돌지 않아서 비켜선 사람을 놓친다(`combat.monster_attack`의 주석). 예고 중에도 적이 살아 있는 몸이어야 하는 것은 굼뜬 적이 짓밟힌 TLOU의 교훈이다(추론).

### 1인칭에서 연출은 카메라가 아니라 배역과 소리로 한다

쿠퍼의 말대로 애니메이터는 카메라를 쥐지 못하는데, 1인칭에서는 카메라가 아예 플레이어의 눈이다. 그래서 연출은 둘로 한다. 하나는 AI가 고르는 배역이다. 지트 슈로프는 NPC에게 플레이어와의 거리, 보이는지, 플레이어가 그를 겨누는지, 최근의 총격과 피해로 순위를 매기고 가장 관련 있는 NPC에게 가장 흥미로운 행동을 주라고 했다. 전투가 시작되면 맨 위의 몇은 몇 초 동안 서서 쏘고 나머지는 엄폐물로 흩어지며, 화면 안의 NPC는 화면 밖으로 나가는 자리를 고르지 않는다 (일반, [Shroff, Game AI Pro 2 36장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter36_Realizing_NPCs_Animation_and_Behavior_Control_for_Believable_Characters.pdf)). 다른 하나는 소리다. 시프의 리드 프로그래머 톰 레너드는 소리가 AI가 제 위치와 의도를 모두 알리는 첫째 매체였다고 했다 ([NME, Game Developer 인용](https://www.nme.com/features/how-thief-the-dark-project-sidelined-action-in-favour-of-shadow-clinging-tension-3134111)). 화면 밖에서 시작하는 일은 소리로 눈을 끌고 몸으로 확인시킨다.

## 2. 1인칭 몬스터의 예고: 실루엣 하나, 소리 하나, 몸에 켜지는 틈 하나

1인칭 팀들은 같은 처방에 닿았다. 위협 종류마다 고유한 실루엣과 소리를 하나씩 주고, 자극마다 과장되고 한결같은 몸 반응을 보이며, 때려도 되는 틈을 몸에 드러내고, 몸이 화면 밖에 있을 수 있으니 소리나 목소리가 몸이 하는 일을 먼저 알린다. 보여 줄 수 없는 기능은 읽히지 않는 채로 내지 않고 잘랐다.

### 특수 적은 소리와 실루엣과 음악으로 제 이름을 댄다

레프트 4 데드의 특수 감염자는 저마다 고유한 소리, 실루엣, 음악 신호를 가져서 있다는 것만으로 알아챌 수 있다 ([Wikipedia](https://wikiwand.com/en/articles/Left_4_Dead)). 헌터, 스피터, 스모커는 목소리 위에 짧은 음악 신호를 따로 갖고, 탱크는 작은 교향곡을 얻는다 ([PC Gamer](https://www.pcgamer.com/great-moments-in-pc-gaming-dont-startle-the-witch)). 탱크는 나타나는 신호 없이 다가올수록 음악이 커진다는 기록도 있다 (팬 자료, [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Videogame/Left4dead2)). 그러나 특수 감염자 여럿이 한꺼번에 있으면 겹친 신호가 생존자를 매복으로 이끌기도 했다 ([TechRaptor](https://techraptor.net/content/10-years-of-left-4-dead)). 다크타이드의 적 디자인 글은 특수 적에게 뚜렷한 소리와 그림 신호가 반드시 있어야 한다고 적고, 화면에 200개체까지 뒤엉키는 혼란 속에서도 읽히도록 특수 적의 행동을 단순하게 두었다 ([Fatshark, Darktide 101](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)). 버민타이드 2의 특수 적은 나타날 때, 움직일 때, 공격할 때의 소리가 또렷하다는 평을 듣는다 (팬 자료, [Fatshark 포럼](https://forums.fatsharkgames.com/t/sound-cue-improvements/66497), [TV Tropes](https://TVTropes.org/pmwiki/pmwiki.php/VideoGame/VermintideII)).

헌트: 쇼다운의 오디오 디렉터 플로리안 퓌슬린은 모든 소리가 실제 원인에서 나고 거리에 따라 실제처럼 줄어든다고 했다. 그래서 까마귀 떼가 날아오르면 누군가 그것을 건드렸다는 뜻이고, 다친 말의 울음과 개 짖는 소리가 다른 팀을 부르며, 몬스터는 귀로 갈리고, 총소리는 맵 전체로 퍼진다 ([PlayStation Blog](https://blog.playstation.com/?p=221483), [80.lv](https://80.lv/articles/crytek-on-the-sound-design-of-hunt-showdown)). 까마귀, 개, 말이 곧 경보다 ([PC Gamer](https://www.pcgamer.com/noise-might-be-your-greatest-foe-in-hunt-showdown), [Mein-MMO](https://mein-mmo.de/en/i-played-over-700-hours-of-hunt-showdown-in-2021-and-thats-why-you-should-too,760901/)). 거리 수치는 공개되지 않았다. 장르를 가리지 않는 정리로는 마이크 스타우트의 글이 있다. 공격은 연극적인 짧은 멈춤으로 알리고, 근접은 긴 예비 동작으로, 원거리는 모으기, 번쩍임, 발사의 순서로 동작과 소리와 목소리와 효과를 겹친다. 사실적인 게임이라면 효과음 하나, 장전 동작 하나, 대사 한 줄로도 된다 (일반, [Stout, Game Developer](https://gamedeveloper.com/design/enemy-attacks-and-telegraphing)).

### 1인칭의 공격자는 정면에 선다: 예비 동작은 실루엣 밖으로 빼야 보인다

1인칭에서 공격자는 대개 플레이어를 정면으로 보고 덤빈다. 이 각도에서는 카메라를 향해 겨눈 무기가 몸 실루엣 안에 묻힌다. 우양의 지팡이가 정확히 그 실패였다 ([Blizzard](https://overwatch.blizzard.com/en-us/news/24239492/weekly-recall-animation-station/)). 대전 게임도 같은 쪽을 가리킨다. 킬러 인스팅트에서 19프레임짜리 내려찍기는 칼이 첫 몇 프레임에 머리 위로 솟아서 반응할 수 있지만, 첫 20프레임에 거의 움직임이 없는 30프레임짜리 동작은 반응할 수 없다 (요소만, [Infil](https://ki.infil.net/reaction.html)). 1인칭 근접 게임은 이 문제와 오래 씨름했다. 킹덤 컴: 딜리버런스 2는 공격 방향을 몸에만 맡기지 않는다. 전투 장미가 방향을 보이고, 붉은 막대가 다음 연타의 때와 방향을 번쩍여 알리며, 방패 아이콘이 명인 반격의 순간을 찍는다 (팬 자료, [Gamepressure](https://www.gamepressure.com/kingdom-come-deliverance-2/how-to-perform-a-master-strike/z71179e), [KCD 위키](https://kingdomcomedeliverance.wiki.gg/wiki/Combat)). 모드하우는 엉덩이가 마우스를 따라 돌아서 앞당겨 베기와 끌어 베기가 상대에게 미리 보이지만, 3인칭 동작이 그것을 가린다는 불만과 베기가 시작되면 머리를 고정하라는 요청이 나온다 (팬 자료, [SegmentNext](https://segmentnext.com/mordhau-drag-and-accel-guide), [Mordhau 위키](https://mordhau.fandom.com/wiki/Accels), [Steam 토론](https://steamcommunity.com/app/629760/discussions/0/1645418261863641315/?ctp=4)). 시벌리 2의 토른 배너는 베기 조작을 읽힘에 맞춰 다잡았다고 했고, 페인트는 일부러 공격 동작을 바꿔 읽기를 깬다 ([Windows Central](https://www.windowscentral.com/chivalry-2-xbox-and-pc-preview), [Chivalry 2 고급 전투 정리](https://chivalry2.com/2022/03/24/advanced-combat-twitch-stream-recap)). **UI가 없는 게임은 공격자의 준비 자세, 곧 무기를 한쪽이나 머리 위로 크게 뺀 자세를 크게 하고 잡아 두는 수밖에 없다**(추론). 1인칭 화면에서 칼 닿는 거리의 상대는 마주 볼 때만 화면의 작은 일부를 차지하기 때문이다.

### 맞은 몸은 단계를 밟고, 때릴 틈은 몸에 켜진다

둠(2016)과 둠 이터널의 악마는 맞으면 단계를 밟는다. 작은 움찔은 조준만 살짝 흐트러뜨리고, 휘청임과 밀려남은 하던 동작을 끊으며, 그다음이 영광의 처치를 허락하는 비틀거림이다. 머리, 가슴, 엉덩이는 IK로 돌려(초점 추적) 늘 플레이어를 향하고, 16가지 원형마다 성격이 드러나도록 동작을 과장했다. 공격 토큰은 한꺼번에 공격하는 악마의 수를 공격 종류마다 막고, 난이도에 따라 토큰 수가 바뀐다 ([80.lv, DOOM의 AI](https://80.lv/articles/cyber-demons-the-ai-of-doom)). 비틀거리는 악마는 푸르게 빛나다가 처치 거리 안에 들어오면 주황으로 바뀐다 (팬 자료, [Twinfinite](https://twinfinite.net/guides/doom-how-to-glory-kills/), [Doom Wiki](https://doomwiki.org/wiki/Glory_kill)). 머로더는 눈이 초록으로 번쩍이는 순간에만 쏘아 비틀거리게 할 수 있고, 공략들은 공격 전의 높은 소리, 머리 위로 도끼를 드는 자세, 회전을 짚는다. 플레이어들은 이것을 초록불 빨간불이라 부른다 (공략, [PC Gamer](https://www.pcgamer.com/how-to-kill-doom-eternal-marauder-tips-fight), [GameSpot](https://gamespot.com/articles/doom-eternal-marauder-boss-guide-how-to-kill-the-g/1100-6475129/)). 평가는 갈렸다. 감독 휴고 마틴은 머로더가 게임의 모든 것을 응축한다고 했고, Vice는 그를 게임의 가장 큰 방종이자 실패로 보았다 ([PC Gamer](https://pcgamer.com/doom-eternals-director-says-the-marauder-is-good-actually)). 틈을 너무 엄격한 문으로 쓰면 읽기 시험이 된다는 경고로 읽는다(추론).

다크타이드의 뮤턴트는 던진 뒤 멈추고, 플레이어가 잘 피하면 유난히 긴 틈을 남긴다. 폭스버스터는 도화선이 타는 시간 뒤에 비틀거리는 틈이 있고, 제때 밀치거나 뒤로 피하면 피해가 없다 ([Fatshark](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452)). **잘 읽은 사람에게 더 긴 틈을 주는 것**이 읽기를 가르치는 보상이다. 공격 패턴마다 공짜로 때릴 틈을 둔다는 우리 방향과 같다. 다만 우리는 효과보다 자세로 틈을 보인다. 박힌 무기, 휘청이며 짚은 손, 숨 고르기 같은 자세를 틈이 이어지는 내내 잡는다(추론).

### 자세의 높이와 팔의 위치가 속도와 의도를 말한다

에일리언 아이솔레이션의 에일리언은 제가 실제로 바라보는 것만 알아챈다. 그래서 머리와 몸의 부분이 따로 움직이게 만들었다(토비아스 클레안토스). 애니메이터 사이먼 리지에 따르면 느릴 때는 높이 서서 무게를 뒤에 두고 손을 불편하게 앞으로 내밀고, 빠를 때는 낮게 깔려 팔을 뒤로 젖히고 덮칠 준비를 한 유선형 몸이 된다. 이 에일리언은 결코 서두르거나 허둥대 보이면 안 되었고, 움직임은 여러 겹의 동작과 자세를 실행 중에 섞어 만든다 ([PlayStation Blog](https://blog.playstation.com/archive/2014/10/07/creative-assembly-brought-iconic-monster-life-alien-isolation)). 모를 때는 경련하듯 주변을 건드리고 머리를 이리저리 던지다가, 플레이어를 보면 굳은 뒤 다가온다 (검색 발췌, [PC Gamer 미리보기](https://pcgamer.com/alien-isolation-preview-hands-on-with-creative-assemblys-ambitious-sci-fi-horror/2)). 일부러 비효율적인 순서로 뒤지고 되돌아가며, 정해 둔 지점에서 멈춰 돌아본다. 발소리, 총소리, 약 1.5m 안의 동작 탐지기 소리에 반응한다. 행동 트리는 마디가 100개가 넘고 맨 위의 선택이 약 30개이며, 긴장이 오래 높으면 위협 게이지가 에일리언을 환기구 뒤로 물린다. 그리고 결코 속이지 않는다 ([Thompson, Game Developer](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)). 크리에이티브 디렉터는 사무실에 풀린 호랑이를 떠올렸고, 팀이 가장 많이 쓴 말은 믿을 만하다였다 ([MCV](https://www.mcvuk.com/a-tiger-in-the-office-how-alien-isolations-xenomorph-took-shape/)). **속도와 의도가 자세의 높이와 팔의 위치로 늘 보이므로** 플레이어는 지금 숨어야 하는지 달아나야 하는지를 한 번 보고 안다.

### 성격이 무리를 예측하게 하고, 말이 속을 드러낸다

헤일로: 컴뱃 이볼브드의 AI 목표는 알아들을 수 있음, 상호작용, 예측할 수 없음이었다. 알아듣게 만드는 슬라이드는 숨은 상태를 버리고, 플레이어에게 말, 자세, 몸짓, 주의의 초점으로 알리고, 대사와 동작으로 플레이어에게 반응하고, 의도를 전하라고 적었다. 플레이어가 느낄 감정도 설계했다. 놀라게 할 때는 놀람, 분노, 경외로 반응하고, 속일 때는 앎이 제한되고 반응이 예측되며, 꺾을 때는 한계점에서 겁에 질려 달아나거나 광포해지거나 물러나거나 방어 태세에 든다. 종족마다 읽히는 성격이 있다. 그런트는 쉽게 달아나고, 엘리트는 다치면 엄폐물을 찾고, 잭칼은 방패를 든다 ([헤일로 GDC 2002 슬라이드](https://www.jmeiners.com/shamans/papers/ai/the_illusion_of_intelligence.pdf), [halo.bungie.org](https://halo.bungie.org/misc/gdc.2002.haloai/talk.html?page=2)). 그런트의 행동은 겁에서 나오고 엘리트가 죽으면 공황에 빠진다 (검색 발췌, [halo.bungie.org](https://www.halo.bungie.org/misc/gdc.2002.haloai/talk.html?page=6)). 같은 AI로 약한 적과 질긴 적을 시험하자, 약한 적은 매우 똑똑하다 8%, 어느 정도 72%, 똑똑하지 않다 20%였고, 질긴 적은 43%, 57%, 0%였다. 난이도가 적당하다는 답도 52%에서 92%로 올랐다. 슬라이드의 결론은 똑똑하면 질기고, 질기면 똑똑해 보인다는 것이다. 피할 것의 첫째는 미묘함, 둘째는 고장 나 보이는 것이었다. 전투 대사는 사건 57개, 대사 종류 166개, 말하는 캐릭터 12명, 녹음 5,147줄이었다 ([헤일로 GDC 2002 슬라이드](https://www.jmeiners.com/shamans/papers/ai/the_illusion_of_intelligence.pdf)). **반응을 보일 만큼 오래 버티는 적이 똑똑해 보인다.** 숨은 계획보다 읽히는 반응과 그것을 보여 줄 맷집이 먼저다(추론).

F.E.A.R.의 제프 오킨은 AI가 말로 드러내지 않은 행동은 플레이어에게 일어나지 않은 것과 같다고 정리했다. 4~5명 분대는 가까이 모여 있을 때 2~3줄짜리 짧은 대화를 주고받는다. 총에 맞은 적이 비명을 지르는 대신 동료가 상태를 묻고 맞은 쪽이 맞았다거나 괜찮다고 답해서, 명중을 확인시키고 분대를 팔고 체력을 귀띔한다. 장소마다 이름표를 붙여 나무 뒤나 천장 같은 자리를 말로 가리켰다. 하지 않는 것도 말로 설명했다. 빠지라는 말에 갈 데가 없다고 답하고, 동료가 죽은 곳으로 들어가라는 명령을 거부한다. 지원 요청은 행동으로 만든 적이 없는데 리뷰는 그것을 칭찬했다. 오킨은 팀들이 AI의 속을 보이는 주된 수단으로 애니메이션에만 매달리지만 언어를 얕보면 안 된다고 맺었다 ([Orkin, Game AI Pro 2 2장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter02_Combat_Dialogue_in_FEAR_The_Illusion_of_Communication.pdf)). **우리 NPC는 웅얼거리고 고블린은 소리치지 않으므로, 묻고 답하고 움직이는 F.E.A.R.의 구조를 몸과 자막으로 옮긴다.** 한 놈이 다른 놈에게 고개를 돌려 손짓하고, 그놈이 끄덕이고 움직인다(추론).

### 땅을 듣는 포식자에게는 1인칭 선례가 있다

하프라이프 2의 개미귀신은 눈이 멀어 진동과 페로몬으로 먹이를 찾는다. 어떤 진동에도 놀라고, 콤바인의 쿵쿵이는 진동으로 그들을 쫓으며, 쉭쉭대는 둔덕은 둥지를 알린다. 바위 위로 다니면 그들이 오지 않는다 (팬 자료, [Combine OverWiki](https://combineoverwiki.net/wiki/Antlion)). 흙은 두더지의 땅이고 돌은 고블린의 땅이라는 20 §3.1의 제안과 같은 꼴이다. 리썰 컴퍼니의 호두까기 인형은 머리의 눈을 돌려 훑고 움직임만 알아채서, 훑는 동안 굳은 플레이어는 이미 화난 상태가 아니면 안전하다 (팬 자료, [Lethal Company 위키](https://lethalcompany.wiki.gg/wiki/Nutcracker), [Prima](https://primagames.com/gaming/how-to-survive-the-nutcracker-in-lethal-company)). 땅속 거대 벌레는 큰 으르렁거림, 땅울림, 그 자리에서 솟는 흙먼지로 예고하고, 한 번 정한 자리를 바꾸지 않아서 답은 달아나는 것이다. 예고가 겨우 반 초부터 약 2초까지 들쭉날쭉하다는 플레이어 경험담이 있다 (팬 자료, [eXputer](https://exputer.com/guides/earth-leviathan-lethal-company/), [Steam 토론](https://steamcommunity.com/app/1966720/discussions/0/4032474633926937250)). **두 괴물이 우리 두더지에 가장 가까운 출시작이다**(추론). 굳기가 안전한 것은 포식자가 훑는 동안뿐이고, 솟는 자리는 치기 전에 땅에 표시되며 그 뒤로 움직이지 않는다. 반대편의 예도 있다. 프레이의 미믹은 물건으로 숨고 숨은 플레이어까지 흉내 내는, 실루엣을 일부러 감춘 위협이다. 개발자도 늘 놀란다고 했지만 예고 시간은 공개되지 않았다 ([GamesBeat](https://gamesbeat.com/?p=137804), [Game Informer](https://gameinformer.com/games/prey/b/playstation4/archive/2016/08/06/further-details-on-preys-rpg-systems-and-alien-world)). R.E.P.O.의 몬스터는 대부분 소리를 듣고 살피러 온다는 팬 기록이 있지만 서로 엇갈려 믿기 어렵다 (팬 자료, [R.E.P.O. 위키](https://repo-2025horror.fandom.com/wiki/Monsters), [GamesRadar](https://www.gamesradar.com/games/horror/repo-monsters)).

## 3. 멈추고, 보고, 그다음에 움직인다: 글 없이 읽히는 NPC의 상태와 사회 신호

잠입과 AI를 만든 팀들은 네 가지에 동의한다. 반응하는 거리와 시간은 매번 같게, 동작과 대사는 다르게 둔다. 모든 지각을 보이게 한다. 멈추고, 고개를 돌리고, 그것을 보고, 그다음에 행동한다. NPC가 실제로 볼 수 있는 것보다 플레이어가 NPC가 볼 수 있다고 믿는 것을 따른다. 무리는 발맞춰 반응하지 않고 수백 밀리초씩 엇갈리며, 가장 관련 있는 NPC가 가장 읽히는 동작을 맡는다.

### 경계와 의심: 거리와 시간은 한결같이, 동작과 혼잣말은 다르게

스플린터 셀 블랙리스트의 마틴 월시는 좋은 지각 모델의 조건으로 공정함, 일관성, 좋은 피드백, 똑똑함을 들고, 반응의 거리와 시간은 매번 비슷해야 하지만 동작과 혼잣말은 달라야 한다고 했다(요소만). 플레이어는 AI가 무엇을 왜 하는지 읽을 수 있어야 한다. 이 게임에서 투자 대비 가장 효과가 컸던 체계는 문과 불빛 같은 물건의 변화를 알아채는 것이었다. 경비는 멈춰서 아주 뚜렷한 반응 동작으로 문 주변을 보고, 조용히 혼잣말을 한 다음, 좌우를 훑는 동작으로 문을 지나간다. 그냥 문으로 걸어갔다면 플레이어는 그가 알아챘다는 것을 몰랐을 것이다. 혼잣말은 세 층이다. 처음에는 아주 구체적인 말, 다음은 일반적인 말, 마지막은 완전히 일반적인 짧은 소리여서, 플레이어는 규칙을 일찍 배우고 기억에 남는 같은 대사를 두 번 듣지 않는다. 공정함이 시뮬레이션을 이겼다. 안 보이는 NPC에게 들키는 것은 판정이 맞아도 억울했기에, 화면 밖의 충분히 먼 NPC는 어떤 사건에 대해 듣기를 반으로 줄였고, 그러자 게임이 곧바로 더 재미있어졌다. 시야는 멀어질수록 넓어졌다 좁아지는 관 모양이고, 경계 밖 1cm는 절대 못 보고 안 1cm는 길어야 몇 초 안에 본다 (요소만, [Walsh, Game AI Pro 2 28장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf)).

1인칭 쪽에서는 디스아너드의 경비가 모름, 의심, 앎, 수색의 단계를 지나고, 식은 뒤에도 처음 상태로 완전히 돌아가지 않는다 ([Softpedia](https://games.softpedia.com/blog/Dishonored-Diary-The-Hit-and-Miss-A-I-299764.shtml)). 디스아너드 2의 GDC 2017 발표는 여러 NPC의 협응, 잠입과 수색을 위한 공간 추론, 대사와 동작을 고르는 데이터 기반 규칙 체계를 다뤘다 ([GDC Vault](https://gdcvault.com/play/1024159/contactUs), [Game Developer](https://gamedeveloper.com/design/video-inside-the-ai-design-of-i-dishonored-2-i-)). 그러나 디스아너드 2는 의심을 경비가 시야 원뿔 안에서 가만히 있는 동안 차오르는 번개 아이콘으로도 보였다 (팬 자료, [itch.io 분석](https://n2h-games.itch.io/stealth-game-prototype/devlog/849809/mechanical-breakdown-enemy-behavior)). 더 라스트 오브 어스의 감염자는 인간 사냥꾼보다 약 여섯 배 잘 듣지만 모를 때는 덜 듣고, 소리를 듣기 시작하면 들뜬 상태가 되어 플레이어가 들키기 전에 대응할 틈을 준다. 들키면 자극 쪽으로 돌아서 비명을 질러 플레이어에게 알린다 (요소만, [Botta, Game AI Pro 2 33장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter33_Infected_AI_in_The_Last_of_Us.pdf)). 파트 II는 앎과 모름 사이에 중간 단계를 더했고, 적이 서로 이름을 부르며 개는 냄새로 쫓는다 (요소만, [GameSpot](https://www.gamespot.com/articles/the-last-of-us-2s-upgraded-enemy-ai-will-make-for-/1100-6470119/)). **의심은 앎과 다른 몸이어야 하고, 식은 뒤의 몸은 처음과 달라야 한다.** 19 §5.1의 식는 것(놀람, 겁, 경계)과 안 식는 것(원수, 낙서)도 몸에 남아야 읽힌다. 경계가 남은 놈은 평소보다 자주 두리번거리고, 손을 무기 가까이에 둔다(추론). 스카이림의 NPC 몸짓과 워호스의 NPC 애니메이션 의도에 대한 1차 출처는 이번 조사에서 찾지 못했다.

### 수색과 호기심: 애니메이터의 둘러보기 클립 가운데서 고른다

수색은 계산이 아니라 보이는 연기다. 더 라스트 오브 어스의 감염자는 애니메이터가 만든 둘러보기 클립 묶음에서, 아직 안 본 칸을 가장 많이 드러내면서 최근에 쓰지 않은 클립을 골라 튼다. 가까운 곳을 뒤질 때는 예측할 수 없는, 무작위처럼 보이는 순서로 재빨리 사방을 보고, 먼 곳을 뒤질 때는 짧고 긴 움직임을 섞는다. 결과는 그럴듯하게 정신없어 보였다. 정보를 나누지 않는 감염자는 너무 둔해 보여서 따라가기 기술을 더했고, 스토커는 어둠 속에서 엄폐물 사이를 옮기며 언뜻언뜻만 보인다 (요소만, [Botta](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter33_Infected_AI_in_The_Last_of_Us.pdf)). 인간 적은 플레이어를 놓쳤을 때 그 사실을 플레이어에게 분명히 보이는 방식으로 서로 알려야 했고, 동료가 죽으면 알아채야 했다. 포커스 테스트에서 전투 한 바퀴가 2분이던 것을, 플레이어가 마지막으로 보인 자리에서 5m 벗어나면 다가가게 해서 약 30초로 줄였다. 수색꾼은 가장 좋은 자리로 걸어가 동작을 틀고, 결정은 대사로 전한다. 구현 결정의 절반이 플레이어의 플레이 영상을 보고 내려졌다 (요소만, [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)). 1인칭의 에일리언은 일부러 비효율적인 순서로 뒤지고 되돌아가며 정해 둔 지점에서 멈춰 돌아본다 ([Thompson](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation)). 디스아너드 2의 놓친 경비는 한동안 뒤진 뒤 순찰로 돌아간다 (팬 자료, [itch.io 분석](https://n2h-games.itch.io/stealth-game-prototype/devlog/849809/mechanical-breakdown-enemy-behavior)). 호기심은 블랙리스트의 문처럼 멈춤, 바라봄, 혼잣말, 다가가 훑기의 순서로 보인다(요소만). **손으로 키를 잡는 우리 규칙에 가장 잘 맞는 수색은 TLOU의 방식이다.** 애니메이터가 둘러보기 클립 여러 개를 만들고 코드는 그중 무엇을 언제 틀지만 고른다(추론). 20 §2.11의 20초 수색과 활을 든 채 두리번거리는 궁수가 그대로 이 꼴이다.

### 겁과 굳기: 겁은 달아나는 몸으로, 굳기는 숨 쉬는 정지로

겁은 달아나는 몸과 하지 않는 일로 보인다. 헤일로의 그런트가 쉽게 달아나고 엘리트의 죽음에 공황에 빠지는 것, F.E.A.R.의 병사가 동료가 죽은 곳에 들어가기를 거부하는 것이 그렇다(2장). 몬스터 헌터의 약한 몬스터는 절뚝이며 둥지로 가고 지치면 침을 흘리며, 토탈 워의 다친 짐승은 숨쉬기와 걸음과 공격이 바뀐다 (둘 다 요소만, 5장). 20 §2.11의 겁 많은 졸개가 제 은닉처를 확인하러 가고, 겁에 질린 놈만 흙바닥에서 뛰다가 두더지에게 먼저 먹히는 것도 같은 줄기다.

굳기는 가장 쉽게 오해받는 신호다. 에일리언은 플레이어를 보면 굳은 뒤 다가온다 (검색 발췌, [PC Gamer 미리보기](https://pcgamer.com/alien-isolation-preview-hands-on-with-creative-assemblys-ambitious-sci-fi-horror/2)). 리썰 컴퍼니의 호두까기 인형은 훑는 동안만 굳은 사람을 못 본다(2장). **훑는 상태가 평소와 다르게 보여야 플레이어가 언제 굳어야 하는지 안다.** 우리 소굴에서 모두가 굳는 순간도 같다. 다만 셋을 지켜야 한다(추론). 굳기는 한꺼번에 오지 않고 울림에 가까운 놈부터 이웃끼리 수백 밀리초씩 엇갈려 물결처럼 번진다(6장의 도의 수치). 굳은 몸은 평소 대기와 달라야 한다. 고개를 들거나 땅을 내려다보고, 숨을 참고, 몸을 웅크린다. 그리고 무엇보다 **네트워크가 멈춘 화면과 달라야 한다.** 모든 NPC가 한꺼번에 제자리에 서는 모습은 클라이언트에게 스냅샷이 끊긴 화면과 똑같기 때문이다. 하던 동작의 한 프레임을 잡고, 그 위에 손으로 키를 잡은 숨과 떨림의 더하기 층을 놈마다 다른 박자로 얹으면 된다. 슈로프가 한 프레임 대기 자세 위에 서로 엇갈린 더하기 층을 얹어 대기 동작을 값싸게 흔든 방법이다 (일반, [Shroff](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter36_Realizing_NPCs_Animation_and_Behavior_Control_for_Believable_Characters.pdf)). 마지막으로 굳기에는 보이는 시작과 끝이 있어야 한다. 풀릴 때도 숨을 내쉬며 하나씩 풀려야 플레이어가 위험이 지나간 것을 안다.

### 신고와 가리키기: 소식은 몸이 나르고, 읽히는 것은 멈춤이다

목격자가 경비를 데려오는 고리는 히트맨이 가장 잘 알려진 예다. 떨어진 무기를 본 민간인이 경비를 데리러 뛰어가고, 경비가 와서 치운다. 47에게 제압당하기 전에 그를 본 피해자는 가장 가까운 경비에게 알린다 (요소만, [PC Gamer](https://pcgamer.com/hitmans-npc-ai-could-mean-a-return-to-form-for-agent-47), 팬 자료 [Hitman 위키](https://hitman.fandom.com/wiki/NPC)). 1인칭의 킹덤 컴: 딜리버런스 1, 2에서도 플레이어들은 목격자가 경비를 데리러 달려가고 구경꾼이 살인 뒤 경비를 부른다고 전하지만 공식 설명은 찾지 못했다 (팬 자료, [Steam KCD1](https://steamcommunity.com/app/379430/discussions/0/1636417404917077507), [Steam KCD2](https://steamcommunity.com/app/1771300/discussions/0/597394861184809301)). 2편은 하루 일과를 가진 NPC 약 2,400명을 시뮬레이션하고 그 절반쯤이 한 도시에 산다 ([GDC Vault](https://gdcvault.com/play/1035718/Supporting-Thousands-of-NPCs-in)). F.E.A.R.는 장소의 이름표로 자리를 말로 가리켰다(2장). 슈로프는 자리를 옮기려는 NPC가 먼저 다른 NPC에게 지시하는 짧은 동작을 하는 식으로, 의도를 미리 알리는 작은 행동을 권했다 ([Shroff](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter36_Realizing_NPCs_Animation_and_Behavior_Control_for_Believable_Characters.pdf)).

**우리 고블린은 소리치지 않으므로 이 모두를 몸으로 옮긴다.** 블랙리스트의 문처럼 읽히는 것은 멈춤이다(추론). 본 놈이 범행 앞에서 멈춰 보고, 종종걸음으로 가고, 경비 앞에서 멈춰 팔을 끌고, 경비가 가리키는 팔을 따라 고개를 돌린 다음에야 움직인다. 멈춤마다 플레이어가 읽을 자세가 하나씩 있다. 손짓을 얼마나 잡아야 1인칭에서 읽히는지는 공개된 연구가 없다(공개 수치 없음). 8.3절에 시작값을 적었다.

### 시선: 고개가 돌지 않았으면 못 본 것이다

시선은 1인칭에서 가장 값싸고 강한 신호다. 헤일로는 주의의 초점을 플레이어에게 알리는 네 통로 가운데 하나로 꼽았다 ([헤일로 GDC 2002 슬라이드](https://www.jmeiners.com/shamans/papers/ai/the_illusion_of_intelligence.pdf)). 에일리언은 제가 바라보는 것만 알아채므로 머리와 몸의 부분이 따로 움직인다 ([PlayStation Blog](https://blog.playstation.com/archive/2014/10/07/creative-assembly-brought-iconic-monster-life-alien-isolation)). **19 §5.2의 "고개가 돌지 않았으면 못 본 것이다"는 이 1인칭 선례와 같은 규칙이다**(추론). 둠의 악마는 머리, 가슴, 엉덩이를 IK로 돌려 늘 플레이어를 향한다 ([80.lv](https://80.lv/articles/cyber-demons-the-ai-of-doom)). 흔한 실무는 바탕 동작 위에서 목과 머리를 표적 쪽으로 돌리는 바라보기 조정기다. 눈이 머리보다 빨리 먼저 가고 머리가 따르며, 회전에는 한계를 두고, 표적이 어떤 각(흔히 45도)을 넘으면 몸이 돈다 (일반, [Vulkan 문서](https://docs.vulkan.org/tutorial/latest/Advanced_glTF/Procedural_Animation_IK/05_look_at.html), [Unreal 포럼](https://forums.unrealengine.com/t/have-npcs-rotate-head-towards-player-in-range/151532)). 학계의 시선 모델은 눈, 머리, 몸통을 따로 다루되 서로 묶고, 시선을 옮기는 동안 머리와 몸통으로 감정을 보인다 (일반, [DTIC 논문](https://apps.dtic.mil/sti/pdfs/ADA554829.pdf)). 하프라이프 2의 페이스포저는 표정과 함께 몸짓, 손짓, 무대 지시를 짰고, 표정 체계는 에크만의 동작 단위를 따른다 ([Valve 개발자 위키, Choreography](https://developer.valvesoftware.com/wiki/Choreography), [Valve 개발자 위키, 표정 입문](https://developer.valvesoftware.com/wiki/Facial_Expressions_Primer)). 더 라스트 오브 어스는 보이는지를 잠입 중에는 가슴의 한 점, 전투 중에는 머리 꼭대기로만 쟀다. 관절 여럿으로 재면 엄폐가 플레이어에게 예측되지 않았기 때문이다 (요소만, [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)). 19 §5.2가 머리, 가슴, 손 세 점을 섞어 점수를 내지 않는 까닭과 같다.

손으로 키를 잡는 우리 규칙과 부딪치는 곳이 여기다. 시선을 코드로 돌리는 것(둠의 초점 추적, 흔한 바라보기 조정기)은 손 IK가 아니다. 우리 코드(`game/actors/body.gd`의 `turn_head`)는 이미 클립 위에서 목과 머리를 코드로 돌리고, 서 있을 때는 무작위로 두리번거린다. 8.6절에 디자이너가 정할 일로 적었다.

### 무리의 박자: 0.3초 엇갈림, 자리 수, 가장 관련 있는 하나

같은 클립을 거의 같은 때에 트는 두 NPC, 곧 쌍둥이 동작은 쉽게 눈에 띄고 착각을 깬다. 마이클 도는 공유 칠판에 최근에 튼 클립을 적고 정해진 창 안에서는 같은 클립을 거절하게 했다. 좋은 값은 평소 동작 1초, 반응 동작 300ms였다. 200ms 아래로 엇갈리면 구분되지 않고, 500ms를 넘으면 너무 늦게 반응하는 것처럼 보인다. 총소리나 폭발에 대한 반응은 오래 늦추면 안 된다 (일반, [Dawe, Game AI Pro 2 6장](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter06_Preventing_Animation_Twinning_Using_a_Simple_Blackboard.pdf)). 슈로프는 같은 때에 맞춰진 행동이 불신을 깬다고 보고, 긁기, 체중 옮기기, 둘러보기 같은 한 번짜리 클립으로 반복을 흐트러뜨렸다. 플레이어가 이해하지 못하는 일은 일어나지 않는 것과 같다는 것이 그의 결론이다 ([Shroff](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter36_Realizing_NPCs_Animation_and_Behavior_Control_for_Believable_Characters.pdf)). 둠의 공격 토큰은 한꺼번에 덤비는 악마 수를 막아 예고 하나하나가 읽히게 한다 ([80.lv](https://80.lv/articles/cyber-demons-the-ai-of-doom)). 헤일로는 종족의 역할이 한결같아 무리 전체를 예측할 수 있게 했다(2장). 히트맨: 앱솔루션은 약 1,200명의 군중이 저마다 작은 AI를 갖고 콘솔에서 30fps로 돌았다 (요소만, [GDC Vault](https://gdcvault.com/play/1015315/Crowds-in-Hitman), [MCV](https://mcvuk.com/?p=99805)). 반대로 레프트 4 데드에서는 여러 특수 감염자의 신호가 겹치면 플레이어를 속였다 ([TechRaptor](https://techraptor.net/content/10-years-of-left-4-dead)).

**도의 수치는 궁수가 하나씩 일어서는 장면에 바로 쓰인다**(추론). 이웃 사이 200~500ms는 연쇄 반응으로, 200ms 아래는 발맞춘 칼군무로, 500ms 위는 늦거나 따로 노는 것으로 읽힌다. 19 §5.3은 칼군무의 까닭을 지연이 아니라 누가 소식을 받고 누가 움직이느냐로 보고 사건마다 자리 수를 정했다. 도의 방법은 그 위에 얹는 마지막 겹이다. 자리를 받은 놈들끼리도 같은 반응 클립은 이웃이 0.3초 안에 다시 쓰지 않는다.

## 4. 친구의 3인칭 몸은 손에 든 것, 겨눈 곳, 지금의 상태를 늘 보인다

1인칭 팀 게임은 3인칭 몸이 1인칭 화면과 같은 정보를 싣게 만든다. 무엇을 들었나, 어떤 상태인가, 어디를 겨누나다. 몸이 싣지 못하는 것은 손짓(가리키기, 표정)이나 HUD로 물러났다.

발로란트는 1인칭과 3인칭 모두에서 무기 전체를 보고 한 총을 다른 총과 헷갈리지 않아야 한다는 원칙을 세우고, 무기마다 실루엣, 탄창 자리, 장전 손잡이 같은 고유한 표식을 주었다. 3인칭 총구 불꽃은 모양, 쓰임, 위력을 비추는 사투리처럼 갈랐고, 3인칭 총소리는 나를 향해 쏘는지 비켜 쏘는지에 따라 달라지며, 바닥 소리는 방향을 알려 주므로 한결같이 둔다. 재장전과 꺼내기는 두세 박자의 알아볼 수 있는 박자를 가져서 총의 상태와 준비되는 때를 알린다. 보되 들으라는 것이 팀의 구호다 ([Riot, 발로란트 무기는 어떻게 만들었나](https://playvalorant.com/en-us/news/dev/how-the-valorant-arsenal-was-built/)). 스킨은 남에게 보이는 모델만 바꾸고 원래 무기의 1인칭과 3인칭 실루엣에 맞아야 한다 ([Riot, 무기 스킨](https://playvalorant.com/en-us/news/dev/the-craft-and-fantasy-of-valorant-weapon-skins)). 오버워치는 대기 자세부터 공격 태세를 보이고 스킨이 실루엣을 지킨다(1장).

협동 1인칭 게임은 더 거칠게 푼다. 레프트 4 데드의 생존자는 체력이 낮으면 눈에 띄게 절뚝이고 느려지며 투덜댄다. 그래도 화면에는 동료의 체력 줄이 따로 있고, 감염자 팀은 생존자의 윤곽선을 피해에 따라 초록, 노랑, 빨강으로 본다 (팬 자료, [Prima 공략](https://primagames.com/eguides/left-4-dead-2-eguide/essentials/movement-and-combat/health-and-life), [bit-tech](https://bit-tech.net/reviews/gaming/pc/complete-guide-to-left-4-dead/8/)). 리썰 컴퍼니의 몸짓은 춤(1번)과 가리키기(2번) 둘뿐이고, 공략들은 마이크 없이 적이나 물건을 동료에게 보이는 주된 방법으로 가리키기를 꼽는다. 몸짓에는 게임상의 효과가 없다 (팬 자료, [Dot Esports](https://dotesports.com/general/news/how-to-emote-in-lethal-company), [Prima](https://primagames.com/gaming/all-emotes-in-lethal-company-explained)). R.E.P.O.는 숫자 키로 고르는 눈의 표정을 다른 플레이어가 실시간으로 보고, 표정은 섞을 수 있다. 첫 큰 업데이트에서 들어왔다 (팬 자료, [GamerBlurb](https://gamerblurb.com/articles/repo-how-to-change-expressions), [Yahoo](https://tech.yahoo.com/gaming/articles/repos-next-matchmaking-expressions-no-134158538.html)). 씨 오브 시브즈는 1인칭 전용이고 3인칭은 몸짓, 앉기, 미리보기에만 나온다 (팬 자료, [Pro Game Guides](https://progameguides.com/sea-of-thieves/can-you-play-sea-of-thieves-in-third-person/)). 모드하우는 1인칭 조준이 3인칭 몸으로 새는 값을 보여 준다. 엉덩이가 마우스를 따라 돌아 베기 조작이 상대에게 미리 보이지만, 3인칭 동작이 그것을 가린다는 불만이 이어진다(2장). 레프트 4 데드, 딥 락 갤럭틱, 씨 오브 시브즈, 리썰 컴퍼니가 동료에게 든 물건을 어떻게 움직이는지에 대한 개발자 출처와, 친구가 든 물건이 몇 미터까지 알아보이는지에 대한 측정은 찾지 못했다.

**우리 게임으로 옮기면 친구의 몸이 늘 보여야 할 것은 다섯이다**(추론). 하나, 무장했는지와 무엇을 들었는지다. 다섯 칸 규칙(04 §2.0)에서 오른손 무기, 왼손 방패나 횃불, 칸에서 꺼낸 물약, 던질 것, 두 손으로 든 큰 장물, 입으려고 든 갑옷은 저마다 쥐는 자세와 실루엣이 달라야 한다. 발로란트가 총마다 요구한 것과 같다. 둘, 겨눈 곳이다. 던지기와 휘두르기의 방향이 마우스에서 나오므로 3인칭의 머리와 몸통이 조준을 먼저 따라가야 친구가 읽는다. 모드하우의 교훈이다. 셋, 쓰는 박자다. 물약 마시기, 3초 동안 갑옷 입기, 꾹 눌러 겨누는 던지기가 두세 박자로 갈리면 친구는 지금 그가 무방비인지 안다. 넷, 몸 상태다. 다섯 칸의 무게로 느려질 때 숙인 몸과 끌리는 걸음, 숨이 찰 때 들썩이는 어깨(헐떡임은 8m 안에서 들린다, `combat.breath.hear_m`), 다쳤을 때의 절뚝임, 소굴에서 묶여 줄에 끌려가는 몸, 먹이 창고에서 굳은 채 말만 하는 몸이 그렇다. 다섯, 규칙이 걸린 물건이다. 두목이 되는 왕관(뛰면 떨어진다), 마스티프가 무는 뼈, 지하감옥의 모자, 소굴 물건에 긁힌 낙서는 친구의 몸에서도 멀리서 실루엣으로 보여야 한다.

친구의 휘두르기에는 예고가 거의 없다. 누르는 순간 나가기 때문이다. 프렌드슬롭에서는 그것이 비명과 탓의 재료가 된다. 다만 **탓이 공정하려면 맞은 친구가 적어도 칼을 든 자세와 겨눈 방향은 미리 볼 수 있어야 한다**(추론). 헤일로가 피할 것으로 꼽은 고장 나 보이는 일, 블랙리스트가 겪은 안 보이는 원인의 억울함과 같은 줄기다. 3인칭 몸이 칼의 회전과 반대 베기까지 받도록 `swing_pose`에 회전을 보내는 일은 테크 리드의 남은 일로 이미 잡혀 있다.

## 5. 요소만: 1인칭 밖의 게임에서 하나씩만 빌린다

1인칭이 아닌 게임은 카메라가 등 뒤나 위에 있어서, 1인칭이라면 보이지 않을 것을 보여 준다. 그래서 규칙 전체가 아니라 요소 하나씩만 빌린다. 그런데도 수치와 실패 사례는 이쪽이 가장 촘촘하다.

| 게임(시점) | 빌릴 요소 하나 | 우리에게 | 주의 |
|---|---|---|---|
| 스플린터 셀 블랙리스트 (3인칭) | 같은 거리와 시간, 다른 동작과 혼잣말. 변화를 알아챈 경비는 멈추고, 보고, 혼잣말하고, 훑으며 지나간다. 화면 밖 먼 NPC의 듣기를 반으로 줄이자 바로 재미있어졌다 ([Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf)) | 19 §5.2가 이미 문과 게이지, 단계별 혼잣말을 가져왔다 | 3인칭 카메라는 등 뒤를 보여 준다. 1인칭은 소리가 더 일한다 |
| 스플린터 셀 카오스 세오리 (3인칭) | 감독 클린트 호킹은 사실적인 현대 조명이 숨었는지 읽기를 훨씬 어렵게 만든다고 했다. 카오스 세오리는 그림자가 진해도 빛 게이지를 남겼다 ([PC Gamer](https://pcgamer.com/games/sim/the-director-of-the-best-splinter-cell-game-reckons-that-modern-lighting-engines-are-making-stealth-games-so-much-harder-to-read), [FRVR](https://frvr.com/blog/news/splinter-cell-designer-says-one-of-the-difficulties-with-modern-stealth-games-is-realistic-lighting/)) | 어두운 소굴은 실제 조명에서 시험한다 | 게이지는 UI다. 우리는 몸과 소리로 대신한다 |
| 더 라스트 오브 어스 1과 파트 II (3인칭) | 봤다 게이지 1~2초, 한 점 가시성, 소리를 들으면 들뜬 상태, 애니메이터 클립에서 고르는 수색, 보일 수 없는 기능은 자른다, 파트 II의 더 긴 근접 예고 ([McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf), [Botta](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter33_Infected_AI_in_The_Last_of_Us.pdf)) | 수색 클립 고르기는 손으로 키를 잡는 규칙과 그대로 맞는다 | 수치는 3인칭 잠입 기준이다 |
| 히트맨 (3인칭) | 목격자가 경비를 데려온다 ([PC Gamer](https://pcgamer.com/hitmans-npc-ai-could-mean-a-return-to-form-for-agent-47)) | 20 §2.3의 신고와 같은 꼴을 목소리 없이 | 개발사 설명은 기사와 팬 위키뿐이다 |
| 레드 데드 리뎀션 2 (3인칭) | 애니메이션 약 30만 개(GTA 6은 60만 개 넘게). 인사와 시비를 누르고 있기로 거는 상호작용은 2014~2015년 애니메이션 부사장 마크 테넌트가 시제품을 만들었다 ([GamesRadar](https://www.gamesradar.com/games/grand-theft-auto/a-fundamental-red-dead-redemption-2-system-provided-the-basis-for-how-gta-6s-npcs-work-but-it-was-nearly-cut-because-of-an-ambitious-rockstar-studio-head/), [TechRadar](https://techradar.com/gaming/rockstar-reveals-it-built-a-gta-6-team-that-focused-solely-on-creating-more-realistic-npcs-with-over-600-000-animations-twice-as-many-as-red-dead-redemption-2-had)) | 빌릴 것은 상호작용 하나다. 양은 따라 할 수 없다 | NPC 몸짓 규칙에 대한 1차 출처는 찾지 못했다 |
| 야숨의 보코블린 (3인칭) | 일상이 보이는 사회. 새벽에 깨고, 익는 고기를 찾으면 춤판을 벌이고, 제 말로 떠들고, 벌과 번개에서 비명 지르며 달아나고, 기절한 동료를 밀치고 떨어진 무기를 줍고, 위협받으면 손에 닿는 것을 던진다 ([NintendoSoup의 닌텐도 트리하우스 요약](https://nintendosoup.com/bokoblin-behave-legend-zelda-breath-wild/amp), [GamesRadar](https://gamesradar.com/i-just-learned-breath-of-the-wilds-bokoblins-chat-with-their-friends-and-now-i-feel-bad-for-killing-them)) | 소굴의 하루(20 §2.7)와 단짝, 원수(20 §2.5)를 몸으로 | 2차 요약이다 |
| 다크 소울과 엘든 링 (3인칭) | 다크 소울 3에서 뒤로 뺀 무기는 곧 공격이었다. 엘든 링에는 다른 프롬 게임보다 지연 공격이 꽤 많고, 이른 구르기를 노리는 보스가 세계적인 밈이 되었다. 적이 부자연스럽게 움직여 뇌가 때를 못 잰다는 불만이 나왔다 ([Automaton](https://automaton-media.com/en/news/20220316-10577/), 팬 자료 [Steam 토론](https://steamcommunity.com/app/1245620/discussions/0/3719440044270966891), [PC Gamer](https://pcgamer.com/elden-ring-dataminer-explains-why-enemies-smack-you-when-you-reach-for-a-potion)) | 잡는 동작은 잡는 동안에도 다른 자세나 소리로 보인다 | 찬성하는 쪽은 박자 변화를 도전으로 본다 |
| 몬스터 헌터 (3인칭) | 체력 막대가 없다. 약해지면 절뚝이며 둥지로 가고, 지치면 침을 흘리거나 먹으러 가며, 부서진 부위가 보인다 (팬 자료, [Steam 토론](https://steamcommunity.com/app/582010/discussions/0/3203652426719075545), [PlayStation LifeStyle](https://www.playstationlifestyle.net/?p=636307); [Game Developer](https://gamedeveloper.com/business/the-ways-of-a-monster-hunter), [GamesRadar](https://www.gamesradar.com/we-were-beginners-when-it-came-to-online-games-the-making-of-monster-hunter)) | 고블린과 몬스터의 체력과 지침을 몸으로 | 체력 약 30%에서 절뚝인다는 수치는 플레이어 관찰이다 |
| 포 아너 (3인칭 중세 근접) | 네트워크가 예고를 깎는 수치와 회복 시간을 맞춘 기록 ([Ubisoft](https://ubisoft.com/en-gb/game/for-honor/news-updates/9OPowoU28h2YRO8zSvw5z/testing-grounds-how-attacks-are-changing)) | 6장 | 대인전 수치다. 우리는 PvE 협동이다 |
| 대전 게임 프레임 데이터 (2D, 3D) | 반응 하한, 이른 실루엣 변화, 시작, 활성, 회복 프레임 ([Infil](https://ki.infil.net/reaction.html), [Wiktionary 용어집](https://en.wiktionary.org/wiki/Appendix:Glossary_of_fighting_games), [Prima SFV 용어집](https://primagames.com/eguides/street-fighter-v-eguide/glossary), [SuperCombo MK1 용어집](https://srk.shib.live/w/Mortal_Kombat_1/Glossary)) | 6장 | 고수의 수치다. 우리 친구들은 대개 초보다 |
| 하데스 II (탑다운) | 적의 동작만 보고는 공격 범위를 알 수 없다는 불만과, 이것을 읽힘의 문제로 본 비평 (팬 자료, [Steam 토론](https://steamcommunity.com/app/1145350/discussions/0/4358999171577820101/?ctp=3), [nex-3](https://nex-3.com/blog/hades-ii-has-a-legibility-problem/)) | 예고는 때뿐 아니라 범위도 보인다. 옆 베기는 넓게, 찌르기는 좁게(`half_arc_deg`) 몸이 말해야 한다 | 비평가와 플레이어의 의견이다 |
| 할로우 나이트와 실크송 (2D) | 할로우 나이트의 보스는 플레이어의 자리에 반응해 공격을 골랐고 실크송의 보스는 먼저 건다. 기자는 그래서 더 자주 당했다고 정리했다 ([GamesRadar](https://www.gamesradar.com/games/platformer/compared-to-hollow-knight-silksong-reworked-how-the-bosses-pick-their-attacks-and-suddenly-i-realize-why-i-got-crushed-so-often)) | 무엇을 고르는지도 읽힘의 일부다 | 기자의 정리다 |
| 리그 오브 레전드 (탑다운) | 실루엣이 알아보기의 가장 중요한 하나다. 어둠 속에서 어떻게 보이나로 시험하고, 실루엣이 힘의 근원(활은 원거리, 지팡이는 주문)과 바라보는 쪽을 보이며, 크기가 역할을 귀띔한다. 동작은 두 번째 구별 수단이고, 꾸밈 동작이 경쟁에서 이득을 주면 안 된다 ([Riot, Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)) | 고블린 역할의 실루엣이 무기로 역할을 보인다(궁수는 활, 경비는 올가미) | |
| 토탈 워: 워해머 II (전략) | 큰 짐승은 한 팔다리가 동작을 이끌고 다음으로 넘긴다. 큰 예비 동작, 잡은 자세, 다음 자세로의 빠른 전환, 발 디딜 때 무릎이 꺾였다 튀었다 다시 꺾이는 흔들림, 몸부림과 망설임이 무게를 만든다. 다치면 숨, 걸음, 공격이 바뀐다 ([80.lv, 짐승 애니메이션](https://80.lv/articles/a-look-at-beast-animation)) | 마스티프, 두더지, 거인 같은 큰 위협 | 위에서 내려다보는 카메라다 |

표에서 가장 무거운 요소는 셋이다. 첫째, 엘든 링의 반발은 **잡는 동작이 그 자체로 읽힐 때만 공정하다**는 것을 보여 준다. 같은 뒤로 뺀 자세가 어떤 때는 곧, 어떤 때는 한참 뒤에 터지면, 플레이어는 박자가 아니라 게임을 탓한다. 둘째, 몬스터 헌터의 절뚝임과 둥지로 가기는 체력 막대 없이 고블린의 상태를 보이는 가장 직접적인 본보기다. 셋째, 토탈 워의 한 팔다리 원칙은 1인칭에서 더 중요하다. 3m 마스티프나 거인은 가까이 오면 화면을 다 채우므로 한 번에 한 가지만 분명해야 한다(추론).

## 6. 읽는 데 0.3초, 지연이 그 절반을 먹는다: 예고와 반응의 수치

### 반응 시간: 소리가 빛보다 빠르고, 선택지마다 느려진다

실험실에서 대학생 나이의 단순 반응은 소리에 약 160ms, 빛에 약 190ms다. 선택해야 하는 반응은 선택지 수의 로그에 비례해 느려지고(힉의 법칙), 자극보다 약 300ms 앞선 경고가 가장 빠른 반응을 낳는다 (일반, [Wikipedia, Mental chronometry](https://en.wikipedia.org/wiki/Mental_chronometry)). 게임에서 버튼으로 재는 평균은 약 265ms로, 60fps의 약 16프레임이다. 16프레임 이상의 동작은 그 하나만 기다리고 입력이 작을 때만 꽤 꾸준히 반응할 수 있다 (요소만, [Infil](https://ki.infil.net/reaction.html)). 포 아너는 200ms 아래로 꾸준히 반응하는 플레이어를 아주 드물다고 보았고, 그들도 그 속도로는 가벼운 공격과 무거운 공격을 믿을 만하게 가르지 못해서 빠른 공격을 막는 것은 반응이 아니라 읽기가 된다고 했다 (요소만, [Ubisoft](https://ubisoft.com/en-gb/game/for-honor/news-updates/9OPowoU28h2YRO8zSvw5z/testing-grounds-how-attacks-are-changing)). 커뮤니티 제안서는 300ms를 반응할 수 있는 가장 빠른 공격, 200ms를 반응할 수 없는 공격으로 두자고 했다 (팬 자료, [커뮤니티 문서](https://docs.google.com/document/d/1Pl3JMvIPnI42Ru5_lQCGT7L2Zayr-Q0IilKSNf696ys/mobilebasic)). **소리가 빛보다 약 30ms 빠르고 화면 밖에서도 들리므로, 화면 밖에서 시작할 수 있는 예고는 소리로 시작하고 몸이 확인한다**(추론).

### 예고 길이: 중요한 것은 고유한 자세가 나오는 때다

킬러 인스팅트의 예가 가장 쓸모 있다 (요소만, [Infil](https://ki.infil.net/reaction.html)). 사브레울프의 15프레임(250ms) 점프 베기는 사실상 반응할 수 없다. 자고의 19프레임(약 317ms) 내려찍기는 칼이 첫 몇 프레임 안에 머리 위로 솟는 강한 그림 신호가 있어서 반응할 수 있다. 글래시우스의 27프레임(450ms) 공격은 그것만 위협일 때는 쉽지만 섞기 속에서는 어렵다. 대부분의 점프(약 45프레임, 750ms)는 초보도 반응한다. 첫 20프레임에 거의 움직임이 없는 30프레임 동작은 반응할 수 없다. 두 선택지가 같은 속도로 시작하는 50 대 50 섞기는 설계상 반응할 수 없다 ([Wiktionary 용어집](https://en.wiktionary.org/wiki/Appendix:Glossary_of_fighting_games)). **클립의 시작부터가 아니라 크고 고유한 실루엣 변화가 나오는 때부터 잰다.** 읽는 자세를 첫 몇 프레임에 내고 잡는다(추론). 쿠퍼는 크고 아픈 공격일수록 예고를 길게 하라고 했고, 실무 글은 크고 무거운 것일수록 느리고 쿠션과 예비 동작이 길며 크기는 작고 빠른 캐릭터와의 대비로 읽힌다고 한다 (일반, [Cooper 발췌](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games), [Animation Mentor](https://www.animationmentor.com/?p=101320)).

우리 지금 값은 이렇다. 몬스터와 NPC의 예비 동작은 어떤 자료가 뭐라 하든 0.5초보다 짧지 않고(`combat.monster_attack.startup_min_s`, 04 §3.9), 모양별 기본값은 찌르기와 물기와 던지기 0.5초, 옆 베기와 쏘기 0.6초, 머리 위에서 내려베기 0.7초, 짓누르기 0.8초다. 예비 동작이 0.9초 이상이거나 몸이 크면, 그리고 원거리 공격은 모두 `lock` 때 무기가 번쩍인다(`glint_min_s`). 회복은 0.4초보다 짧지 않다(`recovery_min_s`). 말 탄 강도는 하려는 짓을 적어도 0.9초 먼저 자세로 보이고(`road.bandits.tell_s`, 16 §2.4.1), 마스티프는 멈춰 노려본 뒤 1.0초 만에 온다(`mastiff.tell_s`).

### 자세를 얼마나 잡아야 읽히나: 공개 수치가 없다

게임에서 자세를 읽히게 하려면 몇 초 잡아야 하는지를 잰 공개 연구는 찾지 못했다(공개 수치 없음). 가장 가까운 수치는 넷이다. 같은 사건에 대한 반응 클립의 엇갈림 300ms(도), 버튼 반응의 하한 약 265ms(Infil), 더 라스트 오브 어스에서 보통 적이 보았다고 판정하기까지의 1~2초 ([McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf), 요소만), 리그 오브 레전드가 귀환 꾸밈 동작에 요구한 원 안 2초 이상 ([Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/), 요소만)이다. 리썰 컴퍼니의 호두까기 인형은 평균 약 12.5초를 훑고 마지막에 1~4초 멈춘다 (팬 자료, [Lethal Company 위키](https://lethalcompany.wiki.gg/wiki/Nutcracker)). 그래서 **세 층으로 나눈다**(추론). 알아챔 같은 바뀌는 순간은 0.3초(19 §5.2의 고개 멈춤과 같다), 하려는 짓은 적어도 0.9~1.0초(말 탄 강도, 마스티프, 무너지는 물건의 `spots.events.precarious.crumble.telegraph_s` 1.0과 같다), 상태는 그 상태가 이어지는 내내 잡는다.

### 읽히는 거리: 스튜디오 수치는 없고, 우리 지각 거리에 맞춘다

캐릭터가 몇 미터까지 읽혀야 하는지 잰 스튜디오 출처는 찾지 못했다(공개 수치 없음). 발로란트 요원이 20~40m에서 읽혀야 한다는 말이 돌지만 Riot의 출처가 없어 쓰지 않는다 (확인 안 됨, [TechYorker](https://techyorker.com/?p=334315)). 대신 발로란트는 멀리 있는 캐릭터를 밝히고 적의 테두리를 거리에 따라 키웠으며, TF2는 여러 거리와 시점에서 알아보는 것을 요구로 적었다(1장). 더 라스트 오브 어스의 시야는 거리에 반비례해 좁아진다 (요소만, [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)). 블랙리스트의 결론은 플레이어가 NPC가 볼 수 있다고 믿는 것이 기준이라는 것이었다. **그러므로 NPC가 나를 알아챌 수 있는 거리에서 나도 그 NPC의 상태를 읽어야 한다**(추론). 19 §5.2에서 불빛 안의 시야는 30m이고, 어둠에서는 고블린의 어둠눈이 18m, 사람은 1.5m다. 어둠 속에서 고블린이 나를 알아채는 18m 안의 일은 사람 눈으로 보이지 않으므로, 몸이 아니라 웅얼거림과 발소리가 날라야 한다. 호킹이 말한 사실적 조명의 함정이 정확히 이 자리다.

### 네트워크: 클라이언트는 예고의 앞부분을 핑만큼 잃는다

포 아너의 공개 수치는 이렇다 (요소만, [Ubisoft](https://ubisoft.com/en-gb/game/for-honor/news-updates/9OPowoU28h2YRO8zSvw5z/testing-grounds-how-attacks-are-changing)). 오가는 시간이 100ms면 상대는 공격의 첫 100ms를 보지 못한다. 완전히 버퍼된 400ms 공격은 수비자에게 400ms가 보이고 반응 창은 300ms다. 지연 공격은 동작과 표시가 흔히 66ms 잘려서 400ms 공격이 333ms만 보이고 반응 창은 233ms가 되는데, Ubisoft는 이것을 높은 수준에서도 반응하기 어렵다고 보았다. 시험한 체계는 지연이 100ms 이하인 동안 모든 행동의 첫 100ms를 상대에게 숨겨서, 500ms짜리 가벼운 공격은 마지막 400ms만 보인다. 가벼운 공격의 회복은 700ms로 맞추고 일부 시작 공격은 500ms로 늦췄다 ([Ubisoft, 전투 체계 개선](https://www.ubisoft.com/en-gb/game/for-honor/news-updates/66WvNXYWFKSpanlTv5rXBQ/testing-grounds-fight-system-improvements)).

호스트가 판정하는 우리 게임에서는 셈이 이렇다(추론). 클라이언트는 호스트의 예고를 반 왕복과 보간 지연만큼 늦게 보고, 막거나 비키는 답은 다시 반 왕복만큼 늦게 호스트에 닿는다. 그래서 **클라이언트가 읽고 답할 시간은 대략 (맞는 때 − 읽는 자세가 나오는 때) − 핑(왕복) − 보간 지연**이다. 호스트 플레이어만 예고를 다 본다. 지금의 최소 예비 동작 0.5초에서 읽는 자세가 0.1초에 나온다고 치면 호스트는 0.4초를 갖지만, 핑 0.15초인 친구는 0.25초로 평균 반응 시간 아래이고, 핑 0.25초인 친구는 0.15초로 반응할 수 없다. 처음부터 자세를 보이는 말 탄 강도의 0.9초는 핑 0.15초에서 0.75초가 남아 초보도 반응하는 점프 길이와 같다. 회복 0.4초도 같은 셈으로 핑 0.15초의 친구에게는 0.25초의 틈이다. 물리 휘두르기가 닿는 데 걸리는 시간까지 빼면 그 틈은 거의 닫힌다. **예고와 틈은 호스트가 아니라 가장 늦은 친구에 맞춘다.**

### 수치 모음

| 무엇 | 값 | 출처 | 표시 |
|---|---|---|---|
| 단순 반응(대학생, 실험실) | 소리 약 160ms, 빛 약 190ms | [Mental chronometry](https://en.wikipedia.org/wiki/Mental_chronometry) | 일반 |
| 경고와 자극 사이 | 약 300ms일 때 반응이 가장 빠르다 | 같은 출처 | 일반 |
| 선택 반응 | 선택지 수의 로그에 비례해 느려진다 | 같은 출처 | 일반 |
| 버튼 반응 평균 | 약 265ms(60fps 약 16프레임) | [Infil](https://ki.infil.net/reaction.html) | 요소만 |
| 반응할 수 없음 | 15프레임(250ms) | 같은 출처 | 요소만 |
| 기다리던 하나에만 반응 | 19프레임(약 317ms), 첫 몇 프레임에 칼이 머리 위로 | 같은 출처 | 요소만 |
| 혼자면 쉽고 섞이면 어려움 | 27프레임(450ms) | 같은 출처 | 요소만 |
| 초보도 반응 | 약 45프레임(750ms) | 같은 출처 | 요소만 |
| 지연 100ms에서 사라지는 앞부분 | 100ms | [Ubisoft](https://ubisoft.com/en-gb/game/for-honor/news-updates/9OPowoU28h2YRO8zSvw5z/testing-grounds-how-attacks-are-changing) | 요소만 |
| 고수에게도 어려운 반응 창 | 233ms | 같은 출처 | 요소만 |
| 가벼운 공격의 회복 | 700ms로 맞춤 | [Ubisoft](https://www.ubisoft.com/en-gb/game/for-honor/news-updates/66WvNXYWFKSpanlTv5rXBQ/testing-grounds-fight-system-improvements) | 요소만 |
| 같은 반응 클립의 엇갈림 | 300ms(200 아래는 같아 보이고 500 위는 늦다), 평소 동작은 1초 | [Dawe](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter06_Preventing_Animation_Twinning_Using_a_Simple_Blackboard.pdf) | 일반 |
| 보았다고 판정하기까지 | 보통 1~2초(전투 중 짧고, 첫 만남 전 길다) | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) | 요소만 |
| 시야 경계 | 밖 1cm는 못 보고 안 1cm는 길어야 몇 초 | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf) | 요소만 |
| 놓친 뒤 다가가기 | 마지막 자리에서 5m, 전투 한 바퀴 2분에서 약 30초로 | [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf) | 요소만 |
| 꾸밈 동작이 원 안에 머무는 시간 | 2초 이상 | [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) | 요소만 |
| 동작 탐지기에 반응하는 거리 | 약 1.5m | [Thompson](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation) | |
| 호두까기 인형의 훑기 | 평균 약 12.5초, 마지막 멈춤 1~4초 | [Lethal Company 위키](https://lethalcompany.wiki.gg/wiki/Nutcracker) | 팬 자료 |
| 땅속 벌레의 예고 | 반 초~약 2초 | [Steam 토론](https://steamcommunity.com/app/1966720/discussions/0/4032474633926937250) | 팬 자료 |
| 화면의 개체 수 | 다크타이드 200까지, 히트맨 군중 약 1,200 | [Fatshark](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452), [GDC Vault](https://gdcvault.com/play/1015315/Crowds-in-Hitman) | 히트맨은 요소만 |
| 캐릭터가 읽혀야 하는 거리 | 스튜디오 수치 없음. 20~40m라는 말은 출처가 없다 | [TechYorker](https://techyorker.com/?p=334315) | 확인 안 됨 |

## 7. 실루엣, 어둠, 지연, 처음 보는 사람의 영상으로 시험한다

### 스튜디오들의 시험법

밸브는 콘셉트 단계에서 TF2 병과를 새까만 실루엣으로만 보이고 갈리는지로 통과시켰다 ([Valve NPAR 2007](https://cdn.cloudflare.steamstatic.com/apps/valve/2007/NPAR07_IllustrativeRenderingInTeamFortress2.pdf)). 리그 오브 레전드는 어둠 속에서 어떻게 보이는지 묻고, 모든 스킨을 모든 맵에서 확인했다 (요소만, [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)). 발로란트는 외부 업체가 저사양 기계에서 성능을 돌렸다 ([Riot](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity)). 헤일로는 같은 AI를 약한 적과 질긴 적으로 시험하고 난이도와 똑똑함을 설문으로 물었다 ([헤일로 GDC 2002 슬라이드](https://www.jmeiners.com/shamans/papers/ai/the_illusion_of_intelligence.pdf)). 더 라스트 오브 어스는 구현 결정의 절반을 플레이 영상을 보고 내렸고 (요소만, [McIntosh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter34_Human_Enemy_AI_in_The_Last_of_Us.pdf)), 블랙리스트는 크리에이티브 디렉터가 이유 없이 들켰다고 거듭 불평한 것이 화면 밖 듣기를 줄이는 수정으로 이어졌다 (요소만, [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf)). 실무 블로그들은 스프라이트를 검게 채워 약 3m 떨어진 화면에서도 읽히고 튀는지 보기, 실루엣 서너 개를 나란히 놓고 헷갈리는 짝 찾기, 아이콘 크기의 실루엣, 실눈으로 본 색 덩어리, 세부의 순서로 세 번 읽기, 흐리게 하거나 실눈으로 레벨 시안 보기, 조용한 때가 아니라 가장 바쁜 전투 순간에 시험하기를 권한다 (일반, 실무 블로그, [FreeGameSprites](https://freegamesprites.com/es/news/sprite-silhouette-test-character-readability), [Bugnet](https://bugnet.io/blog/readable-game-art-why-clarity-beats-detail), [Game Developer](https://gamedeveloper.com/design/how-to-reduce-visual-confusion-in-your-game)).

시험이 무엇을 재야 하는지에 대한 경고도 있다. 상대 22명을 두고 한 연구에서 플레이어는 AI의 전략을 알아맞히는 데 서툴렀고 무작위나 속임수도 잘 가려내지 못했으며, 느끼는 난이도는 느끼는 사실감을 따라갔다 (일반, [Wetzel과 Anderson, Game AI Pro 3 4장](http://www.gameaipro.com/GameAIPro3/GameAIPro3_Chapter04_Player_Perception_of_AI_Opponents.pdf)). **AI가 무엇을 하는지가 아니라 플레이어가 무엇을 보았다고 말하는지를 잰다.** 우리 쪽에는 이미 그런 기준이 있다. 20 §2.11은 처음 보는 사람이 영상을 보고 "쟤는 왜 저래?"라고 묻는 곳을 세라고 했다. 이 보고서가 더하는 것은 넷이다(추론). 우리 게임에만 있는 위험, 곧 클라이언트의 지연, 굳기와 끊김의 혼동, 머리 위 표시 없이도 읽히는지, 사건 중간에 시선을 돌렸다 돌아온 사람이 읽는지를 따로 시험한다. 찾은 스튜디오 어디도 이 넷을 공개하지 않았다. 모두가 가만히 서는 순간이 핵심인 호스트 판정 협동 게임이 없었기 때문이다.

### 흔한 실패

| 실패 | 사례 | 출처 | 막는 법 |
|---|---|---|---|
| 미묘함 | 헤일로가 피할 것의 첫째로 꼽았다 | [헤일로 슬라이드](https://www.jmeiners.com/shamans/papers/ai/the_illusion_of_intelligence.pdf) | 과장을 게임 전체에 고르게 민다(쿠퍼) |
| 보이지 않는 행동 | 클리커의 반향 위치 찾기는 장님에게 보였다는 혼란을 낳아 잘렸다(요소만). 이해하지 못하는 일은 없는 것과 같다(슈로프). 말하지 않으면 일어나지 않은 것과 같다(오킨) | [Botta](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter33_Infected_AI_in_The_Last_of_Us.pdf), [Shroff](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter36_Realizing_NPCs_Animation_and_Behavior_Control_for_Believable_Characters.pdf), [Orkin](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter02_Combat_Dialogue_in_FEAR_The_Illusion_of_Communication.pdf) | 몸이나 소리로 보일 수 없는 상태는 만들지 않는다 |
| 화면 밖 원인 | 안 보이는 NPC에게 들키면 판정이 맞아도 억울했다(요소만) | [Walsh](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter28_Modeling_Perception_and_Awareness_in_Tom_Clancy's_Splinter_Cell_Blacklist.pdf) | 소리가 먼저 알린다. 들리지 않는 곳의 알아챔은 줄인다 |
| 어둠과 사실적 조명 | 숨었는지 읽기가 훨씬 어려워졌다(요소만) | [PC Gamer, 호킹](https://pcgamer.com/games/sim/the-director-of-the-best-splinter-cell-game-reckons-that-modern-lighting-engines-are-making-stealth-games-so-much-harder-to-read) | 실제 조명에서 시험한다. 어둠 속의 신호는 소리로 보낸다 |
| 부자연스러운 잡기와 미끼 | 엘든 링의 지연 공격(요소만) | [Automaton](https://automaton-media.com/en/news/20220316-10577/) | 잡는 동안에도 다른 자세나 소리를 보인다 |
| 앞부분이 안 움직이는 예고 | 30프레임 중 20프레임이 거의 정지(요소만) | [Infil](https://ki.infil.net/reaction.html) | 읽는 자세를 첫 몇 프레임에 낸다 |
| 닮은 동작 | 중간 공격을 약공격처럼 보이게 만든 섞기(요소만) | 같은 출처 | 답이 다른 공격은 실루엣도 다르다 |
| 일관성 깨짐 | 다크 소울 3에서 뒤로 뺀 무기는 곧 공격이었지만 엘든 링은 아니다(요소만) | [Steam 토론](https://steamcommunity.com/app/1245620/discussions/0/3719440044270966891) | 한 게임 안에서 같은 자세는 같은 뜻이다 |
| 칼군무 | 같은 클립을 거의 같은 때에 | [Dawe](http://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter06_Preventing_Animation_Twinning_Using_a_Simple_Blackboard.pdf) | 같은 반응 클립 0.3초, 평소 클립 1초 잠금 |
| 겹친 신호 | 특수 감염자 여럿의 신호가 겹쳐 매복으로 이끌었다 | [TechRaptor](https://techraptor.net/content/10-years-of-left-4-dead) | 한꺼번에 덤비는 수를 막는다(둠의 토큰) |
| 정면에서 묻히는 자세 | 우양의 지팡이 | [Blizzard](https://overwatch.blizzard.com/en-us/news/24239492/weekly-recall-animation-station/) | 정면 카메라 실루엣 시험 |
| 헷갈린 듯한 동작 | 다크타이드 초기의 엄폐 동작 | [Fatshark](https://forums.fatsharkgames.com/t/darktide-101-enemy-design-and-prototyping-dev-blog/98452) | 동작마다 까닭이 몸에 보인다 |
| 범위가 안 읽힘 | 하데스 II(요소만) | [nex-3](https://nex-3.com/blog/hades-ii-has-a-legibility-problem/) | 예고가 범위의 모양도 보인다 |
| 너무 엄격한 틈 | 머로더를 두고 갈린 평가 | [PC Gamer](https://pcgamer.com/doom-eternals-director-says-the-marauder-is-good-actually) | 틈을 유일한 문으로 쓰지 않는다 |

## 8. 다음 게임에 바로 쓰는 규칙, 수치, 검사 목록

다음 게임은 1~4인 1인칭 협동이고, 호스트가 판정하며, 클라이언트는 핑만큼 늦게 본다. 서양 중세 판타지다. 모든 NPC와 몬스터 동작은 손으로 키를 잡고, 예외는 래그돌 죽음, 맞을 때의 짧은 물리 흔들림, 손 IK뿐이다. 글로 설명하지 않으므로 동작이 규칙을 가르쳐야 하고, 핵심 플레이는 3초 안에 읽혀야 한다. NPC의 말은 합성 웅얼거림과 자막이고, 친구들은 서로의 3인칭 몸을 본다. 아래 값은 모두 시작값이다. `data/constants.yaml`에 둘 때는 근거를 주석으로 단다. 클립과 실루엣은 에셋 관리자 세션에, 조명과 자리는 맵 관리자 세션에 요청하고, 코디네이터는 이 장의 검사로 받는다.

### 8.1 규칙

| # | 규칙 | 근거 |
|---|---|---|
| 1 | **숨은 상태를 두지 않는다.** 플레이어가 대응을 바꿔야 하는 NPC 상태는 모두 몸(자세, 걸음, 시선)과 소리(웅얼거림)에 보인다. 보일 수 없는 상태는 자른다 | 헤일로, TLOU의 반향 위치(요소만) |
| 2 | **상태는 순간이 아니라 자세로 남긴다.** 단계가 바뀌는 순간의 신호(고개 돌림, 멈칫)와, 단계가 이어지는 내내의 자세(종종걸음, 올가미 돌리기, 든 팔, 활 든 두리번, 굳기)를 둘 다 만든다. 어느 순간에 보아도 3초 안에 단계를 안다 | 에일리언, 몬스터 헌터(요소만), 레프트 4 데드 |
| 3 | **지각은 멈춤, 바라봄, 행동의 순서다.** 고개가 돌지 않았으면 못 본 것이다(19 §5.2) | 에일리언, 블랙리스트(요소만) |
| 4 | **같은 짓에는 늘 같은 반응.** 반응 거리와 시간은 한결같이, 동작과 웅얼거림은 다르게(20 §2.9) | 블랙리스트(요소만) |
| 5 | **역할마다 실루엣 하나, 소리 하나.** 검은 실루엣으로 갈리지 않으면 통과시키지 않는다. 역할은 든 것으로 보인다(궁수는 활, 경비는 올가미) | TF2, 발로란트, LoL(요소만) |
| 6 | **읽는 자세는 클립 앞 0.1~0.15초 안에 나오고, 정면에서 몸 실루엣 밖으로 나간다.** 무기를 옆이나 머리 위로 뺀다. 카메라를 향해 겨누는 예고는 쓰지 않는다 | 우양, Infil(요소만) |
| 7 | **예고 길이는 읽는 자세부터 맞기까지로 재고, 가장 늦은 친구의 핑을 더한다.** 크고 아픈 공격일수록 길다 | 포 아너(요소만), 쿠퍼 |
| 8 | **한 자세는 한 뜻.** 잡는 동작은 잡는 동안에도 다른 자세나 소리를 보이고, 답이 다른 공격은 실루엣도 다르며, 놀리기는 공격을 닮지 않는다(16 §2.4.1이 이미 그렇다) | 엘든 링, Infil(요소만) |
| 9 | **화면 밖에서 시작할 수 있는 예고는 소리가 먼저다.** 종류마다 소리가 달라서 소리만으로 무엇이 어디서 오는지 알거나, 돌아볼 시간까지 넣어 길게 둔다 | 시프, 헌트, 레프트 4 데드 |
| 10 | **모든 공격은 몸에 보이는 틈으로 끝난다.** 박힌 무기, 짚은 손, 숨 고르기를 틈 내내 잡는다. 잘 읽고 피한 사람에게는 더 긴 틈을 준다 | 다크타이드, 둠 |
| 11 | **한꺼번에 덤비는 수를 막고, 동시 예고는 0.3초 이상 엇갈린다.** | 둠의 토큰, 도 |
| 12 | **무리는 칼군무를 하지 않는다.** 이웃의 반응은 0.2~0.5초 엇갈리고, 같은 반응 클립은 이웃이 0.3초 안에 다시 쓰지 않는다. 사건마다 자리 수만 움직이고(19 §5.3), 가장 관련 있는 놈이 가장 읽히는 동작을 맡는다 | 도, 슈로프 |
| 13 | **소식은 몸이 나르고, 묻고 답하기도 몸으로 한다.** 신호를 주는 몸짓은 받는 놈이 고개를 돌려 받았다고 보일 때까지 잡는다 | F.E.A.R., 슈로프, 히트맨(요소만) |
| 14 | **굳기는 멈춤과 다르게 보인다.** 하던 동작의 한 프레임을 잡고 손으로 키를 잡은 숨과 떨림 층을 놈마다 다른 박자로 얹는다. 굳기와 풀기는 울림에 가까운 쪽부터 물결처럼 번진다. 굳는 순서가 두더지가 오는 방향을 가르친다 | 리썰 컴퍼니, 슈로프, 도(추론) |
| 15 | **몸짓은 진짜 규칙을 가르친다.** 두더지는 발의 울림을 느끼고 말소리는 못 느낀다(20 §3.1). 그러니 굳는 몸은 발과 땅을 보인다(한 발을 든 채 멈춤, 땅을 내려다봄). 입을 막는 몸짓은 말하지 말라는 틀린 규칙을 가르친다. 흙에서 종종걸음 치던 고블린이 돌바닥에 오르면 뛰는 대비도 규칙을 가르친다 | 하프라이프 2의 개미귀신, TLOU의 잘린 기능(요소만)(추론) |
| 16 | **규칙은 고블린이 먼저 겪는다.** 플레이어가 처음 당하기 전에 고블린이 같은 법으로 벌받는 장면(사살당하는 달아난 도둑, 뛰다 먹히는 겁쟁이)이 보이게 둔다(20 §2.11) | 헤일로의 예측되는 반응 |
| 17 | **자막은 느낌과 하려는 것만 말하고 규칙은 말하지 않는다.** 처음 몇 번은 구체적으로, 그 뒤는 짧게(19 §5.2). 고블린의 웅얼거림은 속삭임이라 소굴이 조용하다는 것 자체가 두더지를 가르친다 | 블랙리스트(요소만), F.E.A.R. |
| 18 | **친구의 3인칭 몸은 무장 여부, 손에 든 것, 겨눈 곳, 몸 상태, 규칙이 걸린 물건을 늘 보인다.** 조준은 머리와 몸통이 먼저 따라간다 | 발로란트, 모드하우, 레프트 4 데드 |
| 19 | **어둠에서도 공정하게.** NPC가 나를 알아챌 수 있는 거리에서는 나도 그 NPC의 상태를 몸이나 소리로 안다 | 블랙리스트, 호킹(요소만), 발로란트 |
| 20 | **다양함은 손으로 잡은 클립에서 고른다.** 수색은 애니메이터의 둘러보기 클립 가운데 고르고, 평소 동작은 한 프레임 자세 위의 엇갈린 더하기 층으로 흔든다. 코드는 고르기만 하고 동작 경로를 만들지 않는다 | TLOU(요소만), 슈로프 |

### 8.2 시작값

| 항목 | 시작값 | 근거 | 지금 값 |
|---|---|---|---|
| 읽는 자세가 나오는 때 | 클립 시작 0.1~0.15초 안 | Infil(추론) | 없음. `attack_marks.json`에 `read` 프레임을 더한다 |
| 클라이언트가 읽는 시간: 한 놈, 앞, 답 하나 | 0.45초 이상 | 글래시우스 27프레임 | 없음 |
| 클라이언트가 읽는 시간: 답이 여럿이거나 여럿이 함께 | 0.75초 이상 | 점프 45프레임 | 없음 |
| 반응이 아니라 읽기로 넘어가는 선 | 클라이언트 읽는 시간 0.3초 아래 | 포 아너, 커뮤니티 제안 | 없음 |
| 핑 예산 | 0.15초(근거 없음. 실제 Steam 시험의 RTT 로그로 바꾼다) | 포 아너는 100ms 이하를 가정 | 없음 |
| 호스트 기준 예비 동작: 한 놈, 답 하나 | 0.7초 = 0.1 + 0.45 + 0.15 (보간 지연이 있으면 더한다) | 추론 | `startup_min_s` 0.5, 모양별 0.5~0.8 |
| 호스트 기준 예비 동작: 답이 여럿 | 1.0초 | 추론 | 말 탄 강도 0.9(자세를 처음부터 보여서 핑 0.15에 0.75 남는다) |
| 처벌 틈 | 호스트 기준 0.7초 이상 | 포 아너의 회복 700ms | `recovery_min_s` 0.4 |
| 소리가 읽는 자세보다 앞서는 때 | 0.2~0.3초 | 경고와 자극 사이 300ms, 소리 반응이 더 빠르다 | 없음 |
| 알아챈 고개 멈춤 | 0.3초 | 19 §5.2, 도의 300ms | 19 §5.2 |
| 이웃 반응 엇갈림 | 0.2~0.5초, 기본 0.3초 | 도 | `freedom.alert_spread_s` 0.5(무리 전체가 이 안에 따른다, 07 §1.9) |
| 같은 클립 다시 쓰기 잠금 | 반응 클립 0.3초, 평소 클립 1초 | 도 | 없음 |
| 신호 몸짓(팔 끌기, 가리키기, 팔 들기) | 받는 놈이 받았다고 보일 때까지, 적어도 1초 | 공개 수치 없음(추론) | 19 §5.3 손짓 사건의 수명 3초 |
| 상태 자세 | 상태가 이어지는 내내, 시작과 끝이 보이게 | 헤일로, 리썰 컴퍼니 | 없음 |
| 궁수 줄 서기 간격 | 앞 궁수의 팔이 오른 뒤 0.3~0.5초에 다음 궁수가 일어서기 시작 | 도(추론) | 20 §2.4(제안) |
| 활 당기기 | 0.9초 | 20 §2.4, 16 §2.4.1 | `shapes.shoot.startup_s` 0.6 |
| 굳기와 풀기 물결 간격 | 0.2~0.5초 | 도(추론) | 없음 |
| 두더지의 마지막 예고 | 솟을 자리를 정한 뒤 1.0초 + 핑 예산. 자리는 바꾸지 않는다 | 리썰 컴퍼니의 경험담(팬 자료) | 없음 |
| 큰 짐승의 하려는 짓 | 1.0초 | 토탈 워(요소만), 쿠퍼 | `mastiff.tell_s` 1.0 |
| 읽히는 거리 | NPC가 나를 알아채는 거리와 같다. 불빛 안 30m. 어둠의 고블린 18m 안은 소리로 | 19 §5.2, 블랙리스트(추론) | 19 §5.2 |
| 친구끼리 | 30m에서 무장 여부와 든 것이 갈린다 | TF2(추론) | 없음 |
| 3초 | 어느 순간에 보아도 3초 안에 지금 단계를 안다 | 우리 규칙 | |

### 8.3 장면별 박자표

**목격자의 신고(20 §2.3, 19 §5.2).** 소리치지 않는 신고는 모든 박자가 몸이다. 플레이어가 읽어야 할 것은 들켰다, 일러바치러 간다, 경비가 안다, 누가 쫓기나의 넷이다.

| 박자 | 몸 | 소리와 자막 | 길이 | 플레이어가 읽는 것 |
|---|---|---|---|---|
| 1 본다 | 고개가 범행 쪽으로 확 돌고 멈춘다. 몸은 45도를 넘으면 따라 돈다 | 짧은 속삭임, 처음 몇 번은 구체적인 자막 | 고개 멈춤 0.3초 | 들켰다 |
| 2 정한다 | 범인과 경비 쪽을 번갈아 본다 | 없음 | 0.5초 안팎 | 일러바치러 간다 |
| 3 간다 | 종종걸음. 짧은 걸음, 팔을 몸에 붙이고, 어깨 너머로 범인을 돌아본다. 흙에서는 뛰지 않는다 | 속삭임 | 가는 내내 | 어디로 가는지, 막을 틈 |
| 4 끈다 | 경비의 팔을 잡아당긴다. 경비가 고개를 돌려 본 놈을 본다 | 경비의 짧은 웅얼거림 | 경비가 고개를 돌릴 때까지, 적어도 1초 | 경비가 안다 |
| 5 데려온다 | 본 놈이 앞서고 경비가 따른다 | 없음 | 걷는 내내 | 곧 온다 |
| 6 가리킨다 | 팔을 다 뻗어 범인을 가리킨다. 경비의 고개가 팔을 따라 범인에게 가고, 끄덕인다 | 본 놈의 짧은 자막 | 경비가 끄덕일 때까지, 적어도 1초 | 누가 쫓기는지. 같은 차림의 친구는 아니다 |
| 7 체포 | 경비가 손바닥을 들고 올가미를 돌린다 | 없음 | 3초(20 §2.11) | 서면 묶일 뿐이다 |

**경비의 손짓과 궁수의 줄 서기(20 §2.4, §2.11).** 나팔 대신 눈으로 가는 신호다. 줄 서기 자체가 사살 전의 긴 예고다.

| 박자 | 몸 | 길이 |
|---|---|---|
| 1 경비가 팔을 든다 | 돌 턱을 향해 팔을 높이 들고 잡는다 | 첫 궁수가 일어설 때까지 |
| 2 궁수가 줄줄이 일어선다 | 일어서는 클립의 첫 키에서 팔을 들어 옆 궁수에게 넘긴다 | 이웃 간격 0.3~0.5초. 여섯이면 2~3초 |
| 3 겨눈다 | 활을 당긴 자세를 잡는다. 가리킨 사람만 겨눈다 | 0.9초 |
| 4 놓친다 | 활을 든 채 두리번거린다(둘러보기 클립에서 고른다) | 20초 |
| 5 끝 | 경비가 팔을 내리고 궁수가 줄줄이 앉는다 | 같은 간격 |

**두더지 앞의 굳기(20 §3).** 이 게임에서 가장 상징적이고 가장 부서지기 쉬운 장면이다.

| 박자 | 몸과 땅 | 길이 |
|---|---|---|
| 1 다가온다 | 천장에서 흙이 떨어지고 땅이 불룩한 줄을 그으며 다가온다(20 §3.2) | 여러 초 |
| 2 굳기 물결 | 울림에 가까운 놈부터 굳는다. 하던 동작의 한 프레임에서 멈추고, 눈은 땅을 보고, 한 발을 든 채 멈춘 놈도 있다 | 이웃 간격 0.2~0.5초 |
| 3 굳어 있다 | 숨 참기, 떨림, 눈알 굴리기 층이 놈마다 다른 박자로 돈다. 말소리는 된다(20 §3.1) | 두더지가 있는 내내 |
| 4 마지막 예고 | 솟을 자리를 정하면 바꾸지 않는다. 그 자리의 흙이 솟는다 | 1.0초 + 핑 예산 |
| 5 풀린다 | 땅이 가라앉으면 숨을 내쉬며 하나씩 풀린다 | 이웃 간격 0.2~0.5초 |
| 예외 | 취한 놈은 굳지 않는다(20 §4의 맥주 통). 대비가 규칙을 가르친다 | |

**말 탄 강도(16 §2.4.1).** 이미 맞는 방향이다. 0.9초를 읽는 자세가 완성된 뒤부터 재고, 여섯 자세가 마차 위 시점에서 검은 실루엣으로 갈리며, 뒤에서 오는 강도는 소리가 자세보다 먼저 들리고, 25초 뒤 두 수가 겹칠 때는 0.3초 이상 엇갈리게 한다. 핑 0.15초의 친구는 0.75초를 본다.

### 8.4 친구의 몸

| 무엇 | 3인칭 몸이 보일 것 | 근거 |
|---|---|---|
| 무장과 비무장 | Z로 바꿀 때 실루엣이 한눈에 바뀐다 | 오버워치의 대기 자세 |
| 손에 든 것 | 한손 무기, 두손 무기, 방패, 횃불, 물약, 던질 것, 두 손으로 든 큰 장물, 입으려고 든 갑옷마다 쥐는 자세가 다르다 | 발로란트의 무기 실루엣 |
| 겨눈 곳 | 머리와 몸통이 조준을 먼저 따라간다. 꾹 눌러 겨누는 동안은 뒤로 뺀 던지기 자세를 잡는다 | 모드하우 |
| 쓰는 박자 | 물약, 갑옷 3초, 겨누는 던지기가 두세 박자로 갈린다 | 발로란트의 재장전 박자 |
| 무게와 숨 | 근력 ×1, ×2에서 몸이 숙고 걸음이 끌린다. 숨이 차면 어깨가 들썩이고 8m 안에서 헐떡임이 들린다 | 레프트 4 데드의 절뚝임 |
| 다침 | 절뚝인다 | 레프트 4 데드 |
| 묶임과 먹이 창고 | 손이 묶인 채 줄에 끌려간다. 창고에서는 굳은 몸으로 말만 한다 | 20 §2.3, §3.3 |
| 규칙이 걸린 물건 | 왕관, 뼈, 모자, 소굴의 낙서가 30m에서 보인다 | 추론 |
| 가리키기 | 근접 음성이 있어도 플레이어끼리의 가리키기는 쓸모가 있다. 넣을지는 정할 일 | 리썰 컴퍼니 |

### 8.5 검사 목록

| # | 검사 | 하는 법 | 통과 | 언제 |
|---|---|---|---|---|
| 1 | 검은 실루엣 표 | 고블린 다섯 역할과 상태 자세(평소, 종종걸음, 팔 끌기, 가리키기, 올가미, 든 팔, 일어선 궁수, 활 당김, 굳기), 플레이어 종족 셋의 무장과 비무장을 검게 칠해 한 장에 놓는다 | 처음 보는 사람이 헷갈리는 짝이 0. 하플링 플레이어와 고블린이 갈린다 | 모델과 클립을 받을 때 |
| 2 | 정면 시험 | 공격마다 1인칭 정면 카메라에서 검은 실루엣으로 본다 | 읽는 자세가 몸 실루엣 밖으로 나온다 | 클립을 받을 때 |
| 3 | 읽는 자세 표시 | `attack_marks.json`에 `read`를 적고 헤드리스 테스트가 `contact`까지의 시간을 잰다 | 8.2의 값 이상 | 테스트마다 |
| 4 | 지연 시험 | 클라이언트에 왕복 0.15초와 0.25초의 지연을 넣고 같은 공격을 20번씩 막거나 피한다 | 호스트와 클라이언트의 성공률 차이를 적는다. 차이가 큰 공격은 예고를 늘리거나 읽는 자세를 앞당긴다 | 기능 하나가 끝날 때 |
| 5 | 어둠과 거리 | 실제 소굴 조명에서 5, 10, 20, 30m에 고블린을 두고 상태를 맞힌다 | 고블린이 나를 알아챌 수 있는 거리에서 내가 그 상태를 몸이나 소리로 안다 | 맵을 받을 때 |
| 6 | 소리만, 몸만 | 화면을 끄고 소리만으로 화면 밖 위협의 종류와 방향을, 소리를 끄고 몸만으로 상태를 맞힌다 | 둘 다 맞힌다 | 플레이테스트 |
| 7 | 표시 끄기 | 19 §5.2의 `?`와 `!`를 끄고 9번을 다시 한다 | 표시가 있을 때와 답이 같다 | 플레이테스트 |
| 8 | 돌아보기 | 사건 중간에 시선을 돌렸다 돌아온 사람이 지금 단계를 맞힌다 | 3초 안 | 플레이테스트 |
| 9 | 3초 영상 | 녹화에서 무작위 3초를 잘라 처음 보는 사람에게 묻는다. 무엇을 하나, 무엇을 하려나, 기분이 어떤가, 나에게 무슨 뜻인가 | 시작값 5명 중 4명(근거 없음, 재 보고 바꾼다) | 플레이테스트 |
| 10 | 쌍둥이 세기 | 한 사건 뒤 같은 클립을 0.3초 안에 시작한 이웃 짝을 센다 | 0. 19 §5.3의 같은 2초 안에 같은 행동 셋 이하도 함께 본다 | 헤드리스 테스트 |
| 11 | 굳기와 끊김 | 두더지 앞의 굳기 영상과 네트워크가 멈춘 영상을 섞어 보이고 고르게 한다 | 굳기를 끊김으로 본 사람이 0 | 플레이테스트 |
| 12 | 가장 바쁜 순간 | 두더지, 사살, 체포가 겹친 장면에서 5~9번을 다시 한다 | 같은 통과 | 플레이테스트 |
| 13 | 처음 하는 사람의 녹화 | 영상에서 "쟤 왜 저래?"와 "억울하다"를 센다(20 §2.11) | 판마다 줄어든다 | 플레이테스트마다 |
| 14 | 설문 | 공정했나, 똑똑했나, 너무 어려웠나를 묻는다 | 질긴 적이 더 똑똑해 보이는지 본다(헤일로) | 플레이테스트마다 |
| 15 | 친구의 몸 | 10, 20, 30m의 친구가 무장했는지, 무엇을 들었는지, 어디를 겨누는지 맞힌다 | 30m까지 | 플레이테스트 |
| 16 | 말 탄 강도 | 마차 위 시점의 여섯 자세 실루엣 표, 뒤에서 오는 소리의 앞섬, 겹친 두 수의 엇갈림을 본다 | 모두 맞다 | 클립을 받을 때 |

### 8.6 디자이너가 정할 일

| # | 무엇 | 지금 | 이 보고서의 권고 | 근거 |
|---|---|---|---|---|
| 1 | 고개 돌리기 | 애니메이션 규칙은 손 IK만 예외다. 그런데 코드(`game/actors/body.gd`의 `turn_head`)는 클립 위에서 목 40%, 머리 60%를 코드로 돌리고, 서 있을 때 무작위로 두리번거린다 | 시선을 예외로 적는다. 목과 머리만, 한계 각 안에서 돌리고, 몸 돌리기와 둘러보기는 손으로 잡은 클립으로 한다. 아니면 방향별로 손으로 잡은 바라보기 자세를 섞는다 | 헤일로, 에일리언, 둠, 19 §5.2 |
| 2 | 가리키는 팔 | 20 §2.3은 손가락으로 가리킨다. IK는 손잡이와 붙잡기에 손을 고정하는 데만 쓴다 | 방향별로 손으로 잡은 가리키기 자세 몇 개와 몸 돌리기로 한다. 손끝 맞추기를 손 IK로 할지 정한다 | 규칙 |
| 3 | 머리 위 `?`와 `!` | 19 §5.2는 고개, 혼잣말, `?`와 `!` 셋으로 보인다 | 두되, 표시를 끈 시험(8.5의 7번)을 통과해야 몸이 다 된 것으로 친다 | 디스아너드 2의 아이콘, 블랙리스트 |
| 4 | 최소 예비 동작 | `combat.monster_attack.startup_min_s` 0.5초(04 §3.9) | 막거나 피해야 하는 공격은 0.7초로 시험한다. 0.5초 공격은 반응이 아니라 패턴으로 읽는 공격으로 나눈다 | 포 아너, Infil |
| 5 | 회복 틈 | `recovery_min_s` 0.4초(04 §3.11) | 공짜로 때릴 틈으로 약속한 곳은 0.7초 쪽을 시험한다 | 포 아너 700ms |
| 6 | 궁수의 활 | 20 §2.4는 0.9초, 기본 `shapes.shoot.startup_s`는 0.6초 | 소굴 궁수는 20을 따라 0.9초 | 16 §2.4.1, 20 §2.4 |
| 7 | 무리가 따라오는 때 | `freedom.alert_spread_s` 0.5초는 무리 전체가 이 안에 따른다(07 §1.9) | 19 §5.3의 자리 수와 함께 다시 본다. 같은 클립 0.3초 잠금을 더한다 | 도, 19 §5.3 |
| 8 | 어둠의 알아챔 | 고블린 어둠눈 18m, 사람 1.5m(19 §5.2) | 머리 위 표시를 빼려면 웅얼거림이 그 거리까지 들려야 한다 | 블랙리스트, 호킹 |
| 9 | 핑 예산 | 없음 | 0.15초로 시작해 실제 Steam 시험의 RTT로 바꾼다 | 포 아너 |

### 8.7 아직 모르는 것

자세를 몇 초 잡아야 읽히는지, 캐릭터가 몇 미터까지 읽혀야 하는지에 대한 공개 수치는 찾지 못했다. id 소프트웨어, 팻샤크, 프롬소프트웨어, 닌텐도, 슈퍼자이언트, 팀 체리의 예고 시간은 공략으로만 전해진다. 레프트 4 데드, 딥 락 갤럭틱, 씨 오브 시브즈, 리썰 컴퍼니가 동료가 든 물건을 어떻게 움직이는지, 스카이림과 레드 데드 리뎀션 2의 NPC 몸짓 규칙, 킹덤 컴의 목격자 신고 장치, 시프의 원래 GDC 글, 레인보우 식스 시즈의 캐릭터 읽힘에 대한 1차 출처도 없었다. 우리 쪽에서 모르는 것은 친구들 사이의 실제 핑 분포, 우리 동기화의 보간 지연, 그리고 모두가 굳는 순간이 정말 끊김과 다르게 보이는지다. 마지막 것은 8.5의 11번으로만 알 수 있다.

## 결론

이번 조사로 바뀐 이해는 이것이다. **우리 게임에서 가장 어려운 읽힘은 몬스터의 공격 예고가 아니라 고블린 사회의 이어 달리기다.** 공격 예고는 1초 안에 한 사람 앞에서 끝나고 수치도 넉넉하다. 신고와 손짓과 줄 서기는 몇 초에 걸쳐 멀리서 펼쳐지고, 네 친구가 저마다 다른 조각을 본다. 헤일로의 숨은 상태 금지를 시간 위로 옮기면, 한순간만 있었던 몸짓(한 번의 팔 끌기, 한 번의 손 들기)은 그 순간 다른 곳을 보던 모두에게 숨은 상태다. 그래서 고블린의 말은 몸짓이 아니라 몸에 남는 상태로 지어야 한다. 그리고 소굴을 특별하게 만드는 바로 그 규칙, 두더지 때문에 소리치지 않는다는 것이 F.E.A.R.가 가장 아낀 도구인 목소리를 빼앗는다. 조사한 어느 게임보다 우리 게임에서 몸이 지는 짐이 무겁다.

두 번째 깨달음은 공정함이 네트워크 위에서 호스트의 특권이 된다는 것이다. 호스트 플레이어는 예고를 다 보고, 핑이 가장 나쁜 친구는 같은 예고를 0.15~0.25초 짧게 본다. 모든 예고의 진짜 관객은 그 친구다. 또 모두가 굳는 장면은 이 게임에서 가장 상징적인 순간이면서 클라이언트의 눈에는 끊김과 똑같이 보일 수 있는 가장 부서지기 쉬운 순간이다. 숨 쉬는 정지와 물결처럼 번지는 굳기가 그 둘을 가른다. 찾은 스튜디오 어디도 이 문제의 시험법을 공개하지 않았으므로, 인위 지연 시험과 굳기와 끊김을 가르는 시험은 우리가 처음으로 만들어 재야 한다.
