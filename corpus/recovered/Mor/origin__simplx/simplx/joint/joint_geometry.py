"""Is S11 'a one-dimensional linear path embedded in a three-variable product space'? Algebraic and geometric proofs.
Joint state on one clock: x_t = (s_t, C_t, phi_t, Delta_t)  (s = gaps of QWERTY, C = Abc, h = (phase, interval)).
P1 (combinatorial/algebraic) the transition graph x_t -> x_(t+1) is a path, and WHY: it follows from distinctness alone.
P2 (geometric) affine dimension of the observed joint points: in the integer chart and in the structure-faithful chart
   (s in 31*Delta_6, C as (c-1, 7-c) in 6*Delta_1, phase as vertex e_phi of Delta_6 so that Z/7 acts by a lattice
   automorphism, interval Delta as an integer). Collinear iff the affine dimension is 1.
P3 (geometric) the product 31*Delta_6 x 6*Delta_1 is not a simplex: count its vertices against dimension + 1.
P4 (geometric) (s, C) as ONE simplex point: x (+) {C} -> 36*Delta_7; is the position mark of C needed (injectivity without it)?"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'structure_Ch'))
from dlib import *
from itertools import combinations, product as iprod

S = load_s11(); X, C, W, G = arrays(S); n = len(S)
dates = [d for d, _, _ in S]
phi = np.array([(d.weekday() - 1) % 7 for d in dates])
Dl = np.array([0] + [(dates[t] - dates[t - 1]).days for t in range(1, n)])
idx = np.arange(1, n)                                  # Delta defined from the 2nd observation
J = [tuple(G[t].tolist()) + (int(C[t]), int(phi[t]), int(Dl[t])) for t in idx]
V = len(set(J)); E = len(set(zip(J, J[1:])))
print('P1. vertices (distinct joint states):', V, 'of', len(J), '; edges (distinct transitions):', E)
print('    proof: if all states are distinct, x_t -> x_(t+1) uses each state as a source at most once and as a target at most')
print('    once, so out-degree <= 1 and in-degree <= 1; the graph is connected (consecutive t) with |E| = |V| - 1, hence a tree')
print('    with maximum degree 2: a path. Its homology is H0 = Z, H1 = 0 (b0 = 1, b1 =', E - V + 1, ').')
print('    -> the path is a consequence of "no state repeats" (true for ANY sequence of distinct points); it is not a property of')
print('       the geometry of the points.')
def aff_dim(M):
    M = np.array(M, dtype=object)
    D = (M[1:] - M[0]).tolist()
    return rank_Q(D) if len(D) else 0
chart_int = [list(G[t, :6]) + [int(C[t]), int(phi[t]), int(Dl[t])] for t in idx]
print('P2. affine dimension of the', len(chart_int), 'observed joint points, integer chart (s0..s5, C, phi, Delta):', aff_dim(chart_int),
      'of', 9)
faith = []
for t in idx:
    e = [0] * 7; e[int(phi[t])] = 1
    faith.append(list(G[t]) + [int(C[t]) - 1, 7 - int(C[t])] + e + [int(Dl[t])])
amb = 6 + 1 + 6 + 1
print('    affine dimension, structure-faithful chart (s in 31*Delta_6, C in 6*Delta_1, e_phi in Delta_6, Delta):', aff_dim(faith),
      'of', amb, '(= 6 + 1 + 6 + 1)')
print('    collinear (affine dimension 1)?', aff_dim(faith) == 1, '-> the observed points are not on a line; they span the full space')
# P3 vertices of 31*Delta_6 x 6*Delta_1
vs = [[31 if j == i else 0 for j in range(7)] for i in range(7)]
vc = [[6, 0], [0, 6]]
prodv = [a + b for a, b in iprod(vs, vc)]
dprod = aff_dim(prodv)
print('P3. vertices of 31*Delta_6 x 6*Delta_1:', len(prodv), '; affine dimension:', dprod, '; a simplex of that dimension has',
      dprod + 1, 'vertices ->', 'not a simplex' if len(prodv) != dprod + 1 else 'a simplex')
print('    the phase component Z/7 is a cyclic group (vertices of Delta_6 permuted cyclically) and the interval is an integer')
print('    length: the joint space is the product 31*Delta_6 x 6*Delta_1 x Delta_6^(0) x [1, Delta_max], not one simplex.')
# P4 mark needed?
Xall = np.array(list(combinations(range(1, 38), 6)), dtype=np.int64)
seen = {}
coll = 0
for c in range(1, 8):
    Y = np.sort(np.concatenate([Xall, np.full((len(Xall), 1), c)], axis=1), axis=1) + np.arange(7)
    code = np.ravel_multi_index(tuple((Y - 1).T), (43,) * 7)
    for v in code.tolist():
        seen[v] = seen.get(v, 0) + 1
multi = sum(1 for v in seen.values() if v > 1)
print('P4. (x, C) -> 7-subset of [43] WITHOUT the mark: pairs', comb(37, 6) * 7, '; distinct images', len(seen),
      '; images hit by more than one pair:', multi)
print('    -> without the position of C the map is not injective; with it, it is (structure_Ch P5): (s, C) is one point of',
      '36*Delta_7 together with a mark, i.e. a point of 36*Delta_7 x [7].')
