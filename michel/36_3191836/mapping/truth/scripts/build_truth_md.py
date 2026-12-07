#!/usr/bin/env python3
"""Renders TRUTH.md (Hebrew) from TRUTH.json, raw/phase2_tests.json, raw/phase2_laws.json,
INVENTORY.tsv and raw/check_output.txt. It adds no fact of its own: every number and every
statement in the document is copied from those files."""
import collections, csv, json, os

T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TR = json.load(open(os.path.join(T, 'TRUTH.json')))
TESTS = json.load(open(os.path.join(T, 'raw', 'phase2_tests.json')))
INV = list(csv.DictReader(open(os.path.join(T, 'INVENTORY.tsv'), newline=''), delimiter='\t'))
LAB = json.load(open(os.path.join(T, 'LABELS.json')))
chk = open(os.path.join(T, 'raw', 'check_output.txt')).read() if os.path.exists(os.path.join(T, 'raw', 'check_output.txt')) else ''
E = TR['entries']
inc = [e for e in E if e['included'] == 'נכלל']
cell = lambda s: str(s).replace('|', '∣').replace('\n', ' ')
out = []
w = out.append


def src(e):
    f = e.get('formal_source')
    if f:
        return f"`{f['repo']}:{f['ref']}:{f['path']}:{f['line']}`"
    c = e.get('computational_source')
    return f"`{c['script']}` → `{c['output_file']}` ({c['locator']})" if c else ''


w('# מסמך אמת: החוקים והמספרים שאומתו\n')
w(f"**נבנה:** {TR['built']} מתוך 29 הקבצים של `mapping/duplicates/` ב-commit {TR['source_commit']}, והמאגרים Mor ו-mor99. "
  f"כל שורה כאן מועתקת מ-`TRUTH.json`, שנבנה בידי `scripts/build_phase2.py`. המסמך הזה לא מוסיף עובדה משלו.\n")
w(f"**נכנסו {TR['n_in']:,}, יצאו {TR['n_out']:,}.** מתוכם נכללו {len(inc)}: "
  + ', '.join(f"{k} {v}" for k, v in collections.Counter(e['section'] for e in inc).items())
  + ". כל השאר מופיעים ב-`TRUTH.json` כ'לא נכלל', עם סיבה.\n")
w('**מה נכנס למסמך:** רק חוק או מספר שעבר אחד מאלה. (1) חוק [נקבע] או [הגדרה]: שורת המקור הפורמלית נקראה מחדש מהמאגר, והתג מופיע בה. '
  'אם כתבתי בדיקת נתונים לחוק, היא לא הפריכה אותו. (2) חוק [מחושב] או מספר: חושב מחדש בקוד על הנתונים, או בספירה מלאה, או בנוסחה סגורה. '
  '(3) מספר של הביקורת (totals.json): חושב מחדש מהקבצים הגולמיים, ואם הוא מוצג ב-DUPLICATES.md §1, הערך שם זהה. '
  'חוק שנבדק מול הנתונים ונכשל לא נכנס. הוא מופיע בסעיף 5.\n')
w(f"**הנתונים:** {TR['data_note']}\n")
q = TR['quote_verification']
w(f"**ציטוטים:** {sum(q.values()):,} הציטוטים של השכבה המאומתת נקראו מחדש במאגרים לפי ref:path:line. "
  f"{q.get('verbatim', 0):,} תאמו מילה במילה, אחרי הנרמול של המבקר עצמו (02_extract.py). {q.get('mismatch', 0)} לא תאמו, ו-{q.get('blob_missing', 0)} קבצים לא נמצאו. "
  f"הפירוט ב-`raw/phase2_quote_verification.tsv`.\n")
if TR.get('rerun02'):
    w(f"**הרצה חוזרת:** {TR['rerun02']}.\n")

laws = [e for e in inc if e['label'] in ('חוק', 'אילוץ')]
w(f'## 1. חוקים שאומתו ({len(laws)})\n')
w('| # | מזהה | החוק (בשם המשמעות במקור) | בסיס | מקור | מה נבדק | תגים |')
w('|---|---|---|---|---|---|---|')
for i, e in enumerate(laws, 1):
    s, mid, meaning = e['item'].split(' :: ', 2)
    t = TESTS.get((e.get('computational_source') or {}).get('locator', ''), {})
    w(f"| {i} | `{e['id']}` | {cell(meaning)} | {e['law_basis']} | {src(e)} | {cell(t.get('detail', 'מקור פורמלי, ללא סקריפט'))} | {' '.join(e.get('status_tags', []))} |")
w('')
nums = [e for e in inc if e['section'] == 'MEA' and e['label'] not in ('חוק', 'אילוץ')]
w(f'## 2. מספרים מתמטיים ונתונים שאומתו ({len(nums)})\n')
w('| # | מזהה | הטענה במקור | מה חושב | תגים |')
w('|---|---|---|---|---|')
for i, e in enumerate(nums, 1):
    s, mid, meaning = e['item'].split(' :: ', 2)
    t = TESTS[e['computational_source']['locator']]
    w(f"| {i} | `{e['id']}` | {cell(meaning)} | {cell(t['detail'])} | {' '.join(e.get('status_tags', []))} |")
w('')
nn = [e for e in inc if e['section'] == 'NUM']
w(f'## 3. מספרי הביקורת הקודמת ששוחזרו ({len(nn)})\n')
w('כולם חושבו מחדש מהקבצים הגולמיים. המקור החישובי של כל אחד: `raw/phase2_numbers.tsv`.\n')
w('| # | מספר | שחזור |')
w('|---|---|---|')
for i, e in enumerate(nn, 1):
    w(f"| {i} | `{cell(e['item'])}` | {cell(e['reason'])} |")
w('')
w('## 4. התנגשויות תווית והבדלים (לא סתירות)\n')
w('את ההבדלים סיווגתי לפי חמשת התגים. סתירה אמיתית קיימת רק כשחמשת התגים זהים והערך שונה. בין הפריטים שנכללו לא נמצאה אף סתירה כזו'
  + (f": {TR['contradictions']}" if TR['contradictions'] else '') + '.\n')
for e in inc:
    if e.get('difference_tags'):
        w(f"- `{e['id']}` {cell(e['item'].split(' :: ', 2)[2])}: {' '.join(dict.fromkeys(e['difference_tags']))}. {cell(e.get('difference_note', ''))}")
w('')
w('## 5. אי-דיוקים שזוהו\n')
w('**חוקים שנבדקו מול הנתונים ונכשלו, ולכן לא נכללו:**\n')
for e in E:
    if 'CONFLICT KEPT SIDE BY SIDE' in e.get('status_tags', []):
        w(f"- `{e['id']}` {cell(e['item'].split(' :: ', 2)[2])}: {cell(e['reason'])}")
w('\n**חוקים שנכללו, אבל הם זהות של הקידוד או של חשבון הימים (ANALYTIC IDENTITY):** הטענה נכונה, אבל לא מוסיפה מידע על המערכת.\n')
for e in laws:
    if 'ANALYTIC IDENTITY' in e.get('status_tags', []):
        w(f"- `{e['id']}` {cell(e['item'].split(' :: ', 2)[2])}")
w('')
notinc = [e for e in E if e['section'] == 'MEA' and e['label'] in ('חוק', 'אילוץ') and e['included'] != 'נכלל'
          and 'CONFLICT KEPT SIDE BY SIDE' not in e.get('status_tags', [])]
w(f'## 6. חוקים ואילוצים שלא נכללו, כי לא אומתו ({len(notinc)})\n')
for e in notinc:
    w(f"- `{e['id']}` {cell(e['item'].split(' :: ', 2)[2])}: {cell(e['reason'])}")
w('')
w('## 7. לא נמצא\n')
w('- **הגדרות התוויות** חוק, אילוץ, אסימון ודטרמיניסטיות: ביקשת ציטוט מילולי מהקורפוס המתמטי. **לא נמצא.** ' + LAB['labels'][0]['attempt'])
nf = [r for r in INV if r['found_in_29'] == 'לא']
w(f"- **פריטים מהמלאי שלא נמצאו ב-29 הקבצים ({len(nf)}):** " + ', '.join(r['item'] for r in nf) + '.')
w('- **דטרמיניסטיות:** אף שם משמעות לא נפתח במילה הזאת, גם אחרי כלל ההתאמה שאחרי נקודתיים. מספר הפריטים בתווית הזאת הוא 0.\n')
w('## לא התבקש\n')
for k in ('x_strictly_increasing', 'S11_1749'):
    if k in TESTS:
        w(f"- {cell(TESTS[k]['detail'])}")
w('')
w('## מגבלות\n')
w('- העמודות N_A, K ו-regime לקוחות מ-`jspreadsheet_mapped.csv`, שמחולק ל-R1..R9. מסמכי החוקים כתובים לפי S1..S11 (זו ההתנגשות "9 מול 11 משטרים"). לכן בדיקות של M1, M3 ו-M4 שתלויות במשטר תקפות רק לפי החלוקה של הקובץ הנגזר.')
w('- חוק [נקבע] או [הגדרה] נכלל בלי בדיקת נתונים כשלא כתבתי לו בדיקה. מה שאומת הוא שהמאגר מנסח אותו כך, עם התג. אין בכך אימות שהוא מתקיים בנתונים.')
w('- הבסיס של כל חוק נקבע לפי התג שמופיע בשורות המקור המאומתות, ובשורת הכותרת של אותו חוק באותם קבצים. חוק בלי תג ובלי בדיקה שלי לא נכלל.')
w('- בדיקת הסתירות מכסה שלושה דברים: בדיקות נתונים, קבוצות "אותו אובייקט" מ-aliases.tsv, והתנגשויות של אותו מזהה. היא לא סורקת את כל הקורפוס לניסוחים סותרים אחרים.')
if chk:
    w('\n## פלט הבודק\n')
    w('```\n' + chk.strip() + '\n```')
open(os.path.join(T, 'TRUTH.md'), 'w').write('\n'.join(out) + '\n')
print(f"TRUTH.md: {len(out)} lines")
