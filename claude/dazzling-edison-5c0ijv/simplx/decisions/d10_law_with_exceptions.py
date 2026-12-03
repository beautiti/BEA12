"""d10 - the criterion "law with exceptions", run on S11.
A law with m parameters that reproduces k of the n transitions exactly (e = n - k exceptions) is a law and not a fit iff
  (i)  k > m                                   (the reproduced set is over-determined: more equations than parameters), and
  (ii) m + sym(C(n, e)) + e < n                (description = parameters + names of the exceptions + their values,
                                                in symbols of F_37, shorter than the n data symbols).
Search (deterministic, covers every chronological window): from every start t take transitions t, t+1, ... until the source
design rows reach rank m; the unique law through that window is evaluated on ALL n transitions; k = number reproduced.
Guarantee: a law with e exceptions is found whenever e * S < W (S = longest window, W = number of windows).
  (iii) k > k_const, where k_const = the number of transitions reproduced by the best CONSTANT law (a law that does not
       depend on the source state at all). Without (iii), (ii) is met by any law that only exploits a frequent target value.
Classes run here: degree 2 (user's degrees 2-7; m = 45) and affine (user's HNF / A,b request; m = 9), each target separately."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *

p = 37
S = load_s11(); X, C, W, G = arrays(S); n = len(S) - 1
V = np.concatenate([G[:, :6], C[:, None], W[:, None]], axis=1)
names = ['s0', 's1', 's2', 's3', 's4', 's5', 'C', 'w']
Y = V[1:] % p

def sym(N):
    t, q = 0, 1
    while q < N:
        q *= p; t += 1
    return t

def solve_multi(A, B):
    A = A.copy() % p; B = B.copy() % p; m = A.shape[0]
    for c in range(m):
        k = c + np.nonzero(A[c:, c])[0][0]
        A[[c, k]] = A[[k, c]]; B[[c, k]] = B[[k, c]]
        inv = pow(int(A[c, c]), p - 2, p)
        A[c] = A[c] * inv % p; B[c] = B[c] * inv % p
        idx = np.nonzero(A[:, c])[0]; idx = idx[idx != c]
        if idx.size:
            f = A[idx, c].copy()
            A[idx] = (A[idx] - np.outer(f, A[c])) % p; B[idx] = (B[idx] - np.outer(f, B[c])) % p
    return B

for d, label in ((1, 'affine (A, b)'), (2, 'degree 2')):
    M = design(V[:-1], d, p); m = M.shape[1]
    best = np.zeros(8, dtype=int); bestcoef = [None] * 8; spans = []
    from itertools import combinations_with_replacement as cwr
    mon = ['1'] + ['*'.join(names[i] for i in c) for k_ in range(1, d + 1) for c in cwr(range(8), k_)]
    for t in range(n):
        basis = {}; rows = []; k = t
        while k < n and len(basis) < m:
            r = M[k].copy()
            for c, b in basis.items():
                if r[c]: r = (r - r[c] * b) % p
            nz = np.nonzero(r)[0]
            if nz.size:
                c = nz[0]; r = r * pow(int(r[c]), p - 2, p) % p
                for c2 in list(basis):
                    if basis[c2][c]: basis[c2] = (basis[c2] - basis[c2][c] * r) % p
                basis[c] = r; rows.append(k)
            k += 1
        if len(basis) < m:
            break
        spans.append(k - t)
        coef = solve_multi(M[rows], Y[rows])
        pred = (M @ coef) % p
        hit = (pred == Y).sum(0)
        for j in range(8):
            if hit[j] > best[j]:
                best[j] = hit[j]; bestcoef[j] = coef[:, j].copy()
    Wn, Sx = len(spans), max(spans)
    print(f'{label}: parameters m = {m}; windows W = {Wn}; longest window S = {Sx}; guaranteed to find any law with at most {-(-Wn // Sx) - 1} exceptions')
    for j, nm in enumerate(names):
        k = int(best[j]); e = n - k
        L = m + sym(comb(n, e)) + e
        vals, cnt = np.unique(Y[:, j], return_counts=True)
        kconst = int(cnt.max())                      # best law that ignores the source state entirely: f_j = constant
        law_ii = (k > m) and (L < n)
        law = law_ii and (k > kconst)
        print(f'   target {nm}: best law over all windows reproduces k = {k} of {n} (exceptions e = {e}); k > m: {k > m}; '
              f'description {L} {"<" if L < n else ">="} {n}; (i)+(ii): {law_ii}; best constant law reproduces {kconst}; '
              f'(iii) k > {kconst}: {k > kconst}; LAW WITH EXCEPTIONS: {law}')
        if law_ii:
            terms = [f'{int(c)}*{mon[i]}' for i, c in enumerate(bestcoef[j]) if c]
            print(f'      the law (mod 37): {nm}\' = ' + ' + '.join(terms))
            vars_used = sorted({v for i, c in enumerate(bestcoef[j]) if c for v in mon[i].split('*') if v != '1'})
            print(f'      variables the law depends on: {vars_used}')
            tv = Y[:, j]
            vals, cnt = np.unique(tv, return_counts=True)
            print(f'      most frequent target value of {nm}\' and its count: {int(vals[cnt.argmax()])} x {int(cnt.max())}')
print()
print('DECISION: computed on S11, criterion (i)+(ii) alone is NOT sufficient: it accepts laws that reproduce fewer transitions')
print('than a constant (they only exploit a frequent target value). With (iii) added the criterion separates a dependence on the')
print('source state from a frequent value; the targets that meet (i)+(ii)+(iii) are marked LAW WITH EXCEPTIONS: True above.')
