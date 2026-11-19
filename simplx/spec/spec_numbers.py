"""Every number used in SPEC.md, computed from the raw file. Deterministic; no sampling, no randomness.
Each printed line is tagged [N<k>] and SPEC.md cites the tag.
Usage: python3 -I spec_numbers.py   (from any directory; paths are relative to this file)
"""
import os, csv, datetime, warnings
from math import comb
from itertools import combinations
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, '..', 'data', 'jspreadsheet.xlsx')
SEG = os.path.join(HERE, '..', 'data', 'stage2_colex_formal.csv')
warnings.filterwarnings('ignore')
import openpyxl

ws = openpyxl.load_workbook(RAW, read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None:
        continue
    d = r[1]
    if isinstance(d, str):
        d = datetime.datetime.strptime(d.strip(), '%d/%m/%Y')
    rows.append((d.date(), tuple(sorted(int(v) for v in r[2:8])), int(r[8])))
seg = {}
with open(SEG) as f:
    for r in csv.DictReader(f):
        seg[r['date']] = r['segment']
rows.sort()
S = [(d, x, a) for d, x, a in rows if seg[d.isoformat()] == 'S11']
w = lambda d: (d.weekday() + 1) % 7 + 1           # Sun=1 .. Sat=7
n = len(S)
print(f'[N1] raw rows: {len(rows)}; S11 states: {n}; S11 transitions: {n-1}; dates {S[0][0]} .. {S[-1][0]}')
print(f'[N2] S11 max number: {max(max(x) for _, x, _ in S)}; Abc range: {min(a for *_, a in S)}..{max(a for *_, a in S)}')
wc = {k: sum(w(d) == k for d, _, _ in S) for k in range(1, 8)}
print(f'[N3] S11 states per weekday (1=Sun..7=Sat): {wc}; sum {sum(wc.values())}')
D = comb(37, 6)
print(f'[N4] |Delta| = C(37,6) = {D:,}; |D| = |Delta| * 7 * 7 = {D*49:,}')
cal = all((w(S[t][0]) - 1 + (S[t + 1][0] - S[t][0]).days) % 7 + 1 == w(S[t + 1][0]) for t in range(n - 1))
print(f'[N5] calendar identity w_(t+1) = w_t + (day gap) mod 7 holds on every S11 transition: {cal}')
img = {}
for t in range(n - 1):
    img.setdefault(w(S[t][0]), set()).add(w(S[t + 1][0]))
print(f'[N6] number of distinct w_(t+1) for each w_t: { {k: len(v) for k, v in sorted(img.items())} }')
cin = sum(a in x for _, x, a in S)
print(f'[N7] S11 states with C = Abc equal to an element of x (C and x on the same number line): {cin}')
st = [(x, a, w(d)) for d, x, a in S]
print(f'[N8] distinct states (x,C,w): {len(set(st))}; distinct x: {len(set(x for x, _, _ in st))}; '
      f'distinct (x,C): {len(set((x, a) for x, a, _ in st))}')
X = np.array([x for x, _, _ in st])
comp = 0
for i in range(n):
    le = (X[i] <= X).all(1)
    le[i] = False
    comp += int(le.sum())
print(f'[N9] ordered pairs of distinct observed states comparable in the Gale order on x: {comp:,} of {n*(n-1):,}')
print('[N10] unknowns per target coordinate for a polynomial map of total degree <= d in 8 variables, C(8+d,d), '
      'versus n-1 = 1748 equations:')
for d in range(1, 8):
    m = comb(8 + d, d)
    print(f'      d={d}: {m:5d} unknowns -> {"more equations than unknowns (falsifiable)" if m < n-1 else "unknowns >= equations (any data fit; not falsifiable)"}')
print('[N11] skew product per C-fibre: affine map in 6 free gap coordinates per target = 7 unknowns; transitions per source value of C:',
      {c: sum(st[t][1] == c for t in range(n - 1)) for c in range(1, 8)})
print('[N12] an affine map on an 8-dimensional affine space is fixed by 8+1 = 9 affinely independent points '
      '(9 unknowns per target coordinate: 8 coefficients + 1 constant)')
gaps = np.concatenate([X[:, :1] - 1, np.diff(X, axis=1) - 1, 37 - X[:, 5:]], axis=1)
print(f'[N13] S11 states with at least one gap s_i = 0 (on the boundary of the simplex): {int((gaps == 0).any(1).sum())} of {n}')
from itertools import permutations
P7 = list(permutations(range(7)))
mu_gap = np.array([gaps[:, 6 - i] for i in range(7)]).T          # gaps of mu(x) = 38 - x
mux = np.sort(38 - X, axis=1)
mu_ok = bool((np.concatenate([mux[:, :1] - 1, np.diff(mux, axis=1) - 1, 37 - mux[:, 5:]], axis=1) == mu_gap).all())
print(f'[N14] |S7| = {len(P7)} permutations of (s0..s6); mu: x -> 38-x acts on gaps as the reversal (6,5,4,3,2,1,0), '
      f'which is one of them: {tuple(range(6,-1,-1)) in P7}; checked on all S11 states: {mu_ok}')

# [N15] chart invariance: the space of polynomial functions of degree <= d on Delta does not depend on which gap is dropped.
# rank of the design matrix of degree <= d in (6 kept gaps, C, w) over F_37 on all 1749 S11 states, for each dropped gap.
from itertools import combinations_with_replacement
def rank_mod(M, p):
    M = M.copy() % p; r = 0
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if nz.size == 0: continue
        k = r + nz[0]; M[[r, k]] = M[[k, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        idx = np.nonzero(M[r + 1:, c])[0] + r + 1
        if idx.size: M[idx] = (M[idx] - np.outer(M[idx, c], M[r])) % p
        r += 1
        if r == M.shape[0]: break
    return r
Cw = np.array([[a, ww] for _, a, ww in st])
for d in (1, 2, 3):
    ranks = []
    for drop in range(7):
        V = np.concatenate([np.delete(gaps, drop, axis=1), Cw], axis=1)
        cols = [np.ones(n, dtype=np.int64)]
        for k in range(1, d + 1):
            for comb_ in combinations_with_replacement(range(8), k):
                c = np.ones(n, dtype=np.int64)
                for v in comb_: c = (c * V[:, v]) % 37
                cols.append(c)
        ranks.append(rank_mod(np.array(cols).T, 37))
    print(f'[N15] degree {d}: rank over F_37 of the degree-<=d design on the 1749 S11 states, dropping s0..s6 in turn: {ranks}; identical: {len(set(ranks)) == 1}')

# [N16] fibres of D over (C, w) that occur as SOURCES of transitions, and the unknowns of a degree-<=d polynomial in the 6 free gaps
from collections import Counter
fib = Counter((st[t][1], st[t][2]) for t in range(n - 1))
print(f'[N16] source fibres (C,w) with at least one transition: {len(fib)} of 49; transitions per fibre: min {min(fib.values())}, max {max(fib.values())}')
print(f'      fibres with w in (Tue=3, Sat=7): sizes {sorted(v for (c, ww), v in fib.items() if ww in (3, 7))}')
print(f'      unknowns of a degree-<=d polynomial in 6 gaps, C(6+d,d): { {d: comb(6 + d, d) for d in range(1, 8)} }')
for d in range(1, 8):
    m = comb(6 + d, d)
    print(f'      d={d}: fibres with more transitions than unknowns (falsifiable inside the fibre): {sum(v > m for v in fib.values())}')

# [N17] chronological windows: from each start t take transitions t, t+1, ... until the source design rows reach full rank m.
# If a law (with m parameters) holds on all transitions except e of them, every window that contains no exception recovers it
# exactly. An exception at transition u lies in at most S windows (S = longest window span), so if e*S < W (W = number of windows)
# at least one window is clean: the window search is GUARANTEED to recover any such law with e <= ceil(W/S) - 1 exceptions.
P37 = 37
chart = np.concatenate([gaps[:, :6], Cw], axis=1)          # s0..s5, C, w  (iota_37 / iota_Z chart)
def design_rows(V, d):
    cols = [np.ones(len(V), dtype=np.int64)]
    for k in range(1, d + 1):
        for comb_ in combinations_with_replacement(range(V.shape[1]), k):
            c = np.ones(len(V), dtype=np.int64)
            for v in comb_: c = (c * V[:, v]) % P37
            cols.append(c)
    return np.array(cols).T % P37
def windows(Mrows, m):
    spans = []
    N = len(Mrows)
    for t in range(N):
        basis = {}  # pivot col -> row
        k = t
        while k < N and len(basis) < m:
            r = Mrows[k].copy()
            for c, b in basis.items():
                if r[c]:
                    r = (r - r[c] * b) % P37
            nz = np.nonzero(r)[0]
            if nz.size:
                c = nz[0]; r = (r * pow(int(r[c]), P37 - 2, P37)) % P37
                for c2 in list(basis):
                    if basis[c2][c]:
                        basis[c2] = (basis[c2] - basis[c2][c] * r) % P37
                basis[c] = r
            k += 1
        if len(basis) < m:
            break
        spans.append(k - t)
    return spans
src_rows = chart[:-1]
for d, label in ((1, 'affine (H2/H4)'), (2, 'degree 2 (H1)'), (3, 'degree 3 (H1)')):
    M = design_rows(src_rows, d)
    m = M.shape[1]
    sp = windows(M, m)
    W, S = len(sp), max(sp)
    print(f'[N17] {label}: parameters m={m}; windows W={W}; longest span S={S}; '
          f'guaranteed recovery of a law with at most {-(-W // S) - 1} exceptions')

# [N18] size of the support space of a k-sparse polynomial of degree <= 7 in 8 variables (6435 monomials)
import math
for k in (20, 50):
    lg = (math.lgamma(6436) - math.lgamma(k + 1) - math.lgamma(6436 - k)) / math.log(10)
    sym = (math.lgamma(6436) - math.lgamma(k + 1) - math.lgamma(6436 - k)) / math.log(37)
    print(f'[N18] k={k}: number of supports C(6435,{k}) = 10^{lg:.1f}; naming a support costs {math.ceil(sym)} symbols of F_37; '
          f'description of a {k}-term law = {k} + {math.ceil(sym)} = {k + math.ceil(sym)} symbols vs {n-1} data symbols per target')
