import csv, re, sys, unicodedata
from data import S

OUT = sys.argv[1]  # research/ folder

def width(s):
    s = re.sub(r"\{[a-z_]+\}", "XXXX", s)  # placeholders count the same in every language
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)

rows = [(h2, h3, r) for h2, h3, rs in S for r in rs]

# --- checks (fail the build like the game's string build would) ---
keys = [r[0] for _, _, r in rows]
assert all(len(r) == 5 for _, _, r in rows), [r for _, _, r in rows if len(r) != 5]
dup = {k for k in keys if keys.count(k) > 1}
assert not dup, dup
for _, _, (k, ko, en, ja, memo) in rows:
    assert ko and en and ja, k
    for cell in (ko, en, ja):
        assert "D&D" not in cell and "Dungeons" not in cell, k
    if k != "ui.hud.mark_seen":
        assert "!" not in en and "！" not in ja, k  # tone rule: no exclamation marks
unsure = [k for _, _, (k, ko, en, ja, m) in rows if ja.endswith("?") and k != "ui.hud.mark_suspect"]

INTRO = """# 한국어·영어·일본어 용어집

> 상태: 초안 (2026-12-02) · 근거: [01 세계관](../01-world.md), [02 캐릭터](../02-characters.md), [03 판정](../03-checks-and-dice.md), [04 전투](../04-combat.md), [05 자유도](../05-freedom.md), [06 경제](../06-economy-and-items.md), [07 몬스터](../07-monsters.md), [08 던전](../08-dungeon.md), [09 여관](../09-tavern-and-npcs.md), [10 런](../10-run-and-progression.md), [13 UI](../13-ui.md), [스팀 초안](steam-store-draft.md) 0.2절, [SRD 검증](srd-verification.md)
> 이 문서는 기획 문서를 고치지 않는다. 기획과 다르면 기획 문서가 맞다. CSV 사본: [glossary-ko-en-ja.csv](glossary-ko-en-ja.csv) ({n}줄)

## 0. 먼저 읽을 것

### 0.1 정한 방법

- **SRD 용어:** 영어는 SRD 5.2 공식 이름을 쓴다(Sneak Attack, Second Wind, Cure Wounds, Specter, Shrieker Fungus, Animated Rug of Smothering 등). 5.2에서 이름이 바뀐 것은 5.2를 따른다(고블린 졸개 = Goblin Minion, 코볼드 전사 = Kobold Warrior).
- **일본어 5E 용어:** 5판 일본어판(호비재팬)에서 굳은 말을 쓴다. 규칙 용어는 한자(有利, 不利, 習熟ボーナス, 大休憩, 初級呪文, 脅威度, 同調), 주문·몬스터·마법 물건은 가운뎃점을 넣은 가타카나(キュア・ウーンズ, ゼラチナス・キューブ)다. **JA 칸 끝의 "?"는 확신이 없다는 표시다.** 주로 2024년(5.2) 새 용어(무기 기술, 신성한 직무, 전술적 사고 등)와 덜 쓰이는 특성·마법 물건이다. 출시 전에 일본어판 규칙서와 한 번 대조하고 "?"를 지운다. 이 표에서 "?"가 붙은 줄은 {unsure}개다.
- 일본어판의 **용어 이름**만 빌린다. 일본어판 규칙 문장은 옮기지 않는다(그 번역은 CC-BY SRD가 아니다).
- **상표:** "D&D", "Dungeons & Dragons"는 세 언어 어디에도 쓰지 않는다. 일본어도 "5E互換"으로만 밝힌다.
- **고유명사:** 01 10장대로 독일·네덜란드풍 원어를 정하고, 영어는 원어 철자, 일본어는 그 원어 발음의 가타카나다(Edmund → エドムント, Agnes → アグネス). 간판·별칭은 뜻을 옮긴다(傾いた天秤亭).
- **굴 별명:** 광부의 상스러움을 살린다. 일본어 肛門은 의학 용어라 덜 상스러워서 ケツ穴를 쓴다. 순화안은 메모에 둔다.
- **톤(01 11장):** 느낌표를 쓰지 않는다(EN "!", JA "！" 모두. 머리 위 "!" 기호만 예외). 일본어 시스템 문장은 KO 해라체에 맞춰 だ·である체 평서문이다. 영어 안내문은 플레이어를 "you"로 부르지 않게 고쳤다.
- **숫자와 단위:** 무게는 KO·JA kg, EN lb(13 2.2절). 화폐 약어 gp·sp·cp는 세 언어 공통이다. 마이너스는 U+2212 "−".
- **문장 부호:** 구분자 "·"(U+00B7)는 JA에서 「・」(U+30FB). 판정 선택지 대괄호는 JA 전각 ［説得］. 인용은 EN "…", JA 「…」.
- **플레이스홀더:** `{{name}}`, `{{n}}`, `{{item}}`, `{{amount}}` 같은 Godot 형식 문자열이다. KO는 이름 뒤 조사(이/가, 을/를)를 코드에서 골라야 한다. JA が·を는 이름과 상관없이 고정이라 문제가 없다. EN은 복수형(Goblin Teeth)을 코드에서 골라야 한다.

### 0.2 UI 글자 길이 위험

- **EN:** 짧은 동사 버튼(팔기 → Sell)은 비슷하거나 짧다. 설정 항목, 짧은 문장, 안내 줄은 화면 폭 기준 1.3~2배까지 길어진다(부록 A). 고정 폭 단추는 EN 기준으로 잡는다.
- **JA:** 한자 덕에 대개 KO와 비슷하거나 짧다. 하지만 가타카나로 옮긴 5E 이름은 매우 길다. 가장 긴 주문은 プロテクション・フロム・イーヴル・アンド・グッド(전각 26자), 마법 물건은 スリッパーズ・オヴ・スパイダー・クライミング, ダスト・オヴ・スニージング・アンド・チョーキング다(부록 B).
  - 주문 휠, HUD의 집중 중 주문, 빠른 칸 툴팁, 매입소 목록 한 줄이 잘리기 쉽다.
  - 대책: 목록은 2줄을 허용하고, 휠과 HUD에는 짧은 이름 키(`.short`)를 따로 둔다(예: プロテクション・フロム・イーヴル・アンド・グッド의 짧은 이름으로 善悪からの守り 같은 의역). 짧은 이름이 필요한 후보는 부록 B에 모았다.
- **JA 줄바꿈:** 띄어쓰기가 없다. Godot 4의 고급 TextServer(ICU 줄바꿈)를 켜고, 、。」）가 줄 첫머리에 오지 않게(금칙) 한다. 가운뎃점으로 이은 가타카나 이름은 ・ 뒤에서 끊기게 한다.
- **글꼴:** Pretendard에는 일본어 가나와 한자가 없다. 일본어는 Pretendard JP(같은 OFL, 같은 디자인)를 쓰고, 크레딧과 OFL 파일을 함께 넣는다(스팀 초안 7.3절에 추가 필요). 제목용 나눔명조도 일본어가 없어서 일본어 명조(OFL)를 따로 고른다.
- **16px 하한:** 스팀 덱에서 약 12px이 된다(13 2.2절). 획이 많은 한자(鑑定, 罰金)가 뭉개지는지 실제 기기에서 본다.
- **같은 KO, 다른 EN·JA:** 한국어 한 단어를 키 여러 개로 나눠야 하는 말이다. 번역 키를 하나로 합치면 틀린다.

| 한국어 | 뜻에 따라 | English | 日本語 |
|--------|----------|---------|--------|
| 보통 | 가격 표시 / DC / 목소리 크기 | Fair / Medium / Normal | 並 / 普通 / 普通 |
| 무력화 | 상태 / XP 얻는 방식 | Incapacitated / Subdued | 行動不能状態 / 無力化 |
| 저항 | 피해 저항 / 경비에게 저항(범죄) | Resistance / Resisting Arrest | 抵抗 / 抵抗 |
| 추방 | 주문 / 여관에서 쫓겨남 | Banishment / Thrown Out | バニッシュメント / 出入り禁止 |
| 둔화 | 상태·무기 기술 / 과적(느려짐) | Slowed, Slow / Burdened | 減速 / 重い |
| 넘어뜨리기 | 무기 기술 / 교활한 일격 | Topple / Trip | 転倒 / 足払い |
| 삼키기 | 젤라틴 큐브 / 퍼플 웜 | Engulf / Swallow | 飲み込み / 丸呑み |
| 감정 | 기술(鑑定) / 감정 진정 주문(感情) | Appraisal / Calm Emotions | 鑑定 / カーム・エモーションズ |
| 특기 | 로그 특성 | Expertise | 習熟強化? (JA 特技는 Feat라서 쓰면 안 된다) |
| 수호자 | 신성한 직무 / 갑옷 수호자 / 신앙의 수호자 | Protector / Shield Guardian / Guardian of Faith | 守護者? / シールド・ガーディアン / ガーディアン・オヴ・フェイス |
| 이리 와, 멈춰 | 손짓 / 명령 주문 | Come here, Stop / Approach, Halt | こっちへ, 止まれ / 来い, 止まれ |
| 숨, 숨기 | 갱의 숨 / 은신 행동 | the Breath / Hide | 息 / 隠れ身 |
| 들기 | 손으로 들기 / 함정 발동 방식 | Lift / On Lift | 持ち上げる / 持ち上げると作動 |
| 유품, 유물 | 죽은 자의 물건 / 옛 왕국 물건 | Keepsakes / Relics | 遺品 / 遺物 (한 글자 차이, 아이콘으로 구분) |
| 축복(주문) vs 숨(용) | JA에서만 겹침 | Bless / Fire Breath | ブレス / 火炎の吐息 (ブレス 피함) |
"""

TAIL = """
## 9. 결정이 필요한 것

1. **베스의 영어 철자:** Vess(가안). Bes는 이집트 신, Beth는 흔한 사람 이름이라 피했다.
2. **매입소:** EN the Silver Scale Weighhouse(세계관) / Buying Office(쉬움). 단추는 어느 쪽이든 Sell All이다.
3. **정산:** EN Tally(가안). Settlement는 '마을'로 읽힌다.
4. **JA 굴 별명의 수위:** 悪魔のケツ穴 / 悪魔の尻. 스팀 일본 상점 페이지에도 같은 이름을 쓸지.
5. **JA 제목:** ダンジョンは金なり(속담 패러디) / ダンジョンはカネだ. 상표 검색 필요.
6. **"?" 줄 {unsure}개:** 일본어판 규칙서(가능하면 2024년판 번역)와 대조한다.
7. **EN 거리 단위:** 화면의 m(밧줄 15m 등)를 EN에서 ft로 바꿀지. 무게만 lb로 바꾼다고 13 2.2절에 적혀 있다.

### 9.1 만들면서 본 문서 불일치 (참고)

- 입장료 인상: 스팀 초안 1장·2.2절은 "15%", 06 2.1절과 10 5장은 "30%"다.
- [뇌물]: 05 2.2절은 대괄호, 13 5장은 "판정이 없어 대괄호 없음"이다.
- 스팀 초안 2.2절 "levels 1–15", "Korean and English"는 최대 레벨 10, 영어·일본어 먼저 출시(questionnaire Q48 메모)와 맞지 않는다.
- 갑옷 수호자는 01 5.1절 표에 "실드 가디언", 07에 "갑옷 수호자 (실드 가디언)"로 적혀 있다.

## 10. CSV 형식

- 파일: [glossary-ko-en-ja.csv](glossary-ko-en-ja.csv). UTF-8 BOM(엑셀에서 한글·일본어가 깨지지 않게), 쉼표 구분, 필요한 칸만 큰따옴표.
- 열: `keys,ko,en,ja,_note`. 12 문서 2.3절의 Godot 번역 CSV(첫 열 `keys`, 그다음 로캘 열, 한국어가 먼저)를 따른다. 문서 예시 키 꼴(`str.item.rusty_hinge.name`)에 맞춰 키 앞에 `str.`을 붙였다. 키는 가안이다. YAML 데이터의 id가 정해지면 맞춘다.
- `_note`는 메모 열이다. Godot 4는 이름이 `_`로 시작하는 열을 읽지 않는다고 알고 있다. 쓰는 엔진 버전에서 확인한다.
- Godot 문서는 번역 CSV를 **BOM 없는 UTF-8**로 저장하라고 한다. 이 파일은 사람이 엑셀로 보는 용어집 사본이다. 빌드 스크립트가 만드는 엔진용 CSV에는 BOM을 넣지 않는다.
- JA 칸의 "?"는 확정 전에 지운다. 빌드 검사에 "JA 칸이 ?로 끝나면 실패"를 넣으면 빠뜨리지 않는다.
"""

def md_cell(s):
    return s.replace("|", "\\|")

out = [INTRO.format(n=len(rows), unsure=len(unsure))]
cur2 = cur3 = None
for h2, h3, (k, ko, en, ja, memo) in rows:
    if h2 != cur2:
        out.append(f"\n## {h2}\n"); cur2 = h2
    if h3 != cur3:
        out.append(f"\n### {h3}\n\n| 한국어 | English | 日本語 | 메모 |\n|--------|---------|--------|------|"); cur3 = h3
    out.append("| " + " | ".join(md_cell(c) for c in (ko, en, ja, memo)) + " |")
out.append(TAIL.format(unsure=len(unsure)))

# appendix A: UI rows where EN or JA is >30% wider than KO (CJK char = 2, Latin = 1)
ui = [r for h2, _, r in rows if h2.startswith("8.")]
flag = []
seen = set()
for k, ko, en, ja, _ in ui:
    if (ko, en, ja) in seen:
        continue
    seen.add((ko, en, ja))
    wk, we, wj = width(ko), width(en), width(ja)
    if (we > wk * 1.3 or wj > wk * 1.3) and max(we, wj) - wk >= 4:
        flag.append((max(we, wj) / wk, ko, en, ja, wk, we, wj))
flag.sort(reverse=True)
out.append("\n## 부록 A. UI 문구 길이 (자동 계산)\n\n화면 폭 근사: 한글·가나·한자 2, 라틴 문자 1. 플레이스홀더는 세 언어 모두 4로 셌다. 8장의 UI 문구 중 EN이나 JA가 KO보다 30% 넘게, 그리고 폭 4 넘게 넓은 줄만 넓은 순서로 적는다. 비율이 1.5를 넘으면 단추와 한 줄 안내에서 잘릴 위험이 크다.\n\n| 한국어 | English | 日本語 | KO 폭 | EN 폭 | JA 폭 | 최대 배율 |\n|--------|---------|--------|------:|------:|------:|------:|")
for ratio, ko, en, ja, wk, we, wj in flag:
    out.append(f"| {md_cell(ko)} | {md_cell(en)} | {md_cell(ja)} | {wk} | {we} | {wj} | ×{ratio:.1f} |")

# appendix B: longest JA names anywhere (wheel / HUD / list risk)
long_ja = sorted(((width(ja), ja, k) for _, _, (k, ko, en, ja, _) in rows if not k.startswith(("ui.", "msg.", "tip.", "vo.")) and width(ja) >= 28), reverse=True)
out.append("\n## 부록 B. 긴 일본어 이름 (폭 28 이상, 자동 계산)\n\n전각 14자가 넘는 이름이다. 주문 휠, 빠른 칸, HUD에는 짧은 이름 키가 필요하다.\n\n| 日本語 | 폭 | 키 |\n|--------|---:|----|")
for w, ja, k in long_ja:
    out.append(f"| {md_cell(ja)} | {w} | `str.{k}` |")

open(f"{OUT}/glossary-ko-en-ja.md", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
with open(f"{OUT}/glossary-ko-en-ja.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["keys", "ko", "en", "ja", "_note"])
    for _, _, (k, ko, en, ja, memo) in rows:
        w.writerow([f"str.{k}", ko, en, ja, memo])
print(len(rows), "rows,", len(unsure), "unsure JA,", len(flag), "UI length flags,", len(long_ja), "long JA")
