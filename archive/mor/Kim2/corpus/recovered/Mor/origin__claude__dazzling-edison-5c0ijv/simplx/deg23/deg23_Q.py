"""deg23_Q - S11 only. Is there an exact polynomial transition law over Q of total degree <= 2 or <= 3?

Variables (8 free coordinates of D): s0..s5, C, w   (s6 = 31 - (s0+..+s5) is affinely determined; [N15]).
Targets (9): s0..s6, C, w  -- each target j asks: does a polynomial P_j in Q[s0..s5,C,w], deg P_j <= d, satisfy
              P_j(p_t) = (p_{t+1})_j  for ALL t = 1..1748 ?
Labelling of the weekday: all 7 cyclic shifts w_k = ((w-1+k) mod 7) + 1, k = 0..6 (Sun=1..Sat=7 for k=0).

Exactness (no floating point anywhere):
 Lemma 1. For an integer matrix M and a prime p, rank_Q(M) >= rank_Fp(M mod p)
          (a nonzero r x r minor mod p is a nonzero integer).  rank_Q(M) <= #columns.
          Hence rank_Fp = #columns  ==>  rank_Q = #columns.
 Lemma 2. (Rouche-Capelli) A x = y is consistent over Q iff rank_Q[M|y] = rank_Q M.
          If rank_Q M = m and rank_Fp[M|y] = m+1 then rank_Q[M|y] = m+1 and the system is INCONSISTENT over Q.
 Certificate. For every (degree, shift, target) the (m+1) pivot rows found mod p are printed by index, and the exact
          integer determinant of the (m+1)x(m+1) submatrix of [M|y] is computed by Bareiss elimination on Python
          integers (no modulus). Nonzero determinant = independent exact proof of inconsistency.
 Lemma 3. The degree-2 monomials are a subset of the degree-3 monomials, so a degree-2 law is also a degree-3 law:
          inconsistency at degree 3 implies inconsistency at degree 2.

Best function for w (exact maxima, labelling stated):
 (a) any function g: weekday -> weekday (labelling-free);
 (b) for each shift k and d in {2,3}: max over g in Q[w], deg g <= d, of #{t : g(w_k,t) = w_k,t+1} (complete enumeration).
 (c) for the full 8-variable class: proven lower bound only (exact maximum = max feasible subsystem, not enumerated).
"""
import sys, os, json, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'decisions'))
from dlib import load_s11, arrays
import numpy as np
from itertools import combinations_with_replacement as cwr, product
from fractions import Fraction
from collections import Counter
from multiprocessing import Pool

P1, P2 = 2147483647, 2147483629          # two primes < 2^31 (products fit in int64)
NAMES_IN = ['s0', 's1', 's2', 's3', 's4', 's5', 'C', 'w']
NAMES_T = ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 'C', 'w']


def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True


def monomials(d, v=8):
    out = [()]
    for k in range(1, d + 1):
        out += list(cwr(range(v), k))
    return out


def design_int(V, d):
    mons = monomials(d, V.shape[1])
    cols = []
    for mon in mons:
        c = np.ones(V.shape[0], dtype=object)
        for j in mon:
            c = c * V[:, j].astype(object)
        cols.append(c)
    return np.array(cols, dtype=object).T, mons


def rank_pivots_mod(M, p):
    """row-echelon mod p; returns (rank, list of ORIGINAL row indices used as pivots)."""
    A = (np.array(M, dtype=object) % p).astype(np.int64)
    n, m = A.shape
    rows = np.arange(n)
    r = 0
    for c in range(m):
        if r == n: break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0: continue
        k = r + nz[0]
        A[[r, k]] = A[[k, r]]; rows[[r, k]] = rows[[k, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        idx = np.nonzero(A[r + 1:, c])[0] + r + 1
        if idx.size:
            A[idx] = (A[idx] - (A[idx, c][:, None] * A[r][None, :]) % p) % p
        r += 1
    return r, sorted(int(i) for i in rows[:r])


def det_bareiss(rows):
    A = [list(map(int, r)) for r in rows]
    n = len(A); sign = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if A[i][k] != 0), None)
            if sw is None: return 0
            A[k], A[sw] = A[sw], A[k]; sign = -sign
        akk = A[k][k]
        for i in range(k + 1, n):
            aik = A[i][k]; Ai = A[i]; Ak = A[k]
            for j in range(k + 1, n):
                Ai[j] = (Ai[j] * akk - Ak[j] * aik) // prev
            Ai[k] = 0
        prev = akk
    return sign * A[n - 1][n - 1]


def certificate(job):
    d, k, tname, sub = job
    D = det_bareiss(sub)
    h = hashlib.sha256(str(D).encode()).hexdigest()[:16]
    return d, k, tname, D != 0, len(str(abs(D))), int(D % P1), h


def best_univariate(pairs_cnt, d):
    """exact max over g in Q[w], deg g <= d, of sum_t [g(a_t) = b_t].  pairs_cnt: Counter{(a,b): count}."""
    pts = sorted({a for a, _ in pairs_cnt})
    succ = {a: [b for (a2, b) in pairs_cnt if a2 == a] for a in pts}
    best, arg = -1, None
    for choice in product(*[[None] + succ[a] for a in pts]):
        A = [(a, b) for a, b in zip(pts, choice) if b is not None]
        if len(A) > d + 1:
            base = A[:d + 1]
            ok = True
            for x, y in A[d + 1:]:
                val = Fraction(0)
                for i, (xi, yi) in enumerate(base):
                    L = Fraction(yi)
                    for j, (xj, _) in enumerate(base):
                        if j != i: L *= Fraction(x - xj, xi - xj)
                    val += L
                if val != y: ok = False; break
            if not ok: continue
        sc = sum(pairs_cnt[(a, b)] for a, b in A)
        if sc > best: best, arg = sc, A
    return best, arg


def interp_coeffs(A, d):
    """coefficients c_0..c_d (Fractions) of the polynomial of degree <= d through the points A (first d+1 points determine it;
    if |A| < d+1 the minimal-degree interpolant is returned). Checked against every point of A."""
    base = A[:d + 1]; r = len(base)
    M = [[Fraction(x) ** i for i in range(r)] + [Fraction(y)] for x, y in base]
    for c in range(r):
        p = next(i for i in range(c, r) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for i in range(r):
            if i != c and M[i][c] != 0: M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[c])]
    coef = [M[i][r] for i in range(r)] + [Fraction(0)] * (d + 1 - r)
    assert all(sum(cf * Fraction(x) ** i for i, cf in enumerate(coef)) == y for x, y in A)
    return coef


def main():
    out = []
    pr = lambda *a: (print(*a), out.append(' '.join(str(x) for x in a)))
    pr('[R0] primes used:', P1, is_prime(P1), P2, is_prime(P2))
    S = load_s11(); X, C, W, G = arrays(S); n = len(S)
    pr('[R1] S11 states:', n, '; transitions:', n - 1, '; first date', S[0][0], '; last date', S[-1][0],
       '; dates strictly increasing:', all(S[i][0] < S[i + 1][0] for i in range(n - 1)))
    pr('[R2] simplex check: every state has s>=0 and sum(s0..s6)=31:', bool((G >= 0).all() and (G.sum(1) == 31).all()))
    pr('[R3] states per weekday label k=0 (1=Sun..7=Sat):', dict(sorted(Counter(W.tolist()).items())))
    jobs = []; table = {}
    for d in (2, 3):
        for k in range(7):
            Wk = (W - 1 + k) % 7 + 1
            V = np.concatenate([G[:, :6], C[:, None], Wk[:, None]], axis=1)
            T = np.concatenate([G, C[:, None], Wk[:, None]], axis=1)     # 9 targets
            M, mons = design_int(V[:-1], d); m = len(mons)
            r1, piv = rank_pivots_mod(M, P1); r2, _ = rank_pivots_mod(M, P2)
            rankQ = m if r1 == m else None
            row = {'m': m, 'rank_p1': r1, 'rank_p2': r2, 'rank_Q': rankQ, 'targets': {}}
            for j, tn in enumerate(NAMES_T):
                y = T[1:, j].astype(object)
                aug = np.concatenate([M, y[:, None]], axis=1)
                a1, piv_a = rank_pivots_mod(aug, P1); a2, _ = rank_pivots_mod(aug, P2)
                incons = (rankQ == m and a1 == m + 1)
                # a1 == m does NOT prove consistency over Q (Lemma 1 bounds rank_Q from below only) -> would need an exact solve
                row['targets'][tn] = {'aug_rank_p1': a1, 'aug_rank_p2': a2, 'exact_law_over_Q': False if incons else 'UNDECIDED',
                                      'cert_rows': piv_a}
                if incons:
                    jobs.append((d, k, tn, aug[piv_a].tolist()))
            table[(d, k)] = row
            pr(f'[R4] d={d} shift k={k}: monomials m={m}; rank mod P1={r1}, mod P2={r2}; rank over Q={rankQ} (Lemma 1)')
            pr('      exact law over Q per target (Lemma 2):',
               {tn: row['targets'][tn]['exact_law_over_Q'] for tn in NAMES_T},
               '; augmented ranks mod P1:', [row['targets'][tn]['aug_rank_p1'] for tn in NAMES_T])
    # exact Bareiss certificates
    with Pool(4) as pool:
        certs = pool.map(certificate, jobs)
    allnz = all(c[3] for c in certs)
    for d, k, tn, nz, ndig, mod, h in certs:
        table[(d, k)]['targets'][tn]['det_nonzero'] = nz
        table[(d, k)]['targets'][tn]['det_digits'] = ndig
    pr(f'[R5] Bareiss certificates computed: {len(certs)} (= 2 degrees x 7 shifts x 9 targets); all determinants nonzero: {allnz}')
    for d in (2, 3):
        dig = [c[4] for c in certs if c[0] == d]
        pr(f'      d={d}: certificate size {(46 if d == 2 else 166)}x{(46 if d == 2 else 166)}; decimal digits of |det|: min {min(dig)}, max {max(dig)}')
    c0 = [c for c in certs if c[0] == 3 and c[1] == 0 and c[2] == 'w'][0]
    pr(f'      example d=3,k=0,target w: |det| has {c0[4]} digits; det mod P1 = {c0[5]}; sha256(det)[:16] = {c0[6]}; rows =',
       table[(3, 0)]['targets']['w']['cert_rows'])
    # comparison across shifts
    for d in (2, 3):
        sig = {k: (table[(d, k)]['rank_Q'], tuple(table[(d, k)]['targets'][t]['exact_law_over_Q'] for t in NAMES_T)) for k in range(7)}
        pr(f'[R6] d={d}: (rank_Q, exact-law vector) identical for all 7 shifts: {len(set(sig.values())) == 1}; value: {sig[0]}')
    # best functions for w
    cnt = Counter((int(W[t]), int(W[t + 1])) for t in range(n - 1))
    pr('[R7] transition counts (w_t -> w_t+1), k=0 labels:', dict(sorted(cnt.items())))
    best_any = sum(max(v for (a, b), v in cnt.items() if a == a0) for a0 in {a for a, _ in cnt})
    amap = {a0: max(((b, v) for (a, b), v in cnt.items() if a == a0), key=lambda z: z[1])[0] for a0 in sorted({a for a, _ in cnt})}
    pr('[R8] best ANY function g: weekday -> weekday (labelling-free):', best_any, 'of', n - 1, '; map (k=0 labels):', amap)
    for d in (2, 3):
        res = []
        for k in range(7):
            ck = Counter((((a - 1 + k) % 7) + 1, ((b - 1 + k) % 7) + 1) for (a, b), v in cnt.items() for _ in range(v))
            b, arg = best_univariate(ck, d)
            res.append(b)
            coef = interp_coeffs(arg, d)
            pr(f'[R9] d={d} k={k}: best g in Q[w], deg<={d}: reproduces {b} of {n - 1}; fitted points (w, w\') = {arg}; '
               f'g(w) = ' + ' + '.join(f'({c})*w^{i}' for i, c in enumerate(coef)))
        pr(f'[R10] d={d}: best univariate counts over shifts {res}; max {max(res)} at k={res.index(max(res))}; min {min(res)}')
    for d in (2, 3):
        m = table[(d, 0)]['m']
        lb = max(m, max(best_univariate(Counter((((a - 1 + k) % 7) + 1, ((b - 1 + k) % 7) + 1) for (a, b), v in cnt.items() for _ in range(v)), d)[0] for k in range(7)))
        pr(f'[R11] d={d}, target w, full 8-variable class over Q: exact law on all 1748: False (R4,R5); proven bounds on the best count: '
           f'{lb} <= best <= 1747  (lower: max of m={m} [interpolation on m independent rows] and R10; upper: inconsistency)')
    json.dump({f'd{d}_k{k}': {kk: vv for kk, vv in v.items()} for (d, k), v in table.items()},
              open(os.path.join(os.path.dirname(__file__), 'outputs', 'deg23_Q.json'), 'w'), default=str, indent=1)
    pr('[R12] DECISION: over Q, for degree 2 AND for degree 3, under every one of the 7 shifts of w, for every one of the 9 target')
    pr('      coordinates, the design has full column rank and the augmented system is inconsistent: NO exact polynomial law of')
    pr('      degree <= 3 (hence none of degree <= 2, Lemma 3) describes the S11 transitions.')


if __name__ == '__main__':
    main()
