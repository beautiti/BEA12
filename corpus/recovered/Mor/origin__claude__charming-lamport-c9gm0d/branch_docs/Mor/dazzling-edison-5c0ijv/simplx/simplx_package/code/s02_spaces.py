"""Step 2. Base space D of every regime (the user's table), two independent counts, field, and the union question.

User's table:
  S9,S10,S11 : D = {s in Z>=0^7 : sum s = N-6} x [K]                    (x 6-subset of [N], C in [K], C may be in x)
  S1,S3..S8  : D = {s in Z>=0^8 : sum s = N-7} x {1..7}                 (7-subset of [N] with one marked element)
"""
from lib import *

d = load()
A = d[COLS].to_numpy(int)
c = d["Abc"].to_numpy(int)
merge = (A == c[:, None]).any(1)
TH = {}
for s in SEG_ORDER:
    i = (d.segment == s).to_numpy()
    TH[s] = (int(A[i, 5].max()), int(c[i].max()), int(merge[i].any()))


def compositions_dp(total, parts):
    """number of s in Z>=0^parts with sum = total, by dynamic programming (independent of the binomial formula)."""
    row = [1] + [0] * total
    for _ in range(parts):  # row starts as the 0-part table [1,0,0,...]
        acc, new = 0, []
        for v in row:
            acc += v
            new.append(acc)
        row = new
    return row[total]


out("=== 02 SPACES ===")
out("--- 2.1 size of D per regime: closed formula vs DP count ---")
out("regime | type | N | K | simplex | |simplex| formula | |simplex| DP | factor | |D| | prime p (smallest p>=N) | p^m (polynomials per output coord) | transitions")
for s in SEG_ORDER:
    N, K, mu = TH[s]
    n = int((d.segment == s).sum())
    if s == "S2":
        out(f"{s} | n=3: not determinable (see 01). maxima: N={N}, K={K}, mu={mu}")
        continue
    if mu == 1:
        tot, parts, fac = N - 6, 7, K
        f1 = comb(N, 6)
        typ = "6-set x C in [K]"
    else:
        tot, parts, fac = N - 7, 8, 7
        f1 = comb(N, 7)
        typ = "7-set, marked pos"
        assert K == N
    f2 = compositions_dp(tot, parts)
    p = next_prime_ge(N)
    m = parts - 1 + 1  # free gap coordinates + one coordinate for C (or marked position)
    out(f"{s:4s} | {typ} | {N} | {K} | sum={tot}, parts={parts} | {f1:,} | {f2:,} | x{fac} | {f1*fac:,} | F_{p} | {p}^{m} = {p**m:,} | {n-1}")
    assert f1 == f2

out("\n--- 2.2 brute-force enumeration of Delta(S11) and the gap bijection ---")
from itertools import combinations
cnt = 0
seen = set()
for comb6 in combinations(range(1, 38), 6):
    g = (comb6[0] - 1, comb6[1] - comb6[0] - 1, comb6[2] - comb6[1] - 1, comb6[3] - comb6[2] - 1,
         comb6[4] - comb6[3] - 1, comb6[5] - comb6[4] - 1, 37 - comb6[5])
    assert min(g) >= 0 and sum(g) == 31
    seen.add(g)
    cnt += 1
out("6-subsets of [37] enumerated:", f"{cnt:,}", " distinct gap vectors:", f"{len(seen):,}", " (bijection iff equal):", cnt == len(seen))
i11 = (d.segment == "S11").to_numpy()
S11 = gaps_of(A[i11], 37)
out("S11 observed rows mapped to gaps: min coord", S11.min(), " sums all 31:", bool((S11.sum(1) == 31).all()))

out("\n--- 2.3 7-set with marked element (S1,S3..S8): check the identity |{(x,c): c not in x}| = 7*C(N,7) ---")
for N in sorted({TH[s][0] for s in SEG_ORDER if TH[s][2] == 0}):
    out(f"N={N}: C(N,6)*(N-6) = {comb(N,6)*(N-6):,} ; 7*C(N,7) = {7*comb(N,7):,} ; equal: {comb(N,6)*(N-6) == 7*comb(N,7)}")
for s in SEG_ORDER:
    if TH[s][2] == 0:
        i = (d.segment == s).to_numpy()
        B = np.sort(np.column_stack([A[i], c[i]]), axis=1)
        pos = (B == c[i][:, None]).argmax(1) + 1
        out(f"{s}: rows {i.sum()}, all 7 values distinct: {bool((np.diff(B,axis=1)>0).all())}, "
            f"marked position (1..7) counts {np.bincount(pos, minlength=8)[1:].tolist()}")

out("\n--- 2.4 the factor '{1..7}' is NOT the same object in S11 and in S1,S3..S8 ---")
out("S11: the factor is the VALUE C in [7]. S1,S3..S8: the factor is the POSITION of c inside the sorted 7-set (c itself ranges over [N]).")
i1 = np.where(d.segment == "S1")[0][0]
B = sorted(A[i1].tolist() + [int(c[i1])])
out(f"example S1 {d.date[i1].date()}: x={A[i1].tolist()} c={c[i1]} -> 7-set {B}, marked position {B.index(int(c[i1]))+1}; value c={c[i1]}")
i11f = np.where(i11)[0][0]
out(f"example S11 {d.date[i11f].date()}: x={A[i11f].tolist()} C={c[i11f]} -> factor value {c[i11f]}")
i3 = (d.segment == "S3").to_numpy()
B3 = np.sort(np.column_stack([A[i3], c[i3]]), axis=1)
pos3 = (B3 == c[i3][:, None]).argmax(1) + 1
out("S3 rows where marked position != value c:", int((pos3 != c[i3]).sum()), "of", int(i3.sum()))

out("\n--- 2.5 union question: inclusion among the D_s inside the ambient U = {(x,c): x in C([49],6), c in [49]} ---")
out("D(N,K,mu) subset of D(N',K',mu')  iff  N<=N', K<=K', mu<=mu'  (all three are monotone constraints)")
segs = [s for s in SEG_ORDER if s != "S2"]
out("row subset of column (1=yes):")
out("      " + " ".join(f"{t:>4s}" for t in segs))
for a in segs:
    out(f"{a:5s} " + " ".join(f"{int(all(x <= y for x, y in zip(TH[a], TH[b]))):>4d}" for b in segs))


def sizeD(N, K, mu):
    if mu:
        return comb(N, 6) * K
    return sum(comb(N - (1 if cc <= N else 0), 6) for cc in range(1, K + 1))


NU, KU = max(TH[s][0] for s in segs), max(TH[s][1] for s in segs)
out(f"union space D_U = D(max N, max K, mu=1) = D({NU},{KU},1), |D_U| = {sizeD(NU,KU,1):,}")
out("sum of |D_s| over the 10 regimes =", f"{sum(sizeD(*TH[s]) for s in segs):,}")

out("\n--- 2.6 boundary transitions: is the image (first row of s+1) inside D_s? is the preimage inside D_{s+1}? ---")


def member(i, th):
    N, K, mu = th
    return bool(A[i, 5] <= N and 1 <= c[i] <= K and (mu or not merge[i]))


nb_out = 0
for s, t in zip(SEG_ORDER[:-1], SEG_ORDER[1:]):
    a = np.where(d.segment == s)[0][-1]
    b = np.where(d.segment == t)[0][0]
    m1, m2 = member(b, TH[s]), member(a, TH[t])
    nb_out += (not m1)
    out(f"{s}->{t}: last({d.date[a].date()}) x={A[a].tolist()} c={c[a]} | first({d.date[b].date()}) x={A[b].tolist()} c={c[b]} | "
        f"first in D_{s}: {m1} | last in D_{t}: {m2}")
out("boundary transitions whose image is outside the left regime's space:", nb_out, "of 10")

out("\n--- 2.7 first-order determinism tests (a function must give one successor per state) ---")


def conflicts(keys, label):
    succ = {}
    for t in range(len(keys) - 1):
        succ.setdefault(keys[t], set()).add(keys[t + 1])
    rep = {k: v for k, v in succ.items() if len(v) > 1}
    cnt = pd.Series(keys).value_counts()
    out(f"{label}: distinct states {len(set(keys))} of {len(keys)}, states seen >1 time {int((cnt>1).sum())}, "
        f"states with >1 distinct successor {len(rep)}")
    return rep


full = [tuple(A[t].tolist()) + (int(c[t]),) for t in range(len(d))]
xonly = [tuple(A[t].tolist()) for t in range(len(d))]
fullw = [k + (int(d.wd[t]),) for t, k in enumerate(full)]
rep = conflicts(full, "UNION, state (x,c)")
for k in rep:
    ts = [t for t in range(len(d) - 1) if full[t] == k]
    out("   conflict:", k, [(str(d.date[t].date()), d.segment[t], full[t + 1]) for t in ts])
conflicts(fullw, "UNION, state (x,c,weekday)")
rx = conflicts(xonly, "UNION, state x only")
for k in rx:
    ts = [t for t in range(len(d) - 1) if xonly[t] == k]
    out("   x-conflict:", k, [(str(d.date[t].date()), d.segment[t], d.segment[t + 1]) for t in ts])
for s in segs:
    ii = np.where(d.segment == s)[0]
    conflicts([full[t] for t in ii], f"{s}, state (x,c)")
# do states repeat ACROSS regimes?
cross = {}
for t, k in enumerate(full):
    cross.setdefault(k, set()).add(d.segment[t])
out("states (x,c) occurring in two different regimes:", sum(len(v) > 1 for v in cross.values()))
crossx = {}
for t, k in enumerate(xonly):
    crossx.setdefault(k, set()).add(d.segment[t])
out("6-sets x occurring in two different regimes:", sum(len(v) > 1 for v in crossx.values()))

out("\n--- 2.8 polynomial reconstruction: what the data can and cannot fix ---")
for s in ["S11", "S10", "S9"]:
    N, K, mu = TH[s]
    p = next_prime_ge(N)
    n = int((d.segment == s).sum()) - 1
    out(f"{s}: every map F_{p}^7 -> F_{p} is a polynomial of degree <{p} per variable; dimension {p}^7 = {p**7:,}. "
        f"restricted to D: dimension |D| = {sizeD(N,K,mu):,}. data equations per output coordinate: {n}. "
        f"free parameters left: {sizeD(N,K,mu)-n:,}")
