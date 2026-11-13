#!/usr/bin/env python3
"""Automatic checker for the marked report.
1) every marked value equals the value recomputed from sources.json under its key/path;
2) every quote appears verbatim in its source file;
3) no free digit outside markers, except: headings, list markers, claim/section references, and an explicit
   whitelist inside code spans (parameters from the specification and method constants, each justified);
4) semantic consistency constraints between keys (no contradictions).
Usage: python3 -I check_report.py <sources.json> <marked.md> <findings.txt> <REPORT.md>"""
import sys, re, json
S = json.load(open(sys.argv[1])); md = open(sys.argv[2]).read()
FIND = open(sys.argv[3]).read(); REP = open(sys.argv[4]).read()
errs = []
def get(key, path):
    v = S[key]["value"]
    if path:
        for p in path.split("."): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def show(v, sep=True):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}" if sep else str(v)
    if isinstance(v, list): return "[" + ", ".join(show(t, False) for t in v) + "]"
    if isinstance(v, dict): return "{" + ", ".join(f"{k}: {show(t, False)}" for k, t in v.items()) + "}"
    return str(v)
marks = re.findall(r"⟦([^|⟧]+)\|([^|⟧]*)\|([01])\|([^⟧]*)⟧", md)
for key, path, sep, shown in marks:
    if key not in S: errs.append(f"unknown key {key}"); continue
    if show(get(key, path), sep == "1") != shown: errs.append(f"value mismatch {key}#{path}")
quotes = re.findall(r"⟪([FR])\|([^⟫]*)⟫", md)
for src, q in quotes:
    if q not in (FIND if src == "F" else REP): errs.append(f"quote not found verbatim in {src}: {q}")
rest = re.sub(r"⟦[^⟧]*⟧", " ", md); rest = re.sub(r"⟪[^⟫]*⟫", " ", rest)
CODE_WL = {"0", "1", "2", "3", "4", "5", "6", "7", "10", "12", "14", "17", "19", "24", "31", "36", "37", "38", "39", "41", "46",
           "8", "11", "21", "23", "26", "50", "130", "182", "190", "228", "874", "875", "3649", "3976", "0.25", "2017", "2026"}
# justification: 1..7 indices/K/sizes; 10,14,24 interval bounds in proofs; 12 month bound; 17,19 spec example tuple;
# 31,36 slack/gap totals; 37,38,39 N, N+1, N+2 (operators under test); 41,182 E7 bounds; 46 = 228-182; 228 = 6*38;
# 8 = K+1 (mu_K); 11, 23 E5/E4 thresholds (spec); 21, 26 spec example tuple; 50 reporting digits; 130 internal decimal precision; 190 bisection width exponent; 874/875 split sizes (spec); 3649/3976 W328 ids (spec); 0.25 frequency cut (spec)
free = []
code_bad = []
for ln in rest.split("\n"):
    if ln.lstrip().startswith("#"): continue
    ln2 = re.sub(r"^\s*\d+\.\s", "", ln)                                   # ordered-list markers
    ln2 = re.sub(r"ddof=[01]", " ", ln2)                                  # convention labels
    ln2 = re.sub(r"(טענה|טענות|סעיף)\s+\d+(\.\d+)?(–\d+(\.\d+)?)?", " ", ln2)  # internal references
    for code in re.findall(r"`([^`]*)`", ln2):
        for tok in re.findall(r"(?<![A-Za-z_\d.])\d+(?:\.\d+)?(?![\d])", code):
            if tok not in CODE_WL: code_bad.append((tok, code))
    ln3 = re.sub(r"`[^`]*`", " ", ln2)
    for tok in re.findall(r"(?<![A-Za-z_\d.\u05D0-\u05EA])\d+(?:[.,]\d+)*", ln3):
        free.append((tok, ln3.strip()[:90]))
for t in free: errs.append(f"free digit outside markers: {t}")
for t in code_bad: errs.append(f"non-whitelisted number inside code span: {t}")
# semantic consistency (no contradictions between independent computations)
V = lambda k: S[k]["value"]
C = [
 ("Delta size: enumeration == C(37,6) == DP == core", V("Delta_size") == V("C37_6") == V("core:Delta_count_by_exhaustive_enumeration") == V("core:count_of_s_in_Z7_nonneg_sum_31_by_DP")),
 ("|D| enumeration == formula", V("D_size_enum") == V("D_size_formula")),
 ("n_S11 consistent", V("n_S11") == V("core:S11_n") == V("S11_n_rows") == V("tr_thirds_1_n") + V("tr_thirds_2_n") + V("tr_thirds_3_n") == V("S11_steps") + 1),
 ("E2 rejections enum == closed form", V("D_rej_E2") == V("E2_rej_by_Esupp")),
 ("E3 rejections enum == closed form", V("D_rej_E3_R_ge_Abc") == V("E3_rej_by_Esupp")),
 ("E3 tie disagreement enum == closed form", V("D_E3_tie_after_vs_R_ge_Abc_disagreements") == V("E3_disagree_by_Esupp")),
 ("E4 == C(14,6)", V("Delta_Q_gt23") == V("C14_6") == V("Delta_rej_E4")),
 ("E5 == C(10,6)", V("Delta_y_lt11") == V("C10_6") == V("Delta_rej_E5")),
 ("E6 enum == inclusion-exclusion", V("Delta_rej_E6") == V("E6_rej_by_inclusion_exclusion")),
 ("E7 enum == DP", V("Delta_pass_E7") == V("Delta_pass_E7_by_subset_sum_DP") and V("Delta_rej_E7") == V("rowsum_lt41_count") + V("rowsum_gt182_count")),
 ("E7 mirror", V("rowsum_gt182_count") == V("rowsum_lt46_count")),
 ("D_eff + rej == |D|", V("D_eff") + V("D_eff_rej") == V("D_size_formula")),
 ("Delta_eff + rej == |Delta|", V("Delta_eff") + V("Delta_eff_rej") == V("Delta_size")),
 ("S11 pass+fail == n for every filter", all(V(f"S11_pass_{f}") + V(f"S11_fail_{f}") == V("n_S11") for f in ["Phi_Axiomatic", "E1", "E2", "E3_R_ge_Abc", "E4", "E5", "E6", "E7", "Phi_Total"])),
 ("failing rows list length == fail count", len(V("S11_failing_rows")) == V("S11_fail_Phi_Total")),
 ("Abc counts consistent", [V("core:S11_Abc_counts")[str(a)] for a in range(1, 8)] == V("Mabc_col_sums") == [V("Abc_counts")[str(a)] for a in range(1, 8)]),
 ("perturb stay+leave == total", V("perturb_stay") + V("perturb_leave") == V("perturb_total") == 12 * V("n_S11")),
 ("39-x count == C(36,6)", V("Delta_39-x_stays_in_range") == V("C36_6")),
 ("dual rank corrected holds on all Delta", V("dual_rank_corrected_colex(mux x)==C-1-lex(x)_holds") == V("Delta_size") == V("dual_rank_symmetric_lex(mux x)==C-1-colex(x)_holds")),
 ("JI count of D == JI(Delta) + 6", V("D_join_irreducibles") == V("Delta_join_irreducibles") + 6),
 ("singular values count", len(V("Minc_singular_values_50_desc")) == 37),
 ("Gram trace == 6 n_S11", V("Gram_trace") == 6 * V("n_S11")),
 ("segments rows sum == total", V("segments_rows_sum") == V("rows_total")),
 ("crosscheck mismatches == 0", V("crosscheck_mismatches") == 0),
]
for nm, ok in C:
    if not ok: errs.append(f"consistency failed: {nm}")
print(f"marked values: {len(marks)} ; quotes: {len(quotes)} ; consistency constraints: {len(C)}")
print(f"errors: {len(errs)}")
for e in errs: print("  ", e)
sys.exit(1 if errs else 0)
