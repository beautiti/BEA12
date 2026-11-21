# V19: the ACTUAL dynamics of the system on the lattice points of 36*Delta_7 along the day clock d (decision D3).
#   Element point: m in 36*Delta_7 (8 parts, sum 36) and j = position of C in y = sorted(QWERTY + [C]).
#   Transition p -> F(p): consecutive records in the date-sorted full file (4,558), BOTH in SYS (D1).
#   A transition that skips an excluded record is NOT used (D3). No probability model, no shuffling, exact arithmetic.
import warnings, datetime, math, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl, sympy
from scipy.spatial import ConvexHull
from sympy.matrices.normalforms import smith_normal_form
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = sorted((as_date(r[1]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
assert len({r[0] for r in raw}) == len(raw), "dates not unique: an error stops the run"
T0 = datetime.date(2011, 3, 1); ALL = []
for i, (d, x, c) in enumerate(raw):
    y = sorted(x + [c]); m = (y[0] - 1,) + tuple(y[k + 1] - y[k] for k in range(6)) + (37 - y[6],)
    assert sum(m) == 36 and min(m) >= 0 or max(x) > 37 or c > 7
    ALL.append(dict(d=(d - T0).days, m=m, j=y.index(c), sys=max(x) <= 37 and c <= 7))
SYS = [p for p in ALL if p["sys"]]
T = [(ALL[i], ALL[i + 1]) for i in range(len(ALL) - 1) if ALL[i]["sys"] and ALL[i + 1]["sys"]]
print("0. SYS points %d ; real transitions (consecutive in time, both in SYS) %d ; SYS points with no real successor %d" % (len(SYS), len(T), len(SYS) - len(T)))
print("0a time gap h+ = d+ - d on the transitions:", dict(sorted(collections.Counter(b["d"] - a["d"] for a, b in T).items())))

print("\n=== 1. ORBIT: does the system revisit a lattice point? ===")
cm = collections.Counter(p["m"] for p in SYS); cmj = collections.Counter((p["m"], p["j"]) for p in SYS)
print("1a distinct m %d of %d ; distinct (m,j) %d of %d ; points visited more than once: m %d, (m,j) %d" % (len(cm), len(SYS), len(cmj), len(SYS), sum(v > 1 for v in cm.values()), sum(v > 1 for v in cmj.values())))
print("1b fixed transitions m+ = m: %d ; transitions with m+ = m and j+ = j: %d" % (sum(a["m"] == b["m"] for a, b in T), sum(a["m"] == b["m"] and a["j"] == b["j"] for a, b in T)))
print("1c each observed m has exactly one successor: %s (follows from 1a: every m occurs once, so this is not evidence of a deterministic map)" % (len({(a["m"], b["m"]) for a, b in T}) == len({a["m"] for a, b in T})))

print("\n=== 2. THE STEP dm = m+ - m (lattice A_7 = {v in Z^8 : sum v = 0}) ===")
D = [tuple(q - p for p, q in zip(a["m"], b["m"])) for a, b in T]
print("2a sum of dm = 0 on all transitions: %d/%d (analytic: both points have sum 36)" % (sum(sum(v) == 0 for v in D), len(D)))
L = [sum(abs(t) for t in v) // 2 for v in D]   # minimal number of unit moves e_k - e_i between the two lattice points
print("2b step length (minimal number of unit moves e_k - e_i; max possible in 36*Delta_7 is 36): min %d, max %d" % (min(L), max(L)))
print("   counts:", dict(sorted(collections.Counter(L).items())))
print("2c number of coordinates changed per step:", dict(sorted(collections.Counter(sum(t != 0 for t in v) for v in D).items())))
def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        q = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def hermite_rows(M):
    M = [list(r) for r in M if any(r)]; basis = []
    for c in range(len(M[0])):
        while True:
            nz = [r for r in M if r[c] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[c])); p = nz[0]
            M = [r if r is p or r[c] == 0 else [a - (r[c] // p[c]) * b for a, b in zip(r, p)] for r in M]
            M = [r for r in M if any(r)]
        nz = [r for r in M if r[c] != 0]
        if nz: basis.append(nz[0]); M = [r for r in M if r is not nz[0]]
    return basis
D7 = [list(v[:7]) for v in D]   # dm_7 = -(dm_0+...+dm_6): first 7 coordinates are a lattice basis of A_7
S = smith_normal_form(sympy.Matrix(hermite_rows(D7)), domain=sympy.ZZ)
inv = [abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i] != 0]
print("2d linear rank of the steps %d of 7 ; index of the lattice they generate in A_7 (Smith normal form) %d" % (rank_Q(D7), math.prod(inv)))
H = ConvexHull(np.array(D7, float))
print("2e convex hull of the steps: %d vertices ; origin strictly inside: %s (max facet offset at origin %.4f, <0 means inside)" % (len(H.vertices), bool(np.all(H.equations[:, -1] < 0)), float(np.max(H.equations[:, -1]))))

print("\n=== 3. FACES OF 36*Delta_7 VISITED ALONG TIME (zero pattern of m) ===")
z = lambda m: tuple(k for k in range(8) if m[k] == 0)
print("3a transitions that stay on the same face (same zero pattern) %d ; change face %d" % (sum(z(a["m"]) == z(b["m"]) for a, b in T), sum(z(a["m"]) != z(b["m"]) for a, b in T)))
print("3b transitions interior -> interior (no zero part in m and m+) %d of %d" % (sum(not z(a["m"]) and not z(b["m"]) for a, b in T), len(T)))
print("3c number of zero parts, m -> m+ (pairs : count):", dict(sorted(collections.Counter((len(z(a["m"])), len(z(b["m"]))) for a, b in T).items())))

print("\n=== 4. POSITION OF C (j) ALONG TIME ===")
jj = collections.Counter((a["j"], b["j"]) for a, b in T)
print("4  j values on SYS:", dict(sorted(collections.Counter(p["j"] for p in SYS).items())))
print("4a occupied (j, j+) pairs %d of 49 ; j+ = j on %d transitions ; pairs: %s" % (len(jj), sum(v for (u, w), v in jj.items() if u == w), dict(sorted(jj.items()))))

print("\n=== 5. IS THE NEXT POINT AN AFFINE FUNCTION OF THE CURRENT ONE (and of the time gap)? ===")
for name, V, n in [("(m0..m6, m0+..m6+)", [list(a["m"][:7]) + list(b["m"][:7]) for a, b in T], 14),
                   ("(m0..m6, j, m0+..m6+, j+, h+)", [list(a["m"][:7]) + [a["j"]] + list(b["m"][:7]) + [b["j"], b["d"] - a["d"]] for a, b in T], 17)]:
    print("5  %-32s affine rank %d of %d (full rank = no affine relation between the coordinates)" % (name, rank_Q([v + [1] for v in V]) - 1, n))

print("\n=== 6. STEP LENGTH BY TIME GAP h+ (exact counts; no model) ===")
g = collections.defaultdict(list)
for (a, b), l in zip(T, L): g[b["d"] - a["d"]].append(l)
for h in sorted(g): v = sorted(g[h]); print("   h+=%-2d transitions %-5d step length min %-2d median %-4s max %d ; exact mean %s" % (h, len(v), v[0], v[len(v) // 2] if len(v) % 2 else Fr(v[len(v) // 2 - 1] + v[len(v) // 2], 2), v[-1], Fr(sum(v), len(v))))
