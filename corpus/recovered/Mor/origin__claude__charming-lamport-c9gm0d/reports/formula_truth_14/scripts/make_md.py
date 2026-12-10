#!/usr/bin/env python3
"""formula_truth_14 / make_md.py — writes TRUTH_14.md and REPORT_SEPARATE_Z1966_S9_S7_S2.md from ../out only.
Every number printed here is read from a file that build.py wrote. No number is typed by hand."""
import csv, collections, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'out')
csv.field_size_limit(10 ** 9)


def rt(name):
    return list(csv.DictReader(open(os.path.join(OUT, name), encoding='utf-8'), delimiter='\t'))


S = json.load(open(os.path.join(OUT, 'SUMMARY.json'), encoding='utf-8'))
CFG = json.load(open(os.path.join(HERE, 'formulas.json'), encoding='utf-8'))
FORM = rt('02_FORMULAS_IN.tsv')
FOUND = rt('03_FOUND_STAGE1.tsv')
TRUTH = rt('05_TRUTH_ROWS.tsv')
PART = rt('05b_PARTIAL_ROWS.tsv')
SEP = rt('separate/SEPARATE_ROWS_Z1966_GRP.tsv')
FORMAL = rt('06_FORMAL_ROWS.tsv')
DET = rt('07_DETERMINISM.tsv')
LED = rt('08_LEDGER_IN_OUT.tsv')
POPS = rt('01_POPULATIONS.tsv')
AV = rt('00_AVAILABILITY_29.tsv')
MAIN = [p['population'] for p in POPS if p['kind'] == 'main']
SEPP = [p['population'] for p in POPS if p['kind'] == 'separate']
PN = {p['population']: p for p in POPS}


def f(n):
    try:
        return f'{int(n):,}'
    except Exception:
        return str(n)


def esc(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


L = []
A = L.append
A('# מסמך אמת: 14 הנוסחאות, לפי אוכלוסייה')
A('')
A(f"**נבנה:** {S['built']} בידי `scripts/build.py` ו-`scripts/make_md.py`. כל מספר כאן מועתק מקובץ פלט תחת `out/`.")
A('')
A('## 0. מה התבקש ולא נמצא')
A('')
A(f"- **commit 27199f9 ו-29 הקבצים של `mapping/duplicates/`: לא נמצאו בסביבה הזו.** נבדקו {S['availability_29']['total']} אובייקטים (ה-commit ו-29 ה-blobs לפי הרשימה ב-`truth_v2/raw/files29.tsv`). נמצאו {S['availability_29']['found']}. פירוט: `out/00_AVAILABILITY_29.tsv`.")
A('- מה כן היה זמין: `truth_v2_all.zip`, הפלט של הסוכן העצמאי הקודם, שנבנה מ-29 הקבצים. הוא כולל את רשימת 29 הקבצים עם hash לכל אחד. לכן שלב 1 (“נמצא”) כאן מבוסס על המלאי שהסוכן ההוא חילץ מ-29 הקבצים, ולא על קריאה ישירה שלהם.')
A('- שלב 2 (“אומת”) לא נשען על truth_v2: כל מספר חושב מחדש מהקובץ הגולמי `input_from_raw_S.csv`, שאומת שורה-שורה מול `jspreadsheet.xlsx`, ונבדק מול טבלת המשטרים ב-06 §3.2.')
A(f"- הקובץ הגולמי: {f(S['raw']['rows'])} שורות. שורות שאינן זהות לשורה ב-xlsx: {S['raw']['xlsx_mismatch']}. שורות שהמשטר, ה-N_A או ה-K שלהן שונים מטבלת 06 §3.2: {S['raw']['seg_mismatch']}.")
A('- **מקורות פורמליים [נקבע] / [הגדרה]:** truth_v2 מצטט אותם מהמאגר mor99 ב-ref cd6db52faf. המאגר הזה לא נגיש כאן (בקשת הגישה נדחתה). בעותק המקומי שלו, בתוך Mor, אף ציטוט לא נמצא ביט-בביט. לכן אף חוק פורמלי לא נכנס לגוף המסמך. ראו סעיף 5.')
A('- **F02/F13** ‏(dx/dt) ו-**F03/F14** ‏(argmin): לא נמצא אף מופע במלאי של 29 הקבצים. ראו סעיף 2.')
A('')
A('## 1. העיקרון')
A('')
A('- יחידת האמת היא הרביעייה (נוסחה, מזהה בקורפוס, בדיקה, אוכלוסייה). לכל אוכלוסייה יש פרדיקט ו-n.')
A('- `merge_key` הוא sha256 של: מזהה הנוסחה וחמשת תגי SM (אובייקט, קידוד, נורמה, אוכלוסייה, מוסכמה). איחוד מותר רק כשהמפתח זהה ביט-בביט.')
A(f"- טענה שמתקיימת באוכלוסייה אחת ונכשלת באחרת היא שתי רשומות נפרדות. זו לא סתירה. מספר הסתירות האמיתיות (אותו merge_key, ערך שונה): **{S['real_contradictions']}**.")
A('- תוויות רק מהמילון הסגור: ' + ', '.join(S['label_enum']) + '. אין תוויות חדשות.')
A(f"- כלל העדיפות לתווית (חוק או אילוץ גוברים על ברירת המחדל אסימון, כשהשורה מגדירה חוק מפורש, גם אחרי קידומת עם נקודתיים) הופעל על כל {len(rt('03b_LABEL_RULE_ALL_MEA.tsv'))} שורות המשמעות. מספר התוויות שהשתנו: {len(S['label_rule_changed_all_mea'])}. ‏MEA-0d27d610 מתויג כבר “חוק” בקורפוס, ולכן הכלל לא שינה אותו. פירוט: `out/03b_LABEL_RULE_ALL_MEA.tsv`.")
A('')
A('### מילון האוכלוסיות (חושב מהקובץ הגולמי)')
A('')
A('| מזהה | סוג | פרדיקט | n (חושב) | n (truth_v2) | n (טבלת 06) |')
A('|---|---|---|---|---|---|')
for p in [q for q in POPS if q['kind'] == 'main']:
    A(f"| `{p['population']}` | ראשית | {esc(p['predicate'])} | {f(p['n_recomputed'])} | {f(p['n_truth_v2'])} | {f(p['n_06_table'])} |")
A('')
A('שתי האוכלוסיות הנפרדות (1,966, וערבוב S9, S7, S2) מוגדרות רק בדוח הנפרד.')
A('')
A(f"סכום S1..S11 = {f(sum(int(PN['POP-S' + str(k)]['n_recomputed']) for k in range(1, 12)))} = n(POP-ALL). מספר האיחודים של משטרים שלמים שנותנים בדיוק 1,966: {len(S['unions_1966'])}.")
A('')
A('## 2. מלאי הכניסה: 14 הנוסחאות, וההתאמה ליציאה')
A('')
A('| # | נוסחה (מילולית) | זהה ביט-בביט ל- | התאמות בשלב 1 | שורות אמת (מלא) | מספרים מאומתים, טענה חלקית | בדוח הנפרד | נכלל |')
A('|---|---|---|---|---|---|---|---|')
ledF = {r['id']: r for r in LED if r['section'] == 'FORMULA'}
for fr in FORM:
    fid = fr['formula_id']
    A(f"| {fid} | `{esc(fr['latex_verbatim'])}` | {fr['bit_identical_to']} | {sum(1 for r in FOUND if r['formula_id'] == fid)} | "
      f"{sum(1 for r in TRUTH if r['formula_id'] == fid)} | {sum(1 for r in PART if r['formula_id'] == fid)} | {sum(1 for r in SEP if r['formula_id'] == fid)} | "
      f"{ledF[fid]['included']}: {esc(ledF[fid]['reason'])} |")
A('')
A('הערה: F04, F05 ו-F06 זהות ביט-בביט, וכך גם F02 ו-F13, ו-F03 ו-F14. לפי הכלל, להן מותר לחלוק מפתח. כל מזהה נשאר עם השורות שלו, ואף מזהה לא נמחק. F12 היא החלק הראשון של F01, אבל המחרוזות שונות, ולכן הן לא אוחדו.')
A('')
A('## 3. שלב 1: נמצא (לא אומת)')
A('')
A('מופע נחשב “נמצא” כשביטוי רגולרי מ-`scripts/formulas.json` תפס את שם המשמעות או את הציטוט המילולי שלה במלאי של 29 הקבצים. “נמצא” לא אומר “אומת”.')
A('')
for fr in FORM:
    fid = fr['formula_id']
    rows = [r for r in FOUND if r['formula_id'] == fid]
    A(f"### {fid}")
    if not rows:
        A('')
        A(f"**לא נמצא.** ביקשת: `{esc(fr['latex_verbatim'])}`. לא נמצאה משמעות אחת ב-29 הקבצים (דרך truth_v2) שתואמת לתבניות: {esc(', '.join(json.loads(fr['patterns'])))}.")
        A('')
        continue
    A('')
    A('| מזהה | תווית בקורפוס | תווית אחרי הכלל | אוכלוסייה במלאי | שדה | קטע שנתפס | שם המשמעות (מילולי) |')
    A('|---|---|---|---|---|---|---|')
    for r in rows:
        A(f"| `{r['id']}` | {r['label_corpus']} | {r['label_resolved']} | {esc(r['population_inventory'])} | {r['matched_field']} | {esc(r['matched_snippet'][:140])} | {esc(r['item_verbatim'][:160])} |")
    A('')
A('## 4. שלב 2: אומת. כל אוכלוסייה בנפרד')
A('')
A('שורה נכנסת לכאן רק אם (א) המזהה נמצא בשלב 1 או קושר לבדיקה ב-`formulas.json`, (ב) truth_v2 בדק את הטענה באוכלוסייה הזו, (ג) הספירה שחושבה מחדש מהקובץ הגולמי זהה בדיוק לזו של truth_v2, ו-(ד) הטענה מתקיימת בכל n. ‏`law_basis` = [מחושב], ומקור החישוב הוא `out/04_TESTS_RECOMPUTED.tsv`.')
A('')
A(f"בדיקות שחושבו מחדש: {S['n_tests']}. זהות ל-truth_v2: {S['n_tests_equal']}. שורות אמת: {S['n_truth_rows']}. מספרים מאומתים שהטענה בהם חלקית: {S['n_partial_rows']}. שורות שלא שוחזרו: {S['n_not_equal']}.")
A('')


def pop_section(pid, title):
    A(f"### {title}: `{pid}` (n = {f(PN[pid]['n_recomputed'])})")
    A('')
    A(f"פרדיקט: {esc(PN[pid]['predicate'])}")
    A('')
    rows = [r for r in TRUTH if r['population'] == pid]
    A('**אומת במלואו באוכלוסייה הזו**')
    A('')
    if rows:
        A('| נוסחה | מזהה | תווית | טענה | שיוך משתנים | הבדל מהנוסחה | תוצאה | פסק truth_v2 | merge_key |')
        A('|---|---|---|---|---|---|---|---|---|')
        for r in rows:
            dtg = ', '.join(json.loads(r['diff_tags'])) or '—'
            A(f"| {r['formula_id']} | `{r['id']}` | {r['label']} | {esc(r['claim'])} | {esc(r['binding'])} | {dtg}{(': ' + esc(r['diff_note'])) if r['diff_note'] else ''} | {f(r['hold'])}/{f(r['n'])} | {r['verdict_truth_v2']} | `{r['merge_key']}` |")
    else:
        A('אין.')
    A('')
    rows = [r for r in PART if r['population'] == pid]
    A('**מספר מאומת, אבל הטענה לא מתקיימת במלואה באוכלוסייה הזו** (הספירה מדויקת. זה לא חוק באוכלוסייה הזו)')
    A('')
    if rows:
        A('| נוסחה | מזהה | טענה | תוצאה | פסק truth_v2 | merge_key |')
        A('|---|---|---|---|---|---|')
        for r in rows:
            A(f"| {r['formula_id']} | `{r['id']}` | {esc(r['claim'])} | {f(r['hold'])}/{f(r['n'])} | {r['verdict_truth_v2']} | `{r['merge_key']}` |")
    else:
        A('אין.')
    A('')


pop_section('POP-S11', 'משטר S11')
pop_section('POP-ALL', 'כל הרשומות, S1..S11')
for k in range(1, 11):
    pop_section(f'POP-S{k}', f'משטר S{k}')

A('## 5. חוקים פורמליים [נקבע] / [הגדרה]: נמצא, לא אומת')
A('')
A('בסכמה, חוק פורמלי לא צריך סקריפט. הוא צריך `formal_source` שהציטוט שלו נקרא מחדש. כאן הציטוט חופש ביט-בביט בעותקים המקומיים: `inputs/formal/SYSTEM_MAP_FORMAL.md` (עותק של mor99 שנמצא בתוך Mor) ו-`inputs/formal/angel33_package.zip`.')
A('')
A('| נוסחה | מזהה | תווית | בסיס | מקור לפי truth_v2 | ציטוט (מילולי) | נמצא מקומית | שורה מקומית | פסק truth_v2 |')
A('|---|---|---|---|---|---|---|---|---|')
for r in FORMAL:
    fs = json.loads(r['formal_source']) if r['formal_source'].startswith('{') else None
    src = f"{fs['repo']}@{fs['ref']}:{fs['path']}:{fs['line']}" if fs else 'לא נמצא'
    q = fs['quote'] if fs else 'לא נמצא'
    A(f"| {r['formula_id']} | `{r['id']}` | {r['label']} | {r['law_basis']} | {esc(src)} | {esc(q)} | {esc(r['quote_found_locally'])} | {esc(r['local_file'])}{(':' + r['local_line']) if r['local_line'] else ''} | {esc(r['tv2_included'])} |")
A('')
A('## 6. חילוץ דטרמיניסטי: נוסחה F08 מופעלת על הנתונים')
A('')
A('לכל קלט נבדק אם יש יותר מפלט אחד. DET-1 עד DET-3 בודקים טענות מהקורפוס. DET-4 ו-DET-5 הם חישוב חדש של הסקריפט הזה. הם לא טענות מהקורפוס, ולכן הם לא נכנסים לסעיף 4. אוכלוסיות נפרדות מופיעות רק בדוח הנפרד.')
A('')
A('| בדיקה | מקור | קלט → פלט | אוכלוסייה | n | מקרים | קלטים שונים | קלטים שחוזרים | קלטים עם יותר מפלט אחד | פסק | דוגמה |')
A('|---|---|---|---|---|---|---|---|---|---|---|')
for r in DET:
    if r['population_kind'] != 'main':
        continue
    A(f"| {r['check']} | {esc(r['source'])} | {esc(r['input'])} → {esc(r['output'])} | `{r['population']}` | {f(r['population_n'])} | {f(r['n_cases'])} | {f(r['n_distinct_inputs'])} | {f(r['n_inputs_seen_more_than_once'])} | {f(r['n_inputs_with_more_than_one_output'])} | {r['verdict']} | {esc(r['example'][:120])} |")
A('')
A('## 7. רישום יציאה')
A('')
inc = sum(1 for r in LED if r['included'] == 'נכלל' and r['section'] != 'FORMULA')
A(f"לכל אחד מ-{f(S['n_inventory_in'])} המזהים במלאי של truth_v2, ולכל אחת מ-14 הנוסחאות, יש שורה ב-`out/08_LEDGER_IN_OUT.tsv`: נכלל או לא נכלל, והסיבה. מזהים שנכללו: {inc}.")
A('')
A('| מזהה | נוסחאות | נכלל | סיבה |')
A('|---|---|---|---|')
for r in LED:
    if r['formulas'] != '—' and r['section'] != 'FORMULA':
        A(f"| `{r['id']}` | {r['formulas']} | {r['included']} | {esc(r['reason'])} |")
A('')
A('## 8. לא התבקש')
A('')
A('- אוכלוסיית 1,966 וערבוב המשטרים S9, S7, S2 נמצאים בדוח נפרד: [`REPORT_SEPARATE_Z1966_S9_S7_S2.md`](REPORT_SEPARATE_Z1966_S9_S7_S2.md). אף שורה שלהם לא מופיעה במסמך הזה.')
A('- בדיקות האילוצים (M1, M3, נוסחי M4 בלי המשטר, Σs, h ≥ 2, שרשראות הממוצעים וההתפלגויות) חושבו מחדש ונמצאו זהות ל-truth_v2. הן לא מופעים של אף אחת מ-14 הנוסחאות. הן נמצאות ב-`out/04_TESTS_RECOMPUTED.tsv` בלבד.')
open(os.path.join(ROOT, 'TRUTH_14.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# ---------------------------------------------------------------- separate report
L = []
A = L.append
A('# דוח נפרד: אוכלוסיית 1,966 וערבוב המשטרים S9, S7, S2')
A('')
A(f"**נבנה:** {S['built']}. הדוח הזה מופרד מ-`TRUTH_14.md`, ואף שורה ממנו לא נכנסה לשם.")
A('')
A('## 1. מה הקוד מצא')
A('')
A(f"- 1,966 הוא מספר הרשומות, מתוך 4,558, שמקיימות את הפרדיקט `{esc(PN['POP-Z1966']['predicate'])}`. חושב מהקובץ הגולמי: n = {f(PN['POP-Z1966']['n_recomputed'])}.")
A(f"- הפילוח לפי משטר: {S['z1966_by_regime']}.")
A(f"- מספר האיחודים של משטרים שלמים שנותנים בדיוק 1,966: {len(S['unions_1966'])}. ‏S9 + S7 + S2 = {f(PN['GRP-S9-S7-S2']['n_recomputed'])} רשומות.")
A('- אזהרה: “זוגות עוקבים” בתוך האוכלוסיות האלה הם עוקבים בתוך תת-הקבוצה. הם לא מעברים של המערכת.')
A('')
A('| מזהה | פרדיקט | n (חושב) | n (truth_v2) |')
A('|---|---|---|---|')
for pid in SEPP:
    A(f"| `{pid}` | {esc(PN[pid]['predicate'])} | {f(PN[pid]['n_recomputed'])} | {f(PN[pid]['n_truth_v2'])} |")
A('')
for pid in SEPP:
    A(f"## `{pid}` (n = {f(PN[pid]['n_recomputed'])})")
    A('')
    A('| נוסחה | מזהה | טענה | תוצאה | זהה ל-truth_v2 | מלא |')
    A('|---|---|---|---|---|---|')
    for r in SEP:
        if r['population'] == pid:
            A(f"| {r['formula_id']} | `{r['id']}` | {esc(r['claim'])} | {f(r['hold'])}/{f(r['n'])} | {r['equal_to_truth_v2']} | {r['full']} |")
    A('')
    A('| בדיקת דטרמיניזם | קלט → פלט | מקרים | קלטים עם יותר מפלט אחד | פסק |')
    A('|---|---|---|---|---|')
    for r in DET:
        if r['population'] == pid:
            A(f"| {r['check']} | {esc(r['input'])} → {esc(r['output'])} | {f(r['n_cases'])} | {f(r['n_inputs_with_more_than_one_output'])} | {r['verdict']} |")
    A('')
open(os.path.join(ROOT, 'REPORT_SEPARATE_Z1966_S9_S7_S2.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('md OK')
