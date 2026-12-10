"""שלב 1, ציר הזמן: (א) מתי השתנו ימי ההגרלה בשבוע, (ב) מרווחי הימים, (ג) הקשר בין התאריך לבין Q..y ו־Abc.
הקשר נבדק בתוך כל משטר, כדי ששינויי הכללים בין משטרים לא ייראו כ"השפעה של הזמן".
שימוש: python3 stage1_time_analysis.py <stage1_sec2_params.csv> <out_dir>"""
import sys, csv, json, datetime as dt
from math import lgamma, exp, log, sqrt
from collections import Counter, defaultdict
SRC, OUT = sys.argv[1], sys.argv[2]
DAYS = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']        # date.weekday(): 0=שני … 6=ראשון

# ---------- פונקציות סטטיסטיות (ללא ספריות חיצוניות) ----------
def gammaincc(a, x):
    if x <= 0: return 1.0
    if x < a + 1:
        s = t = 1.0 / a; ap = a
        for _ in range(2000):
            ap += 1; t *= x / ap; s += t
            if abs(t) < abs(s) * 1e-15: break
        return max(0.0, 1 - s * exp(-x + a * log(x) - lgamma(a)))
    b = x + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 2000):
        an = -i * (i - a); b += 2; d = an * d + b; d = d or 1e-300; c = b + an / c; c = c or 1e-300; d = 1 / d; dl = d * c; h *= dl
        if abs(dl - 1) < 1e-15: break
    return exp(-x + a * log(x) - lgamma(a)) * h
def chi2_p(x, df): return gammaincc(df / 2, x / 2)
def betainc(a, b, x):                       # רגולרית I_x(a,b)
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lb = lgamma(a + b) - lgamma(a) - lgamma(b) + a * log(x) + b * log(1 - x)
    if x > (a + 1) / (a + b + 2): return 1 - betainc(b, a, 1 - x)
    f = c = 1.0; d = 1 - (a + b) * x / (a + 1); d = 1 / (d or 1e-300); f = d
    for m in range(1, 2000):
        for num in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 + num * d; d = 1 / (d or 1e-300); c = 1 + num / c; c = c or 1e-300; f *= d * c
        if abs(d * c - 1) < 1e-14: break
    return exp(lb) * f / a
def f_p(F, d1, d2): return 1 - betainc(d1 / 2, d2 / 2, d1 * F / (d1 * F + d2))
def anova(groups):                           # F חד־כיווני
    allv = [v for g in groups for v in g]; m = sum(allv) / len(allv); k = len(groups); n = len(allv)
    ssb = sum(len(g) * (sum(g) / len(g) - m) ** 2 for g in groups); ssw = sum((v - sum(g) / len(g)) ** 2 for g in groups for v in g)
    F = (ssb / (k - 1)) / (ssw / (n - k)); return F, k - 1, n - k, f_p(F, k - 1, n - k)
def chi2_table(T):                           # אי־תלות בטבלת שכיחות
    rs = [sum(r) for r in T]; cs = [sum(c) for c in zip(*T)]; n = sum(rs)
    x = sum((T[i][j] - rs[i] * cs[j] / n) ** 2 / (rs[i] * cs[j] / n) for i in range(len(T)) for j in range(len(cs)) if rs[i] * cs[j])
    df = (len(T) - 1) * (len(cs) - 1); return x, df, chi2_p(x, df)
def corr(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y)); sx = sqrt(sum((a - mx) ** 2 for a in x)); sy = sqrt(sum((b - my) ** 2 for b in y))
    r = sxy / (sx * sy); n = len(x); t = r * sqrt((n - 2) / (1 - r * r)); p = 1 - betainc(0.5, (n - 2) / 2, 1 - t * t / (t * t + n - 2)) if False else betainc((n - 2) / 2, 0.5, (n - 2) / (n - 2 + t * t))
    return r, p

# ---------- טעינה ----------
R = []
for r in csv.DictReader(open(SRC, encoding='utf-8')):
    d = dt.date.fromisoformat(r['date'])
    R.append(dict(date=d, reg=r['regime'], K=int(r['K']), NA=int(r['N_A']),
                  six=[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')], abc=int(r['Abc'])))
R.sort(key=lambda r: r['date'])
res = {}
print(f"שורות: {len(R)} | {R[0]['date']} עד {R[-1]['date']}")

# ---------- (א) ימי ההגרלה בשבוע ----------
print('\n(א) ימי ההגרלה בשבוע, לפי שנה:')
by_year = defaultdict(Counter)
for r in R: by_year[r['date'].year][r['date'].weekday()] += 1
prev = None; schedule = []
for y in sorted(by_year):
    c = by_year[y]; days = tuple(sorted(d for d in c if c[d] >= 3))       # יום "קבוע" = לפחות 3 הגרלות בשנה
    line = ', '.join(f"{DAYS[d]}:{c[d]}" for d in sorted(c))
    print(f"  {y}: {sum(c.values())} הגרלות | {line}")
    if days != prev: schedule.append((y, [DAYS[d] for d in days])); prev = days
print('\n  שינויים בהרכב הימים הקבועים (יום עם ≥ 3 הגרלות בשנה):')
for y, d in schedule: print(f"    מ־{y}: {' + '.join(d)}")
# תאריך מדויק: הופעה ראשונה/אחרונה של כל יום בשבוע
print('\n  הופעה ראשונה ואחרונה של כל יום בשבוע:')
first = {}; last = {}; cnt = Counter()
for r in R:
    w = r['date'].weekday(); first.setdefault(w, r['date']); last[w] = r['date']; cnt[w] += 1
for w in range(7):
    if w in first: print(f"    {DAYS[w]}: {cnt[w]} הגרלות | ראשונה {first[w]} | אחרונה {last[w]}")
res['weekday_first_last'] = {DAYS[w]: dict(n=cnt[w], first=str(first[w]), last=str(last[w])) for w in first}
# מעבר לסדרה של ימים: איתור רצפים של אותו הרכב ימים (חלון של 8 שבועות)
print('\n  רצפי לוח זמנים (לפי חלון נע של 56 יום, ימים שמופיעים בו ≥ 3 פעמים):')
segs = []; cur = None
for i, r in enumerate(R):
    win = [x['date'].weekday() for x in R if r['date'] - dt.timedelta(days=55) <= x['date'] <= r['date']] if False else None
dates = [r['date'] for r in R]; j0 = 0
for i, d in enumerate(dates):
    while dates[j0] < d - dt.timedelta(days=55): j0 += 1
    c = Counter(x.weekday() for x in dates[j0:i + 1]); pat = tuple(sorted(w for w in c if c[w] >= 3))
    if i < 8: continue
    if pat != cur:
        segs.append([d, pat]); cur = pat
merged = []
for d, pat in segs:
    if merged and merged[-1][1] == pat: continue
    merged.append([d, pat])
for k, (d, pat) in enumerate(merged):
    end = merged[k + 1][0] - dt.timedelta(days=1) if k + 1 < len(merged) else dates[-1]
    n = sum(1 for x in dates if d <= x <= end)
    if n >= 10: print(f"    {d} → {end}: {' + '.join(DAYS[w] for w in pat)} ({n} הגרלות)")

# ---------- (ב) מרווחי ימים ----------
print('\n(ב) מרווחי ימים בין הגרלות עוקבות, לפי משטר:')
gaps_by_reg = defaultdict(Counter)
for a, b in zip(R, R[1:]):
    if a['reg'] == b['reg']: gaps_by_reg[a['reg']][(b['date'] - a['date']).days] += 1
for g in sorted(gaps_by_reg):
    c = gaps_by_reg[g]; print(f"  {g}: " + ', '.join(f"{k} ימים:{v}" for k, v in sorted(c.items())))
res['gaps'] = {g: dict(sorted(c.items())) for g, c in gaps_by_reg.items()}

# ---------- (ג) הקשר בין התאריך לבין Q..y ו־Abc, בתוך כל משטר ----------
print('\n(ג) האם התאריך קשור לערכים? (בתוך כל משטר; p קטן מ־0.05 = קשר מובהק)')
tests = []
COLS = ['Q', 'W', 'E', 'R', 'T', 'y']
for g in ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9']:
    G = [r for r in R if r['reg'] == g]; K = G[0]['K']
    wds = sorted(w for w, n in Counter(r['date'].weekday() for r in G).items() if n >= 20)
    if len(wds) >= 2:
        # יום בשבוע מול Abc
        T = [[sum(1 for r in G if r['date'].weekday() == w and r['abc'] == a) for a in range(1, K + 1)] for w in wds]
        T = [row for row in T]
        if K <= 10:
            x, df, p = chi2_table(T); tests.append((g, 'יום בשבוע × Abc', f'χ²={x:.1f}, df={df}', p))
        else:
            F, d1, d2, p = anova([[r['abc'] for r in G if r['date'].weekday() == w] for w in wds]); tests.append((g, 'יום בשבוע → ממוצע Abc', f'F={F:.2f} ({d1},{d2})', p))
        # יום בשבוע מול כל עמודה
        for ci, cn in enumerate(COLS):
            F, d1, d2, p = anova([[r['six'][ci] for r in G if r['date'].weekday() == w] for w in wds]); tests.append((g, f'יום בשבוע → ממוצע {cn}', f'F={F:.2f} ({d1},{d2})', p))
    # חודש מול Abc ומול סכום השורה
    F, d1, d2, p = anova([[r['abc'] for r in G if r['date'].month == m] for m in range(1, 13) if any(r['date'].month == m for r in G)]); tests.append((g, 'חודש → ממוצע Abc', f'F={F:.2f} ({d1},{d2})', p))
    F, d1, d2, p = anova([[sum(r['six']) for r in G if r['date'].month == m] for m in range(1, 13) if any(r['date'].month == m for r in G)]); tests.append((g, 'חודש → ממוצע סכום Q..y', f'F={F:.2f} ({d1},{d2})', p))
    # מגמה בזמן בתוך המשטר
    t = [r['date'].toordinal() for r in G]
    rr, p = corr(t, [r['abc'] for r in G]); tests.append((g, 'מגמת זמן ↔ Abc', f'r={rr:+.3f}', p))
    rr, p = corr(t, [sum(r['six']) for r in G]); tests.append((g, 'מגמת זמן ↔ סכום Q..y', f'r={rr:+.3f}', p))
    # יום בחודש מול Abc
    rr, p = corr([r['date'].day for r in G], [r['abc'] for r in G]); tests.append((g, 'יום בחודש ↔ Abc', f'r={rr:+.3f}', p))
    # האם Abc שווה ליום בשבוע / ליום בחודש mod K?
    eqw = sum(1 for r in G if r['abc'] == (r['date'].isoweekday() % 7) + 1); ew = len(G) / K
    tests.append((g, 'Abc = מספר היום בשבוע (א׳=1…ש׳=7)', f'{eqw} מול {ew:.1f} צפוי', None))
    # ΔAbc mod 7 מול מרווח הימים mod 7
    pairs = [((b['abc'] - a['abc']) % 7, (b['date'] - a['date']).days % 7) for a, b in zip(G, G[1:])]
    same = sum(1 for x, y in pairs if x == y); tests.append((g, 'ΔAbc mod 7 = מרווח ימים mod 7', f'{same}/{len(pairs)} מול {len(pairs)/7:.1f} צפוי', None))
for g, name, stat, p in tests:
    flag = '' if p is None else (' ← מובהק' if p < 0.05 else '')
    print(f"  {g} | {name} | {stat}" + ('' if p is None else f" | p={p:.3f}") + flag)
ps = [p for *_, p in tests if p is not None]
print(f"\n  סה״כ {len(ps)} מבחנים עם p. מובהקים ב־0.05: {sum(p < 0.05 for p in ps)} (צפוי במקרה: {0.05*len(ps):.1f}). סף בונפרוני: {0.05/len(ps):.5f}, מובהקים בו: {sum(p < 0.05/len(ps) for p in ps)}")
res['tests'] = [dict(regime=g, test=n, stat=s, p=p) for g, n, s, p in tests]
json.dump(res, open(f'{OUT}/stage1_time_results.json', 'w'), ensure_ascii=False, indent=1, default=str)
