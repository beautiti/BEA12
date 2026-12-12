# מסמך החרגות: סריקה ראשית (Kiki2)

המסמך משלים את `MACHINE_STATES_LIST.md`. כל המספרים בו מגיעים מהקוד שב-`Kiki2/code/` ומהפלטים שב-`Kiki2/out/`.

## 1. ענפים: מה נפתח ונקרא

**כל הענפים נקראו**, כל ההיסטוריה של כל אחד. ההיסטוריה נקראה ב-`git log --all` וב-`git rev-list --all --objects`, ותוכן כל קצה ענף ב-`git ls-tree -r`.
- **ענף שנמחק מהשרת:** ענף שמסומן "לא" בעמודה "קיים בשרת" נמחק מהשרת, אבל הקומיטים שלו עדיין שמורים בעותק המקומי, והם נסרקו.
- **בדיקה נוספת (`git fsck --unreachable --no-reflogs`):** 0 אובייקטים שלא שייכים לאף ענף, 0 ‏stash, ו-0 refs אחרים (tags ו-notes) בשני המאגרים.

| מאגר | סוג ref | ענף | קיים בשרת | קצה | קומיטים | נקרא |
|---|---|---|---|---|---|---|
| Mor | local | [Kim](https://github.com/beautiti/Mor/tree/758ccb6c1f4b5e737b8503bd746a3a2b47155115) | כן | `758ccb6c1f` | 543 | כן |
| Mor | local | [claude/fervent-knuth-gd0wpk](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת) | `e1c38e0b6e` | 98 | כן |
| Mor | local | [claude/github-system-documentation-28133z](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת) | `e1c38e0b6e` | 98 | כן |
| Mor | remote | [Kim](https://github.com/beautiti/Mor/tree/758ccb6c1f4b5e737b8503bd746a3a2b47155115) | כן | `758ccb6c1f` | 543 | כן |
| Mor | remote | [Kim2](https://github.com/beautiti/Mor/tree/026b65c5e9dc5065f38406099ab988cb288f9443) | כן | `026b65c5e9` | 541 | כן |
| Mor | remote | [Kim3](https://github.com/beautiti/Mor/tree/0430c35c660e49ea9bf3d76038ee5df0362f9bcd) | כן | `0430c35c66` | 7 | כן |
| Mor | remote | [claude/R1-blind](https://github.com/beautiti/Mor/tree/6b73ad0cd981346ad4bfd6b0da65da803915ee28) | כן | `6b73ad0cd9` | 8 | כן |
| Mor | remote | [claude/admiring-babbage-6frgmj](https://github.com/beautiti/Mor/tree/a72c552f0b6443bbb1d7416e7ae12832c9c2bf0a) | לא (נמחק מהשרת) | `a72c552f0b` | 101 | כן |
| Mor | remote | [claude/blissful-gauss-a9wsla](https://github.com/beautiti/Mor/tree/2dea13d63b5ecf5cf5637a1b2d1b1b9cde2abebc) | לא (נמחק מהשרת) | `2dea13d63b` | 111 | כן |
| Mor | remote | [claude/branch2-scientific-protocol-6m3gms](https://github.com/beautiti/Mor/tree/f1fe114057dc84c957143791360c984af01ae860) | כן | `f1fe114057` | 121 | כן |
| Mor | remote | [claude/brave-brown-zobtpd](https://github.com/beautiti/Mor/tree/7e20d12c569dae98521172ee40935bef20f7ba07) | לא (נמחק מהשרת) | `7e20d12c56` | 45 | כן |
| Mor | remote | [claude/charming-lamport-c9gm0d](https://github.com/beautiti/Mor/tree/68da2a6c40b07d84f2a22a9d7a806be93ab9c842) | כן | `68da2a6c40` | 156 | כן |
| Mor | remote | [claude/dazzling-edison-5c0ijv](https://github.com/beautiti/Mor/tree/91bdf660bd955fa7ac3d9c77c2a1ea7c81df2f31) | כן | `91bdf660bd` | 127 | כן |
| Mor | remote | [claude/determined-hamilton-qg6l05](https://github.com/beautiti/Mor/tree/5536150e2b0c9e910497106e5c52d2306f44ba3a) | כן | `5536150e2b` | 115 | כן |
| Mor | remote | [claude/epic-gauss-vc5clg](https://github.com/beautiti/Mor/tree/82ea132cb3fbb8d7c49bd8175998c34b54eaf3d2) | כן | `82ea132cb3` | 101 | כן |
| Mor | remote | [claude/fervent-knuth-gd0wpk](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת) | `e1c38e0b6e` | 98 | כן |
| Mor | remote | [claude/festive-brown-05zgwx](https://github.com/beautiti/Mor/tree/68bc139f03b271bfdeb32ecd79fac1ff4432b656) | כן | `68bc139f03` | 155 | כן |
| Mor | remote | [claude/focused-ramanujan-rznyro](https://github.com/beautiti/Mor/tree/79d8b6470433fee0d620828e21569c8cdca97a05) | לא (נמחק מהשרת) | `79d8b64704` | 76 | כן |
| Mor | remote | [claude/github-documentation-system-pm8w4q](https://github.com/beautiti/Mor/tree/052a67816b5ecd6463ecd65fdabbc09bca0e71e5) | כן | `052a67816b` | 149 | כן |
| Mor | remote | [claude/github-system-documentation-28133z](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת) | `e1c38e0b6e` | 98 | כן |
| Mor | remote | [claude/hopeful-darwin-6rj5pd](https://github.com/beautiti/Mor/tree/b3d116457f76f748fb016c85cb176394dd25b90a) | לא (נמחק מהשרת) | `b3d116457f` | 34 | כן |
| Mor | remote | [claude/mathematical-spaces-dynamics-22ca8g](https://github.com/beautiti/Mor/tree/722f46549338d73e1a36697093772ab3ef4aa99d) | כן | `722f465493` | 108 | כן |
| Mor | remote | [claude/merge-combinatorial-topological-identities-9u7csw](https://github.com/beautiti/Mor/tree/5cef6ca354695e1d58e0174af38c636dc35b082f) | כן | `5cef6ca354` | 103 | כן |
| Mor | remote | [claude/modest-cray-17n6ig](https://github.com/beautiti/Mor/tree/b31a4ba1134a735ee7a1d591bf62a69b21cd5657) | כן | `b31a4ba113` | 152 | כן |
| Mor | remote | [claude/nice-pasteur-w3a30u](https://github.com/beautiti/Mor/tree/3f028195ed20c559c74a5e991df6d4495a9f0acd) | לא (נמחק מהשרת) | `3f028195ed` | 57 | כן |
| Mor | remote | [claude/s1-s11-full-recovery-verification-kfc7lq](https://github.com/beautiti/Mor/tree/d0cba629f7286655557ee40c88cbf367861b674b) | כן | `d0cba629f7` | 526 | כן |
| Mor | remote | [claude/serene-meitner-ufbwlj](https://github.com/beautiti/Mor/tree/bf868e2ee301f8f4e7765b7da29c3d9fc42220f7) | כן | `bf868e2ee3` | 136 | כן |
| Mor | remote | [claude/simplex-merge-identity-iilny6](https://github.com/beautiti/Mor/tree/6349ee75755074ffa3b75e0df6131faa82e0d196) | כן | `6349ee7575` | 146 | כן |
| Mor | remote | [claude/stoic-cannon-9xo0uh](https://github.com/beautiti/Mor/tree/8e5266156f95864cec32852592965e81989ea892) | כן | `8e5266156f` | 129 | כן |
| Mor | remote | [claude/upbeat-archimedes-lhx59l](https://github.com/beautiti/Mor/tree/114be06712f27ed851c90ff4598512b50519e206) | כן | `114be06712` | 198 | כן |
| Mor | remote | [claude/upbeat-brown-osjnq5](https://github.com/beautiti/Mor/tree/659fcd9b2cce2c5c3061dc845e371c6c9773d3ee) | לא (נמחק מהשרת) | `659fcd9b2c` | 102 | כן |
| Mor | remote | [claude/upbeat-davinci-lmgylr](https://github.com/beautiti/Mor/tree/91330cc7b9e77e5505211b34934caf03ca09447f) | כן | `91330cc7b9` | 100 | כן |
| Mor | remote | [claude/youthful-lamport-vkt3vv](https://github.com/beautiti/Mor/tree/2336c7ebe4f6c05b30120d77eb28e1453115361d) | כן | `2336c7ebe4` | 102 | כן |
| Mor | remote | [kill1](https://github.com/beautiti/Mor/tree/27199f9e687fade2296aeb8b89798e6152652357) | כן | `27199f9e68` | 190 | כן |
| Mor | remote | [limor](https://github.com/beautiti/Mor/tree/e3a839556bd857ef87003ca8ca823add78543eed) | כן | `e3a839556b` | 102 | כן |
| Mor | remote | [pr1](https://github.com/beautiti/Mor/tree/b3d116457f76f748fb016c85cb176394dd25b90a) | לא (נמחק מהשרת) | `b3d116457f` | 34 | כן |
| Mor | remote | [pr2](https://github.com/beautiti/Mor/tree/7e20d12c569dae98521172ee40935bef20f7ba07) | לא (נמחק מהשרת) | `7e20d12c56` | 45 | כן |
| Mor | remote | [pr3](https://github.com/beautiti/Mor/tree/3f028195ed20c559c74a5e991df6d4495a9f0acd) | לא (נמחק מהשרת) | `3f028195ed` | 57 | כן |
| Mor | remote | [pr4](https://github.com/beautiti/Mor/tree/79d8b6470433fee0d620828e21569c8cdca97a05) | לא (נמחק מהשרת) | `79d8b64704` | 76 | כן |
| Mor | remote | [pr5](https://github.com/beautiti/Mor/tree/0e3de3e26505f4a6844a3bf4e74291b3e1c3b77c) | לא (נמחק מהשרת) | `0e3de3e265` | 123 | כן |
| Mor | remote | [simplx](https://github.com/beautiti/Mor/tree/844ecf79d8b59ba2529e43e5c66c82fb61825e33) | כן | `844ecf79d8` | 124 | כן |
| Mor | remote | [titi](https://github.com/beautiti/Mor/tree/744144ca5fcd0284e7fd8223cb29d5b5932fb63b) | כן | `744144ca5f` | 523 | כן |
| Mor | remote | [titi2](https://github.com/beautiti/Mor/tree/869b80612cb23247901e82d7fe2771e4f7ad9715) | כן | `869b80612c` | 201 | כן |
| Mor | remote | [titi3](https://github.com/beautiti/Mor/tree/a88efff56746487f6b884d4498f04fe832eb379b) | כן | `a88efff567` | 524 | כן |
| Mor99 | local | [claude/fervent-bell-fnpcy4](https://github.com/beautiti/Mor99/tree/5b384f1e6fe3678eb7ddd4c44c493bb36d86528f) | כן | `5b384f1e6f` | 47 | כן |
| Mor99 | remote | [Titi](https://github.com/beautiti/Mor99/tree/2ea6c255fde298878c65a44b01c5415b43f32297) | כן | `2ea6c255fd` | 67 | כן |
| Mor99 | remote | [claude/fervent-bell-fnpcy4](https://github.com/beautiti/Mor99/tree/4b6ac4e48c42b3c16483a165022f2ec36e0d7b47) | כן | `4b6ac4e48c` | 48 | כן |
| Mor99 | remote | [claude/three-agents-system-analysis-23x08h](https://github.com/beautiti/Mor99/tree/3da600bee6a2f288f7bd9a184360f1b826652391) | כן | `3da600bee6` | 53 | כן |
| Mor99 | remote | [claude/vigilant-einstein-4kjf2y](https://github.com/beautiti/Mor99/tree/105796467990a54b6f92a28892036c4b4672161d) | כן | `1057964679` | 53 | כן |
| Mor99 | remote | [copies](https://github.com/beautiti/Mor99/tree/43d98594e25b22e1c88ae8804121ea080c871ef5) | כן | `43d98594e2` | 150 | כן |
| Mor99 | remote | [pm8w4q](https://github.com/beautiti/Mor99/tree/4b6ac4e48c42b3c16483a165022f2ec36e0d7b47) | כן | `4b6ac4e48c` | 48 | כן |
| Mor99 | remote | [titi2](https://github.com/beautiti/Mor99/tree/4470898c922343c26d5dcbdef4176494c894bf4a) | כן | `4470898c92` | 126 | כן |

**ענפים שלא נפתחו:** אין. כל ענף שקיים היום בשרת (`git ls-remote --heads origin`) קיים גם כ-ref מקומי, ונסרק.

## 2. שאילתות וביטויים שהורצו בפועל (מועתקים מהקוד)

**א. שאילתות git**
```
git ls-remote --heads origin
git fetch origin '+refs/heads/*:refs/remotes/origin/*'
git for-each-ref --format='%(objectname) %(refname)' refs/remotes/origin refs/heads
git rev-list --count <tip>
git -c core.quotePath=false log --all --raw --no-abbrev --no-renames --format='C %H %ad' --date=short
git -c core.quotePath=false rev-list --all --objects
git log --all -m --format='%H %ad' --find-object=<blob>   (blobs that appear only in a merge)
git -c core.quotePath=false ls-tree -r <tip>
git cat-file blob <sha> / git cat-file -t <sha>
git fsck --unreachable --no-reflogs ; git stash list
```
**ב. ביטויים.** כולם רצים עם `re.I`, כלומר מתאימים גם לאותיות גדולות וגם לקטנות. עבור אובייקט גדול מ-2MiB אותם ביטויים בדיוק רצים ב-`grep -P -i -o -a`.
```
RX_MS    = re.compile(r'(?:clauses?\s*=|vars\s*=|UNSAT|\bSAT\b|cnf|solver|symbols\s*=|planted|reset\s*=\s*(?:q0|free))', re.I)
RX_FIBER = re.compile(r'(?:N_A|segment|Abc|z\s*=\s*K|C\s*<=|C\s*\\in|\bz_?mod)', re.I)
RX_BASE  = re.compile(r'(?:k.?kernel|base\s*\d|digits|Thue|Morse|Cobham|Zeckendorf)', re.I)
RX_MS_EXT = re.compile(r'(?:\bmealy\b|\bmoore\b|\bDFA\b|\bNFA\b|finite[\s_-]*state|state[\s_-]*machine|automat(?:on|a)\b'
                       r'|no\s+machine\s+with|machine\s+with\s+k|\bk\s*<=\s*\d+\s+states|\bnum_states\b|\bn_states\b|\bk_states\b'
                       r'|\bstates\s*=\s*\d|\bq0\b|free[\s_-]*start|reset[\s_-]*conflict|myhill|nerode'
                       r'|\bpysat\b|\bpycosat\b|cadical|glucose|minisat|lingeling|maplechrono|\bIDPool\b|\bCardEnc\b|\bPBEnc\b'
                       r'|\bdrat\b|dimacs|^p\s+cnf\s|add_clause|append_formula|\.solve\(|get_model|sat_states'
                       r'|input\s+prefix|different\s+output|output\s+alphabet|transition\s+(?:table|function)|minimal\s+(?:machine|automaton)'
                       r'|מצבי\s*מכונה|מספר\s+(?:ה)?מצבים|מכונת\s+(?:מילי|mealy)|אוטומט|מצב\s+(?:ה)?התחלה|חסם\s+(?:תחתון|עליון)[^\n]{0,20}מצבים|מצבים:)', re.I | re.M)
RX_RUN = re.compile(r'^(?=[^\n]*(?:clauses|vars|unsat|solver|cadical|glucose|minisat|states|planted|steps|symbols|reset|blocks))'
                    r'[^\n]*?(?<![A-Za-z_])k\s*=\s*\d+\b[^\n]{0,260}?\b(?:UNSAT|SAT)\b', re.I | re.M)
RX_DIMACS = re.compile(rb'^p\s+cnf\s+\d+\s+\d+', re.M)
SHA256_LINE = re.compile(rb'^([0-9a-f]{64})\s+\*?(.+?)\s*$', re.M | re.I)   # SHA256SUMS / *.sha256 / MANIFEST*
SIG_HEX = re.compile(rb'^\s*([0-9a-f]{128})\s*', re.I)                      # *.sig = sha512
```
- **`RX_MS`, `RX_FIBER`, `RX_BASE`:** שלושת הביטויים שלך, כלשונם.
- **`RX_MS_EXT`:** ההרחבה שלי, לאובייקטים של מצבי מכונה בלבד.
- **`RX_RUN`:** מזהה שורת ריצה.

**ג. כללי הסיווג** (`code/ms_classify.py`):
```
REPORT_NAME = re.compile(r'(report|summary|synthesis|audit|ledger|readme|index|inventory|registry|claims?\b|catalog|manifest'
                         r'|journal|answers|handoff|changelog|overview|status|notes|review|verdict|findings|conclusion|map_formal|'
                         r'system_map|toc|digest|recap|protocol|plan\b|todo)', re.I)
SCANNER_SRC = re.compile(r'(UNSAT\|SAT|re\.compile\([^)]*(UNSAT|clauses|cnf)|scan_v2|ledger|git\s+(log|ls-tree|cat-file|grep)|rev-list)', re.I)
CONSTRUCT = re.compile(r'(\bq0\b|reset[\s_-]*conflict|myhill|nerode|\bn_states\b|\bnum_states\b|\bk_states\b|states\s*=\s*\d'
                       r'|no\s+machine\s+with|machine\s+with\s+k|k\s*<=\s*\d+\s+states|free[\s_-]*start|sat_states|input\s+prefix|different\s+output|output\s+alphabet'
                       r'|minimal\s+(?:machine|automaton))', re.I)
CONSTRUCT_OUT = re.compile(r'(\bq0\b|reset\s+conflict|myhill|nerode|\bn_states\b|\bnum_states\b|\bk_states\b|states\s*=\s*\d'
                           r'|no\s+machine\s+with|machine\s+with\s+k|k\s*<=\s*\d+\s+states|free\s+start|input\s+prefix|different\s+output|output\s+alphabet'
                           r'|minimal\s+(?:machine|automaton))', re.I)
KIND = re.compile(r'(mealy|moore|dfa|nfa|automat|finite[\s_-]*state|state[\s_-]*machine|reset[\s_-]*conflict|no\s+machine|input\s+prefix|output\s+alphabet|מכונ|אוטומט|מצבים)', re.I)
META_PATH = re.compile(r'(inventor|scan|duplicates|strings_scanned|_labeled|COMMITS|user_messages|assistant_messages|other_tools'
                       r'|tool_calls|tool_results|conversation|registry|catalog|corpus_index|meanings|/mapping/truth/|claims|ledger'
                       r'|dedup|tree_before|tree_after|verification|move_log|docs_index|/raw/|evidence|file_?list|listing|vocab'
                       r'|relevance|statements|templates|links\.json|(?:^|/)mapping/state\.json'
                       r'|/maps\d*/|/items/|spec|aspects|decisions|disposition|defs\d*|truth|tokens|collisions|signature|gamma/roots|agent_scratch|direction|render|agents_out|_files\.tsv)', re.I)
```
**הכללים לפי הסדר:**
1. **פלט פותר:** `.cnf` או כותרת DIMACS נכללים כ-O4, ו-`.drat` נכלל כ-O5.
2. **קובץ מטא:** נתיב שתואם ל-`META_PATH` מוחרג, אלא אם יש בו ייבוא פותר או שורת ריצה.
3. **מסמכים:** `.md`, `.html`, `.svg`, `.dot` ו-`.tex` מוחרגים, וכך גם קובץ ששמו תואם ל-`REPORT_NAME`.
4. **סקריפטים:**
   - עם ייבוא או קריאה לפותר: S1 עד S6, לפי הקידוד;
   - סורק: מוחרג;
   - `.py` שיש בו גם `CONSTRUCT` וגם `KIND`: S7;
   - כל השאר: מוחרג.
5. **פלטים:**
   - עם שורת ריצה: O1 או O2;
   - עם `CONSTRUCT_OUT` ו-`KIND`: O3;
   - כל השאר: מוחרג.

## 3. מה לא נקרא, ולמה

**סיומות שלא נקראו** (מספר ה-blobs לכל סיומת):

```
  skipped_binary_ext:.bin: 12
  skipped_binary_ext:.docx: 49
  skipped_binary_ext:.done: 2
  skipped_binary_ext:.gitignore: 1
  skipped_binary_ext:.lock: 1
  skipped_binary_ext:.npy: 2
  skipped_binary_ext:.npz: 4
  skipped_binary_ext:.pdf: 72
  skipped_binary_ext:.pem: 1
  skipped_binary_ext:.pkl: 1
  skipped_binary_ext:.png: 12
  skipped_binary_ext:.pyc: 9
  skipped_binary_ext:.xlsx: 14
```
- **`.xlsx` (14):** הרשומות הגולמיות של המערכת. לא נפתחו: הן נתוני קלט, לא סקריפט ולא פלט של חישוב מצבים.
- **`.pdf` (72) ו-`.docx` (49):** מסמכים ודוחות, ודוחות מוחרגים ממילא לפי ההגדרה. לא נפתחו כי הם בינאריים. **פער:** אם יש בתוכם טבלת ריצות, היא לא נבדקה.
- **`.png`, `.npy`, `.npz`, `.pkl`, `.bin`, `.pyc`, `.pem`, `.lock`, `.done` ו-`.gitignore`:** תמונות, מערכים בינאריים, קוד מהודר וקבצי מערכת. לא נקראו.
- **`.cnf` ו-`.drat`:** נקראו רק 200KB ראשונים של כל קובץ. הסיווג שלהם נקבע לפי הסוג והכותרת, והמשך התוכן הוא מספרים בלבד.
- **submodules:** רשומות git מסוג 160000 דולגו.
- **`Kiki/` ו-`Kiki2/`:** הוחרגו מהחיפוש, כי הם פלטים של הסוכן הקודם ושל הסריקה הזו.
- **קבצים בתוך ארכיונים:** כל ארכיון נפתח, כולל ארכיונים מקוננים עד עומק 5.
  - קבצים מסוג `.xlsx`, `.docx` ו-`.pptx` בתוך ארכיון לא נפתחו כארכיון.
  - קבצים בינאריים בתוך ארכיון לא נסרקו.

**ארכיונים שלא נפתחו בגלל שגיאה (2):**

| מאגר | ארכיון | שגיאה |
|---|---|---|
| Mor | [unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor/blob/1a3a0339c60900980359a42f071e619bbdcd4aa1/unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz) | __ERROR__:EOFError:Compressed file ended before the end-of-stream marker was reached |
| Mor | [unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor/blob/547b082c82ea49fc90a6edfe49ce89a9a1b9c4d1/unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz) | __ERROR__:EOFError:Compressed file ended before the end-of-stream marker was reached |

## 4. מועמדים שהוחרגו

**מי נחשב מועמד:** כל אובייקט שאחד הביטויים נדלק עליו.
**הרשימה המלאה:** `out/ms_classified.tsv`. לכל אובייקט יש בה לינק ונימוק, בעמודות `decision` ו-`reason`.

| נימוק | מיקומים |
|---|---|
| meta file about the repository/conversation | 1453 |
| regex hit only, no run line, no automaton output | 1023 |
| report/document type .md | 866 |
| machine-state regex hit only | 540 |
| summary/report by name | 149 |
| report/document type .html | 81 |
| file type .patch not a script or computation output | 27 |
| report/document type .dot | 23 |
| report/document type .svg | 23 |
| file type .jsonl not a script or computation output | 6 |
| file type .c not a script or computation output | 6 |

## 5. קבצים שהסקריפטים שברשימה מזכירים, ושלא נמצאו בשום מקום

**מה נבדק:** כל שם קובץ שמופיע כמחרוזת בסקריפט `.py` שנכלל ברשימה. תבנית f-string הומרה לתבנית חיפוש עם `*`.
**איפה חיפשתי:** בשמות של כל ה-blobs בכל ההיסטוריה של שני המאגרים (`rev-list --all --objects`), ובשמות של כל הקבצים בכל הארכיונים (`out/archive_member_names.tsv`).
**איפה לא חיפשתי:** בתוך קבצי `.pdf` ו-`.docx`, וב-blobs של submodules.

**נמצאו 0 שמות חסרים.** מקור ההפניה של כל אחד ב-`out/referenced_missing.tsv`.

| שם חסר | מוזכר ב |
|---|---|

## 6. סטיות מההגדרה, ומגבלות

1. **`\bSAT\b` עם `re.I` תופס גם "Sat" (שבת) בקבצי תאריכים.**
   - **הספירה הגולמית:** `RX_MS` רץ כלשונו, וזה מנפח את מספר הפגיעות שלו.
   - **התיקון בשורות ריצה (`RX_RUN`):** הוספתי דרישה שבאותה שורה תופיע גם מילת פותר.
   - **מקור הממצא:** הבעיה התגלתה כשהקובץ `06_regimes_clocks.out` נכנס בטעות לקטגוריה O1.
2. **חתימה ✍️:** ההגדרה שלך היא hash תיעודי (`SHA256SUMS`).
   - **הרחבה:** במאגר נמצאו 182 קבצי `.sig` שכל אחד מהם מכיל sha512 של קובץ. גם אותם סימנתי, בתווית `sig-sha512`, בנפרד מ-`sha256`.
   - **ההחלטה בידייך:** אם הם לא נחשבים חתימה, מספיק להתעלם מהתווית.
3. **ההרחבה `RX_MS_EXT`** כוללת מונחים שאינם בביטוי שלך: `mealy`, `dfa`, `q0`, `myhill`, `nerode`, `pysat`, `cadical`, `drat`, `dimacs`, `no machine with` ועוד. הרשימה המלאה בסעיף 2.
4. **קטגוריה S7 (חישוב מצבים בלי פותר) נקבעת לפי ביטויים, לא לפי הרצה.** ייתכנו בה גם החמצות וגם הכללות־יתר, והסוכן העוקב בודק את זה.
5. **ספירה לפי תוכן:** כל תוכן נספר פעם אחת, ותחתיו מפורטים כל המיקומים שלו. ארכיון שקיים בשני המאגרים נפתח פעם אחת לכל מאגר.
6. **שינוי שם:** הלוג רץ עם `--no-renames`, ולכן שינוי שם נרשם כמחיקה וכהוספה. ה-blob זהה, ולכן אין לזה השפעה על הרשימה.
7. **לינקים:** כל לינק מקובע לקומיט שהכניס את הקובץ. לקובץ שבתוך ארכיון, הלינק הוא לארכיון, ואחריו הנתיב בתוכו.
