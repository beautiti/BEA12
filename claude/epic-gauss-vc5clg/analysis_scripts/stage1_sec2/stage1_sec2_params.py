"""שלב 1, סעיף 2: הגדרת פרמטר הבסיס ותקרת העמודות (K ו־N_A), לפי ההגדרה של המשתמש.
  R1–R6 (משטרים מוקדמים): K = 49, N_A = 49, כלל הפרדה: Abc ∉ {Q..y}
  R9    (משטר מודרני):     K = 7,  N_A = 37, בלי כלל הפרדה: 1 ≤ Abc ≤ K
  R7, R8: לא הוגדרו בבקשה. נשארים עם הערכים הקודמים (34/10 ו־37/8) ומסומנים "לא הוגדר".
שימוש: python3 stage1_sec2_params.py <jspreadsheet.xlsx> <out_dir>"""
import sys, csv, datetime as dt, warnings
import openpyxl
warnings.filterwarnings('ignore')
SRC, OUT = sys.argv[1], sys.argv[2]

# ---- הפרמטרים לפי ההגדרה ----
PARAMS = {  # משטר: (מתאריך, עד תאריך, K, N_A, כלל הפרדה, מקור ההגדרה)
    'R1': ('1968-09-03', '1982-01-12', 49, 49, True,  'הגדרת המשתמש'),
    'R2': ('1982-01-19', '1986-06-10', 49, 49, True,  'הגדרת המשתמש'),
    'R3': ('1986-06-17', '1990-11-06', 49, 49, True,  'הגדרת המשתמש'),
    'R4': ('1990-11-13', '1993-09-07', 49, 49, True,  'הגדרת המשתמש'),
    'R5': ('1993-09-14', '2000-07-04', 49, 49, True,  'הגדרת המשתמש'),
    'R6': ('2000-07-08', '2004-03-09', 49, 49, True,  'הגדרת המשתמש'),
    'R7': ('2004-03-12', '2009-02-05', 10, 34, False, 'לא הוגדר בבקשה'),
    'R8': ('2009-02-07', '2011-03-01', 8,  37, False, 'לא הוגדר בבקשה'),
    'R9': ('2011-03-03', '2026-12-31', 7,  37, False, 'הגדרת המשתמש'),
}

def regime_of(d):
    for name, (a, b, K, NA, sep, src) in PARAMS.items():
        if dt.date.fromisoformat(a) <= d <= dt.date.fromisoformat(b):
            return name, K, NA, sep, src
    raise ValueError(d)

# ---- טעינת הקובץ הגולמי ----
ws = openpyxl.load_workbook(SRC, read_only=True, data_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
    d = r[1]
    if isinstance(d, dt.datetime): d = d.date()
    else:
        s = str(d).strip()
        d = dt.datetime.strptime(s[:10], '%Y-%m-%d').date() if '-' in s else dt.datetime.strptime(s, '%d/%m/%Y').date()
    v = [int(str(x).strip()) for x in r[2:9]]
    rows.append(dict(xlsx_row=i, id=int(str(r[0]).strip()), date=d, six=v[:6], abc=v[6]))
rows.sort(key=lambda r: r['date'])

# ---- הפעלת הפרמטרים ובדיקת כל כלל על כל שורה ----
out = []
summary = {k: dict(rows=0, six_le_NA=0, abc_le_K=0, sep_ok=0, sep_applies=PARAMS[k][4]) for k in PARAMS}
for r in rows:
    name, K, NA, sep, src = regime_of(r['date'])
    six_ok = all(1 <= x <= NA for x in r['six'])
    abc_ok = 1 <= r['abc'] <= K
    sep_ok = (r['abc'] not in r['six']) if sep else True
    s = summary[name]; s['rows'] += 1; s['six_le_NA'] += six_ok; s['abc_le_K'] += abc_ok; s['sep_ok'] += sep_ok
    out.append([r['date'], r['id'], r['xlsx_row'], name, K, NA, 'כן' if sep else 'לא', src, *r['six'], r['abc'],
                int(six_ok), int(abc_ok), int(sep_ok)])

with open(f'{OUT}/stage1_sec2_params.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['date', 'id', 'xlsx_row', 'regime', 'K', 'N_A', 'separation_rule', 'param_source',
                'Q', 'W', 'E', 'R', 'T', 'y', 'Abc', 'six_le_N_A', 'Abc_le_K', 'separation_ok'])
    w.writerows(out)

# ---- הדפסה ----
print('משטר | תקופה | K | N_A | כלל הפרדה | מקור | שורות | 6 ערכים ≤ N_A | Abc ≤ K | הפרדה מתקיימת')
for k, (a, b, K, NA, sep, src) in PARAMS.items():
    s = summary[k]
    print(f"{k} | {a}..{b} | {K} | {NA} | {'כן' if sep else 'לא'} | {src} | {s['rows']} | {s['six_le_NA']}/{s['rows']} | {s['abc_le_K']}/{s['rows']} | "
          + (f"{s['sep_ok']}/{s['rows']}" if sep else 'לא חל'))
print('\nשורות שלא עומדות בכלל כלשהו:')
for o in out:
    if not (o[15] and o[16] and o[17]):
        print(f"  {o[0]} id={o[1]} שורה {o[2]} משטר {o[3]}: Q..y={o[8:14]} Abc={o[14]} | 6≤N_A={o[15]} Abc≤K={o[16]} הפרדה={o[17]}")
