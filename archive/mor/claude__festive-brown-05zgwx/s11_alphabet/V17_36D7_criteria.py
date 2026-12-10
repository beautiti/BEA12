# V17: the remaining criteria for Q = 36*Delta_7 and for the state subset I, computed exactly.
#   V- and H-representation (reconstruction data) ; affine independence of the vertices (single simplex) ;
#   combinatorial completeness (every non-empty vertex subset spans a face: face lattice = Boolean lattice) ;
#   normalized (lattice) volume ; I: vertices contained, convexity (counterexample search on a small analogue and on Q).
import math, itertools
from fractions import Fraction as Fr
import numpy as np
V = [[36 if i == k else 0 for i in range(8)] for k in range(8)]
print("V-representation: 8 vertices 36*e_i, i = 0..7")
print("H-representation: equation m0 + ... + m7 = 36 ; 8 facet inequalities m_i >= 0 (facet i = vertices except 36*e_i)")
D = np.array([[a - b for a, b in zip(v, V[0])] for v in V[1:]], float)
print("affine rank of the 8 vertices: %d (7 = affinely independent -> conv is a single 7-simplex)" % np.linalg.matrix_rank(D))
# faces: for each non-empty vertex subset S, the face {m in Q : m_i = 0 for i not in S}; it is a face and its vertex set is exactly S
faces = 0; ok = True
for r in range(1, 9):
    for S in itertools.combinations(range(8), r):
        faces += 1
        # the face of S contains exactly the vertices 36*e_i with i in S
        if {k for k in range(8) if all(V[k][i] == 0 for i in range(8) if i not in S)} != set(S): ok = False
print("non-empty faces = non-empty vertex subsets: %d = 2^8 - 1 = %d ; each subset spans its own face with exactly that vertex set: %s -> face lattice is the Boolean lattice B_8" % (faces, 2 ** 8 - 1, ok))
print("f-vector sum %d" % sum(math.comb(8, k + 1) for k in range(8)))
print("normalized volume (7! x Euclidean volume in the coordinates m0..m6) = 36^7 = %d ; lattice simplex is a unimodular simplex dilated by 36" % 36 ** 7)
def in_I(m, K):
    z = [k for k in range(1, len(m) - 1) if m[k] == 0]
    if len(z) > 1: return False
    if z: return 1 + sum(m[:z[0]]) <= K
    return 1 + m[0] <= K
print("vertices of Q contained in I: %d of 8" % sum(in_I(v, 7) for v in V))
# convexity of I (lattice-convexity: is I = conv(I) cap Z^8 ?) - decided by exact hull on small analogues of the same construction
import numpy as np
from scipy.spatial import ConvexHull
def analogue(N, K, k):
    img = set()
    for x in itertools.combinations(range(1, N + 1), k):
        for c in range(1, K + 1):
            y = sorted(list(x) + [c]); img.add(tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(k)] + [N - y[-1]]))
    Qp = []
    def gen(pre, rem, left):
        if left == 1: Qp.append(tuple(pre + [rem])); return
        for v in range(rem + 1): gen(pre + [v], rem - v, left - 1)
    gen([], N - 1, k + 2)
    P = np.array([m[:-1] for m in img], float); H = ConvexHull(P)
    inside = [q for q in Qp if np.all(H.equations[:, :-1] @ np.array(q[:-1], float) + H.equations[:, -1] <= 1e-9)]
    extra = [q for q in inside if q not in img]
    return len(Qp), len(img), len(inside), len(extra), extra[:3]
for N, K, k in [(10, 3, 4), (12, 4, 5)]:
    nq, ni, nin, nex, ex = analogue(N, K, k)
    print("analogue N=%d K=%d k=%d: |Q| = %d ; |I| = %d ; lattice points of Q inside conv(I) = %d ; not in I = %d ; examples %s" % (N, K, k, nq, ni, nin, nex, ex))
print("-> I is lattice-convex (I = conv(I) cap Z^n) on an analogue iff 'not in I' = 0")
