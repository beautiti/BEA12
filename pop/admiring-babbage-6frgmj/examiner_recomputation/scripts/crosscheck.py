#!/usr/bin/env python3
"""Merge result files into sources.json and cross-check against the blind agent's 19 outputs.
Usage: python3 -I crosscheck.py <results_dir> <agent_outputs_dir> <stage0_core.json>"""
import sys, os, re, json
from decimal import Decimal
res, ag, s0 = sys.argv[1:4]
src = {}
for k, v in json.load(open(s0)).items(): src["core:" + k] = dict(value=v, kind="ENUM/PROOF", how="stage0_core.py")
for f in ["c1", "c2", "c3", "c4"]:
    for k, v in json.load(open(os.path.join(res, f + ".json"))).items():
        if k in src: raise SystemExit(f"duplicate key {k}")
        src[k] = v
json.dump(src, open(os.path.join(res, "sources.json"), "w"), ensure_ascii=False, indent=1)
V = lambda k: src[k]["value"]
T = {i: open(os.path.join(ag, f"T{i:02d}.txt")).read() for i in range(1, 20)}
def grab(t, pat, cast=float, grp=1):
    m = re.search(pat, T[t]);
    if not m: raise SystemExit(f"pattern not found T{t}: {pat}")
    return cast(m.group(grp))
checks = []
def eq(name, mine, theirs): checks.append((name, mine == theirs, mine, theirs))
def close(name, mine, theirs, rel=1e-9):
    m = float(Decimal(str(mine))); ok = abs(m - theirs) <= rel * max(1.0, abs(theirs)); checks.append((name, ok, mine, theirs))
eq("|Delta|", V("Delta_size"), grab(1, r"C\(37,6\) = (\d+)", int))
eq("|D|", V("D_size_enum"), grab(1, r"\|D\| = 7\*C\(37,6\) = (\d+)", int))
close("Vol", V("core:Vol(P)_decimal_50_truncated"), grab(2, r"decimal \(12 places\) = ([\d.]+)"))
eq("rows_total", V("rows_total"), grab(3, r"total data rows in file = (\d+)", int))
eq("n_S11", V("n_S11"), grab(3, r"S11: rows = (\d+)", int))
eq("n_W328", V("n_W328"), grab(3, r"W328 \(id 3649..3976\): rows = (\d+)", int))
for nm, pat in [("Phi_Axiomatic", r"Phi_Axiomatic pass = (\d+)"), ("E2", r"E2 pass = (\d+)"), ("E4", r"E4 pass = (\d+)"), ("E5", r"E5 pass = (\d+)"),
                ("E6", r"E6 pass = (\d+)"), ("E7", r"E7 pass = (\d+)"), ("E3_pos_tie_after", r"tie: Abc after equal values\)  pass = (\d+)")]:
    eq("S11 pass " + nm, V(f"S11_pass_{nm}"), grab(5, pat, int))
eq("S11 Phi_Total", V("S11_pass_Phi_Total"), grab(5, r"Conjunction Phi & E1\(first-occurrence\) & E2 & E3\(R>=Abc\) & E4..E7 pass = (\d+)", int))
for nm in ["E2", "E3_R_ge_Abc"]:
    pat = {"E2": r"E2 \(over D\): pass=(\d+)", "E3_R_ge_Abc": r"E3 R>=Abc \(over D\): pass=(\d+)"}[nm]
    eq("D pass " + nm, V(f"D_pass_{nm}"), grab(6, pat, int))
for nm in ["E4", "E5", "E6", "E7"]:
    eq("D pass " + nm, V(f"D_pass_{nm}"), grab(6, nm + r" \(over D, x7\): pass=(\d+)", int))
eq("Delta_eff", V("Delta_eff"), grab(6, r"\|Delta_eff\| \(E4&E5&E6&E7\) = (\d+)", int))
eq("D_eff", V("D_eff"), grab(6, r"\|D_eff\| \(E2..E7, E3 as R>=Abc\) = (\d+)", int))
eq("E3 tie-after disagreements", V("D_E3_tie_after_vs_R_ge_Abc_disagreements"), grab(6, r"tie-after = (\d+)", int))
eq("Esupp diff", V("Esupp_diff_cells"), grab(8, r"differing cells = (\d+)", int))
close("rowsum mean", V("S11_rowsum_mean50"), grab(9, r"mean = ([\d.]+)"))
close("rowsum std0", V("S11_rowsum_std0_50"), grab(9, r"std\(ddof=0\) = ([\d.]+)"))
close("rowsum std1", V("S11_rowsum_std1_50"), grab(9, r"std\(ddof=1\) = ([\d.]+)"))
eq("Q>23", V("Delta_Q_gt23"), grab(9, r"Q > 23 \(enumeration\) = (\d+)", int))
for nm, lab in [("halvesA_first874", "halves A: first 874"), ("halvesB_first875", "halves B: first 875"), ("parity0_even", "parity 0-based: even"), ("thirds_3", r"thirds: 1166..n-1")]:
    line = re.search(re.escape(lab) if "\\" not in lab else lab, T[10]).start(); seg = T[10][line:line + 600]
    close(f"T10 {nm} mean z", V(f"tr_{nm}_mean_z50"), float(re.search(r"mean z=([\d.]+)", seg).group(1)))
    close(f"T10 {nm} std1 z", V(f"tr_{nm}_std1_z50"), float(re.search(r"ddof1=([\d.]+)", seg).group(1)))
    close(f"T10 {nm} mean rank", V(f"tr_{nm}_mean_rank50"), float(re.search(r"mean rank=([\d.]+)", seg).group(1)))
for c in ["Q", "W", "E", "R", "T", "y"]:
    seg = re.search(rf"^{c}: mean=([\d.]+) std ddof0=([\d.]+) ddof1=([\d.]+)", T[11], re.M)
    close(f"T11 {c} mean", V(f"mg_{c}_mean50"), float(seg.group(1))); close(f"T11 {c} std1", V(f"mg_{c}_std1_50"), float(seg.group(3)))
eq("pairs distinct", V("pairs_QW_distinct"), grab(11, r"distinct \(Q,W\) pairs = (\d+)", int))
eq("triples distinct", V("triples_QWE_distinct"), grab(11, r"distinct \(Q,W,E\) triples = (\d+)", int))
eq("decode mismatches", V("decode_then_encode_mismatches_over_all_D"), grab(12, r"decode->encode mismatches = (\d+)", int))
blocks = T[13].split("--- ")
lab_map = {"S11": blocks[1], "W328c": blocks[2], "W328r": blocks[3]}
for lab, b in lab_map.items():
    g = lambda pat: float(re.search(pat, b).group(1))
    close(f"T13 {lab} mean dz", V(f"{lab}_mean_dz50"), g(r"mean dz = ([-\d.]+)"))
    close(f"T13 {lab} std1 dz", V(f"{lab}_std1_dz50"), g(r"ddof1 = ([\d.]+)"))
    close(f"T13 {lab} corr z dz", V(f"{lab}_corr_z_dz50"), g(r"Corr\(z_t, dz_t\) = ([-\d.]+)"))
    close(f"T13 {lab} corr dz dz1", V(f"{lab}_corr_dz_dz150"), g(r"Corr\(dz_t, dz_t\+1\) = ([-\d.]+)"))
    close(f"T13 {lab} corr z d2z", V(f"{lab}_corr_z_d2z50"), g(r"Corr\(z_t - mean\(z\), d2z_t\) = ([-\d.]+)"))
    close(f"T13 {lab} HF i", V(f"{lab}_HF_i_DCexcl_gt025"), g(r"\(i\) DC excluded, f>0.25  = ([\d.]+)"))
    close(f"T13 {lab} HF ii", V(f"{lab}_HF_ii_DCexcl_ge025"), g(r"\(ii\) DC excluded, f>=0.25 = ([\d.]+)"))
    close(f"T13 {lab} HF iii", V(f"{lab}_HF_iii_raw_gt025"), g(r"\(iii\) no mean removal, DC included, f>0.25 = ([\d.]+)"))
    close(f"T13 {lab} even", V(f"{lab}_mean_dz_even50"), g(r"even step index = ([-\d.]+)"))
eq("dual rank claimed holds", V("dual_rank_claimed_holds_count"), grab(14, r"holds for (\d+) of", int))
eq("39-x S11", V("S11_39-x_stays_in_range"), grab(14, r"39-x in \[1,37\] for all coordinates = (\d+)", int))
close("log2 C", V("log2_CN_50"), grab(15, r"log2 C\(37,6\)\s+= ([\d.]+)"), 1e-15)
close("log2 D", V("log2_D_50"), grab(15, r"log2 \|D\|\s+= ([\d.]+)"), 1e-15)
close("diff", V("difference_50"), grab(15, r"difference \(6log2 37 \+ log2 7\) - log2\|D\| = ([\d.]+)"), 1e-15)
eq("det7", V("Xcoord_det_first7_exact"), grab(16, r"Bareiss\) = (-?\d+)", int))
eq("Mfull rank", V("Mfull_rank_exact"), grab(16, r"M_full shape \(1749, 44\) rank \(numpy\) = \d+ ; rank \(exact\) = (\d+)", int))
svs = [float(x) for x in re.findall(r"sigma_\d+ = ([\d.]+)", T[16])]
for i, (m, t) in enumerate(zip(V("Minc_singular_values_50_desc"), svs)): close(f"sigma_{i+1}", m, t, 1e-12)
eq("mobius tested", V("mobius_intervals_tested"), grab(17, r"Mobius intervals tested = (\d+)", int))
eq("mobius disagreements claimed", V("mobius_disagree_claimed_formula"), grab(17, r"disagreements with claimed formula = (\d+)", int))
eq("D2 min", V("D2_min"), grab(18, r"min = (-?\d+)", int)); eq("D2 max", V("D2_max"), grab(18, r"max = (-?\d+)", int))
eq("perturb stay", V("perturb_stay"), grab(19, r"remain in Delta = (\d+)", int)); eq("perturb leave", V("perturb_leave"), grab(19, r"; leave = (\d+)", int))
bad = [c for c in checks if not c[1]]
print(f"cross-checks: {len(checks)} ; mismatches: {len(bad)}")
for c in bad: print("MISMATCH", c)
json.dump(dict(n=len(checks), mismatches=[list(map(str, c)) for c in bad]), open(os.path.join(res, "crosscheck.json"), "w"), indent=1)
