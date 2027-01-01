"""Builds round2/RESTORE.md: (1) the files of the deleted Mor branch Titi (commits 030e52a, efff515), restored byte-exact
into Kiki2/restore/, each checked by git hash-object == original blob; (2) the regenerated k13 free_canon proofs."""
import subprocess, hashlib, os, urllib.parse
K2 = '/home/user/Mor/Kiki2'; R = f'{K2}/restore'; MOR = '/home/user/Mor'
FULL = {'efff515': 'efff515c2ba0142ea20ae5f5698d87ab294329bc', '030e52a': '030e52a0c83e326f5be3b1bd6ea6e5444dfb3bfb'}
def git(*a): return subprocess.run(['git', '-C', MOR, *a], capture_output=True, text=True).stdout.strip()
O = ['# שחזור מלא: ענף Titi שנמחק, והוכחות k13 בהתחלה חופשית', '',
     '## 1. מה היה בסכנה', '',
     '- **שמונה קומיטים לא שייכים לאף ענף חי ב-Mor**, לפי `git rev-list <8> --not <כל הענפים החיים> <refs/pull/*>`. GitHub עלול למחוק אותם בניקוי.',
     '- **שישה מהם הם קומיטי "move all N files to branch \'copies\'":**',
     '  - אלה `bb9273b`, `ad25f6b`, `84a71e6`, `c463e75`, `9f15cbf` ו-`5062ea8`.',
     '  - העץ שלהם ריק.',
     '  - כל blob בקומיט-האב שלהם קיים בענף חי. נבדק: 0 חסרים.',
     '  - לכן לא אבד בהם תוכן.',
     '- **שניים הם הקומיטים של `robot/automata` בענף Titi שנמחק מ-Mor:** `030e52a` ו-`efff515`. בהם 34 blobs שאינם קיימים באף ענף חי.',
     '- **ה-PRs:** הקומיטים של PR 5, PR 6 ו-PR 7 (`0e3de3e`, `f60ba15`, `739b57f`) שמורים ב-`refs/pull/*`. GitHub לא מוחק את ה-refs האלה, ולכן אין בהם סכנה.', '',
     '## 2. מה שוחזר', '',
     '- **`restore/Titi_efff515/`:** כל `robot/automata/` (32 קבצים), ועוד `robot/04_DECISIONS.md` ו-`robot/README.md`, כפי שהם במצב האחרון של הענף (`efff515`).',
     '- **`restore/Titi_030e52a_superseded/`:** 3 הגרסאות הקודמות שהוחלפו ב-`efff515`: `README.md`, `a4_clique.py` ו-`a5_open.py`.',
     '- **השמירה של הקומיטים עצמם:** הענף `Kim` כולל עכשיו קומיט מיזוג מסוג `-s ours` עם `030e52a`, `efff515` ושישת קומיטי ה-move.',
     '  - **מה הוא עושה:** הקומיטים נעשים ישיגים מענף חי, ולכן GitHub לא ימחק אותם, והלינקים אליהם יישארו תקינים.',
     '  - **מה הוא לא עושה:** המיזוג לא משנה אף קובץ בעץ של `Kim`.', '',
     '**אימות:** כל קובץ שוחזר ב-`git show <commit>:<path>`. בדקתי ש-`git hash-object` של הקובץ המשוחזר שווה ל-blob המקורי, ולא נמצאה אי-התאמה.', '',
     '| # | קובץ | קומיט מקור | blob | sha256 | לינק למקור |', '|---|---|---|---|---|---|']
n = 0
for d, c in (('Titi_efff515', 'efff515'), ('Titi_030e52a_superseded', '030e52a')):
    for root, _, fs in sorted(os.walk(f'{R}/{d}')):
        for f in sorted(fs):
            full = os.path.join(root, f); p = os.path.relpath(full, f'{R}/{d}')
            b = git('rev-parse', f'{c}:{p}'); h = git('hash-object', full)
            assert b == h, (c, p)
            n += 1
            url = f'https://github.com/beautiti/Mor/blob/{FULL[c]}/' + urllib.parse.quote(p)
            O.append(f'| {n} | `{d}/{p}` | `{c}` | `{b[:12]}` | `{hashlib.sha256(open(full,"rb").read()).hexdigest()[:16]}…` | [{p}]({url}) |')
K = f'{R}/k13_free_canon_REGENERATED'
O += ['', '## 3. ההוכחות `k13_v0_free_canon` ו-`k13_v2_free_canon` (cnf, drat): נוצרו מחדש, לא נמצאו', '',
      '**חיפוש:** הקבצים המקוריים לא נמצאו באף blob, באף קובץ בתוך ארכיון ובאף ref של שני המאגרים. גם חיפוש code ו-commits ב-GitHub החזיר 0. הפירוט ב-`K13_FREE_CANON.md`.', '',
      '**השחזור:**',
      '- **הקוד:** הסקריפט המקורי `robot/automata/code/a2_mealy.py` (`030e52a`), כלשונו.',
      '- **הקלטים** נלקחו מ-Mor99 מהקומיט שלפני המחיקה, והם זהים לעותקים בענף `copies`:',
      '  - `records.csv` מ-`4470898^:angel33/claude/out/records.csv`.',
      '  - `06_records_full.csv` מ-`3da600b^:three_agents_analysis_…/unified_units/06_records_full.csv`.',
      '- **הסביבה:** python-sat 1.9.dev27 (CaDiCaL 1.5.3, כמו `cadical153` בקוד). הפקודה: `PROOF=… python3 a2_mealy.py v0|v2 13 free canon 06_records_full.csv records.csv`.',
      '- **הבדיקה:** בודק ה-RUP המקורי `c8_rupcheck.c` של Tomi1, כלשונו.', '',
      '| מה נבדק | נרשם במקור (`a2_k13_proof.txt`) | בשחזור |', '|---|---|---|',
      '| v0: סעיפים | 565228 | 565228 (`p cnf 49634 565228`) |',
      '| v0: תוצאה | UNSAT | UNSAT |',
      '| v0: lemmas שנבדקו ב-RUP | 330518 | 330518, VERIFIED |',
      '| v2: סעיפים | 566541 | 566541 (`p cnf 49894 566541`) |',
      '| v2: תוצאה | UNSAT | UNSAT |',
      '| v2: lemmas שנבדקו ב-RUP | 412002 | 412002, VERIFIED |', '',
      '**מה אפשר לומר ומה לא:**',
      '- **ה-CNF:** הקידוד דטרמיניסטי (IDPool לפי סדר יצירה, ובלי אקראיות), וכל מספר שנרשם תואם. לכן הוא כנראה זהה לקובץ המקורי.',
      '- **ה-DRAT:** CaDiCaL דטרמיניסטי באותה גרסה, ומספר ה-lemmas זהה.',
      '- **מה אי אפשר להוכיח:** אין במאגר sha256 של הקבצים המקוריים, ולכן אי אפשר להוכיח זהות ביט-בביט.',
      '- **סימון הקבצים:** הם מסומנים "REGENERATED" ולא "מקור".', '',
      '| קובץ | sha256 (לא דחוס) |', '|---|---|']
for l in open(f'{K}/SHA256SUMS_uncompressed.txt'):
    h, f = l.split(); O.append(f'| `{f}` (נשמר כ-`{f}.gz`) | `{h}` |')
O += ['', 'בתיקייה יש גם את הקלטים, את הקוד, את `regen.log`, את `rup.log`, את `ENV.txt`, ואת sha256 של קובצי ה-gz (`SHA256SUMS_gz.txt`).']
open(f'{K2}/round2/RESTORE.md', 'w', encoding='utf-8').write('\n'.join(O) + '\n')
print(n, 'restored files verified')
