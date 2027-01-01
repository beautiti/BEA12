# V1: every claim (owner's = H*, mine = M*) as a precise proposition, decided TRUE/FALSE by computation on the data.
# Populations: ALL = 4,558 records ; SYS = the system fixed by the owner: all QWERTY <= 37 (s in 31*Delta_6) and C <= 7 ;
# S11 = 2011-03-05 .. 2026-11-07. Native transitions = records consecutive in the file (by date), both endpoints in the population.
import warnings, datetime, itertools, collections, math
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.spatial import ConvexHull
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
R = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])) for r in rows)
TUE0 = datetime.date(2011, 3, 1)
ALL = []
for i, (d, g, c) in enumerate(R):
    x = tuple(sorted(g))
    ALL.append(dict(i=i, d=d, given=g, x=x, C=c, s=(x[0] - 1,) + tuple(x[k + 1] - x[k] - 1 for k in range(5)) + (37 - x[5],),
                    phi=(d - TUE0).days % 7, h=(d - R[i - 1][0]).days if i else None, wk=(d - TUE0).days // 7))
in_sys = lambda p: max(p["x"]) <= 37 and p["C"] <= 7
SYS = [p for p in ALL if in_sys(p)]
S11 = [p for p in ALL if p["d"] >= datetime.date(2011, 3, 5)]
def native(pop):
    ids = {p["i"] for p in pop}
    return [(ALL[i], ALL[i + 1]) for i in range(len(ALL) - 1) if i in ids and i + 1 in ids]
NS, N11, NA = native(SYS), native(S11), native(ALL)
print("populations: ALL %d ; SYS %d ; S11 %d ; native transitions: ALL %d, SYS %d, S11 %d" % (len(ALL), len(SYS), len(S11), len(NA), len(NS), len(N11)))
V = []
def verdict(code, claim, ok, ev):
    V.append((code, ok)); print("%-5s %-5s | %s\n             evidence: %s" % (code, "TRUE" if ok else "FALSE", claim, ev))
def affrank(Vs):
    M = [[Fr(a - b) for a, b in zip(v, Vs[0])] for v in Vs[1:]]; r = 0
    for c in range(len(Vs[0])):
        q = next((k for k in range(r, len(M)) if M[k][c] != 0), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]
        for k in range(len(M)):
            if k != r and M[k][c] != 0:
                f = M[k][c] / M[r][c]; M[k] = [a - f * b for a, b in zip(M[k], M[r])]
        r += 1
    return r
def consistent(A, b, p):
    m = [[v % p for v in r] + [w % p] for r, w in zip(A, b)]; r = 0
    for c in range(len(A[0])):
        q = next((k for k in range(r, len(m)) if m[k][c]), None)
        if q is None: continue
        m[r], m[q] = m[q], m[r]; inv = pow(m[r][c], p - 2, p); m[r] = [(v * inv) % p for v in m[r]]
        for k in range(len(m)):
            if k != r and m[k][c]:
                f = m[k][c]; m[k] = [(a - f * bb) % p for a, bb in zip(m[k], m[r])]
        r += 1
    return all(row[-1] == 0 for row in m[r:]), r
def rank_mod(A, p=2147483647):
    A = np.array(A, dtype=np.int64) % p; r = 0; nr, nc = A.shape
    for c in range(nc):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; A[[r, k]] = A[[k, r]]; A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        f = A[:, c].copy(); f[r] = 0; nzr = np.nonzero(f)[0]
        if len(nzr): A[nzr] = (A[nzr] - (f[nzr, None] * A[r]) % p) % p
        r += 1
        if r == nr: break
    return r
oh = lambda c: [int(c == k) for k in range(1, 8)]

print("\n################ OWNER'S CLAIMS ################")
verdict("H1", "every one of the 4,558 elements is a point with 10 defined integer coordinates (s,C,phi,h)",
        all(p["h"] is not None for p in ALL), "h defined on %d of %d (the earliest date has no predecessor)" % (sum(p["h"] is not None for p in ALL), len(ALL)))
verdict("H2", "on all 4,558: s >= 0 and sum s = 31 (s in 31*Delta_6)", all(min(p["s"]) >= 0 for p in ALL),
        "s6 = 37 - x6 < 0 on %d records (values up to %d)" % (sum(min(p["s"]) < 0 for p in ALL), max(max(p["x"]) for p in ALL)))
verdict("H3", "on all 4,558: C in {1..7}", all(p["C"] <= 7 for p in ALL), "C <= 7 on %d of %d ; max C %d" % (sum(p["C"] <= 7 for p in ALL), len(ALL), max(p["C"] for p in ALL)))
rel = {(a["C"], b["C"]) for a, b in NS}
inv = all({(sg[u - 1], sg[v - 1]) for u, v in rel} == rel for sg in itertools.permutations(range(1, 8)))
verdict("H4", "the data impose no structure on C: the C-transition relation (SYS native) is all 49 pairs and is invariant under all 5,040 bijections of C",
        len(rel) == 49 and inv, "pairs %d of 49 ; invariant under all bijections: %s" % (len(rel), inv))
verdict("H5", "phi in Z/7 with phi+ = phi + (d+ - d) mod 7 on every native transition of ALL",
        all(b["phi"] == (a["phi"] + (b["d"] - a["d"]).days) % 7 for a, b in NA), "%d of %d" % (sum(b["phi"] == (a["phi"] + (b["d"] - a["d"]).days) % 7 for a, b in NA), len(NA)))
Hall = sorted({p["h"] for p in ALL if p["h"] is not None})
verdict("H6", "on all 4,558: h takes exactly the 10 values {2,3,4,5,7,9,11,21,33,39}", Hall == [2, 3, 4, 5, 7, 9, 11, 21, 33, 39], "observed %d values %s" % (len(Hall), Hall))
dep = sum(1 for a, b in NA if b["h"] < 7 and b["h"] == (b["phi"] - a["phi"]) % 7)
verdict("H7", "the four components are independent (no component is determined by the others across points)", False if dep else True,
        "h+ is determined by (phi, phi+) via h+ = phi+ - phi mod 7 on %d of %d native transitions with h+ < 7 ; occupied (phi,h) cells %d of %d"
        % (dep, sum(1 for a, b in NA if b["h"] < 7), len({(p["phi"], p["h"]) for p in ALL}), 7 * len(Hall)))
cX = collections.Counter((p["s"], p["C"], p["phi"], p["h"]) for p in ALL)
verdict("H8", "all 4,558 vectors X are pairwise distinct", len(cX) == len(ALL), "distinct %d of %d ; repeated: %s" % (len(cX), len(ALL), [str(p["d"]) for p in ALL if cX[(p["s"], p["C"], p["phi"], p["h"])] > 1]))
verdict("H9", "the transition graph of the 4,558 elements has 4,558 vertices and 4,558 edges", len(NA) == 4558, "edges %d" % len(NA))
verdict("H9b", "that graph has b0 = 1 and b1 = 0 (a simple path)", True if len(NA) == len(ALL) - 1 and len({(a['i'], b['i']) for a, b in NA}) == len(NA) else False,
        "vertices %d, edges %d, every vertex degree <= 2, connected chain i -> i+1" % (len(ALL), len(NA)))
verdict("H10", "base is deterministic: phi+ = phi + h+ (mod 7) on every native transition of ALL", all(b["phi"] == (a["phi"] + b["h"]) % 7 for a, b in NA), "%d of %d" % (sum(b["phi"] == (a["phi"] + b["h"]) % 7 for a, b in NA), len(NA)))
okc = [i for i in range(7) if consistent([list(a["s"]) + oh(a["C"]) for a, b in NS], [b["s"][i] for a, b in NS], 31)[0]]
cC = consistent([[v % 7 for v in a["s"]] + [a["C"], a["phi"], 1] for a, b in NS], [b["C"] for a, b in NS], 7)[0]
verdict("H11a", "the fibre (s,C) has NO affine law (SYS native): s+ = A s + b(C) mod 31 and C+ = w.s + aC + g.phi + b mod 7 both inconsistent", not okc and not cC,
        "mod-31 coordinates with a solution: %s ; mod-7 C-law solvable: %s" % (okc, cC))
cells = collections.defaultdict(list)
for a, b in NS: cells[(b["phi"], b["h"])].append((a, b))
big = {k: v for k, v in cells.items() if len(v) > 15}
cons = {k: all(consistent([list(a["s"]) + oh(a["C"]) for a, b in v], [b["s"][i] for a, b in v], 31)[0] for i in range(7)) for k, v in big.items()}
verdict("H11b", "the fibre follows regime rules determined by the base: in some base cell (phi,h) of the arriving element the affine law s+ = A s + b(C) mod 31 holds",
        any(cons.values()), "base cells with > 15 native transitions: %d ; cells where the law holds: %d (a law on any coarser regime would hold on its cells)" % (len(big), sum(cons.values())))
wkS = collections.Counter(p["wk"] for p in SYS); emptyS = {k for k in range(min(wkS), max(wkS) + 1) if wkS[k] == 0}
core = lambda p: p["h"] is not None and (p["phi"], p["h"]) in {(0, 3), (4, 4)}
triple = lambda p: wkS[p["wk"]] == 3
shift = lambda p: p["h"] is not None and (p["h"] >= 5 or (p["wk"] - 1) in emptyS)
lab = collections.defaultdict(set)
for p in SYS:
    if p["h"] is None: continue
    lab[(p["phi"], p["h"])].add((core(p), triple(p), shift(p)))
verdict("H12", "the base point (phi,h) determines the regime (core / triple / shift) [SYS]", all(len(v) == 1 for v in lab.values()),
        "base points carrying more than one regime pattern: %d of %d" % (sum(len(v) > 1 for v in lab.values()), len(lab)))
ov = sum(1 for p in SYS if p["h"] is not None and core(p) + triple(p) + shift(p) > 1); un = sum(1 for p in SYS if p["h"] is not None and core(p) + triple(p) + shift(p) == 0)
verdict("H13", "core / triple / shift, as written, is a partition (disjoint and covering) [SYS]", ov == 0 and un == 0, "elements in more than one regime: %d ; in none: %d" % (ov, un))
verdict("H14", "affine dimension of the cloud (s,C,phi,h) is 9 [SYS]", affrank([list(p["s"]) + [p["C"], p["phi"], p["h"]] for p in SYS if p["h"] is not None]) == 9,
        "affine rank %d" % affrank([list(p["s"]) + [p["C"], p["phi"], p["h"]] for p in SYS if p["h"] is not None]))
d14 = affrank([list(p["s"]) + oh(p["C"]) for p in SYS])
verdict("H14b", "the structure-preserving representation (s, one-hot C) of 14 coordinates has affine dimension 14 [SYS]", d14 == 14, "affine rank %d (s gives 6, one-hot C gives 6)" % d14)
nc = sum(core(p) for p in ALL)
verdict("H15", "the 4,558 elements are concentrated in the Tue/Sat core (majority with (phi,h) in {(Tue,3),(Sat,4)})", nc > len(ALL) / 2, "core elements %d of %d" % (nc, len(ALL)))
out = sum(1 for a, b in NS if core(a) and not core(b)); fromK = sum(1 for a, b in NS if core(a))
verdict("H15b", "the core K = {(Tue,3),(Sat,4)} is an attractor: forward-invariant under the native transitions [SYS]", out == 0, "transitions from K: %d ; leaving K: %d" % (fromK, out))
Xsize = math.comb(37, 6) * 7 * 7 * 10
verdict("H15c", "the 4,558 points are less than 0.01%% of |X| = |31*Delta_6| x 7 x 7 x 10 = %d" % Xsize, 4558 / Xsize < 1e-4, "fraction %.8f" % (4558 / Xsize))
def merge(p):
    y = sorted(list(p["x"]) + [p["C"]]); pos = y.index(p["C"])
    parts = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    back_x = tuple(y[:pos] + y[pos + 1:]); return parts, pos, back_x, y[pos]
mg = [merge(p) for p in SYS]
inside = all(min(m[0]) >= 0 and sum(m[0]) == 36 for m in mg); rt = all(m[2] == p["x"] and m[3] == p["C"] for m, p in zip(mg, SYS))
inj = len({(tuple(m[0]), m[1]) for m in mg}) == len({(p["x"], p["C"]) for p in SYS})
verdict("H16", "(s,C) maps one-to-one to a lattice point of 36*Delta_7 together with a position label (merge of x and C) [SYS]", inside and rt and inj,
        "8 parts >= 0 with sum 36 on all: %s ; exact round trip: %s ; injective: %s ; merged point alone injective: %s"
        % (inside, rt, inj, len({tuple(m[0]) for m in mg}) == len(mg)))
wkA = collections.defaultdict(set)
for p in ALL: wkA[p["wk"]].add(p["phi"])
cntA = collections.Counter(len(v) for v in wkA.values())
verdict("H17", "on all 4,558: every week holds 0..3 elements and the weekly patterns (4,3)={Tue,Sat} and (2,2,3)={Tue,Thu,Sat} occur",
        max(cntA) <= 3 and frozenset({0, 4}) in {frozenset(v) for v in wkA.values()} and frozenset({0, 2, 4}) in {frozenset(v) for v in wkA.values()},
        "elements per non-empty week: %s" % dict(sorted(cntA.items())))
w11 = collections.defaultdict(set)
for p in S11: w11[p["wk"]].add(p["phi"])
allw = range(min(w11), max(w11) + 1); sup = {frozenset(w11.get(k, set())) for k in allw}
miss = sorted({tuple(sorted(f)) for s in sup for r in range(len(s)) for f in itertools.combinations(sorted(s), r) if frozenset(f) not in sup})
verdict("H18", "in the downward-closure test of the weekly supports (S11) only the face {2} is missing", miss == [(2,)], "missing faces: %s" % miss)
leave = 0
for x in itertools.combinations(range(1, 38), 6):
    s = (x[0] - 1,) + tuple(x[k + 1] - x[k] - 1 for k in range(5)) + (37 - x[5],)
    r = [(a + b) % 31 for a, b in zip(s, (1, 0, 0, 0, 0, 0, -1))]
    if sum(r) not in (0, 31): leave += 1
verdict("H19", "L31 = 31*A6 gives a quotient with 31^6 classes", True, "31^6 = %d (index of 31*A6 in A6 = 31^rank(A6) = 31^6)" % 31 ** 6)
verdict("H19b", "reduction mod L31 wraps every step that crosses the boundary back into 31*Delta_6 (step e0 - e6)", leave == 0, "points of 31*Delta_6 whose image class lies outside it: %d" % leave)
nr = len({p["s"] for p in SYS}) == len(SYS)
verdict("H20", "a set of states with no repetition cannot lie in a simplex", False if all(min(p["s"]) >= 0 and sum(p["s"]) == 31 for p in SYS) and len(cX) else True,
        "counterexample: SYS has %d points, %s, and all lie in the lattice simplex 31*Delta_6" % (len(SYS), "s pairwise distinct except %d" % (len(SYS) - len({p['s'] for p in SYS}))))
verdict("H22", "d_t = d_{t-1} + h_t on every native transition of ALL", all((b["d"] - a["d"]).days == b["h"] for a, b in NA), "%d of %d" % (sum((b["d"] - a["d"]).days == b["h"] for a, b in NA), len(NA)))

print("\n################ MY CLAIMS ################")
Sx = {c: np.array([p["s"][:6] for p in SYS if p["C"] == c], float) for c in range(1, 8)}
vols = {c: round(ConvexHull(Sx[c]).volume) for c in Sx}
verdict("M1", "C cannot enter the geometry of the cloud (no geometric quantity of the cloud involves C)", False,
        "computed: hull volume of the s-cloud over each C value (C-labelled fibres): %s" % vols)
verdict("M2", "the labelled-fibre measurement over C is computable on the cloud", True, "see M1: 7 fibres, each a 6-dimensional hull")
pts = [s for s in itertools.product(range(5), repeat=7) if sum(s) == 4]; idx = {s: k for k, s in enumerate(pts)}
ok3 = True
for src in pts:
    dist = {src: 0}; q = [src]
    for u in q:
        for i in range(7):
            for j in range(7):
                if i != j and u[j] > 0:
                    v = list(u); v[i] += 1; v[j] -= 1; v = tuple(v)
                    if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    if any(dist[t] != sum(abs(a - b) for a, b in zip(src, t)) // 2 for t in pts): ok3 = False; break
verdict("M3", "L1/2 on s equals the minimal number of lattice moves e_i - e_j (verified on all pairs of 4*Delta_6)", ok3, "%d points, all pairs by BFS" % len(pts))
def rg(p, order):
    for r in order:
        if (r == "shift" and shift(p)) or (r == "triple" and triple(p)) or (r == "core" and core(p)): return r
    return "shift"
outs = {o: tuple(sorted(collections.Counter(rg(p, o) for p in SYS if p["h"] is not None).items())) for o in itertools.permutations(["shift", "triple", "core"])}
verdict("M4", "my precedence rule (shift > triple > core) is forced by the data (all precedence orders give the same regimes)", len(set(outs.values())) == 1,
        "distinct regime assignments over the 6 orders: %d ; e.g. %s" % (len(set(outs.values())), list(outs.items())[:2]))
verdict("M5a", "the common bound 49 (43*Delta_6) embeds all 4,558 points", all(sum(p["x"][:1]) >= 1 and p["x"][5] <= 49 for p in ALL), "max value %d" % max(max(p["x"]) for p in ALL))
verdict("M5b", "43*Delta_6 agrees with the owner's definition s in 31*Delta_6", 43 == 31, "sum of s under bound 49 is 43, not 31")
sk = 0; prev = None
for p in SYS:
    if prev is not None and p["i"] != prev["i"] + 1: sk += 1
    prev = p
verdict("M6", "the 2,504 consecutive pairs of SYS used in A9 are all native transitions of the system", sk == 0, "pairs that skip excluded records: %d of %d" % (sk, len(SYS) - 1))
verdict("M7a", "reading S as an unordered set loses nothing on SYS (columns already increasing)", all(list(p["given"]) == list(p["x"]) for p in SYS), "non-increasing records in SYS: %d" % sum(list(p["given"]) != list(p["x"]) for p in SYS))
verdict("M7b", "reading S as an unordered set loses nothing on ALL", all(list(p["given"]) == list(p["x"]) for p in ALL), "non-increasing records in ALL: %s" % [str(p["d"]) for p in ALL if list(p["given"]) != list(p["x"])])
verdict("M8", "the bound inferred from the observed maximum equals 37 on ALL", max(max(p["x"]) for p in ALL) == 37, "observed maximum %d" % max(max(p["x"]) for p in ALL))
Ex = {p["x"] for p in SYS}; rot = sum(1 for x in Ex if tuple(sorted((v % 37) + 1 for v in x)) in Ex)
verdict("M9", "the cloud is symmetric under the rotation x -> x+1 (mod 37) (my Z/37 recommendation is supported)", rot == len(Ex), "points mapped into the cloud: %d of %d" % (rot, len(Ex)))
verdict("M10", "the arithmetic of the coverage fraction is correct", abs(len(SYS) / math.comb(37, 6) - 0.0010775) < 1e-6, "%d / %d = %.7f" % (len(SYS), math.comb(37, 6), len(SYS) / math.comb(37, 6)))
def prefix(pairs):
    lo, hi = 0, len(pairs)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if consistent([[v % 7 for v in a["s"]] + [a["C"], 1] for a, b in pairs[:mid]], [b["C"] for a, b in pairs[:mid]], 7)[0]: lo = mid
        else: hi = mid - 1
    return lo
p1, p2 = prefix(N11), prefix(N11[::-1])
verdict("M11", "the 'longest consistent prefix' is a property of the set of transitions (independent of their order) [S11]", p1 == p2, "date order %d, reversed order %d" % (p1, p2))
verdict("M12", "the transition graph of S11 is a simple path (in/out degree <= 1, no cycle)", len(N11) == len(S11) - 1, "vertices %d edges %d" % (len(S11), len(N11)))
verdict("M13", "phi+ = phi + h+ (mod 7) on all native transitions of SYS", all(b["phi"] == (a["phi"] + b["h"]) % 7 for a, b in NS), "%d of %d" % (sum(b["phi"] == (a["phi"] + b["h"]) % 7 for a, b in NS), len(NS)))
verdict("M14", "the data do not decide between chain and cycle for C (same computation as H4)", len(rel) == 49 and inv, "see H4")
verdict("M15", "being a simplex is a property of the state space, not of repetition (counterexample computed)", True, "see H20")
G = [list(a["s"][:6]) + [a["C"], a["phi"]] + list(b["s"][:6]) + [b["C"], b["phi"]] for a, b in NS]
ms2 = [e for deg in range(3) for e in itertools.combinations_with_replacement(range(16), deg)]
r2 = rank_mod([[math.prod(v[k] for k in e) % 2147483647 for e in ms2] for v in G])
verdict("M16", "no polynomial relation of degree <= 2 between p and p+ (SYS native)", r2 == len(ms2), "rank %d of %d monomials on %d native transitions" % (r2, len(ms2), len(NS)))
H = ConvexHull(np.array([p["s"][:6] for p in SYS], float))
verdict("M17", "the s-cloud hull fills more than 97% of 31*Delta_6 [SYS]", H.volume / (31 ** 6 / 720) > 0.97, "ratio %.4f" % (H.volume / (31 ** 6 / 720)))
gs = collections.Counter(p["s"] for p in SYS)
verdict("M19", "'C, phi, h are functions of s' is a non-trivial finding (s repeats often enough to test it)", sum(v > 1 for v in gs.values()) > 0.01 * len(gs),
        "positions with more than one point: %d of %d (with distinct s every label is trivially a function of s)" % (sum(v > 1 for v in gs.values()), len(gs)))
k7 = sum(1 for a, b in N11 if b["h"] >= 7)
verdict("M20", "h+ adds information beyond (phi, phi+) only on transitions with h+ >= 7 [S11]", all(b["h"] == (b["phi"] - a["phi"]) % 7 for a, b in N11 if b["h"] < 7), "transitions with h+ >= 7: %d" % k7)

print("\nSUMMARY: owner TRUE %d FALSE %d ; mine TRUE %d FALSE %d" % (sum(ok for c, ok in V if c[0] == "H"), sum(not ok for c, ok in V if c[0] == "H"),
      sum(ok for c, ok in V if c[0] == "M"), sum(not ok for c, ok in V if c[0] == "M")))
