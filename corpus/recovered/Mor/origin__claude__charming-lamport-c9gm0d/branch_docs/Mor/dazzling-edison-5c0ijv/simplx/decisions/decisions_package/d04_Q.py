"""d04 - what is Q in this system, and what is its role?
Delta is a set of INTEGER points: Delta subset Z^7 subset Q^7. Q is the field of fractions of Z, i.e. the arithmetic of
the integer coordinates WITHOUT reduction modulo any number. F_37 (the user's table) is the reduction of the same integers
mod 37. A law over F_37 is a law about residues; a law over Q is a law about the integers themselves.
Computed on S11: for the degree-2 polynomial map class (45 monomials in s0..s5, C, w), the exact rank over Q (fraction-free
elimination on Python integers) and over F_37, and per target coordinate whether a degree-2 law exists over Q and over F_37.
Any difference between the two columns is caused by the reduction mod 37, not by the system."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *

S = load_s11(); X, C, W, G = arrays(S); n = len(S)
V = np.concatenate([G[:, :6], C[:, None], W[:, None]], axis=1)
names = ['s0', 's1', 's2', 's3', 's4', 's5', 'C', 'w']
# rational affine hull of Delta: rank of [1 | s] over Q on the 7 vertices
verts = [[1] + [31 if j == i else 0 for j in range(7)] for i in range(7)]
print('affine dimension of Delta over Q (rank of [1|vertex] - 1):', rank_Q(verts) - 1)
print('every observed coordinate is an integer:', bool(np.issubdtype(V.dtype, np.integer)), '; range s:', int(G.min()), '..', int(G.max()),
      '; C:', int(C.min()), '..', int(C.max()), '; w:', int(W.min()), '..', int(W.max()))
print('values of s that are equal mod 37 but different as integers: none, since 0 <= s <= 31 < 37:', bool(G.max() < 37))
d = 2
src, tgt = V[:-1], V[1:]
# integer design (no reduction)
cols = [np.ones(n - 1, dtype=object)]
from itertools import combinations_with_replacement as cwr
for k in range(1, d + 1):
    for cmb in cwr(range(8), k):
        c = np.ones(n - 1, dtype=object)
        for j in cmb:
            c = c * src[:, j].astype(object)
        cols.append(c)
MZ = np.array(cols, dtype=object).T
m = MZ.shape[1]
rQ = rank_Q(MZ.tolist())
r37 = rank_mod(design(src, d, 37), 37)
print(f'degree {d}: monomials {m}; rank over Q = {rQ}; rank over F_37 = {r37}')
for j, nm in enumerate(names):
    aug = np.concatenate([MZ, tgt[:, j:j + 1].astype(object)], axis=1)
    cQ = rank_Q(aug.tolist()) == rQ
    aug37 = np.concatenate([design(src, d, 37), (tgt[:, j:j + 1] % 37)], axis=1)
    c37 = rank_mod(aug37, 37) == r37
    print(f'   target {nm}: degree-2 law exists over Q: {cQ}; over F_37: {c37}')
print()
print('DECISION: Q is the native arithmetic of the integer lattice Z^7 that contains Delta (no wrap-around). F_37 is the')
print('reduction mod 37 declared in the user\'s table. Both are computed; agreement of the two columns above shows the result')
print('at degree 2 does not depend on the reduction mod 37.')
