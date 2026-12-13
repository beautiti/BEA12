"""בדיקת ההשערה: המסלול נע בסריג של הסימפלקס ה־6־ממדי כישות דטרמיניסטית עצמאית, והאילוצים רק תוחמים את התחום.
ניסוח פורמלי (מערכת דינמית בדידה): x_{t+1} = F(x_t, x_{t−1}, …), כאשר F פועלת על נקודות הסריג
והאילוצים רק מגבילים את התחום שלה. אם יש F כזו, צעד עוקב (x_t → x_{t+1}) צריך להיות שונה מזוג נקודות
שנבחר מאותו מקטע בלי קשר לסדר. השוואה מדויקת: כל הזוגות העוקבים מול כל הזוגות הלא־עוקבים באותו מקטע
(התפלגות ייחוס מלאה, בלי סימולציה ובלי מספרים אקראיים).

מדדים לכל צעד, במרחב (קואורדינטות x_1<…<x_6 ווקטור המרווחים g_0..g_6, Σg = N_A − 6):
  M1  מרחק שריג L1:              Σ_i |x_i(t+1) − x_i(t)|
  M2  מספר קואורדינטות שהשתנו:     #{i : x_i(t+1) ≠ x_i(t)}
  M3  וקטור המרווחים הוא תמורה של הקודם:  sorted(g_{t+1}) = sorted(g_t)  (פעולה של S7)
  M4  תמורה קבועה σ ∈ S7 שמעבירה g_t ל־g_{t+1}: הספירה המקסימלית על פני 5,040 התמורות
  M5  הזזה קבועה בקואורדינטה: x_i(t+1) − x_i(t) = c, השכיחות של ההפרש השכיח ביותר בכל קואורדינטה
  M6  יחס המיזוג: מיקום Abc בפירוק הממוין, pos_t, מול כיוון הצעד sign(Δrank), χ²
  M7  הזזה קבועה ב־z: השכיחות של Δz השכיח ביותר
שימוש: python3 lattice_path.py <stage2_colex_formal.csv>"""
import sys, csv, itertools
from math import erfc, sqrt, lgamma, log, exp
from collections import Counter
import numpy as np
rows = sorted(csv.DictReader(open(sys.argv[1], encoding='utf-8')), key=lambda r: r['date'])
segs = {}
for r in rows: segs.setdefault(r['segment'], []).append(r)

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

def compare(name, cons, allpairs):
    """ממוצע על הזוגות העוקבים מול ממוצע על כל הזוגות; z לפי שונות הייחוס"""
    mu, sd = allpairs.mean(), allpairs.std(); m = len(cons); zst = (cons.mean() - mu) / (sd / sqrt(m)); p = erfc(abs(zst) / sqrt(2))
    return f"{name}: עוקבים {cons.mean():.4f} | כל הזוגות {mu:.4f} | z={zst:+.2f}, p={p:.3f}"

PERMS = list(itertools.permutations(range(7)))
for s, g in segs.items():
    if len(g) < 100: continue
    NA = int(g[0]['N_A']); n = len(g)
    X = np.array([[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] for r in g]); X.sort(1)
    G = np.column_stack([X[:, 0] - 1, np.diff(X, axis=1) - 1, NA - X[:, 5]])          # מרווחים (slack), Σ = N_A − 6
    Z = np.array([int(r['z=K*rank+d']) for r in g]); RK = np.array([int(r['rank']) for r in g]); A = np.array([int(r['Abc']) for r in g])
    I, J = np.triu_indices(n, 1); nonc = J - I > 1                                       # זוגות לא־עוקבים
    L1 = np.abs(X[J] - X[I]).sum(1); CH = (X[J] != X[I]).sum(1)
    SG = np.sort(G, 1); PERM = (SG[J] == SG[I]).all(1).astype(float)
    cons = J - I == 1
    print(f"\n=== {s} | {g[0]['date']} … {g[-1]['date']} | n = {n} | N_A = {NA} | זוגות עוקבים {cons.sum()} | זוגות לא־עוקבים {nonc.sum():,}")
    print('  ' + compare('M1 מרחק שריג L1', L1[cons], L1[nonc]))
    print('  ' + compare('M2 קואורדינטות שהשתנו', CH[cons], CH[nonc]))
    lam = PERM[nonc].mean() * cons.sum(); k3 = int(PERM[cons].sum())
    p3 = 1 - sum(exp(-lam) * lam ** j / exp(lgamma(j + 1)) for j in range(k3)) if k3 > 0 else 1.0
    print(f"  M3 g_(t+1) תמורה של g_t: {k3} צעדים מול {lam:.2f} צפויים לפי כל הזוגות | P(X ≥ {k3}) לפי Poisson = {p3:.3f}")
    # M4: תמורה קבועה σ, רק על הזוגות העוקבים שבהם וקטור המרווחים הוא תמורה
    idx = np.flatnonzero(PERM[cons] == 1)
    best = 0
    if len(idx):
        for p in PERMS:
            pp = list(p); best = max(best, int(sum((G[i + 1] == G[i][pp]).all() for i in idx)))
    print(f"  M4 תמורה קבועה σ ∈ S7: מתוך {cons.sum()} צעדים, {len(idx)} הם תמורה כלשהי; התמורה הטובה ביותר מסבירה {best}")
    # M5: התפלגות ההפרש x_i(t+1) − x_i(t) בעוקבים מול כל הזוגות, χ² לטיב התאמה (ערכים עם צפוי ≥ 5)
    sh = []
    for i in range(6):
        dcon = Counter((X[1:, i] - X[:-1, i]).tolist()); dref = Counter((X[J[nonc], i] - X[I[nonc], i]).tolist()); tot = nonc.sum(); m = n - 1
        keys = [k for k in dref if dref[k] / tot * m >= 5]; obs = np.array([dcon.get(k, 0) for k in keys] + [m - sum(dcon.get(k, 0) for k in keys)], float)
        exp_ = np.array([dref[k] / tot * m for k in keys] + [m - sum(dref[k] / tot * m for k in keys)], float)
        ok = exp_ > 0; x = float(((obs[ok] - exp_[ok]) ** 2 / exp_[ok]).sum()); df = int(ok.sum()) - 1
        sh.append(f"x{i+1}: χ²={x:.1f}, df={df}, p={gammaincc(df/2, x/2):.3f}")
    print('  M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): ' + ' | '.join(sh))
    # M6: pos(Abc)_t × כיוון הצעד. הכיוון תלוי במיקום הנוכחי גם בלי מסלול (rank גבוה → הבא נמוך יותר),
    #     לכן הייחוס הוא P(כיוון | pos_i) על כל הזוגות הלא־עוקבים (i<j), וההשוואה היא χ² לטיב התאמה של העוקבים.
    pos = np.array([1 + int((X[t] < A[t]).sum()) for t in range(n)]); sgn = np.sign(RK[1:] - RK[:-1])
    sref = np.sign(RK[J[nonc]] - RK[I[nonc]]); pref = pos[I[nonc]]
    naive_T = np.array([[int(((pos[:-1] == c) & (sgn == d)).sum()) for d in (-1, 1)] for c in sorted(set(pos[:-1].tolist()))]); naive_T = naive_T[naive_T.sum(1) >= 5]
    E0 = naive_T.sum(1, keepdims=True) * naive_T.sum(0, keepdims=True) / naive_T.sum(); x0 = float(((naive_T - E0) ** 2 / E0).sum())
    obs, exp_ = [], []
    for c in sorted(set(pos[:-1].tolist())):
        mc = pos[:-1] == c; rc = pref == c
        if mc.sum() < 5 or rc.sum() == 0: continue
        pdown = (sref[rc] == -1).mean(); obs += [int((sgn[mc] == -1).sum()), int((sgn[mc] == 1).sum())]; exp_ += [pdown * mc.sum(), (1 - pdown) * mc.sum()]
    obs = np.array(obs, float); exp_ = np.array(exp_, float); x = float(((obs - exp_) ** 2 / exp_).sum()); df = len(obs) // 2
    print(f"  M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²={x0:.2f} (p={gammaincc((len(naive_T)-1)/2, x0/2):.3f}) | מול ייחוס כל הזוגות: χ²={x:.2f}, df={df}, p={gammaincc(df/2, x/2):.3f}")
    # M7: הזזה קבועה ב־z
    dz = Counter((Z[1:] - Z[:-1]).tolist()); v, c = dz.most_common(1)[0]
    print(f"  M7 Δz השכיח ביותר: {v:,} מופיע {c} פעמים מתוך {n-1} (ערכי Δz שונים: {len(dz)})")
