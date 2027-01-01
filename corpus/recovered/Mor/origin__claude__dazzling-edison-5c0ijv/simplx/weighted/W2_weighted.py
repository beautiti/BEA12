"""W2 - weighted transition operators (counts kept, nothing collapsed to yes/no) for three objects, each separately:
  (A) C_t -> C_t+1 on {1..7};  (B) h_t -> h_t+1 on the observed day gaps;  (C) weekly point b_k -> b_k+1 (Tuesday-anchored weeks).
 1. integer count matrix M; symmetry test M == M^T and the asymmetry |M - M^T|.
 2. row-normalised matrix P = D^-1 M (exact fractions) and its left Perron vector pi (pi P = pi, sum pi = 1), solved EXACTLY.
    (linear algebra on counts; no probabilistic model is assumed)
 3. exact characteristic polynomial of M (Faddeev-LeVerrier over Q); Perron root of M (largest real root, bisection on exact
    polynomial to 1e-12); eigenvalue moduli of P (numerical, numpy) - the only floating-point step, marked as such.
 4. threshold filtration on counts: G_k = undirected graph with edge {i,j} (i != j) iff max(M_ij, M_ji) >= k; loops listed;
    Betti numbers b0, b1 over F2 at every distinct threshold (persistence table).
 5. topological entropy of the subshift of finite type with adjacency A_k = [M >= k]: log of the Perron root of A_k,
    zeta function zeta(z) = 1 / det(I - z A_k) given by its exact polynomial det(I - z A_k).
 6. renewal growth of h: number of compositions of N with parts in a set G (exact DP), growth rate 1/z*, sum_{g in G} z*^g = 1."""
import os, csv, datetime, warnings, math
from fractions import Fraction as Fr
from collections import Counter
warnings.filterwarnings('ignore')
import numpy as np
import openpyxl
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), int(r[8])))
rows.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, (d, _) in enumerate(rows) if sg[d.isoformat()] == 'S11']
D = [rows[i][0] for i in idx]; Cs = [rows[i][1] for i in idx]; hs = [(rows[i][0] - rows[i - 1][0]).days for i in idx]
start = D[0] - datetime.timedelta(days=(D[0].weekday() - 1) % 7)
nW = (D[-1] - start).days // 7 + 1
B = [[0] * 7 for _ in range(nW)]
for d in D: k, j = divmod((d - start).days, 7); B[k][j] = 1
Wk = [''.join(map(str, b)) for b in B]

def charpoly(M):            # coefficients c0..cn of det(xI - M), c_n = 1 (Faddeev-LeVerrier, exact)
    n = len(M); A = [[Fr(v) for v in r] for r in M]; I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    c = [Fr(0)] * (n + 1); c[n] = Fr(1); Mk = [[Fr(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        Mk = [[sum(A[i][t] * Mk[t][j] for t in range(n)) + c[n - k + 1] * I[i][j] for j in range(n)] for i in range(n)]
        AM = [[sum(A[i][t] * Mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        c[n - k] = -sum(AM[i][i] for i in range(n)) / k
    return c
def peval(c, x): return sum(ci * x ** i for i, ci in enumerate(c))
def largest_root(c, hi):
    lo, hi = Fr(0), Fr(hi)
    if peval(c, hi) == 0: return float(hi)
    xs = [Fr(i, 1000) * hi for i in range(1001)]           # last sign change scanning down from hi
    for a, b in zip(reversed(xs[:-1]), reversed(xs[1:])):
        if peval(c, a) == 0: return float(a)
        if (peval(c, a) > 0) != (peval(c, b) > 0): lo, hi = a, b; break
    else: return 0.0
    for _ in range(45):
        m = (lo + hi) / 2
        if (peval(c, m) > 0) == (peval(c, hi) > 0): hi = m
        else: lo = m
    return float((lo + hi) / 2)
def rank_f2(rows_):
    rows_ = [int(''.join(map(str, r)), 2) for r in rows_ if any(r)]; r = 0
    while rows_:
        p = max(rows_)
        if p == 0: break
        rows_.remove(p); r += 1; t = p.bit_length() - 1
        rows_ = [x ^ p if (x >> t) & 1 else x for x in rows_]
    return r
def betti(nv, E):
    if not E: return nv, 0
    r = rank_f2([[1 if v in e else 0 for e in E] for v in range(nv)])
    return nv - r, len(E) - r
def solve_left(P):          # pi P = pi, sum pi = 1, exact
    n = len(P); A = [[P[j][i] - (1 if i == j else 0) for j in range(n)] for i in range(n)]; A[-1] = [Fr(1)] * n
    b = [Fr(0)] * (n - 1) + [Fr(1)]; M = [A[i] + [b[i]] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0: M[i] = [a - M[i][c] * bb for a, bb in zip(M[i], M[c])]
    return [M[i][n] for i in range(n)]

def analyse(name, seq):
    S = sorted(set(seq)); ix = {s: i for i, s in enumerate(S)}; n = len(S)
    M = [[0] * n for _ in range(n)]
    for a, b in zip(seq, seq[1:]): M[ix[a]][ix[b]] += 1
    print(f'===== {name}: states {S} ({n}); steps {len(seq) - 1}')
    print('1. count matrix M (rows = from, cols = to):')
    for s, r in zip(S, M): print(f'     {s}: {r}')
    asym = sum(abs(M[i][j] - M[j][i]) for i in range(n) for j in range(n)) // 2
    print(f'   M == M^T: {all(M[i][j] == M[j][i] for i in range(n) for j in range(n))}; sum over i<j of |M_ij - M_ji| = {asym}; '
          f'nonzero entries {sum(1 for r in M for v in r if v)} of {n * n}')
    live = [i for i in range(n) if sum(M[i]) > 0]
    if len(live) == n:
        P = [[Fr(v, sum(r)) for v in r] for r in M]
        pi = solve_left(P)
        print('2. left Perron vector pi of P (exact):', {S[i]: str(pi[i]) for i in range(n)})
        print('   pi (decimal):', {S[i]: round(float(pi[i]), 6) for i in range(n)}, '; pi P == pi exactly:',
              all(sum(pi[i] * P[i][j] for i in range(n)) == pi[j] for j in range(n)))
        ev = sorted(np.abs(np.linalg.eigvals(np.array([[float(v) for v in r] for r in P]))), reverse=True)
        print('   [numerical] eigenvalue moduli of P:', [round(float(e), 6) for e in ev])
    else:
        print('2. some state has no successor (last element); P not defined on it:', [S[i] for i in range(n) if i not in live])
    c = charpoly(M)
    print('3. det(xI - M) coefficients c0..cn (exact):', [str(v) for v in c])
    print('   Perron root of M:', round(largest_root(c, max(sum(r) for r in M) + 1), 9), '; max row sum', max(sum(r) for r in M))
    th = sorted({max(M[i][j], M[j][i]) for i in range(n) for j in range(n) if i != j and max(M[i][j], M[j][i]) > 0}, reverse=True)
    print('4. threshold filtration (k = minimum count): k | edges | loops (self-transitions with count >= k) | b0 | b1')
    for k in sorted(set(th) | {1}, reverse=True):
        E = [(i, j) for i in range(n) for j in range(i + 1, n) if max(M[i][j], M[j][i]) >= k]
        L = [S[i] for i in range(n) if M[i][i] >= k]
        b0, b1 = betti(n, E)
        print(f'     {k} | {[(S[i], S[j]) for i, j in E]} | {L} | {b0} | {b1}')
    print('5. subshift of finite type A_k = [M >= k]: k | Perron root | topological entropy log(root) | det(I - zA_k) coeffs')
    for k in sorted({1, 10, 100} | ({th[0]} if th else set())):
        A = [[1 if v >= k else 0 for v in r] for r in M]
        cA = charpoly(A); root = largest_root(cA, n + 1)
        zeta = [str(v) for v in reversed(cA)]          # det(I - zA) = z^n det(z^-1 I - A): reversed coefficients
        print(f'     {k} | {round(root, 9)} | {round(math.log(root), 9) if root > 0 else "-inf"} | {zeta}')
    return S, M

analyse('(A) C = Abc', Cs)
Sh, Mh = analyse('(B) h = day gap, element level', hs)
analyse('(C) weekly point b (Tue..Mon occupancy), week level', Wk)
print('===== 6. renewal growth of h (compositions of N with parts in G)')
for G in (sorted(set(hs)), [3, 4]):
    cnt = [1] + [0] * 70
    for N in range(1, 71): cnt[N] = sum(cnt[N - g] for g in G if g <= N)
    lo, hi = Fr(0), Fr(1)
    for _ in range(60):
        m = (lo + hi) / 2
        if sum(m ** g for g in G) < 1: lo = m
        else: hi = m
    z = float((lo + hi) / 2)
    print(f'   G = {G}: compositions of N = 7, 14, 28, 70: {cnt[7]}, {cnt[14]}, {cnt[28]}, {cnt[70]}; '
          f'z* = {z:.12f}; growth rate 1/z* = {1 / z:.12f}; entropy log(1/z*) = {math.log(1 / z):.12f}')
