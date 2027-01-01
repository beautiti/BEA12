# מסמך החרגות של הסוכן העוקב (Kiki2/agent)

המסמך משלים את [`AGENT_COMPLEMENT_LIST.md`](AGENT_COMPLEMENT_LIST.md). כל המספרים בו מגיעים מהקוד שב-`Kiki2/agent/code/` ומהפלטים שב-`Kiki2/agent/out/`. יומן העבודה נמצא ב-[`AGENT_JOURNAL.md`](AGENT_JOURNAL.md).

## 0. תמצית

- **מה Claude החמיץ:** 55 תכנים שונים. הם מפורטים ברשימה המשלימה.
- **מה לדעתי Claude כלל בטעות:** 36 תכנים שונים (סעיף 7).
- **refs שלא נסרקו בסריקה הראשית:** 17 refs, ובהם 2 קומיטים עם תוכן מענף `Titi` של Mor, שנמחק מהשרת. כל `robot/automata/` נמצא רק שם (סעיף 1).
- **ההגדרה של "חתימה":** hash תיעודי (`SHA256SUMS`), כפי שהמשתמשת תיקנה.

## 1. ענפים ו-refs: מה נפתח ונקרא

**הענפים בשרת היום** (`git ls-remote --heads origin`): 27 ב-Mor ו-7 ב-Mor99, כלומר 34 ענפים. כולם נקראו, כל ההיסטוריה של כל אחד.

**refs שלא נסרקו בסריקה הראשית, ושהוספתי:**
1. `refs/pull/1..9/head` ב-Mor (`git fetch origin '+refs/pull/*/head:refs/agentpull/*'`).
   - הקומיטים של PR 6 (`f60ba15`, הענף `claude/fix-dynamic-system-state-1749-lbkkhg`) ושל PR 7 (`739b57f`, הענף `claude/statistical-order-file-y5yu17`) לא היו קיימים ב-clone בכלל.
   - שני הענפים נמחקו מהשרת.
2. **8 קומיטים מענפים שנמחקו מהשרת**, שזוהו מאירועי Push של GitHub (`gh api repos/beautiti/Mor/events`) ולא היו קיימים ב-clone. הם הובאו לפי SHA:
   - `030e52a`, `efff515`: ענף `Titi` של Mor. אלה קומיטי תוכן עם `robot/automata/`.
   - `9f15cbf` (`claude/fervent-knuth-gd0wpk`), `84a71e6` (`claude/github-documentation-system-29xco7`), `c463e75` (`claude/focused-ramanujan-rznyro`), `bb9273b` (`claude/vigilant-einstein-4kjf2y` ב-Mor), `5062ea8` (`claude/brave-brown-zobtpd`) ו-`ad25f6b` (`claude/upbeat-brown-osjnq5`). כל אחד מהם הוא "move all N files to branch 'copies'", כלומר מחיקה בלבד.
   - **סה"כ התווספו 10 קומיטים ו-45 אובייקטים** (`git rev-list <new> --not <52 refs>`).
- **ב-Mor99:** אין `refs/pull`. כל ה-head וה-before של אירועי Push קיימים מקומית.

**כל ה-refs שנקראו** (69: Mor 61, Mor99 8). "בשרת" פירושו שהענף קיים היום ב-`ls-remote --heads`.

| מאגר | ref | בשרת | קצה | קומיטים | נקרא |
|---|---|---|---|---|---|
| Mor | [refs/agentpull/1](https://github.com/beautiti/Mor/tree/b3d116457f76f748fb016c85cb176394dd25b90a) | PR head | `b3d116457f` | 34 | כן |
| Mor | [refs/agentpull/2](https://github.com/beautiti/Mor/tree/7e20d12c569dae98521172ee40935bef20f7ba07) | PR head | `7e20d12c56` | 45 | כן |
| Mor | [refs/agentpull/3](https://github.com/beautiti/Mor/tree/3f028195ed20c559c74a5e991df6d4495a9f0acd) | PR head | `3f028195ed` | 57 | כן |
| Mor | [refs/agentpull/4](https://github.com/beautiti/Mor/tree/79d8b6470433fee0d620828e21569c8cdca97a05) | PR head | `79d8b64704` | 76 | כן |
| Mor | [refs/agentpull/5](https://github.com/beautiti/Mor/tree/0e3de3e26505f4a6844a3bf4e74291b3e1c3b77c) | PR head | `0e3de3e265` | 123 | כן |
| Mor | [refs/agentpull/6](https://github.com/beautiti/Mor/tree/f60ba1530ffe564cc9df37e67f035334ec0289c4) | PR head | `f60ba1530f` | 134 | כן |
| Mor | [refs/agentpull/7](https://github.com/beautiti/Mor/tree/739b57f1413cefb545020df59743cbb7352fbfe9) | PR head | `739b57f141` | 112 | כן |
| Mor | [refs/agentpull/8](https://github.com/beautiti/Mor/tree/6349ee75755074ffa3b75e0df6131faa82e0d196) | PR head | `6349ee7575` | 146 | כן |
| Mor | [refs/agentpull/9](https://github.com/beautiti/Mor/tree/869b80612cb23247901e82d7fe2771e4f7ad9715) | PR head | `869b80612c` | 201 | כן |
| Mor | [refs/agentsha/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb](https://github.com/beautiti/Mor/tree/030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb) | קומיט של ענף שנמחק | `030e52a0c8` | 113 | כן |
| Mor | [refs/agentsha/5062ea879c95a3f9cd221e9c692efe7e5616c6f9](https://github.com/beautiti/Mor/tree/5062ea879c95a3f9cd221e9c692efe7e5616c6f9) | קומיט של ענף שנמחק | `5062ea879c` | 46 | כן |
| Mor | [refs/agentsha/84a71e6477ba73b7959cf918297e096c07ef05a4](https://github.com/beautiti/Mor/tree/84a71e6477ba73b7959cf918297e096c07ef05a4) | קומיט של ענף שנמחק | `84a71e6477` | 101 | כן |
| Mor | [refs/agentsha/9f15cbfe564c2c6cb463ac8d2cdc712d510b11b4](https://github.com/beautiti/Mor/tree/9f15cbfe564c2c6cb463ac8d2cdc712d510b11b4) | קומיט של ענף שנמחק | `9f15cbfe56` | 99 | כן |
| Mor | [refs/agentsha/ad25f6bbbc3185d68c975b53cd47aee3954e0363](https://github.com/beautiti/Mor/tree/ad25f6bbbc3185d68c975b53cd47aee3954e0363) | קומיט של ענף שנמחק | `ad25f6bbbc` | 103 | כן |
| Mor | [refs/agentsha/bb9273bc2da12ab256ce3ea01dfa90f4012faa6d](https://github.com/beautiti/Mor/tree/bb9273bc2da12ab256ce3ea01dfa90f4012faa6d) | קומיט של ענף שנמחק | `bb9273bc2d` | 101 | כן |
| Mor | [refs/agentsha/c463e7532129369b25948000058a01405d2a925d](https://github.com/beautiti/Mor/tree/c463e7532129369b25948000058a01405d2a925d) | קומיט של ענף שנמחק | `c463e75321` | 77 | כן |
| Mor | [refs/agentsha/efff515c2ba0142ea20ae5f5698d87ab294329bc](https://github.com/beautiti/Mor/tree/efff515c2ba0142ea20ae5f5698d87ab294329bc) | קומיט של ענף שנמחק | `efff515c2b` | 114 | כן |
| Mor | [refs/heads/Kim](https://github.com/beautiti/Mor/tree/4ce363b21aa1ae2827cf6cfb3b2a440e2d7ede60) | כן | `4ce363b21a` | 544 | כן |
| Mor | [refs/heads/claude/fervent-knuth-gd0wpk](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת, שמור מקומית) | `e1c38e0b6e` | 98 | כן |
| Mor | [refs/heads/claude/github-system-documentation-28133z](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת, שמור מקומית) | `e1c38e0b6e` | 98 | כן |
| Mor | [refs/remotes/origin/Kim](https://github.com/beautiti/Mor/tree/4ce363b21aa1ae2827cf6cfb3b2a440e2d7ede60) | כן | `4ce363b21a` | 544 | כן |
| Mor | [refs/remotes/origin/Kim2](https://github.com/beautiti/Mor/tree/026b65c5e9dc5065f38406099ab988cb288f9443) | כן | `026b65c5e9` | 541 | כן |
| Mor | [refs/remotes/origin/Kim3](https://github.com/beautiti/Mor/tree/0430c35c660e49ea9bf3d76038ee5df0362f9bcd) | כן | `0430c35c66` | 7 | כן |
| Mor | [refs/remotes/origin/claude/R1-blind](https://github.com/beautiti/Mor/tree/6b73ad0cd981346ad4bfd6b0da65da803915ee28) | כן | `6b73ad0cd9` | 8 | כן |
| Mor | [refs/remotes/origin/claude/admiring-babbage-6frgmj](https://github.com/beautiti/Mor/tree/a72c552f0b6443bbb1d7416e7ae12832c9c2bf0a) | לא (נמחק מהשרת, שמור מקומית) | `a72c552f0b` | 101 | כן |
| Mor | [refs/remotes/origin/claude/blissful-gauss-a9wsla](https://github.com/beautiti/Mor/tree/2dea13d63b5ecf5cf5637a1b2d1b1b9cde2abebc) | לא (נמחק מהשרת, שמור מקומית) | `2dea13d63b` | 111 | כן |
| Mor | [refs/remotes/origin/claude/branch2-scientific-protocol-6m3gms](https://github.com/beautiti/Mor/tree/f1fe114057dc84c957143791360c984af01ae860) | כן | `f1fe114057` | 121 | כן |
| Mor | [refs/remotes/origin/claude/brave-brown-zobtpd](https://github.com/beautiti/Mor/tree/7e20d12c569dae98521172ee40935bef20f7ba07) | לא (נמחק מהשרת, שמור מקומית) | `7e20d12c56` | 45 | כן |
| Mor | [refs/remotes/origin/claude/charming-lamport-c9gm0d](https://github.com/beautiti/Mor/tree/68da2a6c40b07d84f2a22a9d7a806be93ab9c842) | כן | `68da2a6c40` | 156 | כן |
| Mor | [refs/remotes/origin/claude/dazzling-edison-5c0ijv](https://github.com/beautiti/Mor/tree/91bdf660bd955fa7ac3d9c77c2a1ea7c81df2f31) | כן | `91bdf660bd` | 127 | כן |
| Mor | [refs/remotes/origin/claude/determined-hamilton-qg6l05](https://github.com/beautiti/Mor/tree/5536150e2b0c9e910497106e5c52d2306f44ba3a) | כן | `5536150e2b` | 115 | כן |
| Mor | [refs/remotes/origin/claude/epic-gauss-vc5clg](https://github.com/beautiti/Mor/tree/82ea132cb3fbb8d7c49bd8175998c34b54eaf3d2) | כן | `82ea132cb3` | 101 | כן |
| Mor | [refs/remotes/origin/claude/fervent-knuth-gd0wpk](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת, שמור מקומית) | `e1c38e0b6e` | 98 | כן |
| Mor | [refs/remotes/origin/claude/festive-brown-05zgwx](https://github.com/beautiti/Mor/tree/68bc139f03b271bfdeb32ecd79fac1ff4432b656) | כן | `68bc139f03` | 155 | כן |
| Mor | [refs/remotes/origin/claude/focused-ramanujan-rznyro](https://github.com/beautiti/Mor/tree/79d8b6470433fee0d620828e21569c8cdca97a05) | לא (נמחק מהשרת, שמור מקומית) | `79d8b64704` | 76 | כן |
| Mor | [refs/remotes/origin/claude/github-documentation-system-pm8w4q](https://github.com/beautiti/Mor/tree/052a67816b5ecd6463ecd65fdabbc09bca0e71e5) | כן | `052a67816b` | 149 | כן |
| Mor | [refs/remotes/origin/claude/github-system-documentation-28133z](https://github.com/beautiti/Mor/tree/e1c38e0b6ec72900d491e107591d17620fdfe486) | לא (נמחק מהשרת, שמור מקומית) | `e1c38e0b6e` | 98 | כן |
| Mor | [refs/remotes/origin/claude/hopeful-darwin-6rj5pd](https://github.com/beautiti/Mor/tree/b3d116457f76f748fb016c85cb176394dd25b90a) | לא (נמחק מהשרת, שמור מקומית) | `b3d116457f` | 34 | כן |
| Mor | [refs/remotes/origin/claude/mathematical-spaces-dynamics-22ca8g](https://github.com/beautiti/Mor/tree/722f46549338d73e1a36697093772ab3ef4aa99d) | כן | `722f465493` | 108 | כן |
| Mor | [refs/remotes/origin/claude/merge-combinatorial-topological-identities-9u7csw](https://github.com/beautiti/Mor/tree/5cef6ca354695e1d58e0174af38c636dc35b082f) | כן | `5cef6ca354` | 103 | כן |
| Mor | [refs/remotes/origin/claude/modest-cray-17n6ig](https://github.com/beautiti/Mor/tree/b31a4ba1134a735ee7a1d591bf62a69b21cd5657) | כן | `b31a4ba113` | 152 | כן |
| Mor | [refs/remotes/origin/claude/nice-pasteur-w3a30u](https://github.com/beautiti/Mor/tree/3f028195ed20c559c74a5e991df6d4495a9f0acd) | לא (נמחק מהשרת, שמור מקומית) | `3f028195ed` | 57 | כן |
| Mor | [refs/remotes/origin/claude/s1-s11-full-recovery-verification-kfc7lq](https://github.com/beautiti/Mor/tree/d0cba629f7286655557ee40c88cbf367861b674b) | כן | `d0cba629f7` | 526 | כן |
| Mor | [refs/remotes/origin/claude/serene-meitner-ufbwlj](https://github.com/beautiti/Mor/tree/bf868e2ee301f8f4e7765b7da29c3d9fc42220f7) | כן | `bf868e2ee3` | 136 | כן |
| Mor | [refs/remotes/origin/claude/simplex-merge-identity-iilny6](https://github.com/beautiti/Mor/tree/6349ee75755074ffa3b75e0df6131faa82e0d196) | כן | `6349ee7575` | 146 | כן |
| Mor | [refs/remotes/origin/claude/stoic-cannon-9xo0uh](https://github.com/beautiti/Mor/tree/8e5266156f95864cec32852592965e81989ea892) | כן | `8e5266156f` | 129 | כן |
| Mor | [refs/remotes/origin/claude/upbeat-archimedes-lhx59l](https://github.com/beautiti/Mor/tree/114be06712f27ed851c90ff4598512b50519e206) | כן | `114be06712` | 198 | כן |
| Mor | [refs/remotes/origin/claude/upbeat-brown-osjnq5](https://github.com/beautiti/Mor/tree/659fcd9b2cce2c5c3061dc845e371c6c9773d3ee) | לא (נמחק מהשרת, שמור מקומית) | `659fcd9b2c` | 102 | כן |
| Mor | [refs/remotes/origin/claude/upbeat-davinci-lmgylr](https://github.com/beautiti/Mor/tree/91330cc7b9e77e5505211b34934caf03ca09447f) | כן | `91330cc7b9` | 100 | כן |
| Mor | [refs/remotes/origin/claude/youthful-lamport-vkt3vv](https://github.com/beautiti/Mor/tree/2336c7ebe4f6c05b30120d77eb28e1453115361d) | כן | `2336c7ebe4` | 102 | כן |
| Mor | [refs/remotes/origin/kill1](https://github.com/beautiti/Mor/tree/27199f9e687fade2296aeb8b89798e6152652357) | כן | `27199f9e68` | 190 | כן |
| Mor | [refs/remotes/origin/limor](https://github.com/beautiti/Mor/tree/e3a839556bd857ef87003ca8ca823add78543eed) | כן | `e3a839556b` | 102 | כן |
| Mor | [refs/remotes/origin/pr1](https://github.com/beautiti/Mor/tree/b3d116457f76f748fb016c85cb176394dd25b90a) | לא (נמחק מהשרת, שמור מקומית) | `b3d116457f` | 34 | כן |
| Mor | [refs/remotes/origin/pr2](https://github.com/beautiti/Mor/tree/7e20d12c569dae98521172ee40935bef20f7ba07) | לא (נמחק מהשרת, שמור מקומית) | `7e20d12c56` | 45 | כן |
| Mor | [refs/remotes/origin/pr3](https://github.com/beautiti/Mor/tree/3f028195ed20c559c74a5e991df6d4495a9f0acd) | לא (נמחק מהשרת, שמור מקומית) | `3f028195ed` | 57 | כן |
| Mor | [refs/remotes/origin/pr4](https://github.com/beautiti/Mor/tree/79d8b6470433fee0d620828e21569c8cdca97a05) | לא (נמחק מהשרת, שמור מקומית) | `79d8b64704` | 76 | כן |
| Mor | [refs/remotes/origin/pr5](https://github.com/beautiti/Mor/tree/0e3de3e26505f4a6844a3bf4e74291b3e1c3b77c) | לא (נמחק מהשרת, שמור מקומית) | `0e3de3e265` | 123 | כן |
| Mor | [refs/remotes/origin/simplx](https://github.com/beautiti/Mor/tree/844ecf79d8b59ba2529e43e5c66c82fb61825e33) | כן | `844ecf79d8` | 124 | כן |
| Mor | [refs/remotes/origin/titi](https://github.com/beautiti/Mor/tree/744144ca5fcd0284e7fd8223cb29d5b5932fb63b) | כן | `744144ca5f` | 523 | כן |
| Mor | [refs/remotes/origin/titi2](https://github.com/beautiti/Mor/tree/869b80612cb23247901e82d7fe2771e4f7ad9715) | כן | `869b80612c` | 201 | כן |
| Mor | [refs/remotes/origin/titi3](https://github.com/beautiti/Mor/tree/a88efff56746487f6b884d4498f04fe832eb379b) | כן | `a88efff567` | 524 | כן |
| Mor99 | [refs/heads/claude/fervent-bell-fnpcy4](https://github.com/beautiti/Mor99/tree/5b384f1e6fe3678eb7ddd4c44c493bb36d86528f) | כן | `5b384f1e6f` | 47 | כן |
| Mor99 | [refs/remotes/origin/Titi](https://github.com/beautiti/Mor99/tree/2ea6c255fde298878c65a44b01c5415b43f32297) | כן | `2ea6c255fd` | 67 | כן |
| Mor99 | [refs/remotes/origin/claude/fervent-bell-fnpcy4](https://github.com/beautiti/Mor99/tree/4b6ac4e48c42b3c16483a165022f2ec36e0d7b47) | כן | `4b6ac4e48c` | 48 | כן |
| Mor99 | [refs/remotes/origin/claude/three-agents-system-analysis-23x08h](https://github.com/beautiti/Mor99/tree/3da600bee6a2f288f7bd9a184360f1b826652391) | כן | `3da600bee6` | 53 | כן |
| Mor99 | [refs/remotes/origin/claude/vigilant-einstein-4kjf2y](https://github.com/beautiti/Mor99/tree/105796467990a54b6f92a28892036c4b4672161d) | כן | `1057964679` | 53 | כן |
| Mor99 | [refs/remotes/origin/copies](https://github.com/beautiti/Mor99/tree/43d98594e25b22e1c88ae8804121ea080c871ef5) | כן | `43d98594e2` | 150 | כן |
| Mor99 | [refs/remotes/origin/pm8w4q](https://github.com/beautiti/Mor99/tree/4b6ac4e48c42b3c16483a165022f2ec36e0d7b47) | כן | `4b6ac4e48c` | 48 | כן |
| Mor99 | [refs/remotes/origin/titi2](https://github.com/beautiti/Mor99/tree/4470898c922343c26d5dcbdef4176494c894bf4a) | כן | `4470898c92` | 126 | כן |

**ענפים שלא נפתחו:**
- **בשני המאגרים:** אין ענף או ref שלא נפתח.
- **גבולות שלא יכולתי לבדוק:**
  1. **אירועי GitHub:** ה-API מחזיר רק את 90 הימים האחרונים, ועד 300 אירועים. לכן ענף שנמחק לפני כן, ושהקומיטים שלו לא נמצאים באף ref, לא ניתן לגילוי.
  2. **forks:** לא נבדקו, כי הם לא חלק מהמאגרים.
  3. **tags, notes ו-stash:** אין כאלה.
  4. **אובייקטים מנותקים:** `git fsck --unreachable --no-reflogs` (בדיקה של Claude) מצא 0 בשני המאגרים.

## 2. שאילתות וביטויים שהורצו בפועל

**א. git ו-GitHub**
```
git ls-remote origin                       (all refs, both repos)
git fetch origin '+refs/pull/*/head:refs/agentpull/*'            (Mor)
gh api --paginate 'repos/beautiti/<Mor|Mor99>/events?per_page=100' --jq '.[] | select(.type=="PushEvent") | [.payload.ref,.payload.head,.payload.before]'
git cat-file -e <sha>                       (every push head/before)
git fetch origin +<sha>:refs/agentsha/<sha> (8 missing commits)
gh api 'repos/beautiti/<repo>/pulls?state=all'
gh api repos/beautiti/Mor/commits/<sha>     (the two Titi commits exist on the server)
git rev-list <new refs> --not <52 old refs> ; git rev-list --objects ...
git -c core.quotePath=false for-each-ref --format='%(objectname) %(refname)'   (all refs/)
git -c core.quotePath=false log --all --raw --no-abbrev --no-renames -m --format='C %H %ad' --date=short
git -c core.quotePath=false rev-list --all --objects ; git log --all -m --find-object=<blob>
git -c core.quotePath=false ls-tree -r <tip>  (every ref)
git cat-file --batch                         (every blob)
pdftotext -q - -                             (every .pdf, text only)
```
**ב. ביטויים.** כולם רצים עם `re.I`. מועתקים מתוך `code/agent_scan.py` ו-`code/agent_classify.py`:
```
RX_MS    = re.compile(r'(?:clauses?\s*=|vars\s*=|UNSAT|\bSAT\b|cnf|solver|symbols\s*=|planted|reset\s*=\s*(?:q0|free))', re.I)
RX_FIBER = re.compile(r'(?:N_A|segment|Abc|z\s*=\s*K|C\s*<=|C\s*\\in|\bz_?mod)', re.I)
RX_BASE  = re.compile(r'(?:k.?kernel|base\s*\d|digits|Thue|Morse|Cobham|Zeckendorf)', re.I)
RX_AG = re.compile(
    r'(?:\bmealy\b|\bmoore\b|\bDFA\b|\bNFA\b|finite[\s_-]*state|state[\s_-]*machine|automat(?:on|a)\b|\bq0\b'
    r'|myhill|nerode|reset[\s_-]*conflict|free[\s_-]*start|no\s+machine\s+with|minimal\s+(?:machine|automaton)'
    r'|\bnum_?states\b|\bn_?states\b|\bk_?states\b|\bstates\s*=\s*\d|\b\d+\s+states\b'
    r'|clique\s+lower\s+bound|lower\s+bound\s+on\s+k|incompatible\s+pairs|contradictory|admissible\s+k|\bk\s*>=\s*\d+'
    r'|\bpysat\b|\bpycosat\b|cadical|kissat|glucose|minisat|lingeling|picosat|cryptominisat|maplechrono|\bz3\b'
    r'|drat[-_]?trim|\bdrat\b|dimacs|p\s+cnf|bootstrap_with|add_clause|append_formula|\bIDPool\b|\bCardEnc\b|get_model'
    r'|\bs\s+(?:UN)?SATISFIABLE\b|\bUNSATISFIABLE\b|lemmas\s+checked|\bRUP\b'
    r'|"k"\s*:\s*\d+|"result"\s*:\s*"(?:UN)?SAT|"status"\s*:\s*"(?:UN)?SAT|\bK\s*=?\s*\d+\s*(?:->|:|=>)\s*(?:UN)?SAT\b'
    r'|witness\s+simulation|transition\s+(?:table|function)'
    r'|מצבי\s*מכונה|מכונת\s+(?:מילי|mealy)|אוטומט|מספר\s+(?:ה)?מצבים)', re.I)
RX_RUN2 = re.compile(
    r'^[^\n]*?(?:(?<![A-Za-z_])k\s*[=:]\s*\d+|(?<![A-Za-z_])k\d+(?![\d.])|"k"\s*:\s*\d+|\bstates\s*=\s*\d+)'
    r'[^\n]{0,300}?(?:\b(?:UN)?SAT(?:ISFIABLE)?\b|\bINDET|\bTIMEOUT\b|\bUNKNOWN\b)', re.I | re.M)
RX_SOLVER_STATUS = re.compile(r'^s\s+(?:UN)?SATISFIABLE\s*$|^s\s+UNKNOWN\s*$', re.I | re.M)
RX_DRAT_VERIFIED = re.compile(r'(?:s\s+VERIFIED|VERIFIED:\s*top-level|lemmas\s+checked)', re.I)
RX_CLIQUE = re.compile(r'(?:clique\s+lower\s+bound\s+on\s+k|lower\s+bound\s+on\s+k|incompatible\s+pairs|contradictory\s*\d|contexts\s+\d+.*contradictory'
                       r'|admissible\s+k)', re.I)
RX_DIMACS = re.compile(rb'^p\s+cnf\s+\d+\s+\d+', re.M | re.I)
SHA256_ANY = re.compile(rb'(?<![0-9a-f])([0-9a-f]{64})(?![0-9a-f])', re.I)
SIG_HEX = re.compile(rb'^\s*([0-9a-f]{128})\s*', re.I)
PY_SOLVER = re.compile(r'^\s*(?:from|import)\s+(pysat|pycosat|z3|ortools|pulp|pyeda|dd)\b', re.M)
SUBPROC_SOLVER = re.compile(r'(?:cadical|kissat|minisat|glucose|picosat|cryptominisat|lingeling|drat-trim|z3)\b', re.I)
REPORT_NAME = re.compile(r'(report|summary|synthesis|readme|overview|journal|handoff|changelog|verdict|findings|conclusion'
                         r'|digest|recap|answers|decisions|_registry|registry_|categories|inventory)', re.I)
META = re.compile(r'(inventor|sources_inventory|registry|catalog|_categories|categories\.|tokens/|ALL_TOKENS|COMMITS|auto_quotes|strong_defs'
                  r'|statements\.tsv|hits_all|ACCOUNTING|FULL_LIST|marker_lines|(?:^|/)units\.tsv|_items\.tsv|conversation|_messages|tool_calls'
                  r'|tool_results|scope_index|scan_|_scan|duplicates_|dedup|file_?list|listing|links\.json|vocab|/raw/|corpus_index)', re.I)
SCANNER = re.compile(r'(subprocess[^\n]{0,80}\bgit\b|\bgit\s+(?:log|ls-tree|cat-file|grep|rev-list|show)|os\.walk|glob\.glob|re\.compile\([^)]*(?:UNSAT|clauses|cnf))', re.I)
MCTX = re.compile(r'(mealy|moore|\bdfa\b|\bnfa\b|automat|\bq0\b|reset|free.?start|no machine|\d+\s+states|states\s*=|n_?states|k_?states'
                  r'|myhill|nerode|clique|contradictory|lower bound on k|admissible k|machine|מכונ|אוטומט|מצבים|planted)', re.I)
SOLVER_BIN = re.compile(r'(cadical|kissat|minisat|glucose|picosat|cryptominisat|lingeling|drat.?trim|\bz3\b)', re.I)
WEEKDAY_SAT = re.compile(r'(?:Sun|Mon|Tue|Wed|Thu|Fri)[^\n]{0,40}\bSat\b|\bSat\b[^\n]{0,3}(?:→|->|\)|,\s*(?:Sun|Mon))', re.I)
```
- **`RX_MS`, `RX_FIBER`, `RX_BASE`:** שלושת הביטויים של המשתמשת, כלשונם. הם רצים על כל קובץ.
- **`RX_AG`, `RX_RUN2`, `RX_SOLVER_STATUS`, `RX_DRAT_VERIFIED`, `RX_CLIQUE`:** ההרחבה של הסוכן, לאובייקטים של מצבי מכונה בלבד. הם רצים רק אם בקובץ מופיעה אחת ממחרוזות ה-prefilter (`PREFILTER` בקוד).

**ג. כללי ההכללה** (`code/agent_classify.py`, `decide`), לפי הסדר:
1. **פלט פותר:** CNF (כותרת `p cnf`, ‏`.cnf`) נכלל כ-AO4, ו-DRAT נכלל כ-AO5.
2. **מוחרגים:**
   - סוגי מסמך: `.md`, `.html`, `.svg`, `.dot`, `.tex`, `.pdf`, `.docx`, `.pptx`, `.xlsx`.
   - נתיב שתואם ל-`META`, ושם שתואם ל-`REPORT_NAME`.
   - `.patch` ו-`.diff`.
3. **סקריפט:**
   - פותר (ייבוא pysat, z3, pycosat ו-ortools, או בינארי של פותר, או כתיבת `p cnf`), יחד עם הקשר של מצבי מכונה (`MCTX`, בתוכן או בנתיב), נכלל כ-AS1 או AS2.
   - קוד C של בודק RUP/DRAT נכלל כ-AS3.
   - מבנה של מצבים בלי פותר (clique, ‏contradictory, ‏myhill, ‏reset conflict ועוד) נכלל כ-AS4.
4. **פלט:**
   - שורת סטטוס של פותר, או אימות DRAT, נכללים כ-AO2.
   - שורת ריצה `K=n … SAT|UNSAT`, עם הקשר של מצבי מכונה, נכללת כ-AO1, בתנאי שה-SAT אינו שבת (`WEEKDAY_SAT`).
   - חסם clique או חסם עקביות נכללים כ-AO3.
5. **בדיקה ידנית:** כל תוכן שההחלטה עליו שונה מזו של Claude נקרא ביד, וההחלטה נרשמה ב-`code/review.tsv`. קבצים בלי שום פגיעה של ביטוי, שנמצאו בקריאה ידנית, רשומים ב-`code/extra.tsv`.

## 3. מה לא נקרא, ולמה

```
refs scanned: 69  (Mor 61, Mor99 8)
  archive_members: 7405
  archives: 1579
  blobs: 11312
  member_skipped:.lock: 5
  member_skipped:.npz: 2
  member_skipped:.pkl: 3
  member_skipped:.png: 2
  member_skipped:.pyc: 4
  skipped_binary:.bin: 12
  skipped_binary:.lock: 1
  skipped_binary:.npy: 2
  skipped_binary:.npz: 4
  skipped_binary:.pem: 1
  skipped_binary:.pkl: 1
  skipped_binary:.png: 12
  skipped_binary:.pyc: 9
candidate locations: 5240 (blobs 3299, archive members 1941)
distinct sha256 in checksum-like files: 3448; .sig sha512: 182; archive errors/notes: 2
```
- **בינאריים שלא נקראו:** `.png`, `.npy`, `.npz`, `.pkl`, `.pyc`, `.bin`, `.pem` ו-`.lock`. אלה תמונות, מערכים, קוד מהודר ומפתחות, ואין בהם סקריפט או פלט טקסט.
- **מסמכים:** קבצי `.pdf`, `.docx` ו-`.xlsx` כן נקראו, כטקסט (`pdftotext`, או ה-XML שבתוכם), כדי לראות אם יש בהם שורות ריצה. ההחלטה עליהם היא "החרגה כדוח". **פער:** טבלת ריצות שנמצאת רק בתוך PDF לא נכנסה לרשימה.
- **`.cnf` ו-`.drat`:** נקראו רק 200KB ראשונים של כל קובץ, להחלטה על הסוג. ה-sha256 חושב על כל הקובץ.
- **קובץ טקסט גדול מ-8MiB:** הביטויים רצו רק על 8MiB הראשונים.
- **`Kiki/` ו-`Kiki2/`:** הוחרגו מהחיפוש, כי הם תוצרי הסוכנים.
- **submodules:** לא נמצאו (מצב 160000).
- **ארכיונים:** כל ה-`.zip`, `.tar`, `.tar.gz`, `.tgz`, `.gz`, `.bz2` ו-`.xz` נפתחו, כולל קינון עד עומק 6.
- **שני ארכיונים קטועים:** פוענחו חלקית ב-`zlib.decompressobj`. אצל Claude הם נרשמו כשגיאה בלבד.
  - הכותרת שלהם כן נקראה, ולכן ה-CNF וה-DRAT שבתוכם נכנסו לרשימה המשלימה, עם הערה שהם קטועים.
  - [Mor:unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor/blob/1a3a0339c60900980359a42f071e619bbdcd4aa1/unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz): TRUNCATED(EOFError): 5692291 bytes recovered
  - [Mor:unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor/blob/547b082c82ea49fc90a6edfe49ce89a9a1b9c4d1/unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz): TRUNCATED(EOFError): 8804187 bytes recovered

## 4. קבצים שמוזכרים ולא נמצאו בשום מקום

**מה נבדק:** כל שם קובץ שמופיע בתוך סקריפט או פלט שהסוכן הוסיף.
**איפה חיפשתי:**
- בשמות של כל האובייקטים בכל ההיסטוריה של שני המאגרים (`rev-list --all --objects`, כולל ה-refs שהוספתי).
- בשמות של כל 7,405 הקבצים שבתוך ארכיונים (`out/ag_archive_members.tsv`).

**איפה לא חיפשתי, ולמה:**
- **פריטים שנמצאים רק בתוך ארכיון:** לא נקראו לבדיקה הזו, כי השמות שהם מזכירים הם יחסיים לארכיון.
- **מחוץ ל-GitHub:** למשל `/tmp`. אין אליו גישה, כי הוא היה בסביבת ריצה שנמחקה.

| שם חסר | מוזכר ב | נימוק |
|---|---|---|
| `clique.json` | Mor:robot/automata/code/a4_verify.py | שם של ארגומנט גנרי של `a4_verify.py`. הקבצים בפועל הם `clique_v0_411.json` ודומיו |
| `formula.cnf` | Mor:archive/mor/Kim2/corpus/recovered/Mor99/_history/e5528ad65158_c8_rupcheck.c ; Mor:archive/mor/Kim2/corpus/recovered/Mor99/origin__Titi/angel/Tomi1/computati | שם בהודעת usage של בודק ה-RUP, לא קובץ |
| `k13_v0_free_canon.cnf` | Mor:robot/automata/out/a2_k13_proof.txt | נכתב ל-`/tmp/.../scratchpad/auto/proof/` לפי `a2_k13_proof.txt`. תעודת UNSAT ל-K=13 עם התחלה חופשית, שלא נשמרה במאגר |
| `k13_v0_free_canon.drat` | Mor:robot/automata/out/a2_k13_proof.txt | כנ"ל |
| `k13_v2_free_canon.cnf` | Mor:robot/automata/out/a2_k13_proof.txt | כנ"ל |
| `k13_v2_free_canon.drat` | Mor:robot/automata/out/a2_k13_proof.txt | כנ"ל |
| `proof.drat` | Mor:archive/mor/Kim2/corpus/recovered/Mor99/_history/e5528ad65158_c8_rupcheck.c ; Mor:archive/mor/Kim2/corpus/recovered/Mor99/origin__Titi/angel/Tomi1/computati | שם בהודעת usage של בודק ה-RUP, לא קובץ |
| `titi2_records.csv` | Mor:robot/automata/code/a2_mealy.py ; Mor:robot/automata/code/a4_clique.py ; Mor:robot/automata/code/a5_open.py ; Mor:robot/automata/code/a6_verify_cal.py | שם של ארגומנט. הקובץ קיים במאגר בשם `records.csv` (titi2). השם עצמו לא נמצא |
| `unified_06_records_full.csv` | Mor:robot/automata/code/a2_mealy.py | שם של ארגומנט. הקובץ קיים בשם `06_records_full.csv` |

## 5. מה החרגתי בבדיקה ידנית, ולמה

הפריטים האלה עברו את הכללים האוטומטיים, ובקריאה ידנית התברר שאינם חישוב של מצבי מכונה.

| תוכן (sha256) | קובץ | נימוק |
|---|---|---|
| `ec92f71af7f3` | [Mor:branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip) → `angel33/limit/computations/06_regimes_clocks.out` | 06_regimes_clocks.out: K=N there is the 7-subset parameter (fiber/regime), not machine states; Claude also excluded it |
| `97ac48ae9ef9` | [Mor:LEDGER_units_by_law.tsv](https://github.com/beautiti/Mor/blob/2bd2733f8b38bb6351469a7cdf1e774efe82bd39/LEDGER_units_by_law.tsv) | LEDGER_units_by_law.tsv: ledger of units, a summary |
| `fd5c78807b0a` | [Mor:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent_transcripts/agent3_transcript.jsonl](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent_transcripts/agent3_transcript.jsonl) | agent transcript .jsonl (conversation record) |
| `b0e338174acd` | [Mor:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent_transcripts/agent1_transcript.jsonl](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent_transcripts/agent1_transcript.jsonl) | agent transcript .jsonl (conversation record) |
| `8513ec9d1376` | [Mor:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent_transcripts/agent2_transcript.jsonl](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent_transcripts/agent2_transcript.jsonl) | agent transcript .jsonl (conversation record) |
| `ea9355ec3267` | [Mor:kim2_code/sat_states_ledger.out](https://github.com/beautiti/Mor/blob/06cf62d055a81cf6081fbb1bae8957ef9bed00de/kim2_code/sat_states_ledger.out) | sat_states_ledger.out: ledger summarising other runs |
| `0111a3f1a166` | [Mor:reports/formula_truth_14/formula_truth_14.zip](https://github.com/beautiti/Mor/blob/68da2a6c40b07d84f2a22a9d7a806be93ab9c842/reports/formula_truth_14/formula_truth_14.zip) → `formula_truth_14/inputs/truth_v2_all.zip!/truth_v2/token_occurrence_index.tsv` | token occurrence index |
| `26c2bf673f45` | [Mor:branch_docs/Mor99/Titi/angel/Tomi1/computations/c8_rupcheck](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/angel/Tomi1/computations/c8_rupcheck) | c8_rupcheck: compiled ELF binary, not a script; its source c8_rupcheck.c is listed |
| `e2eb0940f7f9` | [Mor:archive/mor/Kim2/corpus/recovered/Mor99/_history/853a404cfade_c8_rupcheck](https://github.com/beautiti/Mor/blob/c8bf8af6736482710c3d9a9a56170be83b34af67/archive/mor/Kim2/corpus/recovered/Mor99/_history/853a404cfade_c8_rupcheck) | c8_rupcheck: compiled ELF binary, not a script; its source c8_rupcheck.c is listed |
| `43db377eb90a` | [Mor:Beni1/by_population/UNSCOPED.tsv](https://github.com/beautiti/Mor/blob/114be06712f27ed851c90ff4598512b50519e206/Beni1/by_population/UNSCOPED.tsv) | Beni1 UNSCOPED.tsv: quote table |
| `c986ef2c68da` | [Mor:mapping/duplicates/labels_meanings.tsv](https://github.com/beautiti/Mor/blob/27199f9e687fade2296aeb8b89798e6152652357/mapping/duplicates/labels_meanings.tsv) | labels_meanings.tsv: label table |
| `8d62bbe98fbb` | [Mor:system_aspect_map/spec/aspects_v1.csv](https://github.com/beautiti/Mor/blob/5cb70f23af62014249bcd18d2666917e350de1c8/system_aspect_map/spec/aspects_v1.csv) | aspect spec table |
| `29feda67dc0a` | [Mor:system_aspect_map/spec/aspects_v2.csv](https://github.com/beautiti/Mor/blob/399341e8169ce65f7fa41d0883a1a52d2e452249/system_aspect_map/spec/aspects_v2.csv) | aspect spec table |
| `50180d366b95` | [Mor:system_aspect_map/spec/aspects_v4.csv](https://github.com/beautiti/Mor/blob/892bde3e3edafa8f16631e6af4bc174bf943ee54/system_aspect_map/spec/aspects_v4.csv) | aspect spec table |
| `6f7da9eb4abc` | [Mor:system_aspect_map/spec/aspects_v5.csv](https://github.com/beautiti/Mor/blob/b80095af26246094f0ddbe09a1b58cd596835240/system_aspect_map/spec/aspects_v5.csv) | aspect spec table |
| `df11a98d9b58` | [Mor:system_aspect_map/spec/aspects_v6.csv](https://github.com/beautiti/Mor/blob/31ddfd9c7b30397c10b14cc6a1317c7b3b734edd/system_aspect_map/spec/aspects_v6.csv) | aspect spec table |
| `ce02f2ef0d3c` | [Mor:michel/42_639517b/short1/short1_bundle.zip](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/42_639517b/short1/short1_bundle.zip) → `short1/out/02_adjacent_hits.tsv` | michel short1 scan output (hits of other files) |
| `445df82449e0` | [Mor:michel/42_639517b/short1/out/truth.json](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/42_639517b/short1/out/truth.json) | michel short1 truth.json: scan summary |
| `c11594384848` | [Mor:MOR_complete_export_all_scripts_and_outputs.zip](https://github.com/beautiti/Mor/blob/79d8b6470433fee0d620828e21569c8cdca97a05/MOR_complete_export_all_scripts_and_outputs.zip) → `complete_export/B_repository_files_final_state/investigation7/t_cost.py` | t_cost.py: cost estimate, "Nothing here computes a result" |
| `7909033162ac` | [Mor:kim2_code/coverage_audit.py](https://github.com/beautiti/Mor/blob/488fa35dd1db2983dae869d77b365429a8b2e60f/kim2_code/coverage_audit.py) | coverage_audit.py: audit of repo files |
| `7cda0526c99e` | [Mor:step1749_rebuild/out_C3_phi_coupling.txt](https://github.com/beautiti/Mor/blob/69c2fdda67e7bf2a78f1d715c2868ce9735e3491/step1749_rebuild/out_C3_phi_coupling.txt) | C3: is C a function of the phase (contradictory contexts); no state count K |
| `38e67909bb19` | [Mor:step1749_rebuild/out_C4_full_state.txt](https://github.com/beautiti/Mor/blob/e290634b94f9802dd0f8f3a32d07a796089d6794/step1749_rebuild/out_C4_full_state.txt) | C4: row uniqueness of (x,C)->(m,j); no machine states |
| `67125f8c735a` | [Mor:step1749_rebuild/out_C5_operators.txt](https://github.com/beautiti/Mor/blob/86ea436c469a5d3bbee1ec3076a737dd95007b37/step1749_rebuild/out_C5_operators.txt) | C5: operator hypotheses; no machine states |
| `73bc258574e5` | [Mor:id_component/out_F3.txt](https://github.com/beautiti/Mor/blob/018f8b544fc514d802e37e2a25ea1462edef3a8c/id_component/out_F3.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `300304da6c49` | [Mor:id_component/out_F4.txt](https://github.com/beautiti/Mor/blob/468c62b2336a6db1242a1aee21da3a18c2feff93/id_component/out_F4.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `03c302f6cacf` | [Mor:id_component/out_F5.txt](https://github.com/beautiti/Mor/blob/0bfbaf2d92364f4e97a45d5b6e418b01d2b49c5f/id_component/out_F5.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `76bb39bd377e` | [Mor:id_component/out_F6.txt](https://github.com/beautiti/Mor/blob/c7780fd0d82d814d4d764bb08b6c079136502761/id_component/out_F6.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `247cfbdfe62f` | [Mor:id_component/out_S2a.txt](https://github.com/beautiti/Mor/blob/cb0b9c288d0492486b368a85e0f91209cc6d2f38/id_component/out_S2a.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `dc79ea2e36bf` | [Mor:id_component/out_T1.txt](https://github.com/beautiti/Mor/blob/b5959bd32b22c991ec92c9ed6a50c1c23055361b/id_component/out_T1.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `4e867cc6524f` | [Mor:id_component/out_T2.txt](https://github.com/beautiti/Mor/blob/b5959bd32b22c991ec92c9ed6a50c1c23055361b/id_component/out_T2.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `af6c5274d8a4` | [Mor:id_component/out_T3.txt](https://github.com/beautiti/Mor/blob/b5959bd32b22c991ec92c9ed6a50c1c23055361b/id_component/out_T3.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `0c5afbef8fe5` | [Mor:id_component/out_T4.txt](https://github.com/beautiti/Mor/blob/b5959bd32b22c991ec92c9ed6a50c1c23055361b/id_component/out_T4.txt) | id_component: is the target a function of (id mod q, time) key; no machine-state count K |
| `d58b674b6836` | [Mor:unified_units/T4_rerun/checker/rupcheck](https://github.com/beautiti/Mor/blob/6ff98ac9ee0c1ad4c031d7107e9ccb93acfd8405/unified_units/T4_rerun/checker/rupcheck) | compiled ELF binary of the RUP checker (not a script); its source rupcheck.c is listed |

**הבחנה בין משמעויות K:**
- **`investigation7/outputs/S11_subset150/2_automata__C*_base*_s*.json`** (62 תכנים, בתוך `MOR_complete_export_all_scripts_and_outputs.zip`): אוטומטים שקוראים את t בבסיס b (base2…base10, basezeck). כאן K = בסיס אוטומט, ולא מצבי מכונה, ולכן הם לא נכללו.
- **`06_regimes_clocks.out`:** שם K=N הוא פרמטר המשטר (תת-קבוצה של 7), ולא מצבי מכונה.
- **`kim2_code/regularity_test.*` ו-`yes_no_verify.*`:** מעורבים. שאלה 1 בהם היא על מספר סופי של מצבי סיכום, כלומר מצבי מכונה. שאלה 2 היא על אוטומט בבסיס k, כלומר K = בסיס. הם נכללו ברשימה, עם סימון "mixed".

## 6. פריטים של Claude שהסוכן מסכים איתם, אף שהכללים שלו לא תפסו אותם

- **`07_reset_conflict.out` ו-`05b_mealy_ext_S*.out` (9 תכנים):** הביטוי של הסוכן לא כלל את "input prefix" ו-"output alphabet", ש-Claude הוסיף.
  - `07_reset_conflict.out` הוא חישוב אמיתי, ו-Claude צדק.
  - **`05b_mealy_ext_S7..S10.out` מוטלים בספק:** בכל אחד מהם יש רק שורת כותרת ו-"INTERRUPTED: … הפלט חלקי ואינו תוצאה סופית". אלה ריצות שנקטעו, בלי תוצאה. הם לא שגויים, אבל אין בהם חישוב שהושלם.
- **`07_reset_conflict.py`, ‏`mealy_test.out` ו-`run13.sh`:** אושרו בבדיקה ידנית (`code/review.tsv`).

## 7. מה לדעת הסוכן Claude כלל בטעות (36 תכנים)

| # | קובץ אצל Claude | הקטגוריה אצל Claude | למה זו טעות |
|---|---|---|---|
| 1 | [Mor:branch_docs/Mor99/Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (inventor) |
| 2 | [Mor:unified_units/T4_rerun/t1b_B.py](https://github.com/beautiti/Mor/blob/dd49ded65d804cb5fdb452850a9f372f4e1a0036/unified_units/T4_rerun/t1b_B.py) | S6 SAT/solver computation on states (other encoding) | כנ"ל: מודל ה-LP של T1b על המרחב החסום. אין בו מצבי מכונה |
| 3 | [Mor:Beni1/bundle/Beni1_bundle.tar.gz](https://github.com/beautiti/Mor/blob/114be06712f27ed851c90ff4598512b50519e206/Beni1/bundle/Beni1_bundle.tar.gz) → `Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv` | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (duplicates_) |
| 4 | [Mor:Beni1/bundle/Beni1_bundle.tar.gz](https://github.com/beautiti/Mor/blob/114be06712f27ed851c90ff4598512b50519e206/Beni1/bundle/Beni1_bundle.tar.gz) → `Beni1/inputs/duplicates_27199f9/raw/strong_defs.tsv.gz!/strong_defs.tsv` | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (duplicates_) |
| 5 | [Mor:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/scope_index/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/scope_index/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (scope_index) |
| 6 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/382b7438871287fd1e5adef3aae025037419fe9e/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 7 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/a1b848062791627d7670c399a3a5a873c919dbd2/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 8 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/4bb4e8b1d7df1619947bc15c6c1b51f8df346301/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 9 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/21e1814584fa3406a99ac82af92c39ea09d104bb/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 10 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/673659e2473fcbb14f7e281e6961a98e49a62a21/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 11 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/cc74e449ad073997f196c6d6f0c781a3a64d5ef4/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 12 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/bbb76ef8e918681cd79b96921a69fb4eca964f82/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 13 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/eecdac1fa82e281be8569dfb3c1e71763dfaf21e/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 14 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/56f4436118dd3f30b34c18348581d5c0333d9306/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 15 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/16c85031166b53a4e3948a7cbabb8f095a75c0ad/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 16 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/70fdf09e7c0e8e5a4e9b842184d1150416fe7254/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 17 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/ca5b027eee91388b878fa6949797f9776e1ce6ab/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 18 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/31e6070a25afbfb6e78f96762bdc2335fec10078/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 19 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/46036858906063162f56625011f461d96b557dfb/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 20 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/ff6cb0e69c35c1005d5c067525cd8743d03e789b/mapping/sources_inventory/FULL_LIST.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 21 | [Mor:mapping/sources_inventory/agent2_contradictions_items.tsv](https://github.com/beautiti/Mor/blob/31e6070a25afbfb6e78f96762bdc2335fec10078/mapping/sources_inventory/agent2_contradictions_items.tsv) | O1 SAT/UNSAT run output (K = machine states) | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 22 | [Mor:mapping/sources_inventory/epistemic18_items.tsv](https://github.com/beautiti/Mor/blob/bbb76ef8e918681cd79b96921a69fb4eca964f82/mapping/sources_inventory/epistemic18_items.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 23 | [Mor:mapping/sources_inventory/marker_lines.tsv](https://github.com/beautiti/Mor/blob/4cdef56ad960a824a6e24a4a724df2146a27a585/mapping/sources_inventory/marker_lines.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 24 | [Mor:mapping/sources_inventory/owner_section_units.tsv](https://github.com/beautiti/Mor/blob/96941c64fcf982ce3c707ef151d997a200f22695/mapping/sources_inventory/owner_section_units.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 25 | [Mor:mapping/sources_inventory/tomi2_positive_items.tsv](https://github.com/beautiti/Mor/blob/4bb4e8b1d7df1619947bc15c6c1b51f8df346301/mapping/sources_inventory/tomi2_positive_items.tsv) | O1 SAT/UNSAT run output (K = machine states) | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 26 | [Mor:mapping/sources_inventory/units.tsv](https://github.com/beautiti/Mor/blob/4cdef56ad960a824a6e24a4a724df2146a27a585/mapping/sources_inventory/units.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (sources_inventory) |
| 27 | [Mor:mapping/tokens/ALL_TOKENS_definitions.tsv](https://github.com/beautiti/Mor/blob/beebb8d8c39835f8465613270dfba33a1068e193/mapping/tokens/ALL_TOKENS_definitions.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (tokens/) |
| 28 | [Mor:michel/40_a8155d7/mapping/formulas14/ACCOUNTING.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/ACCOUNTING.tsv) | O1 SAT/UNSAT run output (K = machine states) | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (ACCOUNTING) |
| 29 | [Mor:michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz) → `formulas14/raw/hits_all_lines.tsv` | O1 SAT/UNSAT run output (K = machine states) | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (/raw/) |
| 30 | [Mor:michel/40_a8155d7/mapping/formulas14/raw/statements.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/raw/statements.tsv) | O1 SAT/UNSAT run output (K = machine states) | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (/raw/) |
| 31 | [Mor:robot/audit77/code/titi14.py](https://github.com/beautiti/Mor/blob/4c81ea7408d05b69d8ac399ec2dacecce650e99e/robot/audit77/code/titi14.py) | S7 automaton / state computation without solver | סקריפט סיווג שכותב `TITI14_CATEGORIES.md`/`.tsv`. דוח, לא חישוב |
| 32 | [Mor:robot/audit77/copies63_categories.tsv](https://github.com/beautiti/Mor/blob/5127de3b05b839c3a8ac81e4500e7286a42f7fd8/robot/audit77/copies63_categories.tsv) | O1 SAT/UNSAT run output (K = machine states) | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (_categories) |
| 33 | [Mor:robot/audit77/titi14_categories.tsv](https://github.com/beautiti/Mor/blob/4c81ea7408d05b69d8ac399ec2dacecce650e99e/robot/audit77/titi14_categories.tsv) | O2 run output that includes a planted control | קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. meta file about other files (_categories) |
| 34 | [Mor:simplx/deg23/outputs/deg23_Q.txt](https://github.com/beautiti/Mor/blob/c42d15f0a58a9fb9e809ecea33cd439e176d2cbc/simplx/deg23/outputs/deg23_Q.txt) | O1 SAT/UNSAT run output (K = machine states) | "k=0 (1=Sun..7=Sat": Sat כאן הוא שבת, ו-k הוא היסט בבדיקת דרגה. אין בו מצבי מכונה |
| 35 | [Mor:step1749_rebuild/T1b_lp.py](https://github.com/beautiti/Mor/blob/1302f639a2fcabfe027a5cca685baf9aabae565d/step1749_rebuild/T1b_lp.py) | S3 SAT encoding - planted control (known machine) | התאמת פונקציית תועלת ליניארית `w·phi(y)` ב-z3 (העדפה מוצהרת). אין בו מצבי מכונה |
| 36 | [Mor:step1749_rebuild/T1b_lp.py](https://github.com/beautiti/Mor/blob/4121443140eab58c2251c561fcd750813bea121b/step1749_rebuild/T1b_lp.py) | S3 SAT encoding - planted control (known machine) | התאמת פונקציית תועלת ליניארית `w·phi(y)` ב-z3 (העדפה מוצהרת). אין בו מצבי מכונה |

**המקור לטעות:** אצל Claude, קובץ מטא פטור מ-`META_PATH` כשיש בו שורת ריצה (`not runs`). לכן נכנסו inventories שמצטטים שורות ריצה.

## 8. סטיות מההגדרה, ומגבלות

1. **`\bSAT\b` עם `re.I` תופס גם Sat (שבת).**
   - `RX_MS` רץ כלשונו.
   - שורת ריצה מוחרגת כשה-SAT בה צמוד לשמות ימים (`WEEKDAY_SAT`).
2. **`RX_RUN2` רחב יותר מ-`RX_RUN` של Claude:** הוא תופס גם `k13_…: … -> UNSAT`, ‏`"k": n`, ‏`SATISFIABLE`, ‏`TIMEOUT` ו-`INDET`.
   - כך נמצאו `log_cal13.txt` ו-`log_k13_exact.txt`, שבהם K מופיע רק בשם הריצה.
3. **קטגוריות חדשות שאינן אצל Claude:**
   - **AS3:** קוד C של בודק RUP, שמאמת את תעודות ה-UNSAT של K=13.
   - **AO2:** פלט אימות DRAT/RUP.
   - **AO3:** חסם תחתון על k בלי פותר (clique של מעברים שאינם תואמים זה לזה, וקבצי ה-clique עצמם).
   - **AO6:** פלט pytest של מבחני קידוד ה-SAT.
   - **ההחלטה אם הם "חישוב של מצבי מכונה" בידייך.**
4. **בינאריים מהודרים** (`c8_rupcheck`, ‏`rupcheck`) לא נכללו, כי הם אינם סקריפט. קוד המקור שלהם נכלל.
5. **קבצים בלי פגיעה של ביטוי** (קבצי ה-clique, ‏`a4_verify.py`): נוספו ידנית, ומסומנים "בדיקה ידנית". ייתכנו קבצים דומים במקומות אחרים, שאף ביטוי לא תופס. זה פער מובנה של חיפוש לפי ביטויים.
6. **חתימה:** אין הבדל בין Claude לסוכן בסימון ✍️ על פריטים משותפים.
   - ההגדרה של הסוכן רחבה יותר: hash מכל קובץ checksum או manifest, בכל פורמט שורה. ההגדרה הזו מצאה 3,448 hash-ים שונים, לעומת 2,671 אצל Claude.
   - מבין 55 התכנים החדשים, 1 חתומים (`step1749_rebuild/reproduce_fast.sh`, רשום ב-hash תיעודי).
7. **ביטוי אחד בלי `re.I`:** `PY_SOLVER` (שמות מודולים ב-`import`) קומפל עם `re.M` בלבד.
   - שמות מודולים בפייתון רגישים לאותיות, ולכן ההחלטות לא משתנות.
   - עם זאת, זו סטייה מהדרישה ש**כל** ביטוי ירוץ עם `re.I`, ולכן אני מציין אותה כאן.
8. **כל הלינקים** מקובעים לקומיט שהכניס את הקובץ.
   - שני הקומיטים מהענף `Titi` שנמחק נבדקו בשרת (`gh api repos/beautiti/Mor/commits/<sha>`) והם קיימים, ולכן הלינקים שלהם עובדים.
   - **סיכון:** GitHub עלול למחוק בעתיד קומיטים שאינם שייכים לאף ענף.
