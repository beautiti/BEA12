# verify_claims.py - computational verification of every claim made in the answer "concrete answers on the actual research".
# Each claim is recomputed from the raw data file and the P_128 certificate (not from memory, not from earlier answers),
# and compared with the value that was claimed. Output: one line per claim, MATCH or MISMATCH, with both values.
# Claims that are statements about the process (what was asked, when) have no computational proof and are listed as such.
# Usage (repository root):  python3 -I simplex_identity/claims_check/verify_claims.py
import json, datetime, collections, math, re, sys, os, hashlib
import numpy as np, openpyxl
RESULTS = []
def claim(cid, text, claimed, computed, ok=None):
    ok = (claimed == computed) if ok is None else ok
    RESULTS.append(ok); print("[%s] %-8s %s\n        claimed: %s\n        computed: %s" % (cid, "MATCH" if ok else "MISMATCH", text, claimed, computed)); sys.stdout.flush()

# ---------------- data, exactly as in time_layer_v2 (recomputed here, independently) ----------------
src = "R1/data/jspreadsheet.xlsx"; print("data sha256", hashlib.sha256(open(src, "rb").read()).hexdigest())
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = [r for r in list(openpyxl.load_workbook(src, read_only=True).active.iter_rows(values_only=True))[1:] if r[2] is not None]
recs = sorted((as_date(r[1]), [int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5)); O = recs[i0:]; N = len(O)
t = np.array([d.toordinal() for d, _, _ in O]); h = np.diff(t); phi = t % 7
X = np.array([x for _, x, _ in O]); C = np.array([c for _, _, c in O])
Y = np.sort(np.hstack([X, C[:, None]]), axis=1); M = np.hstack([Y[:, :1] - 1, np.diff(Y, axis=1), 37 - Y[:, 6:7]])
J = (X < C[:, None]).sum(1); INX = (X == C[:, None]).any(1)
DEL = (np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(C))) - np.abs(np.diff(Y, axis=0)).sum(1)
cert = json.load(open("simplex_identity/certificates/convS_certificate.json")); V = np.array(cert["vertices"])
# cross-check with the committed v2 tables
import csv
Sv = list(csv.DictReader(open("simplex_identity/time_layer_v2/states.csv"))); Tv = list(csv.DictReader(open("simplex_identity/time_layer_v2/transitions.csv")))
claim("0.1", "recomputed m_n equal the m column of time_layer_v2/states.csv for all n", True, all([int(v) for v in r["m"].split()] == M[n].tolist() for n, r in enumerate(Sv)))
claim("0.2", "recomputed Delta_n equal the Delta column of time_layer_v2/transitions.csv", True, all(int(r["Delta"]) == int(DEL[n]) for n, r in enumerate(Tv)))
WD = {p: datetime.date.fromordinal(int(tt)).strftime("%a") for p, tt in zip(phi.tolist(), t.tolist())}
claim("0.3", "phi -> weekday mapping 2=Tue, 4=Thu, 6=Sat, 0=Sun, 1=Mon, 3=Wed, 5=Fri", {0: "Sun", 1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat"}, dict(sorted(WD.items())))

# ---------------- section 1: Lipschitz constant (L1 on m) ----------------
D = np.abs(M[:, None] - M[None]).sum(2); A = D[:-1, :-1]; Bs = D[1:, 1:]; iu = np.triu_indices(N - 1, 1); R = Bs[iu] / A[iu]
claim("1.1", "L* = max d(m_n+1, m_n'+1) / d(m_n, m_n') = 20", 20.0, float(R.max()))
k = R.argmax(); claim("1.2", "L* is attained at a pair with d(m_n, m_n') = 2 whose successors are 40 apart", (2, 40), (int(A[iu][k]), int(Bs[iu][k])))
claim("1.3", "quantiles 50/90/99% of the ratios = 1.0 / 1.727 / 2.875", [1.0, 1.727, 2.875], np.quantile(R, [.5, .9, .99]).round(3).tolist())
nn = np.where(np.eye(N - 1, dtype=bool), 10 ** 9, A).argmin(1)
claim("1.4", "mean successor distance of nearest-state pairs = 32.33 ; mean over all pairs = 32.22", (32.33, 32.22), (round(float(Bs[np.arange(N - 1), nn].mean()), 2), round(float(Bs[iu].mean()), 2)))

# ---------------- section 2: pulling triangulation has a common apex ----------------
common = set(range(len(V)))
for s in cert["triangulation_simplices"]: common &= set(s)
claim("2.1", "all 2,915 simplices of the certified (pulling) triangulation share the vertex [0,0,1,1,1,1,1,31]", [[0, 0, 1, 1, 1, 1, 1, 31]], [V[i].tolist() for i in sorted(common)])
claim("2.2", "hence the simplex-option skeleton distance between any two states is 0 (both vertex sets contain the apex) -> 1748 zeros", True, len(common) >= 1)

# ---------------- section 3: skeleton distances, L1 on y vs L1 on m ----------------
adj = collections.defaultdict(set)
for a, b in cert["edges"]: adj[a].add(b); adj[b].add(a)
GD = np.full((len(V), len(V)), 99)
for s in range(len(V)):
    GD[s, s] = 0; q = [s]
    while q:
        nq = []
        for u in q:
            for w in adj[u]:
                if GD[s, w] > GD[s, u] + 1: GD[s, w] = GD[s, u] + 1; nq.append(w)
        q = nq
def skel(P, Vp):
    Dn = np.abs(P[:, None] - Vp[None]).sum(2); near = Dn == Dn.min(1, keepdims=True); dmin = np.array([GD[near[n]].min(0) for n in range(N)])
    return dict(sorted(collections.Counter(np.where(near[1:], dmin[:-1], 99).min(1).tolist()).items()))
YV = np.array([[1 + v[:j].sum() for j in range(1, 8)] for v in V])
claim("3.1", "skeleton distances with L1 on y (used in v2)", {0: 162, 1: 636, 2: 451, 3: 499}, skel(Y, YV))
claim("3.2", "skeleton distances with L1 on m (the V_0 norm of the specification)", {0: 157, 1: 612, 2: 613, 3: 366}, skel(M, V))
claim("3.3", "v2 configuration uses L1 on y for the skeleton", True, "L1 distance on y" in json.load(open("simplex_identity/time_layer_v2/config.json"))["section_3"]["B_skeleton"]["mapping"])

# ---------------- section 4: RQA radii ----------------
Dy = np.abs(Y[:, None] - Y[None]).sum(2); iuN = np.triu_indices(N, 1)
rq = json.load(open("simplex_identity/rejected/time_layer_config.json"))["rqa"]
claim("4.1", "rejected version used eps = 11 and 15 = 1% and 5% quantiles of all pairwise L1-on-y distances", [11, 15], [int(np.quantile(Dy[iuN], q)) for q in rq["eps_quantiles"]])
claim("4.2", "at eps = 2 in L1 on m there are 10 recurrent pairs", 10, int((D[iuN] <= 2).sum()))
claim("4.3", "number of pairs = 1,528,626 (about 1.53 million)", 1528626, int(N * (N - 1) // 2))

# ---------------- section 5: comparison functionals used ----------------
rej = open("simplex_identity/rejected/time_layer_S11.py").read(); v2 = open("simplex_identity/time_layer_v2/time_layer_v2.py").read()
claim("5.1", "rejected version used MI and KS ; v2 uses weighted TV", (True, True, True), ("from stats_core import" in rej and " mi(" in rej, " ks(" in rej, "def wtv(" in v2))

# ---------------- section 6: Sigma_N range ----------------
rep = open("simplex_identity/time_layer_v2/report.txt").read()
nq = len(re.findall(r"^\[4\] 3[ABC] ", rep, re.M)); nout = len(re.findall(r"OUTSIDE\s*$", rep, re.M))
claim("6.1", "62 quantities, each against its own central 95% ; expected by chance 62 x 0.05 = 3.1 ; observed outside = 2", (62, 3.1, 2), (nq, round(nq * 0.05, 1), nout))
claim("6.2", "v2 configured range = central 95% per quantity", [0.025, 0.975], json.load(open("simplex_identity/time_layer_v2/config.json"))["section_4"]["range_of_Sigma_N"])

# ---------------- section 7: degenerate quantities of the rejected version ----------------
def ent(a): _, c = np.unique(a, axis=0, return_counts=True); p = c / c.sum(); return float(-(p * np.log2(p)).sum())
def mi(a, b):
    ab = np.hstack([np.asarray(a).reshape(len(a), -1), np.asarray(b).reshape(len(b), -1)]); return ent(np.asarray(a).reshape(len(a), -1)) + ent(np.asarray(b).reshape(len(b), -1)) - ent(ab)
TH = phi[:-1] * 100 + h
rng = np.random.default_rng(0); vals1, vals2, rr = [], [], []
def RR(Dm, eps): return float((Dm[iuN] <= eps).mean())
for b in range(20):
    p = rng.permutation(N); m = M[p]; vals1.append(round(mi(m[:-1], m[1:]), 3)); vals2.append(round(mi(TH, m[1:]), 4)); rr.append(RR(Dy[np.ix_(p, p)], 11))
claim("7.1", "I(S_n; S_n+1) = log2(1748) = 10.771 for the observed order and for every permutation (20 checked)", {10.771}, set([round(mi(M[:-1], M[1:]), 3)] + vals1))
claim("7.2", "I((phi_n, h_n+1); S_n+1) = H(phi_n, h_n+1) = 2.2865 for the observed order and every permutation", {2.2865}, set([round(mi(TH, M[1:]), 4)] + vals2))
claim("7.3", "TE = I(S_n+1; (phi,h) | S_n) = 0 because every value of S_n occurs once", N, len({tuple(r) for r in M.tolist()}))
claim("7.4", "RR is the same for every permutation (20 checked, eps = 11)", 1, len(set([RR(Dy, 11)] + rr)))

# ---------------- section 8: consistency over halves not tested ----------------
claim("8.1", "v2 code contains no split of S11 into halves (no consistency test)", True, not re.search(r"half|N // 2|halves", v2))

# ---------------- section 9: (phi, h) table and stratified comparisons ----------------
tab = dict(sorted(collections.Counter(zip(phi[:-1].tolist(), h.tolist())).items()))
claim("9.1", "Tue: h=2 151, h=4 571, h=5 34 ; Thu: h=2 150 ; Sat: h=3 712", (151, 571, 34, 150, 712), (tab.get((2, 2)), tab.get((2, 4)), tab.get((2, 5)), tab.get((4, 2)), tab.get((6, 3))))
oth = [c for k_, c in tab.items() if k_ not in [(2, 2), (2, 4), (2, 5), (4, 2), (6, 3)]]
claim("9.2", "all other (phi, h) combinations have 1 to 36 transitions", (1, 36), (min(oth), max(oth)))
s2 = (phi[:-1] == 2) & (h == 2); s4 = (phi[:-1] == 2) & (h == 4)
claim("9.3", "Tue, h=2: isometries 110 of 151 (72.8%) ; Tue, h=4: 421 of 571 (73.7%)", (110, 151, 72.8, 421, 571, 73.7),
      (int((DEL[s2] == 0).sum()), int(s2.sum()), round(100 * (DEL[s2] == 0).mean(), 1), int((DEL[s4] == 0).sum()), int(s4.sum()), round(100 * (DEL[s4] == 0).mean(), 1)))
claim("9.4", "h >= 7: 7 transitions, 6 of them with Delta = 0", (7, 6), (int((h >= 7).sum()), int((DEL[h >= 7] == 0).sum())))
def tv(a, b):
    ca, cb = collections.Counter(np.asarray(a).tolist()), collections.Counter(np.asarray(b).tolist()); return 0.5 * sum(abs(ca[x] / len(a) - cb[x] / len(b)) for x in set(ca) | set(cb))
contrib = {g: (h == g).mean() * tv(DEL[h == g], DEL) for g in np.unique(h)}; tot = sum(contrib.values())
big7 = sum(v for g, v in contrib.items() if g >= 7)
print("        decomposition of wTV(Delta | h) = %.6f into groups: %s" % (tot, {int(g): round(v, 6) for g, v in contrib.items()}))
claim("9.5", "the deviation 'Delta vs h' (wTV = 0.0404244 in report.txt) rests mainly on the h >= 7 groups (share of the total)", "share > 0.5", "share = %.3f" % (big7 / tot), ok=(big7 / tot > 0.5) and abs(tot - 0.0404244) < 1e-6)
jt = {p: dict(sorted(collections.Counter(J[:-1][(phi[:-1] == p) & (h == 2)].tolist()).items())) for p in (2, 4)}
claim("9.6", "j_n at h=2: Tue {0:85, 1:57, 2:5, 3:4} ; Thu {0:100, 1:34, 2:15, 3:1}", {2: {0: 85, 1: 57, 2: 5, 3: 4}, 4: {0: 100, 1: 34, 2: 15, 3: 1}}, jt)
cj = {int(g): (phi == g).mean() * tv(J[phi == g], J) for g in np.unique(phi)}
print("        decomposition of wTV(j | phi) = %.6f into groups: %s" % (sum(cj.values()), {g: round(v, 6) for g, v in cj.items()}))
claim("9.7", "wTV(j | phi) reproduces the report value 0.0371265", True, abs(sum(cj.values()) - 0.0371265) < 1e-6)

# ---------------- section 11: thresholds and small groups ----------------
claim("11.1", "thresholds used: >= 100 (rejected support lists) and >= 30 pairs (v2 D1)", (True, 30), ("(g_arr == g).sum() >= 100" in rej, json.load(open("simplex_identity/time_layer_v2/config.json"))["section_3"]["B_D1"]["min_pairs_per_dt"]))
claim("11.2", "small groups: Mon 9, Wed 21, Fri 1, Sun 37 ; h >= 7: 7 transitions", (9, 21, 1, 37, 7), (int((phi == 1).sum()), int((phi == 3).sum()), int((phi == 5).sum()), int((phi == 0).sum()), int((h >= 7).sum())))

# ---------------- section 12: which v2 quantities are invariant under an order-preserving relabelling ----------------
# g(v) = v (v + 1) / 2 is strictly increasing but not affine. A quantity that requires only the order of the values must be
# unchanged when every value v is replaced by g(v). Quantities defined through P_128 or its skeleton cannot be computed after
# relabelling (P_128 is defined for values 1..37), so they require the interval level by construction.
g = lambda v: v * (v + 1) // 2
Xg, Cg = g(X), g(C); Yg = np.sort(np.hstack([Xg, Cg[:, None]]), axis=1); Mg = np.hstack([Yg[:, :1] - 1, np.diff(Yg, axis=1), g(37) - Yg[:, 6:7]])
Jg = (Xg < Cg[:, None]).sum(1); INXg = (Xg == Cg[:, None]).any(1); Fg = np.where(INXg, 1, (Yg <= g(7)).sum(1)); F = np.where(INX, 1, (Y <= 7).sum(1))
DELg = (np.abs(np.diff(Xg, axis=0)).sum(1) + np.abs(np.diff(Cg))) - np.abs(np.diff(Yg, axis=0)).sum(1)
def wtv(vals, groups): return sum((groups == q).mean() * tv(vals[groups == q], vals) for q in np.unique(groups))
pairs = lambda jj: jj[:-1] * 7 + jj[1:]
Fg_ = Fg
def all_quantities(M_, Y_, X_, C_, J_, F_, INX_):     # every v2 quantity that does not need P_128, same formulas as time_layer_v2.py
    v = np.diff(M_, axis=0); l1 = np.abs(v).sum(1); l2 = (v * v).sum(1); li = np.abs(v).max(1); q = {}
    q["3A barycentres of E_phi"] = float(sum((phi == g_).mean() * ((M_[phi == g_].mean(0) - M_.mean(0)) ** 2).sum() for g_ in np.unique(phi)))
    tr = ((M_ - M_.mean(0)) ** 2).sum(1).mean()
    q["3A inertia of E_phi"] = float(sum((phi == g_).mean() * abs(((M_[phi == g_] - M_[phi == g_].mean(0)) ** 2).sum(1).mean() - tr) for g_ in np.unique(phi)))
    q["3A inner-boundary switches along n"] = float((np.diff(INX_.astype(int)) != 0).sum())
    HG = [[3], [4], [7, 9, 11, 21, 33, 39]]; hgl = ["h=3", "h=4", "h=7/9/11/21/33/39"]
    for nm, arr in (("||v||_1", l1), ("||v||_2", l2), ("||v||_inf", li)):
        q["3B %s vs h_n+1 (wTV)" % nm] = wtv(arr, h)
        for (g1, a1), (g2, a2) in (((HG[0], hgl[0]), (HG[1], hgl[1])), ((HG[0], hgl[0]), (HG[2], hgl[2])), ((HG[1], hgl[1]), (HG[2], hgl[2]))):
            q["3B %s %s vs %s (TV)" % (nm, a1, a2)] = tv(arr[np.isin(h, g1)], arr[np.isin(h, g2)])
    for k_ in range(1, 11):
        d = (v[:-k_] * v[k_:]).sum(1)
        q["3B lag %d mean v_n.v_n+k" % k_] = float(d.mean()); q["3B lag %d mean cos" % k_] = float((d / np.sqrt(l2[:-k_] * l2[k_:])).mean()); q["3B lag %d mean ||v_n-v_n+k||_1" % k_] = float(np.abs(v[:-k_] - v[k_:]).sum(1).mean())
    IA = np.concatenate([np.arange(N - k_) for k_ in range(1, 31)]); JA = np.concatenate([np.arange(k_, N) for k_ in range(1, 31)]); KA = np.concatenate([np.full(N - k_, k_) for k_ in range(1, 31)])
    DT = t[JA] - t[IA]; dv, dc = np.unique(DT, return_counts=True); KEEP = np.isin(DT, dv[dc >= 30]); da = np.abs(M_[JA] - M_[IA]).sum(1)
    def wvar(vals, groups): vals = np.asarray(vals, float); mu = vals.mean(); return sum((groups == g_).mean() * (vals[groups == g_].mean() - mu) ** 2 for g_ in np.unique(groups))
    q["3B D1(dt) stability"] = wvar(da[KEEP], DT[KEEP]); q["3B D1(dn) stability"] = wvar(da, KA)
    q["3C transitions (j_n,j_n+1) vs h_n+1"] = wtv(J_[:-1] * 7 + J_[1:], h); q["3C j_n vs phi_n"] = wtv(J_, phi)
    den = np.abs(np.diff(X_, axis=0)).sum(1) + np.abs(np.diff(C_)); num = np.abs(np.diff(Y_, axis=0)).sum(1)
    q["3C Delta vs h_n+1"] = wtv(den - num, h); q["3C Delta vs (j_n,j_n+1)"] = wtv(den - num, J_[:-1] * 7 + J_[1:]); q["3C mean rho vs h_n+1"] = wvar(num / den, h)
    q["3C f_n+1 vs f_n"] = wtv(F_[1:], F_[:-1]); q["3C f_n vs phi_n"] = wtv(F_, phi)
    q["3C f_n+1 after f_n=1: C in x vs C not in x"] = tv(F_[1:][(F_[:-1] == 1) & INX_[:-1]], F_[1:][(F_[:-1] == 1) & ~INX_[:-1]])
    return q
Q0 = all_quantities(M, Y, X, C, J, F, INX); Q1 = all_quantities(Mg, Yg, Xg, Cg, Jg, Fg_, INXg)
needs_P128 = ["3A dim of minimal face vs phi_n", "3A dim of minimal face vs h_n+1", "3A facet incidence vs phi_n", "3A facet incidence vs h_n+1", "3A interior/boundary switches along n", "3B mean skeleton distance", "3B skeleton distance vs h_n+1"]
inv = sorted(k_ for k_ in Q0 if abs(Q0[k_] - Q1[k_]) < 1e-9 * max(1.0, abs(Q0[k_])))
chg = sorted(k_ for k_ in Q0 if k_ not in inv)
print("        computable without P_128: %d quantities ; invariant under the relabelling: %d ; changed: %d ; defined through P_128 (not computable after relabelling): %d"
      % (len(Q0), len(inv), len(chg), len(needs_P128)))
for k_ in sorted(Q0): print("        %-46s original %-14.8g relabelled %-14.8g %s" % (k_, Q0[k_], Q1[k_], "INVARIANT" if k_ in inv else "changed"))
claim("12.0", "the v2 quantities computed here reproduce report.txt (checked: j vs phi, Delta vs h, ||v||_1 vs h)", (0.0371265, 0.0404244, 0.0586587),
      (round(Q0["3C j_n vs phi_n"], 7), round(Q0["3C Delta vs h_n+1"], 7), round(Q0["3B ||v||_1 vs h_n+1 (wTV)"], 7)))
rep_vals = {}
for line in rep.splitlines():
    mm = re.match(r"^\[4\] (3[ABC] .+?)\s{2,}(-?[0-9.e+-]+)\s+\[", line)
    if mm: rep_vals[mm.group(1).strip()] = float(mm.group(2))
match_n, miss = 0, []
for k_, val in Q0.items():
    cands = [r for r in rep_vals if r == k_ or r.startswith(k_ + " ") or r.startswith(k_ + "(")]
    if len(cands) == 1 and abs(float("%.6g" % val) - rep_vals[cands[0]]) <= 1e-9 * max(1, abs(val)) * 10: match_n += 1
    else: miss.append((k_, val, [rep_vals[c] for c in cands]))
claim("12.4", "all 55 quantities recomputed here equal the observed values printed in time_layer_v2/report.txt (6 significant digits)", 55, match_n)
if miss: print("        not matched:", miss)
claim("12.1", "exactly 6 of the 62 quantities are order-invariant: j vs phi, (j,j') vs h, f_n+1 vs f_n, f vs phi, f=1 split, inner-boundary switches",
      sorted(["3C j_n vs phi_n", "3C transitions (j_n,j_n+1) vs h_n+1", "3C f_n+1 vs f_n", "3C f_n vs phi_n", "3C f_n+1 after f_n=1: C in x vs C not in x", "3A inner-boundary switches along n"]), inv)
claim("12.2", "'Delta vs h' changes under the relabelling (requires the interval level) ; 'j vs phi' does not", (False, True), ("3C Delta vs h_n+1" in inv, "3C j_n vs phi_n" in inv))
claim("12.3", "62 = 55 computable without P_128 + 7 defined through P_128 ; of the 55, 49 change under the relabelling", (62, 55, 7, 49), (len(Q0) + len(needs_P128), len(Q0), len(needs_P128), len(chg)))

print("\nNON-COMPUTATIONAL CLAIMS (statements about the conversation; no computational proof exists): "
      "section 10 'asked late and proceeded without an answer' ; section 13/14 'what should have been done' are recommendations, not results.")
print("SUMMARY: %d claims checked ; %d MATCH ; %d MISMATCH" % (len(RESULTS), sum(RESULTS), len(RESULTS) - sum(RESULTS)))
