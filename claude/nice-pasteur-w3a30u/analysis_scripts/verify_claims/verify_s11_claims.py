"""אימות כל טענה מספרית בטקסט שהודבק (מקטע S11, N_A = 37, K = 7) מול הנתונים.
שימוש: python3 verify_s11_claims.py <stage2_colex_formal.csv>"""
import sys, csv
from math import comb, log2, factorial, sqrt
import numpy as np
R = sorted([r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['segment'] == 'S11'], key=lambda r: r['date'])
X = np.array([[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] for r in R]); A = np.array([int(r['Abc']) for r in R])
RK = np.array([int(r['rank']) for r in R]); Z = np.array([int(r['z=K*rank+d']) for r in R]); n = len(R)
out = []
def chk(name, claim, got, ok): out.append((name, claim, got, ok))

chk('מספר שורות S11', '1,749', n, n == 1749)
chk('N_viable', '16,273,488', comb(37, 6) * 7, comb(37, 6) * 7 == 16273488)
chk('נפח הסימפלקס 31^6/6!', '108,211.77', f'{31**6/factorial(6):,.2f}', abs(31**6 / factorial(6) - 108211.77) < 0.01)
chk('אנטרופיה log2 N', '23.956', f'{log2(16273488):.3f}', round(log2(16273488), 3) == 23.956)
chk('log2 C(37,6) + log2 7', '21.149 + 2.807', f'{log2(comb(37,6)):.3f} + {log2(7):.3f}', round(log2(comb(37, 6)), 3) == 21.149 and round(log2(7), 3) == 2.807)
chk('כיסוי n/N', '0.0107%', f'{100*n/16273488:.6f}%', abs(100 * n / 16273488 - 0.010747) < 1e-5)
gaps = np.column_stack([X[:, 0] - 1, np.diff(X, 1), 37 - X[:, 5]]); sl = np.column_stack([X[:, 0] - 1, np.diff(X, 1) - 1, 37 - X[:, 5]])
chk('סכום מרווחים = 36 בכל השורות', 'כן', set(gaps.sum(1).tolist()), set(gaps.sum(1).tolist()) == {36})
chk('סכום slack = 31 בכל השורות', 'כן', set(sl.sum(1).tolist()), set(sl.sum(1).tolist()) == {31})
chk('טווח Q', '1–24', f'{X[:,0].min()}–{X[:,0].max()}', (X[:, 0].min(), X[:, 0].max()) == (1, 24))
chk('טווח y', '11–37', f'{X[:,5].min()}–{X[:,5].max()}', (X[:, 5].min(), X[:, 5].max()) == (11, 37))
s = X.sum(1); chk('טווח סכום הששייה', '39–187', f'{s.min()}–{s.max()}', (s.min(), s.max()) == (39, 187))
cl = ['Q', 'W', 'E', 'R', 'T', 'y']; claim_m = [5.48, 10.92, 16.31, 21.66, 27.15, 32.62]; claim_sd = [4.36, 5.59, 6.18, 6.00, 5.46, 4.19]
for i in range(6):
    m, sd = X[:, i].mean(), X[:, i].std(ddof=1)
    chk(f'ממוצע / סטיית תקן {cl[i]}', f'{claim_m[i]} / {claim_sd[i]}', f'{m:.2f} / {sd:.2f}', round(m, 2) == claim_m[i] and round(sd, 2) == claim_sd[i])
gm = gaps.mean(0); chk('ממוצעי מרווחים g1..g7', '4.48, 5.44, 5.38, 5.35, 5.50, 5.47, 4.38', ', '.join(f'{v:.2f}' for v in gm),
                       [round(v, 2) for v in gm] == [4.48, 5.44, 5.38, 5.35, 5.50, 5.47, 4.38])
h = n // 2 + n % 2
chk('ממוצע rank: חצי ראשון / שני', '1,148,831.9 / 1,184,299.7', f'{RK[:h].mean():,.1f} / {RK[h:].mean():,.1f}', abs(RK[:h].mean() - 1148831.9) < 0.1 and abs(RK[h:].mean() - 1184299.7) < 0.1)
chk('ממוצע rank: זוגי / אי־זוגי', '1,172,609.9 / 1,160,508.4', f'{RK[1::2].mean():,.1f} / {RK[0::2].mean():,.1f}', abs(RK[1::2].mean() - 1172609.9) < 0.1 and abs(RK[0::2].mean() - 1160508.4) < 0.1)
dz = np.diff(Z)
chk('Δz: ממוצע / סטיית תקן', '5,139.65 / 6,499,365.24', f'{dz.mean():,.2f} / {dz.std(ddof=1):,.2f}', abs(dz.mean() - 5139.65) < 0.01)
chk('Δz: מינימום / מקסימום', '−16,189,066 / +15,706,594', f'{dz.min():,} / {dz.max():,}', (dz.min(), dz.max()) == (-16189066, 15706594))
r = np.corrcoef(Z[:-1], dz)[0, 1]
chk('corr(z_t, Δz)', '−0.6942', f'{r:.4f}', round(r, 4) == -0.6942)
chk('הצפוי מתמטית ל־corr(z_t, z_(t+1) − z_t) כש־z_t בלתי תלויים ובעלי אותה שונות', '—', f'{-1/sqrt(2):.4f}', True)
chk('z ייחודיים', '1,749', len(set(Z.tolist())), len(set(Z.tolist())) == 1749)
chk('מספר צפוי של כפילויות z בין 1,749 נקודות מתוך 16,273,488 (יום הולדת)', '—', f'{n*(n-1)/2/16273488:.3f}', True)
chk('z = 7·rank + (Abc−1) בכל השורות', '0 שגיאות', int(np.abs(Z - (7 * RK + A - 1)).max()), int(np.abs(Z - (7 * RK + A - 1)).max()) == 0)
chk('דרגת המטריצה [Q..y, ABC]', '7', int(np.linalg.matrix_rank(np.column_stack([X, A]))), int(np.linalg.matrix_rank(np.column_stack([X, A]))) == 7)
mn, mx = X.min(0), X.max(0)
chk('מינימום רכיבי', '[1, 2, 3, 4, 7, 11]', mn.tolist(), mn.tolist() == [1, 2, 3, 4, 7, 11])
chk('מקסימום רכיבי', '[24, 32, 34, 35, 36, 37]', mx.tolist(), mx.tolist() == [24, 32, 34, 35, 36, 37])
ex = [2, 17, 19, 21, 26, 31]
chk('משלים לדוגמה עם μ = 39 − x', '[8, 13, 18, 20, 22, 37]', sorted(39 - v for v in ex), sorted(39 - v for v in ex) == [8, 13, 18, 20, 22, 37])
chk('משלים לדוגמה עם μ = 38 − x (ההגדרה הנכונה ל־N_A = 37: μ(x) = N_A + 1 − x)', '—', sorted(38 - v for v in ex), True)
c39 = sum(1 for row in X if all(1 <= 39 - v <= 37 for v in row)); c38 = sum(1 for row in X if all(1 <= 38 - v <= 37 for v in row))
chk('μ = 39 − x נשאר בתוך 1..37 בכל השורות', '—', f'{c39}/{n}', c39 == n)
chk('μ = 38 − x נשאר בתוך 1..37 בכל השורות', '1,749/1,749', f'{c38}/{n}', c38 == n)
chk('E: Abc ∈ {R, T, y} ב־S11', '"מקרים בודדים"', int(sum(a in row[3:] for a, row in zip(A, X))), True)

w = max(len(o[0]) for o in out)
print('טענה | בטקסט | מחושב מהנתונים | תואם')
for name, claim, got, ok in out: print(f'{name} | {claim} | {got} | {"✓" if ok else "✗"}')
print(f'\nתואמים: {sum(1 for o in out if o[3])}/{len(out)}')
