#!/usr/bin/env python3
"""Sections 07, 08, 10, 13 on S11 (and W328 for 10). Exact arithmetic; 50-digit layer only for sqrt/spectral/singular values.
Usage: python3 -I c2_sample.py <xlsx> <out.json>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xcommon import *
from collections import Counter

xlsx, out = sys.argv[1:3]
st = Store(out); P = st.put
rows, chron, s11, w328 = load(xlsx)
n = len(s11)
X = [r["x"] for r in s11]; A = [r["abc"] for r in s11]
rk = [colex(x) for x in X]; z = [K * r + a - 1 for r, a in zip(rk, A)]
G = G_np(np.array(X)).tolist(); S = S_np(np.array(X)).tolist()

# ---------------- 07 transfer ----------------
idx = list(range(n))
parts = [("halvesA_first874", idx[:874]), ("halvesA_last875", idx[874:]), ("halvesB_first875", idx[:875]), ("halvesB_last874", idx[875:]),
         ("parity0_even", [i for i in idx if i % 2 == 0]), ("parity0_odd", [i for i in idx if i % 2 == 1]),
         ("thirds_1", idx[:583]), ("thirds_2", idx[583:1166]), ("thirds_3", idx[1166:])]
for nm, p in parts:
    zz = [z[i] for i in p]
    P(f"tr_{nm}_n", len(p), "EMP")
    P(f"tr_{nm}_sumG_set", sorted({sum(G[i]) for i in p}), "EMP"); P(f"tr_{nm}_sumS_set", sorted({sum(S[i]) for i in p}), "EMP")
    m = mean(zz); v0 = var(zz, 0); v1 = var(zz, 1)
    P(f"tr_{nm}_mean_z", fstr(m), "EMP"); P(f"tr_{nm}_mean_z50", d50(m), "EMP")
    P(f"tr_{nm}_var0_z", fstr(v0), "EMP"); P(f"tr_{nm}_std0_z50", d50(dsqrt(v0)), "EMP")
    P(f"tr_{nm}_var1_z", fstr(v1), "EMP"); P(f"tr_{nm}_std1_z50", d50(dsqrt(v1)), "EMP")
    ms = mean([sum(X[i]) for i in p]); mr = mean([rk[i] for i in p])
    P(f"tr_{nm}_mean_rowsum", fstr(ms), "EMP"); P(f"tr_{nm}_mean_rowsum50", d50(ms), "EMP")
    P(f"tr_{nm}_mean_rank", fstr(mr), "EMP"); P(f"tr_{nm}_mean_rank50", d50(mr), "EMP")
P("parity1_even_equals_parity0_odd", "1-based even index i+1 even <=> 0-based i odd (identity of index sets)", "DEF")

# ---------------- 08 marginals ----------------
names = ["Q", "W", "E", "R", "T", "y"]
for k, c in enumerate(names):
    col = [x[k] for x in X]; m = mean(col); v0 = var(col, 0); v1 = var(col, 1)
    P(f"mg_{c}_mean", fstr(m), "EMP"); P(f"mg_{c}_mean50", d50(m), "EMP")
    P(f"mg_{c}_var0", fstr(v0), "EMP"); P(f"mg_{c}_std0_50", d50(dsqrt(v0)), "EMP")
    P(f"mg_{c}_var1", fstr(v1), "EMP"); P(f"mg_{c}_std1_50", d50(dsqrt(v1)), "EMP")
    P(f"mg_{c}_min", min(col), "EMP"); P(f"mg_{c}_max", max(col), "EMP")
    P(f"mg_{c}_unobserved_in_range", sorted(set(range(min(col), max(col) + 1)) - set(col)), "EMP")
for j in range(7):
    g = [r[j] for r in G]; m = mean(g)
    P(f"gap_g{j+1}_mean", fstr(m), "EMP"); P(f"gap_g{j+1}_mean50", d50(m), "EMP"); P(f"gap_g{j+1}_min", min(g), "EMP"); P(f"gap_g{j+1}_max", max(g), "EMP")
c2 = Counter(tuple(x[:2]) for x in X); c3 = Counter(tuple(x[:3]) for x in X)
P("pairs_QW_distinct", len(c2), "EMP"); P("C37_2", comb(37, 2), "DEF"); P("pairs_QW_max_freq", max(c2.values()), "EMP")
P("pairs_QW_argmax", [list(k) for k, v in c2.items() if v == max(c2.values())], "EMP")
P("pairs_QW_pct50", d50(Fr(100 * len(c2), comb(37, 2))), "EMP")
P("triples_QWE_distinct", len(c3), "EMP"); P("C37_3", comb(37, 3), "DEF"); P("triples_QWE_max_freq", max(c3.values()), "EMP")
P("triples_QWE_argmax", [list(k) for k, v in c3.items() if v == max(c3.values())], "EMP")
P("triples_QWE_pct50", d50(Fr(100 * len(c3), comb(37, 3))), "EMP")
P("Abc_counts", {a: A.count(a) for a in range(1, 8)}, "EMP")

# ---------------- 10 transitions ----------------
getcontext().prec = 130
def pi_dec():
    def atan_inv(x):  # arctan(1/x)
        x2 = x * x; term = Decimal(1) / x; total = term; k = 1; sign = -1
        eps = Decimal(10) ** (-(getcontext().prec + 5))
        while abs(term) > eps:
            term = term / x2; total += sign * term / (2 * k + 1); sign = -sign; k += 1
        return total
    return 4 * (4 * atan_inv(Decimal(5)) - atan_inv(Decimal(239)))   # Machin
PI = pi_dec()
P("pi_check_first50", d50(PI), "PROOF", "Machin formula; cross-check: 3.14159265358979323846264338327950288419716939937510")
def cos_dec(th):
    th = th % (2 * PI); s = Decimal(1); term = Decimal(1); k = 0; eps = Decimal(10) ** (-(getcontext().prec + 5))
    while abs(term) > eps:
        k += 2; term = -term * th * th / (k * (k - 1)); s += term
    return s

def spectral(dz, lab):
    m = len(dz); tot = sum(dz)
    e_rm = [m * v - tot for v in dz]              # = m*(dz - mean): integers, same ratios
    cosv = [cos_dec(2 * PI * r / m) for r in range(m)]
    chk = abs(sum(cosv))
    P(f"{lab}_cos_table_sum_abs_lt_1e-100", bool(chk < Decimal(10) ** -100), "PROOF")
    kmax = m // 2
    def powers(e):
        Al = [sum(e[h] * e[h + l] for h in range(m - l)) for l in range(m)]
        # P_k = A0 + 2 sum_l A_l cos(2 pi k l / m)
        Pk = []
        for k in range(kmax + 1):
            s = Decimal(Al[0])
            for l in range(1, m): s += 2 * Al[l] * cosv[(k * l) % m]
            Pk.append(s)
        return Pk
    Pr = powers(e_rm); Pw = powers([int(v) for v in dz])
    f = [Fr(k, m) for k in range(kmax + 1)]
    den1 = sum(Pr[k] for k in range(1, kmax + 1))
    s1 = sum(Pr[k] for k in range(1, kmax + 1) if f[k] > Fr(1, 4)) / den1
    s2 = sum(Pr[k] for k in range(1, kmax + 1) if f[k] >= Fr(1, 4)) / den1
    s3 = sum(Pw[k] for k in range(kmax + 1) if f[k] > Fr(1, 4)) / sum(Pw)
    P(f"{lab}_HF_i_DCexcl_gt025", d50(s1), "EMP"); P(f"{lab}_HF_ii_DCexcl_ge025", d50(s2), "EMP"); P(f"{lab}_HF_iii_raw_gt025", d50(s3), "EMP")
    P(f"{lab}_rfft_bins", kmax + 1, "DEF"); P(f"{lab}_bins_exactly_at_025", sum(1 for k in range(kmax + 1) if f[k] == Fr(1, 4)), "DEF")
    # float cross-check
    fl = np.abs(np.fft.rfft(np.array(dz, float) - np.mean(dz))) ** 2; fr = np.fft.rfftfreq(m)
    P(f"{lab}_HF_i_float_crosscheck_absdiff", float(abs(float(s1) - fl[(fr > 0) & (fr > 0.25)].sum() / fl[fr > 0].sum())), "PROOF")

def transitions(seq, lab):
    Xs = [r["x"] for r in seq]; zs = [K * colex(r["x"]) + r["abc"] - 1 for r in seq]
    dz = [b - a for a, b in zip(zs, zs[1:])]; d2 = [zs[t + 1] - 2 * zs[t] + zs[t - 1] for t in range(1, len(zs) - 1)]
    P(f"{lab}_n_rows", len(seq), "EMP"); P(f"{lab}_first", str(seq[0]["date"]), "EMP"); P(f"{lab}_last", str(seq[-1]["date"]), "EMP")
    P(f"{lab}_steps", len(dz), "EMP")
    m = mean(dz); P(f"{lab}_mean_dz", fstr(m), "EMP"); P(f"{lab}_mean_dz50", d50(m), "EMP")
    P(f"{lab}_mean_dz_equals_endpoints", m == Fr(zs[-1] - zs[0], len(zs) - 1), "PROOF", "telescoping sum")
    P(f"{lab}_z_first_last", [zs[0], zs[-1]], "EMP")
    v0 = var(dz, 0); v1 = var(dz, 1)
    P(f"{lab}_var0_dz", fstr(v0), "EMP"); P(f"{lab}_std0_dz50", d50(dsqrt(v0)), "EMP")
    P(f"{lab}_var1_dz", fstr(v1), "EMP"); P(f"{lab}_std1_dz50", d50(dsqrt(v1)), "EMP")
    P(f"{lab}_min_dz", min(dz), "EMP"); P(f"{lab}_max_dz", max(dz), "EMP")
    l1 = [sum(abs(b[k] - a[k]) for k in range(6)) for a, b in zip(Xs, Xs[1:])]; li = [max(abs(b[k] - a[k]) for k in range(6)) for a, b in zip(Xs, Xs[1:])]
    P(f"{lab}_L1_mean", fstr(mean(l1)), "EMP"); P(f"{lab}_L1_mean50", d50(mean(l1)), "EMP"); P(f"{lab}_L1_min", min(l1), "EMP"); P(f"{lab}_L1_max", max(l1), "EMP")
    P(f"{lab}_Linf_mean", fstr(mean(li)), "EMP"); P(f"{lab}_Linf_mean50", d50(mean(li)), "EMP"); P(f"{lab}_Linf_min", min(li), "EMP"); P(f"{lab}_Linf_max", max(li), "EMP")
    Gs = G_np(np.array(Xs)); P(f"{lab}_steps_with_1T_dG_ne0", int((np.diff(Gs, axis=0).sum(1) != 0).sum()), "EMP")
    zc = [Fr(v) for v in zs]
    for nm, a, b in [("corr_z_dz", zs[:-1], dz), ("corr_dz_dz1", dz[:-1], dz[1:]), ("corr_z_d2z", zs[1:-1], d2)]:
        c2_, sg = corr2_sign(a, b)
        P(f"{lab}_{nm}_sq", fstr(c2_), "EMP"); P(f"{lab}_{nm}_sign", sg, "EMP"); P(f"{lab}_{nm}50", corr_decimal(c2_, sg), "EMP")
    # exact identity: the three correlations are functions of the sample covariance matrix of consecutive z only
    def covm(cols):
        nn = len(cols[0]); s = [sum(c) for c in cols]
        return [[Fr(nn * sum(a * b for a, b in zip(ci, cj)) - s[i] * s[j], nn * nn) for j, cj in enumerate(cols)] for i, ci in enumerate(cols)]
    C2 = covm([zs[:-1], zs[1:]])                        # pairs (z_t, z_{t+1}), t=0..n-2
    num = C2[0][1] - C2[0][0]; den = C2[0][0] * (C2[1][1] - 2 * C2[0][1] + C2[0][0])
    P(f"{lab}_identity_corr_z_dz_from_2x2_cov_exact", Fr(num * num) / den == corr2_sign(zs[:-1], dz)[0], "PROOF")
    C3 = covm([zs[:-2], zs[1:-1], zs[2:]])              # triples (z_{t-1}, z_t, z_{t+1})
    a_, b_, c_ = 0, 1, 2
    cov_d1_d2 = C3[b_][c_] - C3[b_][b_] - C3[a_][c_] + C3[a_][b_]
    var_d1 = C3[b_][b_] + C3[a_][a_] - 2 * C3[a_][b_]; var_d2 = C3[c_][c_] + C3[b_][b_] - 2 * C3[b_][c_]
    P(f"{lab}_identity_corr_dz_dz1_from_3x3_cov_exact", Fr(cov_d1_d2 ** 2) / (var_d1 * var_d2) == corr2_sign(dz[:-1], dz[1:])[0], "PROOF")
    cov_z_d2 = C3[b_][c_] - 2 * C3[b_][b_] + C3[b_][a_]
    var_d2z = C3[c_][c_] + 4 * C3[b_][b_] + C3[a_][a_] - 4 * C3[c_][b_] + 2 * C3[c_][a_] - 4 * C3[b_][a_]
    P(f"{lab}_identity_corr_z_d2z_from_3x3_cov_exact", Fr(cov_z_d2 ** 2) / (C3[b_][b_] * var_d2z) == corr2_sign(zs[1:-1], d2)[0], "PROOF")
    # normalised consecutive correlations (content of those matrices)
    r01 = corr2_sign(zs[:-1], zs[1:]); P(f"{lab}_corr_z_t_z_t1_50", corr_decimal(*r01), "EMP")
    r02 = corr2_sign(zs[:-2], zs[2:]); P(f"{lab}_corr_z_t_z_t2_50", corr_decimal(*r02), "EMP")
    ev = [dz[i] for i in range(len(dz)) if i % 2 == 0]; od = [dz[i] for i in range(len(dz)) if i % 2 == 1]
    P(f"{lab}_mean_dz_even", fstr(mean(ev)), "EMP"); P(f"{lab}_mean_dz_even50", d50(mean(ev)), "EMP")
    P(f"{lab}_mean_dz_odd", fstr(mean(od)), "EMP"); P(f"{lab}_mean_dz_odd50", d50(mean(od)), "EMP")
    spectral(dz, lab)

transitions(s11, "S11")
transitions(w328, "W328c")
transitions(w328[::-1], "W328r")

# ---------------- 13 matrices ----------------
def frank(M):
    M = [[Fr(int(c)) for c in r] for r in M]; rk_ = 0; R_, C_ = len(M), len(M[0])
    for c in range(C_):
        p = next((i for i in range(rk_, R_) if M[i][c] != 0), None)
        if p is None: continue
        M[rk_], M[p] = M[p], M[rk_]
        piv = M[rk_][c]
        for i in range(R_):
            if i != rk_ and M[i][c] != 0:
                f = M[i][c] / piv; M[i] = [x - f * y for x, y in zip(M[i], M[rk_])]
        rk_ += 1
        if rk_ == R_: break
    return rk_
def bareiss(M):
    M = [list(map(int, r)) for r in M]; nn = len(M); sign = 1; prev = 1
    for k in range(nn - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, nn) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, nn):
            for j in range(k + 1, nn):
                num = M[i][j] * M[k][k] - M[i][k] * M[k][j]
                assert num % prev == 0
                M[i][j] = num // prev
        prev = M[k][k]
    return sign * M[nn - 1][nn - 1]
Xc = [x + [a] for x, a in zip(X, A)]
P("Xcoord_rank_exact", frank(Xc), "PROOF"); P("Xcoord_first7", Xc[:7], "EMP"); P("Xcoord_det_first7_exact", bareiss(Xc[:7]), "PROOF")
Minc = [[1 if v in x else 0 for v in range(1, 38)] for x in X]
Mabc = [[1 if a == j else 0 for j in range(1, 8)] for a in A]
P("Minc_rank_exact", frank(Minc), "PROOF"); P("Minc_row_sums_set", sorted({sum(r) for r in Minc}), "EMP")
P("Mabc_rank_exact", frank(Mabc), "PROOF"); P("Mabc_col_sums", [sum(r[j] for r in Mabc) for j in range(7)], "EMP")
Mf = [a + b for a, b in zip(Minc, Mabc)]
P("Mfull_rank_exact", frank(Mf), "PROOF")
vnull = [1] * 37 + [-6] * 7
P("Mfull_times_(1_37,-6*1_7)_all_zero", all(sum(r[j] * vnull[j] for j in range(44)) == 0 for r in Mf), "PROOF")
# Gram matrix and exact characteristic polynomial (Faddeev-LeVerrier, integer arithmetic)
Gm = [[sum(Minc[i][a] * Minc[i][b] for i in range(n)) for b in range(37)] for a in range(37)]
P("Gram_trace", sum(Gm[i][i] for i in range(37)), "PROOF")
def matmul(Aa, Bb): return [[sum(Aa[i][k] * Bb[k][j] for k in range(37)) for j in range(37)] for i in range(37)]
nn = 37; coeff = [0] * (nn + 1); coeff[nn] = 1
Mk = [[1 if i == j else 0 for j in range(nn)] for i in range(nn)]   # M_1 = I
AMk = matmul(Gm, Mk)
for k in range(1, nn + 1):
    if k > 1:
        Mk = [[AMk[i][j] + (coeff[nn - k + 1] if i == j else 0) for j in range(nn)] for i in range(nn)]
        AMk = matmul(Gm, Mk)
    tr = sum(AMk[i][i] for i in range(nn))
    assert tr % k == 0
    coeff[nn - k] = -tr // k
P("charpoly_degree", nn, "DEF"); P("charpoly_const_term_abs_eq_det_Gram", abs(coeff[0]), "PROOF")
def peval_sign(a, m):  # sign of p(a/2^m), integer arithmetic
    v = sum(coeff[i] * a ** i * 2 ** (m * (nn - i)) for i in range(nn + 1)); return (v > 0) - (v < 0)
approx = sorted(np.linalg.eigvalsh(np.array(Gm, float)).tolist())
gaps = min(b - a for a, b in zip(approx, approx[1:]))
P("eig_min_gap_float", gaps, "EMP")
M0 = 40; roots = []
delta = gaps / 4
ok_iso = True
for lam in approx:
    lo = int((lam - delta) * 2 ** M0); hi = int((lam + delta) * 2 ** M0) + 1
    slo, shi = peval_sign(lo, M0), peval_sign(hi, M0)
    if slo == 0 or shi == 0 or slo == shi: ok_iso = False; break
    m_ = M0
    while m_ < 240:
        lo *= 2; hi *= 2; m_ += 1
        mid = (lo + hi) // 2; sm_ = peval_sign(mid, m_)
        if sm_ == 0: lo = hi = mid; break
        if sm_ == slo: lo = mid
        else: hi = mid
    roots.append((Fr(lo, 2 ** m_), Fr(hi, 2 ** m_)))
P("eigen_isolation_37_disjoint_sign_change_intervals", ok_iso and len(roots) == 37, "PROOF", "37 sign changes of a degree-37 polynomial: all roots isolated (IVT)")
sv = []
for lo, hi in roots[::-1]:
    sv.append(d50(dsqrt(lo)))
P("Minc_singular_values_50_desc", sv, "PROOF", "sqrt of certified eigenvalues of Gram matrix; bisection interval width < 2^-190")
P("Minc_sv_interval_consistent_50digits", all(d50(dsqrt(lo)) == d50(dsqrt(hi)) for lo, hi in roots), "PROOF")
P("Minc_sum_eig_bounds_contain_trace", sum(lo for lo, hi in roots) <= sum(Gm[i][i] for i in range(37)) <= sum(hi for lo, hi in roots), "PROOF")
st.save()
