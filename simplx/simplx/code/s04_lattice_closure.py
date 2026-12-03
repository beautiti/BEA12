"""Step 4. Lattice structure on D (S11) and the question whether C is a 'dynamic closure'."""
from itertools import combinations
from lib import *

d = load()
s11 = d[d.segment == "S11"].reset_index(drop=True)
A = s11[COLS].to_numpy(int)
C = s11["Abc"].to_numpy(int)
wd = s11["wd"].to_numpy(int)
n = len(s11)
s = gaps_of(A, 37)
out("=== 04 LATTICE STRUCTURE AND CLOSURE ===")

out("--- 4.1 geometric lattice: Delta = Z^7 intersected with 31*(standard 6-simplex) ---")
out("affine lattice {s in Z^7: sum s = 31} = (31,0,...,0) + A6, A6 = {v in Z^7: sum v = 0}, dim 6, basis e_i - e_{i+1}")
Cart = 2 * np.eye(6, dtype=int) - np.eye(6, k=1, dtype=int) - np.eye(6, k=-1, dtype=int)
out("Gram matrix of the basis (Cartan matrix of A6):")
out(Cart)
out("det(Gram) =", round(np.linalg.det(Cart)), " (covolume^2 of A6 in its hyperplane; equals 7)")

out("\n--- 4.2 brute force over all of Delta: faces, degrees, edges of the move graph s -> s + e_i - e_j ---")
P = np.array(list(combinations(range(1, 38), 6)), dtype=np.int16)
G = gaps_of(P, 37)
z = (G > 0).sum(1)
out("|Delta| enumerated:", f"{len(G):,}")
out("z = number of nonzero coordinates | points (brute force) | C(7,z)*C(30,z-1) | face dimension z-1")
for k in range(1, 8):
    out(f"  z={k}: {int((z==k).sum()):,} | {comb(7,k)*comb(30,k-1):,} | {k-1}")
deg = 6 * z
out("degree of s in the move graph = 6 * z(s) (move e_i - e_j allowed iff s_j >= 1, i != j)")
E2 = int(deg.sum())
out(f"sum of degrees = {E2:,} ; undirected edges = {E2//2:,} ; formula 21*C(36,6) = {21*comb(36,6):,}")
out(f"interior points (all s_i >= 1) = {int((z==7).sum()):,} = C(30,6) = {comb(30,6):,}")
out(f"vertices of the simplex (z=1): {int((z==1).sum())}")
zs = (s > 0).sum(1)
out("S11 observed points by z:", {int(k): int(v) for k, v in zip(*np.unique(zs, return_counts=True))})

out("\n--- 4.3 order lattice: x <= y componentwise  <=>  partial sums p_k = x_k - k = s0+..+s_{k-1} componentwise ---")
out("{p: 0 <= p1 <= ... <= p6 <= 31} = L(6,31) (partitions in a 6 x 31 box); meet/join = componentwise min/max")
out("size check: |L(6,31)| = C(37,6) =", f"{comb(37,6):,}", "; rank(x) = sum p_k ranges over 0..186")
iu, ju = np.triu_indices(n, 1)
mn = np.minimum(A[iu], A[ju])
mx = np.maximum(A[iu], A[ju])
ok_mn = bool((np.diff(mn, axis=1) > 0).all() and (mn >= 1).all() and (mn <= 37).all())
ok_mx = bool((np.diff(mx, axis=1) > 0).all() and (mx >= 1).all() and (mx <= 37).all())
out(f"all {len(iu):,} pairs of observed S11 points: meet is a 6-subset of [37]: {ok_mn}; join is a 6-subset of [37]: {ok_mx}")
le = (A[iu] <= A[ju]).all(1) | (A[ju] <= A[iu]).all(1)
out(f"comparable pairs among observed points: {int(le.sum()):,} of {len(iu):,}")
colex = np.array([sum(comb(int(v) - 1, k + 1) for k, v in enumerate(r)) for r in A])
a_le_b = (A[iu] <= A[ju]).all(1)
b_le_a = (A[ju] <= A[iu]).all(1)
ext = bool(((colex[iu] <= colex[ju]) | ~a_le_b).all() and ((colex[ju] <= colex[iu]) | ~b_le_a).all())
out("colex rank is order preserving on all comparable observed pairs (linear extension):", ext)
# exhaustive distributivity on a small instance with the same construction, L(6,4) = 6-subsets of [10]
Q = np.array(list(combinations(range(1, 11), 6)))
m = len(Q)
bad = 0
for i in range(m):
    a = Q[i]
    b = Q[:, None, :]
    cc = Q[None, :, :]
    lhs = np.minimum(a, np.maximum(b, cc))
    rhs = np.maximum(np.minimum(a, b), np.minimum(a, cc))
    bad += int((lhs != rhs).any(-1).sum())
out(f"distributivity a^(bvc) = (a^b)v(a^c) checked exhaustively on L(6,4) ({m}^3 = {m**3:,} triples): violations = {bad}")

out("\n--- 4.4 what the factors [7] and W add ---")
out("D = Delta x [7] x W. Only Delta carries simplex lattice points. [7] is a chain 1<...<7 (or a set), W a 2-point set.")
out("If [7] is ordered and W unordered: D = two disjoint copies of the distributive lattice L(6,31) x chain(7).")
out(f"   |L(6,31) x chain(7)| = {comb(37,6)*7:,}; copies: 2; total {comb(37,6)*14:,}")
out("The relation C in x (294 rows) is a relation between coordinates, not a constraint of D (D is a full product).")

out("\n--- 4.5 is C a 'dynamic closure'? each formal reading tested ---")
out("R1 closure operator (extensive, monotone, idempotent map on subsets of Delta): C is a value in [7], not a map on subsets.")
out("   no operator is defined by the data or by the claim -> the reading is not well typed without a definition.")
out("R2 invariance: is D closed under the observed transitions (image stays in D)?")
both = ((wd == 1) | (wd == 5))
out(f"   Delta x [7]: images inside {n-1}/{n-1} (true by construction: N, K are the maxima of the same rows)")
out(f"   Delta x [7] x W: transitions with both ends in D: {int((both[:-1] & both[1:]).sum())}/{n-1}")
out("R3 C closes the determinism of s (s alone not a function, (s,C) is):")
keys_s = [tuple(r) for r in s]
out(f"   distinct s among {n} S11 rows: {len(set(keys_s))}; distinct (s,C): {len(set(zip(keys_s, C.tolist())))}")
out("   no s repeats inside S11, so 's alone' is not refuted and C resolves nothing: the reading is untestable on S11.")
out("R4 C is a closed sub-system (C_{t+1} a function of C_t):")
T = np.zeros((7, 7), int)
for a, b in zip(C[:-1], C[1:]):
    T[a - 1, b - 1] += 1
out("   transition counts C_t (rows 1..7) -> C_{t+1} (cols 1..7):")
out(T)
out("   number of distinct successors per C value:", (T > 0).sum(1).tolist(), " (a function needs all = 1) -> refuted")
Tw = {}
for t in range(n - 1):
    if both[t]:
        Tw.setdefault((int(C[t]), int(wd[t])), set()).add(int(C[t + 1]))
out("   (C_t, w_t) -> C_{t+1}: distinct successors per state:",
    {f"C={k[0]},{WD[k[1]]}": len(v) for k, v in sorted(Tw.items())}, "-> refuted")
out("R5 C a function of the lattice point s (C = h(s)): no s repeats, so every h fits. Untestable (no discriminating power).")
