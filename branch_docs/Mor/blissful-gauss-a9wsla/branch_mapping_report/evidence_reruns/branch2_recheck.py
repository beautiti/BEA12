import sys, datetime, itertools, math
from fractions import Fraction as F
from decimal import Decimal, getcontext
from math import comb
import openpyxl
getcontext().prec = 60
wb = openpyxl.load_workbook(sys.argv[1], data_only=True); ws = wb.worksheets[0]
rows = []
for r in ws.iter_rows(min_row=2, values_only=True):
    if r[0] is None: continue
    rid = int(r[0]); d = r[1]
    if isinstance(d, str):
        dd, mm, yy = map(int, d.strip().split('/')); d = datetime.date(yy, mm, dd)
    elif isinstance(d, datetime.datetime): d = d.date()
    v = [int(str(t).strip()) for t in r[2:9]]
    rows.append((d, rid, v[:6], v[6]))
rows.sort()
print("rows", len(rows))
# S11 model-free: last maximal run with Abc<=7
i = len(rows) - 1
while i >= 0 and rows[i][3] <= 7: i -= 1
S = rows[i+1:]; n = len(S)
print("S11 n", n, S[0][0], S[-1][0], "last Abc>7:", rows[i][0], rows[i][3])
X = [s[2] for s in S]; A = [s[3] for s in S]
def colex(x): return sum(comb(x[k]-1, k+1) for k in range(6))
z = [7*colex(x) + a - 1 for x, a in zip(X, A)]
# 01 volume
print("01 Vol exact", F(31**6, 720), float(F(31**6, 720)))
# 03/06 Q>23 count in Delta
print("06 Q>23 tuples", comb(37-23, 6), "C(13,6)", comb(13,6))
# E7 pass %
e7rej = sum(1 for x in itertools.combinations(range(1,38),6) if not (41 <= sum(x) <= 182))
print("03 E7 rejected tuples", e7rej, "states", 7*e7rej, "pass% =", Decimal(comb(37,6)-e7rej)/Decimal(comb(37,6))*100)
# row sum stats
sm = [sum(x) for x in X]; mu = F(sum(sm), n)
var0 = sum((F(s)-mu)**2 for s in sm)/n; var1 = sum((F(s)-mu)**2 for s in sm)/(n-1)
print("06 rowsum mean", float(mu), "std0", Decimal(var0.numerator)/Decimal(var0.denominator)**0 and (Decimal(var0.numerator)/Decimal(var0.denominator)).sqrt(), "std1", (Decimal(var1.numerator)/Decimal(var1.denominator)).sqrt())
# correlations (exact fractions)
def corr(a, b):
    m = len(a); ma = F(sum(a), m); mb = F(sum(b), m)
    c = sum((F(p)-ma)*(F(q)-mb) for p, q in zip(a, b)); va = sum((F(p)-ma)**2 for p in a); vb = sum((F(q)-mb)**2 for q in b)
    return float(c) / math.sqrt(float(va)*float(vb))
dz = [z[t+1]-z[t] for t in range(n-1)]
print("10 S11 corr(dz,dz+1)", round(corr(dz[:-1], dz[1:]), 6), "corr(z,dz)", round(corr(z[:-1], dz), 6))
W = [k for k, s in enumerate(S) if 3649 <= s[1] <= 3976]
zw = [z[k] for k in W]; dzw = [zw[t+1]-zw[t] for t in range(len(zw)-1)]
print("10 W328 n", len(W), "corr(dz,dz+1)", round(corr(dzw[:-1], dzw[1:]), 6))
# 12 entropy
l2 = lambda v: Decimal(v).ln()/Decimal(2).ln()
print("12 log2 C(37,6)", l2(comb(37,6)), " log2|D|", l2(7*comb(37,6)), " 6log2 37", 6*l2(37), " gap", 6*l2(37)+l2(7)-l2(7*comb(37,6)))
# 11 dual rank
def lex(x):
    r = 0; prev = 0
    for k in range(6):
        for v in range(prev+1, x[k]): r += comb(37-v, 5-k)
        prev = x[k]
    return r
ok_colex = ok_lex = 0; N = comb(37,6)
for x in itertools.combinations(range(1,38),6):
    m = tuple(38 - t for t in reversed(x))
    if colex(m) == N-1-colex(x): ok_colex += 1
    if colex(m) == N-1-lex(x): ok_lex += 1
print("11 dual: colex form holds", ok_colex, " lex form holds", ok_lex, "of", N)
print("11 39-x stays in [1,37]:", sum(1 for x in X if min(39-t for t in x) >= 1 and max(39-t for t in x) <= 37), "of", n)
# 11 slack permutation symmetry: does a permutation of slack coords map Delta onto Delta?
def slack(x): return [x[0]-1] + [x[k]-x[k-1]-1 for k in range(1,6)] + [37-x[5]]
def unslack(s):
    x = []; c = 0
    for k in range(6): c += s[k] + 1; x.append(c)
    return tuple(x)
bad = 0
for x in itertools.islice(itertools.combinations(range(1,38),6), 0, None, 97):
    s = slack(x); s2 = s[1:] + s[:1]; y = unslack(s2)
    if not (all(1 <= t <= 37 for t in y) and all(y[k] < y[k+1] for k in range(5))): bad += 1
print("11 cyclic slack permutation keeps Delta (sampled every 97th, deterministic):", bad == 0)
# 08 holes
for k, nm in enumerate("QWERTy"):
    col = [x[k] for x in X]; holes = sorted(set(range(min(col), max(col)+1)) - set(col))
    print("08 holes", nm, holes)
# 02/06 filters
def fails(x, a):
    Q,Wv,E,R,T,y = x; f=[]
    if a in (R,T,y): f.append("E2")
    if not Q <= 23: f.append("E4")
    if not y >= 11: f.append("E5")
    if not (T-Q > 4 and y-Wv > 4): f.append("E6")
    if not 41 <= sum(x) <= 182: f.append("E7")
    if not R >= a: f.append("E3")
    return f
bad = [(S[k][0], X[k], A[k], fails(X[k], A[k])) for k in range(n) if fails(X[k], A[k])]
print("06 rows failing any filter", len(bad)); [print("   ", b) for b in bad]
print("    Q max", max(x[0] for x in X))
# 14 Mobius: chain counterexample [1..6] -> [1,2,3,4,6,7]
x0 = (1,2,3,4,5,6); y0 = (1,2,3,4,6,7)
inter = [v for v in itertools.product(*[range(a, b+1) for a, b in zip(x0, y0)]) if all(v[k] < v[k+1] for k in range(5))]
print("14 interval", x0, y0, "elements", inter)
# 3 iid expectations (analytic, for reference only)
print("03 analytic under iid (reference the audit used):", -1/math.sqrt(2), -0.5, -2/math.sqrt(6), 0.5+1/math.pi)
# 09 bad row
for r in rows:
    if any(r[2][k] >= r[2][k+1] for k in range(5)): print("09 unsorted row", r)
