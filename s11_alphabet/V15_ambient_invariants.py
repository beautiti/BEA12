# V15: invariants of the AMBIENT spaces themselves (not of the observed cloud), computed exactly:
#   31*Delta_6 (s), 36*Delta_7 (m), the prism 31*Delta_6 x [1,7] carrying (s, C).
# f-vectors and Euler characteristics (closed simplex and its boundary), Ehrhart counts L(t) = C(t+d, d) and interior
# counts C(t-1, d), checked by direct enumeration on small dilates ; h*-vector of the standard simplex ; lattice points
# by face dimension of 31*Delta_6 ; the coordinate projection (s1..s6) as a lattice isomorphism (unimodular equivalence
# with the standard corner simplex) ; lattice points of the prism.
import math, itertools
def fvec(d): return [math.comb(d + 1, k + 1) for k in range(d + 1)]          # faces of dimension k of Delta_d
for d in (6, 7):
    f = fvec(d); chi = sum((-1) ** k * f[k] for k in range(d + 1)); chib = sum((-1) ** k * f[k] for k in range(d))
    print("Delta_%d: f-vector %s ; Euler characteristic of the closed simplex %d ; of its boundary %d (sphere S^%d has %d)"
          % (d, f, chi, chib, d - 1, 1 + (-1) ** (d - 1)))
def L(t, d): return math.comb(t + d, d)
def Lint(t, d): return math.comb(t - 1, d) if t >= 1 else 0
for d, t in ((2, 5), (3, 6), (6, 4)):
    pts = [v for v in itertools.product(range(t + 1), repeat=d + 1) if sum(v) == t]
    print("check Delta_%d, t=%d: enumerated %d = C(t+d,d) %d ; interior enumerated %d = C(t-1,d) %d"
          % (d, t, len(pts), L(t, d), sum(min(v) >= 1 for v in pts), Lint(t, d)))
print("31*Delta_6: lattice points L(31) = %d ; interior C(30,6) = %d ; boundary %d" % (L(31, 6), Lint(31, 6), L(31, 6) - Lint(31, 6)))
print("36*Delta_7: lattice points L(36) = %d ; interior C(35,7) = %d ; boundary %d" % (L(36, 7), Lint(36, 7), L(36, 7) - Lint(36, 7)))
# h*-vector of the standard simplex: sum_t L(t) z^t = h*(z) / (1-z)^(d+1) ; compute h* from the first values
for d in (6, 7):
    Ls = [L(t, d) for t in range(d + 2)]
    h = [sum((-1) ** i * math.comb(d + 1, i) * Ls[k - i] for i in range(k + 1)) for k in range(d + 1)]
    print("h*-vector of Delta_%d: %s (unimodular simplex: (1,0,...,0))" % (d, h))
# lattice points of 31*Delta_6 by number of non-zero coordinates (= points in the relative interior of faces of dimension k-1)
byk = {k: math.comb(7, k) * math.comb(30, k - 1) for k in range(1, 8)}
print("31*Delta_6 lattice points in the relative interior of faces, by face dimension: %s ; total %d"
      % ({k - 1: v for k, v in byk.items()}, sum(byk.values())))
# unimodular equivalence: projection p(s) = (s1..s6) maps {s >= 0, sum = 31} bijectively onto {u >= 0, sum u <= 31} (corner simplex 31*conv(0,e1..e6))
basis = [[1 if j == i else (-1 if j == i + 1 else 0) for j in range(7)] for i in range(6)]       # e_i - e_{i+1}, a basis of A6
proj = [[row[j] for j in range(6)] for row in basis]
det = round(__import__("numpy").linalg.det(__import__("numpy").array(proj, float)))
print("projection to (s1..s6) restricted to the lattice A6: determinant on the basis e_i - e_{i+1} = %d -> lattice isomorphism A6 -> Z^6: %s" % (det, abs(det) == 1))
print("corner simplex 31*conv(0,e1..e6) lattice points C(37,6) = %d = L(31) of 31*Delta_6: %s" % (math.comb(37, 6), math.comb(37, 6) == L(31, 6)))
# prism Delta_6 x [1,7]
fseg = [2, 1]; fp = [0] * 8
for i, a in enumerate(fvec(6)):
    for j, b in enumerate(fseg): fp[i + j] += a * b
print("prism Delta_6 x segment: f-vector %s ; Euler characteristic %d ; lattice points of 31*Delta_6 x {1..7}: %d" % (fp, sum((-1) ** k * v for k, v in enumerate(fp)), L(31, 6) * 7))
