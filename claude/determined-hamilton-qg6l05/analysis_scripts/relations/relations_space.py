"""הקשר בין התאריך לבין Abc, בין התאריך לבין Q..y, ובתוך התאריך עצמו.
מרחבים: (א) מרחב המצבים D (סימפלקס × שכבות Abc) · (ב) תאריך × ערכים · (ג) נקודות z
סוגי קשר: (א) תלות סטטיסטית · (ב) קשר פונקציונלי · (ג) קשר גאומטרי ב־D · (ד) קשר דרך הכללים (N_A, K, הפרדה)
הניתוח נעשה בתוך כל מקטע של השבר המבני (S1–S11), כי בין מקטעים הכללים עצמם שונים.
מקטעים עם פחות מ־100 שורות (S2) לא נבדקים סטטיסטית.
שיטות: χ² לאי־תלות (Pearson); ANOVA ו־η² (Fisher); מתאם פירסון; אנטרופיה מותנית ומידע הדדי (Shannon 1948);
חפיפה צפויה היפרגאומטרית (Feller 1968); Kolmogorov–Smirnov מול התפלגות ההפרש של שני ערכים בלתי תלויים; תיקון בונפרוני (Dunn 1961).
שימוש: python3 relations_space.py <stage2_colex_formal.csv> <out_dir>"""
import sys, csv, json, datetime as dt
from math import lgamma, log, exp, sqrt, comb
from collections import Counter, defaultdict
import numpy as np
SRC, OUT = sys.argv[1], sys.argv[2]
ALL_P = []                                             # כל ערכי p, לתיקון בונפרוני

# ---------- פונקציות סטטיסטיות ----------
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
def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    if x > (a + 1) / (a + b + 2): return 1 - betainc(b, a, 1 - x)
    lb = lgamma(a + b) - lgamma(a) - lgamma(b) + a * log(x) + b * log(1 - x)
    c = 1.0; d = 1 - (a + b) * x / (a + 1); d = 1 / (d or 1e-300); f = d
    for m in range(1, 5000):
        for num in (m * (b - m) * x / ((a + 2 * m - 1) * (a + 2 * m)), -(a + m) * (a + b + m) * x / ((a + 2 * m) * (a + 2 * m + 1))):
            d = 1 + num * d; d = 1 / (d or 1e-300); c = 1 + num / c; c = c or 1e-300; f *= d * c
        if abs(d * c - 1) < 1e-14: break
    return exp(lb) * f / a
def chi2_p(x, df): return gammaincc(df / 2, x / 2)
def rec(p): ALL_P.append(p); return p
def chi2_indep(a, b):
    ua, ub = sorted(set(a)), sorted(set(b)); ia = {v: i for i, v in enumerate(ua)}; ib = {v: i for i, v in enumerate(ub)}
    T = np.zeros((len(ua), len(ub)))
    for x, y in zip(a, b): T[ia[x], ib[y]] += 1
    E = T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum()
    x = float(((T - E) ** 2 / np.where(E > 0, E, 1)).sum()); df = (len(ua) - 1) * (len(ub) - 1)
    return x, df, rec(chi2_p(x, df)), float((T.sum() and (E < 5).mean()))
def anova(y, g):
    y = np.asarray(y, float); groups = defaultdict(list)
    for v, k in zip(y, g): groups[k].append(v)
    groups = [np.array(v) for v in groups.values() if len(v) >= 2]; k = len(groups); n = sum(len(v) for v in groups)
    if k < 2 or n - k < 1: return None
    m = np.concatenate(groups).mean(); ssb = sum(len(v) * (v.mean() - m) ** 2 for v in groups); ssw = sum(((v - v.mean()) ** 2).sum() for v in groups)
    F = (ssb / (k - 1)) / (ssw / (n - k)); p = 1 - betainc((k - 1) / 2, (n - k) / 2, (k - 1) * F / ((k - 1) * F + (n - k)))
    return F, k - 1, n - k, rec(p), ssb / (ssb + ssw)
def pearson(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); r = float(np.corrcoef(x, y)[0, 1]); n = len(x)
    t2 = r * r * (n - 2) / max(1 - r * r, 1e-15); return r, rec(betainc((n - 2) / 2, 0.5, (n - 2) / (n - 2 + t2)))
def entropy(v):
    c = np.array(list(Counter(v).values()), float); p = c / c.sum(); return float(-(p * np.log2(p)).sum())
def cond_entropy(y, g):
    n = len(y); tot = 0.0
    for k, idx in defaultdict(list, {}).items(): pass
    by = defaultdict(list)
    for a, b in zip(y, g): by[b].append(a)
    return sum(len(v) / n * entropy(v) for v in by.values())
def ks_p(D, n):                                        # התפלגות קולמוגורוב האסימפטוטית
    lam = (sqrt(n) + 0.12 + 0.11 / sqrt(n)) * D
    return rec(max(0.0, min(1.0, 2 * sum((-1) ** (k - 1) * exp(-2 * k * k * lam * lam) for k in range(1, 101)))))

# ---------- נתונים ----------
R = list(csv.DictReader(open(SRC, encoding='utf-8')))
for r in R:
    r['d'] = dt.date.fromisoformat(r['date']); r['six'] = [int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')]
    r['abc'] = int(r['Abc']); r['z'] = int(r['z=K*rank+d']); r['rank'] = int(r['rank']); r['NA'] = int(r['N_A']); r['K'] = int(r['K'])
R.sort(key=lambda r: r['d'])
SEGS = []
for r in R:
    if not SEGS or SEGS[-1][0] != r['segment']: SEGS.append([r['segment'], []])
    SEGS[-1][1].append(r)
BIG = [(s, g) for s, g in SEGS if len(g) >= 100]
COLS = ['Q', 'W', 'E', 'R', 'T', 'y']
res = {}

def wd(r): return r['d'].weekday()
def feats(r): return dict(weekday=wd(r), month=r['d'].month, dom=r['d'].day, doy=r['d'].timetuple().tm_yday, year=r['d'].year, ordinal=r['d'].toordinal())

print('=' * 100); print('שאלה 1: התאריך ↔ Abc'); print('=' * 100)
# (ד) כללים
print('\n(ד) קשר דרך הכללים: K וכלל ההפרדה לפי מקטע')
for s, g in SEGS:
    sep = all(r['abc'] not in r['six'] for r in g)
    print(f"  {s}: {g[0]['d']} … {g[-1]['d']} | K = {g[0]['K']} | Abc בטווח {min(r['abc'] for r in g)}..{max(r['abc'] for r in g)} | Abc ∉ Q..y בכל השורות: {sep}")
# (א) תלות סטטיסטית
print('\n(א) תלות סטטיסטית בתוך מקטע (p; η² = חלק השונות שהתאריך מסביר)')
for s, g in BIG:
    a = [r['abc'] for r in g]; F = [feats(r) for r in g]; out = []
    if len(set(f['weekday'] for f in F)) > 1:
        Fw, d1, d2, p, eta = anova(a, [f['weekday'] for f in F]); out.append(f"יום בשבוע: F={Fw:.2f}, p={p:.3f}, η²={eta:.4f}")
    Fm, d1, d2, p, eta = anova(a, [f['month'] for f in F]); out.append(f"חודש: F={Fm:.2f}, p={p:.3f}, η²={eta:.4f}")
    r_, p = pearson([f['dom'] for f in F], a); out.append(f"יום בחודש: r={r_:+.3f}, p={p:.3f}")
    r_, p = pearson([f['ordinal'] for f in F], a); out.append(f"מגמת זמן: r={r_:+.3f}, p={p:.3f}")
    print(f"  {s} (n={len(g)}): " + ' | '.join(out))
# (ב) קשר פונקציונלי
print('\n(ב) קשר פונקציונלי: האם Abc נקבע על ידי התאריך? H(Abc) מול H(Abc | מאפיין תאריך), בביטים')
print('    פונקציה דטרמיניסטית ⇔ H(Abc | מאפיין) = 0. מידע הדדי I = H − H(·|·). הטיה צפויה של I באומדן ≈ (k−1)(K−1)/(2n·ln2)')
for s, g in BIG:
    a = [r['abc'] for r in g]; H = entropy(a); K = g[0]['K']; n = len(g); line = []
    for nm, key in [('יום בשבוע', 'weekday'), ('חודש', 'month'), ('יום בחודש', 'dom')]:
        gv = [feats(r)[key] for r in g]; Hc = cond_entropy(a, gv); kgrp = len(set(gv)); bias = (kgrp - 1) * (len(set(a)) - 1) / (2 * n * log(2))
        line.append(f"{nm}: H|={Hc:.3f}, I={H - Hc:.3f} (הטיה צפויה {bias:.3f})")
    print(f"  {s}: H(Abc)={H:.3f} (מקסימום log2 K = {log(K, 2):.3f}) | " + ' | '.join(line))
# סריקת מחזוריות: Abc מול (יום אורדינלי mod m)
print('\n(ב) סריקת מחזוריות לוח שנה: Abc מול (מספר היום mod m), m = 2..400, χ² לאי־תלות (מקטע S11)')
s11 = [g for s, g in SEGS if s == 'S11'][0]
best = []
for m in range(2, 401):
    gv = [r['d'].toordinal() % m for r in s11]
    if len(set(gv)) < 2: continue
    x, df, p, small = chi2_indep(gv, [r['abc'] for r in s11]); best.append((p, m, x, df))
best.sort(); print(f"  נבדקו {len(best)} מחזורים. 5 ה־p הנמוכים ביותר: " + ' · '.join(f"m={m}: p={p:.4f}" for p, m, x, df in best[:5]))
print(f"  סף בונפרוני לסריקה: {0.05/len(best):.6f} → מחזורים מובהקים: {sum(p < 0.05/len(best) for p, *_ in best)}")
# (ג) גאומטרי: Abc הוא אינדקס השכבה ב־D. מרחק בין שכבות של שורות עוקבות
print('\n(ג) קשר גאומטרי: מרחק השכבות |Abc_t − Abc_(t+1)| בין שורות עוקבות, מול הצפוי לשני ערכים בלתי תלויים (K²−1)/(3K)')
for s, g in BIG:
    K = g[0]['K']; dist = [abs(g[i + 1]['abc'] - g[i]['abc']) for i in range(len(g) - 1)]
    e = (K * K - 1) / (3 * K); sd = np.std(dist, ddof=1); zst = (np.mean(dist) - e) / (sd / sqrt(len(dist)))
    p = rec(1 - betainc(0.5, 0.5, 0) if False else __import__('math').erfc(abs(zst) / sqrt(2)))
    print(f"  {s}: ממוצע {np.mean(dist):.3f} מול צפוי {e:.3f} | z={zst:+.2f}, p={p:.3f}")

print('\n' + '=' * 100); print('שאלה 2: התאריך ↔ Q..y'); print('=' * 100)
print('\n(ד) קשר דרך הכללים: N_A לפי מקטע, וממוצע כל עמודה')
for s, g in SEGS:
    print(f"  {s}: N_A = {g[0]['NA']} | ממוצעים " + ', '.join(f"{c}={np.mean([r['six'][i] for r in g]):.1f}" for i, c in enumerate(COLS)))
print('\n(א) תלות סטטיסטית בתוך מקטע: ANOVA לפי יום בשבוע ולפי חודש, ומתאם עם הזמן (p לכל עמודה)')
for s, g in BIG:
    F = [feats(r) for r in g]; cells = []
    for i, c in enumerate(COLS):
        y = [r['six'][i] for r in g]; parts = []
        if len(set(f['weekday'] for f in F)) > 1: parts.append(f"שבוע {anova(y, [f['weekday'] for f in F])[3]:.2f}")
        parts.append(f"חודש {anova(y, [f['month'] for f in F])[3]:.2f}"); parts.append(f"זמן {pearson([f['ordinal'] for f in F], y)[1]:.2f}")
        cells.append(f"{c}[{', '.join(parts)}]")
    print(f"  {s}: " + ' '.join(cells))
print('\n(ב) קשר פונקציונלי: η² = חלק השונות של rank שמוסבר על ידי מאפייני התאריך (1 = פונקציה מלאה)')
for s, g in BIG:
    F = [feats(r) for r in g]; y = [r['rank'] for r in g]; line = []
    for nm, key in [('יום בשבוע', 'weekday'), ('חודש', 'month'), ('יום בחודש', 'dom'), ('יום בשנה', 'doy')]:
        gv = [f[key] for f in F]
        a_ = anova(y, gv) if len(set(gv)) > 1 else None
        if a_ is None: line.append(f"{nm}: אין מספיק שורות בכל קבוצה"); continue
        Fv, d1, d2, p, eta = a_; line.append(f"{nm}: η²={eta:.4f} (p={p:.3f}, צפוי במקרה ≈ {d1/(d1+d2):.4f})")
    print(f"  {s}: " + ' | '.join(line))
print('\n(ב) סריקת מחזוריות: rank מול (מספר היום mod m), m = 2..400, ANOVA (מקטע S11)')
best = []
for m in range(2, 401):
    gv = [r['d'].toordinal() % m for r in s11]
    if len(set(gv)) < 2: continue
    Fv, d1, d2, p, eta = anova([r['rank'] for r in s11], gv); best.append((p, m, eta))
best.sort(); print(f"  נבדקו {len(best)} מחזורים. 5 ה־p הנמוכים: " + ' · '.join(f"m={m}: p={p:.4f}" for p, m, eta in best[:5]))
print(f"  סף בונפרוני: {0.05/len(best):.6f} → מובהקים: {sum(p < 0.05/len(best) for p, *_ in best)}")
print('\n(ג) קשר גאומטרי ב־D: חפיפת ששת הערכים (מספר ערכים משותפים) ומרחק אוקלידי בין זוגות שורות, לפי הקרבה בזמן')
print('    צפוי לזוג בלתי תלוי: חפיפה 36/N_A. מרחק אוקלידי: ממוצע על כל הזוגות במקטע')
for s, g in BIG:
    X = np.array([r['six'] for r in g], float); NA = g[0]['NA']; n = len(g)
    S = np.zeros((n, NA + 1), bool)
    for i, r in enumerate(g): S[i, r['six']] = True
    O = (S.astype(np.int32) @ S.astype(np.int32).T); iu = np.triu_indices(n, 1)
    D2 = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(-1)) if n <= 2000 else None
    allD = D2[iu].mean()
    e_ov = 36 / NA; var_ov = 6 * (6 / NA) * ((NA - 6) / NA) * ((NA - 6) / (NA - 1))
    line = []
    for lag in (1, 2, 3, 7):
        ov = np.array([O[i, i + lag] for i in range(n - lag)]); dd = np.array([D2[i, i + lag] for i in range(n - lag)])
        zst = (ov.mean() - e_ov) / sqrt(var_ov / len(ov)); p = rec(__import__('math').erfc(abs(zst) / sqrt(2)))
        line.append(f"פיגור {lag}: חפיפה {ov.mean():.3f} (z={zst:+.2f}, p={p:.2f}), מרחק {dd.mean():.2f}")
    # אותו יום בשנה בשנים שונות
    by = defaultdict(list)
    for i, r in enumerate(g): by[(r['d'].month, r['d'].day)].append(i)
    pairs = [(a, b) for v in by.values() for k, a in enumerate(v) for b in v[k + 1:]]
    if pairs:
        ov = np.array([O[a, b] for a, b in pairs]); zst = (ov.mean() - e_ov) / sqrt(var_ov / len(ov)); p = rec(__import__('math').erfc(abs(zst) / sqrt(2)))
        line.append(f"אותו תאריך בשנה ({len(pairs)} זוגות): חפיפה {ov.mean():.3f} (z={zst:+.2f}, p={p:.2f}), מרחק {np.mean([D2[a,b] for a,b in pairs]):.2f}")
    print(f"  {s}: צפוי חפיפה {e_ov:.3f}, מרחק ממוצע כל הזוגות {allD:.2f} | " + ' | '.join(line))

print('\n' + '=' * 100); print('שאלה 3: התאריך עצמו, ונקודות z'); print('=' * 100)
print('\n(ד) כללי התאריך לפי מקטע: מרווחים וימים בשבוע')
DAYS = ['שני', 'שלישי', 'רביעי', 'חמישי', 'שישי', 'שבת', 'ראשון']
for s, g in SEGS:
    gaps = Counter((g[i + 1]['d'] - g[i]['d']).days for i in range(len(g) - 1)); w = Counter(wd(r) for r in g)
    print(f"  {s}: מרווחים {dict(sorted(gaps.items()))} | ימים " + ', '.join(f"{DAYS[k]} {v}" for k, v in sorted(w.items())))
print('\n(ב) קשר פונקציונלי בתוך התאריך: היום בשבוע הבא כפונקציה של היום הנוכחי (מקטע S11)')
T = Counter((wd(s11[i]), wd(s11[i + 1])) for i in range(len(s11) - 1))
for a in sorted(set(k[0] for k in T)):
    row = {DAYS[b]: v for (x, b), v in sorted(T.items()) if x == a}; tot = sum(row.values())
    print(f"  אחרי {DAYS[a]} ({tot}): " + ', '.join(f"{k} {v} ({100*v/tot:.0f}%)" for k, v in row.items()))
print('\n(א)+(ג) האם מרווח הזמן קשור לגודל הקפיצה ב־D? |Δrank| וחפיפה לפי מרווח הימים (מקטע S11)')
gl = [(s11[i + 1]['d'] - s11[i]['d']).days for i in range(len(s11) - 1)]
dr = [abs(s11[i + 1]['rank'] - s11[i]['rank']) for i in range(len(s11) - 1)]
ov = [len(set(s11[i]['six']) & set(s11[i + 1]['six'])) for i in range(len(s11) - 1)]
keep = [i for i, x in enumerate(gl) if x in (2, 3, 4, 5)]
Fv, d1, d2, p, eta = anova([dr[i] for i in keep], [gl[i] for i in keep]); print(f"  |Δrank| לפי מרווח (2/3/4/5 ימים): F={Fv:.2f}, p={p:.3f}, η²={eta:.4f}")
for x in (2, 3, 4, 5):
    idx = [i for i in keep if gl[i] == x]; print(f"    מרווח {x}: n={len(idx)}, ממוצע |Δrank| = {np.mean([dr[i] for i in idx]):,.0f}, חפיפה ממוצעת {np.mean([ov[i] for i in idx]):.3f}")
Fv, d1, d2, p, eta = anova([ov[i] for i in keep], [gl[i] for i in keep]); print(f"  חפיפה לפי מרווח: F={Fv:.2f}, p={p:.3f}")
print('\n(ג) נקודות z: התפלגות Δz בין שורות עוקבות, מול התפלגות ההפרש של שני ערכים בלתי תלויים ואחידים על [0, M) (משולשת), KS')
for s, g in BIG:
    M = g[0]['K'] * comb(g[0]['NA'], 6); u = np.sort(np.array([(g[i + 1]['z'] - g[i]['z']) / M for i in range(len(g) - 1)]))
    cdf = np.where(u < 0, (1 + u) ** 2 / 2, 1 - (1 - u) ** 2 / 2); n = len(u)
    D = max(np.max(np.arange(1, n + 1) / n - cdf), np.max(cdf - np.arange(n) / n)); p = ks_p(D, n)
    print(f"  {s}: n={n} | D={D:.4f} | p={p:.3f}")
print('\n(ג) נקודות z: פיזור z במרחב לפי עשירונים של המרחב (χ² מול אחידות)')
for s, g in BIG:
    M = g[0]['K'] * comb(g[0]['NA'], 6); c = np.bincount(np.minimum((np.array([r['z'] for r in g]) * 10 // M).astype(int), 9), minlength=10)
    e = len(g) / 10; x = float(((c - e) ** 2 / e).sum()); p = rec(chi2_p(x, 9)); print(f"  {s}: {c.tolist()} | χ²={x:.2f}, p={p:.3f}")

print('\n' + '=' * 100)
m = len(ALL_P); print(f"סה״כ ערכי p בדוח: {m} | מובהקים ב־0.05: {sum(p < 0.05 for p in ALL_P)} (צפוי במקרה {0.05*m:.1f}) | סף בונפרוני {0.05/m:.2e}: {sum(p < 0.05/m for p in ALL_P)} מובהקים")
