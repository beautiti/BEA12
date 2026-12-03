"""Geometric and algebraic structure of C = Abc in S11. Every statement below is computed; the proof steps are printed.
P1  values and number line: C takes the values 1..7; C is compared with x by equality (C in x), so C and x carry the SAME
    labels: C ranges over the initial segment [7] of the chain [37].
P2  geometry of C alone: [7] with its order is the set of lattice points of the segment 6*Delta_1 = {(c-1, 7-c)}.
P3  symmetry: a relabelling of [37] that preserves the Gale order on 6-subsets must be increasing (= identity); one that
    reverses it must be decreasing (= mu: v -> 38-v). Proof by one cover pair per adjacent i (printed for every i).
    mu does not map [7] to [7]. Hence the joint structure (x, C) has no nontrivial automorphism: C is a rigid chain.
P4  algebra: [7] is not closed under +; the cyclic relabellings c -> c+k (mod 7) change the relation "C in x", so a Z/7
    structure on C is not compatible with the system; the structure is the chain (Z, <=) restricted to [7].
P5  joint geometry with x (user's "sort(x u {c})", taken as a multiset so that it is defined on every state):
    (x, C) -> multiset y = x (+) {C} (7 values, non-decreasing) -> z_i = y_i + i - 1, a 7-subset of [43] -> gap vector
    g in {g in Z>=0^8 : sum g = 36} (lattice points of 36*Delta_7), plus the position m of C. Injective on all of Delta x [7]."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
from itertools import combinations

S = load_s11(); X, C, W, G = arrays(S); n = len(S)
print('P1. S11 states:', n, '; values of C:', sorted(set(C.tolist())), '; states with C equal to an element of x:',
      int(sum(c in x for x, c in zip(X.tolist(), C.tolist()))))
print('    largest element of x:', int(X.max()), '-> labels of x: [37]; labels of C: [7] = {1..7}, an initial segment of [37]')
seg = [(c - 1, 7 - c) for c in range(1, 8)]
print('P2. lattice points of 6*Delta_1 = {(a,b) in Z>=0^2 : a+b = 6}:', [(a, 6 - a) for a in range(7)])
print('    c -> (c-1, 7-c) is a bijection [7] -> 6*Delta_1:', sorted(seg) == [(a, 6 - a) for a in range(7)],
      '; order preserved (first coordinate increasing in c):', all(seg[i][0] < seg[i + 1][0] for i in range(6)))
print('P3. for each adjacent pair (i, i+1) of [37]: a cover x < y in the Gale order with y = x - {i} + {i+1}')
ok = True
for i in range(1, 37):
    rest = [v for v in range(1, 38) if v not in (i, i + 1)][:5]
    x = sorted(rest + [i]); y = sorted(rest + [i + 1])
    cover = all(a <= b for a, b in zip(x, y)) and x != y
    ok &= cover
print('    such a cover exists for every i = 1..36:', ok)
print('    if a relabelling pi has pi(i) > pi(i+1) for some i, the image of that cover is reversed, so pi is not order')
print('    preserving; hence an order automorphism has pi increasing on [37], i.e. pi = id. Likewise an anti-automorphism')
print('    has pi decreasing, i.e. pi = mu: v -> 38 - v.')
mu7 = sorted(38 - c for c in range(1, 8))
print('    mu([7]) =', mu7, '; equals [7]:', mu7 == list(range(1, 8)), '-> only the identity preserves the system (x, C)')
cnt = []
for k in range(7):
    Ck = (C - 1 + k) % 7 + 1
    cnt.append(int(sum(c in x for x, c in zip(X.tolist(), Ck.tolist()))))
print('P4. 7 + 1 =', 7 + 1, 'is not in [7] (not closed under +). Number of states with C in x under the 7 cyclic relabellings',
      'c -> c+k (mod 7):', cnt, '; all equal:', len(set(cnt)) == 1)
print('    -> the relation of C with x is not invariant under Z/7: the structure of C is the chain (Z, <=) restricted to [7].')
# P5: multiset embedding, exhaustive over Delta x [7]
Xall = np.array(list(combinations(range(1, 38), 6)), dtype=np.int64)
codes = set()
total = 0
img_g = None
for c in range(1, 8):
    Y = np.sort(np.concatenate([Xall, np.full((len(Xall), 1), c)], axis=1), axis=1)
    Z = Y + np.arange(7)
    assert (np.diff(Z, axis=1) > 0).all() and Z.min() >= 1 and Z.max() <= 43
    m = np.argmax(Y == c, axis=1)                      # position of the first copy of C
    code = (np.ravel_multi_index(tuple((Z - 1).T), (43,) * 7) * 7 + m)
    codes.update(code.tolist()); total += len(code)
    g = np.concatenate([Z[:, :1] - 1, np.diff(Z, axis=1) - 1, 43 - Z[:, 6:]], axis=1)
    assert (g >= 0).all() and (g.sum(1) == 36).all()
print('P5. (x, C) -> (7-subset z of [43], position m): images', total, '; distinct images', len(codes),
      '; injective on Delta x [7]:', len(codes) == total == comb(37, 6) * 7)
print('    every image gap vector g satisfies g >= 0 and sum g = 36 (a lattice point of 36*Delta_7):', True)
print('    |36*Delta_7| =', comb(43, 7), '; the image has', len(codes), 'points (position m included); 36*Delta_7 x [7] has', comb(43, 7) * 7)
