#!/usr/bin/env python3
"""Render TRUTH.md (main document: POP-ALL, POP-S11 and the regimes S1, S3, S4, S5, S6, S8, S10) and
REPORT_Z1966_S9_S7_S2.md (the separate report) from TRUTH.json. Every number is copied from TRUTH.json /
raw/verification.tsv; every quote is copied byte-for-byte (only '|' is escaped as '\\|' inside table cells)."""
import collections, csv, json, os

csv.field_size_limit(10 ** 9)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..'))
T = json.load(open(os.path.join(OUT, 'TRUTH.json')))
POPS = T['populations']
E = T['entries']
VER = list(csv.DictReader(open(os.path.join(OUT, 'raw', 'verification.tsv'), newline=''), delimiter='\t'))
ACC = list(csv.DictReader(open(os.path.join(OUT, 'ACCOUNTING.tsv'), newline=''), delimiter='\t'))
MAIN = [p for p, v in POPS.items() if v['main_document']]
SEP = ['POP-Z1966', 'GRP-S9-S7-S2', 'POP-S9', 'POP-S7', 'POP-S2']


def cell(s):
    return str(s).replace('|', '\\|').replace('\n', ' ⏎ ')


def fmt_n(n):
    return f'{n:,}'


def vrow(check, variant, pop):
    for r in VER:
        if r['check'] == check and r['variant'] == variant and r['population'] == pop:
            return r


def pop_section(pop, L, level='##'):
    v = POPS[pop]
    L.append(f"{level} `{pop}` (n = {fmt_n(v['n'])})\n")
    L.append(f"פרדיקט: {v['predicate']}.\n")
    claims = [e for e in E if e['population'] == pop and e['claim_type'] == 'corpus claim' and e['bucket'] in ('MAIN', 'SEPARATE')]
    L.append(f"{level}# טענות מהקורפוס שאומתו באוכלוסייה הזו ({len(claims)})\n")
    for lab in ['חוק', 'אילוץ', 'אסימון', 'דטרמיניסטיות', 'לא מסווג']:
        grp = [e for e in claims if e['label'] == lab]
        if not grp:
            continue
        L.append(f"**תווית: {lab}** ({len(grp)})\n")
        L.append('| מזהה | תווית (כלל) | פריטים | מקור | ציטוט מילולי | מיקום ב-29 הקבצים | בסיס | צפוי לפי הטענה | חושב | פסק |')
        L.append('|---|---|---|---|---|---|---|---|---|---|')
        for e in grp:
            src = e['meaning_id'] and f"משמעות `{e['meaning_id']}`: {cell(e['meaning_verbatim'])}" or f"היגד `{e['statement_id'].split(';')[0]}`"
            basis = e['basis_tag'] + (f" ({e['computational_source']['output_file']} {e['computational_source']['locator']})" if e['basis'] == 'computed'
                                      else f" ({e['formal_source']['file_in_29']}:{e['formal_source']['line']})")
            L.append(f"| `{e['entry_id']}` | {e['label']} ({e['label_rule']}) | {','.join(map(str, e['items']))} | {src} | {cell(e['claim_quote_verbatim'])} | "
                     f"`{e['quote_where_in_29']}` | {basis} | {cell(e['expected'] or '—')} | {cell(e['computed_value'] or '—')} | {cell(e['verdict'])} |")
        L.append('')
    if not claims:
        L.append('אין טענה מהקורפוס שאוכלוסייתה המפורשת היא זו ושאומתה.')
    L.append('')
    det = [e for e in E if e['population'] == pop and e['claim_type'] != 'corpus claim']
    L.append(f"{level}# חילוץ דטרמיניסטי: האם המצב הבא הוא פונקציה (פריט 8), באוכלוסייה הזו בלבד ({len(det)})\n")
    L.append('תווית: דטרמיניסטיות (כלל computed). הניסוח בעמודה "בדיקה" הוא של הסקריפט, לא ציטוט מהקורפוס. "אין מפתח שחוזר" פירושו שהנתונים לא יכולים להפריך פונקציה, ולא שנמצאה פונקציה.\n')
    L.append('| מזהה | פריטים | בדיקה | תוצאה | פסק | עד ראשון | מקור חישובי |')
    L.append('|---|---|---|---|---|---|---|')
    for e in det:
        L.append(f"| `{e['entry_id']}` | {','.join(map(str, e['items']))} | {cell(e['variant'])} | {cell(e['computed_value'])} | {cell(e['verdict'])} | "
                 f"{cell(e.get('detail') or '—')} | {e['computational_source']['output_file']} {e['computational_source']['locator']} |")
    L.append('')
    nr = [vrow('C-WEEKDAY', 'φ_{n+1} ≡ φ_n + (t_{n+1} − t_n) (mod 7)', pop), vrow('C-DISTINCT-STATES', 's = (x, C)', pop),
          vrow('C-GAP-BY-WEEKDAY', 'grouped by φ of the earlier record (φ_n)', pop)]
    L.append(f"{level}# מספרים נלווים (מחושבים, לא טענה): " + '; '.join(f"{r['check']} [{cell(r['variant'])}] = {cell(r['value'])}" for r in nr if r) + '\n')


L = []
acc = T['accounting']
L.append('# מסמך אמת: 14 הנוסחאות, מופרד לפי אוכלוסייה\n')
L.append(f"**נבנה:** {T['built']} בידי `scripts/03_build.py` ו-`scripts/04_render.py`. מקורות: 29 הקבצים של `mapping/duplicates/` ב-commit 27199f9 "
         f"(נקראו מה-commit עצמו ונמצאו זהים בית בבית לעותק בתיקייה, `raw/files29.tsv`), והקובץ הגולמי `{T['raw_file']}` "
         "(המשטר של כל שורה אומת מול טבלת הגדרה 3.2 ב-`robot/06_LAWS_DEFINITIONS_S.md`, blob a565641e, 0 חריגות). כל מספר כאן הוא פלט של סקריפט.\n")
L.append("**העיקרון:** יחידת האמת היא זוג (טענה, אוכלוסייה). טענה נכנסת רק אם (1) הציטוט שלה נמצא ב-29 הקבצים (שלב 1, \"נמצא\"); (2) האוכלוסייה שלה מפורשת "
         "בציטוט (אסימון כמו S11 / 1,749 / 4,557, או תאריכי רשומות שנבדקו מול הקובץ הגולמי); (3) חישוב על הקובץ הגולמי **באותה אוכלוסייה** משחזר אותה (שלב 2, \"אומת\"), "
         "או שהציטוט נושא תג [הגדרה] / [נקבע]. \"נמצא\" אינו \"אומת\". איחוד רק על merge_key זהה בית בבית.\n")
L.append(f"**נכנסו {fmt_n(acc['n_in'])}, יצאו {fmt_n(acc['n_out'])}** (זוגות שלב 1 + היגדים שלב 1; כל אחד בדלי אחד בדיוק, `ACCOUNTING.tsv`). "
         f"סתירות אמיתיות (אותו merge_key, ערך שונה): **{len(T['real_contradictions'])}**.\n")
L.append("הדוח על אוכלוסיית 1,966 ועל המשטרים S9, S7, S2 (כולל S2 עם n = 3) והערבוב שלהם נמצא בקובץ נפרד: "
         "[`REPORT_Z1966_S9_S7_S2.md`](REPORT_Z1966_S9_S7_S2.md). אף שורה שלהם לא מופיעה במסמך הזה.\n")
L.append('## 0. מילון האוכלוסיות של המסמך הזה\n')
L.append('| מזהה | פרדיקט | n |')
L.append('|---|---|---|')
for p in MAIN:
    L.append(f"| `{p}` | {cell(POPS[p]['predicate'])} | {fmt_n(POPS[p]['n'])} |")
L.append(f"\nסכום S1..S11 = {fmt_n(sum(POPS['POP-S%d' % k]['n'] for k in range(1, 12)))} = n(`POP-ALL`). "
         "M4|S11 ו-M4|ALL הן שתי רשומות שונות, כי האוכלוסיות שונות; ראו §5.\n")
L.append('## 1. מלאי הכניסה: 14 הפריטים, שורה לכל מזהה\n')
L.append('המפתח הוא sha256 של הטקסט כפי שנכתב. פריטים 4, 5, 6 זהים בית בבית ולכן חולקים מפתח; כך גם 2 ו-13, וגם 3 ו-14. פריט 12 אינו זהה לפריט 1 '
         '(פריט 1 כולל גם את s\' = δ(s, σ)), ולכן הוא מפתח נפרד. החתימות (regex) של כל פריט: `INPUT_FORMULAS.json`.\n')
L.append('| # | הפריט (מילולי) | מפתח | זהה ל- | זוגות שכבה A | היגדים שכבה B | סטטוס | למה |')
L.append('|---|---|---|---|---|---|---|---|')
for it in T['items']:
    L.append(f"| {it['n']} | {cell(it['text'])} | `{it['key']}` | {','.join(map(str, it['same_key_as'])) or '—'} | {it['layerA_pairs']} | {it['layerB_statements']} | "
             f"**{it['status']}** | {cell(it['why'])} |")
L.append('')
for i, p in enumerate(MAIN, start=2):
    pop_section(p, L)
L.append('## 3. נמצא ולא אומת (לא נכלל כעובדה)\n')
bk = collections.Counter(r['bucket'].split(' ')[0] if not r['bucket'].startswith('FOUND_NOT_VERIFIED') else r['bucket'] for r in ACC)
L.append('| דלי | מספר |')
L.append('|---|---|')
for k, v in sorted(bk.items(), key=lambda kv: -kv[1]):
    L.append(f'| {cell(k)} | {fmt_n(v)} |')
L.append('\nהרשימה המלאה, עם ציטוט מילולי ומיקום לכל שורה: `ACCOUNTING.tsv`. UNSCOPED = לא נמצא אסימון אוכלוסייה בציטוט, ולכן אין לשורה תווית בתוקף כעובדה.\n')
L.append('## 4. לא נמצא\n')
for it in T['items']:
    if it['layerA_pairs'] + it['layerB_statements'] == 0:
        L.append(f"- **פריט {it['n']}:** ביקשת {it['text']}. **לא נמצא** ב-29 הקבצים: אף שורה לא תואמת את החתימות "
                 "(d·/dt, \\frac{d…, ẋ, ODE, differential equation, משוואה דיפרנציאלית).")
L.append('')
L.append('## 5. לא התבקש (מידע סמוך, מחושב, לא חלק מהאמת של 14 הפריטים)\n')
L.append('**M4 לפי אוכלוסייה.** שלוש בדיקות שונות, כל אחת באוכלוסייה שלה; אף שורה לא סותרת שורה אחרת:\n')
L.append('| בדיקה | ' + ' | '.join(f'`{p}`' for p in MAIN) + ' |')
L.append('|---|' + '---|' * len(MAIN))
for chk, var in (('C-ZMOD7', 'z mod 7 = C − 1 (z = K_r·rank + C − 1)'), ('C-M4', 'C ∉ x'), ('C-M4', 'C ≤ x₄')):
    L.append(f'| {cell(var)} | ' + ' | '.join(cell(vrow(chk, var, p)['value']) for p in MAIN) + ' |')
L.append('\n- `D1.dyn` (s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω_{r(t_{n+1})}) נמצא עם אוכלוסייה מפורשת (Ω_{r(·)}, כל המשטרים), אבל בציטוטים שלו ב-29 הקבצים אין תג [נקבע] או [הגדרה], '
         'ואין לו סקריפט. לכן לא נכלל. הסכמה מקבלת חוק כזה ברגע שהציטוט נושא את התג.')
t4 = vrow('C-F', 'x_{n+1} = F(x_n)', 'POP-ALL')
L.append(f"- `T4.noF` (\"אין F: 𝒳 → 𝒳 עם x_n+1 = F(x_n)\" (5 עדים)): בציטוט אין אוכלוסייה, ולכן הוא ב-UNSCOPED. החישוב: 5 מפתחות סותרים מתקבלים רק ב-`POP-ALL` "
         f"({cell(t4['value'])}); בכל משטר בנפרד המספר הוא 0 או 1 (טבלאות §2 ו-REPORT).")
nv = vrow('C-NVIABLE', 'C(37,6)·7 (S11 parameters N_A = 37, K = 7)', 'POP-S11')
L.append(f"- היגד מפריט 10 (\"P(z_t+1 ∣ z_t, z_t−1, …) = 1 / N_viable(r) ; R9: N_A=37, K=7, N_viable = C(37,6)·7 = 16,273,488\") שייך לאוכלוסייה OTHER:R1..R9. "
         f"החשבון עצמו נכון ({cell(nv['value'])}); טענת ההסתברות לא נבדקה.")
open(os.path.join(OUT, 'TRUTH.md'), 'w').write('\n'.join(L) + '\n')

# ---------------------------------------------------------------- separate report
R = ['# דוח נפרד: אוכלוסיית 1,966, המשטרים S9, S7, S2 והערבוב שלהם\n',
     f"**נבנה:** {T['built']} מאותו `TRUTH.json`. כל מה שכאן מופרד מהמסמך הראשי ולא מתערבב איתו.\n",
     f"- `POP-Z1966`: {POPS['POP-Z1966']['predicate']}, n = {fmt_n(POPS['POP-Z1966']['n'])}. זו אוכלוסייה בפני עצמה. אין איחוד של משטרים שלמים שגודלו 1,966.",
     f"- `GRP-S9-S7-S2`: {POPS['GRP-S9-S7-S2']['predicate']}, n = {fmt_n(POPS['GRP-S9-S7-S2']['n'])} (לא 1,966). זוגות עוקבים נספרים רק בתוך אותו משטר-רציף בקובץ.",
     f"- `POP-S2`: n = {POPS['POP-S2']['n']} (שני זוגות עוקבים בלבד). `POP-S7`: n = {fmt_n(POPS['POP-S7']['n'])}. `POP-S9`: n = {fmt_n(POPS['POP-S9']['n'])}.\n"]
for p in SEP:
    pop_section(p, R)
R.append('## לא התבקש: M4 באוכלוסיות האלה\n')
R.append('| בדיקה | ' + ' | '.join(f'`{p}`' for p in SEP) + ' |')
R.append('|---|' + '---|' * len(SEP))
for chk, var in (('C-ZMOD7', 'z mod 7 = C − 1 (z = K_r·rank + C − 1)'), ('C-M4', 'C ∉ x'), ('C-M4', 'C ≤ x₄')):
    R.append(f'| {cell(var)} | ' + ' | '.join(cell(vrow(chk, var, p)['value']) for p in SEP) + ' |')
open(os.path.join(OUT, 'REPORT_Z1966_S9_S7_S2.md'), 'w').write('\n'.join(R) + '\n')
print('rendered TRUTH.md and REPORT_Z1966_S9_S7_S2.md;', len(E), 'entries')
