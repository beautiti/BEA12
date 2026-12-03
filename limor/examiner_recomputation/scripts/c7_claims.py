#!/usr/bin/env python3
"""F12: claim-by-claim verdicts for SUBMITTED_FINDINGS.txt.
Numeric verdicts are COMPUTED: the claimed token is compared with the exact recomputed value rounded
(half-up) to the number of decimals the claim shows. Alternative conventions (ddof, row order, variant)
are tried after the primary one and reported by name.
Usage: python3 -I c7_claims.py <sources.json> <SUBMITTED_FINDINGS.txt> <out.json>"""
import sys, json
from fractions import Fraction as Fr
from decimal import Decimal, getcontext, ROUND_HALF_UP
getcontext().prec = 130
S = json.load(open(sys.argv[1])); FL = open(sys.argv[2]).read().split("\n")
def v(k, *path):
    x = S[k]["value"]
    for p in path: x = x[p] if isinstance(x, list) else x[str(p)]
    return x
def dec(x):
    if isinstance(x, bool): raise ValueError
    if isinstance(x, int): return Decimal(x)
    if isinstance(x, Fr): return Decimal(x.numerator) / Decimal(x.denominator)
    s = str(x)
    if "/" in s: a, b = s.split("/"); return Decimal(int(a)) / Decimal(int(b))
    return Decimal(s)
def show(x):
    s = str(x)
    if isinstance(x, Fr) or ("/" in s and not s.startswith("[")):
        d = dec(x); return format(d.quantize(Decimal(1).scaleb(-50), rounding="ROUND_DOWN"), "f") + f"  (= {s})"
    return s
def ndec(tok): return len(tok.split(".")[1]) if "." in tok else 0
def clean(tok): return tok.replace(",", "").replace("+", "").replace("%", "").strip()
def match(tok, val):
    c = Decimal(clean(tok)); n = ndec(clean(tok)); x = dec(val)
    return x.quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP) == c.quantize(Decimal(1).scaleb(-n))
NUM = []
def C(line, quote, tok, cands, note=""):
    """cands: list of (label, value) - first is the convention the claim states or implies."""
    assert quote in FL[line - 1], f"quote not on line {line}: {quote}"
    assert tok in quote, f"token {tok} not in quote"
    hit = next((lab for lab, val in cands if match(tok, val)), None)
    if hit == cands[0][0]: verdict = "תואם"
    elif hit and hit.startswith("!"): verdict = f"לא תואם: הערך שייך ל{hit[1:]}"
    elif hit: verdict = f"תואם רק במוסכמה חלופית: {hit}"
    else: verdict = "לא תואם"
    NUM.append(dict(id=f"N{len(NUM)+1:03d}", line=line, quote=quote, claimed=tok, correct=show(cands[0][1]),
                    correct_label=cands[0][0], verdict=verdict, note=note))
def CL(line, quote, toks, vals, label, note=""):
    """list claim: every element compared."""
    assert quote in FL[line - 1], f"quote not on line {line}: {quote}"
    ok = len(toks) == len(vals) and all(match(t, x) for t, x in zip(toks, vals))
    NUM.append(dict(id=f"N{len(NUM)+1:03d}", line=line, quote=quote, claimed="[" + ", ".join(toks) + "]",
                    correct="[" + ", ".join(str(x) for x in vals) + "]", correct_label=label, verdict="תואם" if ok else "לא תואם", note=note))

# ---------------- section 01 ----------------
C(10, "|Delta| = comb(37, 6) = 2,324,784", "2,324,784", [("ספירה מלאה", v("Delta_size"))])
C(11, "|K| = 7", "7", [("הגדרה", v("K_size"))])
C(13, "|D| = 7 * comb(37, 6) = 16,273,488", "16,273,488", [("ספירה מלאה", v("D_size_enum"))])
C(14, "887,503,681 / 720", "887,503,681", [("31^6", v("core:31^6"))])
C(14, "= 108,211.77916666667", "108,211.77916666667", [("Vol(P), 50 ספרות", v("core:Vol(P)_decimal_50_truncated"))])
CL(15, "[S1:39, S2:36, S3:39, S4:40, S5:42, S6:45, S7:49, S8:45, S9:34, S10:37, S11:37]",
   ["39", "36", "39", "40", "42", "45", "49", "45", "34", "37", "37"], [t["NA_file"] for t in v("segments_conditional_table")], "segments.csv (מותנה)")
C(16, "Total_1968_2026: 4558", "4558", [("ספירה", v("rows_total"))])
C(16, "S11_Segment: 1749", "1749", [("S11 בלי מודל", v("n_S11"))])
C(16, "Active_328_Window: 328", "328", [("W328", v("n_W328"))])
# ---------------- section 03 ----------------
lines = {"E4": 43, "E5": 44, "E6": 45, "E7": 46, "E2": 47, "E3_R_ge_Abc": 48}
claimed = {"E4": ("16,252,467", "99.870827", "21,021"), "E5": ("16,272,018", "99.990967", "1,470"), "E6": ("16,266,320", "99.955953", "7,168"),
           "E7": ("16,242,324", "99.808504", "31,164"), "E2": ("16,256,982", "99.898571", "16,506"), "E3_R_ge_Abc": ("16,263,286", "99.937309", "10,202")}
for f, ln in lines.items():
    p, pc, rj = claimed[f]
    C(ln, f"= {p} / 16,273,488", p, [("ספירה מלאה", v(f"D_pass_{f}"))])
    C(ln, f"({pc}%", pc, [("אחוז מדויק", v(f"D_pass_pct_{f}"))])
    C(ln, f"Rejected = {rj})", rj, [("ספירה מלאה", v(f"D_rej_{f}"))])
C(51, "= 2,318,040  / 2,324,784", "2,318,040", [("ספירה מלאה", v("Delta_eff"))])
C(51, "(99.709909%", "99.709909", [("אחוז מדויק", v("Delta_eff_pct50"))])
C(51, "Rejected = 6,744)", "6,744", [("ספירה מלאה", v("Delta_eff_rej"))])
C(52, "= 16,202,683 / 16,273,488", "16,202,683", [("ספירה מלאה", v("D_eff"))])
C(52, "(99.564906%", "99.564906", [("אחוז מדויק", v("D_eff_pct50"))])
C(52, "Rejected = 70,805)", "70,805", [("ספירה מלאה", v("D_eff_rej"))])
C(53, "= 0.0001074754", "0.0001074754", [("יחס מדויק", v("ratio_nS11_over_D"))])
C(53, "(0.01074754%)", "0.01074754", [("באחוזים", v("F4.15_pct_nS11_over_D"))])
C(54, "= 0.0001079451", "0.0001079451", [("יחס מדויק", v("ratio_nS11_over_Deff"))])
C(54, "(0.01079451%)", "0.01079451", [("באחוזים", v("F4.15_pct_nS11_over_Deff"))])
# ---------------- section 04 / 05 ----------------
C(67, "Rank(A_gap) = 6", "6", [("דרגה מדויקת", v("rank_A_gap"))])
C(78, "Verified 1749 / 1749 S11 rows", "1749", [("ספירה", v("S11_sumG36"))])
C(87, "Row_Sums(E_supp) = [2324784, 2324784, 2324784, 2324784, 2324784, 2324784]^T", "2324784", [("סכום שורה", v("Esupp_row_sums", 0))])
C(88, "each = comb(36, 5) = 376,992", "376,992", [("סכום עמודה", v("Esupp_col_sums_set", 0))])
for k, nm in enumerate(["Q", "W", "E", "R", "T", "y"]):
    ln = 91 + k; line = FL[ln - 1]; body = line[line.index("[") + 1:line.index("]")]
    toks = [t.strip() for t in body.split(",")]
    CL(ln, f"Row {k} ({nm}): [", toks, v("Esupp_formula", k), "נוסחה = ספירה מלאה")
# ---------------- section 06 ----------------
CL(101, "Theoretical_Coordinate_Bounds_Vector_Min = [1, 2, 3, 4, 5, 6]^T", ["1", "2", "3", "4", "5", "6"], [v(f"core:Delta_x{k}_min_max", 0) for k in range(1, 7)], "ספירה מלאה")
CL(102, "Theoretical_Coordinate_Bounds_Vector_Max = [32, 33, 34, 35, 36, 37]^T", ["32", "33", "34", "35", "36", "37"], [v(f"core:Delta_x{k}_min_max", 1) for k in range(1, 7)], "ספירה מלאה")
CL(103, "Theoretical_Row_Sum_Bounds = [21, 207]", ["21", "207"], v("core:Delta_rowsum_min_max"), "ספירה מלאה")
CL(104, "Empirical_S11_Coordinate_Min = [1, 2, 3, 4, 7, 11]^T", ["1", "2", "3", "4", "7", "11"], v("S11_coord_min"), "S11")
CL(105, "Empirical_S11_Coordinate_Max = [24, 32, 34, 35, 36, 37]^T", ["24", "32", "34", "35", "36", "37"], v("S11_coord_max"), "S11")
CL(106, "Empirical_S11_Row_Sum_Bounds = [39, 187]", ["39", "187"], [v("S11_rowsum_min"), v("S11_rowsum_max")], "S11")
C(106, "(Mean = 114.15", "114.15", [("ממוצע מדויק", v("S11_rowsum_mean"))])
C(106, "Std = 26.84)", "26.84", [("ddof=0", v("S11_rowsum_std0_50")), ("ddof=1", v("S11_rowsum_std1_50"))])
C(108, "= 1,716 tuples", "1,716", [("ספירה מלאה, Q>23", v("Delta_Q_gt23"))])
C(108, "(12,012 states)", "12,012", [("ספירה מלאה, מצבים", v("D_Q_gt23"))])
C(109, "= 210 tuples", "210", [("ספירה מלאה", v("Delta_y_lt11"))])
C(109, "(1,470 states)", "1,470", [("ספירה מלאה", v("D_y_lt11"))])
C(110, "Q=24 (1 row)", "1", [("שורות S11 שנכשלות ב־E4 (Q>23)", v("S11_fail_E4"))])
C(110, "Abc in {R,T,y} (2 rows)", "2", [("שורות S11 שנכשלות ב־E2", v("S11_fail_E2"))])
C(110, "(min=39)", "39", [("S11", v("S11_rowsum_min"))])
C(110, "(max=187)", "187", [("S11", v("S11_rowsum_max"))])
# ---------------- section 07 transfer ----------------
for ln, key, n, zm, zs, sm in [(116, "halvesA_first874", "874", "8,044,098.24", "4,762,278.61", "113.76"), (117, "halvesA_last875", "875", "8,287,547.91", "4,597,495.77", "114.53"),
                               (119, "parity0_even", "875", "8,123,561.51", "4,684,317.70", "114.55"), (120, "parity0_odd", "874", "8,208,272.26", "4,679,594.02", "113.74"),
                               (122, "thirds_1", "583", "8,184,734.62", "4,742,281.16", "114.22"), (123, "thirds_2", "583", "8,004,477.51", "4,759,447.87", "113.64"),
                               (124, "thirds_3", "583", "8,308,465.87", "4,540,578.20", "114.56")]:
    C(ln, f"n={n})", n, [("ספירה", v(f"tr_{key}_n"))])
    C(ln, f"z_mean={zm}", zm, [("ממוצע מדויק", v(f"tr_{key}_mean_z"))])
    C(ln, f"z_std={zs}", zs, [("ddof=1", v(f"tr_{key}_std1_z50")), ("ddof=0", v(f"tr_{key}_std0_z50"))], "המוסכמה לא צוינה בממצאים; נבדקו שתיהן")
    C(ln, f"sum_mean={sm}", sm, [("ממוצע מדויק", v(f"tr_{key}_mean_rowsum"))])
# ---------------- section 08 ----------------
cols = ["Q", "W", "E", "R", "T", "y"]
CL(130, "Mean_Vector_Empirical   = [5.48, 10.92, 16.31, 21.66, 27.15, 32.62]^T", ["5.48", "10.92", "16.31", "21.66", "27.15", "32.62"], [v(f"mg_{c}_mean") for c in cols], "ממוצע מדויק")
CL(131, "= [5.4286, 10.8571, 16.2857, 21.7143, 27.1429, 32.5714]^T", ["5.4286", "10.8571", "16.2857", "21.7143", "27.1429", "32.5714"], [v(f"F8.15_Delta_mean_x{k}") for k in range(1, 7)], "ממוצע על כל Δ, ספירה מלאה")
CL(132, "Std_Vector_Empirical    = [4.36, 5.59, 6.18, 6.00, 5.46, 4.19]^T", ["4.36", "5.59", "6.18", "6.00", "5.46", "4.19"], [v(f"mg_{c}_std1_50") for c in cols], "ddof=1")
CL(132, "Std_Vector_Empirical    = [4.36, 5.59, 6.18, 6.00, 5.46, 4.19]^T", ["4.36", "5.59", "6.18", "6.00", "5.46", "4.19"], [v(f"mg_{c}_std0_50") for c in cols], "ddof=0", "אותה טענה מול המוסכמה השנייה")
CL(133, "Interval_Mean_Vector_G  = [4.4803, 5.4431, 5.3842, 5.3476, 5.4957, 5.4728, 4.3762]^T", ["4.4803", "5.4431", "5.3842", "5.3476", "5.4957", "5.4728", "4.3762"], [v(f"gap_g{j}_mean") for j in range(1, 8)], "ממוצע מדויק")
C(135, "occupied = 262", "262", [("ספירה", v("pairs_QW_distinct"))])
C(135, "comb(37, 2)=666", "666", [("C(37,2)", v("C37_2"))])
C(135, "(39.3393%)", "39.3393", [("אחוז", v("pairs_QW_pct50"))])
C(135, "max_cell_freq = 55", "55", [("ספירה", v("pairs_QW_max_freq"))])
C(136, "occupied = 1,102", "1,102", [("ספירה", v("triples_QWE_distinct"))])
C(136, "comb(37, 3)=7,770", "7,770", [("C(37,3)", v("C37_3"))])
C(136, "(14.1828%)", "14.1828", [("אחוז", v("triples_QWE_pct50"))])
C(136, "max_cell_freq = 10", "10", [("ספירה", v("triples_QWE_max_freq"))])
# ---------------- section 09 ----------------
C(149, "Max_Error_z(4558 rows) = 0", "0", [("כל הקובץ (מותנה)", v("F2.7_max_err_z"))])
C(149, "Max_Error_rank(4558 rows) = 0", "0", [("כל הקובץ (מותנה)", v("F2.7_max_err_rank"))])
C(149, "Max_Error_Abc(4558 rows) = 0", "0", [("כל הקובץ (מותנה)", v("F2.7_max_err_Abc"))], "הממצאים לא דיווחו את השגיאה ב־x, שאינה אפס (סעיף 09)")
C(150, "Unique_z_S11 = 1749", "1749", [("ספירה", v("S11_distinct_z"))])
# ---------------- section 10 ----------------
C(160, "Mean(dz) = +5,139.65", "+5,139.65", [("ממוצע מדויק", v("S11_mean_dz"))])
C(160, "Std(dz) = 6,499,365.24", "6,499,365.24", [("ddof=1", v("S11_std1_dz50")), ("ddof=0", v("S11_std0_dz50"))], "המוסכמה לא צוינה")
C(160, "Min(dz) = -16,189,066", "-16,189,066", [("S11", v("S11_min_dz"))])
C(160, "Max(dz) = +15,706,594", "+15,706,594", [("S11", v("S11_max_dz"))])
C(161, "mean = 35.43", "35.43", [("ממוצע מדויק", v("S11_L1_mean"))])
C(161, "min = 4", "4", [("S11", v("S11_L1_min"))]); C(161, "max = 115", "115", [("S11", v("S11_L1_max"))])
C(162, "mean = 11.18", "11.18", [("ממוצע מדויק", v("S11_Linf_mean"))])
C(162, "min = 2", "2", [("S11", v("S11_Linf_min"))]); C(162, "max = 27", "27", [("S11", v("S11_Linf_max"))])
C(163, "Corr(z_t, dz_t) = -0.6942", "-0.6942", [("S11", v("S11_corr_z_dz50"))])
C(163, "(328-window: -0.6978)", "-0.6978", [("W328 כרונולוגי", v("W328c_corr_z_dz50")), ("W328 בסדר הפוך", v("W328r_corr_z_dz50"))])
C(164, "Corr(dz_t, dz_{t+1}) = -0.4728", "-0.4728", [("S11", v("S11_corr_dz_dz150")), ("!־W328 ולא ל־S11", v("W328c_corr_dz_dz150"))])
C(165, "= -0.8061", "-0.8061", [("S11", v("S11_corr_z_d2z50"))])
C(165, "(328-window: -0.8133)", "-0.8133", [("W328 כרונולוגי", v("W328c_corr_z_d2z50")), ("W328 בסדר הפוך", v("W328r_corr_z_d2z50"))])
C(166, "Mean(dz_even) = +90,922.8", "+90,922.8", [("S11", v("S11_mean_dz_even"))])
C(166, "Mean(dz_odd) = -80,643.5", "-80,643.5", [("S11", v("S11_mean_dz_odd"))])
C(167, "Mean(dz_even) = -388,495.9", "-388,495.9", [("W328 כרונולוגי", v("W328c_mean_dz_even")), ("W328 בסדר הפוך", v("W328r_mean_dz_even"))])
C(167, "Mean(dz_odd) = +465,417.6", "+465,417.6", [("W328 כרונולוגי", v("W328c_mean_dz_odd")), ("W328 בסדר הפוך", v("W328r_mean_dz_odd"))])
pct = lambda k: str(dec(v(k)) * 100)
C(168, "79.47% (S11)", "79.47", [("(i) f>0.25", pct("S11_HF_i_DCexcl_gt025")), ("(ii) f>=0.25", pct("S11_HF_ii_DCexcl_ge025")), ("(iii) בלי הסרת ממוצע", pct("S11_HF_iii_raw_gt025"))], "הווריאנט לא צוין")
C(168, "76.41% (328-window)", "76.41", [("(i) f>0.25", pct("W328c_HF_i_DCexcl_gt025")), ("(ii) f>=0.25", pct("W328c_HF_ii_DCexcl_ge025")), ("(iii) בלי הסרת ממוצע", pct("W328c_HF_iii_raw_gt025"))], "הווריאנט לא צוין")
# ---------------- section 11 ----------------
C(188, "Duality_Verification_S11: 1749 / 1749", "1749", [("S11", v("S11_mux_image_in_Delta"))])
# ---------------- section 12 ----------------
C(193, "= 21.14879715 bits", "21.14879715", [("log2 C(37,6)", v("log2_CN_50"))])
C(194, "H_Control = log2(7) = 2.80735492", "2.80735492", [("log2 7", v("log2_7_50"))])
C(195, "= 23.95615207 bits/state", "23.95615207", [("log2 |D|", v("log2_D_50"))])
C(196, "= 31.25672133 + 2.80735492", "31.25672133", [("6 log2 37", v("six_log2_37_50"))])
C(196, "= 34.06407625 bits/state", "34.06407625", [("6 log2 37 + log2 7", v("six_log2_37_plus_log2_7_50"))])
C(197, "= 10.10792418 bits/state", "10.10792418", [("הפרש", v("difference_50"))])
C(197, "(Ratio = 1.4219x)", "1.4219", [("יחס", v("ratio_50"))])
# ---------------- section 13 ----------------
C(203, "Rank(X_coord) = 7", "7", [("דרגה מדויקת", v("Xcoord_rank_exact"))])
C(203, "= 41,688.00 != 0", "41,688.00", [("det מדויק", v("Xcoord_det_first7_exact"))])
C(205, "Rank(M_inc) = 37", "37", [("דרגה מדויקת", v("Minc_rank_exact"))])
C(206, "M_inc @ 1_37 = 6 * 1_1749", "6", [("סכומי שורות", v("Minc_row_sums_set", 0))])
CL(207, "[41.32, 17.67, 17.53, 17.40, 17.08]", ["41.32", "17.67", "17.53", "17.40", "17.08"], v("Minc_singular_values_50_desc")[:5], "ערכים סינגולריים, 50 ספרות")
C(208, "Min_Singular_Value(M_inc) = 13.6006", "13.6006", [("ערך סינגולרי מינימלי", v("Minc_singular_values_50_desc", 36))])
C(210, "Rank(M_full) = 43", "43", [("דרגה מדויקת", v("Mfull_rank_exact"))])
# ---------------- section 14 / 15 ----------------
C(215, "6 * (37 - 6) = 186", "186", [("ספירה מלאה", v("rank_function_min_max", 1))])
C(219, "(rank = 0)", "0", [("colex", v("bottom_top_colex", 0))])
C(220, "(rank = 2,324,783)", "2,324,783", [("colex", v("bottom_top_colex", 1))])
C(235, "mean = +0.0074", "+0.0074", [("ממוצע מדויק", v("D2_mean"))])
C(235, "min = -28", "-28", [("S11", v("D2_min"))]); C(235, "max = +29", "+29", [("S11", v("D2_max"))])
C(242, "cycle length L = 16,273,488", "16,273,488", [("|D| (הוכחה)", v("D_size_formula"))])
C(244, "0 repeated z states", "0", [("S11", v("S11_repeated_z_values"))])
# ---------------- narrative ----------------
C(253, "בדיוק 16,273,488 מצבים", "16,273,488", [("|D|", v("D_size_formula"))])
C(254, "מכיל 1,749 שורות", "1,749", [("n_S11", v("n_S11"))])
C(254, "מתוך 4,558 שורות", "4,558", [("ספירה", v("rows_total"))])
C(270, "Q_{\\min} = 1", "1", [("S11", v("mg_Q_min"))]); C(270, "Q_{\\max} = 24", "24", [("S11", v("mg_Q_max"))])
C(270, "Y_{\\min} = 11", "11", [("S11", v("mg_y_min"))]); C(270, "Y_{\\max} = 37", "37", [("S11", v("mg_y_max"))])
C(271, "מינימום של 39", "39", [("S11", v("S11_rowsum_min"))]); C(271, "מקסימום של 187", "187", [("S11", v("S11_rowsum_max"))])
C(280, "1,148,831.9", "1,148,831.9", [("חצאים B: ‏875 הראשונות", v("tr_halvesB_first875_mean_rank"))])
C(280, "1,184,299.7", "1,184,299.7", [("חצאים B: ‏874 האחרונות", v("tr_halvesB_last874_mean_rank"))])
C(282, "1,172,609.9", "1,172,609.9", [("זוגי לפי אינדקס 1", v("tr_parity1_even_mean_rank50"))])
C(282, "1,160,508.4", "1,160,508.4", [("אי־זוגי לפי אינדקס 1", v("tr_parity1_odd_mean_rank50"))])
for k, c in enumerate(cols):
    ln = 285 + k; line = FL[ln - 1]
    m_tok = line.split("ממוצע ")[1].split(" ")[0]; s_tok = line.split("סטיית תקן ")[1].split(",")[0]
    rng = line.split("טווח ")[1].split(")")[0]; lo, hi = rng.split("\\text{–}")
    C(ln, f"ממוצע {m_tok}", m_tok, [("ממוצע מדויק", v(f"mg_{c}_mean"))])
    C(ln, f"סטיית תקן {s_tok}", s_tok, [("ddof=1", v(f"mg_{c}_std1_50")), ("ddof=0", v(f"mg_{c}_std0_50"))])
    C(ln, f"טווח {lo}\\text{{–}}{hi}", lo, [("מינימום", v(f"mg_{c}_min"))]); C(ln, f"טווח {lo}\\text{{–}}{hi}", hi, [("מקסימום", v(f"mg_{c}_max"))])
C(300, "ממוצע מעבר של 5,139.65", "5,139.65", [("ממוצע מדויק", v("S11_mean_dz"))])
C(300, "סטיית תקן של 6,499,365.24", "6,499,365.24", [("ddof=1", v("S11_std1_dz50")), ("ddof=0", v("S11_std0_dz50"))])
C(301, "r = -0.6942", "-0.6942", [("S11", v("S11_corr_z_dz50"))])
C(310, "1,749 שורות ייחודיות", "1,749", [("ערכי z שונים", v("S11_distinct_z"))])
C(310, "כ־0.0107\\%", "0.0107", [("באחוזים", v("F4.15_pct_nS11_over_D"))])
C(320, "ממוצע 4.48 (טווח 0\\text{–}23)", "4.48", [("ממוצע מדויק", v("gap_g1_mean"))])
C(320, "ממוצע 4.48 (טווח 0\\text{–}23)", "0", [("מינימום", v("gap_g1_min"))]); C(320, "ממוצע 4.48 (טווח 0\\text{–}23)", "23", [("מקסימום", v("gap_g1_max"))])
g26 = [Fr(*map(int, v(f"gap_g{j}_mean").split("/"))) for j in range(2, 7)]
C(321, "סביב 5.35 \\dots 5.50", "5.35", [("המינימום של ממוצעי g2..g6", min(g26))]); C(321, "סביב 5.35 \\dots 5.50", "5.50", [("המקסימום של ממוצעי g2..g6", max(g26))])
C(321, "מינימום קשיח של 1.00", "1.00", [("המינימום של g2..g6", min(v(f"gap_g{j}_min") for j in range(2, 7)))])
C(321, "ומקסימום מקומי עד 30", "30", [("המקסימום של g2..g6", max(v(f"gap_g{j}_max") for j in range(2, 7)))])
C(322, "ממוצע 4.38 (טווח 0\\text{–}26)", "4.38", [("ממוצע מדויק", v("gap_g7_mean"))])
C(322, "ממוצע 4.38 (טווח 0\\text{–}26)", "26", [("מקסימום", v("gap_g7_max"))])
CL(329, "[8, 13, 18, 20, 22, 37]", ["8", "13", "18", "20", "22", "37"], v("example_39-x"), "39−x (החשבון; האופרטור עצמו שגוי, ראה טבלת הטענות המילוליות)")
C(344, "21.149+2.807=23.956", "21.149", [("log2 C(37,6)", v("log2_CN_50"))])
C(344, "21.149+2.807=23.956", "2.807", [("log2 7", v("log2_7_50"))])
C(344, "21.149+2.807=23.956", "23.956", [("log2 |D|", v("log2_D_50"))])
C(357, "\\mathbf{41,688.00}", "41,688.00", [("det מדויק", v("Xcoord_det_first7_exact"))])
C(362, "(1,749 מתוך 1,749)", "1,749", [("S11", v("S11_mux_image_in_Delta"))])
CL(366, "\\mathbf{[1, 2, 3, 4, 7, 11]}", ["1", "2", "3", "4", "7", "11"], v("S11_coord_min"), "S11")
CL(367, "\\mathbf{[24, 32, 34, 35, 36, 37]}", ["24", "32", "34", "35", "36", "37"], v("S11_coord_max"), "S11")
gall = [Fr(*map(int, v(f"gap_g{j}_mean").split("/"))) for j in range(1, 8)]
C(371, "סביב 4.38 \\dots 5.50", "4.38", [("המינימום של ממוצעי g1..g7", min(gall))]); C(371, "סביב 4.38 \\dots 5.50", "5.50", [("המקסימום של ממוצעי g1..g7", max(gall))])
CL(371, "(g_1 = 4.48, g_2 = 5.44, g_3 = 5.38, g_4 = 5.35, g_5 = 5.50, g_6 = 5.47, g_7 = 4.38)", ["4.48", "5.44", "5.38", "5.35", "5.50", "5.47", "4.38"], [v(f"gap_g{j}_mean") for j in range(1, 8)], "ממוצע מדויק")
C(374, "(1,749 מתוך 1,749", "1,749", [("ערכי z שונים", v("S11_distinct_z"))])
C(377, "הוא 0 (0 מתוך 1,749)", "0", [("S11", v("S11_repeated_z_values"))])
C(382, "1,749 מתוך 1,749 שורות", "1,749", [("Phi_Axiomatic", v("S11_pass_Phi_Axiomatic"))])
C(386, "כ־0.010747\\%", "0.010747", [("באחוזים", v("F4.15_pct_nS11_over_D"))])
C(393, "5,139.65", "5,139.65", [("ממוצע מדויק", v("S11_mean_dz"))])
C(394, "6,499,365.24", "6,499,365.24", [("ddof=1", v("S11_std1_dz50")), ("ddof=0", v("S11_std0_dz50"))])
C(395, "מינימום של -16,189,066.0", "-16,189,066.0", [("S11", v("S11_min_dz"))])
C(395, "מקסימום של +15,706,594.0", "+15,706,594.0", [("S11", v("S11_max_dz"))])
C(396, "r = -0.6942", "-0.6942", [("S11", v("S11_corr_z_dz50"))])
C(399, "על 1,749 מתוך 1,749", "1,749", [("ערכי z שונים", v("S11_distinct_z"))])
C(404, "comb(37, 6) * 7 = 16,273,488", "16,273,488", [("|D|", v("D_size_formula"))])
C(405, "= 108,211.77", "108,211.77", [("Vol(P)", v("core:Vol(P)_decimal_50_truncated"))])
C(406, "= 23.956", "23.956", [("log2 |D|", v("log2_D_50"))])

# ---------------- non-numeric claims: verdict + reference to the proof ----------------
TXT = []
def T(line, quote, verdict, ref):
    assert quote in FL[line - 1], f"quote not on line {line}: {quote}"
    TXT.append(dict(id=f"T{len(TXT)+1:03d}", line=line, quote=quote, verdict=verdict, ref=ref))
T(28, "pos(Abc in sort([Q, W, E, R, T, y, Abc])) <= 4   <=>   (R >= Abc)", "נכון רק במוסכמה ש־Abc ממוקם לפני ערכים שווים", "טענה 2.1")
T(31, "[max consecutive run length <= 4]", "נכון", "טענה 2.2")
T(67, "(Full column rank)", "נכון", "סעיף 04")
T(79, "1_7^T @ G = 1_7^T @ b_gap", "נכון, אבל זו זהות שמתקיימת לכל x בשלמים, ולכן אינה מידע על המערכת", "סעיף 04")
T(86, "Formula: E_supp[k, v-1] = comb(v - 1, k) * comb(37 - v, 5 - k)", "נכון. השם \"ארהארט\" אינו מדויק", "סעיף 05")
T(173, "Automorphism_Group: Aut(Delta x K) ~= Z_2 x Z_2", "שגוי: Aut(D) הוא החבורה הטריוויאלית. רק תת־החבורה שנוצרת על ידי μx ו־μK איזומורפית ל־ℤ2×ℤ2", "טענות 11.2, 11.6")
T(185, "Dual_Rank: rank(mu_x(x)) = (comb(37, 6) - 1) - rank(x)", "שגוי. הנוסחה הנכונה מחליפה את סדר colex בסדר lex", "טענה 11.3")
T(193, "H_Simplex = log2(comb(37, 6))", "מושג שגוי: אנטרופיית Shannon שווה ל־log2 של גודל הקבוצה רק תחת התפלגות אחידה", "סעיף 12")
T(195, "H_Total_Shannon_Kolmogorov_Bound", "מושג שגוי (Shannon ו־Kolmogorov)", "סעיף 12")
T(208, "(Full-rank non-singular Gram matrix M_inc^T @ M_inc)", "נכון", "סעיף 13")
T(210, "single linear relation: M_inc @ 1_37 - 6 * M_abc @ 1_7 = 0", "נכון", "סעיף 13")
T(215, "is a Bounded Distributive Lattice", "נכון: Δ היא תת־סריג של ℤ^6 (סגורה למינימום ולמקסימום), ולכן דיסטריבוטיבית", "טענות 14.1, 14.2")
T(222, "mu(x, y) = (-1)^(sum_{k=1}^{6} (y_k - x_k))   if (y_k - x_k) in {0, 1} for all k in {1..6}", "שגוי. חסר התנאי ש־x + e_k נמצא ב־Δ", "טענה 14.3")
T(225, "for non-overlapping intervals (x_{k+1} > y_k)", "נכון (אם ורק אם). השם \"היפוך מוביוס\" אינו קשור", "טענה 14.4")
T(235, "(non-convex discrete slack distribution)", "לא מבוסס: לא הוגדר מה \"לא קמור\" ולא בוצעה בדיקה", "סעיף 15")
T(237, "1 scalar (z) -> 100% unique recovery", "נכון", "סעיף 09")
T(239, "5 coordinates + row_sum -> 100% unique recovery", "נכון, אבל זו זהות אלגברית ולא תכונה של המרחב", "סעיף 15")
T(242, "1 single closed Hamiltonian orbit", "נכון באופן טריוויאלי: מתקיים לכל n", "סעיף 15")
T(251, "הגבלת מעטפת כגון Q \\le 24 (במשטר S11)", "סותר את E4 (Q ≤ 23)", "סעיף 02")
T(257, "אומתה בפועל על 100% מהשורות בקובץ באפס שגיאות", "שגוי: שורה אחת בקובץ אינה עולה ממש, ושגיאת x בפענוח שלה שונה מאפס", "סעיף 09")
T(275, "מוכיח מעל לכל ספק שחוקי המעטפת הללו הם אילוצי דגימה תצפיתיים חיצוניים", "התוכן נכון (המסננים אינם נגררים מ־Δ: ספירות הדחייה על D אינן אפס). הביטוי \"מעל לכל ספק\" מנופח", "סעיף 03")
T(291, "ללא מרווחים ריקים (Holes) במרחב הכתובות הדיסקרטי", "שגוי: יש ערכים שלא נצפו ב־W, ב־T וב־y", "סעיף 08")
T(291, "בהתאם לפולינומי ארהארט", "לא מבוסס", "סעיף 05")
T(301, "המעיד על אטרקטור מרחבי וכוח מחזיר מובנה", "לא מבוסס: לא בוצע מבחן, והמתאם נקבע ממטריצת השונות המשותפת של ערכים עוקבים", "סעיף 10")
T(310, "תוך שמירה מלאה על כל אילוצי המעטפת", "שגוי: יש שורות שנכשלות במסננים", "סעיף 02")
T(316, "מבנה זה יוצר היררכיה מרחבית סגורה שבה כל קואורדינטה מהווה תת־מרחב מוכל בתוך קודמתה", "לא מבוסס: אין הגדרה מתמטית שהטענה מתייחסת אליה", "סעיף 01")
T(327, "\\mu(x) = (N_A + 2) - x", "שגוי: 39−x אינו שולח את Δ לתוך עצמה", "טענה 11.7")
T(334, "כל כתובת z ממפה מרחב אינסופי לכאורה של ששיות לתוך צפיפות מידע אחידה", "לא מבוסס, ומניח התפלגות אחידה", "סעיף 12")
T(345, "זהו האורך הבינארי האבסולוטי והמינימלי האפשרי לדחיסה ללא אובדן מידע של כל מצב במערכת", "שגוי מושגית: זה אורך קוד שמבוסס על גודל הקבוצה, ולא חסם דחיסה של הנתונים", "סעיף 12")
T(350, "אם בקואורדינטות כגון [2, 17, 19, 21, 26, 31] מנוסה שינוי שבו E משתווה ל־W", "נכון שהשינוי מפר את Δ, אבל השינוי הוא של שתי יחידות ולא של יחידה אחת", "סעיף 16")
T(353, "כל שינוי מינימלי בקואורדינטה גורר בהכרח קיזוז הפוך במרווח הסמוך", "נכון כזהות, שמתקיימת גם מחוץ ל־Δ. הטענה ש\"אין קריסה\" מתעלמת מההפרעות שיוצאות מ־Δ", "סעיף 16")
T(357, "מה שמוכיח מתמטית שהמערכת אינה סינגולרית, וכי וקטורי המצבים בלתי תלויים לינארית לחלוטין", "שגוי", "סעיף 13")
T(371, "המאפשרים הגדרת מטרואיד קומבינטורי על תאי החופש", "לא מבוסס", "סעיף 04")
T(376, "מהווים את מספר האילוצים והמשתנים המינימלי הנדרש והמספיק לנעילת כתובת z יחידה", "שגוי: סקלר אחד (z) מספיק", "סעיפים 09, 13")
T(396, "המאשר פעולה כמתנד הרמוני בדיד", "לא מבוסס", "סעיף 10")

out = dict(claims_numeric=dict(value=NUM, kind="PROOF", how="computed verdicts"), claims_text=dict(value=TXT, kind="PROOF", how="verdict with proof reference"))
cnt = {}
for c in NUM: cnt[c["verdict"].split(":")[0]] = cnt.get(c["verdict"].split(":")[0], 0) + 1
out["claims_numeric_count"] = dict(value=len(NUM), kind="PROOF", how="")
out["claims_numeric_verdict_counts"] = dict(value=cnt, kind="PROOF", how="")
tc = {}
for c in TXT: tc[c["verdict"].split(":")[0].split(".")[0].split(",")[0]] = tc.get(c["verdict"].split(":")[0].split(".")[0].split(",")[0], 0) + 1
out["claims_text_count"] = dict(value=len(TXT), kind="PROOF", how="")
json.dump(out, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
print("numeric claims:", len(NUM), cnt); print("text claims:", len(TXT))
for c in NUM:
    if c["verdict"] != "תואם": print(c["id"], c["line"], c["claimed"], "->", c["verdict"], "| correct:", c["correct"][:60])
