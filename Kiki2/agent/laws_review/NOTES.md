# notes (working)
## 06_LAWS (Kim2 robot/06_LAWS_DEFINITIONS_S.md blob bf260c5546; older a565641e9f on titi2/kill1/upbeat/charming)
- 17 laws, 6 families: Z1-4, M1-4, S1-5, Y1-2, A1, D1. S=(T,r,{Ω_r},M,S,A1,Γ). Γ explicit form NOT determined (§10.1).
- §10.8 N18: "free start no machine k<=16; k<=13 DRAT; 14-17 solver only; v0 k=17 interrupted 1200s, rerun stopped 20:05" -> check vs t2_c1d (v2 K=17 UNSAT 1163s) - 06 says 14-17 solver only but also says no machine k<=16 only (does not claim 17). consistent-ish.
- §10.5/10.8 MDL: k=17,|Σ|=15 -> 1758 bits; k=18 1884; k>=19 exceeds. Formula k|Σ|(log2k+log2 7)+? . With |Σ|=16 (Tomi2 v0) k=18 -> ~2009 >2000?? CHECK a3_mdl.
- §10.5 log2|Ω_S11|=23.9505, 41,698 bits/1741 trans; C alone 4,888.
- §10.6 candidate formula x_{n+1} (owner): I_j branch / argextr Psi_Theta; status "candidate, not tested"; no closed form for I_j, Ψ_Θ weights w_k, λ not fixed; P9: rank mod K vs z mod K typo.
- §10.4 refuted map families 1-9 (DEFINITIONS §10); not tested: nonaffine homs, general group action, epimorphism of whole state, inter-regime maps.
- §5.5 M4: S9 C<=x5 (549/549), S10/S11 C<=x4. §5.3a holes table all regimes. x6 holes {12,14} S11.
- §5.6 |Ω_S11|=16,211,398; D=16,273,488; ImΦ 10,898,616.
- §6.8 z onto only in type II (claimed proved here, not in repo).
- §6.13 μ symmetry of D not Ω (counterexample).
- §3.2 φ canonical t mod 7 (Sun=0); (t-5) mod 7 wrong 0/4558.
- §3.4 Thursday records not limited to S9-S11 (42 in S1-S8) - correction.
- §3.9 class adjacency rule vs comp1 (33 records differ, 22 in S11); 06_records_full = comp1.
- §3.10 Bas1-3 anchored to Tuesday week [open]; week anchored Tue vs Sat differs 1561/1748.
- §9.2 A1a/A1b; Jan-1 classification open.
- §9.3 S11 8 memory blocks, sizes 1,1,48,80,82,191,345,1001; 1741 in-block.
- §11 P128 79 vertices 128 facets; Aut=id; SNF index 1, no modular conservation beyond S4.
- §11.1 "d_P not run"; graphs with 7 cross-block edges need recompute (T1).
- §12 summary table; §13 AUDIT_77: 55 invalid / 6 partial / 16 valid of 77 files; 5 core error cats (time blindness 137 findings/60 files; regime mix 1; Markov/no reset 63/55; C detached 66/53; static as Θ 3/3).
- §13.5 cheap fixes ג.0 1-5; P11 says NOT performed: face transition graph SCC on 1741, base graph, Q5/6/9 per block, H/C/E without reset transitions.
- §14 errata E1-E23 (incl E14 Mealy reset h>=7 OK; E6 16 blocks wrong in S11 -> 8).
- §15 open P1-P15: P9 rank-vs-z excludes 2 real records (id 2580, 3671) - verify; P14 Fac4 'C<=x4' contradicts f1_f4 (no D state violates); P15 F0=16,222,857 lacks x6 holes and uses comp1 classes; P7 formulas missing from paste; P13 link removed.
- §16.1 '5,198 simplices placing' UNVERIFIED (no source). 1,669/1,748 d_P only from HTML export.
- §10.8 E8 / Tomi1 per_segment_reset ignores 15 breaks.
- 05_mealy blocks = empty slot (E9/I2): S5 2 blocks, S7 3 instead of 1,2 -> my tree's angel33 limit reset results use wrong block def outside S11!
## SMF (Mor99 33479fe angel33/formal_map/SYSTEM_MAP_FORMAL.md, 1041 lines; deleted from titi2 at 4470898 -> copies branch titi2/angel33/...)
- §1-10 laws as given. Diffs vs 06: z claimed "1-1 and onto" (06: onto only type II); def 2.3 Thursday only S9-S11 (06: corrected, 42 in S1-S8); def 2.6 = comp1 (06: adjacency canonical); M2 lacks S2 row, x6 holes, C holes; def 9.1 beg(n) after "last reset event per AP1" (literal includes week -> I3/E22); φ def 2.1 Mon=0 (06 Sun=0).
- §19.9: Hopcroft/Moore DFA minimization NEVER run anywhere; minimal machine always via SAT or bounds. B13 link broken: path has backticks `B13`.json.
- §19.6 Markov partition not found; §19.8 de Bruijn not built (only Rauzy); §19.10 no group presentation (all Aut trivial or Z2).
- Not in my tree: step1749_analysis/11_transducer (sliding window transducer, train<1500 test), investigation6 t_stage2 2.8 Mealy clock-driven, investigation8_v6 pigeonhole (307 cases), AX3-NESTED no dead ends (analysis_scripts/PASS.md:74), A3_report no cycle L<=1748, T1B.
- SMF §17: 29 structural checks ran on SUBSAMPLE of 328 S11 records (not 1749). Rowmotion/Promotion/Dih37 0/1748 refuted; F_p linear refuted. "closing fronts" claims all explained.
- SMF §18: C pair matrix 49/49 nonzero (>=23 each), entropy ln7 -> no forbidden words in C (positive: C pairs unconstrained). h: 26 of 100 pairs occur; 5->5 never; each h>=7 followed by short (computed across reset edges!). 123 min forbidden words: 1 forced by Z1 ('121'), 122 not. Bas r1-r3: 6 forbidden triples of 27 (Bas uses Tuesday-anchored week; 06 P4 open). Δg steps all distinct; none in interior of step polytope per Bas class.
## robot/automata 10-14 (Mor efff515 2026-12-03 16:49, deleted commit; restored Kim Kiki2/restore/Titi_efff515)
- 13.3 clique within AP1: v0 411 (421,488 incompatible pairs), v2 canon 408 (419,702), v2 comp1 411 (420,480). 411 positions all nominal Sat->Tue. MDL 75,561 bits (x38 L_max).
- A-6 L_max by alphabet: |Σ|15 k<=18; v0 16 -> 17 (1875; free 1904); v2 17 -> 17 (1993), free 16 (k17 = 2021); T4 22/23 -> 13. A-7 v0 K=17 decided by clique.
- Decision ה-1 required from owner: C003 'state resets' = ι(ρ_beg) free start (recommended) vs single q0 (refuted). PENDING.
- I7 conventions A vs B for first record of block; I8 reset ignores ρ_beg.
- TA9: all DRATs in repo before efff515 were no-reset formulas.
- 13.5 G007 counters per block: 245 recurring contexts, 223 contradictory for C_{n+1}. 11_transducer: rerun or reject (pending).
- 13.6 OPEN: machine reading state x_n or H_n statistics -> clique does not apply; test = MDL + circular shifts.
## GAP 06 (Kim2, 2026-12-03 20:17-22:17, AFTER efff515) vs automata synthesis:
- 06 has no 411/408 clique at all (grep 0). 06 §10.8 says "k>=19 exceeds L_max" and "rerun k=17 free start permitted", vs A-6 (v2 free closes at 16; v0 at 17) and A-7 (K=17 decided).
- 06 does not list decision ה-1 among P1-P15.
- 5062a24 (scoping N17/06_hidden 'with this input' -> not refutation of A1) REVERTED by owner 7527854: refutation is input-relative but text states it absolutely.
## DEFINITIONS_KIM2.md (Mor Kim/Kim2/Kim3, 73d6173 2026-12-10)
- External sources [A] combinatorial dyn sys on finite T0 spaces (Mrozek-type), [B] functional graphs over finite fields.
- §4.5 'multivalued, proof from raw data': only ONE repeated state in whole data within regime: S3 ((4,7,19,28,31,32),18) at 1981-12-22 id8151 and 1981-12-29 id8152 (CONSECUTIVE IDENTICAL). DOC ERROR: displays '1981-12-29 id 8152 -> ((4,7,12,15,27,29),21)' but raw: that state is 1982-01-05 id 8201. Second continuation crosses 1 January (P1 open: A1a or A1b). Under DN1 (history) the two continuations have different H -> not a contradiction to Θ; only to Markov f. Possible transcription duplicate - never checked.
- S9/S10: 548/549 x distinct but (x,C) all distinct -> no repeated state.
- CONTRADICTION Ω definition: DEF_KIM2 L2 Ω_r = D_r∩M4 = 16,263,286; M2 is 'sample envelope - forbidden to call Ω' (E_r=16,211,398). 06 §5.6 calls 16,211,398 Ω_S11 and §10.5 uses it for log2|Ω|. Also DEF_KIM2 M1 is theorem from L0 (not axiom) vs 06 [נקבע].
- §6.3 z onto D_r only (consistent with 06 §6.8, contra SMF §5).
- §6a per-regime |Ω| DP table: S2 M1∧M2 |X|=100, |Ω|=800 (sample of 3).
- §7 topology T0 not chosen -> [A §3.6+] unusable. 7.1: Π exists, missing = selection functional Ψ_Θ (single-valuedness).
- §14: Π (multivalued) explicit from 4_time_layer_v6 §4.10: 118 integer hyperplanes, 4 cones (20/28/7/7 ineq), 217 exclusions; 'actual successor always among candidates' (on ImΦ, incl 7 reset transitions; 06 P11 recompute not done).
- §14.4(4) CLAIM 'single-valued possible only on B×Ω' with b=(φn,φn+1,floor(h/7)): S3 pair 12-22->12-29 and 12-29->01-05 both Tue->Tue h=7 -> SAME b -> also multivalued on B×Ω. Only history (H_n) or Jan-1 reset (P1) separates. VERIFY classes/hd.
- §15.2 transition digraph per regime acyclic except S3 loop; computed over cross-block edges too.
- §15.3-15.5 Alexandrov topology from the single observed chain: 'exactly 1 critical multivector per regime' - tautological consequence of chain order on data path.
- §13 open: Φ(Ω_r) not computed; D_eff thresholds x1<=23 vs 24 undecided; polysemy_assignments.tsv missing; 45 components of TASK_SPEC §4י not recomputed.
## LAWS_SEPARATION.md (Mor99 titi2 angel33/laws_separation, deleted from titi2 4470898, in copies)
- G1-G15 structural, D1-D7 clock dynamic laws FOUND (deterministic: t, φ, h decomposition, id). State (x,C): NO dynamic law in any tested family (GF(p) 11 primes, permutations T_{..}, affine C mod K, f(C,h,slot), g perm 4542/4547, affine g 23/23 blocks; y≡at+b mod M; F(N_A,t mod m) m 2..2000).
- G8 symmetry [proved] incl Ω -> 06 shows μ not symmetry of Ω (counterexample). G9 z onto -> wrong type I. G11 Thursday S9-S11 only -> wrong (06: 42 in S4-S8). G12 197 replaced/198 added = comp1.
- overlap |x_n∩x_{n+1}|: 0:1488, 1:2020, 2:836, 3:190, 4:12, 5 never, 6 once (S3 dup). 'count not law'. CHECK vs random expectation.
- G1 exception 1983-04-19 T=34 before y=33 (raw order). G13 Z3 fails in S1-S5 in every version.
- tested 'in every block with reset' too.
## angel33 limit laws/rules (titi2; Mor branch_docs/Mor99/titi2/angel33/limit)
- laws_summary: candidate dynamic laws tested per regime WITH decoupled-pair control: 'x_{n+1}!=x_n' holds but also on decoupled pairs = population property (not dynamic). C_{n+1}!=C_n fails (S11 232); C_{n+1}∉x_n fails 292; no 2 consecutive shifted fails 261; off-slot followed by on-slot fails 4; |∩|<=3 fails 8.
- rules_summary: class tie-break: nearest slot tie->p gives 199 added, tie->q 197; ambiguous class weeks 2 in S11 (ids 3323-25, 3369-71). id jump 9539->9541 within 1995.
- 02b: festival evenings: S1-S5 records ON festival evenings (5,0,14,5,2) -> Z3 fails S1-S5; S6-S11 0 (S11: 38 forbidden nominal slots, 36 shifted, 2 left empty).
- 01_system_laws: M4 binding-possible records (x4<K): S11 only 6/1749, S10 1/221; S9 x5<K only 1/549 -> M4 type II nearly vacuous evidentially. Type I C∉x 2036/2036 (strong). Raw R column: S9 R>=C 547/549.
## MY VERIFICATION (code/verify_laws.py -> out/verify_laws_out.txt)
- M4 type II: S11 C<=x4 binding-possible 6 records, expected violations if C independent 1.43, observed 0 (P~0.24) => NOT evidence. S10 0.12; S9 C<=x5 0.30. S9 C<=x4: expected 2.50 observed 2 (consistent w/ no constraint). M4 type II was fitted as 'first always-bounding k' (p2 2B) - post hoc.
- M4 type I C∉x: expected 287.8 collisions, observed 0 => strong real constraint.
- overlap distribution ~ hypergeometric: 1488/1542, 2020/1973, 836/862, 190/157 (+), 12/11.9, 5: 0/0.31 => 'overlap 5 never' NOT a law.
- C repeats ~ 1/K (S11 232 vs 249.7).
- P9 confirmed (ids 2580, 3671).
- S3 dup: both continuations Tue->Tue h=7 same b; 2nd crosses year (P1). Only repeated state in all 4558.
- MDL table reproduces A-6 numbers; 06 §10.5 numbers valid only for |Σ|=15. 411: 75,561 bits (|Σ|16).
## SYSTEM_LAWS_READING.md (Mor branch_docs/Mor/statistical-order-file-y5yu17, 0b19be8 2026-12-02) "working assumption: laws accepted as fact"
- ח1-ח8 (S11 only). ח4 'R > ABC' strict: VIOLATED by 2 S11 records (C==x4: 2011-08-30 id2285 C=5; 2021-04-12 id3337 C=7) [my check]. 06 uses C<=x4 (correct).
- ח5 envelope (Q<=23 window 328 or Q<=24 S11 etc.) declared LAW -> gaps 'disappear' by fiat (sample->axiom; DEF_KIM2 rule 6.2 forbids). Owner decision pending: which envelope; 6 exceptional S11 rows (F018).
- 'memory k=3 as you assumed (S010)' = assumption; conflicts DN1 (whole block history) and 04_maps k*=8.
- '232 off-slot records are holiday shifts (ח7)': 02b shows only 38 S11 nominal slots on festival evenings (36 shifted) -> >=194 off-slot records NOT festival-explained.
- 9 regimes R1-R9 naming vs 11 segments S1-S11 (9 distinct (N_A,K) pairs).
- 963/1273 units (76%) tied to a law; 310 not.
## 19_LAWS_TAXONOMY.md (serene-meitner unified_units)
- III.1 'R>=C strongest empirical law' -> my test: expected 1.43 violations under independence -> weak evidence. III.4 holes (tail values), III.5 all distinct (population property per laws_summary control).
- IV.6 'breaks >=7: 5 (39,33,21,9,11)' -> misses the two h=7 breaks (2020-05-02, 2025-06-28) -> GAPS=5 error (TA2) propagated; 06: 7 breaks.
- IV.2 classes 1517/144/88 = comp1 (non-canonical).
- V.1 Thursday rule unknown (16 in 2012, 0 in 2013-2016, 12-17/yr from 2017). V.2 22 of 68 non-Thursday shifts without nearby festival. V.4 PRNG skew product not tested as whole mechanism.
- VI.2 freezes ΔC=0 (232) vs off-slot (232): only 22 shared indices.
## LAW_DEFINITION.md (festive-brown s11_alphabet): law = synthetic, non-constant invariant, best-system criterion. Two synthetic candidates undecided: 'none of 7 vertices appears' (V6), 'five (C,φ) cells empty' (V3) -> criterion never applied. TEST: expected empty cells under independence.
## kim2_code the_rule.out / reset_switch_rule.out (Mor live Kim)
- POSITIVE: A1a threshold = 2*7/|Slot(r)| (14 one slot, 7 two slots), 15 breaks + 10 switches = 26 blocks; S11 blocks match corpus. Time-only rule functional (67 input classes, each single output).
- Regime switching: NO rule predicts switch dates (gaps 0.06-10 yrs, no modulus <=2000, Hebrew dates of first records no pattern); exogenous. 9 distinct (N_A,K) for 11 regimes.
- A1b week anchor 'disputed' Tue vs Sat (06 says canonical Sat).
## LOCKED_RULE.json (Mor99 Titi final_decisions/calibration): circular-shift calibration of Θ constraints, '(status) calibration AFTER observed constraints known; prospective confirmation remains open'. 06 §10.6: Θ constraints (217 excl, 4 cones, 2 sep) do NOT pass structural baseline.
## d10_law_with_exceptions (dazzling-edison simplx): affine / degree-2 laws mod 37 on S11 with criterion (iii) beat constant: only target w (clock bit) is LAW WITH EXCEPTIONS (affine 1285/1748, deg2 1472/1748); s0..s5, C: none. Criterion (i)+(ii) alone shown insufficient.
## A3_one_vector_law (festive-brown): clock σ: h'=7-h holds 1103/1331 leaving {3,4}; C' linear over F7 (global and per clock branch): inconsistent; longest consistent prefix 8-9 = #unknowns.
## V20 fibre laws: no polynomial relation deg<=2 on (m0..m6,j) -- population '2204 transitions in SYS' (not 1748; mixed regimes?)
## investigation3 i4_rules (Mor live): 56 projections x 30 rules x 2 codes = 3360; time carries information in NONE (max gain -17.5 bits, b17); planted rules V1 detected (control). Whole S11 sequence (cross-block).
## step1749 out_T3_rules (fix-dynamic lbkkhg): 30 extremal-selection rules (argmin/argmax of L1/L2/Linf dist in m to x_t, x_t-1, x_t-2; overlap; z/rank diffs): exact successor 0/1746 (train 0/1398, test 0/348); true successor median rank ~7-8M of ~16M both directions = chance. => PARTIAL TEST of owner's candidate formula extr branch (short memory, full space) - 06 §10.6 says 'not tested'. Superseded mask-bug version exists.
## NEW (not in my tree): quotient automata (Mor99 titi2 d053f9a 2026-12-02, angel33/claude/code/algebraic_maps.py, out/algebraic_maps.json; copy Mor branch_docs/Mor99/titi2/angel33/claude/out/): every partition of C values as Q, input (φ_{n+1},cls_{n+1}): S9 115,973 partitions 0 deterministic; S10 4,138 0; S11 875 0 (0 better than all shifts). Contraction impossible all regimes; monotone lattice.
- Archive titles NOT in filename inventory but law/automata relevant: titi2 0017-0020 'Reset tests: does time reset the state (x,C)', v2, 'Reset protocol r3 conditional independence permutation'; Titi 0017 'Rerun Mealy k=17 no time limit'; titi2 0009 'Mark limit runs interrupted by machine restart'; 0056 'Control run lag 400 interrupted'.
## Reset tests (Mor99 titi2 angel33/reset r1/r2/r3, unmerged-archive patches 0017-0020 2026-12-01; files in copies titi2/angel33/reset)
- r1 TEST1 reset to one fixed state per input (φ,h): G (breaks) REFUTED 2 groups, Y (Jan1) REFUTED 5, W (week) REFUTED 44/69; B (regime) not refutable (no group with 2 points).
- r3 CI permutation: in 'none' (ordinary transitions) NO dependence S_n->S_{n+1} either (all holm 1.0; dCor 0.014). W: all holm 1.0; power z_expected 'LOW'. 03_RESET_REVIEW line 113: power reference structurally wrong (no effect in none); line 142: once (regime,φ,h) fixed no statistical dependence at all.
=> AP1/A1a memory reset has NO empirical anchor: there is no detectable memory to reset. 06 §3.12 cites only 'W identical in all 10 metrics holm=1' (omits that 'none' is also null). The reverted 5062a24 tried to add 'non-rejection is not identity' - owner rejected.
## archive 0048 (upbeat-archimedes/kill1/titi2, 2026-12-06) 18_SUMMARY_EPISTEMIC read: owner's three laws (time; 6 coords increasing; C 1..7) verified on raw; 'not refuted: Mealy 18<=k<=26 (T4 MDL)' -> superseded for v0/v2 inputs by clique 411 (efff515 Dec 3) but 18_SUMMARY written later doesn't know; 'exactly 5 gaps' again (TA2). Holiday rule: 22/68 non-Thursday shifts with no nearby holiday; no Thursday 2013-2016.
