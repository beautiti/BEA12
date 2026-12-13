"""analyze_generator.py — ארבעת רכיבי "המחולל" על jspreadsheet.xlsx (4,558 שורות).
1. מיפוי קולקסגרפי  2. אקסיומות הסימפלקס  3. פרמטר בסיס מותנה בזמן  4. אופרטור מעבר מצב
Python טהור + openpyxl. דטרמיניסטי, בלי מספרים אקראיים.
שימוש: python3 analyze_generator.py <jspreadsheet.xlsx> <out_dir>"""
import sys, json, csv, math, datetime as dt
from math import comb, lgamma, exp, log, sqrt, erfc
from collections import Counter
import openpyxl

SRC, OUT = sys.argv[1], sys.argv[2]

# ---------- טעינה ----------
wb = openpyxl.load_workbook(SRC, read_only=True, data_only=True)
raw = list(wb.worksheets[0].iter_rows(values_only=True))
R = []
for i, r in enumerate(raw[1:], start=2):
    d = r[1]
    if isinstance(d, dt.datetime): d = d.date()
    else:
        s = str(d).strip()
        d = dt.datetime.strptime(s[:10], '%Y-%m-%d').date() if '-' in s else dt.datetime.strptime(s, '%d/%m/%Y').date()
    v = [int(str(x).strip()) for x in r[2:9]]
    R.append(dict(id=int(str(r[0]).strip()), date=d, A=tuple(v[:6]), c=v[6], xlsx_row=i))
R.sort(key=lambda r: r['date'])
n = len(R)

# ---------- 3. משטרים (נגזרו מהופעה ראשונה/אחרונה של ערכי קצה) ----------
REG = [  # (שם, מתאריך, עד תאריך, N_A=תקרת 6 העמודות, K=תקרת Abc, Abc מחוץ ל-A?)
    ('R1', '1968-09-03', '1982-01-12', 39, 39, True),
    ('R2', '1982-01-19', '1986-06-10', 40, 40, True),
    ('R3', '1986-06-17', '1990-11-06', 42, 42, True),
    ('R4', '1990-11-13', '1993-09-07', 45, 45, True),
    ('R5', '1993-09-14', '2000-07-04', 49, 49, True),
    ('R6', '2000-07-08', '2004-03-09', 45, 45, True),
    ('R7', '2004-03-12', '2009-02-05', 34, 10, False),
    ('R8', '2009-02-07', '2011-03-01', 37, 8, False),
    ('R9', '2011-03-03', '2026-12-31', 37, 7, False),
]
def regime(d):
    for name, a, b, NA, K, sep in REG:
        if dt.date.fromisoformat(a) <= d <= dt.date.fromisoformat(b): return name, NA, K, sep
    raise ValueError(d)
for r in R:
    r['reg'], r['NA'], r['K'], r['sep'] = regime(r['date'])

# ---------- 1. מיפוי קולקסגרפי ----------
def rank(a): return sum(comb(x - 1, k + 1) for k, x in enumerate(sorted(a)))
def unrank(rk, k=6):
    out = []
    for i in range(k, 0, -1):
        v = i
        while comb(v, i) <= rk: v += 1
        out.append(v); rk -= comb(v - 1, i)
    return tuple(sorted(out))
for r in R:
    r['rank'] = rank(r['A']); r['z'] = r['K'] * r['rank'] + (r['c'] - 1)

# ---------- כלים סטטיסטיים ----------
def gammaincc(a, x):  # Q(a,x) רגולרית עליונה
    if x <= 0: return 1.0
    if x < a + 1:
        s = t = 1.0 / a; ap = a
        for _ in range(1000):
            ap += 1; t *= x / ap; s += t
            if abs(t) < abs(s) * 1e-15: break
        return 1 - s * exp(-x + a * log(x) - lgamma(a))
    b = x + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 1000):
        an = -i * (i - a); b += 2; d = an * d + b; d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c; d = 1 / d; dl = d * c; h *= dl
        if abs(dl - 1) < 1e-15: break
    return exp(-x + a * log(x) - lgamma(a)) * h
chi2_p = lambda x, df: gammaincc(df / 2, x / 2)
norm_p2 = lambda zv: erfc(abs(zv) / sqrt(2))
def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); sx = sqrt(sum((a - mx) ** 2 for a in x)); sy = sqrt(sum((b - my) ** 2 for b in y))
    return sxy / (sx * sy)
def acf(x, k):
    m = sum(x) / len(x); v = sum((a - m) ** 2 for a in x)
    return sum((x[i] - m) * (x[i + k] - m) for i in range(len(x) - k)) / v
def ljung_box(x, h):
    N = len(x); q = N * (N + 2) * sum(acf(x, k) ** 2 / (N - k) for k in range(1, h + 1)); return q, chi2_p(q, h)

res = dict(n=n, date_min=str(R[0]['date']), date_max=str(R[-1]['date']))

# ---------- 2. אקסיומות ----------
ax = {}
ax['strict_order_rows'] = sum(all(a < b for a, b in zip(r['A'], r['A'][1:])) for r in R)
ax['strict_order_violations'] = [dict(date=str(r['date']), id=r['id'], xlsx_row=r['xlsx_row'], A=r['A']) for r in R if not all(a < b for a, b in zip(r['A'], r['A'][1:]))]
ax['distinct6_rows'] = sum(len(set(r['A'])) == 6 for r in R)
ax['range_A_violations'] = [dict(date=str(r['date']), A=r['A'], NA=r['NA']) for r in R if not (1 <= min(r['A']) and max(r['A']) <= r['NA'])]
ax['range_c_violations'] = [dict(date=str(r['date']), c=r['c'], K=r['K']) for r in R if not (1 <= r['c'] <= r['K'])]
ax['sep_violations'] = [dict(date=str(r['date']), id=r['id'], A=r['A'], c=r['c']) for r in R if r['sep'] and r['c'] in r['A']]
ax['dup_rows_global'] = n - len({(r['A'], r['c']) for r in R})
ax['dup_sets_global'] = n - len({r['A'] for r in R})
res['axioms'] = ax

# ---------- 3+2 לפי משטר ----------
regs = []
for name, a, b, NA, K, sep in REG:
    g = [r for r in R if r['reg'] == name]
    if not g: continue
    m = len(g)
    fa = Counter(x for r in g for x in r['A']); fc = Counter(r['c'] for r in g)
    eA = 6 * m / NA; chiA = sum((fa.get(v, 0) - eA) ** 2 / eA for v in range(1, NA + 1))
    eC = m / K; chiC = sum((fc.get(v, 0) - eC) ** 2 / eC for v in range(1, K + 1))
    cin = sum(r['c'] in r['A'] for r in g)
    NV = comb(NA, 6) * (K - 6 if sep and K == NA else K)
    ranks = [r['rank'] for r in g]; zs = [r['z'] for r in g]
    ov = [len(set(g[i]['A']) & set(g[i + 1]['A'])) for i in range(m - 1)]
    e_ov = 36 / NA
    var_ov = 6 * (6 / NA) * ((NA - 6) / NA) * ((NA - 6) / (NA - 1))
    z_ov = (sum(ov) / len(ov) - e_ov) / sqrt(var_ov / len(ov)) if m > 2 else None
    dr = [ranks[i + 1] - ranks[i] for i in range(m - 1)]
    rec = dict(name=name, start=str(g[0]['date']), end=str(g[-1]['date']), n=m, NA=NA, K=K, c_outside_A=sep,
               N_viable=NV, rule_from=a, rule_to=b,
               min_A=min(fa), max_A=max(fa), min_c=min(fc), max_c=max(fc),
               chi2_A=round(chiA, 2), df_A=NA - 1, p_A=chi2_p(chiA, NA - 1),
               chi2_c=round(chiC, 2), df_c=K - 1, p_c=chi2_p(chiC, K - 1),
               c_in_A=cin, c_in_A_expected=(0 if sep else round(m * 6 / NA, 1)),
               mean_rank=sum(ranks) / m, expected_mean_rank=(comb(NA, 6) - 1) / 2,
               acf1_rank=acf(ranks, 1) if m > 3 else None, acf1_z=acf(zs, 1) if m > 3 else None,
               acf1_c=acf([r['c'] for r in g], 1) if m > 3 else None,
               acf1_drank=acf(dr, 1) if m > 4 else None,
               overlap_mean=sum(ov) / len(ov), overlap_expected=e_ov, overlap_z=z_ov,
               overlap_hist=dict(sorted(Counter(ov).items())),
               dup_states=m - len({(r['A'], r['c']) for r in g}))
    if m > 60:
        q, p = ljung_box(ranks, 20); rec['ljungbox20_rank'] = (round(q, 2), p)
        q, p = ljung_box([r['c'] for r in g], 20); rec['ljungbox20_c'] = (round(q, 2), p)
        rec['acf1_cols'] = [acf([r['A'][k] for r in g], 1) for k in range(6)]
    regs.append(rec)
res['regimes'] = regs

# ---------- 4. אופרטור מעבר: מאוחד מול בתוך משטר ----------
allr = [r['rank'] for r in R]; allc = [r['c'] for r in R]
pooled = dict(acf1_rank=acf(allr, 1), acf1_c=acf(allc, 1), acf1_y=acf([r['A'][5] for r in R], 1),
              acf1_Q=acf([r['A'][0] for r in R], 1),
              acf1_drank=acf([allr[i + 1] - allr[i] for i in range(n - 1)], 1),
              corr_time_c=corr(list(range(n)), allc), corr_time_rank=corr(list(range(n)), allr))
res['pooled'] = pooled
# בתוך המשטר המודרני: האם המצב הקודם מנבא את הבא?
g9 = [r for r in R if r['reg'] == 'R9']
res['R9_lag_acf_rank'] = [acf([r['rank'] for r in g9], k) for k in range(1, 21)]
res['R9_lag_acf_c'] = [acf([r['c'] for r in g9], k) for k in range(1, 21)]
# טבלת מעבר של Abc (7x7) במשטר המודרני ומבחן אי-תלות
T = [[0] * 7 for _ in range(7)]
for i in range(len(g9) - 1): T[g9[i]['c'] - 1][g9[i + 1]['c'] - 1] += 1
rs = [sum(row) for row in T]; cs = [sum(T[i][j] for i in range(7)) for j in range(7)]; tot = sum(rs)
chiT = sum((T[i][j] - rs[i] * cs[j] / tot) ** 2 / (rs[i] * cs[j] / tot) for i in range(7) for j in range(7))
res['R9_c_transition'] = dict(table=T, chi2=round(chiT, 2), df=36, p=chi2_p(chiT, 36))
# ΔAbc mod 7 במשטר המודרני
dm = Counter((g9[i + 1]['c'] - g9[i]['c']) % 7 for i in range(len(g9) - 1))
e = (len(g9) - 1) / 7; chiM = sum((dm.get(k, 0) - e) ** 2 / e for k in range(7))
res['R9_dc_mod7'] = dict(counts=[dm.get(k, 0) for k in range(7)], chi2=round(chiM, 2), p=chi2_p(chiM, 6))
# האם המצב הבא נקבע מהקודם? מצבים שחזרו
res['states_repeated_R9'] = len(g9) - len({(r['A'], r['c']) for r in g9})
# חלון 328
res['window328'] = dict(first=None, last=None)

# ---------- בדיקות מימוש ----------
res['unrank_roundtrip_all'] = all(unrank(r['rank']) == r['A'] for r in R if all(a < b for a, b in zip(r['A'], r['A'][1:])))

json.dump(res, open(f'{OUT}/generator_results.json', 'w'), ensure_ascii=False, indent=1, default=str)
with open(f'{OUT}/jspreadsheet_mapped.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['date', 'id', 'xlsx_row', 'regime', 'N_A', 'K', 'Q', 'W', 'E', 'R', 'T', 'y', 'Abc', 'colex_rank', 'z'])
    for r in R: w.writerow([r['date'], r['id'], r['xlsx_row'], r['reg'], r['NA'], r['K'], *r['A'], r['c'], r['rank'], r['z']])
print(json.dumps({k: res[k] for k in ('n', 'date_min', 'date_max', 'pooled', 'unrank_roundtrip_all')}, default=str))
for g in regs: print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in g.items() if k not in ('overlap_hist', 'acf1_cols')})
print('axioms', {k: (v if isinstance(v, int) else v[:5]) for k, v in ax.items()})
print('R9 c transition', res['R9_c_transition']['chi2'], res['R9_c_transition']['p'])
print('R9 dc mod7', res['R9_dc_mod7'])
print('R9 acf rank 1..5', [round(x, 4) for x in res['R9_lag_acf_rank'][:5]], 'c', [round(x, 4) for x in res['R9_lag_acf_c'][:5]])
