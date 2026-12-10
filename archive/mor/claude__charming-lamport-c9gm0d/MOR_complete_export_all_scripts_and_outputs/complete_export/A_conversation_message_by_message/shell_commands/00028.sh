# 
# timestamp: 2026-11-13T18:24:59.360Z
cat > /home/user/Mor/investigation3/i3_order.py <<'EOF'
#!/usr/bin/env python3
"""Step 3 (U2): does the time order carry information? Permutation tests (record order shuffled, each record kept whole).
Pre-registered: 14 tests, B permutations, fixed seed, two-sided p-values, Holm correction at alpha.
Usage: python3 -I i3_order.py <out_dir> [B]"""
import sys, os, json, time
from fractions import Fraction as Fr
from math import isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
od = sys.argv[1]; B = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
SEED = 20261113; ALPHA = Fr(5, 100)
s = json.load(open(os.path.join(od, "s11.json"))); X = s["x"]; A = s["Abc"]; n = len(X); L = n - 1
Mi = matrices(X, A); Mf = {k: v.astype(np.float64) for k, v in Mi.items()}
out = {}
def put(k, v): out[k] = v; sv = str(v); print(f"{k} = {sv if len(sv) < 400 else sv[:400] + ' ...'}", flush=True)
put("O0_prereg", dict(permutations=B, seed=SEED, alpha=fstr(ALPHA), correction="Holm", sidedness="two-sided",
                      null="record order uniformly permuted; each record (x, Abc) kept whole", lag=1))
XM = ["d_J", "d_L1x", "d_L1S"]; AM = "d_eq_Abc"
A_TESTS = [("A1", "d_J"), ("A2", "d_L1x"), ("A3", "d_L1S"), ("A4", AM)]
B_TESTS = [("B1", "d_J", "d_J"), ("B2", "d_L1x", "d_L1x"), ("B3", "d_L1S", "d_L1S"), ("B4", AM, AM),
           ("B5", "d_J", AM), ("B6", "d_L1x", AM), ("B7", "d_L1S", AM),
           ("B8", AM, "d_J"), ("B9", AM, "d_L1x"), ("B10", AM, "d_L1S")]
iu = np.triu_indices(n, 1); NP = len(iu[0])
# exact null mean for A tests: under a uniform random order every adjacent pair is a uniform unordered pair of distinct records
mu0 = {m: Fr(int(Mi[m][iu].sum()), NP) for _, m in A_TESTS}
def a_stat(p, m): return Mi[m][p[:-1], p[1:]].sum()                       # integer sum over the L consecutive pairs
def corr_from_sums(m_, sa, sb, saa, sbb, sab):
    cov = m_ * sab - sa * sb; va = m_ * saa - sa * sa; vb = m_ * sbb - sb * sb
    return cov / (va * vb) ** 0.5
def b_sums(Ain, Bout):
    return Ain.sum(), Bout.sum(), (Ain * Ain).sum(), (Bout * Bout).sum(), (Ain * Bout).sum()
MPAIRS = L * (L - 1)                                                        # ordered pairs s != t among 0..n-2 (diagonals are 0)
def b_stats(p):
    a_idx, b_idx = p[:-1], p[1:]
    sub_in = {k: Mf[k][a_idx][:, a_idx] for k in Mf}; sub_out = {k: Mf[k][b_idx][:, b_idx] for k in Mf}
    return {t: corr_from_sums(MPAIRS, *b_sums(sub_in[i], sub_out[o])) for t, i, o in B_TESTS}
# ---------- observed values (exact) ----------
ident = np.arange(n)
obsA = {t: Fr(int(a_stat(ident, m)), L) for t, m in A_TESTS}
obsB_exact = {}
for t, i, o in B_TESTS:
    Ain = Mi[i][:L, :L]; Bout = Mi[o][1:, 1:]
    sa, sb = int(Ain.sum()), int(Bout.sum()); saa, sbb = int((Ain * Ain).sum()), int((Bout * Bout).sum()); sab = int((Ain * Bout).sum())
    cov = MPAIRS * sab - sa * sb; va = MPAIRS * saa - sa * sa; vb = MPAIRS * sbb - sb * sb
    c2 = Fr(cov * cov, va * vb); sg = 1 if cov > 0 else (-1 if cov < 0 else 0); sc = 10 ** 12
    obsB_exact[t] = dict(cov_sign=sg, c2=c2, value_6dp=dec(Fr(sg * isqrt(c2.numerator * sc * sc // c2.denominator), sc)))
obsB = b_stats(ident)
put("O1_observed_A_consecutive_means", {t: dict(metric=m, observed_exact=fstr(obsA[t]), observed_6dp=dec(obsA[t]),
     null_mean_exact=fstr(mu0[m]), null_mean_6dp=dec(mu0[m])) for t, m in A_TESTS})
put("O1_observed_B_mantel_correlations", {t: dict(input_metric=i, output_metric=o, observed_6dp=obsB_exact[t]["value_6dp"]) for t, i, o in B_TESTS})
# float path must agree with exact path to 1e-9
put("O1_float_vs_exact_B_max_abs_diff_below_1e-9", all(abs(obsB[t] - float(obsB_exact[t]["cov_sign"]) * float(obsB_exact[t]["c2"]) ** 0.5) < 1e-9 for t, _, _ in B_TESTS))
# ---------- permutations ----------
rng = np.random.default_rng(SEED); permA = {t: [] for t, _ in A_TESTS}; permB = {t: [] for t, _, _ in B_TESTS}; t0 = time.time()
for b in range(B):
    p = rng.permutation(n)
    for t, m in A_TESTS: permA[t].append(int(a_stat(p, m)))
    for t, v in b_stats(p).items(): permB[t].append(v)
    if (b + 1) % 200 == 0: print(f"  permutations done: {b + 1} ({time.time() - t0:.0f}s)", flush=True)
res = {}
for t, m in A_TESTS:
    v = np.array(permA[t], dtype=np.int64); obs_sum = obsA[t] * L; c = mu0[m] * L     # compare integer sums exactly: |S_b - L mu0| >= |S_obs - L mu0|
    ext = sum(1 for x in v.tolist() if abs(Fr(x) - c) >= abs(obs_sum - c))
    pm = Fr(int(v.sum()), B * L)
    res[t] = dict(kind="A", metric=m, observed_6dp=dec(obsA[t]), null_mean_6dp=dec(mu0[m]), perm_mean_6dp=dec(pm),
                  perm_sd_6dp=dec(Fr(float(np.std(v / L, ddof=1))).limit_denominator(10 ** 9)), extreme_count=ext, p_exact=fstr(Fr(ext + 1, B + 1)), p_6dp=dec(Fr(ext + 1, B + 1)))
for t, i, o in B_TESTS:
    v = np.array(permB[t]); mu = v.mean(); ob = obsB[t]
    ext = int((np.abs(v - mu) >= abs(ob - mu) - 1e-12).sum())
    res[t] = dict(kind="B", input_metric=i, output_metric=o, observed_6dp=obsB_exact[t]["value_6dp"],
                  perm_mean_6dp=dec(Fr(float(mu)).limit_denominator(10 ** 12)), perm_sd_6dp=dec(Fr(float(v.std(ddof=1))).limit_denominator(10 ** 12)),
                  extreme_count=ext, p_exact=fstr(Fr(ext + 1, B + 1)), p_6dp=dec(Fr(ext + 1, B + 1)))
# ---------- Holm ----------
order = sorted(res, key=lambda t: (Fr(res[t]["p_exact"]), t)); m_ = len(order); stop = False
for k, t in enumerate(order):
    thr = ALPHA / (m_ - k); res[t]["holm_rank"] = k + 1; res[t]["holm_threshold_exact"] = fstr(thr)
    if not stop and Fr(res[t]["p_exact"]) <= thr: res[t]["holm_reject"] = True
    else: stop = True; res[t]["holm_reject"] = False
put("O2_results", res)
put("O2_tests_total", m_); put("O2_min_attainable_p_exact", fstr(Fr(1, B + 1)))
put("O2_rejected_after_holm", [t for t in order if res[t]["holm_reject"]])
put("O2_unadjusted_p_le_alpha", [t for t in order if Fr(res[t]["p_exact"]) <= ALPHA])
save(os.path.join(od, "order.json"), out)
EOF
cd /home/user/Mor && timeout 600 python3 -I investigation3/i3_order.py investigation3/results 20 2>&1 | tail -8
