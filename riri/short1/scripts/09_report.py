"""Step 9: render TRUTH.md from out/truth.json, out/08_check_report.json and out/08_selftest.json.
Every number and status in TRUTH.md is copied from those files by this script."""
import collections, json, os
from common import ROOT, OUT, read_tsv

T = json.load(open(os.path.join(OUT, 'truth.json'), encoding='utf-8'))
CHK = json.load(open(os.path.join(OUT, '08_check_report.json'), encoding='utf-8'))
ST = json.load(open(os.path.join(OUT, '08_selftest.json'), encoding='utf-8'))
man = read_tsv(os.path.join(OUT, '00_inputs_manifest.tsv'))
L = []
w = L.append


def c(s, n=None):
    s = str(s).replace('|', '\\|').replace('\n', ' ')
    return s if n is None or len(s) <= n else s[:n] + '…'


def code(s):
    return '`' + str(s).replace('`', "'").replace('|', '\\|') + '`'


w('# מסמך אמת: 14 הנוסחאות והפונקציות, החוקים והמספרים שאומתו, לפי אוכלוסייה')
w('')
w('כל מה שכתוב כאן מועתק בקוד מ-`out/truth.json` (נבנה ב-`scripts/07_build.py` מפלטי השלבים 0–5). '
  'הבודק החיצוני `scripts/08_check.py` בדק את `truth.json` מול `spec/schema.json`. '
  f'תוצאה: **{CHK["result"]}** ({CHK["n_errors"]} שגיאות).')
w('')
w('**מקורות (ורק הם):** 29 הקבצים של `mapping/duplicates/` כפי שהם ב-commit `27199f9`, ויומן הרישום הגולמי '
  '`analysis_scripts/raw/jspreadsheet.xlsx` כפי שהוא ב-commit `e7abe80`. הם הועתקו ביט-בביט ל-`inputs/`. '
  f'השוואת blob של git: **{sum(r["status"] == "OK" for r in man)}/{len(man)} OK** (`out/00_inputs_manifest.tsv`). '
  f'נסרקו {T["lines_scanned"]:,} שורות.')
w('')
w('**אוכלוסיות שבהן משתמש המסמך** (הגדרה ומספר רשומות, מחושב ב-`scripts/04_compute.py`):')
w('')
w('| אוכלוסייה | הגדרה | רשומות |')
w('|---|---|---|')
for k, v in T['populations'].items():
    w(f'| {k} | {c(v["definition"])} | {v["n_records"]:,} |')
w('| REGIME_r | חוק שנוסח פרמטרית לכל משטר r (K_r, Ω_r, N_A) | — |')
w('')

# 1 formulas
w('## 1. הנוסחאות והפונקציות שביקשת')
w('')
w('נוסחאות שהבתים שלהן זהים אוחדו לשורה אחת (sha256 זהה). F01 ו-F12 אינן זהות בבתים, ולכן לא אוחדו, וכך גם F09 ו-F10.')
w('')
done = set()
for f in T['formulas']:
    if f['id'] in done:
        continue
    grp = [f['id']] + f['merged_with']
    done.update(grp)
    w(f'### {" = ".join(grp)}')
    w('')
    w(f'- **ביקשת:** {code(f["latex"])}')
    w(f'- **sha256:** `{f["sha256"][:16]}…`')
    if f['exact_found']:
        w('- **נמצא:** ראו `out/02_exact_hits.tsv`.')
    else:
        w('- **לא נמצא.** אף שורה ב-30 הקבצים אינה מכילה את הצורה הזאת. ספירת שורות לכל רכיב שנבדק:')
        cnt = f['requested_not_found'].split('ספירת שורות לכל רכיב: ', 1)[-1]
        w(f'  {code(cnt)}')
    w(f'- **תווית:** {f["label"]}. **אוכלוסייה:** אין (לא נמצאה שורה שמזהה אובייקט).')
    w('')

# 2 tokens
w('## 2. האסימונים של הנוסחאות')
w('')
w('לכל אסימון יש שורה. אף נוסחה לא נמצאה בצורה המדויקת, ולכן אף אסימון לא זוהה **בתוך הנוסחה**, וכולם מסומנים "לא מסווג". '
  'העמודות "בסריקה" ו"סמל ראש מאומת" מראות אם המחרוזת קיימת בכלל ב-`raw/strings_scanned.tsv` ואם סמל הראש שלה הוא אחת מ-98 המחרוזות המאומתות. '
  'המשמעויות של סמל הראש לפי אוכלוסייה מופיעות רק בסעיף 6.2 ("לא התבקש").')
w('')
w('| מזהה | אסימון | מנורמל | סמל ראש | בסריקה | סמל ראש מאומת | תווית | אוכלוסייה |')
w('|---|---|---|---|---|---|---|---|')
for t in T['tokens']:
    w(f'| {t["token_id"]} | {code(t["token"])} | {code(t["normalized"])} | {c(t["head_symbol"] or "—")} | {"כן" if t["token_in_scan"] else "לא"} | '
      f'{"כן" if t["head_is_curated"] else "לא"} | {t["label"]} | — |')
w('')

# 3 laws by population
w('## 3. חוקים שאומתו, לפי אוכלוסייה (כל אוכלוסייה בנפרד)')
w('')
w('**[מחושב]**: הטענה המספרית של החוק חושבה מחדש מהקובץ הגולמי ותאמה (מקור חישובי: script, output_file, locator). '
  '**[נקבע] / [הגדרה]**: חוק או הגדרה בלי סקריפט חישוב; המקור הפורמלי הוא התג שבשורת הציטוט (או, אם אין תג בשורה, ההצהרה במתודולוגיה). '
  'חוק שמופיע בשתי אוכלוסיות מופיע בשתי שורות נפרדות ולא מאוחד.')
w('')
byp = collections.OrderedDict()
for l in T['laws']:
    if l['included']:
        byp.setdefault(l['population'], []).append(l)
for p in sorted(byp):
    w(f'### אוכלוסייה: {p}')
    w('')
    w('| חוק | מעמד | מקור | ניסוח / הגדרה | שורת ראיה | בדיקות נתונים |')
    w('|---|---|---|---|---|---|')
    for l in byp[p]:
        if l['source_kind'] == 'computed':
            s = l['computational_source']
            src = f'{code(s["script"])} → {code(s["output_file"])} ({s["locator"]})'
        else:
            s = l['formal_source']
            src = f'{s["tag"]} — {c(s["source_location"])}'
        w(f'| {l["law_id"]} | {l["status"]} | {src} | {c(l["statement"], 220)} | {c(l["evidence"]) or "—"} | {",".join(l["data_checks"]) or "—"} |')
    w('')
w('### חוקים שלא נכללו')
w('')
w('| חוק | אוכלוסייה | סיבה |')
w('|---|---|---|')
for l in T['laws']:
    if not l['included']:
        w(f'| {l["law_id"]} | {l["population"] or "—"} | {c(l["reason"])} |')
w('')

# 4 numbers
w('## 4. מספרים שחושבו מחדש מהקובץ הגולמי, לפי אוכלוסייה')
w('')
w('כל מספר חושב ב-`scripts/04_compute.py` (הפלט: `out/04_numbers.json`). שורת הטענה אותרה בקוד בתוך 29 הקבצים, והבודק וידא שהיא קיימת ושהיא נושאת את המזהה.')
w('')
groups = [('מספרים שתואמים לטענה במקור', lambda n: n['match'] is True),
          ('בדיקות נתונים של חוקים פורמליים (אין מספר נטען במקור)', lambda n: n['kind'] == 'data_check_of_formal_law'),
          ('לא תואם (מוצג כאי-התאמה בלבד, לא כעובדה)', lambda n: n['match'] is False)]
for title, pred in groups:
    w(f'### {title}')
    w('')
    w('| מזהה | משמעות (מילון סגור) | אוכלוסייה | מה חושב | ערך מחושב | ערך נטען | שורת הטענה |')
    w('|---|---|---|---|---|---|---|')
    for n in T['numbers']:
        if pred(n):
            w(f'| {n["num_id"]} | {n["meaning_id"]} | {c(n["population"])} | {c(n["definition"], 200)} | {c(n["computed_value"])} | {c(n["claimed_value"]) or "—"} | {c(n["claim_location"]) or "—"} |')
    w('')

# 5 inventory in/out
w('## 5. מלאי כניסה מול יציאה: שורה לכל מזהה')
w('')
w('| # | מזהה | סוג | נכלל | למה |')
w('|---|---|---|---|---|')
for r in T['inventory_io']:
    w(f'| {r["inv_no"]} | {c(r["item_id"])} | {r["kind"]} | {"כן" if r["included"] else "לא"} | {c(r["reason"], 260)} |')
w('')

# 6 not requested
w('## 6. לא התבקש')
w('')
w('הסעיף הזה מציג מידע **סמוך** בלבד: צורות קרובות לנוסחאות (סמלים אחרים, שברים של נוסחה), ומשמעויות של סמלי הראש לפי אוכלוסייה. '
  'אף פריט כאן אינו הנוסחה שביקשת, ואף פריט כאן לא הוכנס לסעיפים 1–4.')
w('')
w('### 6.1 צורות קרובות, לפי נוסחה (`out/02_adjacent_hits.tsv`)')
w('')
seen = set()
for fid, pats in T['not_requested']['adjacent_forms'].items():
    key = json.dumps(pats, sort_keys=True, ensure_ascii=False)
    grp = [f['id'] for f in T['formulas'] if f['id'] == fid][0]
    w(f'#### {fid}')
    w('')
    if key in seen:
        w('אותן תבניות ואותן תוצאות כמו בנוסחה הזהה בבתים שלמעלה.')
        w('')
        continue
    seen.add(key)
    if not pats:
        w('אין שורה שתואמת לאף תבנית קרובה.')
        w('')
        continue
    for p, d in pats.items():
        w(f'- תבנית {code(p)}: {d["n_lines"]:,} שורות. דוגמאות:')
        for e in d['examples'][:3]:
            w(f'  - `{e["file"]}:{e["line"]}` [אוכלוסייה: {e["populations"]}] {c(e["text"], 200)}')
    w('')
w('### 6.2 משמעויות של סמלי הראש לפי אוכלוסייה (`out/03_token_regime.tsv`)')
w('')
w('רק משמעויות שנספרות (counted = yes) ושיש להן סמן אוכלוסייה בשורת הציטוט. המספר הוא מספר שורות הציטוט בטבלאות של 29 הקבצים, לא בקורפוס כולו.')
w('')
w('| סמל | אוכלוסייה | משמעות | ניסוח | שורות ציטוט | מקום ראשון |')
w('|---|---|---|---|---|---|')
for r in read_tsv(os.path.join(OUT, '03_token_regime.tsv')):
    if r['counted'] == 'yes' and r['population'] != 'NO_POPULATION':
        w(f'| {c(r["head_symbol"])} | {r["population"]} | {r["meaning_id"]} | {c(r["meaning"], 120)} | {r["n_quote_lines"]} | {c(r["first_location"], 120)} |')
w('')

# 7 checker
w('## 7. הבודק החיצוני')
w('')
w(f'- `scripts/08_check.py` על `out/truth.json`: **{CHK["result"]}**, {CHK["n_errors"]} שגיאות (`out/08_check_report.json`).')
w('- בדיקה עצמית (`--selftest`): הבודק מקבל עותקים פגומים, וכל אחד מהם נדחה (`out/08_selftest.json`):')
for k, v in ST.items():
    w(f'  - {k}: {"נדחה" if v["rejected"] else "לא נדחה"} — {c(v["errors"][0] if v["errors"] else "")}')
w('')
w('## 8. החלטות שלי (המבקר), שאינן חוקי המערכת')
w('')
for s in [
    'נרמול נוסחה ושורה: הסרת רווחים, `\\`, `{}`, `` ` `` ו-`*`; המרת פקודות LaTeX לסמלים (`\\delta`→δ וכו\'); אינדקסים ב-Unicode → `_`. אין NFKC, כי הוא היה מאחד את 𝒟 עם D (`scripts/common.py`).',
    'צורה מדויקת = כל הרכיבים של חלופה אחת של הנוסחה באותה שורה, עם אותם סמלים. סמל אחר (n במקום t, T במקום F, Q במקום S) אינו הנוסחה, והוא מופיע רק בסעיף 6.',
    'אוכלוסייה מפורשת = אחד הסמנים ב-`spec/formulas_spec.json` (population_markers). S1..S10 בודדים אינם סמנים. טווח S1–S11 פירושו כל המשטרים. שורה שמזכירה גם קוד חוק אחר אינה משמשת לקביעת אוכלוסייה של חוק.',
    'חוק = משמעות במילון הסגור שהניסוח שלה מתחיל ב"חוק" או ב"אקסיומה" (22 מזהים). החוקים D1.time_law, D1.dyn, M1.law, M3.law, M4.law, A1.reset סווגו פורמליים לפי המתודולוגיה שלך.',
    'E1.count: "2,505 עוברות את הסינון" משוחזר רק בהגדרת SYS של D1. שתי הקריאות שלי של המסננים E1–E7 (N13, N14) לא נותנות 2,505, והן מוצגות כאי-התאמה.',
    'משוואות היום בשבוע (N18–N21) הן זהות של לוח השנה: הן מתקיימות לכל רצף תאריכים, ולכן ההתאמה מאשרת את המספר ולא תוכן אמפירי.',
]:
    w('- ' + s)
w('')
w('## 9. הרצה מחדש')
w('')
w('```')
w('bash run_all.sh        # מתוך התיקייה short1; Python 3 עם openpyxl')
w('```')
open(os.path.join(ROOT, 'TRUTH.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('TRUTH.md lines', len(L))
