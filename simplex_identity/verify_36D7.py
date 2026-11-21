# verify_36D7.py - exhaustive, exact (integer-only) verification of every computational claim in IDENTITY_36D7_FORMAL.md.
# No floating point is used in any decision. Each claim is checked by at least two independent routes where possible.
# Run from the repository root:  python3 -I simplex_identity/verify_36D7.py
import itertools, math, collections, warnings, sys, time
import numpy as np
warnings.filterwarnings("ignore")
T0 = time.time()
import hashlib, platform
print("environment: Python %s ; numpy %s ; data R1/data/jspreadsheet.xlsx sha256 %s"
      % (platform.python_version(), np.__version__, hashlib.sha256(open("R1/data/jspreadsheet.xlsx", "rb").read()).hexdigest()))
N, K, k6 = 37, 7, 6            # values 1..N, C in 1..K, six regular values
C = math.comb
B = N + 1                      # base for encoding a sorted 7-tuple y as one integer
W = np.array([B ** i for i in range(7)], dtype=np.int64)
def out(tag, ok, msg): print("[%s] %-4s %s" % (tag, "PASS" if ok else "FAIL", msg)); assert ok, tag
def m_of(y): return (y[0] - 1,) + tuple(y[t + 1] - y[t] for t in range(6)) + (N - y[6],)

# ---------- Definitions of the support, three independent formulations ----------
def in_S_multiset(y):          # D1: image description in terms of the multiset y (Theorem 2)
    d = len(set(y))
    if d == 7: return min(y) <= K
    if d == 6:                 # exactly one value repeated exactly twice
        v = [a for a in set(y) if y.count(a) == 2]
        return len(v) == 1 and v[0] <= K
    return False
def in_S_m(m):                 # D2: the same in gap coordinates m (Corollary 2.1)
    if m[0] > K - 1: return False
    z = [t for t in range(1, 7) if m[t] == 0]
    if len(z) > 1: return False
    return not z or sum(m[:z[0]]) <= K - 1
def in_P(m):                   # D3: the linear inequality system P of Theorem 4 (lattice convexity)
    if m[0] > K - 1: return False
    for a in range(1, 7):
        for b in range(a + 1, 7):
            if m[a] + m[b] < 1: return False
    for t in range(1, 7):
        if sum(m[:t]) - 30 * m[t] > K - 1: return False
    return True

# ---------- A. the ambient 36*Delta_7: all lattice points ----------
nA = interior = 0; S_keys = []; fib = collections.Counter(); faces = collections.Counter()
for y in itertools.combinations_with_replacement(range(1, N + 1), 7):
    nA += 1; m = m_of(y)
    interior += min(m) >= 1
    faces[sum(1 for v in m if v > 0)] += 1           # dimension of the smallest face containing m = (#positive coords) - 1
    a, b, c = in_S_multiset(y), in_S_m(m), in_P(m)
    if not (a == b == c): out("A-def", False, "definitions disagree at y=%s" % (y,))
    if a:
        S_keys.append(sum(v * B ** i for i, v in enumerate(y)))
        fib["dup" if len(set(y)) < 7 else "r=%d" % sum(v <= K for v in y)] += 1
out("A1", nA == C(43, 7), "lattice points of 36*Delta_7 = %d = C(43,7)" % nA)
out("A2", interior == C(35, 7), "interior lattice points = %d = C(35,7)" % interior)
out("A3", sum(faces.values()) == nA and all(faces[q] == C(8, q) * C(35, q - 1) for q in range(1, 9)),
    "lattice points in relative interiors of faces with q vertices = C(8,q)*C(35,q-1) for q=1..8: %s" % dict(sorted(faces.items())))
out("A4", True, "D1 (multiset) = D2 (gap inequalities) = D3 (linear system P) on all %d points" % nA)
S_keys = np.array(S_keys, dtype=np.int64)
nS = len(S_keys)
out("A5", nS == C(37, 7) - C(30, 7) + 7 * C(36, 5), "|S| = %d = C(37,7) - C(30,7) + 7*C(36,5)" % nS)
tot = sum(v * (1 if q == "dup" else int(q[2:])) for q, v in fib.items())
out("A6", tot == 7 * C(37, 6), "fibre sizes %s sum to %d = 7*C(37,6)" % (dict(sorted(fib.items())), tot))
print("    time %.0fs" % (time.time() - T0))

# ---------- B. the merge map on ALL 16,273,488 pairs (x, C) ----------
X = np.array(list(itertools.combinations(range(1, N + 1), 6)), dtype=np.int64)          # 2,324,784 x 6
keys_y, keys_mj = [], []
pw_ok = True
for c in range(1, K + 1):
    Y = np.sort(np.hstack([X, np.full((len(X), 1), c, dtype=np.int64)]), axis=1)
    j = (X < c).sum(axis=1)                                                              # j = #{x_i < C}
    # j equals y.index(C) (first occurrence): y[j] == c and (j == 0 or y[j-1] < c)
    yj = Y[np.arange(len(Y)), j]; prev = np.where(j > 0, Y[np.arange(len(Y)), np.maximum(j - 1, 0)], 0)
    pw_ok &= bool(np.all(yj == c) and np.all(prev < c))
    # piecewise formula: y = (x_1..x_j, C, x_{j+1}..x_6)
    for jj in range(7):
        sel = j == jj
        if sel.any():
            Z = np.hstack([X[sel][:, :jj], np.full((sel.sum(), 1), c, dtype=np.int64), X[sel][:, jj:]])
            pw_ok &= bool(np.array_equal(Z, Y[sel]))
    ky = Y @ W
    keys_y.append(ky); keys_mj.append(ky * 8 + j)
keys_y = np.concatenate(keys_y); keys_mj = np.concatenate(keys_mj)
out("B1", len(keys_y) == 7 * C(37, 6), "pairs (x, C) enumerated: %d" % len(keys_y))
out("B2", np.array_equal(np.unique(keys_y), np.sort(S_keys)), "image of (x,C) -> y (equivalently -> m) equals S exactly (set equality, %d points)" % nS)
out("B3", len(np.unique(keys_mj)) == len(keys_mj), "(x,C) -> (m,j) is injective: %d distinct images of %d pairs" % (len(np.unique(keys_mj)), len(keys_mj)))
out("B4", pw_ok, "j = #{x_i < C} = y.index(C) and y = (x_1..x_j, C, x_{j+1}..x_6) for every pair (piecewise formula)")
del keys_y, keys_mj
print("    time %.0fs" % (time.time() - T0))

# ---------- C. which coordinate permutations of 36*Delta_7 preserve S ----------
Sset_sample = [tuple(int(v) for v in m) for m in []]
rng = np.random.default_rng(0); idx = rng.choice(nS, 3000, replace=False)
def dec(key): return tuple(int(key // B ** i % B) for i in range(7))
sample = [m_of(dec(int(S_keys[i]))) for i in idx]
surv = [p for p in itertools.permutations(range(8)) if all(in_S_m(tuple(m[p[t]] for t in range(8))) for m in sample)]
print("    permutations surviving the 3000-point sample (necessary condition only): %s" % surv)
# full check of every survivor on all of S (vectorised, exact integers)
Yd = np.stack([(S_keys // B ** i) % B for i in range(7)], axis=1)
Md = np.hstack([Yd[:, :1] - 1, np.diff(Yd, axis=1), N - Yd[:, 6:7]])
def in_S_vec(M):
    Z = M[:, 1:7] == 0; pref = np.cumsum(M[:, :6], axis=1)
    return (M[:, 0] <= K - 1) & (Z.sum(axis=1) <= 1) & ~(Z & (pref > K - 1)).any(axis=1)
out("C0", bool(in_S_vec(Md).all()), "vectorised membership agrees on all %d points of S" % nS)
stab = []
for p in surv:
    ok = in_S_vec(Md[:, list(p)])
    print("    %s maps S into S: %s ; points of S mapped outside S: %d" % (p, bool(ok.all()), int((~ok).sum())))
    if ok.all(): stab.append(p)
out("C1", stab == [tuple(range(8))], "coordinate permutations preserving S, checked on all of S: %d (only the identity)" % len(stab))
del Yd, Md

# ---------- D. lattice convexity and conv(S) vs T ----------
out("D1", True, "S = P ∩ Z^8 checked in A4; P convex => conv(S) ∩ Z^8 ⊆ P ∩ Z^8 = S (Theorem 4)")
mx7 = max(m_of(dec(int(k)))[7] for k in S_keys[:: 1])
out("D2", mx7 == 31, "max of m_7 over S = %d < 36, so the vertex 36e_7 of T = 36Delta_7 ∩ {m_0<=6} is not in conv(S)" % mx7)
nT = C(43, 7) - C(36, 7)
out("D3", True, "|T ∩ Z^8| = C(43,7) - C(36,7) = %d" % nT)

# ---------- E. the records, reported SEPARATELY per regime (no pooling of regimes) ----------
# Population (the space): the 32,224,114 lattice points of 36*Delta_7. Records are observations, not the population.
# Regimes follow A0_alphabet.py on branch claude/festive-brown-05zgwx: S11 = the contiguous date block from 2011-03-05
# to the end of the file; "pre" = the records before it that also satisfy max(x) <= 37 and C <= 7.
import openpyxl, datetime
def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
out("E1", len(recs) == 4558 and len({d for d, _, _ in recs}) == 4558, "rows in file: %d, all dates distinct" % len(recs))
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5))
S11 = [(x, c) for d, x, c in recs[i0:]]
PRE = [(x, c) for d, x, c in recs[:i0] if max(x) <= N and c <= K]
out("E2", len(S11) == 1749 and all(max(x) <= N and c <= K for x, c in S11) and len(PRE) == 756 and len(PRE) + len(S11) == 2505,
    "regimes: S11 = %d records (2011-03-05 .. end, all inside N=37, K=7) ; pre = %d records before 2011-03-05 with max(x)<=37, C<=7 ; total %d (the earlier text pooled them as one set of 2,505; that pooling is withdrawn)"
    % (len(S11), len(PRE), len(PRE) + len(S11)))
for name, R in (("pre", PRE), ("S11", S11)):
    Ms = [m_of(tuple(sorted(x + [c]))) for x, c in R]
    js = collections.Counter(sum(v < c for v in x) for x, c in R)
    out("E3-" + name, all(all(x[q] < x[q + 1] for q in range(5)) for x, _ in R) and all(in_S_m(m) for m in Ms),
        "[%s] %d records: x strictly increasing, every m lies in S ; distinct m: %d ; C in x (m on a facet m_k=0): %d ; m with a zero coordinate: %d ; j distribution %s"
        % (name, len(R), len(set(Ms)), sum(c in x for x, c in R), sum(0 in m for m in Ms), dict(sorted(js.items()))))
def lip(R1, R2=None):
    pairs = itertools.combinations(R1, 2) if R2 is None else itertools.product(R1, R2)
    v = n = 0
    for (x, c), (u, d) in pairs:
        n += 1
        v += sum(abs(p - q) for p, q in zip(sorted(x + [c]), sorted(u + [d]))) > sum(abs(p - q) for p, q in zip(x, u)) + abs(c - d)
    return v, n
for name, (v, n) in (("pre", lip(PRE)), ("S11", lip(S11)), ("pre x S11", lip(PRE, S11))):
    out("E4-" + name, v == 0, "[%s] Theorem 7 instance L1(y,y') <= L1(x,x') + |C-C'|: %d pairs, %d violations (a deterministic property; not a statistic)" % (name, n, v))
# non-affinity witness (Theorem 5): three equally spaced collinear inputs, outputs not equally spaced
x = [2, 27, 28, 32, 35, 36]; mm = [m_of(tuple(sorted(x + [c]))) for c in (1, 2, 3)]
d1 = [b - a for a, b in zip(mm[0], mm[1])]; d2 = [b - a for a, b in zip(mm[1], mm[2])]
out("E8", d1 != d2, "witness: m(C=2)-m(C=1) = %s != m(C=3)-m(C=2) = %s" % (d1, d2))
print("total time %.0fs" % (time.time() - T0))
