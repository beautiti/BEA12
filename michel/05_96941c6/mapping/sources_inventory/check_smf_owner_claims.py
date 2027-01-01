"""Raw checks of numeric claims in SMF §12–18 (owner findings, copied verbatim there). Population as written: S11 = 1,749.
Input: ../decisions/input_from_raw_S.csv (from jspreadsheet.xlsx sha 92ef2eb4…).
Definitions used (from SMF §1/§4/§5 as I read them — each labelled):
 x = (Q,W,E,R,T,y) as stored; C = Abc; j = #{x_i < C}; y = sorted multiset x∪{C};
 m = Φ(x,C) = (y1−1, y2−y1, …, y7−y6, 37−y7)  (sum 36 = N_A−1, SH_2);  v_n = m_{n+1} − m_n;
 gap h_n = days between consecutive records; block break iff h_n ≥ 7 (AP_1 as quoted)."""
import csv, datetime as dt, math, collections as co, itertools as it
R = [r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment'] == 'S11']
print('n S11 =', len(R))
X = [tuple(int(r[c]) for c in 'Q W E R T y'.split()) for r in R]; Cs = [int(r['Abc']) for r in R]
D = [dt.date.fromisoformat(r['date']) for r in R]
print('x strictly increasing all:', all(all(a < b for a, b in zip(x, x[1:])) for x in X))
st = set(zip(X, Cs)); print('distinct (x,C):', len(st), '| distinct x:', len(set(X)))
h = [(b - a).days for a, b in zip(D, D[1:])]
br = [i for i, g in enumerate(h) if g >= 7]; print('gaps >=7:', len(br), '-> blocks:', len(br) + 1, '| gap values:', dict(sorted(co.Counter(h).items())))
print('M4 C<=x4 violations:', sum(c > x[3] for x, c in zip(X, Cs)), '| C range', min(Cs), max(Cs), '| C in x:', sum(c in x for x, c in zip(X, Cs)))
J = [sum(xi < c for xi in x) for x, c in zip(X, Cs)]; print('j counts:', dict(sorted(co.Counter(J).items())))
same = sum(a == b for a, b in zip(J, J[1:])); print(f'j_{{n+1}}=j_n: {same}/{len(J)-1} = {same/(len(J)-1):.4f}')
def phi(x, c): y = sorted(x + (c,)); return [y[0] - 1] + [b - a for a, b in zip(y, y[1:])] + [37 - y[-1]]
M = [phi(x, c) for x, c in zip(X, Cs)]; assert all(sum(m) == 36 for m in M)
V = [[b - a for a, b in zip(m1, m2)] for m1, m2 in zip(M, M[1:])]
def cos(a, b):
    na, nb = math.sqrt(sum(t * t for t in a)), math.sqrt(sum(t * t for t in b)); return sum(p * q for p, q in zip(a, b)) / (na * nb) if na and nb else None
cs = [c for c in (cos(a, b) for a, b in zip(V, V[1:])) if c is not None]
print(f'mean cos consecutive steps (all, across block breaks): {sum(cs)/len(cs):.4f} n={len(cs)}')
inb = set(br); cs2 = [cos(V[i], V[i + 1]) for i in range(len(V) - 1) if i not in inb and i + 1 not in inb]
cs2 = [c for c in cs2 if c is not None]; print(f'mean cos within blocks only: {sum(cs2)/len(cs2):.4f} n={len(cs2)}')
for k in range(6):
    vals = sorted(set(x[k] for x in X)); holes = [v for v in range(vals[0], vals[-1] + 1) if v not in vals]
    print(f'x{k+1} range {vals[0]}..{vals[-1]} holes {holes}')
WD = 'Mon Tue Wed Thu Fri Sat Sun'.split()
cls = co.Counter(f'{WD[a.weekday()]}->{WD[b.weekday()]}' for a, b in zip(D, D[1:])); print('step weekday classes:', cls.most_common(10))
# formal-space counts (S11: N_A=37, K=7)
nD = math.comb(37, 6) * 7; nM4 = sum(1 for x in it.combinations(range(1, 38), 6) for c in range(1, 8) if c <= x[3])
print('|D_S11| =', nD, '| after M4 =', nM4)
img = set()
for x in it.combinations(range(1, 38), 6):
    for c in range(1, 8): img.add(tuple(phi(x, c)))
print('|Im Φ| (all 1<=C<=7) =', len(img))
