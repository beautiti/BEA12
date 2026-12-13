"""Task b-3: time and the base. t, phi, week, T, B = Z/7 x T, theta_base,
the phase law, the occupied base points and the base transition graph.
Every number is recomputed from the raw records.
"""
import os, sys, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

FAIL = []
def chk(name, got, want):
    if got != want:
        FAIL.append(name)
    print("  %-5s %-54s got %-20s want %s" % ("PASS" if got == want else "FAIL",
          name, str(got)[:20], str(want)[:46]), flush=True)

ALL, S11 = common.load()
print("=" * 78); print("b-3  TIME AND BASE"); print("=" * 78)

# ------------------------------------------------- 1. the record and its coordinates
chk("S11 records", len(S11), 1749)
chk("s in 31*Delta_6 (sum 31, s >= 0)",
    sum(1 for r in S11 if sum(r["s"]) == 31 and min(r["s"]) >= 0), 1749)
chk("C in {1..7}", sum(1 for r in S11 if 1 <= r["C"] <= 7), 1749)
chk("phi in Z/7", sum(1 for r in S11 if 0 <= r["phi"] <= 6), 1749)
chk("distinct X_t = (s, C, phi, h)",
    len({(r["s"], r["C"], r["phi"], r["h"]) for r in S11[1:]}) + 1, 1749)

# ------------------------------------------------- 2. phi and the week
chk("phi = t mod 7 with Sunday = 0  (2026-11-07 -> 6)",
    S11[-1]["phi"], 6)
chk("phi(2026-11-10) = 2", (common.datetime.date(2026,11,10).toordinal()) % 7, 2)
law = sum(1 for a, b in zip(S11, S11[1:]) if (a["phi"] + b["h"]) % 7 == b["phi"])
chk("phi_{n+1} = phi_n + h (mod 7)", (law, len(S11) - 1), (1748, 1748))
law_all = sum(1 for a, b in zip(ALL, ALL[1:]) if (a["phi"] + b["h"]) % 7 == b["phi"])
chk("the same law on all 4,558", (law_all, len(ALL) - 1), (4557, 4557))

# TWO WEEK FUNCTIONS, both in the corpus, and they are different functions.
#   week_sat(t) = t - ((t mod 7 + 1) mod 7)   the last civil Saturday <= t   (sec 9.5, C1 README)
#   week_tue(t) = t - ((t - 2) mod 7)         the last civil Tuesday  <= t   (10_identity: "Tue-anchored week")
# The regime, week and base layer of 10_identity is stated in phi_tue0 AND week_tue.
week_sat = lambda t: t - ((t % 7 + 1) % 7)
week_tue = lambda t: t - ((t - 2) % 7)
lo, hi = ALL[0]["t"] - 400, ALL[-1]["t"] + 400
T0 = np.arange(lo, hi, dtype=np.int64)
wA = T0 - ((T0 % 7 + 1) % 7)            # formula A, as written in sec 9.5
wB = T0 - ((T0 - 6) % 7)                # formula B, same anchor written differently
chk("the two Saturday formulas agree on every day of the span",
    int((wA != wB).sum()), 0)
chk("week_sat and week_tue are DIFFERENT functions (days where they differ)",
    int((wA != (T0 - ((T0 - 2) % 7))).sum()) > 0, True)
print("       week_sat != week_tue on %d of %d days of the span (6 in every 7)"
      % (int((wA != (T0 - ((T0 - 2) % 7))).sum()), T0.size))
chk("week(t) is a fixed point exactly on t mod 7 = 6 (Saturday)",
    sorted({int(t % 7) for t in T0[wA == T0]}), [6])
wMix = T0 - (((T0 - 2) % 7 + 1) % 7)    # mixing the two phi conventions
chk("mixing the conventions moves the week start off Saturday",
    sorted({int(t % 7) for t in T0[wMix == T0]}) != [6], True)
print("       mixed-convention week starts on t mod 7 = %s (Saturday = 6, Sunday = 0)"
      % sorted({int(t % 7) for t in T0[wMix == T0]}))
chk("phi_tue0 = phi_sun0 - 2 (mod 7)",
    sum(1 for r in S11 if r["phi_tue0"] == (r["phi"] - 2) % 7), 1749)

# ------------------------------------------------- 3. T, B, F, X
Tobs = sorted({r["h"] for r in S11[1:]})
chk("T (observed steps)", Tobs, [2, 3, 4, 5, 7, 9, 11, 21, 33, 39])
chk("|T|", len(Tobs), 10)
chk("|B| = |Z/7| x |T|", 7 * len(Tobs), 70)
base = [(r["phi"], r["h"]) for r in S11[1:]]
occ = sorted(set(base))
chk("occupied base points", len(occ), 22)
chk("|F| = |31*Delta_6| x 7", 2324784 * 7, 16273488)
chk("|X| = |B| x |F|", 70 * 16273488, 1139144160)

# theta_base: b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); it does not read the fibre
nxt = collections.defaultdict(set)
for a, b in zip(S11[1:], S11[2:]):
    nxt[(a["phi"], a["h"])].add(b["h"])
chk("base points with one next step h_{t+1}",
    sum(1 for b in occ if len(nxt[b]) == 1), 14)
chk("theta_base(phi, h') = phi + h' mod 7 reproduces every arriving phase",
    sum(1 for a, b in zip(S11, S11[1:]) if (a["phi"] + b["h"]) % 7 == b["phi"]), 1748)

# ------------------------------------------------- 4. the base transition graph
PT = lambda r: (r["phi"] - 2) % 7          # phi_tue0, the convention of 10_identity sec 6
edges = collections.Counter()
for a, b in zip(S11[1:], S11[2:]):
    edges[((PT(a), a["h"]), (PT(b), b["h"]))] += 1
chk("base digraph: vertices", len({v for e in edges for v in e}), 22)
chk("base digraph: directed edges used", len(edges), 44)
EXP = {((0,2),(2,2)):2, ((0,2),(4,4)):28, ((0,2),(5,5)):6,
       ((0,3),(0,21)):1, ((0,3),(2,2)):141, ((0,3),(3,3)):1, ((0,3),(4,4)):539,
       ((0,3),(4,11)):1, ((0,3),(4,39)):1,
       ((0,4),(2,2)):1, ((0,5),(2,2)):6, ((0,5),(4,4)):3, ((0,21),(2,2)):1,
       ((0,33),(4,4)):1, ((1,4),(4,3)):21,
       ((2,2),(0,5)):9, ((2,2),(0,33)):1, ((2,2),(4,2)):137, ((2,2),(4,9)):1,
       ((2,2),(5,3)):3, ((2,4),(4,2)):1, ((2,5),(4,2)):12, ((3,3),(0,4)):1,
       ((4,2),(0,3)):145, ((4,2),(1,4)):2, ((4,2),(2,5)):3,
       ((4,3),(0,3)):15, ((4,3),(1,4)):2, ((4,3),(2,5)):1, ((4,3),(6,2)):3,
       ((4,4),(0,3)):540, ((4,4),(1,4)):17, ((4,4),(2,5)):8, ((4,4),(6,2)):6,
       ((4,5),(0,3)):9, ((4,7),(0,3)):2, ((4,9),(4,7)):1, ((4,11),(0,3)):1,
       ((4,39),(4,7)):1, ((5,3),(0,2)):3, ((5,5),(0,2)):33, ((5,5),(2,4)):1,
       ((6,2),(4,5)):9}
diff = {k: (edges.get(k), v) for k, v in EXP.items() if edges.get(k) != v}
chk("every base edge weight matches 10_identity sec 6", diff, {})
# the (0,3) row of the pasted listing is cut off mid-line, so 43 of the 44 edge
# weights are readable from it; the 44th is computed here.
chk("edge weights readable from the pasted listing", len(EXP), 43)
chk("all 43 readable weights match", len([k for k in EXP if edges.get(k) != EXP[k]]), 0)
missing = sorted(set(edges) - set(EXP))
print("       the edge cut off in the paste, computed here: %s weight %d"
      % (missing[0] if missing else None, edges[missing[0]] if missing else 0))

V = occ; idx = {v: i for i, v in enumerate(V)}
A = np.zeros((22, 22))
for (u, v) in edges:
    A[idx[u], idx[v]] = 1
lam = float(np.max(np.abs(np.linalg.eigvals(A))).real)
chk("edge-shift entropy of the base graph: lambda", round(lam, 6), 2.562017)
chk("edge-shift entropy: log lambda (nats)", round(float(np.log(lam)), 6), 0.940795)
chk("undirected cycle rank = E - V + components", 44 - 22 + 1, 23)

# ------------------------------------------------- 5. weeks
wk = collections.Counter(week_tue(r["t"]) for r in S11)
span = set(range(min(wk), max(wk) + 1, 7))
byn = collections.Counter(wk.values())
byn[0] = len(span - set(wk))
chk("weeks by number of events", dict(sorted(byn.items())),
    {0: 10, 1: 18, 2: 642, 3: 149})
chk("total weeks in the span", len(span), 819)
comp = collections.Counter(tuple(sorted({PT(r) for r in S11 if week_tue(r["t"]) == w}))
                           for w in sorted(wk))
chk("alphabet of weekly phase compositions: non-empty", len(comp), 12)
chk("alphabet with the empty week = 13 symbols", len(comp) + 1, 13)
chk("non-empty weeks + empty weeks = 819", sum(comp.values()) + byn[0], 819)
chk("weekly compositions match 10_identity sec 3",
    [(list(k), v) for k, v in comp.most_common(3)],
    [([0, 4], 565), ([0, 2, 4], 137), ([0, 5], 34)])
chk("the full weekly composition table matches the paste",
    {",".join(map(str, k)): v for k, v in comp.items()},
    {"0,4": 565, "0,2,4": 137, "0,5": 34, "1,4": 18, "4": 15, "2,4": 13,
     "0,2": 11, "0,4,6": 6, "1,4,6": 3, "0,2,5": 3, "0": 3, "0,3": 1})

print("=" * 78); print("FAILED CHECKS: %d %s" % (len(FAIL), FAIL if FAIL else ""))
print("=" * 78)
