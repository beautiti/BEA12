"""זיהוי שברים מבניים ב־Q..y, Abc, בתאריך ובפרמטרי הבסיס (N_A, K), עם מבחנים פורמליים.

שיטה (ספרות):
  * Optimal Partitioning: מינימיזציה מדויקת של  Σ cost(segment) + β·(מספר המקטעים)
    Jackson et al. (2005), IEEE Signal Processing Letters 12(2); Killick, Fearnhead & Eckley (2012), JASA.
  * עלות = −2·log־נראות של המקטע. עונש β לפי BIC: β = (מספר הפרמטרים במקטע + 1)·ln n
    Schwarz (1978); Yao (1988) לבחירת מספר השברים.
  * מבחן לכל שבר: יחס נראות (LR) בין "מקטע אחד" ל"שני מקטעים" סביב השבר, מול χ²
    עם df = מספר הפרמטרים שמשתנים (Chow 1960 לשבר בממוצע; Hinkley 1970 לנקודת שינוי בנראות).
    אזהרה: התפלגות χ² מדויקת רק כשתאריך השבר ידוע מראש; כאן הוא נבחר מהנתונים, ולכן p הוא קירוב אופטימי
    (Andrews 1993). לכן ההחלטה על מספר השברים נעשית לפי BIC, וה־LR מדווח כגודל הראיה.

סדרות שנבדקו:
  (1) פרמטרי הבסיס: N_A = max(Q..y) במקטע, K = max(Abc) במקטע, וכלל הפרדה Abc ∉ {Q..y}
      מודל: ששת הערכים אחידים על C(N_A,6) השישיות; Abc אחיד על 1..K, או (עם הפרדה) על N_A−6 הערכים שמחוץ לשישייה.
  (2) כל עמודה Q, W, E, R, T, y, Abc: שינוי בממוצע ובשונות (נראות נורמלית).
  (3) תאריך: (א) המרווח בימים בין שורות עוקבות, שינוי בממוצע ובשונות; (ב) יום בשבוע, שינוי בהתפלגות קטגוריאלית (7 קטגוריות).
שימוש: python3 structural_breaks.py <stage1_sec2_params.csv> <out_dir>"""
import sys, csv, json, datetime as dt
from math import lgamma, log, exp, comb
import numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]

def gammaincc(a, x):
    if x <= 0: return 1.0
    if x < a + 1:
        s = t = 1.0 / a; ap = a
        for _ in range(5000):
            ap += 1; t *= x / ap; s += t
            if abs(t) < abs(s) * 1e-15: break
        return max(0.0, 1 - s * exp(-x + a * log(x) - lgamma(a)))
    b = x + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 5000):
        an = -i * (i - a); b += 2; d = an * d + b; d = d or 1e-300; c = b + an / c; c = c or 1e-300; d = 1 / d; dl = d * c; h *= dl
        if abs(dl - 1) < 1e-15: break
    return exp(-x + a * log(x) - lgamma(a)) * h
chi2_p = lambda x, df: gammaincc(df / 2, x / 2)

# ---------- נתונים ----------
rows = list(csv.DictReader(open(SRC, encoding='utf-8')))
rows.sort(key=lambda r: r['date'])
dates = [dt.date.fromisoformat(r['date']) for r in rows]
six = np.array([[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] for r in rows])
abc = np.array([int(r['Abc']) for r in rows])
n = len(rows); LN = log(n)
MINSEG = 30                      # אורך מקטע מינימלי (שורות)
VAR_FLOOR = 1 / 12               # רצפת שונות לנתונים בשלמים: שונות העיגול (תיקון Sheppard 1898). מונעת שונות 0 במקטע קבוע

# ---------- Optimal Partitioning מדויק ----------
def optimal_partition(cost_fn, n, beta, minseg=MINSEG):
    """cost_fn(j) מחזיר מערך באורך j: עלות המקטע [i, j) לכל i = 0..j−1"""
    F = np.full(n + 1, np.inf); F[0] = -beta; last = np.zeros(n + 1, dtype=int)
    for j in range(minseg, n + 1):
        c = cost_fn(j)                                  # c[i] = cost(i, j)
        cand = F[:j] + c + beta
        cand[j - minseg + 1:] = np.inf                  # מקטע קצר מ־minseg אסור
        i = int(np.argmin(cand)); F[j] = cand[i]; last[j] = i
    cps = []; j = n
    while j > 0: i = last[j]; cps.append(i); j = i
    return sorted(cps)[1:], F[n]                       # נקודות השבר (אינדקס תחילת מקטע חדש)

# (2)+(3א) עלות נורמלית: ממוצע ושונות משתנים
def normal_cost_factory(x):
    x = np.asarray(x, float); S1 = np.concatenate([[0], np.cumsum(x)]); S2 = np.concatenate([[0], np.cumsum(x * x)])
    def cost(j):
        i = np.arange(j); m = j - i
        var = (S2[j] - S2[i]) / m - ((S1[j] - S1[i]) / m) ** 2
        var = np.maximum(var, VAR_FLOOR)
        return m * np.log(var) + m                      # −2·logL עד קבוע
    return cost, 2
def normal_seg(x):
    x = np.asarray(x, float); v = max(x.var(), VAR_FLOOR); return len(x) * log(v) + len(x)

# (3ב) עלות קטגוריאלית: יום בשבוע
def cat_cost_factory(codes, k):
    oh = np.zeros((len(codes), k)); oh[np.arange(len(codes)), codes] = 1
    C = np.vstack([np.zeros(k), np.cumsum(oh, axis=0)])
    def cost(j):
        cnt = C[j] - C[:j]; m = cnt.sum(1, keepdims=True)
        with np.errstate(divide='ignore', invalid='ignore'):
            t = np.where(cnt > 0, cnt * np.log(cnt / m), 0.0)
        return -2 * t.sum(1)
    return cost, k - 1
def cat_seg(codes, k):
    c = np.bincount(codes, minlength=k); m = c.sum(); return -2 * sum(v * log(v / m) for v in c if v)

# (1) עלות פרמטרי הבסיס: N_A, K, כלל הפרדה
maxA = six.max(1); sep_row = np.array([a not in s for a, s in zip(abc, six)])
logC6 = np.array([log(comb(N, 6)) if N >= 6 else 0 for N in range(60)])
def base_cost_factory():
    def cost(j):
        # מקסימום מצטבר מהסוף: N_A(i..j−1), K(i..j−1), וכלל ההפרדה מתקיים בכל [i,j)
        NA = np.maximum.accumulate(maxA[:j][::-1])[::-1]
        K = np.maximum.accumulate(abc[:j][::-1])[::-1]
        sepall = np.minimum.accumulate(sep_row[:j][::-1].astype(int))[::-1].astype(bool)
        m = j - np.arange(j)
        six_part = m * logC6[NA]
        indep = m * np.log(K)                                         # Abc אחיד על 1..K
        sepm = np.where(sepall & (K <= NA), m * np.log(np.maximum(NA - 6, 1)), np.inf)   # Abc אחיד על N_A−6 ערכים
        return 2 * (six_part + np.minimum(indep, sepm))
    return cost, 2
def base_seg(a, b):
    NA = maxA[a:b].max(); K = abc[a:b].max(); m = b - a
    sp = sep_row[a:b].all() and K <= NA
    abc_part = min(m * log(K), m * log(NA - 6) if sp else float('inf'))
    return 2 * (m * logC6[NA] + abc_part), int(NA), int(K), bool(sp and m * log(NA - 6) <= m * log(K))

def lr_tests(cps, seg_cost, df):
    """LR לכל שבר: מקטע מאוחד (קודם+הבא) מול שניים"""
    b = [0] + cps + [n]; out = []
    for t in range(1, len(b) - 1):
        a, c, e = b[t - 1], b[t], b[t + 1]
        lr = seg_cost(a, e) - seg_cost(a, c) - seg_cost(c, e)
        out.append((c, lr, chi2_p(max(lr, 0), df)))
    return out

res = {}
def report(name, cps, tests, extra=None):
    print(f'\n=== {name}: {len(cps)} שברים')
    for (c, lr, p) in tests:
        e = f" | {extra(c)}" if extra else ''
        print(f'  שבר לפני שורה {c} | {dates[c - 1]} → {dates[c]} | LR = {lr:,.1f} | p ≈ {p:.2e}{e}')
    res[name] = [dict(index=c, from_date=str(dates[c - 1]), to_date=str(dates[c]), LR=lr, p=p) for c, lr, p in tests]

# ---------- (1) פרמטרי הבסיס ----------
cost, k = base_cost_factory(); beta = (k + 1) * LN
cps, _ = optimal_partition(cost, n, beta, minseg=1)
tests = lr_tests(cps, lambda a, b: base_seg(a, b)[0], 2)
print(f'n = {n} | עונש BIC לכל מקטע: β = {beta:.2f}')
report('(1) פרמטרי הבסיס N_A, K, כלל הפרדה', cps, tests)
print('  המקטעים:')
segs = []
for a, b in zip([0] + cps, cps + [n]):
    _, NA, K, sp = base_seg(a, b)
    segs.append(dict(start=str(dates[a]), end=str(dates[b - 1]), rows=b - a, N_A=NA, K=K, separation=sp))
    print(f"    {dates[a]} … {dates[b-1]} | {b-a} שורות | N_A = {NA} | K = {K} | כלל הפרדה: {'כן' if sp else 'לא'}")
res['base_segments'] = segs

# ---------- (2) כל עמודה: ממוצע ושונות ----------
def means_around(x, cps):
    b = [0] + cps + [n]
    return lambda c: f"ממוצע {x[b[b.index(c) - 1]:c].mean():.2f} → {x[c:b[b.index(c) + 1]].mean():.2f}"
for ci, cn in enumerate(['Q', 'W', 'E', 'R', 'T', 'y']):
    x = six[:, ci]; cost, k = normal_cost_factory(x); cps, _ = optimal_partition(cost, n, (k + 1) * LN)
    report(f'(2) עמודה {cn}: ממוצע ושונות', cps, lr_tests(cps, lambda a, b, x=x: normal_seg(x[a:b]), 2), means_around(x, cps))
cost, k = normal_cost_factory(abc); cps, _ = optimal_partition(cost, n, (k + 1) * LN)
report('(2) Abc: ממוצע ושונות', cps, lr_tests(cps, lambda a, b: normal_seg(abc[a:b]), 2), means_around(abc, cps))

# ---------- (3) תאריך ----------
gaps = np.array([(dates[i + 1] - dates[i]).days for i in range(n - 1)], float)
gidx = lambda c: c + 1                                    # מרווח i מתייחס למעבר i→i+1
cost, k = normal_cost_factory(gaps); cps_g, _ = optimal_partition(cost, n - 1, (k + 1) * LN)
bg = [0] + cps_g + [n - 1]; tests = []
for t in range(1, len(bg) - 1):
    a, c, e = bg[t - 1], bg[t], bg[t + 1]
    lr = normal_seg(gaps[a:e]) - normal_seg(gaps[a:c]) - normal_seg(gaps[c:e]); tests.append((gidx(c), lr, chi2_p(max(lr, 0), 2), gaps[a:c].mean(), gaps[c:e].mean()))
print(f'\n=== (3א) מרווח הימים בין שורות: {len(tests)} שברים')
for c, lr, p, m1, m2 in tests: print(f'  שבר סביב {dates[c - 1]} → {dates[c]} | LR = {lr:,.1f} | p ≈ {p:.2e} | ממוצע מרווח {m1:.2f} → {m2:.2f} ימים')
res['(3a) gaps'] = [dict(date=str(dates[c]), LR=lr, p=p, mean_before=m1, mean_after=m2) for c, lr, p, m1, m2 in tests]

wd = np.array([d.weekday() for d in dates]); DAYS = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']
cost, k = cat_cost_factory(wd, 7); cps, _ = optimal_partition(cost, n, (k + 1) * LN)
tests = lr_tests(cps, lambda a, b: cat_seg(wd[a:b], 7), 6)
def wd_desc(a, b):
    c = np.bincount(wd[a:b], minlength=7); return ', '.join(f'{DAYS[i]} {100*c[i]/c.sum():.0f}%' for i in range(7) if c[i] / c.sum() >= 0.02)
report('(3ב) יום בשבוע: התפלגות', cps, tests)
for a, b in zip([0] + cps, cps + [n]): print(f'    {dates[a]} … {dates[b-1]} | {b-a} שורות | {wd_desc(a, b)}')

json.dump(res, open(f'{OUT}/structural_breaks_results.json', 'w'), ensure_ascii=False, indent=1, default=float)
