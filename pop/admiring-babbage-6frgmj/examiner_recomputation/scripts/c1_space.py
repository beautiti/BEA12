#!/usr/bin/env python3
"""Sections 01-06: space, filters, counts over D, gap operator, coordinate-value counts, bounds.
Usage: python3 -I c1_space.py <xlsx> <segments.csv> <out.json>"""
import sys, os, csv, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xcommon import *

xlsx, segcsv, out = sys.argv[1:4]
st = Store(out); P = st.put
rows, chron, s11, w328 = load(xlsx)
n11 = len(s11)

# ---------------- 01 space / rows ----------------
P("rows_total", len(rows), "EMP", "count of data rows")
P("n_S11", n11, "EMP", "model-free S11 (stage 0)")
P("S11_first_date", str(s11[0]["date"]), "EMP"); P("S11_last_date", str(s11[-1]["date"]), "EMP")
P("n_W328", len(w328), "EMP", "rows with id in 3649..3976")
P("W328_first_date", str(w328[0]["date"]), "EMP"); P("W328_last_date", str(w328[-1]["date"]), "EMP")
s11_after_w = [r for r in s11 if r["date"] > w328[-1]["date"]]
P("S11_rows_after_W328", len(s11_after_w), "EMP"); P("S11_ids_after_W328", [r["id"] for r in s11_after_w], "EMP")
D = enum_delta()
P("Delta_size", len(D), "ENUM"); P("C37_6", CN, "DEF")
P("K_size", K, "DEF"); P("D_size_enum", int(len(D)) * K, "ENUM", "|Delta| x |{1..7}| (Cartesian product count)")
P("D_size_formula", ND, "DEF")
# per-segment table from segments.csv (CONDITIONAL: boundaries produced by uniform-cost segmentation)
segs = list(csv.DictReader(open(segcsv)))
tab = []
for s in segs:
    a = datetime.date.fromisoformat(s["start_date"]); b = datetime.date.fromisoformat(s["end_date"])
    rr = [r for r in rows if a <= r["date"] <= b]
    tab.append(dict(seg=s["segment"], start=s["start_date"], end=s["end_date"], rows=len(rr),
                    NA_file=int(s["N_A"]), K_file=int(s["K"]),
                    max_six=max(max(r["x"]) for r in rr), max_abc=max(r["abc"] for r in rr)))
P("segments_conditional_table", tab, "EMP", "conditional on segments.csv (uniform-model output)")
P("segments_rows_sum", sum(t["rows"] for t in tab), "EMP")
nonstrict = [dict(id=r["id"], date=str(r["date"]), x=r["x"], abc=r["abc"]) for r in rows if not all(r["x"][k] < r["x"][k + 1] for k in range(5))]
P("file_rows_not_strictly_increasing", nonstrict, "EMP"); P("file_rows_strictly_increasing", len(rows) - len(nonstrict), "EMP")

# ---------------- 02/05 filters on S11 ----------------
X = np.array([r["x"] for r in s11], dtype=np.int64); A = np.array([r["abc"] for r in s11], dtype=np.int64)
Q, W, E, R, T, Y = X.T
G = G_np(X); S = S_np(X)
inD = in_delta_np(X)
phi = inD & (A >= 1) & (A <= 7) & (G.sum(1) == 36) & (S.sum(1) == 31)
keys = [tuple(x) + (a,) for x, a in zip(X.tolist(), A.tolist())]
e1 = np.array([keys.index(k) == i for i, k in enumerate(keys)])
e2 = (A != R) & (A != T) & (A != Y)
pb = (1 + (X < A[:, None]).sum(1)) <= 4
pa = (1 + (X <= A[:, None]).sum(1)) <= 4
e3r = R >= A
e4 = Q <= 23; e5 = Y >= 11; e6 = ((T - Q) > 4) & ((Y - W) > 4); sm = X.sum(1); e7 = (sm >= 41) & (sm <= 182)
for nm, v in [("Phi_Axiomatic", phi), ("E1", e1), ("E2", e2), ("E3_pos_tie_before", pb), ("E3_pos_tie_after", pa),
              ("E3_R_ge_Abc", e3r), ("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7)]:
    P(f"S11_pass_{nm}", int(v.sum()), "EMP"); P(f"S11_fail_{nm}", int((~v).sum()), "EMP")
P("S11_duplicate_(x,Abc)_keys", n11 - len(set(keys)), "EMP")
tot = phi & e1 & e2 & e3r & e4 & e5 & e6 & e7
P("S11_pass_Phi_Total", int(tot.sum()), "EMP"); P("S11_fail_Phi_Total", int((~tot).sum()), "EMP")
P("S11_pass_Phi_Total_with_E3_tie_after", int((phi & e1 & e2 & pa & e4 & e5 & e6 & e7).sum()), "EMP")
fails = []
for i in range(n11):
    f = [nm for nm, v in [("E2", e2), ("E3pos-after", pa), ("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7), ("Phi", phi), ("E1", e1), ("E3", e3r)] if not v[i]]
    if f: fails.append(dict(idx=i, date=str(s11[i]["date"]), id=s11[i]["id"], x=X[i].tolist(), Abc=int(A[i]), sum=int(sm[i]), failed=f))
P("S11_failing_rows", fails, "EMP")
P("S11_rows_Q_le_24", int((Q <= 24).sum()), "EMP")
P("S11_rows_G_ge_gmin", int((G >= np.array([0, 1, 1, 1, 1, 1, 0])).all(1).sum()), "EMP", "informative inequality form of Delta membership")

# ---------------- 03 counts over D ----------------
Qd, Wd, Ed, Rd, Td, Yd = [D[:, k] for k in range(6)]
smd = D.sum(1)
f4 = Qd <= 23; f5 = Yd >= 11; f6 = ((Td - Qd) > 4) & ((Yd - Wd) > 4); f7 = (smd >= 41) & (smd <= 182)
# E6 equivalence: longest run of consecutive integers <= 4
run = np.ones(len(D), dtype=np.int64); cur = np.ones(len(D), dtype=np.int64)
for k in range(5):
    cur = np.where(D[:, k + 1] - D[:, k] == 1, cur + 1, 1); run = np.maximum(run, cur)
P("E6_vs_longest_run_le4_disagreements_over_Delta", int((f6 != (run <= 4)).sum()), "ENUM")
for nm, v in [("E4", f4), ("E5", f5), ("E6", f6), ("E7", f7)]:
    p = int(v.sum()); P(f"Delta_pass_{nm}", p, "ENUM"); P(f"Delta_rej_{nm}", len(D) - p, "ENUM")
    P(f"D_pass_{nm}", p * K, "ENUM"); P(f"D_rej_{nm}", (len(D) - p) * K, "ENUM")
    P(f"D_pass_pct_{nm}", fstr(Fr(100 * p * K, ND)), "ENUM"); P(f"D_pass_pct50_{nm}", d50(Fr(100 * p * K, ND)), "ENUM")
c2 = cpb = cpa = cr = 0; dis_b = dis_a = 0; deff = 0; deff_pa = 0; x4567 = f4 & f5 & f6 & f7
for a in range(1, K + 1):
    g2 = (Rd != a) & (Td != a) & (Yd != a); b_ = (1 + (D < a).sum(1)) <= 4; a_ = (1 + (D <= a).sum(1)) <= 4; r_ = Rd >= a
    c2 += int(g2.sum()); cpb += int(b_.sum()); cpa += int(a_.sum()); cr += int(r_.sum())
    dis_b += int((b_ != r_).sum()); dis_a += int((a_ != r_).sum())
    deff += int((g2 & r_ & x4567).sum()); deff_pa += int((g2 & a_ & x4567).sum())
for nm, p in [("E2", c2), ("E3_R_ge_Abc", cr), ("E3_pos_tie_before", cpb), ("E3_pos_tie_after", cpa)]:
    P(f"D_pass_{nm}", p, "ENUM"); P(f"D_rej_{nm}", ND - p, "ENUM")
    P(f"D_pass_pct_{nm}", fstr(Fr(100 * p, ND)), "ENUM"); P(f"D_pass_pct50_{nm}", d50(Fr(100 * p, ND)), "ENUM")
P("D_E3_tie_before_vs_R_ge_Abc_disagreements", dis_b, "ENUM"); P("D_E3_tie_after_vs_R_ge_Abc_disagreements", dis_a, "ENUM")
de = int(x4567.sum())
P("Delta_eff", de, "ENUM"); P("Delta_eff_rej", len(D) - de, "ENUM"); P("Delta_eff_pct50", d50(Fr(100 * de, len(D))), "ENUM")
P("D_eff", deff, "ENUM"); P("D_eff_rej", ND - deff, "ENUM"); P("D_eff_pct50", d50(Fr(100 * deff, ND)), "ENUM")
P("D_eff_with_E3_tie_after", deff_pa, "ENUM")
P("ratio_nS11_over_D", fstr(Fr(n11, ND)), "EMP"); P("ratio_nS11_over_D_50", d50(Fr(n11, ND)), "EMP")
P("ratio_nS11_over_Deff", fstr(Fr(n11, deff)), "EMP"); P("ratio_nS11_over_Deff_50", d50(Fr(n11, deff)), "EMP")
# independent count of rowsum distribution by DP over subsets (no enumeration), to cross-check E7
dp = [[0] * 300 for _ in range(7)]; dp[0][0] = 1
for v in range(1, N + 1):
    for j in range(6, 0, -1):
        for s_ in range(299, v - 1, -1): dp[j][s_] += dp[j - 1][s_ - v]
e7_dp = sum(dp[6][s_] for s_ in range(41, 183))
P("Delta_pass_E7_by_subset_sum_DP", e7_dp, "PROOF", "independent dynamic programme over 6-subsets by sum")
P("rowsum_lt41_count", sum(dp[6][s_] for s_ in range(0, 41)), "PROOF"); P("rowsum_gt182_count", sum(dp[6][s_] for s_ in range(183, 300)), "PROOF")

# ---------------- 04 gap operator ----------------
def frank(M):
    M = [[Fr(int(c)) for c in r] for r in M]; rk = 0; rows_, cols = len(M), len(M[0])
    for c in range(cols):
        p = next((i for i in range(rk, rows_) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rows_):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
P("rank_A_gap", frank(A_GAP.tolist()), "PROOF", "exact Gaussian elimination over Q")
P("ones7_A_gap", (np.ones(7, dtype=np.int64) @ A_GAP).tolist(), "PROOF")
Gd = G_np(D); Sd = S_np(D)
P("Delta_sumG_ne36", int((Gd.sum(1) != 36).sum()), "ENUM"); P("Delta_sumS_ne31", int((Sd.sum(1) != 31).sum()), "ENUM")
outside = np.array([[2, 17, 17, 21, 26, 31], [30, 3, 50, -4, 9, 9]])
P("sumG_for_points_outside_Delta", G_np(outside).sum(1).tolist(), "PROOF", "identity holds for every x in Z^6")
P("Delta_iff_G_ge_gmin_disagreements_on_Delta", int((~(Gd >= np.array([0, 1, 1, 1, 1, 1, 0])).all(1)).sum()), "ENUM")
P("S11_sumG36", int((G.sum(1) == 36).sum()), "EMP"); P("S11_sumS31", int((S.sum(1) == 31).sum()), "EMP")
P("S11_span_identity", int(((G[:, 1:6].sum(1)) == (Y - Q)).sum()), "EMP")

# ---------------- 05 coordinate-value count matrix ----------------
Fm = [[comb(v - 1, k) * comb(37 - v, 5 - k) for v in range(1, 38)] for k in range(6)]
Em = [np.bincount(D[:, k], minlength=38)[1:38].tolist() for k in range(6)]
P("Esupp_formula", Fm, "PROOF"); P("Esupp_diff_cells", sum(1 for k in range(6) for v in range(37) if Fm[k][v] != Em[k][v]), "ENUM")
P("Esupp_row_sums", [sum(r) for r in Fm], "ENUM"); P("Esupp_col_sums_set", sorted({sum(Fm[k][v] for k in range(6)) for v in range(37)}), "ENUM")
P("C36_5", comb(36, 5), "DEF")

# ---------------- 06 bounds ----------------
P("S11_coord_min", X.min(0).tolist(), "EMP"); P("S11_coord_max", X.max(0).tolist(), "EMP")
P("S11_rowsum_min", int(sm.min()), "EMP"); P("S11_rowsum_max", int(sm.max()), "EMP")
m = mean(sm); v0 = var(sm, 0); v1 = var(sm, 1)
P("S11_rowsum_mean", fstr(m), "EMP"); P("S11_rowsum_mean50", d50(m), "EMP")
P("S11_rowsum_var0", fstr(v0), "EMP"); P("S11_rowsum_var1", fstr(v1), "EMP")
P("S11_rowsum_std0_50", d50(dsqrt(v0)), "EMP"); P("S11_rowsum_std1_50", d50(dsqrt(v1)), "EMP")
q23 = int((Qd > 23).sum()); y11 = int((Yd < 11).sum())
P("Delta_Q_gt23", q23, "ENUM"); P("C14_6", comb(14, 6), "DEF"); P("C13_6", comb(13, 6), "DEF")
P("Delta_y_lt11", y11, "ENUM"); P("C10_6", comb(10, 6), "DEF")
P("D_Q_gt23", 7 * q23, "ENUM"); P("D_y_lt11", 7 * y11, "ENUM")
st.save()
