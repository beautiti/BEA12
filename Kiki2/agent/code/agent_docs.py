"""Build Kiki2/agent/AGENT_COMPLEMENT_LIST.md and Kiki2/agent/AGENT_EXCLUSIONS.md from the agent outputs."""
import csv, collections, re, urllib.parse, subprocess
csv.field_size_limit(10**9)
A = '/home/user/Mor/Kiki2/agent/out'; CODE = '/home/user/Mor/Kiki2/agent/code'
rows = list(csv.DictReader(open(f'{A}/ag_classified.tsv', encoding='utf-8'), delimiter='\t'))
delta = list(csv.DictReader(open(f'{A}/ag_delta.tsv', encoding='utf-8'), delimiter='\t'))
claude = list(csv.DictReader(open('/home/user/Mor/Kiki2/out/ms_classified.tsv', encoding='utf-8'), delimiter='\t'))
review = list(csv.DictReader(open(f'{CODE}/review.tsv', encoding='utf-8'), delimiter='\t'))
refs = list(csv.DictReader(open(f'{A}/ag_refs.tsv', encoding='utf-8'), delimiter='\t'))
missing = list(csv.DictReader(open(f'{A}/ag_referenced_missing.tsv', encoding='utf-8'), delimiter='\t'))
arch_sig = {(r['repo'], r['archive_blob']): r['listed_in'] for r in csv.DictReader(open(f'{A}/ag_archive_signed.tsv', encoding='utf-8'), delimiter='\t')}
errs = list(csv.DictReader(open(f'{A}/ag_archive_errors.tsv', encoding='utf-8'), delimiter='\t'))
scan_out = open(f'{A}/ag_scan.out', encoding='utf-8').read()
by_sha = collections.defaultdict(list)
for r in rows: by_sha[r['sha256']].append(r)

def md_link(x):
    s = f"[{x['repo']}:{x['path']}]({x['link']})"
    return s + (f" → `{x['member']}`" if x['member'] else '')

def sig(xs):
    kinds = sorted({k for y in xs for k in y['signed'].split('+') if k not in ('no', '')})
    arch = sorted({arch_sig.get((y['repo'], y['blob']), '') for y in xs if y['member']} - {''})
    if kinds: return '✍️ כן (' + ', '.join(kinds) + ': ' + xs[0]['signed_by'].split(' ; ')[0][:90] + ')'
    if arch: return 'לא (הקובץ עצמו). הארכיון שמכיל אותו רשום ב-' + arch[0].split(' ; ')[0]
    return 'לא'

def deleted(xs):
    return 'כן' if all(y['deleted_everywhere'] == 'True' for y in xs) else 'לא'

def kmean(xs):
    m = xs[0]['k_meanings'].split('+')
    return ', '.join({'states': 'מצבי מכונה', 'fiber': 'רדיוס הסיב', 'base': 'בסיס אוטומט'}[t] for t in m if t) or 'מצבי מכונה'

def claude_txt(st, det):
    return {'NOT_CANDIDATE': 'לא היה מועמד (לא נמצא בסריקה)', 'EXCLUDED': 'הוחרג: ' + det[:90]}.get(st, st)

def source(xs):
    t = ';'.join(y['in_tips'] for y in xs)
    if 'agentsha/efff515' in t or 'agentsha/030e52a' in t: return 'ענף `Titi` ב-Mor, שנמחק מהשרת (קומיט שהובא לפי SHA)'
    if any(y['member'] for y in xs) and all(y['member'] for y in xs): return 'בתוך ארכיון'
    return ''

adds = [d for d in delta if d['kind'] == 'AGENT_ADDS']
rej = [d for d in delta if d['kind'] == 'AGENT_REJECTS_CLAUDE']
cat_of = {}
for d in adds:
    xs = [y for y in by_sha[[h for h in by_sha if h.startswith(d['sha12'])][0]]]
    inc = [y for y in xs if y['decision'] == 'INCLUDE']
    cat_of.setdefault(inc[0]['category'], []).append((d, xs, inc))

L = []
P = L.append
P('# רשימה משלימה: סקריפטים ופלטים של "מצבי מכונה" שהסריקה הראשית (Claude) לא כללה\n')
P('**מקור:** הסוכן העוקב, `Kiki2/agent/`. המסמך משלים את [`Kiki2/MACHINE_STATES_LIST.md`](../MACHINE_STATES_LIST.md), ולא חוזר על אף פריט שכבר נמצא שם.')
P('')
P('**מה נכלל:** רק סקריפטים ופלטים שביצעו חישוב בפועל על K = מספר מצבי מכונה. סיכומים, דוחות, רשימות מלאי, תמלילים וסורקים מוחרגים, והם מפורטים ב-[`AGENT_EXCLUSIONS.md`](AGENT_EXCLUSIONS.md).')
P('')
P('**לינקים:** לכל פריט יש לינק לחיץ, מקובע לקומיט שבו הקובץ נכנס. כך הלינק עובד גם כשהקובץ נמחק, וגם כשהענף נמחק מהשרת. קובץ שנמצא בתוך ארכיון מקבל לינק לארכיון, ואחריו הנתיב שלו בתוך הארכיון. פריט בלי לינק לחיץ לא נכנס לרשימה.')
P('')
P('**✍️ חתימה:** ה-sha256 של התוכן רשום ב-hash תיעודי: `SHA256SUMS*`, `*.sha256`, `MANIFEST*`, או קובץ שבשמו מופיע sha256, checksum, hashes או manifest. `sig-sha512` פירושו שה-sha512 רשום בקובץ `.sig`. כשהקובץ עצמו לא רשום, אבל הארכיון שמכיל אותו רשום, זה מצוין בנפרד.')
P('')
P('**נמחק:** התוכן לא נמצא בקצה של אף ענף, כולל ענפים שנמחקו מהשרת ושמורים מקומית.')
P('')
P('**משמעות K:** אילו מהביטויים של המשתמשת נדלקו על הקובץ. ההכללה עצמה נקבעת רק לפי K = מצבי מכונה.')
P('')
P('**אצל Claude:** למה הפריט לא נכלל בסריקה הראשית.')
P('')
n_loc = sum(len(xs) for v in cat_of.values() for _, xs, _ in v)
P(f'**סה"כ:** {len(adds)} תכנים שונים, ב-{n_loc} מיקומים. מתוכם {sum(1 for v in cat_of.values() for _, xs, _ in v if deleted(xs)=="כן")} נמחקו מכל הענפים, ו-{sum(1 for v in cat_of.values() for _, xs, _ in v if sig(xs).startswith("✍️"))} חתומים ✍️.')
P('')
P('| קטגוריה | תכנים |\n|---|---|')
for c in sorted(cat_of): P(f'| {c} | {len(cat_of[c])} |')
P('')
for c in sorted(cat_of):
    P(f'\n## {c} ({len(cat_of[c])})\n')
    P('| # | קובץ (לינק) | ✍️ | נמחק | משמעות K | אצל Claude | נימוק ההכללה | עוד מיקומים |\n|---|---|---|---|---|---|---|---|')
    for i, (d, xs, inc) in enumerate(sorted(cat_of[c], key=lambda t: (t[2][0]['path'], t[2][0]['member'])), 1):
        x = sorted(inc, key=lambda y: (bool(y['member']), y['deleted_everywhere'] == 'True', y['repo'] != 'Mor'))[0]
        others = [y for y in xs if y is not x]
        o = '<br>'.join(md_link(y) for y in others[:8]) + (f'<br>(ועוד {len(others)-8})' if len(others) > 8 else '')
        src = source(xs)
        why = re.sub(r'^manual (?:review|\(no regex hit\)): ', 'בדיקה ידנית: ', x['reason'])[:160].replace('|', '/')
        if src: why += f'. **מקור:** {src}'
        P(f"| {i} | {md_link(x)} | {sig(xs)} | {deleted(xs)} | {kmean(xs)} | {claude_txt(d['claude_status'], d['claude_detail']).replace('|', '/')} | {why} | {o or '-'} |")
open('/home/user/Mor/Kiki2/agent/AGENT_COMPLEMENT_LIST.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# ---------------- exclusions ----------------
E = []
P = E.append
live = {}
for rn, d in (('Mor', '/home/user/Mor'), ('Mor99', '/home/user/mor99')):
    live[rn] = {l.split('refs/heads/', 1)[1] for l in subprocess.run(['git', '-C', d, 'ls-remote', '--heads', 'origin'], capture_output=True, text=True).stdout.splitlines()}
P('# מסמך החרגות של הסוכן העוקב (Kiki2/agent)\n')
P('המסמך משלים את [`AGENT_COMPLEMENT_LIST.md`](AGENT_COMPLEMENT_LIST.md). כל המספרים בו מגיעים מהקוד שב-`Kiki2/agent/code/` ומהפלטים שב-`Kiki2/agent/out/`. יומן העבודה נמצא ב-[`AGENT_JOURNAL.md`](AGENT_JOURNAL.md).\n')
P('## 0. תמצית\n')
P(f'- **מה Claude החמיץ:** {len(adds)} תכנים שונים. הם מפורטים ברשימה המשלימה.')
P(f'- **מה לדעתי Claude כלל בטעות:** {len(rej)} תכנים שונים (סעיף 7).')
P('- **refs שלא נסרקו בסריקה הראשית:** 17 refs, ובהם 2 קומיטים עם תוכן מענף `Titi` של Mor, שנמחק מהשרת. כל `robot/automata/` נמצא רק שם (סעיף 1).')
P('- **ההגדרה של "חתימה":** hash תיעודי (`SHA256SUMS`), כפי שהמשתמשת תיקנה.\n')
P('## 1. ענפים ו-refs: מה נפתח ונקרא\n')
P(f"**הענפים בשרת היום** (`git ls-remote --heads origin`): {len(live['Mor'])} ב-Mor ו-{len(live['Mor99'])} ב-Mor99, כלומר {len(live['Mor'])+len(live['Mor99'])} ענפים. כולם נקראו, כל ההיסטוריה של כל אחד.\n")
P('**refs שלא נסרקו בסריקה הראשית, ושהוספתי:**')
P('1. `refs/pull/1..9/head` ב-Mor (`git fetch origin \'+refs/pull/*/head:refs/agentpull/*\'`).')
P('   - הקומיטים של PR 6 (`f60ba15`, הענף `claude/fix-dynamic-system-state-1749-lbkkhg`) ושל PR 7 (`739b57f`, הענף `claude/statistical-order-file-y5yu17`) לא היו קיימים ב-clone בכלל.')
P('   - שני הענפים נמחקו מהשרת.')
P('2. **8 קומיטים מענפים שנמחקו מהשרת**, שזוהו מאירועי Push של GitHub (`gh api repos/beautiti/Mor/events`) ולא היו קיימים ב-clone. הם הובאו לפי SHA:')
P('   - `030e52a`, `efff515`: ענף `Titi` של Mor. אלה קומיטי תוכן עם `robot/automata/`.')
P('   - `9f15cbf` (`claude/fervent-knuth-gd0wpk`), `84a71e6` (`claude/github-documentation-system-29xco7`), `c463e75` (`claude/focused-ramanujan-rznyro`), `bb9273b` (`claude/vigilant-einstein-4kjf2y` ב-Mor), `5062ea8` (`claude/brave-brown-zobtpd`) ו-`ad25f6b` (`claude/upbeat-brown-osjnq5`). כל אחד מהם הוא "move all N files to branch \'copies\'", כלומר מחיקה בלבד.')
P('   - **סה"כ התווספו 10 קומיטים ו-45 אובייקטים** (`git rev-list <new> --not <52 refs>`).')
P('- **ב-Mor99:** אין `refs/pull`. כל ה-head וה-before של אירועי Push קיימים מקומית.\n')
P('**כל ה-refs שנקראו** (69: Mor 61, Mor99 8). "בשרת" פירושו שהענף קיים היום ב-`ls-remote --heads`.\n')
P('| מאגר | ref | בשרת | קצה | קומיטים | נקרא |\n|---|---|---|---|---|---|')
for r in refs:
    short = r['ref'].replace('refs/remotes/origin/', '').replace('refs/heads/', '')
    kind = 'PR head' if 'agentpull' in r['ref'] else 'קומיט של ענף שנמחק' if 'agentsha' in r['ref'] else ('כן' if short in live[r['repo']] else 'לא (נמחק מהשרת, שמור מקומית)')
    url = f"https://github.com/beautiti/{r['repo']}/tree/{r['tip']}"
    P(f"| {r['repo']} | [{r['ref']}]({url}) | {kind} | `{r['tip'][:10]}` | {r['commits']} | כן |")
P('\n**ענפים שלא נפתחו:**')
P('- **בשני המאגרים:** אין ענף או ref שלא נפתח.')
P('- **גבולות שלא יכולתי לבדוק:**')
P('  1. **אירועי GitHub:** ה-API מחזיר רק את 90 הימים האחרונים, ועד 300 אירועים. לכן ענף שנמחק לפני כן, ושהקומיטים שלו לא נמצאים באף ref, לא ניתן לגילוי.')
P('  2. **forks:** לא נבדקו, כי הם לא חלק מהמאגרים.')
P('  3. **tags, notes ו-stash:** אין כאלה.')
P('  4. **אובייקטים מנותקים:** `git fsck --unreachable --no-reflogs` (בדיקה של Claude) מצא 0 בשני המאגרים.\n')
P('## 2. שאילתות וביטויים שהורצו בפועל\n')
P('**א. git ו-GitHub**')
P('```')
for q in ["git ls-remote origin                       (all refs, both repos)",
          "git fetch origin '+refs/pull/*/head:refs/agentpull/*'            (Mor)",
          "gh api --paginate 'repos/beautiti/<Mor|Mor99>/events?per_page=100' --jq '.[] | select(.type==\"PushEvent\") | [.payload.ref,.payload.head,.payload.before]'",
          "git cat-file -e <sha>                       (every push head/before)",
          "git fetch origin +<sha>:refs/agentsha/<sha> (8 missing commits)",
          "gh api 'repos/beautiti/<repo>/pulls?state=all'",
          "gh api repos/beautiti/Mor/commits/<sha>     (the two Titi commits exist on the server)",
          "git rev-list <new refs> --not <52 old refs> ; git rev-list --objects ...",
          "git -c core.quotePath=false for-each-ref --format='%(objectname) %(refname)'   (all refs/)",
          "git -c core.quotePath=false log --all --raw --no-abbrev --no-renames -m --format='C %H %ad' --date=short",
          "git -c core.quotePath=false rev-list --all --objects ; git log --all -m --find-object=<blob>",
          "git -c core.quotePath=false ls-tree -r <tip>  (every ref)",
          "git cat-file --batch                         (every blob)",
          "pdftotext -q - -                             (every .pdf, text only)"]: P(q)
P('```')
P('**ב. ביטויים.** כולם רצים עם `re.I`. מועתקים מתוך `code/agent_scan.py` ו-`code/agent_classify.py`:')
P('```')
def compiled(path, names):
    """every `NAME = re.compile(...)` statement, cut at its balanced closing parenthesis"""
    t = open(path, encoding='utf-8').read(); out = []
    for m in re.finditer(r'^(' + names + r')\s*=\s*re\.compile\(', t, re.M):
        i, depth, q = m.end(), 1, None
        while depth:
            ch = t[i]
            if q:
                if ch == '\\': i += 1
                elif ch == q: q = None
            elif ch in '\'"': q = ch
            elif ch == '(': depth += 1
            elif ch == ')': depth -= 1
            i += 1
        out.append(t[m.start():i])
    return out
for x in compiled(f'{CODE}/agent_scan.py', r'RX_[A-Z0-9_]+|SHA256_ANY|SIG_HEX|PY_SOLVER|SUBPROC_SOLVER'): P(x)
for x in compiled(f'{CODE}/agent_classify.py', r'REPORT_NAME|META|SCANNER|MCTX|SOLVER_BIN|WEEKDAY_SAT'): P(x)
P('```')
P('- **`RX_MS`, `RX_FIBER`, `RX_BASE`:** שלושת הביטויים של המשתמשת, כלשונם. הם רצים על כל קובץ.')
P('- **`RX_AG`, `RX_RUN2`, `RX_SOLVER_STATUS`, `RX_DRAT_VERIFIED`, `RX_CLIQUE`:** ההרחבה של הסוכן, לאובייקטים של מצבי מכונה בלבד. הם רצים רק אם בקובץ מופיעה אחת ממחרוזות ה-prefilter (`PREFILTER` בקוד).\n')
P('**ג. כללי ההכללה** (`code/agent_classify.py`, `decide`), לפי הסדר:')
P('1. **פלט פותר:** CNF (כותרת `p cnf`, ‏`.cnf`) נכלל כ-AO4, ו-DRAT נכלל כ-AO5.')
P('2. **מוחרגים:**')
P('   - סוגי מסמך: `.md`, `.html`, `.svg`, `.dot`, `.tex`, `.pdf`, `.docx`, `.pptx`, `.xlsx`.')
P('   - נתיב שתואם ל-`META`, ושם שתואם ל-`REPORT_NAME`.')
P('   - `.patch` ו-`.diff`.')
P('3. **סקריפט:**')
P('   - פותר (ייבוא pysat, z3, pycosat ו-ortools, או בינארי של פותר, או כתיבת `p cnf`), יחד עם הקשר של מצבי מכונה (`MCTX`, בתוכן או בנתיב), נכלל כ-AS1 או AS2.')
P('   - קוד C של בודק RUP/DRAT נכלל כ-AS3.')
P('   - מבנה של מצבים בלי פותר (clique, ‏contradictory, ‏myhill, ‏reset conflict ועוד) נכלל כ-AS4.')
P('4. **פלט:**')
P('   - שורת סטטוס של פותר, או אימות DRAT, נכללים כ-AO2.')
P('   - שורת ריצה `K=n … SAT|UNSAT`, עם הקשר של מצבי מכונה, נכללת כ-AO1, בתנאי שה-SAT אינו שבת (`WEEKDAY_SAT`).')
P('   - חסם clique או חסם עקביות נכללים כ-AO3.')
P('5. **בדיקה ידנית:** כל תוכן שההחלטה עליו שונה מזו של Claude נקרא ביד, וההחלטה נרשמה ב-`code/review.tsv`. קבצים בלי שום פגיעה של ביטוי, שנמצאו בקריאה ידנית, רשומים ב-`code/extra.tsv`.\n')
P('## 3. מה לא נקרא, ולמה\n')
P('```')
P('\n'.join(l for l in scan_out.splitlines() if 'skipped' in l or 'refs' in l or 'blobs' in l or 'archive' in l))
P('```')
P('- **בינאריים שלא נקראו:** `.png`, `.npy`, `.npz`, `.pkl`, `.pyc`, `.bin`, `.pem` ו-`.lock`. אלה תמונות, מערכים, קוד מהודר ומפתחות, ואין בהם סקריפט או פלט טקסט.')
P('- **מסמכים:** קבצי `.pdf`, `.docx` ו-`.xlsx` כן נקראו, כטקסט (`pdftotext`, או ה-XML שבתוכם), כדי לראות אם יש בהם שורות ריצה. ההחלטה עליהם היא "החרגה כדוח". **פער:** טבלת ריצות שנמצאת רק בתוך PDF לא נכנסה לרשימה.')
P('- **`.cnf` ו-`.drat`:** נקראו רק 200KB ראשונים של כל קובץ, להחלטה על הסוג. ה-sha256 חושב על כל הקובץ.')
P('- **קובץ טקסט גדול מ-8MiB:** הביטויים רצו רק על 8MiB הראשונים.')
P('- **`Kiki/` ו-`Kiki2/`:** הוחרגו מהחיפוש, כי הם תוצרי הסוכנים.')
P('- **submodules:** לא נמצאו (מצב 160000).')
P(f'- **ארכיונים:** כל ה-`.zip`, `.tar`, `.tar.gz`, `.tgz`, `.gz`, `.bz2` ו-`.xz` נפתחו, כולל קינון עד עומק 6.')
P('- **שני ארכיונים קטועים:** פוענחו חלקית ב-`zlib.decompressobj`. אצל Claude הם נרשמו כשגיאה בלבד.')
P('  - הכותרת שלהם כן נקראה, ולכן ה-CNF וה-DRAT שבתוכם נכנסו לרשימה המשלימה, עם הערה שהם קטועים.')
for e in errs: P(f"  - [{e['repo']}:{e['archive']}]({e['link']}): {e['error']}")
P('')
P('## 4. קבצים שמוזכרים ולא נמצאו בשום מקום\n')
P('**מה נבדק:** כל שם קובץ שמופיע בתוך סקריפט או פלט שהסוכן הוסיף.')
P('**איפה חיפשתי:**')
P('- בשמות של כל האובייקטים בכל ההיסטוריה של שני המאגרים (`rev-list --all --objects`, כולל ה-refs שהוספתי).')
P('- בשמות של כל 7,405 הקבצים שבתוך ארכיונים (`out/ag_archive_members.tsv`).\n')
P('**איפה לא חיפשתי, ולמה:**')
P('- **פריטים שנמצאים רק בתוך ארכיון:** לא נקראו לבדיקה הזו, כי השמות שהם מזכירים הם יחסיים לארכיון.')
P('- **מחוץ ל-GitHub:** למשל `/tmp`. אין אליו גישה, כי הוא היה בסביבת ריצה שנמחקה.\n')
P('| שם חסר | מוזכר ב | נימוק |\n|---|---|---|')
why = {'k13_v0_free_canon.cnf': 'נכתב ל-`/tmp/.../scratchpad/auto/proof/` לפי `a2_k13_proof.txt`. תעודת UNSAT ל-K=13 עם התחלה חופשית, שלא נשמרה במאגר',
       'k13_v0_free_canon.drat': 'כנ"ל', 'k13_v2_free_canon.cnf': 'כנ"ל', 'k13_v2_free_canon.drat': 'כנ"ל',
       'titi2_records.csv': 'שם של ארגומנט. הקובץ קיים במאגר בשם `records.csv` (titi2). השם עצמו לא נמצא',
       'unified_06_records_full.csv': 'שם של ארגומנט. הקובץ קיים בשם `06_records_full.csv`',
       'clique.json': 'שם של ארגומנט גנרי של `a4_verify.py`. הקבצים בפועל הם `clique_v0_411.json` ודומיו',
       'formula.cnf': 'שם בהודעת usage של בודק ה-RUP, לא קובץ', 'proof.drat': 'שם בהודעת usage של בודק ה-RUP, לא קובץ',
       'crtstuff.c': 'מחרוזת בתוך בינארי מהודר (gcc)'}
for m in missing: P(f"| `{m['missing_name']}` | {m['mentioned_in'][:160]} | {why.get(m['missing_name'], '')} |")
P('')
P('## 5. מה החרגתי בבדיקה ידנית, ולמה\n')
P('הפריטים האלה עברו את הכללים האוטומטיים, ובקריאה ידנית התברר שאינם חישוב של מצבי מכונה.\n')
P('| תוכן (sha256) | קובץ | נימוק |\n|---|---|---|')
for r in review:
    if r['decision'] != 'EXCLUDE': continue
    hs = [h for h in by_sha if h.startswith(r['sha12'])]
    if not hs: continue
    x = by_sha[hs[0]][0]
    P(f"| `{r['sha12']}` | {md_link(x)} | {r['reason']} |")
b7 = sorted({h for h, xs in by_sha.items() if any('2_automata__C' in (y['member'] or y['path']) for y in xs)})
P(f'\n**הבחנה בין משמעויות K:**')
P(f'- **`investigation7/outputs/S11_subset150/2_automata__C*_base*_s*.json`** ({len(b7)} תכנים, בתוך `MOR_complete_export_all_scripts_and_outputs.zip`): אוטומטים שקוראים את t בבסיס b (base2…base10, basezeck). כאן K = בסיס אוטומט, ולא מצבי מכונה, ולכן הם לא נכללו.')
P('- **`06_regimes_clocks.out`:** שם K=N הוא פרמטר המשטר (תת-קבוצה של 7), ולא מצבי מכונה.')
P('- **`kim2_code/regularity_test.*` ו-`yes_no_verify.*`:** מעורבים. שאלה 1 בהם היא על מספר סופי של מצבי סיכום, כלומר מצבי מכונה. שאלה 2 היא על אוטומט בבסיס k, כלומר K = בסיס. הם נכללו ברשימה, עם סימון "mixed".\n')
P('## 6. פריטים של Claude שהסוכן מסכים איתם, אף שהכללים שלו לא תפסו אותם\n')
P('- **`07_reset_conflict.out` ו-`05b_mealy_ext_S*.out` (9 תכנים):** הביטוי של הסוכן לא כלל את "input prefix" ו-"output alphabet", ש-Claude הוסיף.')
P('  - `07_reset_conflict.out` הוא חישוב אמיתי, ו-Claude צדק.')
P('  - **`05b_mealy_ext_S7..S10.out` מוטלים בספק:** בכל אחד מהם יש רק שורת כותרת ו-"INTERRUPTED: … הפלט חלקי ואינו תוצאה סופית". אלה ריצות שנקטעו, בלי תוצאה. הם לא שגויים, אבל אין בהם חישוב שהושלם.')
P('- **`07_reset_conflict.py`, ‏`mealy_test.out` ו-`run13.sh`:** אושרו בבדיקה ידנית (`code/review.tsv`).\n')
P(f'## 7. מה לדעת הסוכן Claude כלל בטעות ({len(rej)} תכנים)\n')
P('| # | קובץ אצל Claude | הקטגוריה אצל Claude | למה זו טעות |\n|---|---|---|---|')
cl_by = collections.defaultdict(list)
for r in claude: cl_by[r['sha256'][:12]].append(r)
reasons = {'robot/audit77/code/titi14.py': 'סקריפט סיווג שכותב `TITI14_CATEGORIES.md`/`.tsv`. דוח, לא חישוב',
           'step1749_rebuild/T1b_lp.py': 'התאמת פונקציית תועלת ליניארית `w·phi(y)` ב-z3 (העדפה מוצהרת). אין בו מצבי מכונה',
           't1b_B.py': 'כנ"ל: מודל ה-LP של T1b על המרחב החסום. אין בו מצבי מכונה',
           'deg23_Q.txt': '"k=0 (1=Sun..7=Sat": Sat כאן הוא שבת, ו-k הוא היסט בבדיקת דרגה. אין בו מצבי מכונה'}
for i, d in enumerate(sorted(rej, key=lambda d: d['loc']), 1):
    cr = [r for r in cl_by[d['sha12']] if r['decision'] == 'INCLUDE'][0]
    loc = f"[{cr['repo']}:{cr['path']}]({cr['link']})" + (f" → `{cr['member']}`" if cr['member'] else '')
    rs = next((v for k, v in reasons.items() if k in (cr['member'] or cr['path'])), None)
    if not rs:
        rs = 'קובץ מטא (רשימת מלאי, טבלת ציטוטים או טוקנים, רשימת קומיטים או קטגוריות). הוא מצטט שורות ריצה של קבצים אחרים, ולא מריץ דבר. ' + d['agent_reason'][:70]
    P(f"| {i} | {loc} | {cr['category']} | {rs} |")
P('\n**המקור לטעות:** אצל Claude, קובץ מטא פטור מ-`META_PATH` כשיש בו שורת ריצה (`not runs`). לכן נכנסו inventories שמצטטים שורות ריצה.\n')
P('## 8. סטיות מההגדרה, ומגבלות\n')
P('1. **`\\bSAT\\b` עם `re.I` תופס גם Sat (שבת).**')
P('   - `RX_MS` רץ כלשונו.')
P('   - שורת ריצה מוחרגת כשה-SAT בה צמוד לשמות ימים (`WEEKDAY_SAT`).')
P('2. **`RX_RUN2` רחב יותר מ-`RX_RUN` של Claude:** הוא תופס גם `k13_…: … -> UNSAT`, ‏`"k": n`, ‏`SATISFIABLE`, ‏`TIMEOUT` ו-`INDET`.')
P('   - כך נמצאו `log_cal13.txt` ו-`log_k13_exact.txt`, שבהם K מופיע רק בשם הריצה.')
P('3. **קטגוריות חדשות שאינן אצל Claude:**')
P('   - **AS3:** קוד C של בודק RUP, שמאמת את תעודות ה-UNSAT של K=13.')
P('   - **AO2:** פלט אימות DRAT/RUP.')
P('   - **AO3:** חסם תחתון על k בלי פותר (clique של מעברים שאינם תואמים זה לזה, וקבצי ה-clique עצמם).')
P('   - **AO6:** פלט pytest של מבחני קידוד ה-SAT.')
P('   - **ההחלטה אם הם "חישוב של מצבי מכונה" בידייך.**')
P('4. **בינאריים מהודרים** (`c8_rupcheck`, ‏`rupcheck`) לא נכללו, כי הם אינם סקריפט. קוד המקור שלהם נכלל.')
P('5. **קבצים בלי פגיעה של ביטוי** (קבצי ה-clique, ‏`a4_verify.py`): נוספו ידנית, ומסומנים "בדיקה ידנית". ייתכנו קבצים דומים במקומות אחרים, שאף ביטוי לא תופס. זה פער מובנה של חיפוש לפי ביטויים.')
P('6. **חתימה:** אין הבדל בין Claude לסוכן בסימון ✍️ על פריטים משותפים.')
P('   - ההגדרה של הסוכן רחבה יותר: hash מכל קובץ checksum או manifest, בכל פורמט שורה. ההגדרה הזו מצאה 3,448 hash-ים שונים, לעומת 2,671 אצל Claude.')
n_sig = sum(1 for v in cat_of.values() for _, xs, _ in v if sig(xs).startswith('✍️'))
P(f'   - מבין {len(adds)} התכנים החדשים, {n_sig} חתומים (`step1749_rebuild/reproduce_fast.sh`, רשום ב-hash תיעודי).' if n_sig else f'   - מבין {len(adds)} התכנים החדשים, אף אחד לא חתום.')
P('7. **ביטוי אחד בלי `re.I`:** `PY_SOLVER` (שמות מודולים ב-`import`) קומפל עם `re.M` בלבד.')
P('   - שמות מודולים בפייתון רגישים לאותיות, ולכן ההחלטות לא משתנות.')
P('   - עם זאת, זו סטייה מהדרישה ש**כל** ביטוי ירוץ עם `re.I`, ולכן אני מציין אותה כאן.')
P('8. **כל הלינקים** מקובעים לקומיט שהכניס את הקובץ.')
P('   - שני הקומיטים מהענף `Titi` שנמחק נבדקו בשרת (`gh api repos/beautiti/Mor/commits/<sha>`) והם קיימים, ולכן הלינקים שלהם עובדים.')
P('   - **סיכון:** GitHub עלול למחוק בעתיד קומיטים שאינם שייכים לאף ענף.')
open('/home/user/Mor/Kiki2/agent/AGENT_EXCLUSIONS.md', 'w', encoding='utf-8').write('\n'.join(E) + '\n')
print('complement', len(adds), 'contents', n_loc, 'locations; rejects', len(rej))
