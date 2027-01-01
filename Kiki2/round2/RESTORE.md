# שחזור מלא: ענף Titi שנמחק, והוכחות k13 בהתחלה חופשית

## 1. מה היה בסכנה

- **שמונה קומיטים לא שייכים לאף ענף חי ב-Mor**, לפי `git rev-list <8> --not <כל הענפים החיים> <refs/pull/*>`. GitHub עלול למחוק אותם בניקוי.
- **שישה מהם הם קומיטי "move all N files to branch 'copies'":**
  - אלה `bb9273b`, `ad25f6b`, `84a71e6`, `c463e75`, `9f15cbf` ו-`5062ea8`.
  - העץ שלהם ריק.
  - כל blob בקומיט-האב שלהם קיים בענף חי. נבדק: 0 חסרים.
  - לכן לא אבד בהם תוכן.
- **שניים הם הקומיטים של `robot/automata` בענף Titi שנמחק מ-Mor:** `030e52a` ו-`efff515`. בהם 34 blobs שאינם קיימים באף ענף חי.
- **ה-PRs:** הקומיטים של PR 5, PR 6 ו-PR 7 (`0e3de3e`, `f60ba15`, `739b57f`) שמורים ב-`refs/pull/*`. GitHub לא מוחק את ה-refs האלה, ולכן אין בהם סכנה.

## 2. מה שוחזר

- **`restore/Titi_efff515/`:** כל `robot/automata/` (32 קבצים), ועוד `robot/04_DECISIONS.md` ו-`robot/README.md`, כפי שהם במצב האחרון של הענף (`efff515`).
- **`restore/Titi_030e52a_superseded/`:** 3 הגרסאות הקודמות שהוחלפו ב-`efff515`: `README.md`, `a4_clique.py` ו-`a5_open.py`.
- **השמירה של הקומיטים עצמם:** הענף `Kim` כולל עכשיו קומיט מיזוג מסוג `-s ours` עם `030e52a`, `efff515` ושישת קומיטי ה-move.
  - **מה הוא עושה:** הקומיטים נעשים ישיגים מענף חי, ולכן GitHub לא ימחק אותם, והלינקים אליהם יישארו תקינים.
  - **מה הוא לא עושה:** המיזוג לא משנה אף קובץ בעץ של `Kim`.

**אימות:** כל קובץ שוחזר ב-`git show <commit>:<path>`. בדקתי ש-`git hash-object` של הקובץ המשוחזר שווה ל-blob המקורי, ולא נמצאה אי-התאמה.

| # | קובץ | קומיט מקור | blob | sha256 | לינק למקור |
|---|---|---|---|---|---|
| 1 | `Titi_efff515/robot/04_DECISIONS.md` | `efff515` | `250ea85a393d` | `d7531331762f23a3…` | [robot/04_DECISIONS.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/04_DECISIONS.md) |
| 2 | `Titi_efff515/robot/README.md` | `efff515` | `054a08e0fe6c` | `05579f8f3cc5a2aa…` | [robot/README.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/README.md) |
| 3 | `Titi_efff515/robot/automata/10_INFRA_TITI2_AUTOMATA.md` | `efff515` | `3ac0806b5174` | `b425fbafdf7c9f62…` | [robot/automata/10_INFRA_TITI2_AUTOMATA.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/10_INFRA_TITI2_AUTOMATA.md) |
| 4 | `Titi_efff515/robot/automata/11_REGISTRY_AUTOMATA.md` | `efff515` | `43eea0d02505` | `b3f7053653db14db…` | [robot/automata/11_REGISTRY_AUTOMATA.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/11_REGISTRY_AUTOMATA.md) |
| 5 | `Titi_efff515/robot/automata/12_CORE_ERRORS_AUTOMATA.md` | `efff515` | `c2230cc5a611` | `75d74b8b9053442c…` | [robot/automata/12_CORE_ERRORS_AUTOMATA.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/12_CORE_ERRORS_AUTOMATA.md) |
| 6 | `Titi_efff515/robot/automata/13_SYNTHESIS_AUTOMATA.md` | `efff515` | `a826b5cf7e60` | `c8c8770f6a6a48ff…` | [robot/automata/13_SYNTHESIS_AUTOMATA.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/13_SYNTHESIS_AUTOMATA.md) |
| 7 | `Titi_efff515/robot/automata/14_DECISIONS_AUTOMATA.md` | `efff515` | `1bc2105b6779` | `12c7d590b0868661…` | [robot/automata/14_DECISIONS_AUTOMATA.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/14_DECISIONS_AUTOMATA.md) |
| 8 | `Titi_efff515/robot/automata/README.md` | `efff515` | `bfe2027fe4cc` | `5eb54edb0a9e0221…` | [robot/automata/README.md](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/README.md) |
| 9 | `Titi_efff515/robot/automata/registry_automata.tsv` | `efff515` | `a5f6019f4980` | `08c70ae9550e1922…` | [robot/automata/registry_automata.tsv](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/registry_automata.tsv) |
| 10 | `Titi_efff515/robot/automata/code/a2_mealy.py` | `efff515` | `75f9568b29e9` | `10630354a16a3ec2…` | [robot/automata/code/a2_mealy.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a2_mealy.py) |
| 11 | `Titi_efff515/robot/automata/code/a3_checks.py` | `efff515` | `f28178050db1` | `a3e63bdd3afb5b86…` | [robot/automata/code/a3_checks.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a3_checks.py) |
| 12 | `Titi_efff515/robot/automata/code/a4_clique.py` | `efff515` | `dac17767cd96` | `9e6520a35c244f4e…` | [robot/automata/code/a4_clique.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a4_clique.py) |
| 13 | `Titi_efff515/robot/automata/code/a4_verify.py` | `efff515` | `ae79dd1bbc80` | `7c8b4335dbfda765…` | [robot/automata/code/a4_verify.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a4_verify.py) |
| 14 | `Titi_efff515/robot/automata/code/a5_open.py` | `efff515` | `eae625048222` | `434c5d76659fe789…` | [robot/automata/code/a5_open.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a5_open.py) |
| 15 | `Titi_efff515/robot/automata/code/a6_verify_cal.py` | `efff515` | `9295e6fd4849` | `98ada99200b97563…` | [robot/automata/code/a6_verify_cal.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a6_verify_cal.py) |
| 16 | `Titi_efff515/robot/automata/code/a_inputs.py` | `efff515` | `22394430d71e` | `a21a1200a31dcd93…` | [robot/automata/code/a_inputs.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a_inputs.py) |
| 17 | `Titi_efff515/robot/automata/code/a_registry.py` | `efff515` | `15245b48884f` | `823bb84a7351975b…` | [robot/automata/code/a_registry.py](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/code/a_registry.py) |
| 18 | `Titi_efff515/robot/automata/out/a2_k13_proof.txt` | `efff515` | `7a3df3a532ac` | `ed00c24c3b63a501…` | [robot/automata/out/a2_k13_proof.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a2_k13_proof.txt) |
| 19 | `Titi_efff515/robot/automata/out/a2_v0_k17_free.txt` | `efff515` | `942b61a7b46a` | `1d7d077a40bc5799…` | [robot/automata/out/a2_v0_k17_free.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a2_v0_k17_free.txt) |
| 20 | `Titi_efff515/robot/automata/out/a2_v2_canon_free.txt` | `efff515` | `f3bc527f7a99` | `9d2153ccb0331d2f…` | [robot/automata/out/a2_v2_canon_free.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a2_v2_canon_free.txt) |
| 21 | `Titi_efff515/robot/automata/out/a3_checks_out.txt` | `efff515` | `80bafac2b7f6` | `02736ac227238fc6…` | [robot/automata/out/a3_checks_out.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a3_checks_out.txt) |
| 22 | `Titi_efff515/robot/automata/out/a4_clique_out.txt` | `efff515` | `8ac407abfa62` | `d3c310c3895d7db6…` | [robot/automata/out/a4_clique_out.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a4_clique_out.txt) |
| 23 | `Titi_efff515/robot/automata/out/a5_open_out.txt` | `efff515` | `d7443ee21b5b` | `3ab44f7916c91625…` | [robot/automata/out/a5_open_out.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a5_open_out.txt) |
| 24 | `Titi_efff515/robot/automata/out/a6_verify_cal_out.txt` | `efff515` | `a7e9815ecd8c` | `fe8e095520e20a53…` | [robot/automata/out/a6_verify_cal_out.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a6_verify_cal_out.txt) |
| 25 | `Titi_efff515/robot/automata/out/a_inputs_out.txt` | `efff515` | `d8e0d5127d91` | `110eea22fd50771e…` | [robot/automata/out/a_inputs_out.txt](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/a_inputs_out.txt) |
| 26 | `Titi_efff515/robot/automata/out/clique_v0_411.json` | `efff515` | `41c0a0bf2c1c` | `a6ea01f5c915edb7…` | [robot/automata/out/clique_v0_411.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v0_411.json) |
| 27 | `Titi_efff515/robot/automata/out/clique_v2+B_heb_day_31.json` | `efff515` | `12583d3c3b44` | `05eee0c606836a9a…` | [robot/automata/out/clique_v2+B_heb_day_31.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_heb_day_31.json) |
| 28 | `Titi_efff515/robot/automata/out/clique_v2+B_heb_month_no(Nisan=1)_45.json` | `efff515` | `32598edd95d2` | `67b555719c6bf556…` | [robot/automata/out/clique_v2+B_heb_month_no(Nisan=1)_45.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_heb_month_no%28Nisan%3D1%29_45.json) |
| 29 | `Titi_efff515/robot/automata/out/clique_v2+B_leap_258.json` | `efff515` | `da13b6d35638` | `999802d64d77a681…` | [robot/automata/out/clique_v2+B_leap_258.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_leap_258.json) |
| 30 | `Titi_efff515/robot/automata/out/clique_v2+B_metonic_year_48.json` | `efff515` | `469559bdb83f` | `cbabc36c72e8ae80…` | [robot/automata/out/clique_v2+B_metonic_year_48.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_metonic_year_48.json) |
| 31 | `Titi_efff515/robot/automata/out/clique_v2+B_rosh_hashana_weekday_190.json` | `efff515` | `5f9fda19def6` | `b28ce8b7502ae7c5…` | [robot/automata/out/clique_v2+B_rosh_hashana_weekday_190.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_rosh_hashana_weekday_190.json) |
| 32 | `Titi_efff515/robot/automata/out/clique_v2+B_year_kind_211.json` | `efff515` | `71c0ef232866` | `157bb942733b3de1…` | [robot/automata/out/clique_v2+B_year_kind_211.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_year_kind_211.json) |
| 33 | `Titi_efff515/robot/automata/out/clique_v2+B_year_length_145.json` | `efff515` | `846a2f8250bf` | `722b4e6e075ee259…` | [robot/automata/out/clique_v2+B_year_length_145.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2%2BB_year_length_145.json) |
| 34 | `Titi_efff515/robot/automata/out/clique_v2_408.json` | `efff515` | `f5ca76e60196` | `f44515010dd6989d…` | [robot/automata/out/clique_v2_408.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2_408.json) |
| 35 | `Titi_efff515/robot/automata/out/clique_v2_411.json` | `efff515` | `41c0a0bf2c1c` | `a6ea01f5c915edb7…` | [robot/automata/out/clique_v2_411.json](https://github.com/beautiti/Mor/blob/efff515c2ba0142ea20ae5f5698d87ab294329bc/robot/automata/out/clique_v2_411.json) |
| 36 | `Titi_030e52a_superseded/robot/automata/README.md` | `030e52a` | `d87fa63dbf37` | `ec3b6b13bb594ffb…` | [robot/automata/README.md](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/README.md) |
| 37 | `Titi_030e52a_superseded/robot/automata/code/a4_clique.py` | `030e52a` | `4ff4503dc062` | `d4f659a019f4cf78…` | [robot/automata/code/a4_clique.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a4_clique.py) |
| 38 | `Titi_030e52a_superseded/robot/automata/code/a5_open.py` | `030e52a` | `0a433a0913a5` | `af0094e641f3cf05…` | [robot/automata/code/a5_open.py](https://github.com/beautiti/Mor/blob/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb/robot/automata/code/a5_open.py) |

## 3. ההוכחות `k13_v0_free_canon` ו-`k13_v2_free_canon` (cnf, drat): נוצרו מחדש, לא נמצאו

**חיפוש:** הקבצים המקוריים לא נמצאו באף blob, באף קובץ בתוך ארכיון ובאף ref של שני המאגרים. גם חיפוש code ו-commits ב-GitHub החזיר 0. הפירוט ב-`K13_FREE_CANON.md`.

**השחזור:**
- **הקוד:** הסקריפט המקורי `robot/automata/code/a2_mealy.py` (`030e52a`), כלשונו.
- **הקלטים** נלקחו מ-Mor99 מהקומיט שלפני המחיקה, והם זהים לעותקים בענף `copies`:
  - `records.csv` מ-`4470898^:angel33/claude/out/records.csv`.
  - `06_records_full.csv` מ-`3da600b^:three_agents_analysis_…/unified_units/06_records_full.csv`.
- **הסביבה:** python-sat 1.9.dev27 (CaDiCaL 1.5.3, כמו `cadical153` בקוד). הפקודה: `PROOF=… python3 a2_mealy.py v0|v2 13 free canon 06_records_full.csv records.csv`.
- **הבדיקה:** בודק ה-RUP המקורי `c8_rupcheck.c` של Tomi1, כלשונו.

| מה נבדק | נרשם במקור (`a2_k13_proof.txt`) | בשחזור |
|---|---|---|
| v0: סעיפים | 565228 | 565228 (`p cnf 49634 565228`) |
| v0: תוצאה | UNSAT | UNSAT |
| v0: lemmas שנבדקו ב-RUP | 330518 | 330518, VERIFIED |
| v2: סעיפים | 566541 | 566541 (`p cnf 49894 566541`) |
| v2: תוצאה | UNSAT | UNSAT |
| v2: lemmas שנבדקו ב-RUP | 412002 | 412002, VERIFIED |

**מה אפשר לומר ומה לא:**
- **ה-CNF:** הקידוד דטרמיניסטי (IDPool לפי סדר יצירה, ובלי אקראיות), וכל מספר שנרשם תואם. לכן הוא כנראה זהה לקובץ המקורי.
- **ה-DRAT:** CaDiCaL דטרמיניסטי באותה גרסה, ומספר ה-lemmas זהה.
- **מה אי אפשר להוכיח:** אין במאגר sha256 של הקבצים המקוריים, ולכן אי אפשר להוכיח זהות ביט-בביט.
- **סימון הקבצים:** הם מסומנים "REGENERATED" ולא "מקור".

| קובץ | sha256 (לא דחוס) |
|---|---|
| `k13_v0_free_canon.cnf` (נשמר כ-`k13_v0_free_canon.cnf.gz`) | `dba1546c810bb9a6450b7851515543f01e2971942e7022152733ebdce21b2e6b` |
| `k13_v0_free_canon.drat` (נשמר כ-`k13_v0_free_canon.drat.gz`) | `d1f02a5ae3fe2f7a0127ca3d1a117db69b293c03c03872646fe6f36b57eb0672` |
| `k13_v2_free_canon.cnf` (נשמר כ-`k13_v2_free_canon.cnf.gz`) | `9497e99bd6863b4ad1518fdc2891891906019d2bb8ce0192e0e3991f36de7481` |
| `k13_v2_free_canon.drat` (נשמר כ-`k13_v2_free_canon.drat.gz`) | `826abe06958506bfb9231204a97c7196941030ef3c1540ba1365904383be149b` |

בתיקייה יש גם את הקלטים, את הקוד, את `regen.log`, את `rup.log`, את `ENV.txt`, ואת sha256 של קובצי ה-gz (`SHA256SUMS_gz.txt`).
