"""Raw checks of numeric claims in pasted texts 2f6fb513ec (lag 1–20 autocorrelations), 4c90645d4e (z / dz stats),
c8725ffb76 (max per period, N_viable=16,273,488). Input: decisions/input_from_raw_S.csv (built from jspreadsheet.xlsx,
sha256 92ef2eb4…). z definition is the one in the owner-pasted KEY text: z = K·rank + (Abc−1).
'rank' is NOT defined in the pasted text; computed here as the colex rank of sorted (Q,W,E,R,T,y): sum C(c_i−1, i), i=1..6
(MY ASSUMPTION, labelled). K values tried side by side: 7 (pasted 'modern'), 49 (pasted 'historical')."""
import csv, math, statistics as st
rows = list(csv.DictReader(open('../decisions/input_from_raw_S.csv')))
C6 = 'Q W E R T y'.split(); cols = C6 + ['Abc']
X = {c: [int(r[c]) for r in rows] for c in cols}
def ac(v, k):
    a, b = v[:-k], v[k:]; return st.correlation(a, b)
print('n =', len(rows))
print('lag', *cols, sep='\t')
for k in (1, 2, 5, 10, 20): print(k, *[f'{ac(X[c], k):.4f}' for c in cols], sep='\t')
def rank(r): s = sorted(int(r[c]) for c in C6); return sum(math.comb(s[i] - 1, i + 1) for i in range(6))
t = list(range(len(rows)))
for K in (7, 49):
    z = [K * rank(r) + int(r['Abc']) - 1 for r in rows]; dz = [b - a for a, b in zip(z, z[1:])]
    print(f'K={K}: z mean {st.mean(z):.2f} sd {st.stdev(z):.2f} lag1 {ac(z,1):.4f} time-corr {st.correlation(t, z):.4f} | '
          f'dz mean {st.mean(dz):.2f} sd {st.stdev(dz):.2f} mean|dz| {st.mean(map(abs, dz)):.2f} lag1 {ac(dz,1):.4f}')
for lo, hi, name in (('0000', '2004-03-31', 'P1'), ('2004-04-01', '2011-12-31', 'P2'), ('2012-01-01', '9999', 'P3')):
    sub = [r for r in rows if lo <= r['date'] <= hi]
    print(name, len(sub), 'max(Q..y)=', max(int(r[c]) for r in sub for c in C6), 'max Abc=', max(int(r['Abc']) for r in sub))
print('C(37,6)*7 =', math.comb(37, 6) * 7)
