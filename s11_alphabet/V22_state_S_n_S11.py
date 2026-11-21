# V22: the owner's full state S_n = (m_n, j_n, |pi^-1(m_n)|) on S11 (D4), n = 0..N-1 in date order, and its
#   components along consecutive pairs n -> n+1 next to the time coordinates (phi_n, h_n, h_{n+1}).
#   D   = {(x, C) : x a 6-subset of {1..37}, C in {1..7}}  (N_A = 37, K = 7 read from the S11 rows; C may equal an element of x).
#   y   = sorted(x + [C]) (7-multiset) ; m = (y1-1, y2-y1, ..., y7-y6, 37-y7) in 36*Delta_7 ; pi(x, C) = m.
#   j   = first index of C in y (0..6) ; Phi(x, C) = (m, j).
#   |pi^-1(m)| = number of (x, C) in D with sorted(x + [C]) = y(m): enumerated exactly (C ranges over the values of y that are <= K;
#   x = y with one copy of C removed must be 6 distinct values). Exact counts only: no model, no permutation, no probability.
#   The coupling variable Psi_n is NOT computed: its formula was not given.
import csv, datetime, collections, hashlib
SRC = "R1/data/stage2_colex_formal.csv"
with open(SRC, newline="") as fh:
    rows = [r for r in csv.DictReader(fh) if r["segment"] == "S11"]
for col in ("date", "Q", "W", "E", "R", "T", "y", "Abc", "N_A", "K"):
    if col not in rows[0]: raise SystemExit("missing column %r: the run stops" % col)
if {(r["N_A"], r["K"]) for r in rows} != {("37", "7")}: raise SystemExit("S11 rows must all have N_A = 37, K = 7: the run stops")
N_A, K = 37, 7
rows.sort(key=lambda r: r["date"])
if len(rows) != 1749 or len({r["date"] for r in rows}) != 1749: raise SystemExit("S11 must hold 1,749 distinct dates: the run stops")
T0 = datetime.date(2011, 3, 1)
def fibre(y):
    out = set()
    for c in set(y):
        if c > K: continue
        x = list(y); x.remove(c)
        if len(set(x)) == 6 and all(1 <= v <= N_A for v in x): out.add((tuple(x), c))
    return out
S = []
for i, r in enumerate(rows):
    x = [int(r[k]) for k in ("Q", "W", "E", "R", "T", "y")]; c = int(r["Abc"]); t = datetime.date.fromisoformat(r["date"])
    if len(set(x)) != 6 or not all(1 <= v <= N_A for v in x) or not 1 <= c <= K: raise SystemExit("record %s outside D: the run stops" % r["date"])
    y = sorted(x + [c]); m = (y[0] - 1,) + tuple(y[k + 1] - y[k] for k in range(6)) + (N_A - y[6],); j = y.index(c)
    F = fibre(y)
    if (tuple(sorted(x)), c) not in F: raise SystemExit("own preimage missing at %s: the run stops" % r["date"])
    yb = [m[0] + 1]
    for k in range(1, 7): yb.append(yb[-1] + m[k])
    xb = list(yb); cb = xb.pop(j)
    if (sorted(xb), cb) != (sorted(x), c): raise SystemExit("Phi not inverted at %s: the run stops" % r["date"])
    S.append(dict(n=i, d=(t - T0).days, phi=(t - T0).days % 7, h=(t - datetime.date.fromisoformat(rows[i - 1]["date"])).days if i else None,
                  m=m, j=j, f=len(F), Cin=c in x))
print("S11 N = %d ; n = 0..%d in date order ; consecutive pairs %d" % (len(S), len(S) - 1, len(S) - 1))
print("\n0. CHECKS: sum m = 36 and m >= 0 on %d/%d ; Phi(x,C) = (m,j) inverted exactly on %d/%d ; own (x,C) in pi^-1(m) on %d/%d"
      % (sum(sum(s["m"]) == 36 and min(s["m"]) >= 0 for s in S), len(S), len(S), len(S), len(S), len(S)))
print("   distinct m %d ; distinct (m, j) %d ; records with C in x %d" % (len({s["m"] for s in S}), len({(s["m"], s["j"]) for s in S}), sum(s["Cin"] for s in S)))
print("\n1. STATE COMPONENTS on S11")
print("   j_n counts:", dict(sorted(collections.Counter(s["j"] for s in S).items())))
print("   |pi^-1(m_n)| counts:", dict(sorted(collections.Counter(s["f"] for s in S).items())), "; range", min(s["f"] for s in S), "..", max(s["f"] for s in S))
print("   (|pi^-1(m_n)|, C in x) counts:", dict(sorted(collections.Counter((s["f"], s["Cin"]) for s in S).items())))
P = list(zip(S, S[1:]))
print("\n2. ALONG CONSECUTIVE PAIRS n -> n+1 (%d pairs)" % len(P))
print("   Delta|pi^-1|_{n+1} counts:", dict(sorted(collections.Counter(b["f"] - a["f"] for a, b in P).items())))
print("   I(j_{n+1} != j_n): 1 on %d, 0 on %d" % (sum(a["j"] != b["j"] for a, b in P), sum(a["j"] == b["j"] for a, b in P)))
print("   (every cell is printed with its exact count; no cell is merged, no interval, no model)")
print("\n3. BY TIME STEP h_{n+1}: pairs ; I(j change)=1 ; Delta|pi^-1| counts")
by_h = collections.defaultdict(list)
for a, b in P: by_h[b["h"]].append((a, b))
for h in sorted(by_h):
    L = by_h[h]; print("   h=%-2d pairs %-4d j-change %-4d Delta|pi^-1| %s" % (h, len(L), sum(a["j"] != b["j"] for a, b in L), dict(sorted(collections.Counter(b["f"] - a["f"] for a, b in L).items()))))
print("\n4. BY TIME STATE (phi_n, h_{n+1}) with at least one pair: pairs ; j-change ; Delta|pi^-1| counts")
W = "Tue Wed Thu Fri Sat Sun Mon".split(); by_state = collections.defaultdict(list)
for a, b in P: by_state[(a["phi"], b["h"])].append((a, b))
for k in sorted(by_state, key=lambda k: (-len(by_state[k]), k)):
    L = by_state[k]; print("   (%s, %-2d) pairs %-4d j-change %-4d Delta|pi^-1| %s" % (W[k[0]], k[1], len(L), sum(a["j"] != b["j"] for a, b in L), dict(sorted(collections.Counter(b["f"] - a["f"] for a, b in L).items()))))

# structured output: one row per n (the full state S_n and the time coordinates), and its sha256
CSV = "s11_alphabet/V22_state_S_n_S11.csv"
with open(CSV, "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n"); w.writerow(["n", "d", "phi", "h"] + ["m%d" % k for k in range(8)] + ["j", "fibre_size", "C_in_x"])
    for s_ in S: w.writerow([s_["n"], s_["d"], s_["phi"], "" if s_["h"] is None else s_["h"]] + list(s_["m"]) + [s_["j"], s_["f"], int(s_["Cin"])])
with open(CSV, "rb") as fh: print("\n5. structured output %s : %d rows ; sha256 %s" % (CSV, len(S), hashlib.sha256(fh.read()).hexdigest()))
