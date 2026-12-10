"""Single source of truth for the work contract (spec v2).
Emits spec_v2.json (machine-readable) and SPEC_v2_CHECKS.md (per-check appendix).
Usage: python3 -I build_spec.py
"""
import json, hashlib

# ---------------- global parameters (each needs explicit approval before freeze) ----------------
PARAMS = {
 "k_alpha_bits": {"value": 10, "status": "PROPOSED",
   "meaning": "evidence threshold: a structural claim needs net gain >= k_alpha bits after log2 R; "
              "counting bound: at most 2^-10 of all sequences in D^n reach it under any one fixed code"},
 "M_max_modulus_days": {"value": 371, "status": "PROPOSED", "meaning": "largest m in d mod m (53 weeks)"},
 "k_max_memory": {"value": 3, "status": "PROPOSED", "meaning": "largest context order for prequential context codes"},
 "q_max_states": {"value": None, "status": "BLOCKED-APPROVAL", "meaning": "largest number of states for autonomous FSM class; set only after G10 feasibility table"},
 "calibration_levels": {"value": [1.0, 0.75, 0.5, 0.25, 0.10], "status": "PROPOSED", "meaning": "share of records carrying the planted rule"},
 "freeze_date": {"value": None, "status": "BLOCKED-APPROVAL", "meaning": "spec freeze date; records after it form the prospective set (G11)"},
 "D0_datasheet": {"value": None, "status": "BLOCKED-D0", "meaning": "what Q..y, Abc, date, id represent; generation/recording; measurement scale per variable; known regime changes"},
 "human_reviewer": {"value": None, "status": "BLOCKED-APPROVAL", "meaning": "named statistician who reviews spec and report"},
}

REQUIRED = ["id","layer","scope","question","claim_type","method","reference","decision_rule","R",
            "G2_group","severity","direction","mutant","calibration","outputs","depends_on","status",
            "consensus","why_needed"]

def C(**k):
    base = dict(scope="S11 (1,749, chronological, d = Rata Die)", R="1 (no selection)",
                G2_group="n/a (fact about the file)", severity="n/a", direction="n/a",
                mutant="corrupt one input value; check must FAIL", calibration="n/a (exact fact)",
                depends_on=[], status="READY", consensus="R10, R11, R12")
    base.update(k)
    base.setdefault("outputs", f"outputs/{base['id']}.json + claim card {base['id']}")
    return base

CHECKS = [
# ---------------- Layer 0: data contract ----------------
C(id="L0.1", layer=0, scope="full file (4,558)", question="Is the input the frozen raw file?",
  claim_type="data-contract", method="sha256 of raw/jspreadsheet.xlsx; abort if it differs from the frozen value",
  reference="frozen sha256 92ef2eb4...4c3a", decision_rule="exact equality", outputs="manifest line",
  mutant="flip one byte in a copy; run must abort", consensus="R11 (FAIR, ACM badging)",
  why_needed="every number must trace to one input"),
C(id="L0.2", layer=0, scope="full file (4,558)", question="Parse all rows: 9 columns, integer values, all dates parse (mixed formats)",
  claim_type="data-contract", method="explicit parser; count rows, nulls, types; no silent coercion",
  reference="4,558 rows expected from the file itself", decision_rule="0 nulls, 0 parse failures, else abort",
  outputs="parse_report.json", consensus="R11, R12", why_needed="parsing errors silently change every result"),
C(id="L0.3", layer=0, scope="full file (4,558)", question="Duplicate dates or ids?", claim_type="data-contract",
  method="exact counts", reference="0", decision_rule="report count; any duplicate stops the run until resolved by the owner",
  outputs="dup_report.json", depends_on=["L0.2"], consensus="R10, R11", why_needed="duplicates break the time axis"),
C(id="L0.4", layer=0, scope="full file (4,558)", question="Is every row strictly increasing Q<W<E<R<T<y?",
  claim_type="data-contract", method="exact check per row; list every violating row (expected: 1983-04-19)",
  reference="0 violations", decision_rule="report every violation verbatim; never sort silently; handling decided by owner and written into D0",
  outputs="unsorted_rows.csv", depends_on=["L0.2"], consensus="R10, R11 (data provenance)",
  why_needed="branch 2 sorted silently (C10)"),
C(id="L0.5", layer=0, scope="full file (4,558)", question="Time axis = Rata Die; dates strictly increasing after chronological ordering",
  claim_type="data-contract", method="RD = days since 0001-01-01 + 1 (Reingold & Dershowitz); assert strictly increasing",
  reference="strict monotonicity", decision_rule="assert; abort on failure", outputs="rd column in canonical table",
  depends_on=["L0.2","L0.3"], consensus="R9 (time direction)", why_needed="row index is not time (REV, 26 checks)"),
C(id="L0.6", layer=0, question="Gap word in days", claim_type="description",
  method="differences of RD; full histogram and the ordered word", reference="none (description)",
  decision_rule="none: description only", outputs="gap_word.txt, gap_hist.json", depends_on=["L0.5","L0.8"],
  consensus="R10", why_needed="time as data (layer 3)"),
C(id="L0.7", layer=0, scope="full file (4,558)", question="One regime partition S1..S11, boundaries as intervals",
  claim_type="data-contract",
  method="primary: documented changes from D0. Fallback (only if D0 has none): signature per record = (largest value admissible in Q..y, largest Abc, Abc disjoint from Q..y); "
         "boundary = interval from last record compatible with old signature to first record incompatible with it",
  reference="D0", decision_rule="exactly one partition for the whole project; every boundary reported as an interval",
  G2_group="n/a", depends_on=["L0.4","L0.5"], status="BLOCKED-D0", consensus="R10 (internal validity), R1",
  why_needed="branch 2 used three contradicting partitions"),
C(id="L0.8", layer=0, question="S11 = last maximal run of records with Abc <= 7",
  claim_type="data-contract", method="scan backward from the last record while Abc <= 7",
  reference="definition (model-free)", decision_rule="report n, first and last date; expected 1,749, 2011-03-05..2026-11-07 (verified in REPORT_v2 [0])",
  outputs="S11.csv + sha256", depends_on=["L0.5"], consensus="R10", why_needed="the scope of every primary claim"),
C(id="L0.9", layer=0, scope="all outputs", question="Manifest: every output has sha256, producing script, input sha",
  claim_type="data-contract", method="make all regenerates everything; manifest diff", reference="previous manifest",
  decision_rule="byte-identical rerun", outputs="MANIFEST.sha256", depends_on=["L0.1"],
  consensus="R11 (ACM 'Results Reproduced')", why_needed="no pasted output without code (G9)"),

# ---------------- Layer 1: the space (theorems; exhaustive verification) ----------------
C(id="L1.1", layer=1, scope="D = Delta x K", question="|Delta| = C(37,6) = 2,324,784; |D| = 7 C(37,6) = 16,273,488",
  claim_type="theorem", method="closed form + exhaustive enumeration", reference="binomial theorem",
  decision_rule="enumeration equals closed form", mutant="enumerate C(36,6); must FAIL", outputs="L1_space.json",
  consensus="R6 (universal claim by full enumeration)", why_needed="baseline code L0 = n log2|D|"),
C(id="L1.2", layer=1, scope="D", question="Gap map, incidence map, colex rank, lex rank are bijections",
  claim_type="theorem", method="exhaustive: image size and inverse round-trip on all of Delta",
  reference="Knuth TAOCP 4A (combinatorial number system)", decision_rule="image size = |Delta| and round trip exact",
  mutant="off-by-one in rank; must FAIL", depends_on=["L1.1"], consensus="R6", why_needed="z is an address only"),
C(id="L1.3", layer=1, scope="D", question="(Delta, componentwise <=) is isomorphic to J([6]x[31]); rank x -> sum(x_i - i); height 186",
  claim_type="theorem", method="cite Stanley EC1 ch.3; verify rank function and covering relation exhaustively",
  reference="Stanley 2012, EC1 ch.3", decision_rule="exhaustive agreement", depends_on=["L1.1"],
  consensus="R6", why_needed="lattice metrics in layer 3"),
C(id="L1.4", layer=1, scope="D", question="Moebius function: mu(I,J) = (-1)^|J\\I| if [I,J] boolean, else 0",
  claim_type="theorem", method="cite theorem for distributive lattices; exhaustive verification on every interval of small analogues J([a]x[b]), a<=3, b<=5 (all intervals), not on samples",
  reference="Stanley 2012, EC1 ch.3", decision_rule="theorem + exhaustive analogue agreement",
  depends_on=["L1.3"], consensus="R6 (no sampling, SAMPLE 9)", why_needed="branch 2 gave three different sampled answers"),
C(id="L1.5", layer=1, scope="D", question="Aut(Delta) trivial; Aut and anti-Aut of the product order Delta x K = {id, mu_x x mu_K} = Z2",
  claim_type="theorem", method="proof via J(P disjoint-union C6) (REPORT_v2, item 5); brute force on analogue",
  reference="Birkhoff duality; REPORT_v2 [8]", decision_rule="proof + analogue count 1 aut, 1 anti-aut",
  mutant="claim Z2xZ2 must be refuted by id x mu_K counterexample", depends_on=["L1.3"],
  consensus="R6", why_needed="correct statement replaces the false Z2xZ2"),
C(id="L1.6", layer=1, scope="D", question="Ehrhart: lattice points L(t) = C(t+6,6); L(31) = C(37,6). Continuous volume 31^6/6! is NOT a size of the system",
  claim_type="theorem", method="cite + exhaustive count for t = 0..31", reference="Beck & Robins 2015",
  decision_rule="exact agreement for every t", depends_on=["L1.2"], consensus="R6", why_needed="replaces the volume claim"),
C(id="L1.7", layer=1, scope="D and D x D", question="Counting references used later, all exact",
  claim_type="counting-reference",
  method="(a) marginal of each x_k and each gap g_k over Delta by enumeration; (b) row sum distribution; "
         "(c) overlap: #{(x,y): |x cap y| = j} = C(37,6) C(6,j) C(31,6-j) closed form; "
         "(d) lattice L1 distance distribution over Delta x Delta by dynamic programming over coordinates (not by enumerating 5.4e12 pairs); "
         "(e) share of D with a in x = 6/37 by enumeration",
  reference="enumeration / closed form", decision_rule="closed form equals enumeration where both exist; DP verified against brute force on analogue Delta(12,4)",
  mutant="drop one term in DP; analogue check must FAIL", depends_on=["L1.1"],
  consensus="R7 (explicit discrete reference), K5", why_needed="every later comparison needs an exact reference"),
C(id="L1.8", layer=1, scope="D", question="Identity appendix: every row-wise predicate with N_viol(D) = 0 (e.g. sum of gaps = 36, D1-D11, G1-G3 of branch 2)",
  claim_type="identity", method="N_viol(P) = #{(x,a) in D : not P} by full enumeration; N_viol = 0 -> appendix with short proof",
  reference="full enumeration", decision_rule="N_viol = 0 -> identity, never counted as a finding",
  mutant="predicate with one strict inequality loosened must give N_viol > 0", depends_on=["L1.1"],
  consensus="R4 (TAUT 349)", why_needed="tautologies were reported as findings"),

# ---------------- Layer 2: S11 as a set ----------------
C(id="L2.1", layer=2, question="Every S11 record lies in D", claim_type="fact",
  method="exact membership test", reference="D", decision_rule="count of non-members (expected 0)",
  severity="falsifiable: any non-member breaks it", depends_on=["L0.8","L1.1"], consensus="R10",
  why_needed="precondition for every code on D"),
C(id="L2.2", layer=2, question="E1: no repeated record (x,a) in S11", claim_type="fact",
  method="exact count of repeats of x and of (x,a)", reference="counting share: none needed for the fact itself",
  decision_rule="report counts; fact, not law", severity="falsifiable", depends_on=["L2.1"],
  consensus="R4", why_needed="the only E-rule that is a plain fact"),
C(id="L2.3", layer=2, question="E2-E7: violation count, counting reference, severity, one-sided code, direction",
  claim_type="candidate-law", method="for each rule P: k = violations in S11; expected share n|D\\D_P|/|D|; one-sided code (gain credited only if k/n < |D\\D_P|/|D|)",
  reference="exact share of D\\D_P in D (REPORT_v2 [3])",
  decision_rule="law iff direction = deficit AND net gain >= k_alpha after log2 R; else 'description of observed range'",
  R="declared per rule BEFORE rerun and including every variant tried in earlier branches", G2_group="from D0 (E4,E5,E7 depend on value labels)",
  severity="|D\\D_P|/|D| reported (0.009%..0.19%)", direction="deficit / excess / none",
  mutant="two-sided code variant must be rejected by the checker", calibration="G8 with a rule NOT holding in S11",
  depends_on=["L2.1","L1.7"], status="BLOCKED-D0", consensus="R4, R7, R8, R5",
  why_needed="branch 2 marked them PASS; the old protocol's code rewarded violations"),
C(id="L2.4", layer=2, question="Marginals of x_k, gaps g_k, row sum, vs exact counting marginals",
  claim_type="candidate-structure", method="code length of S11 under the per-coordinate marginal code with parameters coded (two-part) or prequential KT, vs L0",
  reference="L1.7(a,b)", decision_rule="structure iff net gain >= k_alpha after log2 R; otherwise description",
  R="number of marginal families declared (x_k, g_k, sum) x code variants", G2_group="from D0",
  severity="n/a", direction="reported (which values over/under-represented)", mutant="planted marginal shift must be found (G8)",
  calibration="G8 levels", depends_on=["L1.7"], status="BLOCKED-D0", consensus="R7, R8; replaces SORT 34 and STAT on marginals",
  why_needed="correlations of sorted coordinates measure the sorting"),
C(id="L2.5", layer=2, question="t-coverage (t = 2,3,4) of S11", claim_type="description",
  method="exact counts of covered t-subsets; Schoenheim bound shown for context only", reference="none for a decision",
  decision_rule="none: description (no decision rule exists for this question)", outputs="coverage.json",
  depends_on=["L2.1"], consensus="R10", why_needed="REPORT_v2 item 31"),
C(id="L2.6", layer=2, question="Coupling: rows with Abc in x (294) vs counting share 6/37 (n*6/37 = 283.6)",
  claim_type="candidate-structure", method="one-sided/two-sided two-part code on the indicator, declared before run",
  reference="L1.7(e)", decision_rule="net gain >= k_alpha after log2 R", R="1 if declared now",
  G2_group="from D0 (requires Abc and Q..y to share labels)", direction="reported", depends_on=["L1.7"],
  status="BLOCKED-D0", consensus="R7, R8", why_needed="replaces 'Abc vs product structure' with a defined rule"),
C(id="L2.7", layer=2, question="Stabilizer of the set of S11 gap vectors under S7; minimal removals for a non-trivial stabilizer",
  claim_type="fact", method="for each of the 5,039 non-identity permutations: largest invariant subset = union of complete orbits; exact",
  reference="exact", decision_rule="report the stabilizer and the minimum removal count", G2_group="S7 acts on gaps g0..g6 (declared)",
  depends_on=["L2.1"], consensus="R6", why_needed="precise version of 'data break S7'"),
C(id="L2.8", layer=2, question="mu-symmetry of the set: |S11 cap mu(S11)|", claim_type="fact", method="exact",
  reference="exact", decision_rule="report count", depends_on=["L2.1","L1.5"], consensus="R6", why_needed="defined symmetry fact"),
C(id="L2.9", layer=2, question="Descriptive tables: frequencies, min, max, means vs exact counting means (E[x_k] = 38k/7)",
  claim_type="description", method="exact", reference="counting mean (labelled as such)", decision_rule="none: description",
  depends_on=["L2.1","L1.7"], consensus="R10", why_needed="DESC 331 kept, without PASS"),

# ---------------- Layer 3: time (S11 chronological) ----------------
C(id="L3.1", layer=3, question="Calendar description: weekdays, gap word, schedule changes", claim_type="description",
  method="exact tables from RD", reference="none", decision_rule="none: description", depends_on=["L0.6"],
  consensus="R9, R10", why_needed="time is the date itself (K3)"),
C(id="L3.2", layer=3, question="Calendar functional rules: Abc_t (and each component feature) = f(d_t mod m), m <= M",
  claim_type="candidate-law", method="two-part code: log2 R + table cost (m log2 7) + exceptions (log2(n+1) + log2 C(n,k) + k log2 6); prequential exact-match counts reported alongside",
  reference="baseline n log2 7 (counting code for Abc)", decision_rule="net gain >= k_alpha after log2 R (governs); prequential matches are descriptive",
  R="M x (number of targets) declared", G2_group="Abc labels: relabelling-invariant (table code)", direction="n/a",
  calibration="G8: plant f(d mod m) for a declared m at each level", depends_on=["L0.5","L1.7"], status="BLOCKED-APPROVAL",
  consensus="R7, R8, R9, R3; replaces chi2/ANOVA (stage1_time, abc_clock)", why_needed="exact calendar question"),
C(id="L3.3", layer=3, question="Exact minimal period of the gap word and of Abc", claim_type="fact",
  method="failure function (Knuth-Morris-Pratt 1977)", reference="exact", decision_rule="report minimal period; a period > n/2 means 'no period'",
  depends_on=["L0.6"], consensus="R6; replaces Fine-Wilf misuse", why_needed="REPORT_v2 item 12"),
C(id="L3.4", layer=3, question="Context (memory-k) codes on Abc and on overlap j_t, k <= k_max",
  claim_type="candidate-structure", method="prequential KT code (universal code; no claim about generation) vs counting code; order selection pays log2 R",
  reference="Abc: n log2 7; overlap: exact reference P(j) = C(6,j)C(31,6-j)/C(37,6). The decomposition log2 C(37,6) = [code j] + log2 C(6,j) + log2 C(31,6-j) makes any gain on j an exact gain on the full x",
  decision_rule="net gain >= k_alpha after log2 R", R="(k_max+1) x targets", G2_group="overlap: invariant under every relabelling of [37]; Abc: invariant",
  direction="n/a", calibration="G8: plant order-k dependence at each level", depends_on=["L1.7"], status="BLOCKED-APPROVAL",
  consensus="R7, R8, R9 (Dawid), R5", why_needed="replaces 'consecutive vs all pairs' p-values (lattice_path)"),
C(id="L3.5", layer=3, question="Affine maps x_{t+1} = a x_t + b over Z_37 acting element-wise on the set (AGL(1,37))",
  claim_type="candidate-law", method="for each (a,b): exact match counts and two-part code of exceptions",
  reference="counting code", decision_rule="net gain >= k_alpha after log2(37*36)", R="37 x 36 = 1,332",
  G2_group="requires labels 1..37 mapped to Z_37 (declared in D0)", calibration="G8", depends_on=["L1.7"],
  status="BLOCKED-D0", consensus="R7, R8", why_needed="defined version of 'affine over GF(37)'"),
C(id="L3.6", layer=3, question="Lattice operations: x_{t+1} = (x_t meet u) join v; x_{t+1} = mu(x_t)",
  claim_type="candidate-law", method="exact match counts; code of exceptions", reference="counting code",
  decision_rule="net gain >= k_alpha after log2 R", R="declared (u,v range) before run", G2_group="order-dependent: from D0",
  calibration="G8", depends_on=["L1.3"], status="BLOCKED-D0", consensus="R7, R8", why_needed="defined lattice class"),
C(id="L3.7", layer=3, question="S7 on gaps: g_{t+1} = sigma(g_t)", claim_type="candidate-law",
  method="exact match counts for each of 5,040 permutations; code of exceptions", reference="counting code",
  decision_rule="net gain >= k_alpha after log2 5040", R="5,040", G2_group="declared action on gaps", calibration="G8",
  depends_on=["L1.2"], status="BLOCKED-D0", consensus="R7, R8", why_needed="defined permutation class"),
C(id="L3.8", layer=3, question="Autonomous finite-state machines, q <= q_max states, output = function of state",
  claim_type="candidate-law", method="G10 feasibility table first (search cost; log2 R vs maximum attainable gain at n = 1,749); run only classes that can pass",
  reference="counting code", decision_rule="net gain >= k_alpha after log2 R", R="number of machines with q states over the declared output alphabet",
  G2_group="output alphabet from D0", calibration="G8", depends_on=["L1.7"], status="BLOCKED-APPROVAL",
  consensus="R7, R8; Gold 1978 (hardness)", why_needed="replaces undefined 'Mealy machines'"),
C(id="L3.9", layer=3, question="Encoding-free transition metrics: overlap, lattice L1, slack L1, Abc difference vs exact references",
  claim_type="candidate-structure", method="code of the metric sequence vs exact reference distribution (L1.7 c,d)",
  reference="L1.7(c,d)", decision_rule="net gain >= k_alpha after log2 R", R="number of metrics x code variants",
  G2_group="overlap: all relabellings; L1: order-dependent (D0)", calibration="G8", depends_on=["L1.7"], status="BLOCKED-D0",
  consensus="R5, R7, R8; replaces ENC 151 (z, dz)", why_needed="z is an address"),
C(id="L3.10", layer=3, question="Linear complexity of Abc over GF(7) (Berlekamp-Massey)", claim_type="candidate-structure",
  method="BM with declared map {1..7} -> GF(7); profile; repeated for all 7! relabellings and reported as a range",
  reference="exact count of sequences with given linear complexity over GF(q) (Gustavson 1976; Niederreiter 1988)",
  decision_rule="code length of the LFSR description vs n log2 7, net gain >= k_alpha", R="7! relabellings x 1",
  G2_group="relabelling-dependent: reported over all 7!", calibration="G8: planted LFSR", depends_on=["L0.8"],
  status="BLOCKED-APPROVAL", consensus="R5, R7, R8", why_needed="replaces Fisher g on index"),
C(id="L3.11", layer=3, question="Ordinal patterns (Bandt-Pompe)", claim_type="excluded",
  method="EXCLUDED: Abc has ties in 95% of windows of length 6 (REPORT_v2 [10]); no tie-free, label-invariant scalar series is defined",
  reference="n/a", decision_rule="n/a", status="EXCLUDED", consensus="R5",
  why_needed="re-admit only if D0 defines a natural tie-free scalar series"),
C(id="L3.12", layer=3, question="Longest chain / antichain in the lattice order along time (Dilworth, Mirsky)",
  claim_type="description", method="exact (patience-type algorithm on the poset)", reference="none for a decision",
  decision_rule="none: description", G2_group="order-dependent (D0)", depends_on=["L1.3"], status="BLOCKED-D0",
  consensus="R10", why_needed="REPORT_v2 item 32"),
C(id="L3.13", layer=3, question="Calibration (G8) for every candidate class L2.3-L2.6, L3.2-L3.10",
  claim_type="calibration", method="plant a declared rule (not holding in S11) in a copy of S11 at each level; run the identical pipeline",
  reference="planted truth", decision_rule="report detection threshold per class; a class with no detection at 100% is reported as blind",
  calibration="itself", depends_on=["L2.3","L3.2","L3.4","L3.5","L3.6","L3.7","L3.8","L3.9","L3.10"],
  status="BLOCKED-APPROVAL", consensus="R3", why_needed="without it 'not found' has no content"),
C(id="L3.14", layer=3, question="Prospective confirmation (G11)", claim_type="confirmation",
  method="every rule found is frozen with sha and tested on records dated after freeze_date",
  reference="frozen rule", decision_rule="pre-declared: rule confirmed iff it keeps net gain >= k_alpha on the prospective set at its pre-declared size",
  depends_on=["L3.13"], status="BLOCKED-APPROVAL", consensus="R1 (secondary-data prereg.), R9",
  why_needed="S11 was already explored; only new records are unseen"),

# ---------------- Layer 4: full data set, regime by regime (never pooled) ----------------
C(id="L4.1", layer=4, scope="each regime S1..S10 separately", question="Per regime: L0.4 facts, membership in its own space D_r, repeats",
  claim_type="fact", method="as L2.1-L2.2 on D_r; D_r defined from D0 (N_A, K, Abc disjoint or not)",
  reference="D_r", decision_rule="exact counts", depends_on=["L0.7"], status="BLOCKED-D0",
  consensus="R10 (no pooling; POOL 245 dropped)", why_needed="full data set without crossing regimes"),
C(id="L4.2", layer=4, scope="each regime separately", question="Per regime descriptive tables (as L2.9, L3.1)",
  claim_type="description", method="exact", reference="counting means on D_r", decision_rule="none: description",
  depends_on=["L4.1"], status="BLOCKED-D0", consensus="R10", why_needed="S2 has 3 records: description only"),
C(id="L4.3", layer=4, scope="regimes with a declared mapping from D", question="Retrospective confirmation of S11 rules on S10, S9",
  claim_type="confirmation", method="only rules whose mapping D -> D_r is declared before looking at S10/S9",
  reference="frozen rule", decision_rule="as L3.14", depends_on=["L3.13","L4.1"], status="BLOCKED-D0",
  consensus="R9, R10", why_needed="REPORT_v2 item 19"),
C(id="L4.4", layer=4, scope="full file", question="Pooled 4,558-row series", claim_type="excluded",
  method="EXCLUDED: crosses regimes with different spaces (acf1 of Abc 0.507 pooled vs 0.055 in S11)",
  reference="n/a", decision_rule="n/a", status="EXCLUDED", consensus="R10", why_needed="POOL 245"),

# ---------------- Layer 5: verification, review, reporting ----------------
C(id="L5.1", layer=5, scope="all claims", question="Claim checker: every claim card has all fields and passed G1-G12",
  claim_type="process", method="automatic; rejects missing field, unfrozen spec sha, literal in result field",
  reference="this spec", decision_rule="0 rejected cards in the final report", depends_on=["L0.9"],
  consensus="R12", why_needed="gates enforced by machine, not by the agent's judgement"),
C(id="L5.2", layer=5, scope="code", question="Unit tests and implementation agreement (former IMPL 128) in CI",
  claim_type="process", method="tests + mutation run: every test has a mutant that fails it", reference="n/a",
  decision_rule="all tests pass; all mutants killed", consensus="R12 (DeMillo et al. 1978)",
  why_needed="unit tests are not findings"),
C(id="L5.3", layer=5, scope="spec and report", question="Blind run + human statistical review", claim_type="process",
  method="executor sees spec and decision rules, not expected values; named statistician reviews spec before run and report after",
  reference="n/a", decision_rule="written review on file", status="BLOCKED-APPROVAL",
  consensus="R2 (MacCoun & Perlmutter 2015); peer review", why_needed="agent review is not independent"),
C(id="L5.4", layer=5, scope="all earlier branches", question="Single corrections register",
  claim_type="process", method="one table: id, original value, corrected value, code, output sha, first place corrected",
  reference="n/a", decision_rule="no duplicate corrections; every earlier claim mapped (disposition_2287.csv)",
  consensus="R11", why_needed="corrections were done four times in branch 2"),
C(id="L5.5", layer=5, scope="report", question="Robustness (multiverse): every claim under all pre-declared code variants and parameter values",
  claim_type="process", method="report the full grid; a claim stands only if it holds across the declared grid",
  reference="Steegen et al. 2016", decision_rule="declared before run", status="BLOCKED-APPROVAL",
  consensus="robustness / multiverse analysis", why_needed="a result tied to one arbitrary choice does not survive review"),
]

for c in CHECKS:
    miss = [k for k in REQUIRED if k not in c]
    assert not miss, (c["id"], miss)

GATES = {
 "G1": "falsifiability: N_viol(P) > 0 over D, plus severity |D\\D_P|/|D|",
 "G2": "invariance under the admissible transformation group derived from D0 (measurement scale)",
 "G3": "S11 chronological, d = Rata Die, dates strictly increasing",
 "G4": "universal claims by proof or full enumeration; D x D by closed form or DP, never by sampling",
 "G5": "declared scope; no series crossing regimes",
 "G6": "decision by code length only: net gain >= k_alpha after log2 R, one-sided for rules, direction reported",
 "G7": "no literal in a result field; every test has a mutant shown to fail it",
 "G8": "calibration with a planted rule that does not hold in the original; detection threshold reported",
 "G9": "provenance: produced by code in the branch from the raw file, sha256 in manifest",
 "G10": "a-priori sensitivity: maximum attainable gain at n vs log2 R computed before running a class",
 "G11": "prospective confirmation on records after freeze_date",
 "G12": "robustness across the pre-declared grid of code variants and parameters",
}

spec = {"version": "2.0-draft", "date": "2026-11-18", "data_sha256": "92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a",
        "params": PARAMS, "gates": GATES, "required_fields": REQUIRED, "checks": CHECKS}
open("spec_v2.json", "w", encoding="utf-8").write(json.dumps(spec, ensure_ascii=False, indent=1))

# ---------------- per-check appendix (generated, so it cannot drift from the json) ----------------
HE = {"id":"מזהה","layer":"שכבה","scope":"היקף","question":"שאלה","claim_type":"סוג טענה","method":"שיטה",
      "reference":"נקודת ייחוס","decision_rule":"כלל הכרעה","R":"R (גודל משפחת החיפוש)","G2_group":"חבורה מותרת (G2)",
      "severity":"חומרה (G1)","direction":"כיוון","mutant":"מוטנט (G7)","calibration":"כיול (G8)","outputs":"פלטים",
      "depends_on":"תלויות","status":"מצב","consensus":"קריטריוני קונצנזוס","why_needed":"למה נדרש"}
lines = ["# נספח א: כרטיס מפרט לכל בדיקה (נוצר אוטומטית מ־spec_v2.json)", "",
         f"מספר בדיקות: {len(CHECKS)}. כל שדה חובה לכל בדיקה: {', '.join(REQUIRED)}.", ""]
from collections import Counter
st = Counter(c["status"] for c in CHECKS)
lines += ["| מצב | מספר |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(st.items())] + [""]
for c in CHECKS:
    lines += [f"## {c['id']}: {c['question']}", "", "| שדה | ערך |", "|---|---|"]
    for k in REQUIRED[1:]:
        v = c.get(k, "")
        v = ", ".join(v) if isinstance(v, list) else str(v)
        lines.append(f"| {HE[k]} | {v.replace('|', '/') or '—'} |")
    lines.append("")
open("SPEC_v2_CHECKS.md", "w", encoding="utf-8").write("\n".join(lines))
print("checks:", len(CHECKS), dict(st))
print("spec_v2.json sha256:", hashlib.sha256(open("spec_v2.json", "rb").read()).hexdigest())
