"""בדיקה פורמלית של מחזוריות ב־Abc (ההשערה: Abc מתנהג כשעון פנימי של המערכת).
1. פריודוגרמה (Schuster 1898) של Abc בתוך כל מקטע, ומבחן g של Fisher (1929) לרכיב מחזורי נסתר:
   g = max I(f_k) / Σ I(f_k),  P(g > x) = Σ_{j=1..⌊1/x⌋} (−1)^{j−1} C(m, j) (1 − j·x)^{m−1}
2. אותו מבחן על הסדרה המאוחדת z (4,558 שורות), ובדיקה ספציפית של התדר f = 1/7 שדווח בקובץ 46.
3. "צעד שעון": אם Abc הוא שעון, אז ΔAbc mod K צריך להיות מרוכז בערך אחד. מבחן χ² מול אחידות, וחלק הצעד השכיח ביותר.
שימוש: python3 abc_periodicity.py <stage2_colex_formal.csv>"""
import sys, csv
from math import comb, lgamma, log, exp
import numpy as np
rows = sorted(csv.DictReader(open(sys.argv[1], encoding='utf-8')), key=lambda r: r['date'])

def fisher_g(x):
    x = np.asarray(x, float); x = x - x.mean(); n = len(x)
    I = np.abs(np.fft.rfft(x)) ** 2 / n; I = I[1:(n - 1) // 2 + 1]; m = len(I)   # בלי תדר 0 ונייקוויסט
    g = I.max() / I.sum(); k = int(I.argmax()) + 1
    p = sum((-1) ** (j - 1) * comb(m, j) * (1 - j * g) ** (m - 1) for j in range(1, int(1 / g) + 1))
    return g, k / n, n / k, max(0.0, min(1.0, p)), I, m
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

segs = {}
for r in rows: segs.setdefault(r['segment'], []).append(r)
print('1. מחזוריות ב־Abc בתוך כל מקטע: מבחן g של Fisher (רכיב מחזורי אחד חזק ביותר)')
for s, g in segs.items():
    if len(g) < 100: continue
    a = [int(r['Abc']) for r in g]; gg, f, T, p, I, m = fisher_g(a)
    k7 = round(len(a) / 7); share7 = I[k7 - 1] / I.sum() if 1 <= k7 <= m else float('nan')
    print(f"  {s}: n={len(a)} | g={gg:.4f} | התדר החזק ביותר f={f:.4f} (מחזור {T:.2f} שורות) | p={p:.3f} | משקל התדר 1/7 בספקטרום: {share7:.4f} (ממוצע לתדר: {1/m:.4f})")
print('\n2. הסדרה המאוחדת z (4,558 שורות), כמו בקובץ 46')
z = [int(r['z=K*rank+d']) for r in rows]; gg, f, T, p, I, m = fisher_g(z)
k7 = round(len(z) / 7)
print(f"  g={gg:.4f} | התדר החזק ביותר f={f:.5f} (מחזור {T:.1f} שורות) | p={p:.3g}")
print(f"  התדר f = 1/7: עוצמה {I[k7-1]:.3e} | דירוג בין {m} התדרים: {int((I > I[k7-1]).sum()) + 1} | משקל בספקטרום {I[k7-1]/I.sum():.5f} (ממוצע לתדר {1/m:.5f})")
print('\n3. "צעד שעון": ΔAbc mod K בין שורות עוקבות. שעון ⇔ צעד אחד דומיננטי')
for s, g in segs.items():
    if len(g) < 100: continue
    K = int(g[0]['K']); a = [int(r['Abc']) for r in g]
    st = np.bincount([(a[i + 1] - a[i]) % K for i in range(len(a) - 1)], minlength=K); e = st.sum() / K
    x = float(((st - e) ** 2 / e).sum()); p = gammaincc((K - 1) / 2, x / 2)
    print(f"  {s} (K={K}): הצעד השכיח {int(st.argmax())} ב־{100*st.max()/st.sum():.1f}% מהמעברים (אחיד: {100/K:.1f}%) | χ²={x:.1f}, df={K-1}, p={p:.3f}")
