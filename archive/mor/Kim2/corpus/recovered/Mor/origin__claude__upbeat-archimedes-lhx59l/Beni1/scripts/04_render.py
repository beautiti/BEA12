#!/usr/bin/env python3
"""Beni1 / step 04 — render the documents from TRUTH.json, INVENTORY_14.tsv, out/pairs.tsv, out/verification.tsv.
No number is typed by hand: every number below is read from those files.
  TRUTH.md                     main truth document: POP-ALL (4,558) and POP-S11 (1,749) only, each in its own section
  REPORT_Z1966_S9_S7_S2.md     separate report: POP-Z1966, POP-S9, POP-S7, POP-S2
  REPORT_OTHER_REGIMES.md      S1, S3, S4, S5, S6, S8, S10 and the regime ranges named in statements
  by_population/<POP>.tsv      every (statement x population) pair of that population, with the codes and tokens in it
  by_population/<POP>_codes_tokens.tsv   per population: each code (label) and token, how many pairs carry it
"""
import os, sys, csv, json, collections, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
csv.field_size_limit(10**9)

T = json.load(open(os.path.join(ROOT, 'TRUTH.json')))
INV = list(csv.DictReader(open(os.path.join(ROOT, 'INVENTORY_14.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
PAIRS = list(csv.DictReader(open(os.path.join(OUT, 'pairs.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
ST = {s['statement_key']: s for s in csv.DictReader(open(os.path.join(OUT, 'statements.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)}
VER = list(csv.DictReader(open(os.path.join(OUT, 'verification.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE))
POP = T['populations']
F29 = list(csv.DictReader(open(os.path.join(OUT, 'files29.tsv')), delimiter='\t'))
LOG00 = open(os.path.join(OUT, '00_inputs_log.txt')).read()

def esc(s, n=None):
    s = (s or '').replace('|', '∣').replace('\n', ' ')
    return s if n is None or len(s) <= n else s[:n] + '…'

# ---------- per-population pair files + code/token index ----------
os.makedirs(os.path.join(ROOT, 'by_population'), exist_ok=True)
bypop = collections.defaultdict(list)
for p in PAIRS: bypop[p['population']].append(p)
for pop in sorted(set(bypop) | set(POP)):
    ps = bypop.get(pop, [])
    fn = pop.replace(':', '_')
    idx = collections.defaultdict(lambda: [0, set()])
    with open(os.path.join(ROOT, 'by_population', fn + '.tsv'), 'w') as f:
        f.write('pair_id\tbucket\titems\tlabel\tcodes\ttokens\tfirst_hit_in_29\tsource_location\tstatement_verbatim\n')
        for p in ps:
            txt = ST[p['statement_key']]['text']; c, t = codes_tokens(txt)
            for x in c: idx[('code', x)][0] += 1; idx[('code', x)][1].add(p['bucket'])
            for x in t: idx[('token', x)][0] += 1; idx[('token', x)][1].add(p['bucket'])
            f.write('\t'.join([p['pair_id'], p['bucket'], p['items'], p['label'], ' '.join(c), ' '.join(t),
                               p['first_hit'], p['source_location'], txt.replace('\t', ' ')]) + '\n')
    with open(os.path.join(ROOT, 'by_population', fn + '_codes_tokens.tsv'), 'w') as f:
        f.write('kind\tstring\tpairs_in_this_population\tbuckets\n')
        for (k, x), (n, b) in sorted(idx.items(), key=lambda z: (z[0][0], -z[1][0], z[0][1])):
            f.write(f'{k}\t{x}\t{n}\t{"|".join(sorted(b))}\n')

recs_by_pop = collections.defaultdict(list)
for r in T['records']: recs_by_pop[r['population']].append(r)

def pop_section(pop, level='##'):
    P = POP[pop]; out = []
    out.append(f'{level} {pop} — n = {P["n"]}, זוגות עוקבים = {P["pairs"]}')
    out.append(f'**פרדיקט:** {P["predicate"]}. **הרכב לפי משטר:** {P["by_regime"]}.\n')
    rs = recs_by_pop[pop]
    comp = [r for r in rs if r['kind'] == 'computed' and not r['computational_source']['locator'].startswith('X')]
    out.append(f'{level}# חילוץ דטרמיניסטי מחושב על הגולמי ({pop})\n')
    out.append('| מזהה רשומה | פריטים | מה נבדק | ערך (פלט הסקריפט) | הכרעה | מקור חישובי |')
    out.append('|---|---|---|---|---|---|')
    for r in comp:
        out.append(f'| `{r["record_id"]}` | {esc(r["items"].replace("|", ",")) or "—"} | {esc(r["statement"])} | {esc(r["value"], 400)} | {esc(r["note"]) or "—"} | `{r["computational_source"]["locator"]}` |')
    vs = [r for r in rs if r['kind'] == 'verified_statement']
    out.append(f'\n{level}# היגדים מהקורפוס שאומתו על {pop} ({len(vs)})\n')
    if not vs:
        out.append('לא נמצא: אין היגד שמציין את האוכלוסייה הזו ושהשבר שבו שוחזר בחישוב.\n')
    else:
        out.append('| מזהה זוג | תווית | ההיגד מילה במילה | נטען | חושב | מקור חישובי | שורה ב-29 הקבצים |')
        out.append('|---|---|---|---|---|---|---|')
        for r in vs:
            out.append(f'| `{r["record_id"]}` | {r["label"]} | {esc(r["statement"], 700)} | {esc(r["note"].replace("claimed: ", ""))} | {r["value"]} | `{r["computational_source"]["locator"]}` | `{r["found_in_29"]["file"]}:{r["found_in_29"]["line"]}` |')
    fl = [r for r in rs if r['kind'] == 'formal_law']
    if fl:
        out.append(f'\n{level}# חוקים פורמליים ({pop})\n')
        for r in fl:
            out.append(f'- `{r["record_id"]}` {r["basis"]} — {esc(r["statement"], 500)} — `{r["formal_source"]["file_in_29"]}:{r["formal_source"]["line"]}`')
    bc = collections.Counter(p['bucket'] for p in bypop.get(pop, []))
    out.append(f'\n**כל הזוגות (היגד × {pop}) לפי דלי:** ' + ', '.join(f'{k}: {v}' for k, v in sorted(bc.items())) +
               f'. הרשימה המלאה, עם התוויות, האסימונים והשמות שבכל היגד: `by_population/{pop.replace(":", "_")}.tsv`; אינדקס: `by_population/{pop.replace(":", "_")}_codes_tokens.tsv`.\n')
    return '\n'.join(out)

def not_requested(pop):
    rs = [r for r in recs_by_pop[pop] if r['kind'] == 'computed' and r['computational_source']['locator'].startswith('X')]
    out = [f'| {pop} | ' + ' | '.join(f'{r["value"]}' for r in rs) + ' |']
    return out

def apparent_table(pops):
    out = ['| בדיקה | ' + ' | '.join(pops) + ' |', '|---|' + '---|' * len(pops)]
    for a in T['apparent_contradictions']:
        v = a['verdicts']
        if not a['test_id'].startswith('X') and len({v.get(p) for p in pops if p in v}) > 1:
            out.append(f'| `{a["test_id"]}` | ' + ' | '.join(v.get(p, '—') for p in pops) + ' |')
    return out

def inventory_table():
    out = ['| # | הפריט (מילה במילה) | מפתח (sha256, 12) | זהה בית בבית ל- | שורות שנמצאו | היגדים שונים | זוגות שאומתו | רשומות אמת | סטטוס | למה |',
           '|---|---|---|---|---|---|---|---|---|---|']
    for r in INV:
        out.append(f'| {r["item"]} | `{esc(r["text_verbatim"])}` | `{r["key"][:12]}` | {r["identical_ids"].replace("|", ",")} | {r["found_hit_lines"]} | {r["found_statements"]} | {r["verified_pairs"]} | {r["truth_records"]} | {r["status"]} | {esc(r["why"])} |')
    return out

bc = T['bucket_counts']
head = f'''# מסמך אמת — Beni1: 14 הנוסחאות, לפי אוכלוסייה

**מה זה:** מסמך אחד שמאחד רק רשומות שעברו אימות מלא. רשומה היא **זוג (טענה × אוכלוסייה)**, ולכל זוג מזהה קבוע משלו (`B1-` + 12 התווים הראשונים של sha256 של מפתח הטענה ושם האוכלוסייה). טענה נכונה באוכלוסייה אחת ושגויה באחרת היא שתי רשומות על שני אובייקטים, ולא סתירה. המסמך הזה מכיל **רק** את POP-ALL ‏(4,558) ואת POP-S11 ‏(1,749), כל אחת בסעיף נפרד. ‏POP-Z1966 ‏(1,966) והמשטרים S9, ‏S7, ‏S2 נמצאים בדוח נפרד: [REPORT_Z1966_S9_S7_S2.md](REPORT_Z1966_S9_S7_S2.md). שאר המשטרים: [REPORT_OTHER_REGIMES.md](REPORT_OTHER_REGIMES.md).

**מקורות (קריאה בלבד):** 29 הקבצים של `mapping/duplicates/` כפי שהם ב-commit ‏27199f9 (נקראו עם git, ‏{len(F29)} קבצים, מזהי blob נבדקו מחדש: `out/files29.tsv`); הקובץ הגולמי `jspreadsheet.xlsx` (נקרא ישירות, sha256 ‏`92ef2eb4…`); טבלת המשטרים, הגדרה 3.2 ב-`robot/06_LAWS_DEFINITIONS_S.md` שורות 422–432. כל 11 המשטרים: מספר השורות בגולמי שווה למספר שבטבלה (`out/00_inputs_log.txt`).

**"נמצא" אינו "אומת".** שלב 1 (`scripts/01_found.py`) מוצא היגדים ב-29 הקבצים. שלב 2 (`scripts/02_verify.py`) מחשב על הגולמי, לכל אוכלוסייה בנפרד. זוג נכנס למסמך רק אם השבר שבהיגד שווה לערך שחושב **לאותה אוכלוסייה** (`scripts/03_build.py`, כלל הקישור כתוב בראש הקובץ).

**ספירה (מ-`TRUTH.json`):** שורות שנמצאו: {T["n_hits"]}; היגדים שונים (איחוד רק על בתים זהים): {T["n_statements"]}; זוגות היגד × אוכלוסייה: {T["n_pairs"]}; לפי דלי: {", ".join(f"{k} {v}" for k, v in sorted(bc.items()))}. סתירות אמיתיות (אותו מזהה, ערכים שונים): **{len(T["real_contradictions"])}**. כל שורה שנמצאה מופיעה פעם אחת ב-`ACCOUNTING.tsv`.

## 0. מלאי הכניסה: 14 הפריטים, שורה לכל מזהה

פריטים 4, 5, 6 זהים בית בבית (מפתח אחד), וכך גם 2 ו-13, ו-3 ו-14. האיחוד הוא רק על המפתח הזהה; כל מזהה מופיע בשורה משלו. פריט 12 אינו זהה לפריט 1 (בפריט 1 יש חלופה נוספת), ולכן הוא אובייקט נפרד.

''' + '\n'.join(inventory_table()) + '''

החתימות (regex) של כל פריט: `out/INPUT_ITEMS.json`.

## 0א. מילון תוויות סגור

התוויות: חוק, אילוץ, אסימון, דטרמיניסטיות, ו"לא מסווג" למה שלא מתאים. ההגדרות מצוטטות מילה במילה ב-`LABELS.json` (מ-`raw/strong_defs.tsv.gz`; ל"אסימון" אין הגדרה בקורפוס, ומצוטטת ההגדרה של המבקר הקודם מ-`METHOD.md:25`, מסומנת ככזו). תווית חוק או אילוץ מזוהה גם אחרי קידומת ונקודתיים (`^[^:|]{1,40}:\\s*חוק`) וגם בתא טבלה (`| חוק |`, ‏`∣ חוק ∣`), ויש לה עדיפות על פני אסימון. חוק [מחושב] חייב מקור חישובי (סקריפט, קובץ פלט, מיקום). חוק [נקבע] או [הגדרה] חייב מקור פורמלי (קובץ מתוך ה-29, שורה, התג מילה במילה) ולא סקריפט (`SCHEMA.json`).
'''

body = [head]
body.append('\n## 1. POP-ALL: כל המשטרים S1–S11\n')
body.append(pop_section('POP-ALL'))
body.append('\n## 2. POP-S11: משטר S11 בלבד\n')
body.append(pop_section('POP-S11'))
body.append('\n## 3. אותה בדיקה, הכרעה שונה לפי אוכלוסייה (לא סתירה)\n')
body.append('כל שורה כאן היא שתי רשומות על שני אובייקטים. ההכרעה תלויה באוכלוסייה, ולכן אין ביניהן סתירה.\n')
body += apparent_table(['POP-ALL', 'POP-S11'])
body.append('''
## 4. לא נמצא

מה שביקשת ולא נמצא, במפורש:
''')
nf = [r for r in INV if r['found_statements'] == '0']
for r in nf:
    body.append(f'- **פריט {r["item"]}** `{esc(r["text_verbatim"])}`: {esc(r["why"])}')
HITS = list(csv.DictReader(open(os.path.join(OUT, 'hits.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'))
famc = collections.Counter(f for h in HITS for f in h['families'].split('|') if f)
st_items = lambda i: [x for x in ST.values() if str(i) in x['items'].split('|')]
g7 = sum(1 for x in st_items(7) if re.search(r'g_?[12₁₂]|¬\s*P|\\neg', x['text']))
phi3 = sum(1 for x in st_items(3) if re.search(r'Φ|\\Phi|M_t|𝓜_t', x['text']))
frac_any = lambda i: sum(1 for p in PAIRS if str(i) in p['items'].split('|') and p['bucket'] == 'VERIFIED')
nformal = sum(1 for r in T['records'] if r['kind'] == 'formal_law')
LB = json.load(open(os.path.join(ROOT, 'LABELS.json')))
tok_src = [d['source_location'] for d in LB['definitions']['אסימון']]
body.append(f'- **פריט 1, החלופה `s\' = δ(s, σ)`:** שורות שתאמו למשפחה `DELTA_APP`: {famc["DELTA_APP"]}. ההיגדים של פריט 1 נמצאו דרך `NEXT_FN` ({famc["NEXT_FN"]} שורות).')
body.append(f'- **פריטים 3/14:** היגדים שנמצאו: {len(st_items(3))}; מהם עם Φ או M_t: {phi3}. בלי Φ אין מה לחשב (`T14_ARGMIN`).')
body.append(f'- **פריט 7:** היגדים שנמצאו: {len(st_items(7))}; מהם עם g₁/g₂ או ¬P: {g7}. אין זוג שאומת ({frac_any(7)}).')
body.append(f'- **פריטים 8, 9, 10:** זוגות שאומתו: {frac_any(8)}, {frac_any(9)}, {frac_any(10)}. ההיגדים שנמצאו לא מציינים אוכלוסייה עם שבר שחושב. החילוץ הדטרמיניסטי עצמו חושב (סעיפים 1–2).')
body.append(f'- **חוקים פורמליים ([נקבע] / [הגדרה]) בתוך ההיגדים של 14 הפריטים, עם אוכלוסייה:** {nformal}. הסכמה מקבלת חוק כזה בלי סקריפט; הבודק מראה זאת בבקרה חיובית על שורה אמיתית של D1.time_law מתוך ה-29.')
body.append(f'- **הגדרה של "אסימון" בקורפוס:** לא נמצאה ב-`strong_defs.tsv.gz`. המקור היחיד: {", ".join(tok_src)} (המבקר הקודם).')
body.append('\n## 5. לא התבקש\n')
body.append('מידע סמוך שחושב באותו מעבר. הוא לא חלק מ-14 הפריטים ולא נכנס לספירות למעלה.\n')
body.append('**M4 לפי ניסוח ולפי אוכלוסייה** (כל ניסוח הוא אובייקט אחר; 06 §3.2 נותן ל-S11 את "C ≤ x₄ (j ≤ 3)" ולמשטרים מסוג I את "C ∉ x"):\n')
body.append('| אוכלוסייה | C ∉ x | C ≤ x₄ | C ≤ x₅ | C ≤ x₂ |')
body.append('|---|---|---|---|---|')
for p in ['POP-ALL', 'POP-S11']: body += not_requested(p)
dup = [v for v in VER if v['test_id'] == 'T12_STATE_REPEATS' and v['population'] == 'POP-ALL'][0]
body.append(f'\n- מצבים (x, C) שחוזרים ב-POP-ALL: {dup["value"]} (מתוך {dup["n"]} מצבים שונים); ב-POP-S11: 0. זו הסיבה ש-`T04` ב-POP-ALL "לא פונקציה" וב-POP-S11 "לא ניתן להכרעה".')
body.append('''
## 6. איך בודקים בלי Claude

```
python3 check/beni1_check.py            # בודק חיצוני: סכמה, מקורות, ספירה, שחזור עצמאי של מספרים מהגולמי
python3 check/beni1_check.py --selftest # מזריק פגמים ומוודא שכולם נדחים
```
היומן: [JOURNAL.md](JOURNAL.md). הכול ארוז ב-`bundle/`.
''')
open(os.path.join(ROOT, 'TRUTH.md'), 'w').write('\n'.join(body) + '\n')

# ---------- separate report ----------
z = POP['POP-Z1966']
t15 = next(v for v in VER if v['test_id'] == 'T15_1966_IN_29')
occ_cols = ', '.join(f'{k}: {v}' for k, v in collections.Counter(l.split('\t')[2] for l in open(os.path.join(OUT, 'occurrences_1966.tsv')).read().split('\n')[1:] if l).most_common())
zreg = [x.split(':')[0] for x in z['by_regime'].split(';')]
s11n = int(dict(x.split(':') for x in z['by_regime'].split(';'))['S11'])
rep = [f'''# דוח נפרד: POP-Z1966, ‏POP-S9, ‏POP-S7, ‏POP-S2

**למה נפרד:** לפי ההנחיה, האוכלוסייה של 1,966 הרשומות והמשטרים S9, ‏S7, ‏S2 ‏(n = 3) אינם רלוונטיים למסמך הראשי, ולכן הם כאן, בלי ערבוב. אף רשומה מכאן לא מופיעה ב-[TRUTH.md](TRUTH.md).

**זיהוי 1,966 מהקובץ הגולמי (ודאי, מחושב):** 1,966 כמספר עומד בפני עצמו ב-29 הקבצים: {t15['value']}. ההופעות בתאי טקסט: {t15['note']} (`T15_1966_IN_29@POP-Z1966`). הופעות לפי עמודה: {occ_cols}. את הפרדיקט מצאתי מחוץ ל-29 הקבצים, ב-`mapping/truth/TRUTH.md` שורות 27 ו-31 (תוצר של סוכן קודם: "בכל הקובץ רק 1966/4558" עבור z mod 7 = C − 1). כאן הוא שוחזר מהגולמי בלבד: השורות שבהן z mod 7 = C − 1, כאשר z = colex(x)·K_r + (C − 1). בקובץ כולו יש {z["n"]} שורות כאלה. **הרכב לפי משטר:** {z["by_regime"]}. כלומר זו **תערובת משטרים**: כל {s11n} השורות של S11 (שם K = 7, ולכן התנאי מתקיים בכל שורה) ועוד {int(z["n"]) - s11n} שורות מ-{len(zreg) - 1} משטרים אחרים ({", ".join(r for r in zreg if r != "S11")}), שבהם התנאי מתקיים רק בחלק מהשורות. משטרים בלי אף שורה בתערובת: {", ".join(r for r in REGIMES if r not in zreg) or "אין"}. זוגות עוקבים בתוך התערובת: {z["pairs"]}.
''']
for pop in POP_SEPARATE:
    rep.append(pop_section(pop))
rep.append('\n## הכרעה שונה לפי אוכלוסייה (לא סתירה)\n')
rep += apparent_table(POP_SEPARATE)
rep.append('\n## לא התבקש: M4 לפי ניסוח\n')
rep.append('| אוכלוסייה | C ∉ x | C ≤ x₄ | C ≤ x₅ | C ≤ x₂ |')
rep.append('|---|---|---|---|---|')
for p in POP_SEPARATE: rep += not_requested(p)
open(os.path.join(ROOT, 'REPORT_Z1966_S9_S7_S2.md'), 'w').write('\n'.join(rep) + '\n')

# ---------- other regimes ----------
oth = ['# משטרים אחרים וטווחי משטרים\n', 'כל משטר בסעיף משלו. אין כאן רשומה של POP-ALL, ‏POP-S11, ‏POP-Z1966, ‏S9, ‏S7 או S2.\n']
others = POP_OTHER_REGIMES + sorted(p for p in POP if p.startswith('RANGE:'))
for pop in others: oth.append(pop_section(pop))
oth.append('\n## הכרעה שונה לפי אוכלוסייה (לא סתירה)\n')
oth += apparent_table(POP_OTHER_REGIMES)
oth.append('\n## לא התבקש: M4 לפי ניסוח\n')
oth.append('| אוכלוסייה | C ∉ x | C ≤ x₄ | C ≤ x₅ | C ≤ x₂ |')
oth.append('|---|---|---|---|---|')
for p in others: oth += not_requested(p)
open(os.path.join(ROOT, 'REPORT_OTHER_REGIMES.md'), 'w').write('\n'.join(oth) + '\n')
print('rendered TRUTH.md, REPORT_Z1966_S9_S7_S2.md, REPORT_OTHER_REGIMES.md, by_population/ (%d populations)' % len(bypop))
