"""Build Kiki2/EXCLUSIONS.md: branches read / not read, queries and expressions actually used (extracted verbatim
from the code), what was not read and why, archive errors, excluded candidates by reason, files referenced by the
included machine-state scripts that do not exist anywhere (all history, both repos, all archive members), deviations.
Also writes Kiki2/out/referenced_missing.tsv and Kiki2/out/archive_member_names.tsv."""
import csv, re, ast, io, zipfile, gzip, tarfile, subprocess, collections, fnmatch, os, urllib.parse
csv.field_size_limit(10**9)
K2 = '/home/user/Mor/Kiki2'; OUT = f'{K2}/out'
REPOS = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
GH = {'Mor': 'https://github.com/beautiti/Mor', 'Mor99': 'https://github.com/beautiti/Mor99'}
def git(r, *a): return subprocess.run(['git', '-c', 'core.quotePath=false', '-C', r, *a], capture_output=True).stdout
refs = list(csv.DictReader(open(f'{OUT}/refs.tsv'), delimiter='\t'))
cls = list(csv.DictReader(open(f'{OUT}/ms_classified.tsv', encoding='utf-8'), delimiter='\t'))
scan_out = open(f'{OUT}/ms_scan.out').read()
errs = list(csv.DictReader(open(f'{OUT}/archive_errors.tsv'), delimiter='\t'))
src_scan = open(f'{K2}/code/ms_scan.py').read(); src_cls = open(f'{K2}/code/ms_classify.py').read()

# ---------- all names that exist anywhere: blob paths (all history) + archive member names ----------
names = set(); arch = []
for rn, r in REPOS.items():
    for l in git(r, 'rev-list', '--all', '--objects').decode('utf-8', 'replace').splitlines():
        if ' ' in l:
            s, p = l.split(' ', 1); names.add(p.rsplit('/', 1)[-1])
            if p.lower().endswith(('.zip', '.gz', '.tgz', '.tar')) and not p.startswith(('Kiki/', 'Kiki2/')): arch.append((rn, s, p))
def mnames(name, data, depth=0):
    low = name.lower()
    try:
        if data[:4] == b'PK\x03\x04':
            z = zipfile.ZipFile(io.BytesIO(data))
            for n in z.namelist():
                yield n
                if depth < 5 and n.lower().endswith(('.zip', '.tar', '.tgz', '.tar.gz')): yield from mnames(n, z.read(n), depth + 1)
        elif low.endswith(('.tar.gz', '.tgz', '.tar')):
            t = tarfile.open(fileobj=io.BytesIO(data), mode='r:*')
            for m in t.getmembers(): yield m.name
        elif low.endswith('.gz'):
            yield name.rsplit('/', 1)[-1][:-3]
    except Exception:
        return
seen = set(); mem_rows = []
for rn, s, p in arch:
    if s in seen: continue
    seen.add(s)
    for n in mnames(p, git(REPOS[rn], 'cat-file', 'blob', s)):
        names.add(n.rsplit('/', 1)[-1]); mem_rows.append((rn, p, n))
with open(f'{OUT}/archive_member_names.tsv', 'w') as f:
    f.write('repo\tarchive\tmember\n')
    for x in mem_rows: f.write('\t'.join(x) + '\n')

# ---------- files referenced by included machine-state scripts ----------
DATA = ('.out', '.txt', '.log', '.tsv', '.csv', '.json', '.cnf', '.drat', '.gz', '.py', '.sh')
def literals(src):
    out = set()
    try: tree = ast.parse(src)
    except Exception: return out
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and len(n.value) < 200 and '\n' not in n.value:
            v = n.value.strip()
            if v.lower().endswith(DATA) and ' ' not in v and '+' not in v and not v.startswith('.'): out.add(v)
        elif isinstance(n, ast.JoinedStr):
            pat = ''.join(v.value if isinstance(v, ast.Constant) else '*' for v in n.values)
            pat = pat.strip()
            if pat.lower().endswith(DATA) and len(pat) < 200 and ' ' not in pat and not pat.startswith(('.', '*.')): out.add(pat)
    return out
def content(x):
    for rn in ([x['repo']] + [r for r in REPOS if r != x['repo']]):
        sha = x['member_gitblob'] or x['blob']
        b = subprocess.run(['git', '-C', REPOS[rn], 'cat-file', 'blob', sha], capture_output=True)
        if b.returncode == 0: return b.stdout.decode('utf-8', 'replace')
    return None
inc_py = [x for x in cls if x['decision'] == 'INCLUDE' and x['ext'] == '.py']
missing = collections.defaultdict(set); unread = []
done = set()
for x in inc_py:
    if x['sha256'] in done: continue
    done.add(x['sha256'])
    src = content(x)
    if src is None: unread.append(x); continue
    for lit in literals(src):
        base = lit.rsplit('/', 1)[-1]
        if not base or base in ('*',): continue
        ok = any(fnmatch.fnmatch(n, base) for n in names) if '*' in base else base in names
        if not ok: missing[base].add((x['repo'], x['path'] + ('!/' + x['member'] if x['member'] else ''), x['link']))
with open(f'{OUT}/referenced_missing.tsv', 'w') as f:
    f.write('referenced_name\treferenced_by\n')
    for b, xs in sorted(missing.items()):
        f.write(f"{b}\t{' | '.join(sorted(p for _, p, _ in xs))[:600]}\n")

# ---------- write EXCLUSIONS.md ----------
def rx_of(name, src):
    i = re.search(r'^' + name + r'\s*=\s*re\.compile\(', src, re.M).start(); j = src.index('\n', src.index('re.I', i))
    return src[i:j].strip()
L = []; A = L.append
A('# מסמך החרגות: סריקה ראשית (Kiki2)\n')
A('המסמך משלים את `MACHINE_STATES_LIST.md`. כל המספרים בו מגיעים מהקוד שב-`Kiki2/code/` ומהפלטים שב-`Kiki2/out/`.\n')
A('## 1. ענפים: מה נפתח ונקרא\n')
A('**כל הענפים נקראו**, כל ההיסטוריה של כל אחד. ההיסטוריה נקראה ב-`git log --all` וב-`git rev-list --all --objects`, ותוכן כל קצה ענף ב-`git ls-tree -r`.')
A('- **ענף שנמחק מהשרת:** ענף שמסומן "לא" בעמודה "קיים בשרת" נמחק מהשרת, אבל הקומיטים שלו עדיין שמורים בעותק המקומי, והם נסרקו.')
A('- **בדיקה נוספת (`git fsck --unreachable --no-reflogs`):** 0 אובייקטים שלא שייכים לאף ענף, 0 ‏stash, ו-0 refs אחרים (tags ו-notes) בשני המאגרים.\n')
A('| מאגר | סוג ref | ענף | קיים בשרת | קצה | קומיטים | נקרא |\n|---|---|---|---|---|---|---|')
for r in refs:
    A(f"| {r['repo']} | {r['ref_kind']} | [{r['branch']}]({GH[r['repo']]}/tree/{r['tip']}) | {'כן' if r['live_on_server']=='True' else 'לא (נמחק מהשרת)'} | `{r['tip'][:10]}` | {r['commits']} | כן |")
A('\n**ענפים שלא נפתחו:** אין. כל ענף שקיים היום בשרת (`git ls-remote --heads origin`) קיים גם כ-ref מקומי, ונסרק.\n')
A('## 2. שאילתות וביטויים שהורצו בפועל (מועתקים מהקוד)\n')
A('**א. שאילתות git**')
A('```')
for c in ["git ls-remote --heads origin", "git fetch origin '+refs/heads/*:refs/remotes/origin/*'",
          "git for-each-ref --format='%(objectname) %(refname)' refs/remotes/origin refs/heads",
          "git rev-list --count <tip>", "git -c core.quotePath=false log --all --raw --no-abbrev --no-renames --format='C %H %ad' --date=short",
          "git -c core.quotePath=false rev-list --all --objects", "git log --all -m --format='%H %ad' --find-object=<blob>   (blobs that appear only in a merge)",
          "git -c core.quotePath=false ls-tree -r <tip>", "git cat-file blob <sha> / git cat-file -t <sha>", "git fsck --unreachable --no-reflogs ; git stash list"]:
    A(c)
A('```')
A('**ב. ביטויים.** כולם רצים עם `re.I`, כלומר מתאימים גם לאותיות גדולות וגם לקטנות. עבור אובייקט גדול מ-2MiB אותם ביטויים בדיוק רצים ב-`grep -P -i -o -a`.')
A('```')
for n in ('RX_MS', 'RX_FIBER', 'RX_BASE', 'RX_MS_EXT', 'RX_RUN'):
    A(rx_of(n, src_scan))
A("RX_DIMACS = re.compile(rb'^p\\s+cnf\\s+\\d+\\s+\\d+', re.M)")
A("SHA256_LINE = re.compile(rb'^([0-9a-f]{64})\\s+\\*?(.+?)\\s*$', re.M | re.I)   # SHA256SUMS / *.sha256 / MANIFEST*")
A("SIG_HEX = re.compile(rb'^\\s*([0-9a-f]{128})\\s*', re.I)                      # *.sig = sha512")
A('```')
A('- **`RX_MS`, `RX_FIBER`, `RX_BASE`:** שלושת הביטויים שלך, כלשונם.')
A('- **`RX_MS_EXT`:** ההרחבה שלי, לאובייקטים של מצבי מכונה בלבד.')
A('- **`RX_RUN`:** מזהה שורת ריצה.')
A('\n**ג. כללי הסיווג** (`code/ms_classify.py`):')
A('```')
for n in ('REPORT_NAME', 'SCANNER_SRC', 'CONSTRUCT', 'CONSTRUCT_OUT', 'KIND', 'META_PATH'):
    i = src_cls.index(n + ' = re.compile('); j = src_cls.index('re.I)', i) + 5; A(src_cls[i:j])
A('```')
A('**הכללים לפי הסדר:**')
A('1. **פלט פותר:** `.cnf` או כותרת DIMACS נכללים כ-O4, ו-`.drat` נכלל כ-O5.')
A('2. **קובץ מטא:** נתיב שתואם ל-`META_PATH` מוחרג, אלא אם יש בו ייבוא פותר או שורת ריצה.')
A('3. **מסמכים:** `.md`, `.html`, `.svg`, `.dot` ו-`.tex` מוחרגים, וכך גם קובץ ששמו תואם ל-`REPORT_NAME`.')
A('4. **סקריפטים:**')
A('   - עם ייבוא או קריאה לפותר: S1 עד S6, לפי הקידוד;')
A('   - סורק: מוחרג;')
A('   - `.py` שיש בו גם `CONSTRUCT` וגם `KIND`: S7;')
A('   - כל השאר: מוחרג.')
A('5. **פלטים:**')
A('   - עם שורת ריצה: O1 או O2;')
A('   - עם `CONSTRUCT_OUT` ו-`KIND`: O3;')
A('   - כל השאר: מוחרג.\n')
A('## 3. מה לא נקרא, ולמה\n')
A('**סיומות שלא נקראו** (מספר ה-blobs לכל סיומת):\n')
A('```'); A('\n'.join(l for l in scan_out.splitlines() if 'skipped_binary_ext' in l)); A('```')
A('- **`.xlsx` (14):** הרשומות הגולמיות של המערכת. לא נפתחו: הן נתוני קלט, לא סקריפט ולא פלט של חישוב מצבים.')
A('- **`.pdf` (72) ו-`.docx` (49):** מסמכים ודוחות, ודוחות מוחרגים ממילא לפי ההגדרה. לא נפתחו כי הם בינאריים. **פער:** אם יש בתוכם טבלת ריצות, היא לא נבדקה.')
A('- **`.png`, `.npy`, `.npz`, `.pkl`, `.bin`, `.pyc`, `.pem`, `.lock`, `.done` ו-`.gitignore`:** תמונות, מערכים בינאריים, קוד מהודר וקבצי מערכת. לא נקראו.')
A('- **`.cnf` ו-`.drat`:** נקראו רק 200KB ראשונים של כל קובץ. הסיווג שלהם נקבע לפי הסוג והכותרת, והמשך התוכן הוא מספרים בלבד.')
A('- **submodules:** רשומות git מסוג 160000 דולגו.')
A('- **`Kiki/` ו-`Kiki2/`:** הוחרגו מהחיפוש, כי הם פלטים של הסוכן הקודם ושל הסריקה הזו.')
A('- **קבצים בתוך ארכיונים:** כל ארכיון נפתח, כולל ארכיונים מקוננים עד עומק 5.')
A('  - קבצים מסוג `.xlsx`, `.docx` ו-`.pptx` בתוך ארכיון לא נפתחו כארכיון.')
A('  - קבצים בינאריים בתוך ארכיון לא נסרקו.')
A(f'\n**ארכיונים שלא נפתחו בגלל שגיאה ({len(errs)}):**\n')
A('| מאגר | ארכיון | שגיאה |\n|---|---|---|')
for e in errs: A(f"| {e['repo']} | [{e['archive']}]({e['link']}) | {e['error']} |")
A('\n## 4. מועמדים שהוחרגו\n')
A('**מי נחשב מועמד:** כל אובייקט שאחד הביטויים נדלק עליו.')
A('**הרשימה המלאה:** `out/ms_classified.tsv`. לכל אובייקט יש בה לינק ונימוק, בעמודות `decision` ו-`reason`.\n')
c = collections.Counter(re.sub(r'[:(].*', '', x['reason']).strip() for x in cls if x['decision'] == 'EXCLUDE')
A('| נימוק | מיקומים |\n|---|---|')
for k, v in c.most_common(): A(f'| {k} | {v} |')
A('\n## 5. קבצים שהסקריפטים שברשימה מזכירים, ושלא נמצאו בשום מקום\n')
A('**מה נבדק:** כל שם קובץ שמופיע כמחרוזת בסקריפט `.py` שנכלל ברשימה. תבנית f-string הומרה לתבנית חיפוש עם `*`.')
A('**איפה חיפשתי:** בשמות של כל ה-blobs בכל ההיסטוריה של שני המאגרים (`rev-list --all --objects`), ובשמות של כל הקבצים בכל הארכיונים (`out/archive_member_names.tsv`).')
A('**איפה לא חיפשתי:** בתוך קבצי `.pdf` ו-`.docx`, וב-blobs של submodules.\n')
A(f'**נמצאו {len(missing)} שמות חסרים.** מקור ההפניה של כל אחד ב-`out/referenced_missing.tsv`.\n')
A('| שם חסר | מוזכר ב |\n|---|---|')
for b, xs in sorted(missing.items()):
    refs_ = sorted(xs)[:3]
    A(f"| `{b}` | " + '<br>'.join(f'[{p}]({lk})' for _, p, lk in refs_) + (f'<br>(+{len(xs)-3})' if len(xs) > 3 else '') + ' |')
if unread: A(f'\n**סקריפטים שלא היה אפשר לקרוא שוב לצורך הבדיקה ({len(unread)}):** קבצים מתוך ארכיונים שאין להם עותק כ-blob במאגר. לא נבדקו לשמות חסרים.')
A('\n## 6. סטיות מההגדרה, ומגבלות\n')
A('1. **`\\bSAT\\b` עם `re.I` תופס גם "Sat" (שבת) בקבצי תאריכים.**')
A('   - **הספירה הגולמית:** `RX_MS` רץ כלשונו, וזה מנפח את מספר הפגיעות שלו.')
A('   - **התיקון בשורות ריצה (`RX_RUN`):** הוספתי דרישה שבאותה שורה תופיע גם מילת פותר.')
A('   - **מקור הממצא:** הבעיה התגלתה כשהקובץ `06_regimes_clocks.out` נכנס בטעות לקטגוריה O1.')
A('2. **חתימה ✍️:** ההגדרה שלך היא hash תיעודי (`SHA256SUMS`).')
A('   - **הרחבה:** במאגר נמצאו 182 קבצי `.sig` שכל אחד מהם מכיל sha512 של קובץ. גם אותם סימנתי, בתווית `sig-sha512`, בנפרד מ-`sha256`.')
A('   - **ההחלטה בידייך:** אם הם לא נחשבים חתימה, מספיק להתעלם מהתווית.')
A('3. **ההרחבה `RX_MS_EXT`** כוללת מונחים שאינם בביטוי שלך: `mealy`, `dfa`, `q0`, `myhill`, `nerode`, `pysat`, `cadical`, `drat`, `dimacs`, `no machine with` ועוד. הרשימה המלאה בסעיף 2.')
A('4. **קטגוריה S7 (חישוב מצבים בלי פותר) נקבעת לפי ביטויים, לא לפי הרצה.** ייתכנו בה גם החמצות וגם הכללות־יתר, והסוכן העוקב בודק את זה.')
A('5. **ספירה לפי תוכן:** כל תוכן נספר פעם אחת, ותחתיו מפורטים כל המיקומים שלו. ארכיון שקיים בשני המאגרים נפתח פעם אחת לכל מאגר.')
A('6. **שינוי שם:** הלוג רץ עם `--no-renames`, ולכן שינוי שם נרשם כמחיקה וכהוספה. ה-blob זהה, ולכן אין לזה השפעה על הרשימה.')
A('7. **לינקים:** כל לינק מקובע לקומיט שהכניס את הקובץ. לקובץ שבתוך ארכיון, הלינק הוא לארכיון, ואחריו הנתיב בתוכו.')
open(f'{K2}/EXCLUSIONS.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('missing names', len(missing), 'unread', len(unread), 'member names', len(mem_rows))
