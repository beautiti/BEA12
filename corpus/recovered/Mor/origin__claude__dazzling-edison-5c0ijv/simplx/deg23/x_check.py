"""x_check - does the 7th gap s6 add an element or a degree of freedom? Computed on S11:
 (1) s <-> x is a bijection: x_k = k + s0+..+s_{k-1}; s6 = 37 - x6 = 31 - (s0+..+s5) (no new information).
 (2) degrees of freedom: affine rank of the 1749 observed x in Q^6, and of the observed s in Q^7.
 (3) counting: #{s in Z>=0^7, sum 31} = C(37,6) = #{6-subsets of [37]};  a 5-dof model (6 parts, sum 31) would give C(36,5).
 (4) the degree-2 and degree-3 test re-run with x1..x6 as INPUTS and x1'..x6' as TARGETS (no s at all), 7 shifts of w,
     rank over Q by Lemma 1 / inconsistency by Lemma 2 of deg23_Q.py (two primes)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'decisions'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import load_s11, arrays
from deg23_Q import design_int, rank_pivots_mod, P1, P2
import numpy as np
from math import comb
S = load_s11(); X, C, W, G = arrays(S); n = len(S)
rec = np.stack([np.arange(1, 7) + np.cumsum(G[t, :6]) for t in range(n)])
print('(1) x reconstructed from s0..s5 equals the raw x on all states:', bool((rec == X).all()),
      '; s6 == 37 - x6 on all states:', bool((G[:, 6] == 37 - X[:, 5]).all()),
      '; s6 == 31 - (s0+..+s5) on all states:', bool((G[:, 6] == 31 - G[:, :6].sum(1)).all()))
def affine_rank(P):
    D = (P - P[0]).astype(object)
    return rank_pivots_mod(D, P1)[0]
print('(2) affine rank of the observed x in Q^6:', affine_rank(X), '; affine rank of the observed s in Q^7:', affine_rank(G),
      '(Lemma 1: rank mod p = full => exact over Q)')
print('(3) #lattice points of the 6-simplex {s in Z>=0^7: sum 31} = C(37,6) =', comb(37, 6),
      '; #6-subsets of [37] =', comb(37, 6), '; a 5-dof simplex {Z>=0^6: sum 31} would have C(36,5) =', comb(36, 5))
for d in (2, 3):
    for k in range(7):
        Wk = (W - 1 + k) % 7 + 1
        V = np.concatenate([X, C[:, None], Wk[:, None]], axis=1)       # inputs: x1..x6, C, w  (8 variables)
        M, mons = design_int(V[:-1], d); m = len(mons)
        r1 = rank_pivots_mod(M, P1)[0]; r2 = rank_pivots_mod(M, P2)[0]
        aug = [rank_pivots_mod(np.concatenate([M, V[1:, j:j + 1].astype(object)], axis=1), P1)[0] for j in range(8)]
        law = ['NO' if (r1 == m and a == m + 1) else 'UNDECIDED' for a in aug]
        print(f'(4) inputs x1..x6,C,w  d={d} k={k}: m={m}; rank mod P1={r1}, P2={r2}; augmented ranks (x1..x6,C,w) = {aug}; exact law: {law}')
