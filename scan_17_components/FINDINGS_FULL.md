# ממצאי החיפוש בקידוד — דוח מלא

מקור: `lines/LINES.json` (1,605,226 B), נוצר ב-13/12 21:11 ממעבר ripgrep יחיד על 9.5 GB:
כל בלוב בשני המאגרים כולל לא-מקושרים, ועוד 8,718 קבצים שחולצו מארכיונים. 181,192 שורות מועמדות נקראו.

מונים מ-`match_owner.json` — ללא תקרה. שורות מ-`LINES.json` — עד 60 לדפוס, מכאן מסוננות כפילויות.
שני בלובים ש-Claude כתב בסשן הזה מנוכים: `f278d230dc29` (machine_core_17/INDEX.md), `5cde52b9dd68` (restored_from_titi3/MANIFEST.md).
שורות שסוננו כאן כרעש: תוכן בינארי מ-`.gz`/`.pdf` (הרצתי `rg -a`), ושורות שמצטטות את `INDEX.tsv` עצמו.


---

## סעיף 1 — Base State b in B

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `b in B` | 58 | 76 |  |
| `omega in Omega` | 0 | 0 | אפס |
| `|B| = ` | 76 | 200 |  |
| `base point/cell` | 149 | 1347 |  |

### `b in B` — 18 שורות ייחודיות

- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:4175**
  ```
  P1-004174	CO-C3	CO	חישוב	symbol	התאמה מלאה	Wk = [''.join(map(str, b)) for b in B] ⏎  ⏎ def charpoly(M):            # coefficients c0..cn of det(xI - M), c_n = 1 (Faddeev-LeVerrier, exact) ⏎     n = len(M); A = [[Fr(v) for v in r] for r in M]; I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] ⏎     c = [Fr(0)] * (n + 1); c[n] = Fr(1); Mk = [[Fr(0)] * n for _ in range(n
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:5713**
  ```
  P1-005712	PG-M2	PG	מדד	term	התאמה מלאה	    B = betti(sets) ⏎     chi = sum((-1) ** k * f[k] for k in range(6)) ⏎     R["homology"] = dict(betti_by_prime={str(p): b for p, b in B.items()}, euler_characteristic=chi, ⏎                          euler_from_betti=sum((-1) ** k * b for k, b in enumerate(B[46337])), ⏎                          same_betti_all_primes=all(B[p] == B[2] for 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:337**
  ```
  P1-004174	CO-C3	CO	חישוב	התאמה מלאה	הפולינום האופייני: מקדמים c_0..c_n של det(xI − M), c_n = 1 (פדייב–לבריה, מדויק, מעל ℚ).	אובייקט אחר: מטריצות מעבר ממושקלות על C, על h ועל נקודות שבועיות, כל אחד בנפרד; K=7; abc כלול: כן (בנפרד); אוכלוסייה: S11	קיים ומוכח/מאומת		Wk = [''.join(map(str, b)) for b in B] ⏎  ⏎ def charpoly(M):            # coefficients c0..cn of det(xI - M), c_n = 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:982**
  ```
  v	15	auto.4	אוטומטי: count sol bin	b ^ (bin((r & ~(# << p)) & sol).count(#) & #)	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message_by_message/shell_commands/00006.output.txt:207					2				auto (unverified)	mine (auditor): average-linkage Jaccard>=0.2 over content words of the gloss (03_group.py); NOT read by a human
  ```
- **[Mor] `archive/unmerged_commits/mor99/Titi/0015-Tomi1-completion-work-in-progress-snapshot-while-age.patch`:220**
  ```
  +    for b in B:
  ```
- **[Mor99] `Titi/exports/RUNS_CODE_AND_OUTPUTS.zip ! investigation8_v6/code/common.py`:54**
  ```
  eq = [[-1] + [1] * k] + [[-int(p[c])] + [int(b[c]) for b in B] for c in range(len(p))]
  ```
- **[Mor99] `angel33/claude/code/t2_t3.py`:23**
  ```
  base=shift_test(codes([(a['C'],b['phi']) for a,b in zip(A,B)]),codes([b['C'] for b in B]))
  ```
- **[Mor99] `angel33/claude/code/t2_t3.py`:28**
  ```
  Y=codes([b['C'] for b in B])
  ```
- **[Mor99] `angel/Tomi1/computations/c8_reset_first_steps.py`:7**
  ```
  for b in B:
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7914**
  ```
  P2-007913	CO-C3	CO	חישוב	symbol	התאמה מלאה	Wk = [''.join(map(str, b)) for b in B] ⏎  ⏎ def charpoly(M):            # coefficients c0..cn of det(xI - M), c_n = 1 (Faddeev-LeVerrier, exact) ⏎     n = len(M); A = [[Fr(v) for v in r] for r in M]; I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)] ⏎     c = [Fr(0)] * (n + 1); c[n] = Fr(1); Mk = [[Fr(0)] * n for _ in range(n
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:9582**
  ```
  P2-009581	PG-M2	PG	מדד	term	התאמה מלאה	    B = betti(sets) ⏎     chi = sum((-1) ** k * f[k] for k in range(6)) ⏎     R["homology"] = dict(betti_by_prime={str(p): b for p, b in B.items()}, euler_characteristic=chi, ⏎                          euler_from_betti=sum((-1) ** k * b for k, b in enumerate(B[46337])), ⏎                          same_betti_all_primes=all(B[p] == B[2] for 
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A6_identity.py`:72**
  ```
  rel = [" + ".join("%s*%s" % (v, l) for v, l in zip(b, lab + ["1"]) if v != 0) + " = 0" for b in B]
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/graphs/fca_registry.py`:40**
  ```
  if all(idx[b]>=i or b in A for b in B): return B
  ```
- **[Mor] `corpus/recovered/Mor/_history/28107150a93f_topology_per_population.py`:188**
  ```
  R["homology"] = dict(betti_by_prime={str(p): b for p, b in B.items()}, euler_characteristic=chi,
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0022-mapping-graphs-verify-every-registry-row-and-every-0.patch`:142**
  ```
  +        if all(idx[b]>=i or b in A for b in B): return B
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__charming-lamport-c9gm0d/0013-mapping-dependency-graph-with-computed-status-chapte.patch`:1601**
  ```
  +        if all(idx[b] >= i or b in A for b in B): return B
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/auto_meanings.tsv`:11141**
  ```
  token	v	4	2	1	strong	count sol bin	b ^ (bin((r & ~(# << p)) & sol).count(#) & #)	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message_by_message/shell_commands/00006.output.txt:207
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/mapping/fca/fca.py`:48**
  ```
  if all(idx[b] >= i or b in A for b in B): return B
  ```

### `base point/cell` — 41 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:1627**
  ```
  +(2) M-B146 core K on S1–S11 ("האובייקט הוא בסיס השעון ℤ/7×H על S1–S11"), base point (weekday, day-gap into record) — my reading;
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/check_identity_family_out.txt`:6**
  ```
  base cells (phi,h) used 81 of 406
  ```
- **[Mor99] `angel/Tomi1/computations/c6_main.py`:111**
  ```
  P("3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)")
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:35**
  ```
  | **A7, ‏14/22** | ‏`base points with one next step: 14 of 22` | ‏`A7_skew_product_output.txt`, שורה 14 |
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/analysis_scripts/blind_audit.tar.gz ! blind_audit/test_specification/TEST_SPEC.md`:42**
  ```
  T17 — Lattice (Delta, componentwise <=): verify meet/join closure on (a) all pairs of S11 rows and (b) 10^6 random pairs from Delta; rank function r(x)=sum(x_k - k): min, max; bottom and top elements and their colex rank. Möbius function: compute exactly by recursion mu(x,x)=1, mu(x,y) = -sum_{x<=w<y} mu(x,w) on at least 900 intervals [x,y] in Delta with y_k - x_k in {0,1,2} (s
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:97**
  ```
  verdict("H11b", "the fibre follows regime rules determined by the base: in some base cell (phi,h) of the arriving element the affine law s+ = A s + b(C) mod 31 holds",
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:98**
  ```
  any(cons.values()), "base cells with > 15 native transitions: %d ; cells where the law holds: %d (a law on any coarser regime would hold on its cells)" % (len(big), sum(cons.values())))
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:107**
  ```
  verdict("H12", "the base point (phi,h) determines the regime (core / triple / shift) [SYS]", all(len(v) == 1 for v in lab.values()),
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:108**
  ```
  "base points carrying more than one regime pattern: %d of %d" % (sum(len(v) > 1 for v in lab.values()), len(lab)))
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:19**
  ```
  print('E2 occupied base cells', len(cells), '; used pairs', len(used), '; law-admissible pairs on occupied cells', len(law),
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:27**
  ```
  print('E4 base cells whose next h is unique', sum(len(v) == 1 for v in nh.values()), 'of', len(nh))
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:32**
  ```
  # --- regime word = 1-block code of the base cell (rule of 10_identity.py line 157-160)
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:38**
  ```
  print('E6 regime word: 1-block code of base cell; counts', dict(collections.Counter(w)))
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:70**
  ```
  print('E15 input letters (base cell of t+1) carrying >1 output C_{t+1}:', sum(len(v) > 1 for v in out.values()), 'of', len(out))
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:43**
  ```
  | ‏`|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22` ו-`|F| = 16273488 ; |X| = |B| x |F| = 1139144160` | [פ] A7 שורות 11–12 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:94**
  ```
  | **אכיפת חוקי ה-SFT** (הממשק בין המתמר ל-SFT) | ‏`base points with one next step: 14 of 22`; ‏`base points b_t that determine the next regime: 12 of 22`; גניבת משבצת: ‏`1000101 -> {'0000100': 6}`, ‏`0100101 -> {'0000100': 3}` | [פ] A7 שורות 14 ו-33; ‏[ח] ‏`sft_check.txt` |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:113**
  ```
  | **המפקח, S** | המיפוי מנקודת בסיס לקבוצת ההמשכים המותרים: 14 מתוך 22 יחידים (A7), ‏`base points … determine the next regime: 12 of 22`, ו-0 רשומות בימי חג ב-S6–S11 (3,404 רשומות) | [פ] A7 שורות 14 ו-33; ‏[ח] V027 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:183**
  ```
  > `is the regime a function of the base point (phi, h)? base points carrying more than one regime: 7 of 22 -> {(4, 4): ['r1', 'r2', 'r3'], (0, 3): ['r1', 'r2'], (1, 4): ['r2', 'r3'], (4, 3): ['r2', 'r3'], (0, 2): ['r2', 'r3'], (2, 2): ['r2', 'r3'], (4, 2): ['r2', 'r3']}`
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:104**
  ```
  label	ALL	definition not stated in that row	paren	DC140 doc_claims_raw_checks.tsv SUMMARY_GEOMETRIC_IDENTITY.md 𝓑 row (see source) SYS T has 13 values in SYS, 91 base cells, 27 of 91 used 13 values / 27 cells ONLY when h = days since previous record in ALL 4,558; with h = days since previous SYS rec	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	302	20
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:7544**
  ```
  label	מעברי בסיס	system_identity/REPORT.md:156	paren	- **CO-C1:** ★"מעברי בסיס" (system_identity/REPORT.md:156); "Transitions between base cells" (system_identity/FACTS_MAP.md:80; כבר בתבנית, לא נכנס למילון).	Mor:Titi:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/work_in_progress/round3/out/A4_language.md	69	1
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/report_explanatory_items.tsv`:3**
  ```
  RX02	REVIEWER_INTEGRATION_FULL.md:32	(none on line)	base (φ,h)	groupoid law: b_n=(φ_n,h_n) ↦ (φ_n+h_{n+1} mod 7, h_{n+1}); the calendar law completes the 8 open base points	arithmetic identity of weekday counting	ANALYTIC IDENTITY (holds by definition; LAW_DEFINITION: identities are not laws)
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/12_joint_geometry.txt`:90**
  ```
  5. THE CLOUD AS A DISCRETE BUNDLE: occupancy of every projection, fibres over base cells
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/12_joint_geometry.txt`:96**
  ```
  fibre over each occupied base cell (phi,h): n, affine dim of s in the fibre, labels C present, mean s
  ```
- **[Mor99] `Titi/angel/Tomi1/computations/c6_out.txt`:99**
  ```
  3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts_output.txt`:28**
  ```
  H11b  FALSE | the fibre follows regime rules determined by the base: in some base cell (phi,h) of the arriving element the affine law s+ = A s + b(C) mod 31 holds
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts_output.txt`:29**
  ```
  evidence: base cells with > 15 native transitions: 8 ; cells where the law holds: 0 (a law on any coarser regime would hold on its cells)
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts_output.txt`:30**
  ```
  H12   FALSE | the base point (phi,h) determines the regime (core / triple / shift) [SYS]
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts_output.txt`:31**
  ```
  evidence: base points carrying more than one regime pattern: 11 of 27
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:1087**
  ```
  B	9	auto.2	אוטומטי: base points occupied	= # x # = # ; occupied base points: #	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt:11					3				auto (unverified)	mine (auditor): average-linkage Jaccard>=0.2 over content words of the gloss (03_group.py); NOT read by a human
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__festive-brown-05zgwx__COMMITS.txt`:56**
  ```
  b595ccb | 2026-11-19 15:20:47 +0000 | s11_alphabet A0: base state space of S11 as a structureless finite Set (alphabets, sizes, observed coverage)
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:39**
  ```
  print("|B| = |Z/7| x |T| = 7 x %d = %d ; occupied base points: %d" % (len(T), 7 * len(T), len({(p["phi"], p["h"]) for p in X})))
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:45**
  ```
  print("is the next step h_{t+1} a function of the base point b_t? base points with one next step: %d of %d"
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:62**
  ```
  print("is the regime a function of the base point (phi, h)? base points carrying more than one regime: %d of %d -> %s"
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:109**
  ```
  print(" (c) switching through B: base points b_t that determine the next regime: %d of %d" % (det, len(sw)))
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:188**
  ```
  print(" directed path homology of the base digraph on the %d occupied base points: (dim H0, dim H1) =" % len(BV),
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/01_POSITIVE_UNITS_v2.md`:803**
  ```
  | M-B085 | DS | הטלה π:𝓧→𝓑 (גורם בסיס) | is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22 ; \|B\| = 70, occupied 22 | קיים ומאומת (חלק מהמקורות: קיים חלקית) | גוף | `s11_alphabet/A7_skew_product_output.txt:11,14` |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_language.md`:69**
  ```
  - **CO-C1:** ★"מעברי בסיס" (system_identity/REPORT.md:156); "Transitions between base cells" (system_identity/FACTS_MAP.md:80; כבר בתבנית, לא נכנס למילון).
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:302**
  ```
  DC140	doc_claims_raw_checks.tsv	SUMMARY_GEOMETRIC_IDENTITY.md 𝓑 row	(see source)	SYS	T has 13 values in SYS, 91 base cells, 27 of 91 used	13 values / 27 cells ONLY when h = days since previous record in ALL 4,558; with h = days since previous SYS record: 58 values, 81 cells → MATCH under h-from-ALL (definition not stated in that row; choice is mine)
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:305**
  ```
  DC143	doc_claims_raw_checks.tsv	IDENTITY_SKEW.md §2	(see source)	S11	22 base points (φ,h)	22 cells (h within S11) → MATCH
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:14434**
  ```
  MR-M-B085	M_registry.tsv (secondary catalog)	s11_alphabet/A7_skew_product_output.txt:11,14 ‖ s11_alphabet/A7_skew_product_output.txt:18	קיים ומאומת (חלק מהמקורות: קיים חלקית) | computed	גוף: S11 (S1–S11), K=7, abc∈QWERTY (𝒟 / Q=36·Δ_7)	הטלה π:𝓧→𝓑 (גורם בסיס) :: is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22 ; |B| = 70, occupi
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:21092**
  ```
  RX02	report_explanatory_items.tsv (read manually, checked on raw)	REVIEWER_INTEGRATION_FULL.md:32	(none on line)	base (φ,h)	groupoid law: b_n=(φ_n,h_n) ↦ (φ_n+h_{n+1} mod 7, h_{n+1}); the calendar law completes the 8 open base points	arithmetic identity of weekday counting → ANALYTIC IDENTITY (holds by definition; LAW_DEFINITION: identities are not laws)
  ```

### `|B| = ` — 33 שורות ייחודיות

- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:319**
  ```
  - 🟢 ממצא חיובי: מבנה המכפלה המעוותת: ‏|B| = 7 × 10 = 70, מהן 22 נקודות בסיס תפוסות; ‏|F| = 16,273,488; ‏14/22 נקודות בסיס קובעות חד-ערכית את h הבא; ‏12/22 קובעות את תת-המשטר הבא
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:43**
  ```
  | ‏`|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22` ו-`|F| = 16273488 ; |X| = |B| x |F| = 1139144160` | [פ] A7 שורות 11–12 |
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:426**
  ```
  <li>🟢 ממצא חיובי: מבנה המכפלה המעוותת: ‏|B| = 7 × 10 = 70, מהן 22 נקודות בסיס תפוסות; ‏|F| = 16,273,488; ‏14/22 נקודות בסיס קובעות חד-ערכית את h הבא; ‏12/22 קובעות את תת-המשטר הבא<ul>
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9382**
  ```
  P1-009381	CO-K3	CO	בדיקה	symbol	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	sy
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9402**
  ```
  P1-009401	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9417**
  ```
  P1-009416	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9428**
  ```
  P1-009427	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:39**
  ```
  print("|B| = |Z/7| x |T| = 7 x %d = %d ; occupied base points: %d" % (len(T), 7 * len(T), len({(p["phi"], p["h"]) for p in X})))
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:14434**
  ```
  MR-M-B085	M_registry.tsv (secondary catalog)	s11_alphabet/A7_skew_product_output.txt:11,14 ‖ s11_alphabet/A7_skew_product_output.txt:18	קיים ומאומת (חלק מהמקורות: קיים חלקית) | computed	גוף: S11 (S1–S11), K=7, abc∈QWERTY (𝒟 / Q=36·Δ_7)	הטלה π:𝓧→𝓑 (גורם בסיס) :: is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22 ; |B| = 70, occupi
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/01_DS_discrete_dynamical_systems.md`:49**
  ```
  - **גורם הבסיס π:𝓧→𝓑:** סוגר רק כש־h משמש כקלט. ל־14 מתוך 22 נקודות בסיס יש צעד הבא יחיד, |B|=70 ו־22 מהן תפוסות (M-B085).
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product_output.txt`:9**
  ```
  |B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22
  ```
- **[Mor] `corpus/recovered/Mor/_history/0b9a734f1433_A5_claims.tsv`:58**
  ```
  A5-057	DS	מדד	π∘f = g∘π	הטלה π:𝓧→𝓑 (גורם בסיס)	is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22 ; |B| = 70, occupied 22	computed	s11_alphabet/A7_skew_product_output.txt	11,14	Mor:claude/festive-brown-05zgwx	Mor	2026-11-21	קיים חלקית	S11 K=7 abc∈QWERTY
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/M_registry.tsv`:86**
  ```
  M-B085	DS	מדד	π∘f = g∘π	הטלה π:𝓧→𝓑 (גורם בסיס)	is the next step h_{t+1} a function of the base point b_t? base points with one next step: 14 of 22 ; |B| = 70, occupied 22	computed	s11_alphabet/A7_skew_product_output.txt:11,14 ‖ s11_alphabet/A7_skew_product_output.txt:18	festive-brown-05zgwx	Mor	2026-11-21	קיים ומאומת (חלק מהמקורות: קיים חלקית)	גוף: S11 (S1–S11), K=7, abc∈QWERTY
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14813**
  ```
  P2-014812	CO-K3	CO	בדיקה	symbol	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	sy
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14814**
  ```
  P2-014813	PG-M5	PG	מדד	term	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	system
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14815**
  ```
  P2-014814	DS-C1	DS	חישוב	term	התאמה מלאה	P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:", ⏎   bool(
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14816**
  ```
  P2-014815	DS-C1	DS	חישוב	term	התאמה מלאה	P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:", ⏎   bool(((d[1:] - d[:-1]) == h[1:]).all() and ((phi[:-1] + h[1:]) % 7 == phi[1:]).all()))
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14846**
  ```
  P2-014845	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14847**
  ```
  P2-014846	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14848**
  ```
  P2-014847	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/identit
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14871**
  ```
  P2-014870	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14872**
  ```
  P2-014871	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14873**
  ```
  P2-014872	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/package
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14890**
  ```
  P2-014889	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14891**
  ```
  P2-014890	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14892**
  ```
  P2-014891	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/package
  ```
- **[Mor] `corpus/recovered/Mor/_history/dc583de69704_system_identity_package.zip ! package/code/10_identity.py`:71**
  ```
  P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX)
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/11_identity_stubbed_section7_test.txt`:37**
  ```
  |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:143602**
  ```
  token	B	table:c0	= 7 x 10 = 70 ; occupied base points: 22	|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22	4fb7ef97b62ca1d897a972b7fadf0667899a58b3	11	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt	2026-11-21..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt	claude	3
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! tree.json`:2026**
  ```
  "text": "מבנה המכפלה המעוותת: ‏|B| = 7 × 10 = 70, מהן 22 נקודות בסיס תפוסות; ‏|F| = 16,273,488; ‏14/22 נקודות בסיס קובעות חד-ערכית את h הבא; ‏12/22 קובעות את תת-המשטר הבא",
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:15440**
  ```
  token	B	2	= 7 x 10 = 70 ; occupied base points: 22	table:c0	|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt	11	2026-11-21..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt	claude	3
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/code/time_layer.py`:68**
  ```
  chk("|B| = |Z/7| x |T|", 7 * len(Tobs), 70)
  ```


---

## סעיף 2 — Fiber State x in X

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `x in X or M` | 266 | 1049 |  |
| `|F| = ` | 80 | 349 |  |
| `fibre/fiber` | 911 | 37219 |  |
| `x(0) = x_0` | 0 | 0 | אפס |

### `fibre/fiber` — 24 שורות ייחודיות

- **[Mor99] `titi2/angel33/limit/maps3/out/B/B_S11.json`:300**
  ```
  "candidate_fraction": "the union of fibres of all j values seen: = Omega once all j values appeared"
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/B/B_S11.json`:304**
  ```
  "reason": "every fibre f^-1(j) has more than 1748 states while H has at most 1748",
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/code/encode.py`:134**
  ```
  P("distinct m and the fibre sizes ...")
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/code/encode.py`:144**
  ```
  chk("sum of fibres = |D|", int(cnt.sum()), 16273488)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:157**
  ```
  P-156	נתון	MSA §4 (III.16); ‏M99 §3.1 (E2c)	record 2018-02-20 id 2989 (5,6,10,12,18,26)+2; its Φ-fiber contains (2,5,10,12,18,26)+6, whose x equals record 2015-05-26 (C=4) → MATCH	**P-156.** **איבר סיב חלופי אחד** שה־x שלו שווה ל־x של רשומה אחרת: רשומה 755 (‏2018-02-20, ‏id 2989) מול רשומה 455 (‏2015-05-26), עם C′ = 6 מול C = 4. ‏x = (2, 5, 10, 12, 18, 26). [נתון] *[MSA §4 (III
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:46**
  ```
  "Counting measure, indicator function chi_D, product spaces Delta x [7] x {Tue,Sat}, fibres, filtrations of the sample space.",
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:48**
  ```
  ["chi_d", "indicator", "fibre", "fiber", "product space", "measure", "סיב", "מכפלה", "מידה", "מציינת"]),
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:82**
  ```
  "Convex hulls of observed points, affine coupling of coordinates per fibre, barycentric and affine coordinates, linear constraints, hyperplanes.",
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:383**
  ```
  | שכבת S11 כתת-מבנה; גרפי מעבר של j ושל מחלקות | Mor99, `Titi` | [system_report/code/04_data.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/system_report/code/04_data.py) | [04_data.json](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/system_report/out/04_data.json)<br>[04_fibres.csv](https://github.com/beaut
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:428**
  ```
  | P2-fiber ו-P1-cycle לפי המפרט | Mor, `claude/serene-meitner-ufbwlj` | [unified_units/EXT/exact_spec_p2p1.py](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/EXT/exact_spec_p2p1.py) | [out_exact_spec_p2p1.md](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/EXT/out_exact_spec_p2p1.md) | — |
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:467**
  ```
  | הרצה חוזרת מדויקת של P3-ext / P2-fiber / P1-cycle לפי המפרט | Mor, `claude/serene-meitner-ufbwlj` | [unified_units/EXT/exact_spec.py](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/EXT/exact_spec.py) | [out_exact_spec_p2p1.md](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/EXT/out_exact_
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:488**
  ```
  | V20: בדיקות חוקי מעבר על הסיב (m, j) | Mor, `claude/festive-brown-05zgwx` | [s11_alphabet/V20_fibre_36D7_laws.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/V20_fibre_36D7_laws.py) | [V20_fibre_36D7_laws_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/V20_fibre_36D7_laws_out
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:494**
  ```
  | התניה על הסיב (חישוב 2) | Mor, `claude/fix-dynamic-system-state-1749-lbkkhg` | [step1749_analysis/10_fiber_operators.py](https://github.com/beautiti/Mor/blob/6e02a9d2ad0f612035bcbda3e3ef1ac0afb207e9/step1749_analysis/10_fiber_operators.py) | [out_10_fiber.txt](https://github.com/beautiti/Mor/blob/6e02a9d2ad0f612035bcbda3e3ef1ac0afb207e9/step1749_analysis/out_10_fiber.txt) | א
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:496**
  ```
  | P2-fiber: הסיב החוקי של m_{n+1} ב-D | Mor, `claude/serene-meitner-ufbwlj` | [unified_units/EXT/p2fiber.py](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/EXT/p2fiber.py) | [ctrl_p2fiber.txt](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/EXT/ctrl_p2fiber.txt)<br>[out_p2fiber.md](https://
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:497**
  ```
  | P2-fiber בפרמטרים נעולים | Mor, `claude/serene-meitner-ufbwlj` | [unified_units/LOCKED/p2_locked.py](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/LOCKED/p2_locked.py) | [out_p2_locked.md](https://github.com/beautiti/Mor/blob/95715cf79714a16504b1f7d2ded5cb95cff3faa5/unified_units/LOCKED/out_p2_locked.md) | — |
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:540**
  ```
  | צימוד PL: מטריצות j_n → j_{n+1} לפי h | Mor99, `Titi` | [investigation8_v4/code/13_cells_fibers_rho.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/investigation8_v4/code/13_cells_fibers_rho.py) | [13_cells_fibers_rho.json](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/investigation8_v4/out/13_cells_fibers_
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:541**
  ```
  | תאי הכנסה j: התפלגות j לפי מחלקה | Mor99, `Titi` | [investigation8_v5_audit/agent_code/11_cells_fibers_rho.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/investigation8_v5_audit/agent_code/11_cells_fibers_rho.py) | [11_cells_fibers_rho.json](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/investigation8_v5_a
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:821**
  ```
  5da527021deb410fc32c2ed2d87eaed6eb80c24c	34485	unified_units/BLIND/work/p2fiber.json
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:822**
  ```
  3293ffd5d6d3592e96c308611cd5a5990d80c385	4813	unified_units/BLIND/work/p2fiber.py
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:833**
  ```
  d38c7190308ee5845aa09656cf00f7488f415631	34477	unified_units/BLIND/work_fixed/p2fiber.json
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:834**
  ```
  f1842ae4f6a7fd211e575d8e941921ec93f53513	4819	unified_units/BLIND/work_fixed/p2fiber.py
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:862**
  ```
  6d19fa6e0549e24363c600fd2c69f3c3de2ca290	18	unified_units/EXT/ctrl_p2fiber.txt
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:869**
  ```
  72fdda13eec14807801c1423ddf76fd354081a35	3146	unified_units/EXT/out_p2fiber.md
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__FILES.tsv`:872**
  ```
  45ee44bd4afa5b320395e620914996ca470949f7	6938	unified_units/EXT/p2fiber.py
  ```

### `x in X or M` — 36 שורות ייחודיות

- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/04_maps.py`:117**
  ```
  M[r]=[(x*inv)%p for x in M[r]]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/04_maps.py`:166**
  ```
  def ind(i): return sum(1<<(int(x)-1) for x in X[i]) | (1<<(int(NA[i])+int(C[i])-1))
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_report/evidence_reruns/branch2_recheck.py`:35**
  ```
  sm = [sum(x) for x in X]; mu = F(sum(sm), n)
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_report/evidence_reruns/branch2_recheck.py`:64**
  ```
  print("11 39-x stays in [1,37]:", sum(1 for x in X if min(39-t for t in x) >= 1 and max(39-t for t in x) <= 37), "of", n)
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_report/evidence_reruns/branch2_recheck.py`:78**
  ```
  col = [x[k] for x in X]; holes = sorted(set(range(min(col), max(col)+1)) - set(col))
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_report/evidence_reruns/branch2_recheck.py`:92**
  ```
  print("    Q max", max(x[0] for x in X))
  ```
- **[Mor99] `titi2/angel33/exports/angel33_package.zip ! angel33/system_profile/computations/p2g_direct_check.py`:16**
  ```
  RK=[sum(comb(x[k]-1,k+1) for k in range(6)) for x in X]; Z=[Kk*RK[i]+C[i]-1 for i in range(len(rows))]
  ```
- **[Mor99] `titi2/angel33/exports/angel33_package.zip ! angel33/system_profile/computations/p2g_direct_check.py`:17**
  ```
  tg={'z':Z,'rank':RK,'C':C,'x1':[x[0] for x in X],'x6':[x[5] for x in X]}
  ```
- **[Mor] `corpus/recovered/Mor/origin__titi2/michel/42_639517b/short1/TRUTH.md`:63**
  ```
  - **ביקשת:** `\(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\)`
  ```
- **[Mor] `corpus/recovered/Mor/origin__titi2/michel/42_639517b/short1/TRUTH.md`:66**
  ```
  `∀x∈X,∀y_1,y_2∈Y:(y_1=f(x)∧y_2=f(x))⟹y_1=y_2 = 0`
  ```
- **[Mor] `corpus/recovered/Mor/origin__titi2/michel/42_639517b/short1/TRUTH.md`:362**
  ```
  | 52 | F08 | formula | לא | לא נכלל כנוסחה מאומתת: ביקשת: \(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\) . לא נמצא: אף שורה מתוך 389,854 השורות ב-30 הקבצים אינה מכילה את הצורה הזאת. ספירת שורות לכל רכיב: ∀x∈X,∀y_1,y_2∈Y:(y_1=f(x)∧y_… |
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state.py`:32**
  ```
  cnt = collections.Counter(f(x) for x in X)
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state.py`:39**
  ```
  big = [(x["d"], x["g"]) for x in X if x["g"] >= 7]
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state.py`:45**
  ```
  V = [(x["S"], x["C"], x["p"]) for x in X]
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state.py`:56**
  ```
  for x in X:
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:43**
  ```
  Z = np.array([colex(x) for x in X], dtype=np.int64); RK = X.sum(1) - 21 + np.arange(n) * 1e-6   # ties broken by time
  ```
- **[Mor99] `titi2/angel33/reset/computations/r3_ci_protocol.py`:15**
  ```
  X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]; XS=[set(x) for x in X]
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:8587**
  ```
  U08586	00_MAPPING	A_formal_laws	d4e96a709003	350	H		0			G07365	**משפט (מבנה גרף פונקציונלי).** יהי `X` סופי ו-`T: X → X` חד־ערכית. אז לכל `x ∈ X` קיימים `μ ≥ 0` ו-`λ ≥ 1` כך ש-`T^{μ+λ}(x) = T^{μ}(x)`, והמסלול הוא **צורת ρ**: זנב באורך `μ` ומחזור באורך `λ`, עם `μ + λ ≤ |X|`.	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/formal_system_mapping/
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/system_profile/computations/p2_components.py`:98**
  ```
  tgt={'z':Z,'rank':RANK,'C':C,'x1':[x[0] for x in X],'x6':[x[5] for x in X],'g0':[g[0] for g in G]}
  ```
- **[Mor99] `Titi/final_decisions/run/geometric_study/4_time_layer_v6.patched.py`:552**
  ```
  xs = np.array(list(itertools.combinations(range(xl, xh + 1), 6)), dtype=np.int16)          # all x in X: C(37,6)
  ```
- **[Mor99] `titi2/angel33/claude_parallel/computations/cp4_time_as_input.py`:8**
  ```
  Y={'C':C,'x1':[x[0] for x in X],'x6':[x[5] for x in X],'x':X}
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:219**
  ```
  +X=[r['x'] for r in S]; rng=[(min(x[k] for x in X),max(x[k] for x in X)) for k in range(6)]
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/TRUTH.md`:40**
  ```
  | 8 | \(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\) | `e4c759e0775e` | — | 28 | 814 | **נכלל** | 10 טענות מהקורפוס שאומתו ו-72 תוצאות חילוץ דטרמיניסטי, באוכלוסיות של המסמך הראשי |
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00066.sh`:15**
  ```
  MU = np.array([mu(x) for x in X]); MU_L1x = np.abs(MU[:, None, :] - Xa[None, :, :]).sum(2)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00050.sh`:30**
  ```
  SV = np.array([gaps_S(x) for x in X.tolist()], dtype=np.float64); XV = X.astype(np.float64)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:24**
  ```
  | 8 | `\(\forall x \in X, \forall y_1, y_2 \in Y : \big(y_1 = f(x) \land y_2 = f(x)\big) \implies y_1 = y_2\)` | `e4c759e0775e` | 8 | 1501 | 625 | 0 | 126 | נכלל | נמצא: 1501 שורות, 625 היגדים שונים. אומת (היגד x אוכלוסייה): 0. חישוב על הגולמי: T02_DELTA_PHI_FN, T03_DELTA_C_FN, T04_FULLSTATE_FN, T05_FULLSTATE_INPUT_FN, T06_C_INPUT_FN, T07_PHI_INPUT_FN, T12_STATE_REPEATS |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00010.sh`:54**
  ```
  cb=Counter(b for x in X for b in x); e=6*n/37; chiB=sum((cb[b]-e)**2/e for b in range(1,38)); print("ball chi2 df=36 =",round(chiB,2))
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/analysis_scripts/blind_audit.tar.gz ! blind_audit/agent_workspace/gen/T10_transfer.py`:8**
  ```
  rk = np.array([rank_x(x) for x in X], dtype=np.int64)
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2354**
  ```
  P1-002353	DS-K1	DS	בדיקה	role	התאמה מלאה	# ===== טקסט ===== ⏎ ex = [2, 17, 19, 21, 26, 31] ⏎ cmp('טקסט', 'אופרטור המשלים', 'μ(x) = (N_A + 2) − x = 39 − x; דוגמה [8, 13, 18, 20, 22, 37]', f'μ(x) = (N_A + 1) − x = 38 − x; דוגמה {sorted(38 - v for v in ex)} (עם 39 − x, ב־{n - sum(1 for x in X if all(1 <= 39 - v <= 37 for v in x))} שורות של S11 הערך יוצא מ־1..37)') ⏎ cmp('טקסט', 'S
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2355**
  ```
  P1-002354	PG-C5	PG	חישוב	symbol	התאמה מלאה	cmp('טקסט', 'אופרטור המשלים', 'μ(x) = (N_A + 2) − x = 39 − x; דוגמה [8, 13, 18, 20, 22, 37]', f'μ(x) = (N_A + 1) − x = 38 − x; דוגמה {sorted(38 - v for v in ex)} (עם 39 − x, ב־{n - sum(1 for x in X if all(1 <= 39 - v <= 37 for v in x))} שורות של S11 הערך יוצא מ־1..37)') ⏎ cmp('טקסט', 'Simplex_Volume', '108,211.77', f'{float(vol):,.2f}'
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2356**
  ```
  P1-002355	PG-M6	PG	מדד	symbol	התאמה מלאה	cmp('טקסט', 'אופרטור המשלים', 'μ(x) = (N_A + 2) − x = 39 − x; דוגמה [8, 13, 18, 20, 22, 37]', f'μ(x) = (N_A + 1) − x = 38 − x; דוגמה {sorted(38 - v for v in ex)} (עם 39 − x, ב־{n - sum(1 for x in X if all(1 <= 39 - v <= 37 for v in x))} שורות של S11 הערך יוצא מ־1..37)') ⏎ cmp('טקסט', 'Simplex_Volume', '108,211.77', f'{float(vol):,.2f}') 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3437**
  ```
  P1-003436	CO-M3	CO	מדד	term	התאמה מלאה	print("11 dual: colex form holds", ok_colex, " lex form holds", ok_lex, "of", N) ⏎ print("11 39-x stays in [1,37]:", sum(1 for x in X if min(39-t for t in x) >= 1 and max(39-t for t in x) <= 37), "of", n) ⏎ # 11 slack permutation symmetry: does a permutation of slack coords map Delta onto Delta? ⏎ def slack(x): return [x[0]-1] + [x[k]-x[k-
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3438**
  ```
  P1-003437	CO-M3	CO	מדד	term	התאמה מלאה	print("11 39-x stays in [1,37]:", sum(1 for x in X if min(39-t for t in x) >= 1 and max(39-t for t in x) <= 37), "of", n) ⏎ # 11 slack permutation symmetry: does a permutation of slack coords map Delta onto Delta? ⏎ def slack(x): return [x[0]-1] + [x[k]-x[k-1]-1 for k in range(1,6)] + [37-x[5]] ⏎ def unslack(s): ⏎     x = []; c = 0	branch_
  ```
- **[Mor] `corpus/recovered/Mor/_history/369f88be3cde_geometric_study_package.zip ! geometric_study/2_verify_certificate.py`:185**
  ```
  A = [[Fr(x) for x in M[r]] + [Fr(rhs[r])] for r in range(7)]
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/check_epistemic18.py`:28**
  ```
  print('law 2 math bounds k<=x_k<=31+k on S11:',sum(all(k+1<=x[k]<=32+k for k in range(6)) for x in X),'/',len(X),'| strictly increasing:',sum(all(x[k]<x[k+1] for k in range(5)) for x in X))
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/check_epistemic18.py`:29**
  ```
  print('law 2 observed ranges per coordinate:',[(min(x[k] for x in X),max(x[k] for x in X)) for k in range(6)])
  ```

### `|F| = ` — 38 שורות ייחודיות

- **[Mor99] `angel33/s11_contract/contract_s11.py`:469**
  ```
  out(o, f"view restricted to the last third (n >= {int(round(N*2/3))-1}): steps={len(last)} truth inside={sum(r[3] for r in last)} median |F|={int(np.median([r[2] for r in last]))}")
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:319**
  ```
  - 🟢 ממצא חיובי: מבנה המכפלה המעוותת: ‏|B| = 7 × 10 = 70, מהן 22 נקודות בסיס תפוסות; ‏|F| = 16,273,488; ‏14/22 נקודות בסיס קובעות חד-ערכית את h הבא; ‏12/22 קובעות את תת-המשטר הבא
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:43**
  ```
  | ‏`|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22` ו-`|F| = 16273488 ; |X| = |B| x |F| = 1139144160` | [פ] A7 שורות 11–12 |
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:426**
  ```
  <li>🟢 ממצא חיובי: מבנה המכפלה המעוותת: ‏|B| = 7 × 10 = 70, מהן 22 נקודות בסיס תפוסות; ‏|F| = 16,273,488; ‏14/22 נקודות בסיס קובעות חד-ערכית את h הבא; ‏12/22 קובעות את תת-המשטר הבא<ul>
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9382**
  ```
  P1-009381	CO-K3	CO	בדיקה	symbol	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	sy
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9402**
  ```
  P1-009401	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9417**
  ```
  P1-009416	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9428**
  ```
  P1-009427	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:41**
  ```
  print("|F| = |31*Delta_6| x 7 = %d x 7 = %d ; |X| = |B| x |F| = %d" % (nD, 7 * nD, 7 * len(T) * 7 * nD))
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_language.md`:68**
  ```
  - **CO-K3:** ‏"C(37,6) = 2,324,784" (system_identity/REPORT.md:33); ‏"|F| = |31Δ6 ∩ Z^7 x [7]| = 16273488" (system_identity/identity_log.txt:36).
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:14595**
  ```
  MR-M-O053	M_registry.tsv (secondary catalog)	s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57	קיים ומאומת | computed	קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16,273,488 נקודות; abc כגורם נפרד; הקנוני 36·Δ_7 (festive-brown CORRECTIONS #4)	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 :: |F| = 2324784 x 7 = 16273488 ; base map b_t -
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product_output.txt`:10**
  ```
  |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160
  ```
- **[Mor] `corpus/recovered/Mor/_history/0b9a734f1433_A5_claims.tsv`:57**
  ```
  A5-056	DS	מדד	π∘f = g∘π	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟	|F| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t)	computed	s11_alphabet/A7_skew_product_output.txt	12-13	Mor:claude/festive-brown-05zgwx	Mor	2026-11-21	קיים ומאומת	S11 K=7 abc∈QWERTY
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/M_registry.tsv`:247**
  ```
  M-O053	DS	מדד	π∘f = g∘π	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟	|F| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t)	computed	s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57	festive-brown-05zgwx	Mor	2026-11-21;2026-11-20	קיים ומאומת	קידוד אחר (שני מקורות, מספרים שו
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14813**
  ```
  P2-014812	CO-K3	CO	בדיקה	symbol	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	sy
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14814**
  ```
  P2-014813	PG-M5	PG	מדד	term	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	system
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14815**
  ```
  P2-014814	DS-C1	DS	חישוב	term	התאמה מלאה	P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:", ⏎   bool(
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14816**
  ```
  P2-014815	DS-C1	DS	חישוב	term	התאמה מלאה	P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:", ⏎   bool(((d[1:] - d[:-1]) == h[1:]).all() and ((phi[:-1] + h[1:]) % 7 == phi[1:]).all()))
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14846**
  ```
  P2-014845	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14847**
  ```
  P2-014846	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14848**
  ```
  P2-014847	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/identit
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14871**
  ```
  P2-014870	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14872**
  ```
  P2-014871	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14873**
  ```
  P2-014872	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/package
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14890**
  ```
  P2-014889	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14891**
  ```
  P2-014890	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14892**
  ```
  P2-014891	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/package
  ```
- **[Mor] `corpus/recovered/Mor/_history/dc583de69704_system_identity_package.zip ! package/code/10_identity.py`:70**
  ```
  P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF)
  ```
- **[Mor] `corpus/recovered/Mor/_history/dc583de69704_system_identity_package.zip ! package/code/10_identity.py`:71**
  ```
  P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX)
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/11_identity_stubbed_section7_test.txt`:36**
  ```
  |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/11_identity_stubbed_section7_test.txt`:37**
  ```
  |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT3_KIKI_COMPARISON.md`:380**
  ```
  | — | ‏A7 שורה 12: ‏`|F| = 16273488` = ‏\|D\| | הסיב של A7 = D_r, לפני M4 |
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:3407**
  ```
  label	CO-K3	head::	"C(37,6) = 2,324,784" (system_identity/REPORT.md:33)	- **CO-K3:** ‏"C(37,6) = 2,324,784" (system_identity/REPORT.md:33); ‏"|F| = |31Δ6 ∩ Z^7 x [7]| = 16273488" (system_identity/identity_log.txt:36).	01d5336f5b856727c05943824a44c54131f6458d	68	Mor:Titi:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/work_in_progress/round3/out/A4_lan
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:144466**
  ```
  token	F	table:c0	31*Delta_6	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	4fb7ef97b62ca1d897a972b7fadf0667899a58b3	12	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt	2026-11-21..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt	claude	3
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:144467**
  ```
  token	F	table:c0	31*Delta_6	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	ae21e1bd252dc437a58c4c6659c632eb984c3488	10	Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt	2026-11-20..2026-12-03	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiB
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:144468**
  ```
  token	F	table:c0	31*Delta_6	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	b7dffc7ff5131d1ee0ec99857fe24a349d824a3f	10	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package.zip :: s11_alphabet/A7_skew_product_output.txt	2026-11-20..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxB
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0061-Closed-contract-for-S11-computations-1-5-spec-locked.patch`:723**
  ```
  +    out(o, f"view restricted to the last third (n >= {int(round(N*2/3))-1}): steps={len(last)} truth inside={sum(r[3] for r in last)} median |F|={int(np.median([r[2] for r in last]))}")
  ```


---

## סעיף 3 — Base Evolution Law theta(t,b)

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `phi_{t+1}=phi_t+h` | 267 | 1511 |  |
| `theta(t,b)` | 0 | 0 | **רק Claude — אפס במאגר** |
| `theta_t: B -> B` | 0 | 0 | אפס |
| `+ h mod 7` | 546 | 36677 |  |

### `+ h mod 7` — 38 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:112**
  ```
  P-111	מוכח	MFP §1.4, §3.5 (REG M-O053)	-	**P-111.** **מכפלה משופעת `𝓧 = 𝓑 ⋉ 𝓕`:** - **בסיס הזמן:** `b_t → b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1})`. - **הסיב:** `(s, C)_{t+1} = F_r((s, C)_t)`, עם `|𝓕| = 2,324,784 × 7 = 16,273,488`. [מוכח] *[MFP §1.4, §3.5 (REG M-O053)]*
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0004-recovery_gmr-extracted-transition-Theta-selection-ge.patch`:219**
  ```
  +| מפת הבסיס | 42 | ‏**b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1})** |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__s1-s11-full-recovery-verification-kfc7lq/recovery_gmr/verify_core.py`:17**
  ```
  P('Z1 phi_{n+1}=phi_n+h_n mod 7:', f'{z1}/{n-1}')
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/A/A_S2.json`:12**
  ```
  "time_law_phi_n+1=phi_n+h_n_mod7": "2/2",
  ```
- **[Mor99] `angel33/formal_map/SYSTEM_MAP_FORMAL.md`:47**
  ```
  **חוק Z1 (משוואת היום בשבוע).** ‏`φ_{n+1} ≡ φ_n + h_n (mod 7)`. **[מחושב 4,557/4,557]**
  ```
- **[Mor99] `angel33/formal_map/SYSTEM_MAP_FORMAL.md`:264**
  ```
  בגרפים של השכבה הקומבינטורית (סעיפים 6–7 בפלט הקודם), נמדדה ירידה חדה באנטרופיה הטופולוגית (מ-1.585 ביט ל-0.856 ביט), ונמצאו 123 מילים אסורות מינימליות ו-60 מעברי בסיס (\phi, h) שאינם מתרחשים למרות שהם עומדים בחוק השעון \phi_{n+1} \equiv \phi_n + h_n \pmod 7 (Z_1). המיפוי הפורמלי חושף את המנגנון הקלנדרי שמייצר את האילוצים הללו:
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/DEFINITIONS_AND_FORMULAS.md`:32**
  ```
  `φ_{n+1} ≡ φ_n + h_n (mod 7)`
  ```
- **[Mor99] `titi2/angel33/limit/code/report_template.txt`:113**
  ```
  - (φ_n, h_n) → φ_{n+1} [מוכח], כי φ_{n+1} ≡ φ_n + h_n (mod 7).
  ```
- **[Mor99] `angel33/limit/maps3/out/A/A_S9.json`:12**
  ```
  "time_law_phi_n+1=phi_n+h_n_mod7": "548/548",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:16**
  ```
  - **φ_{n+1}**: מ-7 ערכים לערך 1, בהינתן h_n. החוק הוא φ_{n+1} = φ_n + h_n (mod 7) [מוכח] (A1, B7, B21).
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:22**
  ```
  | משטר | φ_{n+1} = φ_n + h_n (mod 7) | מצבים שנשללים ע"י חסם j (סוג II) | ∣Ω∣ | אילוץ C מול x |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:490**
  ```
  **Q8.** המידע החיובי והדטרמיניסטי, ומה הוא נותן קדימה: (1) φ_{n+1} = φ_n + h_n (mod 7), בכל המעברים; (2) id_{n+1} = id_n+1 (חריג יחיד 9540, ומבנה YYNN/מונה); (3) מחלקה_{n+1} מ-(φ, h, מחלקה) בפיגור 1–2; (4) z mod K = C−1 ו-z = K·rank + C−1; (5) סוג I: C∉x — בהינתן x נותרים N_A−6 ערכים ל-C; (6) סוג II: j ≤ 4/3 שולל מצבים (בטבלה); (7) לוח: מ-S6 אין הגרלה בערב יום טוב. אלה הפתרונות
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:20**
  ```
  | חוק הבסיס | ‏`phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)` | ‏`A7_skew_product_output.txt` |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/formulas14/raw/pairs_stage1.tsv`:28**
  ```
  PR-32111e6863fd	f0885f179ae57db8ac55ffd29665ac5432be48b9f7eefc5a272c00c882a77ef4	4,5,6	Z1.law	Z1	label	חוק זמן Z1 (≡ZT1): משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n	חוק	a	POP-ALL	quote	raw/curated_quotes.tsv:2613	mor99:commit cd6db52faf:angel33/formal_map/SYSTEM_MAP_FORMAL.md:47	מחושב 4,557/4,557	s_{t+1} = (s_t + Δ) mod K	**חוק Z1 (משוואת היום בשבוע).** `φ_n+1 ≡ φ_n + h_n (mod 7)`. 
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:219**
  ```
  - 🟢 ממצא חיובי: φ_{n+1} = φ_n + h_n (mod 7) מתקיים ב-4,547/4,547: מונה בן 7 מצבים. חלון כל החוקים ≤ 2, ולכן מספיק מספר סופי של מצבי סיכום (|Ω_S11|·7 = 113,479,786)
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:322**
  ```
  - 🟢 ממצא חיובי: Z1: ‏φ_{n+1} = φ_n + h_n mod 7 ב-4,557/4,557, ונשמר גם בקידוד מוזז (V014, ‏V015). ‏Z3: ‏0 רשומות על יום טוב מתוך 3,404 ב-S6–S11 (V027)
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:2**
  ```
  F01	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = φ_n, u = h_n, F(x, u) = (x + u) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""locator"": ""test=week
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:4**
  ```
  F01	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = φ_n, u = h_n, F(x, u) = (x + u) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""loc
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:6**
  ```
  F01	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = φ_n, u = h_n, F(x, u) = (x + u) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""loc
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:8**
  ```
  F12	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = φ_n, u = h_n, F(x, u) = (x + u) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""locator"": ""test=week
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:10**
  ```
  F12	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = φ_n, u = h_n, F(x, u) = (x + u) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""loc
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:12**
  ```
  F12	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = φ_n, u = h_n, F(x, u) = (x + u) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""loc
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:14**
  ```
  F04	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""out
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:16**
  ```
  F04	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""script
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:18**
  ```
  F04	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""script
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:20**
  ```
  F05	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""out
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:22**
  ```
  F05	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""script
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:24**
  ```
  F05	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""script
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:26**
  ```
  F06	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""out
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:28**
  ```
  F06	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""script
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:30**
  ```
  F06	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	s = φ, Δ = h, K = 7	"[""[אובייקט]""]"	בנוסחה Δ(s_t) היא פונקציה של המצב; כאן h_n הוא קלט חיצוני ולא פונקציה של φ_n	POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""script
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:32**
  ```
  F09	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	S = ℤ/7, Σ = ערכי h, δ(s, σ) = (s + σ) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""locator"": ""test=w
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:34**
  ```
  F09	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	S = ℤ/7, Σ = ערכי h, δ(s, σ) = (s + σ) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:36**
  ```
  F09	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	S = ℤ/7, Σ = ערכי h, δ(s, σ) = (s + σ) mod 7	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:38**
  ```
  F11	MEA-576a59fe	חוק	תווית הקורפוס כמות שהיא	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = (φ_n, h_n), y = φ_{n+1}	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""locator"": ""test=weekday_eq, popula
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:40**
  ```
  F11	MEA-cc968b07	חוק	explicit-law: חוק D2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = (φ_n, h_n), y = φ_{n+1}	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""locator"": ""test
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/out/separate/SEPARATE_ROWS_Z1966_GRP.tsv`:42**
  ```
  F11	MEA-54c6216b	חוק	explicit-law: חוק Z2 (תואם לתווית הקורפוס)	weekday_eq	φ_{n+1} ≡ φ_n + h_n (mod 7)	x = (φ_n, h_n), y = φ_{n+1}	[]		POP-Z1966	z mod 7 = C − 1, z = K_r·colex(sorted x) + (C − 1), על כל 4,558	1966	separate	1965	1965	1965	1965	כן	כן	ANALYTIC IDENTITY	[מחושב]	"{""script"": ""scripts/build.py"", ""output_file"": ""out/04_TESTS_RECOMPUTED.tsv"", ""locator"": ""test
  ```

### `phi_{t+1}=phi_t+h` — 54 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:158**
  ```
  P-157	מוכח+נתון	MAP §II.2.1; ‏PU §8; ‏BBB §20.2	-	**P-157.** **חוק הפאזה:** ‏`φ_{n+1} = φ_n + Δ_{n+1} (mod 7)`. - מתקיים ב־1,748/1,748 ב־S11, ב־4,557/4,557 בכל הקובץ, וב־2,504/2,504 ב־SYS. - ‏`d_t = d_{t−1} + h_t` מתקיים ב־4,557/4,557. - זהות של לוח השנה, סגורה והפיכה. [מוכח+נתון] *[MAP §II.2.1; ‏PU §8; ‏BBB §20.2]*
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:156**
  ```
  | העתקות הנשאים: id_{n+1} = id_n + 1, ‏φ_{n+1} = φ_n + h_n | Mor99, `titi2` | [angel33/claude/code/carrier_map.py](https://github.com/beautiti/Mor99/blob/7af115a63867b1ddee1755c8ab7f6c39cfee3e10/angel33/claude/code/carrier_map.py) | [carrier_map.json](https://github.com/beautiti/Mor99/blob/7af115a63867b1ddee1755c8ab7f6c39cfee3e10/angel33/claude/out/carrier_map.json) | — |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__s1-s11-full-recovery-verification-kfc7lq/recovery_gmr/verify_core.py`:17**
  ```
  P('Z1 phi_{n+1}=phi_n+h_n mod 7:', f'{z1}/{n-1}')
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/A/A_S2.json`:12**
  ```
  "time_law_phi_n+1=phi_n+h_n_mod7": "2/2",
  ```
- **[Mor99] `angel33/limit/maps3/out/A/A_S9.json`:12**
  ```
  "time_law_phi_n+1=phi_n+h_n_mod7": "548/548",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:16**
  ```
  - **φ_{n+1}**: מ-7 ערכים לערך 1, בהינתן h_n. החוק הוא φ_{n+1} = φ_n + h_n (mod 7) [מוכח] (A1, B7, B21).
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:22**
  ```
  | משטר | φ_{n+1} = φ_n + h_n (mod 7) | מצבים שנשללים ע"י חסם j (סוג II) | ∣Ω∣ | אילוץ C מול x |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:431**
  ```
  - φ: ℤ₇ פועלת לפי h, φ_{n+1} = φ_n + h_n.
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:490**
  ```
  **Q8.** המידע החיובי והדטרמיניסטי, ומה הוא נותן קדימה: (1) φ_{n+1} = φ_n + h_n (mod 7), בכל המעברים; (2) id_{n+1} = id_n+1 (חריג יחיד 9540, ומבנה YYNN/מונה); (3) מחלקה_{n+1} מ-(φ, h, מחלקה) בפיגור 1–2; (4) z mod K = C−1 ו-z = K·rank + C−1; (5) סוג I: C∉x — בהינתן x נותרים N_A−6 ערכים ל-C; (6) סוג II: j ≤ 4/3 שולל מצבים (בטבלה); (7) לוח: מ-S6 אין הגרלה בערב יום טוב. אלה הפתרונות
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:219**
  ```
  - 🟢 ממצא חיובי: φ_{n+1} = φ_n + h_n (mod 7) מתקיים ב-4,547/4,547: מונה בן 7 מצבים. חלון כל החוקים ≤ 2, ולכן מספיק מספר סופי של מצבי סיכום (|Ω_S11|·7 = 113,479,786)
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:322**
  ```
  - 🟢 ממצא חיובי: Z1: ‏φ_{n+1} = φ_n + h_n mod 7 ב-4,557/4,557, ונשמר גם בקידוד מוזז (V014, ‏V015). ‏Z3: ‏0 רשומות על יום טוב מתוך 3,404 ב-S6–S11 (V027)
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:15**
  ```
  print('E1 base law phi_{t+1} = phi_t + h_{t+1} mod 7 on', sum(phi[t+1] == (phi[t] + h[t+1]) % 7 for t in range(n-1)), 'of', n-1, 'steps')
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2159**
  ```
  U02158	04_BRANCH_BY_BRANCH	C_report	2ccc6d59f0c0	323	T	8.13	0	[1, 39]	1,748	G01933	| 8.13 | ‏h הוא **גליל בדיד** ℤ/7 × [1, 39] (273 נקודות, 22 קשתות נצפו). חוק הגליל φ_{t+1} = φ_t + Δ (mod 7) על כל 1,748 הקשתות | — | שם (G1, G2) | הוכחה + DATA |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/04_BRANCH_BY_BRANCH.md ; Mor:claude/upbeat-ar
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2370**
  ```
  U02369	SYSTEM_MODEL	A_formal_laws	3426238feb94	67	H		0	[מוכח, אומת כפול]	1,748	G02128	- **החוק `φ_{n+1} = φ_n + Δ_{n+1} (mod 7)`** מתקיים ב־1,748 מתוך 1,748. [מוכח, אומת כפול]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:6835**
  ```
  U06834	TOMI1_REPORT_POSITIVE	C_report	a2a450c5a9ed	68	T	P024	0	[מוכח] [נתון] [U01]	4,557	G06025	| P024 | **חוק הפאזה על כל הקובץ:** ‏φ_{n+1} = φ_n + h_{n+1} (mod 7), ‏4,557/4,557; ‏d_t = d_{t−1} + h_t | [מוכח]+[נתון] | [U01] §8 |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/Ti
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:7306**
  ```
  U07305	01_POSITIVE_UNITS_v2	A_formal_laws	a9bf4ded97ed	438	H		0			G06466	- **חוק הפאזה:** φ_{n+1} = φ_n + Δ_{n+1} (mod 7).	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md ; Mor:titi3:branch_docs/Mor/serene-
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:7374**
  ```
  U07373	01_POSITIVE_UNITS_v2	A_formal_laws	a9bf4ded97ed	1057	T	P091	0		1,748 4,557 S11	G06534	| P091 | 8 | חוק הפאזה: φ_{n+1} = φ_n + Δ_{n+1} (mod 7). - מתקיים ב־1,748/1,748 ב־S11, ב־4,557/4,557 בכל הקובץ, וב־2,50 | N3 חוק הזמן | מסבירה | חוק הפאזה עקבי עם חוק הזמן |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md ; Mor
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:7465**
  ```
  U07464	01_POSITIVE_UNITS	A_formal_laws	ac3ea750a698	438	H		0			G06466	- **חוק הפאזה:** φ_{n+1} = φ_n + Δ_{n+1} (mod 7).	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md ; Mor:titi3:branch_docs/Mor/serene-meitner-u
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:7927**
  ```
  U07926	AGENT3_COVERAGE_VERIFICATION	C_report	c253ac42a99e	20	H		0			G06739	- **חוק הפאזה:** `φ_{n+1} = φ_n + Δ_{n+1} (mod 7)`.	5	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent3_coverage_verification/AGENT3_COVERAGE_VERIFICATION.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/Titi/three_agents_analysis_2026-11
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:8464**
  ```
  U08463	AGENT1_POSITIVE_FINDINGS	C_report	cd50f47bd4e6	879	H		0			G07251	**P-157.** **חוק הפאזה:** ‏`φ_{n+1} = φ_n + Δ_{n+1} (mod 7)`.	5	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent1_positive_findings/AGENT1_POSITIVE_FINDINGS.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:8673**
  ```
  U08672	AGENT2_CONTRADICTIONS_AND_INDECISION	C_report	dd04dbcad8a1	16	H		0			G07439	- **הזמן:** חוק הפאזה `φ_{n+1} = φ_n + Δ (mod 7)` וחוק המרווח סגורים. לוח הזמנים הוא שלישי/שבת, עם הזזות סביב חגים. ‏id הוא מונה אירועים.	5	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent2_contradictions_scan/AGENT2_CONTRADICTIONS_AND_INDE
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:9630**
  ```
  U09629	TOMI1_GAPS_DECISIONS_CONTRADICTIONS	C_report	ea09ceacc7fc	36	T	G2.1	0			G07907	| G2.1 | **מוסכמת φ:** ראשון = 0 (S001) מול שלישי = 0 או ימים מ־2011-03-01 בקבצים ישנים | ההבדל הוא הזזה בקבוע ב־ℤ/7. חוק הפאזה φ_{n+1} = φ_n + h (mod 7) אינווריאנטי להזזה. **הכרעה:** S001 (ראשון = 0) | אופס |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_GAPS_DECISI
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:48**
  ```
  +M3-1	maps3_items.tsv (read; checked on raw)	C__REPORT_maps3.md §1	[מוכח]	S1–S11 per segment	φ_{n+1} = φ_n + h_n (mod 7): S1 169/169 … S11 1748/1748	all 11 segments n−1/n−1 with φ = ordinal mod 7, h = day gap → REPRODUCED — note (mine): with this φ/h definition it is an identity by construction, not an empirical finding
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:418**
  ```
  +M3-1	C__REPORT_maps3.md §1	[מוכח]	S1–S11 per segment	φ_{n+1} = φ_n + h_n (mod 7): S1 169/169 … S11 1748/1748	all 11 segments n−1/n−1 with φ = ordinal mod 7, h = day gap	REPRODUCED — note (mine): with this φ/h definition it is an identity by construction, not an empirical finding
  ```
- **[Mor99] `angel33/limit/maps3/code/make_report.py`:47**
  ```
  pos.append([s, A[s]['A1']['time_law_phi_n+1=phi_n+h_n_mod7'], b17['excluded'], b17['size_Omega'],
  ```
- **[Mor99] `angel33/limit/maps3/code/make_report.py`:49**
  ```
  T_P = md(['משטר', 'φ_{n+1} = φ_n + h_n (mod 7)', 'מצבים שנשללים ע"י חסם j (סוג II)', '|Ω|', 'אילוץ C מול x'], pos)
  ```
- **[Mor99] `angel33/limit/maps3/code/make_report.py`:59**
  ```
  'Q8': ('המידע החיובי והדטרמיניסטי, ומה הוא נותן קדימה: (1) φ_{n+1} = φ_n + h_n (mod 7), בכל המעברים; (2) id_{n+1} = id_n+1 (חריג יחיד 9540, ומבנה YYNN/מונה); (3) מחלקה_{n+1} מ-(φ, h, מחלקה) בפיגור 1–2; (4) z mod K = C−1 ו-z = K·rank + C−1; (5) סוג I: C∉x — בהינתן x נותרים N_A−6 ערכים ל-C; (6) סוג II: j ≤ 4/3 שולל מצבים (בטבלה); (7) לוח: מ-S6 אין הגרלה בערב יום טוב. אלה הפתרונות
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:91**
  ```
  | `B1-d2929ae1036b` | חוק | ∣ P024 ∣ **חוק הפאזה על כל הקובץ:** ‏φ_{n+1} = φ_n + h_{n+1} (mod 7), ‏4,557/4,557; ‏d_t = d_{t−1} + h_t ∣ [מוכח]+[נתון] ∣ [U01] §8 ∣ | 4,557/4,557 | 4557/4557 | `T01_PHI_REC@POP-ALL` | `raw/auto_quotes.tsv:6787` |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:151**
  ```
  | `B1-2058928919ae` | לא מסווג | …, 165). אין חוק. הטובה ביותר g ∈ ℚ[w] ממעלה ≤ 2: 1,472/1,748. הקובץ `lattice_points_S11.csv` מכיל את כל 1,749 המצבים (x, s, C, w) ∣ ⏎ ∣ מבנה C ו־h ∣ `structure/G1`, `G2`, `structure2/S2_h.txt`, `structure_Ch/*.txt`, `joint2/h_clock_check.txt` ∣ C = אחד מאיברי x ב־294. φ_t+1 = φ_t + h (mod 7) על 1,748/1,748. h_t+1 = 7 − h_t כש־h_t ∈ {3, 4}: 1,10
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:154**
  ```
  | `B1-35d6ab80e374` | לא מסווג | ∣ השעון ∣ ‏`φ_{n+1} = φ_n + h_{n+1} (mod 7)` ∣ ‏1,748 מתוך 1,748 ∣ `00_MAP` II.2.1 ∣ | 1,748 מתוך 1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/auto_quotes.tsv:14293` |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:156**
  ```
  | `B1-9087a004267b` | לא מסווג | ∣ מבנה C ו־h ∣ `structure/G1`, ‏`G2`, ‏`structure2/S2_h.txt`, ‏`structure_Ch/*.txt`, ‏`joint2/h_clock_check.txt` ∣ ‏C = אחד מאיברי x ב־294. ‏φ_{t+1} = φ_t + h (mod 7) על 1,748/1,748. ‏h_{t+1} = 7 − h_t כש־h_t ∈ {3, 4}: ‏1,103/1,748. ‏C_t = h_t ב־241/1,749. התאריכים משוחזרים במדויק מהפערים ∣ | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `ra
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:161**
  ```
  | `B1-60b4e51a4318` | לא מסווג | ∣ מבנה C ו־h ∣ `structure/G1`, `G2`, `structure2/S2_h.txt`, `structure_Ch/*.txt`, `joint2/h_clock_check.txt` ∣ C = אחד מאיברי x ב־294. φ_t+1 = φ_t + h (mod 7) על 1,748/1,748. h_t+1 = 7 − h_t כש־h_t ∈ {3, 4}: 1,103/1,748. C_t = h… | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S11` | `raw/curated_quotes.tsv:1391` |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:110**
  ```
  | **‏Σ_uc (אירועים בלתי-נשלטים)** | חוק הזמן ‏φ_{n+1} = φ_n + h_n (4,557 מתוך 4,557). אירועי 1 בינואר (31). איפוס כאשר h ≥ 7. ‏`the_rule`: ‏"הכלל קורא רק (t_n,t_{n+1},r) ומייצר 26 בלוקים PASS" | [ח] V014 ו-V050; ‏[פ] Mor ‏`kim2_code/the_rule.out` שורה 4 |
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0001-recovery_gmr-full-history-scan-of-Mor-Mor99-independ.patch`:236**
  ```
  +Z1 phi_{n+1}=phi_n+h_n mod 7: 4557/4557
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0001-recovery_gmr-full-history-scan-of-Mor-Mor99-independ.patch`:288**
  ```
  +P('Z1 phi_{n+1}=phi_n+h_n mod 7:', f'{z1}/{n-1}')
  ```
- **[Mor99] `angel33/limit/maps3/out/A/A_S4.json`:12**
  ```
  "time_law_phi_n+1=phi_n+h_n_mod7": "229/229",
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:282**
  ```
  <li>🟢 ממצא חיובי: φ_{n+1} = φ_n + h_n (mod 7) מתקיים ב-4,547/4,547: מונה בן 7 מצבים. חלון כל החוקים ≤ 2, ולכן מספיק מספר סופי של מצבי סיכום (|Ω_S11|·7 = 113,479,786)</li>
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:431**
  ```
  <li>🟢 ממצא חיובי: Z1: ‏φ_{n+1} = φ_n + h_n mod 7 ב-4,557/4,557, ונשמר גם בקידוד מוזז (V014, ‏V015). ‏Z3: ‏0 רשומות על יום טוב מתוך 3,404 ב-S6–S11 (V027)<ul>
  ```
- **[Mor99] `angel33/limit/maps3/code/a_maps.py`:49**
  ```
  # time: phi_{n+1} = phi_n + h_n mod 7
  ```
- **[Mor99] `angel33/limit/maps3/code/a_maps.py`:51**
  ```
  res['time_law_phi_n+1=phi_n+h_n_mod7'] = '%d/%d' % (tl, n - 1)
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2953**
  ```
  P1-002952	DS-M3	DS	מדד	role,term	התאמה מלאה	| 8.13 | ‏h הוא **גליל בדיד** ℤ/7 × [1, 39] (273 נקודות, 22 קשתות נצפו). חוק הגליל φ_{t+1} = φ_t + Δ (mod 7) על כל 1,748 הקשתות | — | שם (G1, G2) | הוכחה + DATA | ⏎ | 8.14 | המחזור הנומינלי: (שלישי, 4) ואחריה (שבת, 3) = שבוע. ‏571 ו־712 קשתות | — | שם (A2) | DATA | ⏎ | 8.15 | ‏|P| = 16,273,488 × 273 = 4,442,662,224. המקטע הנצפה מחייב 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2976**
  ```
  P1-002975	DS-C1	DS	חישוב	term	התאמה מלאה	2. **האוכלוסייה:** ‏S11 = ‏1,749 רשומות, ‏K = 7 בלי תלות במודל (R1-blind), וכל המצבים שונים (כל הענפים). ⏎ 3. **חוק השעון:** ‏φ_{n+1} = φ_n + h (mod 7) מתקיים תמיד, והוא **זהות של לוח השנה** (simplx, ‏upbeat-brown, ‏festive-brown, ‏v6). ⏎ 4. **אין חוק מעבר במשפחות שנבדקו:** ⏎    - בקידוד z: אפיני, ‏LFSR, ‏BM, דקדוק סימבולי, ‏5,040 תמורות
  ```
- **[Mor] `Kiki2/tree/code/build_tree.py`:126**
  ```
  N(2, 'P', 'φ_{n+1} = φ_n + h_n (mod 7) מתקיים ב-4,547/4,547: מונה בן 7 מצבים. חלון כל החוקים ≤ 2, ולכן מספיק מספר סופי של מצבי סיכום (|Ω_S11|·7 = 113,479,786)', ['372e9afa0819', '65c7841e10c3'])
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:132**
  ```
  B1-35d6ab80e374	VERIFIED	4|5|6	לא מסווג		φ_n φ_{n+1}	raw/auto_quotes.tsv:14293	Mor:@06ed78b8a5:SYSTEM_UNDERSTANDING.md:142	| השעון | ‏`φ_{n+1} = φ_n + h_{n+1} (mod 7)` | ‏1,748 מתוך 1,748 | `00_MAP` II.2.1 |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:134**
  ```
  B1-9087a004267b	VERIFIED	4|5|6	לא מסווג	G1 G2 S2	φ_t φ_{t+1}	raw/auto_quotes.tsv:14611	Mor:Titi:branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/05_S11_FILE_COVERAGE.md:75	| מבנה C ו־h | `structure/G1`, ‏`G2`, ‏`structure2/S2_h.txt`, ‏`structure_Ch/*.txt`, ‏`joint2/h_clock_check.txt` | ‏C = אחד מאיברי x ב־294. ‏φ_{t+1} = φ_t + h (mod 7) על 1,748/1,748. ‏h_{t+1} = 7 − h_
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:140**
  ```
  B1-e1609ffc8683	FOUND_NOT_VERIFIED	4|5|6	חוק	N3 P091 S11	Δ_{n+1} φ_n φ_{n+1}	raw/auto_quotes.tsv:6871	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md:1057	| P091 | 8 | חוק הפאזה: φ_{n+1} = φ_n + Δ_{n+1} (mod 7). - מתקיים ב־1,748/1,748 ב־S11, ב־4,557/4,557 בכל הקובץ, וב־2,50 | N3 חוק הזמן | מסבירה | חוק הפאזה עקבי עם חוק הזמן |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:142**
  ```
  B1-60b4e51a4318	VERIFIED	4|5|6	לא מסווג	G1 G2 S2	φ_t φ_t+1	raw/curated_quotes.tsv:1391	Mor:Titi:branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/05_S11_FILE_COVERAGE.md:75	| מבנה C ו־h | `structure/G1`, `G2`, `structure2/S2_h.txt`, `structure_Ch/*.txt`, `joint2/h_clock_check.txt` | C = אחד מאיברי x ב־294. φ_t+1 = φ_t + h (mod 7) על 1,748/1,748. h_t+1 = 7 − h_t כש־h_t ∈ 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:143**
  ```
  B1-4c7cf5b57c9b	FOUND_NOT_VERIFIED	4|5|6	לא מסווג	G1 G2	Δ φ_t φ_t+1	raw/curated_quotes.tsv:1395	Mor:Titi:branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/04_BRANCH_BY_BRANCH.md:323	| 8.13 | h הוא **גליל בדיד** ℤ/7 × [1, 39] (273 נקודות, 22 קשתות נצפו). חוק הגליל φ_t+1 = φ_t + Δ (mod 7) על כל 1,748 הקשתות | — | שם (G1, G2) | הוכחה + DATA |
  ```
- **[Mor99] `angel33/limit/maps3/code/make_items.py`:21**
  ```
  'true_n+1_inside': 'φ %s; C,j %d/%d' % (a['time_law_phi_n+1=phi_n+h_n_mod7'], T, T),
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:256**
  ```
  +- **φ_{n+1}**: מ-7 ערכים לערך 1, בהינתן h_n. החוק הוא φ_{n+1} = φ_n + h_n (mod 7) [מוכח] (A1, B7, B21).
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:262**
  ```
  +| משטר | φ_{n+1} = φ_n + h_n (mod 7) | מצבים שנשללים ע"י חסם j (סוג II) | ∣Ω∣ | אילוץ C מול x |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:671**
  ```
  +  - φ: ℤ₇ פועלת לפי h, φ_{n+1} = φ_n + h_n.
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:730**
  ```
  +**Q8.** המידע החיובי והדטרמיניסטי, ומה הוא נותן קדימה: (1) φ_{n+1} = φ_n + h_n (mod 7), בכל המעברים; (2) id_{n+1} = id_n+1 (חריג יחיד 9540, ומבנה YYNN/מונה); (3) מחלקה_{n+1} מ-(φ, h, מחלקה) בפיגור 1–2; (4) z mod K = C−1 ו-z = K·rank + C−1; (5) סוג I: C∉x — בהינתן x נותרים N_A−6 ערכים ל-C; (6) סוג II: j ≤ 4/3 שולל מצבים (בטבלה); (7) לוח: מ-S6 אין הגרלה בערב יום טוב. אלה הפתרונו
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:865**
  ```
  +               'true_n+1_inside': 'φ %s; C,j %d/%d' % (a['time_law_phi_n+1=phi_n+h_n_mod7'], T, T),
  ```

### `theta(t,b)` — אין שורות שעברו סינון רעש


---

## סעיף 4 — Fiber Evolution Law phi(t,b)x

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `F_r( )` | 320 | 4954 |  |
| `fibre map` | 89 | 402 |  |
| `varphi(t,b)x` | 0 | 0 | **רק Claude — אפס במאגר** |
| `(s,C)_{t+1} =` | 98 | 540 |  |

### `(s,C)_{t+1} =` — 48 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:112**
  ```
  P-111	מוכח	MFP §1.4, §3.5 (REG M-O053)	-	**P-111.** **מכפלה משופעת `𝓧 = 𝓑 ⋉ 𝓕`:** - **בסיס הזמן:** `b_t → b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1})`. - **הסיב:** `(s, C)_{t+1} = F_r((s, C)_t)`, עם `|𝓕| = 2,324,784 × 7 = 16,273,488`. [מוכח] *[MFP §1.4, §3.5 (REG M-O053)]*
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0004-recovery_gmr-extracted-transition-Theta-selection-ge.patch`:220**
  ```
  +| מפת הסיב | 42 | ‏**(s, C)_{t+1} = F_r((s, C)_t)**, כאשר r הוא המשטר של b_{t+1} |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__s1-s11-full-recovery-verification-kfc7lq/recovery_gmr/EXTRACTED_TRANSITION_SELECTION.md`:201**
  ```
  | מפת הסיב | 42 | ‏**(s, C)_{t+1} = F_r((s, C)_t)**, כאשר r הוא המשטר של b_{t+1} |
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/IDENTITY_SKEW.md`:27**
  ```
  - ‏(s, C)_{t+1} = F_{r(t+1)}((s, C)_t)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:158**
  ```
  | `B1-959a959f1405` | לא מסווג | ∣ G5-D13 ∣ DDS ∣ חישוב ∣ x_{n+1}∈F(x_n) — מכפלה משופעת ∣ 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (∣𝓑∣=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, ∣𝓕∣=16,273,488 ∣ b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 ∣ — ∣ VERIFIED ∣ S11/K=36,7 ∣ primary ∣ Mor:claude/festive-brow | 1,748/1,748 | 1748/1748 | `T01_PHI_REC@POP-S
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/TRUTH.md`:173**
  ```
  | `B1-4705c5b520e1` | לא מסווג | ∣ G5-D13 ∣ DDS ∣ חישוב ∣ x_{n+1}∈F(x_n) — מכפלה משופעת ∣ 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (∣𝓑∣=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, ∣𝓕∣=16,273,488 ∣ b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 ∣ — ∣ VERIFIED ∣ S11/K=36,7 ∣ primary ∣ Mor:claude/festive-brown-05zgwx:s11_alphabet/A7_skew_product_output.tx
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:42**
  ```
  | ‏`skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}` | [פ] A7 שורה 13 |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-29xco7/files/domain_filter_documentation/agents/G5_claims.md`:31**
  ```
  | G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/festive-brown-05zgwx:s11_alphabet/A7_skew_product_output.txt:7,11-13 | 2026-11-21 |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:137**
  ```
  B1-959a959f1405	VERIFIED	4|5|6	לא מסווג	D13 G5 S11	Δ φ_t φ_t+h φ_{t	raw/auto_quotes.tsv:1661	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:31	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:158**
  ```
  B1-4705c5b520e1	VERIFIED	4|5|6	לא מסווג	A7 D13 G5 S11	Δ φ_t φ_t+h φ_{t	raw/strong_defs.tsv.gz:7179	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:31	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:42**
  ```
  print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/01_POSITIVE_UNITS_v2.md`:935**
  ```
  | M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16, | `s11_alphabet/A7_skew_product_output.txt:12-13` |
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent1_positive_findings/AGENT1_POSITIVE_FINDINGS.md`:607**
  ```
  - **הסיב:** `(s, C)_{t+1} = F_r((s, C)_t)`, עם `|𝓕| = 2,324,784 × 7 = 16,273,488`.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/system_model/MECHANISMS_FOUNDATION_PRINCIPLES.md`:73**
  ```
  - **סיב:** ‏(s, C)_{t+1} = F_r((s, C)_t), עם ‏|𝓕| = 2,324,784 × 7 = 16,273,488.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/01_DS_discrete_dynamical_systems.md`:247**
  ```
  | M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57 | festive-brown-05zgwx | Mor | 2026-11-21;2026-11-20 | קיים ומאומת | קידוד אחר (שני מק
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product_output.txt`:11**
  ```
  skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `corpus/recovered/Mor/_history/0b9a734f1433_A5_claims.tsv`:57**
  ```
  A5-056	DS	מדד	π∘f = g∘π	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟	|F| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t)	computed	s11_alphabet/A7_skew_product_output.txt	12-13	Mor:claude/festive-brown-05zgwx	Mor	2026-11-21	קיים ומאומת	S11 K=7 abc∈QWERTY
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent1_positive_findings/AGENT1_UNITS_INDEX.tsv`:112**
  ```
  P-111	3. המבניות (קידוד, אטלס, שימור, חוקים מבניים)	MFP §1.4, §3.5 (REG M-O053)	**מכפלה משופעת `𝓧 = 𝓑 ⋉ 𝓕`:** - **בסיס הזמן:** `b_t → b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1})`. - **הסיב:** `(s, C)_{t+1} = F_r((s, C)_t)`, עם `|𝓕| = 2,324,784 × 7 = 16,273,488`. [מוכח]
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/M_registry.tsv`:247**
  ```
  M-O053	DS	מדד	π∘f = g∘π	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟	|F| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t)	computed	s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57	festive-brown-05zgwx	Mor	2026-11-21;2026-11-20	קיים ומאומת	קידוד אחר (שני מקורות, מספרים שו
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:780**
  ```
  B	ST-53c941f79de5	4,5,6		POP-S11		FOUND_NOT_VERIFIED (MAIN)	raw/auto_quotes.tsv:1661	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/festive
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:781**
  ```
  B	ST-39dad8408731	10		POP-S11		FOUND_NOT_VERIFIED (MAIN)	raw/auto_quotes.tsv:1661	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/festive-br
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:782**
  ```
  B	ST-6f6ee4c1bccb	11		POP-S11		FOUND_NOT_VERIFIED (MAIN)	raw/auto_quotes.tsv:1661	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/festive-br
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1050**
  ```
  B	ST-b4f561fa2f1c	4,5,6		לא נמצא		UNSCOPED	raw/auto_quotes.tsv:5854	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16, | `s11_alphabet/A7_skew_prod
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1051**
  ```
  B	ST-e59b6f97f7d9	4,5,6		לא נמצא		UNSCOPED	raw/auto_quotes.tsv:5855	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57 | fest
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1673**
  ```
  B	ST-ca4e44e39244	4,5,6		POP-S11		FOUND_NOT_VERIFIED (MAIN)	raw/strong_defs.tsv.gz:7179	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/fest
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1674**
  ```
  B	ST-da8fc9fe7a4a	10		POP-S11		FOUND_NOT_VERIFIED (MAIN)	raw/strong_defs.tsv.gz:7179	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/festive
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1675**
  ```
  B	ST-bd4be91a9716	11		POP-S11		FOUND_NOT_VERIFIED (MAIN)	raw/strong_defs.tsv.gz:7179	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F_{r(t+1)}((s,C)_t); φ_t=φ_{t−1}+h_t (mod 7) על 1,748/1,748 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/festive
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1863**
  ```
  B	ST-9031398b8b72	4,5,6		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:26348	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16, | `s11_alphabet/A7_skew_product_outp
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1864**
  ```
  B	ST-5c34e95a5a14	4,5,6		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:26350	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57 | festive-brow
  ```
- **[Mor] `Kiki2/tree/out/content/4b82e5b0133a.txt`:21247**
  ```
  A1-P-111	agent1_positive_items.tsv (positive inventory, read; numeric items checked on raw)	AGENT1_POSITIVE_FINDINGS (three-agents, 2026-11-22..12-01) ; refs: MFP §1.4, §3.5 (REG M-O053)	מוכח	(see statement)	**P-111.** **מכפלה משופעת `𝓧 = 𝓑 ⋉ 𝓕`:** - **בסיס הזמן:** `b_t → b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1})`. - **הסיב:** `(s, C)_{t+1} = F_r((s, C)_t)`, עם `|𝓕| = 2,324,784 
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:783**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/auto_quotes.tsv	1661		DDS	label	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md	31	_t+1=(φ_t+h_t+1 mod	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:784**
  ```
  cea26b168722	10	δ: S×Σ→𝒫(S) / P(s'|s) / Markov	raw/auto_quotes.tsv	1661		DDS	label	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md	31	∈F(x_n)	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1}=F
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:1096**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/auto_quotes.tsv	5854		M-O053	label	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md	935	_t+1 = (phi_t + h_t+1 mod	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} =
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:2151**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/strong_defs.tsv.gz	7179		DDS	label	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md	31	_t+1=(φ_t+h_t+1 mod	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); 
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:2152**
  ```
  cea26b168722	10	δ: S×Σ→𝒫(S) / P(s'|s) / Markov	raw/strong_defs.tsv.gz	7179		DDS	label	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md	31	∈F(x_n)	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C)_{t+1
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:3102**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/strong_defs.tsv.gz	26348		M-O053	label	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md	935	_t+1 = (phi_t + h_t+1 mod	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:3103**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/strong_defs.tsv.gz	26349		M-O053	label	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md	935	_t+1 = (phi_t + h_t+1 mod	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:681**
  ```
  ST-53c941f79de5	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	POP-S11		1	raw/auto_quotes.tsv:1661	1	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:31		| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s,C
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:682**
  ```
  ST-39dad8408731	cea26b168722	10	δ: S×Σ→𝒫(S) / P(s'|s) / Markov	POP-S11		1	raw/auto_quotes.tsv:1661	1	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:31		| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (s
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:951**
  ```
  ST-b4f561fa2f1c	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	לא נמצא		1	raw/auto_quotes.tsv:5854	1	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md:935		| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:1574**
  ```
  ST-ca4e44e39244	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	POP-S11		1	raw/strong_defs.tsv.gz:7179	1	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:31		| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1}); (
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:1575**
  ```
  ST-da8fc9fe7a4a	cea26b168722	10	δ: S×Σ→𝒫(S) / P(s'|s) / Markov	POP-S11		1	raw/strong_defs.tsv.gz:7179	1	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:31		| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+1});
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:1764**
  ```
  ST-9031398b8b72	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	לא נמצא		2	raw/strong_defs.tsv.gz:26348	2	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md:935		| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT3_KIKI_COMPARISON.md`:36**
  ```
  | | | "skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}" | [פ] ‏`Kiki2/laws_review/main/src/evidence_outputs/A7_skew_product_output.txt` (4fb7ef97) שורה 13 | |
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:7179**
  ```
  label	DDS	table:c1	חישוב | x_n+1∈F(x_n) — מכפלה משופעת | =70, 22 מאוכלסות), 𝓕=31Δ_6×{1..7}, | b_t+1=(φ_t+h_t+1 mod 7, h_t+1); (s,C)_t+1=F_r(t+1)((s,C)_t); φ_t=φ_t−1+h_t (mod 7) על 1,748/1,748 | VERIFIED | primary | Mor:	| G5-D13 | DDS | חישוב | x_{n+1}∈F(x_n) — מכפלה משופעת | 𝓧=𝓑⋉𝓕, 𝓑=ℤ/7×T (|𝓑|=70, 22 מאוכלסות), 𝓕=31Δ₆×{1..7}, |𝓕|=16,273,488 | b_{t+1}=(φ_t+h_{t+1} mod 7, h_{t+
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:26348**
  ```
  label	M-O053	table:c0	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקו	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ;
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:26350**
  ```
  label	M-O053	table:c0	[col=מזהה] אובייקט: מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | ערך / נוסחה: ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_t) | תג במק	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} m
  ```

### `F_r( )` — 47 שורות ייחודיות

- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:11**
  ```
  SEED = 20261113; ALPHA = Fr(5, 100)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:25**
  ```
  mu0 = {m: Fr(int(Mi[m][iu].sum()), NP) for _, m in A_TESTS}
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:39**
  ```
  obsA = {t: Fr(int(a_stat(ident, m)), L) for t, m in A_TESTS}
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:45**
  ```
  c2 = Fr(cov * cov, va * vb); sg = 1 if cov > 0 else (-1 if cov < 0 else 0); sc = 10 ** 12
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:46**
  ```
  obsB_exact[t] = dict(cov_sign=sg, c2=c2, value_6dp=dec(Fr(sg * isqrt(c2.numerator * sc * sc // c2.denominator), sc)))
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:63**
  ```
  ext = sum(1 for x in v.tolist() if abs(Fr(x) - c) >= abs(obs_sum - c))
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:64**
  ```
  pm = Fr(int(v.sum()), B * L)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:66**
  ```
  perm_sd_6dp=dec(Fr(float(np.std(v / L, ddof=1))).limit_denominator(10 ** 9)), extreme_count=ext, p_exact=fstr(Fr(ext + 1, B + 1)), p_6dp=dec(Fr(ext + 1, B + 1)))
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:71**
  ```
  perm_mean_6dp=dec(Fr(float(mu)).limit_denominator(10 ** 12)), perm_sd_6dp=dec(Fr(float(v.std(ddof=1))).limit_denominator(10 ** 12)),
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:72**
  ```
  extreme_count=ext, p_exact=fstr(Fr(ext + 1, B + 1)), p_6dp=dec(Fr(ext + 1, B + 1)))
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:74**
  ```
  order = sorted(res, key=lambda t: (Fr(res[t]["p_exact"]), t)); m_ = len(order); stop = False
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:77**
  ```
  if not stop and Fr(res[t]["p_exact"]) <= thr: res[t]["holm_reject"] = True
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:80**
  ```
  put("O2_tests_total", m_); put("O2_min_attainable_p_exact", fstr(Fr(1, B + 1)))
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:81**
  ```
  put("O2_min_p_below_first_holm_threshold", Fr(1, B + 1) <= ALPHA / m_)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation3/i3_order.py`:83**
  ```
  put("O2_unadjusted_p_le_alpha", [t for t in order if Fr(res[t]["p_exact"]) <= ALPHA])
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:112**
  ```
  P-111	מוכח	MFP §1.4, §3.5 (REG M-O053)	-	**P-111.** **מכפלה משופעת `𝓧 = 𝓑 ⋉ 𝓕`:** - **בסיס הזמן:** `b_t → b_{t+1} = (φ_t + h_{t+1} mod 7, h_{t+1})`. - **הסיב:** `(s, C)_{t+1} = F_r((s, C)_t)`, עם `|𝓕| = 2,324,784 × 7 = 16,273,488`. [מוכח] *[MFP §1.4, §3.5 (REG M-O053)]*
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0004-recovery_gmr-extracted-transition-Theta-selection-ge.patch`:220**
  ```
  +| מפת הסיב | 42 | ‏**(s, C)_{t+1} = F_r((s, C)_t)**, כאשר r הוא המשטר של b_{t+1} |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A8b_cloud_31Delta6.py`:54**
  ```
  M = [[Fr(v) for v in r] for r in M]; m = len(M[0]); piv = []; r = 0
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:31**
  ```
  M = [[Fr(a - b) for a, b in zip(v, Vs[0])] for v in Vs[1:]]; r = 0
  ```
- **[Mor99] `Titi/batch9_geometric_study/files/6_layer_checks.py`:93**
  ```
  n = len(Mx); Mx = [[Fr(int(v)) for v in r] for r in Mx]; c = [Fr(1)]; Mk = [[Fr(0)] * n for _ in range(n)]
  ```
- **[Mor99] `Titi/batch9_geometric_study/files/6_layer_checks.py`:94**
  ```
  I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
  ```
- **[Mor99] `Titi/batch9_geometric_study/files/6_layer_checks.py`:138**
  ```
  k_ = int(np.argmax(dm2 / du2)); rmax = Fr(int(dm2[k_]), int(du2[k_]))
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__s1-s11-full-recovery-verification-kfc7lq/recovery_gmr/EXTRACTED_TRANSITION_SELECTION.md`:201**
  ```
  | מפת הסיב | 42 | ‏**(s, C)_{t+1} = F_r((s, C)_t)**, כאשר r הוא המשטר של b_{t+1} |
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:76**
  ```
  RHO = [Fr(int(a), int(b)) for a, b in zip(NUM, DEN)]
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:119**
  ```
  bc = [Fr(sum(r[k] for r in R), len(R)) for k in range(8)]
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:120**
  ```
  cov = [[Fr(sum((r[a] - bc[a]) * (r[b] - bc[b]) for r in R), len(R)) for b in range(8)] for a in range(8)]
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:133**
  ```
  log("[3A] conv(E_phi) phi=%d: affine dimension %s, vertices %s, normalized volume %s = %s of P_128" % (g, da.group(1), nv.group(1), vo.group(1), Fr(int(vo.group(1)), cert["claimed"]["normalized_volume"])))
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:146**
  ```
  s = np.isin(h, g_); log("[3B] direct comparison group %s (n=%d): mean ||v||_1 = %s, mean ||v||_2^2 = %s, mean ||v||_inf = %s" % (lab, s.sum(), Fr(int(L1[s].sum()), int(s.sum())), Fr(int(L2s[s].sum()), int(s.sum())), Fr(int(Li[s].sum()), int(s.sum()))))
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:149**
  ```
  log("[3B] lag k=%2d: mean v_n.v_n+k = %s ; mean cos = %.6f ; mean ||v_n - v_n+k||_1 = %s" % (k, Fr(int(d.sum()), len(d)), cs.mean(), Fr(int(dl.sum()), len(dl))))
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:154**
  ```
  log("[3B] D1(dn=k), k=1..%d: %s" % (KX, ", ".join("%d:%s" % (k, Fr(int(DA[KA == k].sum()), int((KA == k).sum()))) for k in range(1, KX + 1))))
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:168**
  ```
  for g in HV: log("[3C] h_n+1=%d: Delta %s ; mean rho = %s" % (g, dist(DEL[h == g]), sum((RHO[i] for i in np.nonzero(h == g)[0]), Fr(0)) / int((h == g).sum())))
  ```
- **[Mor99] `Titi/geometric_study/4_time_layer.py`:172**
  ```
  if s.any(): log("[3C] (j_n, j_n+1) = (%d, %d): n=%d ; Delta %s ; mean rho = %s" % (a, b, s.sum(), dist(DEL[s]), sum((RHO[i] for i in np.nonzero(s)[0]), Fr(0)) / int(s.sum())))
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package.zip ! simplex_identity_package/simplex_identity/rejected/time_layer_S11.py`:125**
  ```
  CENT = [Fr(csum[k], 8 * wsum) for k in range(8)]
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package.zip ! simplex_identity_package/simplex_identity/rejected/time_layer_S11.py`:190**
  ```
  bc = [Fr(sum(r[k] for r in rows_g), len(rows_g)) for k in range(8)]
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package.zip ! simplex_identity_package/simplex_identity/rejected/time_layer_S11.py`:191**
  ```
  cov = [[Fr(sum((r[a] - bc[a]) * (r[b] - bc[b]) for r in rows_g), len(rows_g)) for b in range(8)] for a in range(8)]
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package.zip ! simplex_identity_package/simplex_identity/rejected/time_layer_S11.py`:211**
  ```
  (" = %s of P_128" % Fr(int(vo), 33693524850)) if (da == "7" and vo != "?") else ""))
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package.zip ! simplex_identity_package/simplex_identity/rejected/time_layer_S11.py`:223**
  ```
  a = np.sort(a); f = lambda q: int(a[min(len(a) - 1, int(q * (len(a) - 1)))]); return "min %d q25 %d med %d q75 %d max %d mean %s=%.3f" % (a[0], f(.25), f(.5), f(.75), a[-1], Fr(int(a.sum()), len(a)), a.mean())
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package.zip ! simplex_identity_package/simplex_identity/rejected/time_layer_S11.py`:231**
  ```
  log("[2B] v_n . v_n+1 (exact integers): mean %s = %.3f ; negative %d, zero %d, positive %d ; mean cos %.4f" % (Fr(int(DOT1.sum()), len(DOT1)), DOT1.mean(), int((DOT1 < 0).sum()), int((DOT1 == 0).sum()), int((DOT1 > 0).sum()), cosv.mean()))
  ```
- **[Mor] `corpus/recovered/Mor/_history/60006f820cfe_time_layer_S11.py`:73**
  ```
  n = len(Mx); Aug = [[Fr(x) for x in Mx[i]] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]; d = Fr(1)
  ```
- **[Mor] `corpus/recovered/Mor/_history/60006f820cfe_time_layer_S11.py`:260**
  ```
  log("[2B] h=%2d n=%4d %-5s mean %s = %.3f ; min %d q25 %d median %d q75 %d max %d" % (g, s.sum(), nm, Fr(int(a_.sum()), len(a_)), a_.mean(), a_[0], qn(.25), qn(.5), qn(.75), a_[-1]))
  ```
- **[Mor] `corpus/recovered/Mor/_history/60006f820cfe_time_layer_S11.py`:270**
  ```
  rho_ex = [Fr(int(a), int(b)) for a, b in zip(np.abs(np.diff(Y, axis=0)).sum(1), np.abs(np.diff(X, axis=0)).sum(1) + np.abs(np.diff(Cv)))]
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/IDENTITY_SKEW.md`:27**
  ```
  - ‏(s, C)_{t+1} = F_{r(t+1)}((s, C)_t)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! inputs/investigation2_original/examiner_recomputation/scripts/stage0_core.py`:151**
  ```
  n = len(M); M = [[Fr(c) for c in row] + [Fr(vv)] for row, vv in zip(M, v)]
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! inputs/investigation2_original/examiner_recomputation/scripts/stage0_core.py`:162**
  ```
  slack_j = sum(Fr(A[j][c]) * v[c] for c in range(6)) - b[j]
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! inputs/investigation2_original/examiner_recomputation/scripts/stage0_core.py`:170**
  ```
  M = [[Fr(c) for c in row] for row in M]; n = len(M); d = Fr(1)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! inputs/investigation2_original/examiner_recomputation/scripts/stage0_core.py`:173**
  ```
  if p is None: return Fr(0)
  ```

### `fibre map` — 44 שורות ייחודיות

- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:42**
  ```
  | ‏`skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}` | [פ] A7 שורה 13 |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:8695**
  ```
  token	w	so each fibre maps to the other fibre	paren	for every w in {0,1}: w-bar = 1-w != w (so each fibre maps to the other fibre): True	Mor:Titi:branch_docs/Mor/dazzling-edison-5c0ijv/simplx/outputs/q06_A3.txt	6	7
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:493**
  ```
  f	4	f.fibre	f = גודל הסיב (fibre size) של Φ, 1..7	out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}")	Mor:Titi:branch_docs/Mor/dazzling-edison-5c0ijv/simplx/simplx_package.zip :: code/q06_A3.py	23	2026-11-18..2026-12-04	session_01BnjUbJVW58xCsP8TtJ6V3C;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt	claude	328	2026
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:42**
  ```
  print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/01_POSITIVE_UNITS_v2.md`:935**
  ```
  | M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16, | `s11_alphabet/A7_skew_product_output.txt:12-13` |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/01_DS_discrete_dynamical_systems.md`:247**
  ```
  | M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57 | festive-brown-05zgwx | Mor | 2026-11-21;2026-11-20 | קיים ומאומת | קידוד אחר (שני מק
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product_output.txt`:11**
  ```
  skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `corpus/recovered/Mor/_history/0b9a734f1433_A5_claims.tsv`:57**
  ```
  A5-056	DS	מדד	π∘f = g∘π	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟	|F| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t)	computed	s11_alphabet/A7_skew_product_output.txt	12-13	Mor:claude/festive-brown-05zgwx	Mor	2026-11-21	קיים ומאומת	S11 K=7 abc∈QWERTY
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/M_registry.tsv`:247**
  ```
  M-O053	DS	מדד	π∘f = g∘π	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟	|F| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t)	computed	s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57	festive-brown-05zgwx	Mor	2026-11-21;2026-11-20	קיים ומאומת	קידוד אחר (שני מקורות, מספרים שו
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7638**
  ```
  P2-007637	PG-C6	PG	חישוב	term	התאמה מלאה	 ⏎ out("\n--- branches (pure logic, then counts) ---") ⏎ # exhaustive logical check on the 2 fibres: if 3rd coord = 1-w then fibre w maps into fibre 1-w ⏎ logic = all((1 - w) != w for w in (0, 1)) ⏎ out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}")	simplx/code/q06_A3.py:21	claude/dazzling-e
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/simplx_package/code/q06_A3.py`:23**
  ```
  out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}")
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1050**
  ```
  B	ST-b4f561fa2f1c	4,5,6		לא נמצא		UNSCOPED	raw/auto_quotes.tsv:5854	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16, | `s11_alphabet/A7_skew_prod
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1051**
  ```
  B	ST-e59b6f97f7d9	4,5,6		לא נמצא		UNSCOPED	raw/auto_quotes.tsv:5855	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57 | fest
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1863**
  ```
  B	ST-9031398b8b72	4,5,6		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:26348	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות, מספרים שונים): 31Δ_6×{1..7}, אותן 16, | `s11_alphabet/A7_skew_product_outp
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:1864**
  ```
  B	ST-5c34e95a5a14	4,5,6		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:26350	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_product_output.txt:12-13 ‖ s11_alphabet/FINAL_ANSWERS.md:57 | festive-brow
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:1096**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/auto_quotes.tsv	5854		M-O053	label	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md	935	_t+1 = (phi_t + h_t+1 mod	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} =
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:3102**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/strong_defs.tsv.gz	26348		M-O053	label	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md	935	_t+1 = (phi_t + h_t+1 mod	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+
  ```
- **[Mor] `Kiki2/tree/out/content/6768af80e14f.txt`:3103**
  ```
  f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	raw/strong_defs.tsv.gz	26349		M-O053	label	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md	935	_t+1 = (phi_t + h_t+1 mod	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:951**
  ```
  ST-b4f561fa2f1c	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	לא נמצא		1	raw/auto_quotes.tsv:5854	1	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md:935		| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:952**
  ```
  ST-e59b6f97f7d9	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	לא נמצא		1	raw/auto_quotes.tsv:5855	1	Mor:Titi:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:247		| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:1764**
  ```
  ST-9031398b8b72	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	לא נמצא		2	raw/strong_defs.tsv.gz:26348	2	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS.md:935		| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/raw/statements.tsv`:1765**
  ```
  ST-5c34e95a5a14	f0885f179ae5	4,5,6	s_{t+1} = (s_t + Δ) mod K	לא נמצא		1	raw/strong_defs.tsv.gz:26350	1	Mor:Titi:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:247		| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, 
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT3_KIKI_COMPARISON.md`:36**
  ```
  | | | "skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}" | [פ] ‏`Kiki2/laws_review/main/src/evidence_outputs/A7_skew_product_output.txt` (4fb7ef97) שורה 13 | |
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:26348**
  ```
  label	M-O053	table:c0	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקו	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ;
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:26350**
  ```
  label	M-O053	table:c0	[col=מזהה] אובייקט: מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | ערך / נוסחה: ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_t) | תג במק	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} m
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:5854**
  ```
  label	M-O053	1	מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקו	table:c0	| M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1})
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:5855**
  ```
  label	M-O053	1	[col=מזהה] אובייקט: מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | ערך / נוסחה: ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_	table:c0	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:232**
  ```
  skew_product	Mor	4f8001cbbffb	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/simplx_package/code/q06_A3.py	23	out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8666**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	41703	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies):13` — skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8703**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	44251	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies):13` — skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:10588**
  ```
  skew_product	Mor	d58bef10ef4e	Kiki2/tree/out/content/59bc2243fb04.txt	38069	b Latin letter with sub/superscript (and bare in math context) claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies) 13 skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:10624**
  ```
  skew_product	Mor	d58bef10ef4e	Kiki2/tree/out/content/59bc2243fb04.txt	41008	r Latin letter with sub/superscript (and bare in math context) claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies) 13 skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:12733**
  ```
  skew_product	Mor	5d3410820f9f	archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/auto_meanings.tsv	4067	label M-O053 1 3 2 strong fibre כפלה mod phi δ שופעת מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = #δ_# × {#..#} ≅ 𝒟 | = # x # = # ; base map b_t -> b_t+# = (phi_t + h_t+# mod #, h_t+#) ; fibre map (s,c)_t+# = f_r((s,c)_t) | קיים ו Mor:Titi:branch_docs/Mor/serene-
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:17046**
  ```
  skew_product	Mor	55caa4545446	Kiki2/tree/out/content/c63f672c608c.txt	5854	label M-O053 1 מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקו table:c0 | M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 232
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:17047**
  ```
  skew_product	Mor	55caa4545446	Kiki2/tree/out/content/c63f672c608c.txt	5855	label M-O053 1 [col=מזהה] אובייקט: מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ_6 × {1..7} ≅ 𝒟 | ערך / נוסחה: ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_t+1 = (phi_t + h_t+1 mod 7, h_t+1) ; fibre map (s,C)_t+1 = F_r((s,C)_ table:c0 | M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:28057**
  ```
  skew_product	Mor	80effa29e977	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/truth_v2/token_occurrence_index.tsv	1420	MEA-8165f183 f Mor Titi branch_docs/Mor/dazzling-edison-5c0ijv/simplx/simplx_package.zip :: code/q06_A3.py 23 "out(f""for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}"")"   raw/curated_quotes.tsv:2997
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:31540**
  ```
  skew_product	Mor	7c60cfc7eb3d	corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/tokens_meanings.tsv	493	f 4 f.fibre f = גודל הסיב (fibre size) של Φ, 1..7 out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}") Mor:Titi:branch_docs/Mor/dazzling-edison-5c0ijv/simplx/simplx_package.zip :: code/q0
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:31654**
  ```
  skew_product	Mor	ecaf0a3b0fd4	archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/curated_quotes.tsv	3121	token f f.fibre f = גודל הסיב (fibre size) של Φ, 1..7 out(f"for every w in {{0,1}}: w-bar = 1-w != w (so each fibre maps to the other fibre): {logic}") Mor:Titi:branch_docs/Mor/dazzling-edison-5c0ijv/simplx/simplx_package.zip :: code/q06_A3.py 2
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:32057**
  ```
  skew_product	Mor	7e8884dd7763	Kiki2/tree/out/content/b01d569d4cdd.txt	1050	B ST-b4f561fa2f1c 4,5,6  לא נמצא  UNSCOPED raw/auto_quotes.tsv:5854 | M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מקורות
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:32058**
  ```
  skew_product	Mor	7e8884dd7763	Kiki2/tree/out/content/b01d569d4cdd.txt	1051	B ST-e59b6f97f7d9 4,5,6  לא נמצא  UNSCOPED raw/auto_quotes.tsv:5855 | M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_ske
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:32186**
  ```
  skew_product	Mor	7e8884dd7763	Kiki2/tree/out/content/b01d569d4cdd.txt	1863	B ST-9031398b8b72 4,5,6  לא נמצא  UNSCOPED raw/strong_defs.tsv.gz:26348 | M-O053 | DS | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | \|F\| = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | קיים ומאומת | קידוד אחר (שני מק
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:32187**
  ```
  skew_product	Mor	7e8884dd7763	Kiki2/tree/out/content/b01d569d4cdd.txt	1864	B ST-5c34e95a5a14 4,5,6  לא נמצא  UNSCOPED raw/strong_defs.tsv.gz:26350 | M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:33773**
  ```
  skew_product	Mor	bc0f746f2232	branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md	247	| M-O053 | π∘f = g∘π | מכפלה משופעת 𝓧 = 𝓑 ⋉ 𝓕, 𝓕 = 31Δ₆ × {1..7} ≅ 𝒟 | ∣F∣ = 2324784 x 7 = 16273488 ; base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}) ; fibre map (s,C)_{t+1} = F_r((s,C)_t) | computed | s11_alphabet/A7_skew_p
  ```

### `varphi(t,b)x` — אין שורות שעברו סינון רעש


---

## סעיף 5 — System State (b,x)

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `(b,x) in BxX` | 0 | 0 | **רק Claude — אפס במאגר** |
| `X_t = (s,C,phi,h)` | 109 | 5085 |  |
| `(omega,x)` | 0 | 0 | אפס |
| `(u,omega,x)` | 0 | 0 | אפס |

### `(b,x) in BxX` — אין שורות שעברו סינון רעש

### `X_t = (s,C,phi,h)` — 56 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/_history/039284d4ad1e_README.md`:46**
  ```
  **המצב המשותף:** x_t = (s_t, C_t, p_t) ∈ Δ(31,7) × [7] × ℤ/7. גודל המרחב הוא 113,914,416. התווית h_t יושבת על הקשת.
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:77**
  ```
  U00076	G4_claims	C_report	01191de69712	77	T	G4-061	0		1,748 S11	G00076	| G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \\|𝓑\\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+h_t (mod 7); מתקיים ב-1,748/1,748 צעדים; σ(φ,·)=(φ+h′,h′) — זהות לוח-שנה | **הוכח** | VERIFIED | S11/K=36,7 | primary | Mor:claude/upbeat-brown-osjnq5:system_ide
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2894**
  ```
  U02893	A4_report	C_report	3e0af972e11b	20	H		0			G02639	\"\"\"- **DS:** X_t=(s_t,C_t,φ_t,h_t), \"\"\"\"חוק הבסיס\"\"\"\" φ_t ≡ φ_{t−1}+h_t (mod 7), \"\"\"\"מכפלה משופעת\"\"\"\" 𝓑⋉𝓕, δs_t∈A₆, SFT, ζ(z)=1/det(I−zA), \"\"\"\"גרף המסלול\"\"\"\" b₀,b₁, GLMY.\"\"\"	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/work_in_progr
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/IDENTITY_SKEW.md`:11**
  ```
  ‏X_t = (s_t, C_t, φ_t, h_t). יש לו 10 קואורדינטות שלמות.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-29xco7/files/domain_filter_documentation/agents/G4_claims.md`:77**
  ```
  | G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+h_t (mod 7); מתקיים ב-1,748/1,748 צעדים; σ(φ,·)=(φ+h′,h′) — זהות לוח-שנה | **הוכח** | VERIFIED | S11/K=36,7 | primary | Mor:claude/upbeat-brown-osjnq5:system_identity/REPORT.md:42-46,156 | 2026-11-20 |
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:4173**
  ```
  P1-004172	PG-M5	PG	מדד	term	התאמה מלאה	"""X1 - ONE clock, ONE state: s, C, h (with phase p) together. S11 only. Exact integer/rational arithmetic except where marked. ⏎  Clock: the event index t = 1..1749 (each event is one point). Phase p_t = (weekday - Tuesday) mod 7 (Tue = 0, Sat = 4). ⏎  PART A  full state x_t = (s_t, C_t, h_t, p_t), s_t in Delta (lattice point of the simpl
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:6**
  ```
  B1-e9b230226c74	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/auto_quotes.tsv:1596	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G4_claims.md:77	| G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+h_t (mod 7); מתקיים ב-1,748/1,7
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:63**
  ```
  B1-dc610c2fe294	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/strong_defs.tsv.gz:157600	Mor:claude/upbeat-archimedes-lhx59l:mapping/sources_inventory/marker_lines.tsv:105	01191de697125a0619d2da22e3b5df4eae43f8d3 md 77 he_law | G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:64**
  ```
  B1-4250925d5446	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/strong_defs.tsv.gz:157802	Mor:claude/upbeat-archimedes-lhx59l:mapping/sources_inventory/units.tsv:77	01191de697125a0619d2da22e3b5df4eae43f8d3 md 77 T G4-061  1,748 S11 | G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:65**
  ```
  B1-d2d2686caf1b	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/strong_defs.tsv.gz:158071	Mor:claude/upbeat-archimedes-lhx59l:mapping/sources_inventory/registry_enriched.tsv:77	U00076 G4_claims C_report 01191de69712 77 T G4-061 0  1,748 S11 G00076 | G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \\|𝓑\\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:66**
  ```
  B1-053e0dce7dd2	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/strong_defs.tsv.gz:158176	Mor:claude/upbeat-archimedes-lhx59l:mapping/sources_inventory/registry.tsv:77	U00076 G4_claims C_report 01191de69712 77 T G4-061 0  1,748 S11 G00076 | G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:94**
  ```
  B1-55053d39adb5	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/strong_defs.tsv.gz:7147	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G4_claims.md:77	| G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+h_t (mod 7); מתקיים ב-1,748/
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/by_population/POP-S11.tsv`:114**
  ```
  B1-db9b3fc0b2d0	FOUND_NOT_VERIFIED	1|12	אסימון	G4 S11	σ φ φ_t φ_{t	raw/weak_usage.tsv:8443	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G4_claims.md:77	| G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+h_t (mod 7); מתקיים ב-1,748/1,74
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:1433**
  ```
  label	GLMY	x_t → x_t+1	revparen	| PG-M5 | X1, שעון אחד ומצב אחד: s, C, h (עם פאזה p) יחד, S11 בלבד. השעון: אינדקס האירוע t = 1..1749; הפאזה p_t = (יום בשבוע − שלישי) mod 7 (שלישי = 0, שבת = 4). חלק A: המצב המלא x_t = (s_t, C_t, h_t, p_t), כאשר s_t ∈ Δ (נקודת סריג של הסימפלקס, s₀..s	Mor:@050fcc8881:domain_documentation_K7/interim_report/04_other_objects.md	2646	10
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:3107**
  ```
  label	QWERTY	s0..s6, sum 31	paren	x_t = (s_t, C_t, h_t),  s_t = gaps of QWERTY (s0..s6, sum 31),  C_t = Abc,	Mor:origin/simplx:simplx/joint/joint_check.py	2	1
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:8426**
  ```
  token	h	עם פאזה p	paren	| PG-M5 | X1, שעון אחד ומצב אחד: s, C, h (עם פאזה p) יחד, S11 בלבד. השעון: אינדקס האירוע t = 1..1749; הפאזה p_t = (יום בשבוע − שלישי) mod 7 (שלישי = 0, שבת = 4). חלק A: המצב המלא x_t = (s_t, C_t, h_t, p_t), כאשר s_t ∈ Δ (נקודת סריג של הסימפלקס, s₀..s	Mor:@050fcc8881:domain_documentation_K7/interim_report/04_other_objects.md	2646	12
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:8443**
  ```
  token	h_t	mod 7	paren	| G4-061 | DDS | חישוב | x_{n+1}=f(x_n) — חוק הבסיס (מכפלה משופעת) | בסיס 𝓑=ℤ/7×H, \|𝓑\|=70; X_t=(s_t,C_t,φ_t,h_t) | d_t=d_{t−1}+h_t, φ_t≡φ_{t−1}+h_t (mod 7); מתקיים ב-1,748/1,748 צעדים; σ(φ,·)=(φ+h′,h′) — זהות לוח-שנה | **הוכח** | VERIFIED | S11/K=3	Mor:Titi:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G4_claims.md
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1226**
  ```
  P1-009373	CO-K3	CO	בדיקה	התאמה מלאה	רכיבי האיבר: ‏s_t = (Q−1, W−Q−1, E−W−1, R−E−1, T−R−1, y−T−1, 37−y) ∈ 31Δ₆ ∩ ℤ⁷, ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏C_t = Abc ∈ [7] = {1,…,7}, בלי מבנה של חבורה; ‏φ_t = d_t mod 7 ∈ ℤ/7, כאשר d_t הוא מספר הימים מיום שלישי 2026-11-03 (שלישי = 0, שבת = 4).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; א
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1227**
  ```
  P1-009381	CO-K3	CO	בדיקה	התאמה מלאה	‏s ≥ 0 בכל הרכיבים ו-C ∈ {1..7}. ‏∣𝓕∣ = C(37,6)·7; ‏∣𝓑∣ = 7·∣H∣; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣. ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6); ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷) × [7]∣; ‏∣𝓑∣ = ∣ℤ/7 × H∣; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣. חוק הבסיס (בסיס של מכפלה מעוותת): φ_t = φ_{t−1} + h_t mod 7 ו-d_t = d_{t−1} + h_t.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכל
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1228**
  ```
  P1-009401	CO-K3	CO	בדיקה	התאמה מלאה	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אוב
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1229**
  ```
  P1-009416	CO-K3	CO	בדיקה	התאמה מלאה	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אוב
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1230**
  ```
  P1-009427	CO-K3	CO	בדיקה	התאמה מלאה	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אוב
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4032**
  ```
  P2-014795	DS-C1	DS	חישוב	התאמה מלאה	סחיפה ממוצעת לפי משטר: ב-R1 הסחיפה ≈ 0 (∣δ̄∣ ≤ 0.14); ב-R3 גדולה יותר (d₀ = −0.815, ‏d₃ = +0.916), אבל רק על 119 צעדים — תיאור. החוק המדויק היחיד שנמצא במערכת הוא חוק הבסיס; ברכיב הסיב לא נמצאה פעולת חבורה, חבורה למחצה או הזזה קבועה בתנאי שפה על (r, C).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; או
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4745**
  ```
  P1-009371	DS-C4	DS	חישוב	התאמה מלאה	טבלת הטענות על האינדקס: B1 — חוק הבסיס מתקיים ב-1,748/1,748; הוכח, אבל טאוטולוגי. B2 — גרף המסלול הוא מסלול פשוט עם b₀ = 1 ו-b₁ = 0; נובע מ-A2. B3 — ‏S₇ פועלת על s_{t−1} → s_t רק ב-3 מתוך 1,748; הופרך. B4 — ‏δs נקבע על ידי (r, C), ‏(r, C, C′) או (r, C, C′, φ, h); הופרך: אין קבוצה חד-ערכית בגודל 2 ומעלה.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4747**
  ```
  P1-009378	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		- גרף המשטרים, בלי לולאות: ‏H₀ = 1, ‏H₁ = 0, ‏H₂ = 0. ⏎ - גרף הבסיס (22 קודקודים, 44 קשתות): ‏H₀ = 1, ‏H₁ = 15. החישוב: ‏dim Ω₂ = 14, ודרגת ‏∂₂ על Ω₂ היא 8. לכן ‏H₁ = 44 − 21 − 8 = 15. מספר המעגלים ה
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4749**
  ```
  P1-009382	DS-C4	DS	חישוב	התאמה מלאה	מספר נקודות X_t השונות, זוגות (s_t, C_t) השונים וערכי s_t השונים מתוך n; יחס המילוי של 𝒳 ושל 𝓕. גרף המסלול על הנקודות השונות: n קודקודים, n−1 צלעות, דרגת כניסה ויציאה לכל היותר 1, ‏b₀ = 1, ‏b₁ = 0 (מסלול פשוט), נובע מכך שכל הנקודות שונות. המרחבים: n, ‏H, ‏∣𝓕∣, ‏∣𝓑∣, ‏∣𝒳∣ ומספר תאי הבסיס המאוכלסים.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4750**
  ```
  P1-009383	DS-C4	DS	חישוב	התאמה מלאה	מספר נקודות X_t השונות, זוגות (s_t, C_t) השונים וערכי s_t השונים מתוך n; יחס המילוי של 𝒳 ושל 𝓕. גרף המסלול על הנקודות השונות: n קודקודים, n−1 צלעות, דרגת כניסה ויציאה לכל היותר 1, ‏b₀ = 1, ‏b₁ = 0 (מסלול פשוט), נובע מכך שכל הנקודות שונות. המרחבים: n, ‏H, ‏∣𝓕∣, ‏∣𝓑∣, ‏∣𝒳∣ ומספר תאי הבסיס המאוכלסים.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4751**
  ```
  P1-009402	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 174
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4752**
  ```
  P1-009417	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	Valid	distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4753**
  ```
  P1-009428	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	11 is a reduced test run	distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory g
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:7368**
  ```
  P2-014778	PG-C1	PG	חישוב	התאמה מלאה	השורה התחתונה: שלוש ה"הוכחות" — האלגברית, הגאומטרית של פוליטופי הצעדים והקומבינטורית — מחושבות כולן על האינדקס (B3–B11), ואף אחת מהן אינה בדיקה במרחב p_i ↔ p_j. הטענות על הענן (A1–A11) הן זהות המרחב: מנייה, ממד, ריבוד, קליפה, מרחקים וחפיפת תת-עננים. לא בוצעה גרסה מרחבית של שלוש ההוכחות.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:8646**
  ```
  P2-014810	PG-C5	PG	חישוב	התאמה מלאה	הכלים הגאומטריים והאלגבריים של החישוב: קליפה קמורה, פירוק דלוני, תכנון ליניארי ואלגברה מדויקת.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		from fractions import Fraction ⏎ import numpy as np, pandas as pd, openpyxl ⏎ from scipy.spatial import ConvexHul
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10179**
  ```
  P1-004172	PG-M5	PG	מדד	התאמה מלאה	X1 – שעון אחד, מצב אחד: s, C, h (עם פאזה p) יחד. S11 בלבד. אריתמטיקה שלמה/רציונלית מדויקת למעט היכן שמסומן. שעון: אינדקס האירוע t = 1..1749 (כל אירוע נקודה אחת). פאזה p_t = (יום בשבוע − שלישי) mod 7 (שלישי = 0, שבת = 4). חלק A: המצב המלא x_t = (s_t, C_t, h_t, p_t), s_t ∈ Δ (נקודת סריג של הסימפלקס, s_0..s_6, סכום 31). A1: מצבים שונים וגרף המעבר 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10445**
  ```
  P2-007911	PG-M5	PG	מדד	התאמה מלאה	X1, שעון אחד ומצב אחד: s, C, h (עם פאזה p) יחד, S11 בלבד. השעון: אינדקס האירוע t = 1..1749; הפאזה p_t = (יום בשבוע − שלישי) mod 7 (שלישי = 0, שבת = 4). חלק A: המצב המלא x_t = (s_t, C_t, h_t, p_t), כאשר s_t ∈ Δ (נקודת סריג של הסימפלקס, s₀..s₆, Σ = 31); A1: מצבים שונים וגרף המעברים המשותף x_t → x_{t+1}; A2: הומולוגיית מסלולים מכוונת (GLMY) של הגר
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10488**
  ```
  P2-014761	PG-M5	PG	מדד	התאמה מלאה	טבלת המרחבים: ‏𝓑 = ℤ/7 × H, גודל 70, מאוכלסים 22; ‏𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); ‏𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	[10:§1]	∣---∣---∣---∣---∣---∣ 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10493**
  ```
  P2-014781	PG-M5	PG	מדד	התאמה מלאה	ההרמה ל-36Δ₇: חושב רק pos(C), והנקודה ב-36Δ₇ עצמה לא נבנתה כווקטור. הייצוג הנכון של האיבר בענן, לפי ההגדרה שניתנה, הוא p_t = (s_t, C_t, φ_t, h_t) ∈ (31Δ₆ ∩ ℤ⁷) × [7] × ℤ/7 × H; במלואו הוא הופיע רק בבדיקות הייחודיות והממד, ובגאומטריה הופיע רק s.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S1
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10496**
  ```
  P2-014785	PG-M5	PG	מדד	התאמה מלאה	טבלת הרכיבים: s_t = (Q−1, W−Q−1, E−W−1, R−E−1, T−R−1, y−T−1, 37−y) ∈ 31Δ₆ ∩ ℤ⁷, ‏∣·∣ = C(37,6) = 2,324,784; ‏C_t = Abc ∈ [7] = {1,…,7}, בלי מבנה של חבורה; ‏φ_t = d_t mod 7 ∈ ℤ/7, כאשר d_t הוא מספר הימים מיום שלישי 2026-11-03 (שלישי = 0, שבת = 4).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10497**
  ```
  P2-014786	PG-M5	PG	מדד	התאמה מלאה	טבלת המרחבים: בסיס 𝓑 = ℤ/7 × H, גודל 70, ‏22 תאים מאוכלסים; סיב 𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); כולל 𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		∣---∣---∣---
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10501**
  ```
  P2-014813	PG-M5	PG	מדד	התאמה מלאה	‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6); ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 7·C(37,6); ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 7·∣H∣; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣. חוק הבסיס (בסיס המכפלה המשופעת): φ_t = φ_{t−1} + h_t mod 7 ו-d_t = d_{t−1} + h_t.	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		assert (s >= 0).all() 
  ```
- **[Mor] `branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package.zip ! s11_alphabet/A2_where.py`:1**
  ```
  # A2: where the 1,749 joint points x_t = (s_t, C_t, p_t) sit inside D = Delta(31,7) x [7] x Z/7,
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:577**
  ```
  | CO-K3 | רכיבי האיבר: ‏s_t = (Q−1, W−Q−1, E−W−1, R−E−1, T−R−1, y−T−1, 37−y) ∈ 31Δ₆ ∩ ℤ⁷, ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏C_t = Abc ∈ [7] = {1,…,7}, בלי מבנה של חבורה; ‏φ_t = d_t mod 7 ∈ ℤ/7, כאשר d_t הוא מספר הימים מיום שלישי 2026-11-03 (שלישי = 0, שבת = 4). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקו
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:578**
  ```
  | CO-K3 | ‏s ≥ 0 בכל הרכיבים ו-C ∈ {1..7}. ‏∣𝓕∣ = C(37,6)·7; ‏∣𝓑∣ = 7·∣H∣; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣. ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6); ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷) × [7]∣; ‏∣𝓑∣ = ∣ℤ/7 × H∣; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣. חוק הבסיס (בסיס של מכפלה מעוותת): φ_t = φ_{t−1} + h_t mod 7 ו-d_t = d_{t−1} + h_t. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:579**
  ```
  | CO-K3 | (1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים. | אובייקט אחר: X_t=(s_t,C_t,φ
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:1310**
  ```
  | DS-C1 | סחיפה ממוצעת לפי משטר: ב-R1 הסחיפה ≈ 0 (∣δ̄∣ ≤ 0.14); ב-R3 גדולה יותר (d₀ = −0.815, ‏d₃ = +0.916), אבל רק על 119 צעדים — תיאור. החוק המדויק היחיד שנמצא במערכת הוא חוק הבסיס; ברכיב הסיב לא נמצאה פעולת חבורה, חבורה למחצה או הזזה קבועה בתנאי שפה על (r, C). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקוד
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:1474**
  ```
  | DS-C4 | טבלת הטענות על האינדקס: B1 — חוק הבסיס מתקיים ב-1,748/1,748; הוכח, אבל טאוטולוגי. B2 — גרף המסלול הוא מסלול פשוט עם b₀ = 1 ו-b₁ = 0; נובע מ-A2. B3 — ‏S₇ פועלת על s_{t−1} → s_t רק ב-3 מתוך 1,748; הופרך. B4 — ‏δs נקבע על ידי (r, C), ‏(r, C, C′) או (r, C, C′, φ, h); הופרך: אין קבוצה חד-ערכית בגודל 2 ומעלה. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:1476**
  ```
  | DS-C4 | מספר נקודות X_t השונות, זוגות (s_t, C_t) השונים וערכי s_t השונים מתוך n; יחס המילוי של 𝒳 ושל 𝓕. גרף המסלול על הנקודות השונות: n קודקודים, n−1 צלעות, דרגת כניסה ויציאה לכל היותר 1, ‏b₀ = 1, ‏b₁ = 0 (מסלול פשוט), נובע מכך שכל הנקודות שונות. המרחבים: n, ‏H, ‏∣𝓕∣, ‏∣𝓑∣, ‏∣𝒳∣ ומספר תאי הבסיס המאוכלסים. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:1879**
  ```
  | PG-C1 | השורה התחתונה: שלוש ה"הוכחות" — האלגברית, הגאומטרית של פוליטופי הצעדים והקומבינטורית — מחושבות כולן על האינדקס (B3–B11), ואף אחת מהן אינה בדיקה במרחב p_i ↔ p_j. הטענות על הענן (A1–A11) הן זהות המרחב: מנייה, ממד, ריבוד, קליפה, מרחקים וחפיפת תת-עננים. לא בוצעה גרסה מרחבית של שלוש ההוכחות. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כל
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2203**
  ```
  | PG-C5 | הכלים הגאומטריים והאלגבריים של החישוב: קליפה קמורה, פירוק דלוני, תכנון ליניארי ואלגברה מדויקת. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיים ומוכח/מאומת | system_identity/identity.py:12 | claude/upbeat-brown-osjnq5 |
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2710**
  ```
  | PG-M5 | X1, שעון אחד ומצב אחד: s, C, h (עם פאזה p) יחד, S11 בלבד. השעון: אינדקס האירוע t = 1..1749; הפאזה p_t = (יום בשבוע − שלישי) mod 7 (שלישי = 0, שבת = 4). חלק A: המצב המלא x_t = (s_t, C_t, h_t, p_t), כאשר s_t ∈ Δ (נקודת סריג של הסימפלקס, s₀..s₆, Σ = 31); A1: מצבים שונים וגרף המעברים המשותף x_t → x_{t+1}; A2: הומולוגיית מסלולים מכוונת (GLMY) של הגרף, β₀ ו-β₁ מעל ℚ. | אובי
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2711**
  ```
  | PG-M5 | X1 – שעון אחד, מצב אחד: s, C, h (עם פאזה p) יחד. S11 בלבד. אריתמטיקה שלמה/רציונלית מדויקת למעט היכן שמסומן. שעון: אינדקס האירוע t = 1..1749 (כל אירוע נקודה אחת). פאזה p_t = (יום בשבוע − שלישי) mod 7 (שלישי = 0, שבת = 4). חלק A: המצב המלא x_t = (s_t, C_t, h_t, p_t), s_t ∈ Δ (נקודת סריג של הסימפלקס, s_0..s_6, סכום 31). A1: מצבים שונים וגרף המעבר המשותף x_t → x_{t+1} (מכ
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2787**
  ```
  | PG-M5 | ההרמה ל-36Δ₇: חושב רק pos(C), והנקודה ב-36Δ₇ עצמה לא נבנתה כווקטור. הייצוג הנכון של האיבר בענן, לפי ההגדרה שניתנה, הוא p_t = (s_t, C_t, φ_t, h_t) ∈ (31Δ₆ ∩ ℤ⁷) × [7] × ℤ/7 × H; במלואו הוא הופיע רק בבדיקות הייחודיות והממד, ובגאומטריה הופיע רק s. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיי
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2789**
  ```
  | PG-M5 | טבלת המרחבים: ‏𝓑 = ℤ/7 × H, גודל 70, מאוכלסים 22; ‏𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); ‏𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיים ומוכח/מאומת | system_identity/META_COGNITION.md:56 | claude/up
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2795**
  ```
  | PG-M5 | טבלת הרכיבים: s_t = (Q−1, W−Q−1, E−W−1, R−E−1, T−R−1, y−T−1, 37−y) ∈ 31Δ₆ ∩ ℤ⁷, ‏∣·∣ = C(37,6) = 2,324,784; ‏C_t = Abc ∈ [7] = {1,…,7}, בלי מבנה של חבורה; ‏φ_t = d_t mod 7 ∈ ℤ/7, כאשר d_t הוא מספר הימים מיום שלישי 2026-11-03 (שלישי = 0, שבת = 4). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | ק
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2796**
  ```
  | PG-M5 | טבלת המרחבים: בסיס 𝓑 = ℤ/7 × H, גודל 70, ‏22 תאים מאוכלסים; סיב 𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); כולל 𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיים ומוכח/מאומת | system_identity/REPORT.md:43 | 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2806**
  ```
  | PG-M5 | ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6); ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 7·C(37,6); ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 7·∣H∣; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣. חוק הבסיס (בסיס המכפלה המשופעת): φ_t = φ_{t−1} + h_t mod 7 ו-d_t = d_{t−1} + h_t. | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיים ומוכח/מאומת | system_identity/identity.py:70 | claude/u
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2807**
  ```
  | PG-M5 | T = H = קבוצת הצעדים שנצפו: {2, 3, 4, 5, 7, 9, 11, 21, 33, 39}, ‏∣H∣ = 10; כל s_t ≥ 0 עם סכום 31: מתקיים; C ∈ 1..7: מתקיים; ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים. | אובייקט אחר: X_t=(
  ```


---

## סעיף 6 — Control Signal u in U

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `u in U` | 7 | 7 |  |
| `Theta_filter` | 2 | 12 |  |
| `Sel` | 235 | 771 |  |
| `Gamma output` | 21 | 34 |  |

### `Gamma output` — 20 שורות ייחודיות

- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:24**
  ```
  | ‏λ תלויה במצב ובקלט באותו צעד | ‏`lambda: Q x Sigma -> Gamma` / ‏`lambda = C_n+1 is single-valued on S3` | ‏`kim2_code/mealy_test.out`, שורות 14–17 |
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:6**
  ```
  lambda: Q x Sigma -> Gamma           - the Mealy output function
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:78**
  ```
  print('--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c')
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:35**
  ```
  | ‏`lambda: Q x Sigma -> Gamma` / ‏`lambda = C_n+1 is single-valued on S3` / ‏`(φ, h, month, day) … |Sigma| 1731 … delta IS a function` | [ת] ‏`kim2_code/mealy_test.out` שורות 9 ו-14–17 |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT3_KIKI_COMPARISON.md`:75**
  ```
  | **λ** | פונקציית הפלט של Mealy: "`--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c`" | [פ] ‏`kim2_code/mealy_test.out` (a101f038) שורה 15 | **‏λ_A** (06_LAWS שורה 170) |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT3_KIKI_COMPARISON.md`:209**
  ```
  | Γ | אלפבית הפלט: ‏`lambda: Q x Sigma -> Gamma` | [פ] mealy_test שורה 15; ‏06_LAWS שורה 95 | **‏Γ^{out}** |
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:31497**
  ```
  mealy_transducer	Mor	dfc05f0d74c1	Kiki2/tree/out/content/299a2555e440.txt	6	lambda: Q x Sigma -> Gamma           - the Mealy output function
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:51247**
  ```
  mealy_transducer	Mor	251ac5f0f3e2	Kiki2/tree/out/content/a7f623f92007.txt	6	lambda: Q x Sigma -> Gamma           - the Mealy output function
  ```
- **[Mor] `Kiki/JOURNAL.md`:134**
  ```
  | `kim2_code/mealy_test.out` שורות 15–18 | ‏λ: Q × Σ → Γ | חד-ערכית ב-S3 עבור C_{n+1}, ‏Δx, ‏ΔC (PASS) |
  ```
- **[Mor] `kim2_code/mealy_test.out`:15**
  ```
  --- lambda: Q x Sigma -> Gamma, same Q and Sigma = c
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MEALY17.md`:12**
  ```
  > `delta: Q x Sigma -> Q ... lambda: Q x Sigma -> Gamma ... with Q = Omega_r (the recorded state)`
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MEALY17.md`:99**
  ```
  ## 6. תלות הפלט: λ: Q×Σ → Γ באותו מחזור
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MEALY17.md`:101**
  ```
  > `--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c` / `lambda = C_n+1 is single-valued on S3 | got 1` / `lambda = Delta x ... single-valued` / `lambda = Delta C ... single-valued`
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:952**
  ```
  Mor	a101f03827a19b454d9447d75376b2d77e07f580	Kiki2/tree/out/content/087646b9d9d9.txt	15	--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:2981**
  ```
  Mor	dfc05f0d74c1c67af0de064b95aeb5f0233b73d9	Kiki2/tree/out/content/299a2555e440.txt	6	lambda: Q x Sigma -> Gamma           - the Mealy output function
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:2994**
  ```
  Mor	dfc05f0d74c1c67af0de064b95aeb5f0233b73d9	Kiki2/tree/out/content/299a2555e440.txt	78	print('--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c')
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:6655**
  ```
  Mor	251ac5f0f3e2c29a4b314abeab83bd165a1f54eb	Kiki2/tree/out/content/a7f623f92007.txt	6	lambda: Q x Sigma -> Gamma           - the Mealy output function
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:6668**
  ```
  Mor	251ac5f0f3e2c29a4b314abeab83bd165a1f54eb	Kiki2/tree/out/content/a7f623f92007.txt	78	print('--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c')
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:12549**
  ```
  Mor	9b139970c67323d1fc09236f11802185e072504a	kim2_code/mealy_test.out	15	--- lambda: Q x Sigma -> Gamma, same Q and Sigma = c
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT_MEALY17.md`:92**
  ```
  ## 6. תלות הפלט (λ: Q × Σ → Γ)
  ```

### `Sel` — 30 שורות ייחודיות

- **[Mor] `machine_core_17/Mor__29xco7/machine/code/encode.py`:106**
  ```
  sel = (j == jj)
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/code/encode.py`:107**
  ```
  if not sel.any():
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/code/encode.py`:109**
  ```
  mat_mismatch += int((u[sel] @ Amat[jj].T + off != m[sel]).any(axis=1).sum())
  ```
- **[Mor99] `angel33/s11_contract/contract_s11.py`:262**
  ```
  def deciles(sel, col):
  ```
- **[Mor99] `angel33/s11_contract/contract_s11.py`:263**
  ```
  c = co.Counter(min(int(float(r[col]) * 10), 9) for r in rows if sel(r)); return [c[b] for b in range(10)]
  ```
- **[Mor99] `angel33/s11_feasible/computations/f5_control_lag.py`:55**
  ```
  sel=ftr>=th if direction=='ge' else ftr<=th
  ```
- **[Mor99] `angel33/s11_feasible/computations/f5_control_lag.py`:56**
  ```
  if sel.sum()<20: continue
  ```
- **[Mor99] `angel33/s11_feasible/computations/f5_control_lag.py`:57**
  ```
  vals=nxt[tr][sel]
  ```
- **[Mor99] `angel33/s11_feasible/computations/f5_control_lag.py`:68**
  ```
  acc+=1; accepted.append((removed,fn,direction,float(th),tn,side,int(bnd),int(sel.sum()),int(tsel.sum())))
  ```
- **[Mor99] `Titi/investigation8_v5_audit/code/verify_nonaffinity.py`:45**
  ```
  sel = Mfull[jj == j]
  ```
- **[Mor99] `Titi/investigation8_v5_audit/code/verify_nonaffinity.py`:46**
  ```
  if len(sel): g = (sel.T @ sel).astype(object); Gc[j] += g; Gt += g
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/BLIND/work/p1cycle.py`:39**
  ```
  sel = [t for t in range(NTR) if ('cls' not in combo) or feat[t]['cls'] is not None]
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/BLIND/work/p1cycle.py`:40**
  ```
  keys = [tuple(feat[t][f] for f in combo) for t in sel]
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/BLIND/work/p1cycle.py`:42**
  ```
  res = contexts(keys, [tv[t] for t in sel])
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/BLIND/work/p1cycle.py`:46**
  ```
  rows.append(dict(key='+'.join(combo), target=tname, n=len(sel), control_ok=cok, **res))
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__simplex-merge-identity-iilny6/files/geometric_study_package.zip ! geometric_study/3_space_identity.py`:77**
  ```
  sel = j == jj
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__simplex-merge-identity-iilny6/files/geometric_study_package.zip ! geometric_study/3_space_identity.py`:78**
  ```
  if sel.any():
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__simplex-merge-identity-iilny6/files/geometric_study_package.zip ! geometric_study/3_space_identity.py`:79**
  ```
  Z = np.hstack([X[sel][:, :jj], np.full((sel.sum(), 1), c, dtype=np.int64), X[sel][:, jj:]])
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__simplex-merge-identity-iilny6/files/geometric_study_package.zip ! geometric_study/3_space_identity.py`:80**
  ```
  pw_ok &= bool(np.array_equal(Z, Y[sel]))
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests.py`:157**
  ```
  sel = np.arange(n)[: kk]                                   # deterministic: the first kk dates
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests.py`:158**
  ```
  Cp[sel] = ((-X[sel].sum(1)) % 7); Cp[Cp == 0] = 7           # plant (sum x + c) = 0 mod 7
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/decisions_package/d09_order_threshold.py`:96**
  ```
  sel = np.zeros(n, dtype=bool)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/decisions_package/d09_order_threshold.py`:98**
  ```
  if not (A[u] & sel).any():
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/decisions_package/d09_order_threshold.py`:99**
  ```
  sel[u] = True
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/decisions_package/d09_order_threshold.py`:100**
  ```
  a_low = max(int(sel.sum()), wP)                      # a maximum antichain is itself an independent set of A
  ```
- **[Mor99] `Titi/system_report/code/01_space.py`:19**
  ```
  sel = inv[J == j]; inj &= len(np.unique(sel)) == len(sel); mask[sel] |= (1 << j)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/examiner_recomputation/scripts/c6_completion.py`:187**
  ```
  for nm, sel in [("parity1_even", [i for i in range(n11) if (i + 1) % 2 == 0]), ("parity1_odd", [i for i in range(n11) if (i + 1) % 2 == 1])]:
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/examiner_recomputation/scripts/c6_completion.py`:188**
  ```
  zz = [z[i] for i in sel]
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/examiner_recomputation/scripts/c6_completion.py`:189**
  ```
  P(f"tr_{nm}_n", len(sel), "EMP"); P(f"tr_{nm}_mean_z50", d50(mean(zz)), "EMP")
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/examiner_recomputation/scripts/c6_completion.py`:191**
  ```
  P(f"tr_{nm}_mean_rowsum50", d50(mean([int(X[i].sum()) for i in sel])), "EMP"); P(f"tr_{nm}_mean_rank50", d50(mean([rk[i] for i in sel])), "EMP")
  ```

### `Theta_filter` — 12 שורות ייחודיות

- **[Mor] `machine_core_17/Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md`:18**
  ```
  | **Θ** | (1) פונקציית מעבר ≡ Γ; (2) מסנן, תת-קבוצה של S לכל מחלקת מעבר; (3) מכפלה משופעת `𝓑 × 𝒟 → 𝓑 × 𝒟` | `Gamma` / `Theta_filter` / `ThetaHat` |
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md`:59**
  ```
  4. ‏`S_bounded = 10,841,258` אחרי חסמים, חורים ו-`Theta_filter`.
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md`:106**
  ```
  1. ‏`Theta_filter(b, m_n) → 𝒞` בשני המסלולים (מהסריג, מהמצבים) — ואותה קבוצת z בדיוק.
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md`:185**
  ```
  M = ( B, Σ, Q, 𝒟, Gamma, Theta_filter, Sel, δ, λ, ι )
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md`:190**
  ```
  מעבר        Gamma = Ψ⁻¹ ∘ Sel ∘ Theta_filter          s_{n+1} = Gamma(H_n, t_{n+1}) ∈ Ω_{r(t_{n+1})}
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md`:199**
  ```
  **בקרה מפוקחת:** ‏`Theta_filter` הוא המפקח — הוא **משבית** מעברים; ‏`Sel` הוא השחקן; שגיאה היא אירוע לא-נשלט; ‏`spec_sha256` הוא מפרט המפקח; דגל אישור מפורש הוא אירוע נשלט שנשאר מושבת עד הפעלה חיצונית.
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/NAMESPACE.json`:106**
  ```
  "definition": "the points of S satisfying the bounds, the holes and Theta_filter",
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/NAMESPACE.json`:213**
  ```
  "definition": "Gamma = Psi^-1 o Sel o Theta_filter ; law D1: s_{n+1} = Gamma(H_n, t_{n+1})",
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/NAMESPACE.json`:218**
  ```
  "token": "Theta_filter",
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/NAMESPACE.json`:586**
  ```
  "M": "( B, Sigma, Q, D, Gamma, Theta_filter, Sel, delta_A, lambda_A, iota )",
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/NAMESPACE.json`:587**
  ```
  "transition": "Gamma = Psi^-1 o Sel o Theta_filter",
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/NAMESPACE.json`:590**
  ```
  "supervisor": "Theta_filter disables transitions; Sel is the actor; an error is an uncontrollable event",
  ```

### `u in U` — 3 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/build_registry.py`:12**
  ```
  for u in U:
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0003-relevance-map-of-all-branch-contents-by-relevance-to.patch`:5742**
  ```
  +c=collections.Counter((u[0],u[1]) for u in U); print(len(U),c)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/relevance/code/universe.py`:16**
  ```
  c=collections.Counter((u[0],u[1]) for u in U); print(len(U),c)
  ```


---

## סעיף 7 — Uncontrolled Dynamics u=0

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `u identically 0` | 93 | 829 |  |
| `no input` | 36 | 67 |  |
| `autonomous` | 320 | 4459 |  |
| `uncontrolled` | 1 | 1 |  |

### `autonomous` — 39 שורות ייחודיות

- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:7**
  ```
  for inp_name,inp in [('calendar (day,h)',lambda j:(dowc(j),hh[j])),('no input (autonomous)',lambda j:0)]:
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:23**
  ```
  # exact minimal size of an autonomous machine (Moore/Mealy, constant input) generating a single sequence: min over period p of (mu(p)+p)
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:24**
  ```
  def min_autonomous(o):
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:35**
  ```
  o=list(C[idx[1:]]); print(f'  {s}: single block, {len(o)} outputs; exact minimal autonomous machine size = {min_autonomous(o)}')
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:14**
  ```
  == input = no input (autonomous) ==
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:27**
  ```
  S1: single block, 169 outputs; exact minimal autonomous machine size = 168
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:28**
  ```
  S2: single block, 2 outputs; exact minimal autonomous machine size = 2
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:29**
  ```
  S10: single block, 220 outputs; exact minimal autonomous machine size = 218
  ```
- **[Mor99] `angel/Tomi2/computations/t2_c3c_global_repeats.py`:1**
  ```
  # Tomi2 C3c: x values that occur more than once anywhere in S1..S11 and their successors (one global autonomous map G: x_n -> x_{n+1})
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/B/B_S1.json`:263**
  ```
  "autonomous_exact_minimum_states": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00154.output.txt`:6**
  ```
  r1_linear_autonomous -33.981 8
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00154.output.txt`:9**
  ```
  r1_circular_autonomous -34.944 8
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00154.output.txt`:12**
  ```
  r2_linear_autonomous -108.472 32
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00154.output.txt`:14**
  ```
  r2_circular_autonomous -110.894 32
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00154.output.txt`:16**
  ```
  r3_linear_autonomous -274.336 111
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/shell_commands/00154.output.txt`:18**
  ```
  r3_circular_autonomous -281.981 112
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/data/clusters.csv`:8**
  ```
  6,14,0.0,graph_theory,0.571,investigation6/results;investigation3/results,14,,s3_space_regimes_used s3_dataset s3_1_pairs_total s3_1_by_difference s3_3_autonomous_laws s3_4_composition s3_2_by_projection s3_1_rules_tried s3_5_6_rules_tried s3_5_6_skew_and_hidden_state,investigation3/results/rules.json;investigation6/results/FULL_stage3.json;investigation6/results/FULL_stage3_ou
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/data/clusters.csv`:11**
  ```
  9,10,0.0,recurrence_ordinal,1.0,investigation6/results,14,,s4_1_ordinal_patterns s4_2_forbidden_words s45_dataset thu sat r3_circular_autonomous r3_circular_with_next_slot r2_circular_autonomous r1_linear_with_next_slot r1_linear_cell_dependent,investigation6/results/validation/P_ca_shift_q010_result.json;investigation6/results/validation/P_ca_shift_q025_result.json;investigati
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_ca_shift_q050_result.json`:6**
  ```
  "r1_linear_autonomous": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_ca_shift_q050_result.json`:21**
  ```
  "r1_circular_autonomous": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_ca_shift_q050_result.json`:36**
  ```
  "r2_linear_autonomous": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_ca_shift_q050_result.json`:46**
  ```
  "r2_circular_autonomous": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_ca_shift_q050_result.json`:56**
  ```
  "r3_linear_autonomous": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_ca_shift_q050_result.json`:66**
  ```
  "r3_circular_autonomous": {
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/investigation6/results/validation/P_h7_share_q100_result.json`:82**
  ```
  "S3_3_autonomous_laws": {},
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:47**
  ```
  +T2-N06	tomi2_positive_items.tsv (read; checked on raw)	C__TOMI2_REPORT2_POSITIVE_ADDITIONS.md N06	[מוכח]	S3, S9, S10, S1–S11	no first-order autonomous map on x, neither inside S3/S9/S10 nor global (from N05); no autonomous F: D_S3 → D_S3 (from N04, if the record is correct) ⇒ transition law is non-autonomous or has memory; consistent with skew product (P140)	follows from N03–N
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:66**
  ```
  +T2-Z07	tomi2_report1_items.tsv (read; checked on raw)	C__TOMI2_REPORT1_GAPS_ZEROED.md Z07	[נתון]+[מוכח]	S3, S9, S10, S1–S11	repeated states: (x,C) repeats consecutively in S3 (1981-12-22 id 8151, 1981-12-29 id 8152, (4,7,19,28,31,32)+18, then (4,7,12,15,27,29)+21) ⇒ no autonomous F on D_S3 (unless recording error); 5 repeated x with different successors ⇒ no first-order autono
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:221**
  ```
  +T2-N06	C__TOMI2_REPORT2_POSITIVE_ADDITIONS.md N06	[מוכח]	S3, S9, S10, S1–S11	no first-order autonomous map on x, neither inside S3/S9/S10 nor global (from N05); no autonomous F: D_S3 → D_S3 (from N04, if the record is correct) ⇒ transition law is non-autonomous or has memory; consistent with skew product (P140)	follows from N03–N05	DERIVED (logically from reproduced data)
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:254**
  ```
  +T2-Z07	C__TOMI2_REPORT1_GAPS_ZEROED.md Z07	[נתון]+[מוכח]	S3, S9, S10, S1–S11	repeated states: (x,C) repeats consecutively in S3 (1981-12-22 id 8151, 1981-12-29 id 8152, (4,7,19,28,31,32)+18, then (4,7,12,15,27,29)+21) ⇒ no autonomous F on D_S3 (unless recording error); 5 repeated x with different successors ⇒ no first-order autonomous x_{n+1} = G(x_n), in S3/S9/S10 or globally
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/files_written/00146__home_user_Mor_investigation6_t_aggregate.py`:24**
  ```
  for k, v in s3.get("S3_3_autonomous_laws", {}).items(): t += v.get("rules_tried", v.get("differences_tested", 0))
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/files_written/00146__home_user_Mor_investigation6_t_aggregate.py`:45**
  ```
  agl = s3.get("S3_3_autonomous_laws", {}).get("AGL_1_37_actions")
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/files_written/00146__home_user_Mor_investigation6_t_aggregate.py`:66**
  ```
  for k, v in s3.get("S3_3_autonomous_laws", {}).items():
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation6/results/S11_validation.json`:126**
  ```
  "rule_found": "r1_circular_autonomous",
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:4**
  ```
  (X, T) with T: X -> X and no input   - the autonomous case
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/reports/CLUSTERS.md`:82**
  ```
  | 9 | 10 | 0.0 | recurrence_ordinal | 1.0 | investigation6/results | s4_1_ordinal_patterns s4_2_forbidden_words s45_dataset thu sat r3_circular_autonomous r3_circular_with_next_slot r2_circular_autonomous r1_linear_with_next_slot r1_linear_cell_dependent |
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/reports/CLUSTERS.md`:84**
  ```
  | 6 | 14 | 0.0 | graph_theory | 0.571 | investigation6/results;investigation3/results | s3_space_regimes_used s3_dataset s3_1_pairs_total s3_1_by_difference s3_3_autonomous_laws s3_4_composition s3_2_by_projection s3_1_rules_tried s3_5_6_rules_tried s3_5_6_skew_and_hidden_state |
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:6**
  ```
  5.1 AGL(1,37) actions on consecutive records, per step type (autonomous and slot-dependent); mu = (a,b) = (36,36)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:108**
  ```
  for variant, ctx in (("autonomous", nb), ("with_next_slot", nb * 7 + slot_next), ("cell_dependent", nb * N + cell)):
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/interim_report/interim_report.zip ! interim_report/01_DS.md`:1752**
  ```
  | אשכול 9: 10 blobs, תחום מוביל recurrence_ordinal (טוהר 1.0), תיקיות investigation6/results; מונחים מובילים: s4_1_ordinal_patterns s4_2_forbidden_words s45_dataset thu sat r3_circular_autonomous r3_circular_with_next_slot r2_circular_autonomous r1_linear_with_next_slot r1_linear_cell_dependent. | לא מצוין במקור | קיים ומוכח/מאומת | research_mapping/data/clusters.csv:11 | claud
  ```

### `no input` — 13 שורות ייחודיות

- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:7**
  ```
  for inp_name,inp in [('calendar (day,h)',lambda j:(dowc(j),hh[j])),('no input (autonomous)',lambda j:0)]:
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:14**
  ```
  == input = no input (autonomous) ==
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:4**
  ```
  (X, T) with T: X -> X and no input   - the autonomous case
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:43**
  ```
  ('no input, a = ()',             lambda a, b: ()),
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/formula_truth_14/scripts/build.py`:15**
  ```
  Nothing outside ../out is written. No input is modified.
  ```
- **[Mor] `kim2_code/mealy_test.out`:3**
  ```
  M1no input, a =  | REPORT | Sigma: no input, a = () | conflicts 1 | |Sigma| 1 | REFUTED {'S3': 1}
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0004-limit-work-in-progress-snapshot-while-agent-runs.patch`:35**
  ```
  +== input = no input (autonomous) ==
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0004-limit-work-in-progress-snapshot-while-agent-runs.patch`:64**
  ```
  +for inp_name,inp in [('calendar (day,h)',lambda j:(dowc(j),hh[j])),('no input (autonomous)',lambda j:0)]:
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki/code/mealy_decompose.py`:14**
  ```
  sec=show('07_reset_conflict.out').split('== input = no input')[0]
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:2984**
  ```
  Mor	dfc05f0d74c1c67af0de064b95aeb5f0233b73d9	Kiki2/tree/out/content/299a2555e440.txt	43	('no input, a = ()',             lambda a, b: ()),
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:3638**
  ```
  Mor	f6398318e37294f1f6b59ae7f294d630d4cc07f0	Kiki2/tree/out/content/4bbabd3a3854.txt	7	for inp_name,inp in [('calendar (day,h)',lambda j:(dowc(j),hh[j])),('no input (autonomous)',lambda j:0)]:
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:6658**
  ```
  Mor	251ac5f0f3e2c29a4b314abeab83bd165a1f54eb	Kiki2/tree/out/content/a7f623f92007.txt	43	('no input, a = ()',             lambda a, b: ()),
  ```
- **[Mor] `Kiki/out/selection_search_hits.tsv`:13452**
  ```
  Mor99	f6398318e37294f1f6b59ae7f294d630d4cc07f0	titi2/angel33/limit/computations/07_reset_conflict.py	7	for inp_name,inp in [('calendar (day,h)',lambda j:(dowc(j),hh[j])),('no input (autonomous)',lambda j:0)]:
  ```

### `u identically 0` — 24 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0004-recovery_gmr-extracted-transition-Theta-selection-ge.patch`:206**
  ```
  +- ‏τ(m): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u.
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__s1-s11-full-recovery-verification-kfc7lq/recovery_gmr/EXTRACTED_TRANSITION_SELECTION.md`:187**
  ```
  - ‏τ(m): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u.
  ```
- **[Mor] `Kiki2/agent/laws_review/src/06_LAWS.md`:231**
  ```
  | **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor99] `angel/Tomi1/computations/c8_rupcheck.c`:36**
  ```
  static int toplevel(){ for(long u=0;u<nun;u++){int l=cl[units[u]][0]; if(v(l)==-1) return 1; if(v(l)==0) set(l);} return propagate(0);}
  ```
- **[Mor99] `angel33/formal_map/SYSTEM_MAP_FORMAL.md`:590**
  ```
  * מסנן את הקבוצה \mathrm{Im}\Phi לפי אילוצי התמונה \Phi(D): m_0 \le 6 (y_1 \le 7), לכל היותר אפס אחד בקואורדינטות הפנימיות m_1 \dots m_6 (M_1), ואם m_i = 0 אזי \sum_{u=0}^{i-1} m_u \le 6 (M_3).
  ```
- **[Mor99] `angel33/formal_map/SYSTEM_MAP_FORMAL.md`:608**
  ```
  * \sum_{u=0}^{k-1} m_u - 30 m_k \le 6 לכל k = 1 \dots 6 (6 אילוצים — נסיון לכפות \sum_{u=0}^{k-1} m_u \le 6 כאשר m_k = 0, תוך ניצול החסם \sum_{u=0}^{k-1} m_u \le 36).
  ```
- **[Mor] `archive/unmerged_commits/mor99/Titi/0015-Tomi1-completion-work-in-progress-snapshot-while-age.patch`:292**
  ```
  +static int toplevel(){ for(long u=0;u<nun;u++){int l=cl[units[u]][0]; if(v(l)==-1) return 1; if(v(l)==0) set(l);} return propagate(0);}
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6382**
  ```
  E09_regression_sort_union_C	1	archive/mor/Kim2/corpus/recovered/Mor/_history/064b8511113a_06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6387**
  ```
  E09_regression_sort_union_C	1	archive/mor/Kim2/corpus/recovered/Mor/_history/1101081dd41e_06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6392**
  ```
  E09_regression_sort_union_C	1	archive/mor/Kim2/corpus/recovered/Mor/_history/1661fc167bbc_06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6400**
  ```
  E09_regression_sort_union_C	1	archive/mor/Kim2/corpus/recovered/Mor/_history/56d03b3ea1cb_06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6404**
  ```
  E09_regression_sort_union_C	1	archive/mor/Kim2/corpus/recovered/Mor/_history/66035e440bce_06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6424**
  ```
  E09_regression_sort_union_C	8	archive/mor/Kim2/corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/formula_truth_14/inputs/06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6438**
  ```
  E09_regression_sort_union_C	11	archive/mor/Kim2/corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/DUPLICATES.md	3219	"| A97 | τ(m) ∣ ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): y_i = 1 + Σ_u=0^i−1 m_u, i = 1..7 [הוכח מהגדרת m] | ""∣ **τ(m)** ∣ ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] 
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6480**
  ```
  E09_regression_sort_union_C	4	archive/mor/Kim2/corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/decisions/decisions.tsv	95	"L06:231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0	[הוכח מהגדרת m]	""[הוכח] = 06:18 """"נובע מההגדרות, בלי תלות בנתונים""""""									no in all 24		no in all 24	NO_CHECK	אין בדיקה — מה שקובע הוא תג "
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6581**
  ```
  E09_regression_sort_union_C	5	archive/mor/Kim2/robot/06_LAWS_DEFINITIONS_S.md	231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6618**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/claude__charming-lamport-c9gm0d/0030-formula_truth_14-single-truth-document-for-the-14-fo.patch	4007	+| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6629**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0028-mapping-Ed25519-signatures-partition-test-from-raw-2.patch	6608	"+231	### 1.4 השלמה: כל סימני titi2 §0.1 (טבלאות ג, ה, ו), כל סימן	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |"
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6630**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0029-decisions-verify.py-run-on-input-built-directly-from.patch	286	"+L06:231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0	[הוכח מהגדרת m]	""[הוכח] = 06:18 """"נובע מההגדרות, בלי תלות בנתונים""""""									no in all 24		no in all 24	NO_CHECK	אין בדיקה — מה שקובע
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6650**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/kill1/0028-mapping-Ed25519-signatures-partition-test-from-raw-2.patch	6608	"+231	### 1.4 השלמה: כל סימני titi2 §0.1 (טבלאות ג, ה, ו), כל סימן	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |"
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6651**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/kill1/0029-decisions-verify.py-run-on-input-built-directly-from.patch	286	"+L06:231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0	[הוכח מהגדרת m]	""[הוכח] = 06:18 """"נובע מההגדרות, בלי תלות בנתונים""""""									no in all 24		no in all 24	NO_CHECK	אין בדיקה — מה שקובע הוא תג"
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6667**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/titi2/0028-mapping-Ed25519-signatures-partition-test-from-raw-2.patch	6608	"+231	### 1.4 השלמה: כל סימני titi2 §0.1 (טבלאות ג, ה, ו), כל סימן	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |"
  ```
- **[Mor] `spec/audit_scan/candidates.tsv`:6668**
  ```
  E09_regression_sort_union_C	1	archive/unmerged_commits/mor/titi2/0029-decisions-verify.py-run-on-input-built-directly-from.patch	286	"+L06:231	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0	[הוכח מהגדרת m]	""[הוכח] = 06:18 """"נובע מההגדרות, בלי תלות בנתונים""""""									no in all 24		no in all 24	NO_CHECK	אין בדיקה — מה שקובע הוא תג"
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/aliases.tsv`:214**
  ```
  A97	explicit in source (≡ / same-as / 06 §1.1 table)	τ(m) | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): y_i = 1 + Σ_u=0^i−1 m_u, i = 1..7 [הוכח מהגדרת m]	τ(m)	| **τ(m)** | ההעתקה ההופכית מ-m ל-y = sort(x ∪ {C}): ‏y_i = 1 + Σ_{u=0}^{i−1} m_u, ‏i = 1..7 [הוכח מהגדרת m] | — |	Mor:commit 183396ce0c:robot/06_LAWS_DEFINITIONS_S.md	231	2026-12-03	session_01BnjUbLj1j7AaBSRTxw5DYf	source st
  ```

### `uncontrolled` — 1 שורות ייחודיות

- **[Mor] `Kiki2/agent2/code/scan2.py`:7**
  ```
  'SCT_controllable': r'controllab|uncontrollab|Sigma_c\b|Sigma_uc|Σ_c|Σ_uc|Σ_?\{?u?c\}?|בר[- ]שליטה|בני[- ]שליטה|בלתי[- ]נשלט|לא[- ]נשלט|uncontrolled event|controlled event',
  ```


---

## סעיף 8 — Control Influence

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `forced` | 407 | 4658 |  |
| `enable or disable` | 26 | 5906 |  |
| `same input` | 106 | 1229 |  |
| `different output` | 94 | 1698 |  |

### `different output` — 28 שורות ייחודיות

- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:21**
  ```
  print(f'  {s}: blocks {len(runs)}; pairs of blocks with same input prefix but different output: {len(conf)} {conf[:6]}')
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:2**
  ```
  S1: blocks 1; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:3**
  ```
  S2: blocks 1; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:4**
  ```
  S3: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:5**
  ```
  S4: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:6**
  ```
  S5: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:7**
  ```
  S6: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:8**
  ```
  S7: blocks 3; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:9**
  ```
  S8: blocks 2; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:10**
  ```
  S9: blocks 3; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:11**
  ```
  S10: blocks 1; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:12**
  ```
  S11: blocks 8; pairs of blocks with same input prefix but different output: 6 [(0, 2, 1), (0, 6, 1), (0, 7, 1), (2, 6, 1), (2, 7, 1), (6, 7, 2)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:21**
  ```
  S7: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:22**
  ```
  S8: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:23**
  ```
  S9: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:25**
  ```
  S11: blocks 8; pairs of blocks with same input prefix but different output: 15 [(0, 2, 1), (0, 3, 2), (0, 4, 1), (0, 6, 1), (0, 7, 1), (2, 3, 1)]
  ```
- **[Mor] `Kiki2/round2/EXPORT_Kiki2_all_files.zip ! Kiki2/out/ms_candidates.tsv`:34**
  ```
  Mor	90af9ec5a692d82dbe306cb7f2caa2eb500c9516			kim3/tests/test_sat.py	kim3/tests/test_sat.py	da02014415dd3b9acdcf787dd14f2e66f76bf9d2	2026-12-10	https://github.com/beautiti/Mor/blob/da02014415dd3b9acdcf787dd14f2e66f76bf9d2/kim3/tests/test_sat.py	Kim3	False	.py	1833	2564b1c2d5a1d6cfcda6d1e5d24c5ac8ff19eb6fa30ce73d9aec310f59b293bc	no		False	15	2	0	0	0	ok			planted,sat,unsat	diffe
  ```
- **[Mor99] `titi2/angel33/reset/computations/r1_reset_tests.py`:30**
  ```
  P(f"  {kd}: reset points={sum(1 for k in K_ if k==kd)} groups with same input={sum(1 for v in grp.values())} groups with DIFFERENT outputs={pairs} -> {'REFUTED' if pairs else 'not refuted (no group with 2 points)' }")
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:67**
  ```
  # --- two copies of the input run in parallel: positions with the same input letter b_{t+1}, different output C_{t+1}
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:79**
  ```
  print('E16 pairs of steps (two copies) reading the same input letter:', same_in, '; of them with different output:', diff_out)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2249**
  ```
  U02248	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	2	B	S1	1		S1	G02023	S1: blocks 1; pairs of blocks with same input prefix but different output: 0 []	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2250**
  ```
  U02249	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	3	B	S2	1		S2	G02024	S2: blocks 1; pairs of blocks with same input prefix but different output: 0 []	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2251**
  ```
  U02250	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	4	B	S3	1	[(0, 1, 1), (0, 2, 1), (1, 2, 1)]	S3	G02025	S3: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mo
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2252**
  ```
  U02251	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	5	B	S4	1	[(0, 1, 1)]	S4	G02026	S4: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_rese
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2253**
  ```
  U02252	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	6	B	S5	1	[(0, 1, 1)]	S5	G02027	S5: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_rese
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2254**
  ```
  U02253	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	7	B	S6	1	[(0, 1, 1)]	S6	G02028	S6: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_rese
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2255**
  ```
  U02254	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	8	B	S7	1		S7	G02029	S7: blocks 3; pairs of blocks with same input prefix but different output: 0 []	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2256**
  ```
  U02255	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	9	B	S8	1		S8	G02030	S8: blocks 2; pairs of blocks with same input prefix but different output: 0 []	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor
  ```

### `enable or disable` — 59 שורות ייחודיות

- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/vocab/terms_en.tsv`:4169**
  ```
  disable	1	1
  ```
- **[Mor] `Kiki2/agent2/out/hits2_summary.txt`:7**
  ```
  enable_disable	2021	301	299
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:59**
  ```
  enable_disable	Mor	fe0c9cbd786d	branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/scope_index/Mor__claude__fix-dynamic-system-state-1749-lbkkhg__COMMITS.txt	21	ee82322 | 2026-11-30 01:19:40 +0000 | beautiti | T1B N_J1 rerun with the fixed mask; its control timed out (recorded)
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	18	mask = np.array([sum(1 << (v - 1) for v in r["x"]) for r in R], dtype=np.int64)
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:82**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	27	MASK = np.empty(N_D, dtype=np.int64)
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:83**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	28	for c in range(1, 8): MASK[7 * crank + (c - 1)] = cm                    # z = 7*colex_rank + C - 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:84**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	29	# independent alignment check: the mask at index z must be the set x of the state with that z
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:85**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	31	if MASK[_r["z"]] != sum(1 << (v - 1) for v in _r["x"]): raise AssertionError("MASK not aligned with z")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:86**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	43	mk = MASK[sl]
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:87**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	44	for k in range(3): out.append(np.bitwise_count(mk & mask[t - k]).astype(np.int32))
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:88**
  ```
  enable_disable	Mor	be758f4e9f0f	corpus/recovered/Mor/_history/be758f4e9f0f_T3_rules.py	45	out.append(np.bitwise_count(mk & (mask[t] | mask[t - 1] | mask[t - 2])).astype(np.int32))
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:183**
  ```
  enable_disable	Mor	1610d870fdbb	kim3/theta.py	83	"""S = Φ(D) and the per-z attributes of D (Ω mask, j, index into S)."""
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:263**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	1149	RG-U00077 registry_enriched.tsv [C_report] (auto-extracted unit) G4_claims:78 blob 01191de69712 [7] || col:מעמד==16,273,488 (1,749 = 1.075·10⁻⁴); \\ 1,749 S11 || col:תחום=DDS | G4-062 | DDS | מדד | f(A)⊆A — admissible set (גדלים) | 𝓑, 𝓕=(31Δ_6∩ℤ^7)×[7], 𝒳=𝓑⋉𝓕 | \\|𝓑\\|=70 (22 תאים מאוכלסים); \\|𝓕\\|
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:264**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	1161	RG-U00089 registry_enriched.tsv [C_report] (auto-extracted unit) G4_claims:90 blob 01191de69712 col:מעמד=primary S11 || col:תחום=DDS \"\"\"| G4-074 | DDS | בדיקה | x_{n+1}∈F(x_n) — מעבר אסור (admissible set) | מילת המשטרים מעל {1,2,3} בתנאי 𝓑 | `121` אסור כמשפט: R1 נוחת בפאזה {0,4}, h=2 מוביל ל-{2,6
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:294**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	4372	RG-U03300 registry_enriched.tsv [C_report] (auto-extracted unit) G6_claims:34 blob 52014b46c6ec [נתון] || col:מעמד=primary S11 || col:תחום=DDS | G6-020 | DDS | בדיקה | admissible set A | S11 ⊂ S ∩ P₁₂₈ | E1: S11⊂S∩P₁₂₈; 820 מצבים בפנים P₁₂₈; 77/128 facets נפגעו | [נתון] | VERIFIED | S11/K=36,7 | pri
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:295**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	4431	RG-U03359 registry_enriched.tsv [C_report] (auto-extracted unit) G6_claims:93 blob 52014b46c6ec col:מעמד=primary S11 || col:תחום=DDS | G6-079 | DDS | בדיקה | x_{n+1}∈F(x_n), admissible set A (L1–L4) | Θ: מועמדים ל-m_{n+1} | L4 אומת על כל 16,273,488 זוגות; L2,L3 לכל n מול כל D: 0 הפרות; אחרי L1–L4 קב
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:320**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	6792	RG-U05720 registry_enriched.tsv [C_report] (auto-extracted unit) REPRODUCE:105 blob 8ea3aa5452f9 (none on line) (none written) **למה הביקורת לא תפסה:** הביקורת הקודמת של בדיקה 3 שתלה את המטרה עם אותה מסכה שגויה, ולכן הבאג היה עקבי עם עצמו. -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:350**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9136	RG-U08064 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:27 blob c4b92de91bef [7] [1,39] || col:מעמד==273 S11 || col:תחום=DDS | G3-013 | DDS | מדד | admissible set A / מרחב מצבים | P=(s,C)-חלק × h-חלק; (s,C)↦36·Δ_7×[7]; h=(φ,Δ)∈ℤ/7×[1,39] | |(s,C)-חלק|=16,273,488; |h|=273; |P|=16,2
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:351**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9151	RG-U08079 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:42 blob c4b92de91bef [7] || col:מעמד=VERIFIED S11 || col:תחום=DDS | G3-028 | DDS | בדיקה | admissible set A (Δ לא תלוי בזמן) | 232 שורות בימים א',ב',ד',ה',ו' | s∈Δ: 232/232; C∈[7]: 232; |Δ|=C(37,6) עם/בלי ימים אחרים; 1517 נקו
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:352**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9152	RG-U08080 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:43 blob c4b92de91bef [2809..4557] || col:מעמד=S11/K=36,7 1749 4557 S10 S11 || col:תחום=DDS \"\"\"| G3-029 | DDS | בדיקה | admissible set A (גבולות משטר) | θ=(N,K,μ) למשטר S11 | S11: (37,7,1); גבול S10|S11: 1749 חיתוכים אפשריי
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:353**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9160	RG-U08088 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:51 blob c4b92de91bef [7] [N5] [N4] [N5] [F1] || col:מעמד=VERIFIED S11 || col:תחום=DDS | G3-037 | DDS | מדד | admissible set (D עם W=ℤ/7) | D=Δ×[7]×ℤ/7 | |D|=113,914,416; ממד 8=6+1+1; w'=w+(פער ימים) mod 7 על כל המעברים [N5] |
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:354**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9163	RG-U08091 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:54 blob c4b92de91bef col:מעמד=S11/K=36,7 מול S10 (N=37,K=8) S10 S11 S1–S9 || col:תחום=DDS \"\"\"| G3-040 | DDS | בדיקה | admissible set / f^{-1}(A)⊆A בין משטרים | יחס הכלה D_{S11} מול D_{S10} | \"\"\"\"S11,S10\"\"\"\": \"\"\"
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:355**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9164	RG-U08092 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:55 blob c4b92de91bef col:מעמד=S11/K=36,7 S10 S11 || col:תחום=DDS \"\"\"| G3-041 | DDS | בדיקה | admissible set (חיתוכי גבול) | גבול S10|S11 | admissible_count=1750, מ-2011-03-05 עד \"\"\"\"end\"\"\"\"; given_t=221 בפנים; מעבר
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:356**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9205	RG-U08133 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:96 blob c4b92de91bef col:מעמד=primary (דוח, מצטט פלט) S11 || col:תחום=DDS \"\"\"| G3-082 | DDS | מדד | admissible set — שיכון ואילוץ f(A)⊆A | E1: x↦b∈F₂³⁷ (משקל 6), Abc∈F₇ ; E2: x↦(e₁..e₆) מקדמי ∏(z−v) מעל F₃₇ | E2 חח\"\"\"\"
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:362**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	9750	RG-U08678 registry_enriched.tsv [C_report] (auto-extracted unit) AGENT2_CONTRADICTIONS_AND_INDECISION:259 blob dd04dbcad8a1 (none on line) (none written) \"\"\"- **‏\"\"\"\"S_bounded\"\"\"\":** בפלט T1B זו בכלל מסכה על D (`09` §3).\"\"\" -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:607**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	13813	OS2153 owner_section_units.tsv (section heading says owner text) BRIEF:12 under "# BRIEF — שלושה תחומים, מסננים סגורים (מחייב כל סוכן)" heading: # BRIEF — שלושה תחומים, מסננים סגורים (מחייב כל סוכן) | no (none written) - חישובים: x_{n+1}=f(x_n), x_{n+1}∈F(x_n), admissible set A, {f^n(x_0)}_{n≥0}, d(
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:674**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	17218	RP0295 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=yes) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:178 (x1) (none on line) (none written)  M-B09
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:675**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	17227	RP0304 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:198 (x1) (none on line) (none written)  M-B117
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:677**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	17229	RP0306 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:200 (x1) (none on line) (none written)  M-B119
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:678**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	17230	RP0307 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:202 (x1) [נמסר] [נתון] (none written)  M-B121
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:768**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19476	RP2553 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G3_claims.md:96 (x1) (none on line) S11  G3-082 DDS מדד admissible set
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:770**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19493	RP2570 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G4_claims.md:78 (x1) [7] 1,749 S11  G4-062 DDS מדד f(A)⊆A — admissible
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:771**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19498	RP2575 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G4_claims.md:90 (x1) (none on line) R1  G4-074 DDS בדיקה x_{n+1}∈F(x_n)
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:774**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19508	RP2585 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=yes) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:29 (x1) (none on line) S11 S2  G5-D11 DDS חישוב admissibl
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:775**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19511	RP2588 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=yes) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G5_claims.md:35 (x1) (none on line) (none written)  G5-D17 DDS חישוב a
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:779**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19528	RP2605 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G6_claims.md:34 (x1) [נתון] S11  G6-020 DDS בדיקה admissible set A S11
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:780**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	19548	RP2625 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-29xco7/domain_filter_documentation/agents/G6_claims.md:93 (x1) (none on line) (none written)  G6-079 DDS בדיקה x_
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:842**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	21540	A2-C-016 agent2_contradictions_items.tsv (contradictions between sources, read; numeric ones checked) AGENT2_CONTRADICTIONS_AND_INDECISION.md C-016 CONTRADICTION (as written): שמות זהים לעצמים שונים: ‏T_can, ‏Aut, ‏R1, ‏S_bounded, ‏regular, ‏B/C (see text) ### C-016. שמות זהים לעצמים שונים: ‏T_can,
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:843**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	21542	A2-C-018 agent2_contradictions_items.tsv (contradictions between sources, read; numeric ones checked) AGENT2_CONTRADICTIONS_AND_INDECISION.md C-018 CONTRADICTION (as written): מעמד `step1749_analysis`: "מוחלף" מול "נשמר להשוואה", ובאג מסכה עם קבצים בשמות כפולים (see text) ### C-018. מעמד `step1749_a
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:846**
  ```
  enable_disable	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	21558	A2-C-034 agent2_contradictions_items.tsv (contradictions between sources, read; numeric ones checked) AGENT2_CONTRADICTIONS_AND_INDECISION.md C-034 CONTRADICTION (as written): ‏T1/T1B (GARP): "הבקרה פגה בזמן" מול "הכרעה מלאה בשלב A" (see text) ### C-034. ‏T1/T1B (GARP): "הבקרה פגה בזמן" מול "הכרעה מ
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:963**
  ```
  enable_disable	Mor	f9dc993fb482	Kiki2/tree/out/content/bba2de617c91.txt	20	cm = (np.int64(1) << (combs - 1)).sum(1); MASK = np.empty(N_D, dtype=np.int64)
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:964**
  ```
  enable_disable	Mor	f9dc993fb482	Kiki2/tree/out/content/bba2de617c91.txt	21	for c in range(1, 8): MASK[7 * np.arange(len(combs)) + (c - 1)] = cm
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:965**
  ```
  enable_disable	Mor	f9dc993fb482	Kiki2/tree/out/content/bba2de617c91.txt	28	keep = np.bitwise_count(MASK & mk[t]) >= kmin
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1138**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	1149	RG-U00077 registry_enriched.tsv [C_report] (auto-extracted unit) G4_claims:78 blob 01191de69712 [7] || col:מעמד==16,273,488 (1,749 = 1.075·10⁻⁴); \\ 1,749 S11 || col:תחום=DDS | G4-062 | DDS | מדד | f(A)⊆A — admissible set (גדלים) | 𝓑, 𝓕=(31Δ_6∩ℤ^7)×[7], 𝒳=𝓑⋉𝓕 | \\|𝓑\\|=70 (22 תאים מאוכלסים); \\|𝓕\\|
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1139**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	1161	RG-U00089 registry_enriched.tsv [C_report] (auto-extracted unit) G4_claims:90 blob 01191de69712 col:מעמד=primary S11 || col:תחום=DDS \"\"\"| G4-074 | DDS | בדיקה | x_{n+1}∈F(x_n) — מעבר אסור (admissible set) | מילת המשטרים מעל {1,2,3} בתנאי 𝓑 | `121` אסור כמשפט: R1 נוחת בפאזה {0,4}, h=2 מוביל ל-{2,6
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1169**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	4372	RG-U03300 registry_enriched.tsv [C_report] (auto-extracted unit) G6_claims:34 blob 52014b46c6ec [נתון] || col:מעמד=primary S11 || col:תחום=DDS | G6-020 | DDS | בדיקה | admissible set A | S11 ⊂ S ∩ P₁₂₈ | E1: S11⊂S∩P₁₂₈; 820 מצבים בפנים P₁₂₈; 77/128 facets נפגעו | [נתון] | VERIFIED | S11/K=36,7 | pri
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1170**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	4431	RG-U03359 registry_enriched.tsv [C_report] (auto-extracted unit) G6_claims:93 blob 52014b46c6ec col:מעמד=primary S11 || col:תחום=DDS | G6-079 | DDS | בדיקה | x_{n+1}∈F(x_n), admissible set A (L1–L4) | Θ: מועמדים ל-m_{n+1} | L4 אומת על כל 16,273,488 זוגות; L2,L3 לכל n מול כל D: 0 הפרות; אחרי L1–L4 קב
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1195**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	6792	RG-U05720 registry_enriched.tsv [C_report] (auto-extracted unit) REPRODUCE:105 blob 8ea3aa5452f9 (none on line) (none written) **למה הביקורת לא תפסה:** הביקורת הקודמת של בדיקה 3 שתלה את המטרה עם אותה מסכה שגויה, ולכן הבאג היה עקבי עם עצמו. -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1225**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9136	RG-U08064 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:27 blob c4b92de91bef [7] [1,39] || col:מעמד==273 S11 || col:תחום=DDS | G3-013 | DDS | מדד | admissible set A / מרחב מצבים | P=(s,C)-חלק × h-חלק; (s,C)↦36·Δ_7×[7]; h=(φ,Δ)∈ℤ/7×[1,39] | |(s,C)-חלק|=16,273,488; |h|=273; |P|=16,2
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1226**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9151	RG-U08079 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:42 blob c4b92de91bef [7] || col:מעמד=VERIFIED S11 || col:תחום=DDS | G3-028 | DDS | בדיקה | admissible set A (Δ לא תלוי בזמן) | 232 שורות בימים א',ב',ד',ה',ו' | s∈Δ: 232/232; C∈[7]: 232; |Δ|=C(37,6) עם/בלי ימים אחרים; 1517 נקו
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1227**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9152	RG-U08080 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:43 blob c4b92de91bef [2809..4557] || col:מעמד=S11/K=36,7 1749 4557 S10 S11 || col:תחום=DDS \"\"\"| G3-029 | DDS | בדיקה | admissible set A (גבולות משטר) | θ=(N,K,μ) למשטר S11 | S11: (37,7,1); גבול S10|S11: 1749 חיתוכים אפשריי
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1228**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9160	RG-U08088 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:51 blob c4b92de91bef [7] [N5] [N4] [N5] [F1] || col:מעמד=VERIFIED S11 || col:תחום=DDS | G3-037 | DDS | מדד | admissible set (D עם W=ℤ/7) | D=Δ×[7]×ℤ/7 | |D|=113,914,416; ממד 8=6+1+1; w'=w+(פער ימים) mod 7 על כל המעברים [N5] |
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1229**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9163	RG-U08091 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:54 blob c4b92de91bef col:מעמד=S11/K=36,7 מול S10 (N=37,K=8) S10 S11 S1–S9 || col:תחום=DDS \"\"\"| G3-040 | DDS | בדיקה | admissible set / f^{-1}(A)⊆A בין משטרים | יחס הכלה D_{S11} מול D_{S10} | \"\"\"\"S11,S10\"\"\"\": \"\"\"
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1230**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9164	RG-U08092 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:55 blob c4b92de91bef col:מעמד=S11/K=36,7 S10 S11 || col:תחום=DDS \"\"\"| G3-041 | DDS | בדיקה | admissible set (חיתוכי גבול) | גבול S10|S11 | admissible_count=1750, מ-2011-03-05 עד \"\"\"\"end\"\"\"\"; given_t=221 בפנים; מעבר
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1231**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9205	RG-U08133 registry_enriched.tsv [C_report] (auto-extracted unit) G3_claims:96 blob c4b92de91bef col:מעמד=primary (דוח, מצטט פלט) S11 || col:תחום=DDS \"\"\"| G3-082 | DDS | מדד | admissible set — שיכון ואילוץ f(A)⊆A | E1: x↦b∈F₂³⁷ (משקל 6), Abc∈F₇ ; E2: x↦(e₁..e₆) מקדמי ∏(z−v) מעל F₃₇ | E2 חח\"\"\"\"
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1237**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	9750	RG-U08678 registry_enriched.tsv [C_report] (auto-extracted unit) AGENT2_CONTRADICTIONS_AND_INDECISION:259 blob dd04dbcad8a1 (none on line) (none written) \"\"\"- **‏\"\"\"\"S_bounded\"\"\"\":** בפלט T1B זו בכלל מסכה על D (`09` §3).\"\"\" -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1482**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	13813	OS2153 owner_section_units.tsv (section heading says owner text) BRIEF:12 under "# BRIEF — שלושה תחומים, מסננים סגורים (מחייב כל סוכן)" heading: # BRIEF — שלושה תחומים, מסננים סגורים (מחייב כל סוכן) | no (none written) - חישובים: x_{n+1}=f(x_n), x_{n+1}∈F(x_n), admissible set A, {f^n(x_0)}_{n≥0}, d(
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1549**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	17218	RP0295 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=yes) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:178 (x1) (none on line) (none written)  M-B09
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1550**
  ```
  enable_disable	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	17227	RP0304 report_claim_lines.tsv [C_report] (law/mechanism/explanation lines from 317 reports and outputs; explanatory=no) Mor:modest-cray-17n6ig:branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/01_DS_discrete_dynamical_systems.md:198 (x1) (none on line) (none written)  M-B117
  ```

### `forced` — 50 שורות ייחודיות

- **[Mor99] `Titi/exports/focused/FOCUSED_EXPORT.zip ! investigation8_v6/code/07_pigeonhole.py`:3**
  ```
  # the other classes occupy. If K_o > K_c... more precisely if |items(o) \ items(c)| > 0 is forced whenever K_o > K_c: then the EXISTENCE of an
  ```
- **[Mor99] `Titi/exports/focused/FOCUSED_EXPORT.zip ! investigation8_v6/code/07_pigeonhole.py`:5**
  ```
  # For exclusive_item of c (= exclusion for the others): forced iff K_c > K_o.
  ```
- **[Mor99] `angel/Tomi1/computations/c8_mealy.py`:3**
  ```
  # later blocks start in an arbitrary state, i.e. the gap erases memory but does not force a common start state).
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00274.output.txt`:78**
  ```
  8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all
  ```
- **[Mor99] `angel/Tomi1/computations/c6_lib.py`:42**
  ```
  # brute force over Z/M (only for small M)
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__statistical-order-file-y5yu17__COMMITS.txt`:26**
  ```
  8c1d5b8 | 2026-11-14 09:25:59 +0000 | Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:9**
  ```
  > **Deterministic Skew-Product Mealy Transducer over a Shift of Finite Type, operating as a Discrete-Event System with forced events (Supervisory Control Theory, Ramadge–Wonham), whose language is Prefix-Closed and Nonblocking.**
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:36**
  ```
  | **השלמה כפויה (AX3)** | ‏`it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}` | ‏`analysis_scripts/expected_logs/math_axioms.txt`, שורה 31 |
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:353**
  ```
  - 🟢 ממצא חיובי: הדרות: 217 (פאת מקור 76, פאת יעד 76, פאה נושאת 25, ועוד תאי j וסיבים). כולן כפויות מהעוצמות לפי עקרון שובך היונים: forced 217/217, ‏not_forced = []. דוגמה: הדרת פאה (127,) ב-Mon מצמצמת ל-10,028,732
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:57**
  ```
  +T2-N24	tomi2_positive_items.tsv (read; checked on raw)	C__TOMI2_REPORT2_POSITIVE_ADDITIONS.md N24–N26	[מאגר, תעודה] / [ממצה]	S11	time classes (Sat→Tue 712, Tue→Sat 571, Tue→Thu 151, Thu→Sat 150; Tue 760, Sat 757): no hyperplane separation, real cone or universal face — step cone is all of V₀; all 217 exclusions forced by cardinality (pigeonhole) under any labelling; cone at M=
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:231**
  ```
  +T2-N24	C__TOMI2_REPORT2_POSITIVE_ADDITIONS.md N24–N26	[מאגר, תעודה] / [ממצה]	S11	time classes (Sat→Tue 712, Tue→Sat 571, Tue→Thu 151, Thu→Sat 150; Tue 760, Sat 757): no hyperplane separation, real cone or universal face — step cone is all of V₀; all 217 exclusions forced by cardinality (pigeonhole) under any labelling; cone at M=9 real in 494/512 sign patterns, M=12 in 2,972/4
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:177**
  ```
  verdict("M4", "my precedence rule (shift > triple > core) is forced by the data (all precedence orders give the same regimes)", len(set(outs.values())) == 1,
  ```
- **[Mor] `branch_docs/Mor/dazzling-edison-5c0ijv/simplx/outputs/s04_lattice_closure.txt`:13**
  ```
  --- 4.2 brute force over all of Delta: faces, degrees, edges of the move graph s -> s + e_i - e_j ---
  ```
- **[Mor] `branch_docs/Mor/dazzling-edison-5c0ijv/simplx/outputs/s04_lattice_closure.txt`:15**
  ```
  z = number of nonzero coordinates | points (brute force) | C(7,z)*C(30,z-1) | face dimension z-1
  ```
- **[Mor] `Kiki/SYNTHESIS_SELECTION.md`:323**
  ```
  - "`ALGEBRA (brute force over 5040 bijections): {'order_aut': 1, 'order_anti': 1, 'isometry': 2, 'D7': 14, 'Z7_aut': 6}`"
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:39**
  ```
  forced = max(0, kf - win)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:41**
  ```
  return dict(windows=win, patterns=kf, observed=seen, missing=miss, forced_missing=forced,
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:66**
  ```
  miss = A_ ** k - len(words); forced = max(0, A_ ** k - win)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:75**
  ```
  res[f"k{k}"] = dict(possible=A_ ** k, observed=len(words), missing=miss, forced_missing=forced,
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/math_axioms.output.txt`:31**
  ```
  [PASS] AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:1288**
  ```
  U01287	02_DECISION_LOG	C_report_other	17e902c17f5f	14	T	D5a	0			G01248	\"\"\"| D5a | \"\"\"\"Gate rule\"\"\"\" G1 / G2a–c (exclusion forced by cardinality, pigeonhole) | **Not part of any decision given in this session, and not implemented.** K_type and \"\"\"\"frequent item\"\"\"\" are not defined | not computed | none |\"\"\"	15	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/s
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/dictionary_forms.json`:117**
  ```
  "brute force",
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:110**
  ```
  109,math_axioms.py,AX3-NESTED,"chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4",PASS,W328,TAUT,🟥,"טאוטולוגיה: נובע מהגדרת המרחב, מהמיון או מהשייכות ל־D. מוצג כממצא"
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:295**
  ```
  294,verify_answers.py,0-ENGINE,A and B agree on every 6-set of Delta (rank formula == brute-force position),PASS,W328,IMPL,➖,"התאמה בין מימושים או זהות קבצים. בקרת עקביות, לא ממצא"
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00241.sh`:3**
  ```
  cd /home/user/Mor && git add investigation7 && git commit -qm "Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/hebrew_holidays.py`:11**
  ```
  Yom Yerushalayim), with the postponement rules in force since 5764 (2004)"""
  ```
- **[Mor99] `angel/Tomi2/computations/t2_c1_mealy_reset.py`:5**
  ```
  - state at the first record of every block is forced to q0 (reset);
  ```
- **[Mor] `Kiki2/round2/EXPORT_Kiki2_all_files.zip ! Kiki2/agent/round2/code/detailed_doc.py`:175**
  ```
  what='פלט pytest של kim3 (36 בדיקות). 4 מהן בודקות את `kim3/sat.py`, שמזהה מכונת Mealy עם n מצבים מתוך עקבות: ביקורת על מכונה שתולה, UNSAT מוצלב (pysat מול DPLL מול brute force), מינימום מצבים (UNSAT ב-1 ו-SAT ב-2), ופלט כפוי.',
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:98**
  ```
  | **מניעת קיפאון (Non-blocking)** | ‏`[PASS] AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion`; ‏`nesting identity`; ‏`rest forced. Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}` | [פ] math_axioms שורות 28–32 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:111**
  ```
  | **אירועים כפויים** | גניבת משבצת 9/9. ‏14 מתוך 22 נקודות בסיס עם צעד הבא יחיד. ‏12 מתוך 22 קובעות את המשטר הבא. ‏"rest forced" בחמש שורות. המילה '121' בלתי אפשרית לפי חוק הבסיס | [ח]; ‏[פ] A7, ‏math_axioms ו-identity_log שורה 245 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:135**
  ```
  5. **אכיפה.** יש אירועים כפויים (9/9, ‏14/22, ‏12/22, ‏"rest forced", ‏'121'). מסכת ההרשאות היא Ω_S11, יחד עם הימים החסומים (3,404 רשומות, 0 בחגים).
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:488**
  ```
  <li>🟢 ממצא חיובי: הדרות: 217 (פאת מקור 76, פאת יעד 76, פאה נושאת 25, ועוד תאי j וסיבים). כולן כפויות מהעוצמות לפי עקרון שובך היונים: forced 217/217, ‏not_forced = []. דוגמה: הדרת פאה (127,) ב-Mon מצמצמת ל-10,028,732<ul>
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/branch2-scientific-protocol-6m3gms/spec_v2_export/spec_v2/build_spec.py`:95**
  ```
  claim_type="theorem", method="proof via J(P disjoint-union C6) (REPORT_v2, item 5); brute force on analogue",
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/branch2-scientific-protocol-6m3gms/spec_v2_export/spec_v2/build_spec.py`:108**
  ```
  reference="enumeration / closed form", decision_rule="closed form equals enumeration where both exist; DP verified against brute force on analogue Delta(12,4)",
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! MANIFEST.txt`:278**
  ```
  investigation7/coverage.py | 8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! MANIFEST.txt`:413**
  ```
  investigation7/run.py | 8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! MANIFEST.txt`:414**
  ```
  investigation7/s01.py | 8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! MANIFEST.txt`:416**
  ```
  investigation7/s2.py | 8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! MANIFEST.txt`:417**
  ```
  investigation7/s37.py | 8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! MANIFEST.txt`:425**
  ```
  investigation7/tests.py | 8c1d5b8 2026-11-14 Investigation 7: spec-driven code (stages 0-7), runner, coverage checker, 53 unit tests with brute-force comparisons (all pass)
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:98**
  ```
  P1-000097	DS-C1	DS	חישוב	term	התאמה מלאה	mu(x,y) = (-1)^{|S|} if y = x + 1_S and x + e_k is in Delta for every k in S (the interval is Boolean), otherwise mu(x,y) = 0 ⏎  ⏎ === Verification by brute-force recursion mu(x,x)=1, mu(x,y) = -sum_{x<=w<y} mu(x,w) === ⏎   Delta(10,6): elements 210, comparable pairs 13860, formula mismatches 0 ⏎   Delta(12,3): elements 220, comparable p
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:100**
  ```
  P1-000099	DS-C1	DS	חישוב	term	התאמה מילולית בלבד	 ⏎ === Verification on small lattices (brute force) === ⏎   Delta(10,6): pairs 13860 ; inversion identity holds: True ; brute-force counts == transfer recursion: True ⏎   Delta(12,3): pairs 15730 ; inversion identity holds: True ; brute-force counts == transfer recursion: True ⏎ 	R1/outputs/14.8.txt:10	claude/R1-blind	Mor	2026-11
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:101**
  ```
  P1-000100	DS-C1	DS	חישוב	term	התאמה מילולית בלבד	=== Verification on small lattices (brute force) === ⏎   Delta(10,6): pairs 13860 ; inversion identity holds: True ; brute-force counts == transfer recursion: True ⏎   Delta(12,3): pairs 15730 ; inversion identity holds: True ; brute-force counts == transfer recursion: True ⏎  ⏎ === Application to Delta(37,6) ===	R1/outputs/14.8.
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:405**
  ```
  P1-000404	DS-C1	DS	חישוב	term	התאמה מלאה	P('Distributive lattice J(P): mu(I,I\') = (-1)^{|I\'\\I|} if I\'\\I is an antichain of P, else 0. In coordinates:') ⏎ P('mu(x,y) = (-1)^{|S|} if y = x + 1_S and x + e_k is in Delta for every k in S (the interval is Boolean), otherwise mu(x,y) = 0') ⏎ H('Verification by brute-force recursion mu(x,x)=1, mu(x,y) = -sum_{x<=w<y} mu(x,w)') ⏎ 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:409**
  ```
  P1-000408	DS-C1	DS	חישוב	term	התאמה מלאה	        ok &= (s == 1) ⏎     ok2 = all(cnt[(x, y)] == interval_count(x, y) for (x, y) in mu) ⏎     P('  Delta(%d,%d): pairs %d ; inversion identity holds: %s ; brute-force counts == transfer recursion: %s' % (N, k, len(mu), ok, ok2)) ⏎ H('Application to Delta(%d,6)' % NA) ⏎ b = list(range(1, 7)); t = list(range(NA - 5, NA + 1))	R1/tests/
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1336**
  ```
  P1-001335	DS-C1	DS	חישוב	term	התאמה מילולית בלבד	    return ((r1 + m1 * k) % l, l) ⏎  ⏎ # ---------------- modular affine recurrences, complete by prime-power brute force ---------------- ⏎ def affine1_solutions_mod_q(seq, pairs, q): ⏎     """all (a,b) in Z_q^2 with seq[t+1] = a*seq[t] + b (mod q) for every t in pairs"""	examiner_recomputation/inv2/i2_lib.py:36	claude/nice-past
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1532**
  ```
  P1-001531	CO-K3	CO	בדיקה	term	התאמה מלאה	    share of the squared norm that a k-parameter linear fit absorbs from ANY vector (exact algebraic fact: projecting ⏎     onto a k-dim subspace).  Reported for forward and for reversed time. ⏎  E  Erdos-Szekeres: longest increasing / decreasing subsequence in time of the colex index z (all distinct). ⏎     Forced bound: LIS*LDS >= n.  
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1533**
  ```
  P1-001532	CO-K3	CO	בדיקה	symbol	התאמה מלאה	    onto a k-dim subspace).  Reported for forward and for reversed time. ⏎  E  Erdos-Szekeres: longest increasing / decreasing subsequence in time of the colex index z (all distinct). ⏎     Forced bound: LIS*LDS >= n.  Exact enumeration on windows of W records: the number of permutations of W ⏎     with LIS = a and LDS = b is the sum o
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1617**
  ```
  P1-001616	DS-M3	DS	מדד	term	התאמה מילולית בלבד	    p = int(p_s); bl = max(l for s in range(L) for l in range(1, L - s + 1) if all(g[s + i] == g[s + i + p] for i in range(l - p)) ) if True else 0 ⏎     ok &= bl == rec["length"] ⏎ check("1.2 longest factor with period p = brute force", ok) ⏎ fwb = [] ⏎ nontriv = sorted(int(p) for p in r["longest_factor_by_period"])	MOR_complete_e
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1618**
  ```
  P1-001617	DS-M5	DS	מדד	term	התאמה מילולית בלבד	    p = int(p_s); bl = max(l for s in range(L) for l in range(1, L - s + 1) if all(g[s + i] == g[s + i + p] for i in range(l - p)) ) if True else 0 ⏎     ok &= bl == rec["length"] ⏎ check("1.2 longest factor with period p = brute force", ok) ⏎ fwb = [] ⏎ nontriv = sorted(int(p) for p in r["longest_factor_by_period"])	MOR_complete_e
  ```

### `same input` — 28 שורות ייחודיות

- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.py`:21**
  ```
  print(f'  {s}: blocks {len(runs)}; pairs of blocks with same input prefix but different output: {len(conf)} {conf[:6]}')
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:2**
  ```
  S1: blocks 1; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:3**
  ```
  S2: blocks 1; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:4**
  ```
  S3: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:5**
  ```
  S4: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:6**
  ```
  S5: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:7**
  ```
  S6: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:8**
  ```
  S7: blocks 3; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:9**
  ```
  S8: blocks 2; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:10**
  ```
  S9: blocks 3; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:11**
  ```
  S10: blocks 1; pairs of blocks with same input prefix but different output: 0 []
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:12**
  ```
  S11: blocks 8; pairs of blocks with same input prefix but different output: 6 [(0, 2, 1), (0, 6, 1), (0, 7, 1), (2, 6, 1), (2, 7, 1), (6, 7, 2)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:21**
  ```
  S7: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:22**
  ```
  S8: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:23**
  ```
  S9: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/07_reset_conflict.out`:25**
  ```
  S11: blocks 8; pairs of blocks with same input prefix but different output: 15 [(0, 2, 1), (0, 3, 2), (0, 4, 1), (0, 6, 1), (0, 7, 1), (2, 3, 1)]
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:60**
  ```
  +T2-Z01	tomi2_report1_items.tsv (read; checked on raw)	C__TOMI2_REPORT1_GAPS_ZEROED.md Z01	[מוכח, תעודה קצרה] / [פותר]	S11 (8 blocks)	Mealy resetting to single q₀: refuted for every k by a 3-line certificate (block starts t = 0, 1002, 1587, 1669: 2011-03-05→03-08, 2020-05-02→05-05, 2025-06-28→07-01, 2026-03-07→03-10, same input (6,3)/(Sat,Tue,3,regular), outputs 3,1,6,6); arbit
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0047-Read-TOMI2-reports-1-3-raw-checks-f-vectors-unsorted.patch`:248**
  ```
  +T2-Z01	C__TOMI2_REPORT1_GAPS_ZEROED.md Z01	[מוכח, תעודה קצרה] / [פותר]	S11 (8 blocks)	Mealy resetting to single q₀: refuted for every k by a 3-line certificate (block starts t = 0, 1002, 1587, 1669: 2011-03-05→03-08, 2020-05-02→05-05, 2025-06-28→07-01, 2026-03-07→03-10, same input (6,3)/(Sat,Tue,3,regular), outputs 3,1,6,6); arbitrary start per block: UNSAT k ≤ 13 (with and wi
  ```
- **[Mor99] `titi2/angel33/reset/computations/r1_reset_tests.py`:30**
  ```
  P(f"  {kd}: reset points={sum(1 for k in K_ if k==kd)} groups with same input={sum(1 for v in grp.values())} groups with DIFFERENT outputs={pairs} -> {'REFUTED' if pairs else 'not refuted (no group with 2 points)' }")
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:74**
  ```
  chk('M201', 'S3 i=517,518 same input letter c', cls(517) == cls(518), True)
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:67**
  ```
  # --- two copies of the input run in parallel: positions with the same input letter b_{t+1}, different output C_{t+1}
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:79**
  ```
  print('E16 pairs of steps (two copies) reading the same input letter:', same_in, '; of them with different output:', diff_out)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2249**
  ```
  U02248	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	2	B	S1	1		S1	G02023	S1: blocks 1; pairs of blocks with same input prefix but different output: 0 []	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2250**
  ```
  U02249	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	3	B	S2	1		S2	G02024	S2: blocks 1; pairs of blocks with same input prefix but different output: 0 []	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2251**
  ```
  U02250	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	4	B	S3	1	[(0, 1, 1), (0, 2, 1), (1, 2, 1)]	S3	G02025	S3: blocks 3; pairs of blocks with same input prefix but different output: 3 [(0, 1, 1), (0, 2, 1), (1, 2, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mo
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2252**
  ```
  U02251	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	5	B	S4	1	[(0, 1, 1)]	S4	G02026	S4: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_rese
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2253**
  ```
  U02252	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	6	B	S5	1	[(0, 1, 1)]	S5	G02027	S5: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_rese
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2254**
  ```
  U02253	07_reset_conflict	D_output_or_untitled	2cd6b28be7d3	7	B	S6	1	[(0, 1, 1)]	S6	G02028	S6: blocks 2; pairs of blocks with same input prefix but different output: 1 [(0, 1, 1)]	6	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/computations/07_reset_conflict.out ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/computations/07_rese
  ```


---

## סעיף 9 — Dynamic Environment

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `background flow` | 0 | 0 | **רק Claude — אפס במאגר** |
| `theta_t omega` | 0 | 0 | אפס |
| `shift map` | 80 | 1021 |  |
| `regime` | 1488 | 25950 |  |
| `clock` | 410 | 12827 |  |

### `background flow` — אין שורות שעברו סינון רעש

### `clock` — 43 שורות ייחודיות

- **[Mor] `pop/admiring-babbage-6frgmj/investigation7/s9.py`:10**
  ```
  DS = sys.argv[1]; dec = json.load(open(os.path.join(OUTROOT, DS, "_decisions.json"))); data = load(DS); C = clocks(data); P = projections(data)
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:5**
  ```
  ordinal patterns, clocks & calendar, regimes, preregistration, literature review ...).
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:105**
  ```
  ("time_clocks", "Time element, clocks & calendar", "איבר הזמן, שעונים ולוח שנה",
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:106**
  ```
  "Choice of clock: day number, event index, week and weekday (Tuesday/Saturday), calendar date, gaps h between events, irregular sampling, event time vs calendar time.",
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:108**
  ```
  ["clock", "weekday", "calendar", "date", "tuesday", "saturday", "gap", "time", "שעון", "יום בשבוע", "לוח שנה", "תאריך", "שלישי", "שבת", "זמן"]),
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:22**
  ```
  ce614ae | 2026-11-12 12:20:28 +0000 | Formal periodicity tests for Abc (Fisher g, 1/7 frequency, clock step); register
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/files_written/00223__home_user_Mor_investigation7_s2.py`:65**
  ```
  """level 1: every p1 = 2..floor(span_t/2) on clock values t; level 2: every p2 = 2..floor(r/2) on the residual
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0024-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch`:5**
  ```
  clocks, elements, coupling
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0024-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch`:300**
  ```
  +# Systematic map of the WHOLE system S1-S11: time, clocks, elements, and their coupling. Exact counts and sets only.
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/system_map/computations/m1_map.py`:1**
  ```
  # Systematic map of the WHOLE system S1-S11: time, clocks, elements, and their coupling. Exact counts and sets only.
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00274.output.txt`:45**
  ```
  ce614ae 2026-11-12 Formal periodicity tests for Abc (Fisher g, 1/7 frequency, clock step); register
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00274.output.txt`:68**
  ```
  59a51ba 2026-11-14 Protocol change 1: five competing clocks (day, event, schedule, cyclic, calendar), translation invariance
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00274.output.txt`:69**
  ```
  48bd4bc 2026-11-14 Protocol v2: five clocks integrated, skew products, Mealy machines, nested classes, invariance, confirmation; audit again
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/claude_parallel/computations/cp0_id_clock.py`:1**
  ```
  # id clock over the WHOLE system S1-S11: yearly id (100*YY + ordinal) vs global counter.
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__statistical-order-file-y5yu17__COMMITS.txt`:36**
  ```
  48bd4bc | 2026-11-14 06:35:14 +0000 | Protocol v2: five clocks integrated, skew products, Mealy machines, nested classes, invariance, confirmation; audit against the literature (added/removed tests)
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__statistical-order-file-y5yu17__COMMITS.txt`:37**
  ```
  59a51ba | 2026-11-14 06:30:43 +0000 | Protocol change 1: five competing clocks (day, event, schedule, cyclic, calendar), translation invariance
  ```
- **[Mor] `Kiki2/round2/EXPORT_Kiki2_all_files.zip ! Kiki2/out/ms_candidates.tsv`:3472**
  ```
  Mor	63eda107568b6c8decfc6d936015a5f34227fd6d			archive/unmerged_commits/mor99/copies/0024-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch	archive/unmerged_commits/mor99/copies/0024-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch	dcb35030125fd8b72350162a1c32272f1b511df4	2026-12-10	https://github.com/beautiti/Mor/blob/dcb35030125fd8b72350162a1c32272f1b511df4
  ```
- **[Mor] `Kiki2/round2/EXPORT_Kiki2_all_files.zip ! Kiki2/out/ms_candidates.tsv`:3517**
  ```
  Mor	2605738ebd1406e252bbc3da75015d0bef3bfb03			archive/unmerged_commits/mor99/titi2/0006-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch	archive/unmerged_commits/mor99/titi2/0006-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch	dcb35030125fd8b72350162a1c32272f1b511df4	2026-12-10	https://github.com/beautiti/Mor/blob/dcb35030125fd8b72350162a1c32272f1b511df4/a
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A8b_cloud_31Delta6.py`:8**
  ```
  #   C : the Abc value, a label.  phi : weekday, Tue = 0 (Z/7).  h : days since the previous date in the file (clock d).
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A3_one_vector_law_output.txt`:1**
  ```
  === CLOCK: h as the point (h, 7-h) of 7*Delta_1, sigma(h) = 7 - h ===
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A3_one_vector_law_output.txt`:2**
  ```
  events on the nominal clock {(3,Tue),(4,Sat)}: 1284 of 1749
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A3_one_vector_law_output.txt`:3**
  ```
  clock law h_{t+1} = 7 - h_t : holds on 1103 of 1331 transitions leaving h in {3,4} ; of all 1748 transitions: 1103
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A3_one_vector_law_output.txt`:4**
  ```
  on the nominal clock the coordinates h and phase are one coordinate: h=3 <-> Tue, h=4 <-> Sat (one Z/2 clock bit)
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A3_one_vector_law_output.txt`:11**
  ```
  === LAW over F_7, per clock branch (skew product: one law per value of h) ===
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A6b_degree3_relations_output.txt`:1**
  ```
  E: 1749 points; columns used exactly as given (strictly increasing on 1749/1749); clock d = days since 2011-03-01
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A6b_degree3_relations_output.txt`:3**
  ```
  clock variables only (h, phi, h+, phi+): relations 2 of 35 monomials
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A6b_degree3_relations_output.txt`:5**
  ```
  all variables except the clock ones (s, C, s+, C+): relations 0 of 680 monomials
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/reports/CLUSTERS.md`:13**
  ```
  | 1 | 9 | 1.0 | dynamical_systems | simplx/code;s11_questions/s11_operator_tests.py;simplx/decisions | nan | regime set rank_q row system criterion regimes degree clock over |
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state.py`:1**
  ```
  # A1: one joint state per event, one clock. Measures the collisions ("duplicates")
  ```
- **[Mor] `corpus/recovered/Mor/_history/92b84da9f2d2_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state.py`:21**
  ```
  print("events:", n, "; one clock = event index t = 1..%d" % n)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:3**
  ```
  4.1 forbidden ordinal patterns (Bandt-Pompe; Amigo: deterministic maps leave forbidden patterns), on the event clock and
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:4**
  ```
  on the schedule clock (same weekday, exactly 7 days apart)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:7**
  ```
  5.2 cellular automata on the membership vector (radius 1..3, linear and circular neighbourhoods, with/without clock input)
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage45.py`:16**
  ```
  data = load(DS); C = clocks(data); PRJ = projections(data)
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A6c_week_wraps.py`:17**
  ```
  print("predicted degree-3 relations: 19 - r =", 19 - len(rare), "(A6 found 16) ; clock variables only: 5 - r =", 5 - len(rare), "(A6b found 2)")
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/A6c_week_wraps.py`:18**
  ```
  print("-> all 16 relations are the clock identity phi+ = phi + h+ - 7k, not laws on s or C")
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:5380**
  ```
  U05379	SPEC_AND_MAPPING	B_spec	86e1eb2db69a	23	T	0.2	0			G04726	| 0.2 | חמשת השעונים מ־d | `t0.clocks` | d | `S0.clocks` | — | חישוב חוזר זהה | שלושה תאריכים ביד |	7	Mor:claude/modest-cray-17n6ig:investigation7/SPEC_AND_MAPPING.md ; Mor:claude/upbeat-archimedes-lhx59l:investigation7/SPEC_AND_MAPPING.md ; Mor:titi3:MOR_complete_export_all_scripts_and_outputs.zip!complete_export/
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package/simplex_identity_package/simplex_identity/compare_reproduction.py`:2**
  ```
  # Only wall-clock durations are removed before comparison ("(123s)", "total time 123s", "[45s]"); every number,
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity_package/simplex_identity_package/simplex_identity/compare_reproduction.py`:25**
  ```
  print("RESULT: %s" % ("all outputs identical after removing wall-clock durations" if not bad else "%d file(s) differ or are missing" % bad))
  ```
- **[Mor99] `titi2/angel33/claude_parallel/computations/cp4_time_as_input.py`:1**
  ```
  # Time as the information carrier: is any state component a function of a time clock (alone, or with the previous state)?
  ```
- **[Mor99] `titi2/angel33/claude_parallel/computations/cp4_time_as_input.py`:2**
  ```
  # Whole system S1-S11. A clock key determines Y iff no two rows share the key with different Y.
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A1_joint_state_output.txt`:1**
  ```
  events: 1749 ; one clock = event index t = 1..1749
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/03_id.py`:21**
  ```
  # does k count Tuesdays since Jan 1 (slot clock) ?
  ```

### `regime` — 43 שורות ייחודיות

- **[Mor99] `titi2/angel33/limit/maps4/out/P/P_S1.json`:2**
  ```
  "regime": "S1",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/B/B_S11.json`:2**
  ```
  "regime": "S11",
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0049-angel33-limit-maps4-interim-checkpoint.patch`:43**
  ```
  +  h      = t_{n+1} - t_n  (inside the regime; undefined for the last record of a regime)
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0049-angel33-limit-maps4-interim-checkpoint.patch`:61**
  ```
  +REGIMES = ['S%d' % i for i in range(1, 12)]
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0049-angel33-limit-maps4-interim-checkpoint.patch`:119**
  ```
  +    # regime-internal neighbours
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0049-angel33-limit-maps4-interim-checkpoint.patch`:178**
  ```
  +def regime(d, s):
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:5**
  ```
  ordinal patterns, clocks & calendar, regimes, preregistration, literature review ...).
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:109**
  ```
  ("regimes_segments", "Regimes, segments & change points", "משטרים, מקטעים ונקודות שבר",
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:110**
  ```
  "Segments S1-S11 of the record, regime boundaries, change-point intervals, merge relation per segment, structural breaks in the rules of the system.",
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:112**
  ```
  ["segment", "regime", "change point", "boundary", "s11", "s1-s11", "break", "מקטע", "משטר", "גבול", "שבר"]),
  ```
- **[Mor99] `titi2/angel33/limit/out/simplex/simplex_S6.json`:2**
  ```
  "regime": "S6",
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/EXT/p2fiber.py`:2**
  ```
  Rules: argmin/argmax of one feature, or of a feature pair (lexicographic), separately per regime; fitted on train (t+1<=1400),
  ```
- **[Mor99] `titi2/angel33/exports/angel33_package.zip ! angel33/limit/computations/03_id.out`:24**
  ```
  regime boundaries: [('S1', datetime.date(1968, 9, 3), 6801), ('S2', datetime.date(1971, 12, 7), 7149), ('S3', datetime.date(1972, 1, 4), 7201), ('S4', datetime.date(1982, 1, 19), 8203), ('S5', datetime.date(1986, 6, 17), 8624), ('S6', datetime.date(1990, 11, 13), 9046), ('S7', datetime.date(1993, 9, 14), 9337), ('S8', datetime.date(2000, 7, 8), 1080), ('S9', datetime.date(2004,
  ```
- **[Mor99] `titi2/angel33/limit/maps2/out/m3/m3_S2.json`:2**
  ```
  "regime": "S2",
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:13**
  ```
  486eda0 | 2026-11-12 20:58:28 +0000 | R1: use the attached stage2_colex_formal.csv as the regimes file
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:14**
  ```
  9ef7b01 | 2026-11-12 20:55:30 +0000 | R1: blind agent folder (instructions, original workbook, structural regimes) for approval
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:27**
  ```
  60cfbb6 | 2026-11-12 11:12:25 +0000 | Stage 1 time axis: draw weekdays, gaps, and date-value tests within regimes; register
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:32**
  ```
  f4924df | 2026-11-10 16:44:26 +0000 | Stage 2: per-regime colex rank/unrank codec with full roundtrip; register
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:33**
  ```
  e7abe80 | 2026-11-10 16:27:09 +0000 | Add jspreadsheet.xlsx and generator analysis (colex mapping, axioms, regimes, transition tests); register
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:34**
  ```
  8a8da69 | 2026-11-10 16:13:38 +0000 | Add batch 14 (marked most important): piecewise model, regimes, toolbox; highlight at top of registry
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__nice-pasteur-w3a30u__COMMITS.txt`:36**
  ```
  9a7aa7c | 2026-11-10 15:58:20 +0000 | Add batch 12: 4,558-row regimes, K1 decision, generator framing; register
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/system_profile/computations/p1_time_out.txt`:1**
  ```
  ## 1A. Transition class per regime (within regime): nominal / shifted ; freezes dC=0 in each
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/system_profile/computations/p1_time_out.txt`:15**
  ```
  ## 1B. cls of target record per regime (TUE / SAT / SHIFTED_OTHER), transitions within regime
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/system_profile/computations/p1_time_out.txt`:55**
  ```
  ## 1E. Long intervals (resets): weekly regimes h>=14, two-slot regimes h>=7
  ```
- **[Mor99] `titi2/angel33/limit/run2/computations/01_system_laws.py`:54**
  ```
  print('within-regime transitions:', len(T), '; regime boundaries:', len(R) - 1 - len(T))
  ```
- **[Mor99] `titi2/angel33/limit/run2/computations/01_system_laws.py`:93**
  ```
  print('breaks (within regime):', len(br))
  ```
- **[Mor99] `titi2/angel33/exports/angel33_package.zip ! angel33/transfer/computations/t1_actual_transfer_out.txt`:1**
  ```
  transitions inside regime: 4547  type I: 2029  type II: 2518
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/reset/computations/r2b_reference.py`:2**
  ```
  # (b = record n, a = record n-L, c = record n+L, same regime, L in {50,100,200}). If consecutive steps carry continuity,
  ```
- **[Mor99] `angel33/limit/code/r04_qa.py`:1**
  ```
  """r04_qa.py REGIME [REGIME...] | all -- Q-A: exhaustive search "who carries information from record n to n+1".
  ```
- **[Mor99] `angel33/limit/code/r04_qa.py`:8**
  ```
  Domain of a key with maximal lag L: all transitions n->n+1 inside the regime with n >= L-1 (complete).
  ```
- **[Mor99] `angel33/limit/code/r04_qa.py`:21**
  ```
  from common import load, regime, dump, OUT, REGIMES
  ```
- **[Mor99] `angel33/limit/code/r04_qa.py`:24**
  ```
  regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
  ```
- **[Mor99] `angel33/limit/code/r04_qa.py`:62**
  ```
  g = regime(d, s)
  ```
- **[Mor99] `angel33/limit/code/r04_qa.py`:82**
  ```
  meta = {'regime': s, 'transitions': T, 'features': fnames, 'targets': TARGETS, 'n_keys': len(keys), 'chunk': CHUNK,
  ```
- **[Mor99] `titi2/angel33/s11_feasible/computations/f1_f4_out.txt`:3**
  ```
  row index n=759 date=1983-04-19 id=8316 regime=S4 -> inside S11: False ; sorted=[6, 12, 13, 31, 33, 34] ; sorted passes law: True
  ```
- **[Mor99] `angel33/claude/code/algebraic_maps.py`:1**
  ```
  """Concrete tests of the requested map families on all regimes S1-S11.
  ```
- **[Mor99] `angel33/claude/code/algebraic_maps.py`:6**
  ```
  D) idempotent reset at regime boundaries: first record of S_{i+1} equal to a fixed 'base' or function of last of S_i."""
  ```
- **[Mor99] `angel33/claude/code/algebraic_maps.py`:45**
  ```
  # D: regime boundaries
  ```
- **[Mor99] `titi2/angel33/limit/out/T123/T123_S8.json`:2**
  ```
  "regime": "S8",
  ```
- **[Mor99] `angel33/limit/maps4/code/j_test.py`:1**
  ```
  """j_test.py REGIMES|all -- U6, U8, U14, M2 on the system state.
  ```
- **[Mor99] `angel33/limit/maps4/code/j_test.py`:20**
  ```
  g = regime(d, s); st = sysstate(g); n = len(g); Nt = n - 1; ids = st['ids']; j = st['j']; m = st['m']; X = st['X']; C = st['C']
  ```
- **[Mor99] `angel33/limit/maps4/code/j_test.py`:22**
  ```
  r = {'regime': s, 'type': st['type'], 'transitions': Nt, 'j_values': {int(k): int(v) for k, v in sorted(collections.Counter(j).items())}}
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/data/clusters.csv`:23**
  ```
  21,10,1.0,order_lattice,0.2,simplx/decisions;simplx/structure;simplx/structure2,3,claude/dazzling-edison-5c0ijv;claude/upbeat-davinci-lmgylr;simplx,cset set structure order regimes c-1 criterion states regime boundary,simplx/code/s01_segments.py;simplx/decisions/d02_dimension_of_state.py;simplx/decisions/outputs/d02_dimension_of_state.txt;simplx/s01_regimes.py
  ```

### `shift map` — 36 שורות ייחודיות

- **[Mor] `pop/admiring-babbage-6frgmj/analysis_scripts/full_4558/pasted_4558_regimes_k1_generator.md`:118**
  ```
  במקום פונקציות מעבר ליניאריות (y = ax + b), המעבר משורה t לשורה t+1 מתבצע דרך אופרטורי תמורה (Permutation & Shift Operators) בתוך הסימפלקס:
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:6069**
  ```
  U06068	R1_BATTERY	C_report	959c204f8166	210	T	15.6	0	[15.6.py] [15.6.txt]		G05360	| 15.6 | 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. | [15.6.py](https://github.com/beautiti/Mor/blob/98e7c72d859bc24eb0b44f2b98c21faa9ec0584f/R1/tests/15.6.py) | [15.6.txt](https://github.com/beautiti/Mor/blob/98e7c72d859bc24eb0b44f2b98c21faa9ec0584f/R1/ou
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:31**
  ```
  P1-000030	DS-C4	DS	חישוב	term	התאמה מלאה	| ☑ | `R1/tests/15.5.py` + `R1/outputs/15.5.txt` | לחשב את Minimum coordinate constraints to lock x.. פלט: Minimum coordinate constraints to lock every x: 6 | ⏎ | ☑ | `R1/tests/15.6.py` + `R1/outputs/15.6.txt` | למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.. פלט: additional: address shift z -> z+1 mod ¦D
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:47**
  ```
  P1-000046	DS-C4	DS	חישוב	term	התאמה מלאה	15.4 לחשב את Minimum scalar constraints to lock x. ⏎ 15.5 לחשב את Minimum coordinate constraints to lock x. ⏎ 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. ⏎ 15.7 לחשב את Empirical S11 Sequence: מצבי z חוזרים ותת־מסלולים סגורים. ⏎ 	R1/AGENT_INSTRUCTIONS.md:204	claude/R1-blind	Mor	2026-11-12	20	Mor:c
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:48**
  ```
  P1-000047	DS-C4	DS	חישוב	term	התאמה מלאה	15.5 לחשב את Minimum coordinate constraints to lock x. ⏎ 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. ⏎ 15.7 לחשב את Empirical S11 Sequence: מצבי z חוזרים ותת־מסלולים סגורים. ⏎  ⏎ ---	R1/AGENT_INSTRUCTIONS.md:205	claude/R1-blind	Mor	2026-11-12	20	Mor:claude/nice-pasteur-w3a30u|R1/AGENT_INSTRUCTIONS
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:102**
  ```
  P1-000101	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	CHECK 15.6 ⏎ TASK: 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. ⏎  ⏎ === Definition ===	R1/outputs/15.6.txt:2	claude/R1-blind	Mor	2026-11-12	0		4da43ac9e1e6e5d0264f4aae3225c9461a2a85f046bf15f652b492e07cec1b30
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:422**
  ```
  P1-000421	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	ID = '15.6' ⏎ print("CHECK", ID) ⏎ print("TASK:", '15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.') ⏎  ⏎ c = ctx(); NA, K = c['NA'], c['K']	R1/tests/15.6.py:327	claude/R1-blind	Mor	2026-11-12	0		0031c4335e7866eb174ec9990aba3198110e7c13a0f9450a21f0004cda712dc7
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1969**
  ```
  P1-001968	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	    Minimum scalar constraints to lock x: 1 scalar (rank) -> 100% unique recovery ⏎     Minimum coordinate constraints to lock x: 5 coordinates + row_sum -> 100% unique recovery ⏎ Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of exa
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1970**
  ```
  P1-001969	DS-C4	DS	חישוב	term	התאמה מלאה	Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of exact cycle length L = 16,273,488. ⏎     2. Empirical S11 Sequence (1,749 states): ⏎        0 repeated z states (1,749 distinct addresses) -> 0 closed sub-orbits of length <= 1748.	analysis_s
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:1971**
  ```
  P1-001970	DS-M3	DS	מדד	term	התאמה מלאה	Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of exact cycle length L = 16,273,488. ⏎     2. Empirical S11 Sequence (1,749 states): ⏎        0 repeated z states (1,749 distinct addresses) -> 0 closed sub-orbits of length <= 1748.	analysis_scr
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2108**
  ```
  P1-002107	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	    Minimum scalar constraints to lock x: 1 scalar (rank) -> 100% unique recovery ⏎     Minimum coordinate constraints to lock x: 5 coordinates + row_sum -> 100% unique recovery ⏎ Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of exa
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2109**
  ```
  P1-002108	DS-C4	DS	חישוב	term	התאמה מלאה	Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of exact cycle length L = 16,273,488. ⏎     2. Empirical S11 Sequence (1,749 states): ⏎        0 repeated z states (1,749 distinct addresses) -> 0 closed sub-orbits of length <= 1748.	analysis_s
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2110**
  ```
  P1-002109	DS-M3	DS	מדד	term	התאמה מלאה	Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of exact cycle length L = 16,273,488. ⏎     2. Empirical S11 Sequence (1,749 states): ⏎        0 repeated z states (1,749 distinct addresses) -> 0 closed sub-orbits of length <= 1748.	analysis_scr
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2177**
  ```
  P1-002176	PG-C5	PG	חישוב	symbol	התאמה מלאה	 ⏎ 3. אופי המעבר הדיסקרטי (Combinatorial Transitions) ⏎ במקום פונקציות מעבר ליניאריות (y = ax + b), המעבר משורה t לשורה t+1 מתבצע דרך אופרטורי תמורה (Permutation & Shift Operators) בתוך הסימפלקס: ⏎ Bullet הצעדים אינם "מחליקים" ברציפות אלא מבצעים קפיצות דיסקרטיות (Jumps) המוגבלות על ידי גבולות הסימפלקס המותרים (אקסיומות P1–P3). ⏎ Bullet
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2178**
  ```
  P1-002177	PG-C5	PG	חישוב	symbol	התאמה מלאה	3. אופי המעבר הדיסקרטי (Combinatorial Transitions) ⏎ במקום פונקציות מעבר ליניאריות (y = ax + b), המעבר משורה t לשורה t+1 מתבצע דרך אופרטורי תמורה (Permutation & Shift Operators) בתוך הסימפלקס: ⏎ Bullet הצעדים אינם "מחליקים" ברציפות אלא מבצעים קפיצות דיסקרטיות (Jumps) המוגבלות על ידי גבולות הסימפלקס המותרים (אקסיומות P1–P3). ⏎ Bullet לכ
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2238**
  ```
  P1-002237	PG-C5	PG	חישוב	symbol	התאמה מלאה	2. פלטי המעבר הדיסקרטי (Combinatorial State Transitions) ⏎ במקום נוסחאות רגרסיה ליניאריות המניבות R^2 חלקי, הפלטים של המחולל הקומבינטורי מבוססים על מעברי תמורה דיסקרטיים (Combinatorial Shifts): ⏎  * פעולת Unrank: לקחת את אינדקס המצב z_t ולפענח אותו מחדש למבנה הסימפלקס המדויק של 7 העמודות (Q, W, E, R, T, y, \text{Abc}). ⏎  * אופרטור היס
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:4591**
  ```
  label	[15.6.txt]	none written	paren	RG-U06068 registry_enriched.tsv [C_report] (auto-extracted unit) R1_BATTERY:210 blob 959c204f8166 [15.6.py] [15.6.txt] (none written) | 15.6 | 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. | [15.6.py](https://gi	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	7139	15
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4337**
  ```
  P1-000046	DS-C4	DS	חישוב	התאמה מלאה	15.6: מבנה המסלולים של אופרטור ההזזה הקנוני T_can — מספר המסלולים ואורכיהם.	S11	קיים ומוכח/מאומת		15.4 לחשב את Minimum scalar constraints to lock x. ⏎ 15.5 לחשב את Minimum coordinate constraints to lock x. ⏎ 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. ⏎ 15.7 לחשב את Empirical S11 Sequence: מצבי z חוזרי
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4338**
  ```
  P1-000047	DS-C4	DS	חישוב	התאמה מלאה	15.7: רצף S11 האמפירי — מצבי z חוזרים ותת-מסלולים סגורים.	S11	קיים ומוכח/מאומת		15.5 לחשב את Minimum coordinate constraints to lock x. ⏎ 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. ⏎ 15.7 לחשב את Empirical S11 Sequence: מצבי z חוזרים ותת־מסלולים סגורים. ⏎  ⏎ ---	R1/AGENT_INSTRUCTIONS.md:205	claude/R1-b
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4339**
  ```
  P1-000101	DS-C4	DS	חישוב	התאמה מילולית בלבד		S11	קיים ומוכח/מאומת		CHECK 15.6 ⏎ TASK: 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. ⏎  ⏎ === Definition ===	R1/outputs/15.6.txt:2	claude/R1-blind	Mor	2026-11-12	0	4da43ac9e1e6e5d0264f4aae3225c9461a2a85f046bf15f652b492e07cec1b30
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4347**
  ```
  P1-000421	DS-C4	DS	חישוב	התאמה מילולית בלבד		S11	קיים ומוכח/מאומת		ID = '15.6' ⏎ print("CHECK", ID) ⏎ print("TASK:", '15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.') ⏎  ⏎ c = ctx(); NA, K = c['NA'], c['K']	R1/tests/15.6.py:327	claude/R1-blind	Mor	2026-11-12	0	0031c4335e7866eb174ec9990aba3198110e7c13a0f9450a21f0004cda712dc7
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4414**
  ```
  P1-001968	DS-C4	DS	חישוב	התאמה מילולית בלבד		S11	קיים ומוכח/מאומת		Minimum scalar constraints to lock x: 1 scalar (rank) -> 100% unique recovery ⏎     Minimum coordinate constraints to lock x: 5 coordinates + row_sum -> 100% unique recovery ⏎ Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonia
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4415**
  ```
  P1-001969	DS-C4	DS	חישוב	התאמה מלאה	אופרטור ההזזה T_can(z) = (z+1) mod 16,273,488: מסלול המילטוני סגור יחיד באורך מחזור L = 16,273,488; רצף S11 (1,749 מצבים): 0 מצבי z חוזרים (1,749 כתובות שונות), ולכן 0 תת-מסלולים סגורים באורך ≤ 1748.	S11	קיים ומוכח/מאומת		Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single cl
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4418**
  ```
  P1-002107	DS-C4	DS	חישוב	התאמה מילולית בלבד		S11	קיים ומוכח/מאומת		Minimum scalar constraints to lock x: 1 scalar (rank) -> 100% unique recovery ⏎     Minimum coordinate constraints to lock x: 5 coordinates + row_sum -> 100% unique recovery ⏎ Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonia
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4419**
  ```
  P1-002108	DS-C4	DS	חישוב	התאמה מלאה	אופרטור ההזזה T_can(z) = (z+1) mod 16,273,488: מסלול המילטוני סגור יחיד באורך מחזור L = 16,273,488; רצף S11 (1,749 מצבים): 0 מצבי z חוזרים (1,749 כתובות שונות), ולכן 0 תת-מסלולים סגורים באורך ≤ 1748.	S11	קיים ומוכח/מאומת		Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single cl
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:5504**
  ```
  P1-001970	DS-M3	DS	מדד	התאמה מלאה	אופרטור ההזזה T_can(z) = (z+1) mod 16,273,488: מסלול המילטוני סגור יחיד באורך מחזור L = 16,273,488; רצף S11 (1,749 מצבים): 0 מצבי z חוזרים, 0 תת-מסלולים סגורים באורך ≤ 1748.	S11	קיים ומוכח/מאומת		Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single closed Hamiltonian orbit of ex
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:5509**
  ```
  P1-002109	DS-M3	DS	מדד	התאמה מלאה	אופרטור ההזזה T_can(z) = (z+1) mod 16,273,488: מסלול המילטוני סגור יחיד באורך מחזור L = 16,273,488; רצף S11 (1,749 מצבים): 0 מצבי z חוזרים (1,749 כתובות שונות), ולכן 0 תת-מסלולים סגורים באורך ≤ 1748.	S11	קיים ומוכח/מאומת		Closed_Orbits_and_Cycle_Lengths: ⏎     1. Canonical Shift Operator T_can(z) = (z + 1) mod 16,273,488: ⏎        1 single clos
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/agent_scratch/work/tails.txt`:2122**
  ```
  print("TASK:", '15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.')
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/deterministic_catalog.zip ! DETERMINISTIC_CATALOG.tsv`:29**
  ```
  DS12	T_can — עוקב קנוני	פונקציה דטרמיניסטית	T_can(z) = (z + 1) mod |𝒟|	z, |𝒟|	לא מסווג	T_can: T_can(z) = (z+1) mod |𝒟|: עוקב בקידוד colex	MEA-3dff76d6	UNSCOPED [ללא אוכלוסייה (הגדרה)]	0	[MEA-3dff76d6] TASK: 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. @ Mor:Titi:branch_docs/Mor/R1-blind/R1/outputs/15.6.txt:2
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/labels_meanings.tsv`:1260**
  ```
  T_can	1	Tcan.succ	T_can(z) = (z+1) mod |𝒟|: עוקב בקידוד colex	TASK: 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.	Mor:Titi:branch_docs/Mor/R1-blind/R1/outputs/15.6.txt	2	2026-11-12..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbNau86WXPH3ZBy2hhJ;session_01UxBFa478fRuzJqRR81QHyt	claude	219	2026-11-12	2026-12-06	11	curated	mine 
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/labels_meanings.tsv`:1264**
  ```
  T_can	1	Tcan.succ	T_can(z) = (z+1) mod |𝒟|: עוקב בקידוד colex	15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.	Mor:commit 9ef7b01054:R1/AGENT_INSTRUCTIONS.md	204	2026-11-12..2026-11-12	session_01BnjUbNau86WXPH3ZBy2hhJ	claude	219	2026-11-12	2026-12-06	11	curated	mine (auditor): line contains the string and matches /./; first matching rule wins
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/labels_meanings.tsv`:1660**
  ```
  TASK	96	auto.43	אוטומטי: operator ואורכם מסלולים shift אורכם מצוא	# למצוא את מבנה המסלולים של canonical shift operator t_can: מספר המסלולים ואורכם.	Mor:Titi:branch_docs/Mor/R1-blind/R1/outputs/15.6.txt:2					2				auto (unverified)	mine (auditor): average-linkage Jaccard>=0.2 over content words of the gloss (03_group.py); NOT read by a human
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-29xco7/files/domain_filter_documentation/agents/work_notes/G1_outputs_notes.txt`:1346**
  ```
  2	TASK: 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:7138**
  ```
  RG-U06068	registry_enriched.tsv [C_report] (auto-extracted unit)	R1_BATTERY:210 blob 959c204f8166	[15.6.py] [15.6.txt]	(none written)	| 15.6 | 15.6 למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם. | [15.6.py](https://github.com/beautiti/Mor/blob/98e7c72d859bc24eb0b44f2b98c21faa9ec0584f/R1/tests/15.6.py) | [15.6.txt](https://github.com/beautiti/Mor
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:11810**
  ```
  OS0152	owner_section_units.tsv (section heading says owner text)	pasted_4558_regimes_k1_generator:118 under "<!-- טקסט שהודבק בצ'אט ב־2026-11-10, נשמר כפי שהוא -->"	heading: <!-- טקסט שהודבק בצ'אט ב־2026-11-10, נשמר כפי שהוא --> | yes	(none written)	במקום פונקציות מעבר ליניאריות (y = ax + b), המעבר משורה t לשורה t+1 מתבצע דרך אופרטורי תמורה (Permutation & Shift Operators) בתוך 
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:13622**
  ```
  OS1964	owner_section_units.tsv (section heading says owner text)	pasted_piecewise_combinatorial_outputs:13 under "<!-- טקסט שהודבק בצ'אט ב־2026-11-10, נשמר כפי שהוא -->"	heading: <!-- טקסט שהודבק בצ'אט ב־2026-11-10, נשמר כפי שהוא --> | yes	(none written)	* אופרטור היסט (Shift Operator): מעבר וקטורי שבו ההפרש בין מצב t למצב t+1 מוגבל אך ורק על ידי חוקי הסדר של הקולקס (Colexicogr
  ```


---

## סעיף 10 — Control Actions on Trajectory

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `trajectory` | 104 | 579 |  |
| `rest forced` | 37 | 67 |  |
| `orbit in OmegaxM` | 0 | 0 | אפס |

### `rest forced` — 20 שורות ייחודיות

- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:36**
  ```
  | **השלמה כפויה (AX3)** | ‏`it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}` | ‏`analysis_scripts/expected_logs/math_axioms.txt`, שורה 31 |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/math_axioms.output.txt`:31**
  ```
  [PASS] AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:110**
  ```
  109,math_axioms.py,AX3-NESTED,"chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4",PASS,W328,TAUT,🟥,"טאוטולוגיה: נובע מהגדרת המרחב, מהמיון או מהשייכות ל־D. מוצג כממצא"
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:98**
  ```
  | **מניעת קיפאון (Non-blocking)** | ‏`[PASS] AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion`; ‏`nesting identity`; ‏`rest forced. Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}` | [פ] math_axioms שורות 28–32 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:111**
  ```
  | **אירועים כפויים** | גניבת משבצת 9/9. ‏14 מתוך 22 נקודות בסיס עם צעד הבא יחיד. ‏12 מתוך 22 קובעות את המשטר הבא. ‏"rest forced" בחמש שורות. המילה '121' בלתי אפשרית לפי חוק הבסיס | [ח]; ‏[פ] A7, ‏math_axioms ו-identity_log שורה 245 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:135**
  ```
  5. **אכיפה.** יש אירועים כפויים (9/9, ‏14/22, ‏12/22, ‏"rest forced", ‏'121'). מסכת ההרשאות היא Ω_S11, יחד עם הימים החסומים (3,404 רשומות, 0 בחגים).
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:8664**
  ```
  token	t	rest forced	paren	| ☐ | 31 | [PASS] AX3-NESTED \| chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5} |	Mor:Titi:analysis_scripts/PASS.md	76	17
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_report.zip ! MOR_mapping/╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_ALL_CHECKS.md`:223**
  ```
  | 109 | AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4 | PASS | W328 | טאוטולוגיה 🟥 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/AGENT_MACHINE_NAME.md`:39**
  ```
  - **הכפייה בתוך הרשומה** [N2:L76]: "it reaches 1 at step t<6 iff x_t = 31+t (rest forced)". כאשר x_t = 31+t, שאר הקואורדינטות כפויות. זה "מעבר כפוי" בתוך בניית הרשומה, ולא אירוע כפוי במובן של DES.
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:42**
  ```
  > `[PASS] AX3-NESTED | chain strictly decreasing until it reaches 1 ... it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}`
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:55**
  ```
  **מעבר כפוי בתוך אותו אוטומט:** כאשר ‏x_t = 31+t, יש השלמה יחידה ("rest forced"). זה קרה ב-5 שורות: 104, ‏127, ‏151, ‏177 ו-216. זו ראיה חיובית לאירוע כפוי, כלומר מעבר יחיד בלי דרגת חופש, ברמת בניית המצב.
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:70**
  ```
  3. **AX3 "rest forced"** בחמש שורות (סעיף ב).
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:127**
  ```
  - יש מעברים כפויים בתוך ה-plant: גניבת משבצת 9/9, ‏A7 ‏14/22, ו-AX3 "rest forced".
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md`:6167**
  ```
  - `Mor:claude/modest-cray-17n6ig:analysis_scripts/PASS.md (+2 copies):76` — | ☐ | 31 | [PASS] AX3-NESTED \| chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5} |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md`:7943**
  ```
  - `Mor:claude/modest-cray-17n6ig:analysis_scripts/expected_logs/math_axioms.txt (+3 copies):31` — [PASS] AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md`:8089**
  ```
  - `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/blissful-gauss-a9wsla/branch_mapping_report/02_brave-brown_ALL_CHECKS.md (+3 copies):223` — | 109 | AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4 | PASS | W328 | טאוטולוגיה 🟥 |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT_MACHINE_NAME.md`:75**
  ```
  **מעבר כפוי בתוך הבנייה** [N2:L31]: "it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}".
  ```
- **[Mor] `Kiki2/tree/out/content/59bc2243fb04.txt`:14**
  ```
  x	Latin letter with sub/superscript (and bare in math context)	claude	Mor:claude/modest-cray-17n6ig:analysis_scripts/PASS.md (+2 copies)	76	| ☐ | 31 | [PASS] AX3-NESTED \\| chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5} |
  ```
- **[Mor] `Kiki2/tree/out/content/59bc2243fb04.txt`:1936**
  ```
  x	Latin letter with sub/superscript (and bare in math context)	claude	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/blissful-gauss-a9wsla/branch_mapping_report/02_brave-brown_ALL_CHECKS.md (+3 copies)	223	| 109 | AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/analysis_scripts/PASS.md`:76**
  ```
  | ☐ | 31 | [PASS] AX3-NESTED \| chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5} |
  ```

### `trajectory` — 50 שורות ייחודיות

- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:38**
  ```
  "Trajectory in a finite state space, map f: D->D, difference operator Delta z, orbits, cycles, transitions between consecutive states, state vector X_t.",
  ```
- **[Mor] `branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/scripts/taxonomy.py`:40**
  ```
  ["trajectory", "orbit", "transition", "dynamics", "state space", "f: d", "next state", "מסלול", "מעבר", "דינמי", "מרחב מצבים"]),
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:946**
  ```
  id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3.
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:947**
  ```
  שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp;
  ```
- **[Mor99] `angel/Tomi1/computations/c8_mealy.py`:2**
  ```
  # Trajectories = list of blocks; every block starts in the reset state q0 = 0 (modes *_free: only the first block;
  ```
- **[Mor99] `Titi/batch9_geometric_study/files/01_CHECKLIST.md`:82**
  ```
  ## 4. Layer III: empirics of the observed trajectory (status: data / count)
  ```
- **[Mor] `Kiki2/tree/out/content/a7f623f92007.txt`:124**
  ```
  #           hence q >= max_sigma #{outputs for sigma} (lower bound). A trajectory
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/agent2/code/verify_machine.py`:80**
  ```
  # --- step-level event and trajectory-level event
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:4158**
  ```
  P1-004157	DS-C4	DS	חישוב	term	התאמה מלאה	      the nominal weekly point v* = e_0 + e_4 (Tue, Sat) <-> (4,3) = (Tue->Sat, Sat->Tue). ⏎  D-h4 symmetry vs dynamics (resolves contradiction 4): the reflection x -> 4 - x is a SYMMETRY of v*; the step map ⏎       sigma(h) = 7 - h is DYNAMICS along the trajectory. They are reported separately. ⏎ Data: every S11 element is placed; empty
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:5550**
  ```
  P1-005549	DS-C4	DS	חישוב	term	התאמה מלאה	  ["kendall", "spearman", "order statistic", "quantile", "ecdf", "dominance", "סטטיסטיקות סדר", "שליטה סטוכסטית"]), ⏎  ("dynamical_systems", "Discrete dynamical systems", "מערכות דינמיות בדידות", ⏎   "Trajectory in a finite state space, map f: D->D, difference operator Delta z, orbits, cycles, transitions between consecutive states, stat
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:5551**
  ```
  P1-005550	DS-C4	DS	חישוב	term	התאמה מלאה	 ("dynamical_systems", "Discrete dynamical systems", "מערכות דינמיות בדידות", ⏎   "Trajectory in a finite state space, map f: D->D, difference operator Delta z, orbits, cycles, transitions between consecutive states, state vector X_t.", ⏎   "מסלול במרחב מצבים סופי, העתקה f מ-D ל-D, אופרטור ההפרש Δz, מסלולים ומחזורים, מעברים בין מצבים עוק
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:5552**
  ```
  P1-005551	DS-M3	DS	מדד	term	התאמה מלאה	 ("dynamical_systems", "Discrete dynamical systems", "מערכות דינמיות בדידות", ⏎   "Trajectory in a finite state space, map f: D->D, difference operator Delta z, orbits, cycles, transitions between consecutive states, state vector X_t.", ⏎   "מסלול במרחב מצבים סופי, העתקה f מ-D ל-D, אופרטור ההפרש Δz, מסלולים ומחזורים, מעברים בין מצבים עוקבי
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:5553**
  ```
  P1-005552	DS-C4	DS	חישוב	term	התאמה מלאה	  "Trajectory in a finite state space, map f: D->D, difference operator Delta z, orbits, cycles, transitions between consecutive states, state vector X_t.", ⏎   "מסלול במרחב מצבים סופי, העתקה f מ-D ל-D, אופרטור ההפרש Δz, מסלולים ומחזורים, מעברים בין מצבים עוקבים, וקטור מצב.", ⏎   ["trajectory", "orbit", "transition", "dynamics", "state s
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:5554**
  ```
  P1-005553	DS-C1	DS	חישוב	term	התאמה מלאה	  ["trajectory", "orbit", "transition", "dynamics", "state space", "f: d", "next state", "מסלול", "מעבר", "דינמי", "מרחב מצבים"]), ⏎  ("automata_sysid", "Automata theory & system identification", "תורת האוטומטים וזיהוי מערכות", ⏎   "Finite automata, Mealy machines, transition rules, counter / filtered-enumeration hypotheses, identifiabil
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9383**
  ```
  P1-009382	DS-C4	DS	חישוב	term	התאמה מלאה	P("distinct X_t:", len(Xfull), "| distinct (s_t,C_t):", len(fib), "| distinct s_t:", len(set(map(tuple, s))), "of", n) ⏎ P("fill ratio of X: %d / %d = %.3e ;  of F: %d / %d = %.3e" % (n, nX, n / nX, len(fib), nF, len(fib) / nF)) ⏎ # trajectory graph on the distinct points ⏎ P("trajectory graph: %d vertices, %d edges, in/out-degree max 1,
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9384**
  ```
  P1-009383	DS-C4	DS	חישוב	term	התאמה מלאה	P("fill ratio of X: %d / %d = %.3e ;  of F: %d / %d = %.3e" % (n, nX, n / nX, len(fib), nF, len(fib) / nF)) ⏎ # trajectory graph on the distinct points ⏎ P("trajectory graph: %d vertices, %d edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness" % (n, n - 1)) ⏎ OUT["spaces"] = dict(n=n, H=Hset, F=nF, B=nB
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9403**
  ```
  P1-009402	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	distinct X_t: 1749 | distinct (s_t,C_t): 1749 | distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness ⏎  ⏎ ======================================
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9418**
  ```
  P1-009417	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	distinct X_t: 1749 | distinct (s_t,C_t): 1749 | distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness ⏎  ⏎ ======================================
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9429**
  ```
  P1-009428	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	distinct X_t: 1749 | distinct (s_t,C_t): 1749 | distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness ⏎  ⏎ ======================================
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:10058**
  ```
  P1-010057	DS-C4	DS	חישוב	term	התאמה מלאה	--- ⏎  ⏎ ## 3. שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory & Support) ⏎ **מעמד השכבה:** [נתון] (תיאור עובדתי של המסלול). **מקור:** `out/01_verify_S11_claims.json`, ‏`system_report/out/04_data.json`. ⏎ **צ'ק-ליסט:** A.3, ‏M.1–M.5, ‏P.3, ‏R.2.	exports/ALL_REPORTS_AND_LOGS.zip!master_synthesis/MASTER_SYNTHESIS.md:120	claude/fer
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:10059**
  ```
  P1-010058	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎ ## 3. שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory & Support) ⏎ **מעמד השכבה:** [נתון] (תיאור עובדתי של המסלול). **מקור:** `out/01_verify_S11_claims.json`, ‏`system_report/out/04_data.json`. ⏎ **צ'ק-ליסט:** A.3, ‏M.1–M.5, ‏P.3, ‏R.2. ⏎ 	exports/ALL_REPORTS_AND_LOGS.zip!master_synthesis/MASTER_SYNTHESIS.md:121	claude/ferven
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:10454**
  ```
  P1-010453	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎  ⏎                                                          ‫‪ .3‬שכבה ‪ :III‬אמפיריקה של הסדרה הנצפית (‪)Empirical Trajectory & Support‬‬ ⏎                      ‫מעמד השכבה‪[ :‬נתון] (תיאור עובדתי של המסלול)‪ .‬מקור‪,out/01_verify_S11_claims.json :‬‏‪ .system_report/out/04_data.json‬צ’ק‪-‬ליסט‪,A.3 :‬‏‪,M.1–M.5‬‏‪,P.3‬‏‪.R.2‬‬ ⏎
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:10455**
  ```
  P1-010454	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎                                                          ‫‪ .3‬שכבה ‪ :III‬אמפיריקה של הסדרה הנצפית (‪)Empirical Trajectory & Support‬‬ ⏎                      ‫מעמד השכבה‪[ :‬נתון] (תיאור עובדתי של המסלול)‪ .‬מקור‪,out/01_verify_S11_claims.json :‬‏‪ .system_report/out/04_data.json‬צ’ק‪-‬ליסט‪,A.3 :‬‏‪,M.1–M.5‬‏‪,P.3‬‏‪.R.2‬‬ ⏎
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:10607**
  ```
  P1-010606	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎  ⏎                                                                                ‫‪ .3‬שכבה ‪ :III‬אמפיריקה של הסדרה הנצפית (‪)Empirical Trajectory & Support‬‬ ⏎                                            ‫מעמד השכבה‪[ :‬נתון] (תיאור עובדתי של המסלול)‪ .‬מקור‪,out/01_verify_S11_claims.json :‬‏‪ .system_report/out/04_data.json‬צ’ק‪-‬ל
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:10608**
  ```
  P1-010607	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎                                                                                ‫‪ .3‬שכבה ‪ :III‬אמפיריקה של הסדרה הנצפית (‪)Empirical Trajectory & Support‬‬ ⏎                                            ‫מעמד השכבה‪[ :‬נתון] (תיאור עובדתי של המסלול)‪ .‬מקור‪,out/01_verify_S11_claims.json :‬‏‪ .system_report/out/04_data.json‬צ’ק‪-‬ליסט
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:11298**
  ```
  P1-011297	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	<hr /> ⏎ <h2 ⏎ id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3. ⏎ שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2>	exports/ALL_REPORTS_AND_LOGS.zip!exports/pdf/master_synthesis__MASTER_SYNTHESIS.html:709	claude/fervent-bell-fnpcy4	Mor99	2026-11-22	1	Mor99:claude/fervent-bell-fnp
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:11299**
  ```
  P1-011298	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	<h2 ⏎ id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3. ⏎ שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2> ⏎ <p><strong>מעמד השכבה:</strong> [נתון] (תיאור עובדתי של המסלול).	exports/ALL_REPORTS_AND_LOGS.zip!exports/pdf/master_synthesis__MASTER_SYNTHESIS.html:710	claude/fervent-be
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:11300**
  ```
  P1-011299	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2> ⏎ <p><strong>מעמד השכבה:</strong> [נתון] (תיאור עובדתי של המסלול). ⏎ <strong>מקור:</strong> <code>out/01_verify_S11_claims.json</code>, ⏎ ‏<code>system_report/out/04_data.json</code>. <strong>צ’ק-ליסט:</strong>	exports/ALL_REPORTS_AND_LOGS.zip!exports/
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:11568**
  ```
  P1-011567	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	<hr /> ⏎ <h2 ⏎ id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3. ⏎ שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2>	exports/ALL_REPORTS_AND_LOGS.zip!exports/pdf/ALL_REPORTS.html:946	claude/fervent-bell-fnpcy4	Mor99	2026-11-22	1	Mor99:claude/fervent-bell-fnpcy4|exports/pdf/ALL_REP
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:11569**
  ```
  P1-011568	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	<h2 ⏎ id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3. ⏎ שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2> ⏎ <p><strong>מעמד השכבה:</strong> [נתון] (תיאור עובדתי של המסלול).	exports/ALL_REPORTS_AND_LOGS.zip!exports/pdf/ALL_REPORTS.html:947	claude/fervent-bell-fnpcy4	Mor99	2026-11
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:11570**
  ```
  P1-011569	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2> ⏎ <p><strong>מעמד השכבה:</strong> [נתון] (תיאור עובדתי של המסלול). ⏎ <strong>מקור:</strong> <code>out/01_verify_S11_claims.json</code>, ⏎ ‏<code>system_report/out/04_data.json</code>. <strong>צ’ק-ליסט:</strong>	exports/ALL_REPORTS_AND_LOGS.zip!exports/
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12765**
  ```
  P1-012764	DS-C4	DS	חישוב	term	התאמה מלאה	--- ⏎  ⏎ ## 3. שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory & Support) ⏎ **מעמד השכבה:** [נתון] (תיאור עובדתי של המסלול). **מקור:** `out/01_verify_S11_claims.json`, ‏`system_report/out/04_data.json`. ⏎ **צ'ק-ליסט:** A.3, ‏M.1–M.5, ‏P.3, ‏R.2.	master_synthesis/MASTER_SYNTHESIS.md:120	claude/fervent-bell-fnpcy4	Mor99	2026-11-22
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12766**
  ```
  P1-012765	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎ ## 3. שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory & Support) ⏎ **מעמד השכבה:** [נתון] (תיאור עובדתי של המסלול). **מקור:** `out/01_verify_S11_claims.json`, ‏`system_report/out/04_data.json`. ⏎ **צ'ק-ליסט:** A.3, ‏M.1–M.5, ‏P.3, ‏R.2. ⏎ 	master_synthesis/MASTER_SYNTHESIS.md:121	claude/fervent-bell-fnpcy4	Mor99	2026-11-22	0	
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12847**
  ```
  P1-012846	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	<hr /> ⏎ <h2 ⏎ id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3. ⏎ שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2>	master_synthesis/export/MASTER_SYNTHESIS.html:709	claude/fervent-bell-fnpcy4	Mor99	2026-11-22	0		da689b7b482ebd87e352ce24339a3c3ef114fbcddfd91ec44400e8049259b0e2
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12848**
  ```
  P1-012847	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	<h2 ⏎ id="שכבה-iii-אמפיריקה-של-הסדרה-הנצפית-empirical-trajectory-support">3. ⏎ שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2> ⏎ <p><strong>מעמד השכבה:</strong> [נתון] (תיאור עובדתי של המסלול).	master_synthesis/export/MASTER_SYNTHESIS.html:710	claude/fervent-bell-fnpcy4	Mor99	2026-11-22	0		da689b7b4
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12849**
  ```
  P1-012848	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory &amp; ⏎ Support)</h2> ⏎ <p><strong>מעמד השכבה:</strong> [נתון] (תיאור עובדתי של המסלול). ⏎ <strong>מקור:</strong> <code>out/01_verify_S11_claims.json</code>, ⏎ ‏<code>system_report/out/04_data.json</code>. <strong>צ’ק-ליסט:</strong>	master_synthesis/export/MASTER_SYNTHESIS.
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12929**
  ```
  P1-012928	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎  ⏎                                                          ‫‪ .3‬שכבה ‪ :III‬אמפיריקה של הסדרה הנצפית (‪)Empirical Trajectory & Support‬‬ ⏎                      ‫מעמד השכבה‪[ :‬נתון] (תיאור עובדתי של המסלול)‪ .‬מקור‪,out/01_verify_S11_claims.json :‬‏‪ .system_report/out/04_data.json‬צ’ק‪-‬ליסט‪,A.3 :‬‏‪,M.1–M.5‬‏‪,P.3‬‏‪.R.2‬‬ ⏎
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:12930**
  ```
  P1-012929	DS-C4	DS	חישוב	term	התאמה מלאה	 ⏎                                                          ‫‪ .3‬שכבה ‪ :III‬אמפיריקה של הסדרה הנצפית (‪)Empirical Trajectory & Support‬‬ ⏎                      ‫מעמד השכבה‪[ :‬נתון] (תיאור עובדתי של המסלול)‪ .‬מקור‪,out/01_verify_S11_claims.json :‬‏‪ .system_report/out/04_data.json‬צ’ק‪-‬ליסט‪,A.3 :‬‏‪,M.1–M.5‬‏‪,P.3‬‏‪.R.2‬‬ ⏎
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A5_language.md`:69**
  ```
  | DS-C4 | "מסלול במרחב מצבים סופי, העתקה f מ־D ל־D … מסלולים ומחזורים", "orbit", "trajectory" | scripts/taxonomy.py:38–40 |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/vocab/vocab.py`:62**
  ```
  ("מסלול / מסלול סגור",["path","trajectory","מסלול"]),("שכבה / גובה (דרגה)",["layer","degree","שכבה","דרגה"]),("שיקוף μ / אינבולוציה",["mu","involution","mirror","שיקוף","אינבולוציה"]),
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! master_synthesis/MASTER_SYNTHESIS.md`:120**
  ```
  ## 3. שכבה III: אמפיריקה של הסדרה הנצפית (Empirical Trajectory & Support)
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:3767**
  ```
  P1-005553	DS-C1	DS	חישוב	התאמה מלאה	בטקסונומיית התחומים מוגדר התחום «תורת האוטומטים וזיהוי מערכות»: אוטומטים סופיים, מכונת Mealy, כללי מעבר, השערת מונה ומנייה מסוננת, זיהוי הכלל המייצר וזהות המערכת.	לא מצוין במקור	קיים ומוכח/מאומת		["trajectory", "orbit", "transition", "dynamics", "state space", "f: d", "next state", "מסלול", "מעבר", "דינמי", "מרחב מצבים"]), ⏎  ("automata_sysid
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4643**
  ```
  P1-005550	DS-C4	DS	חישוב	התאמה מלאה	בטקסונומיית התחומים מוגדר התחום «מערכות דינמיות בדידות»: מסלול במרחב מצבים סופי, העתקה f : D → D, אופרטור ההפרש Δz, מסלולים ומחזורים, מעברים בין מצבים עוקבים ווקטור מצב X_t. אחריו מוגדר התחום «תורת האוטומטים וזיהוי מערכות».	לא מצוין במקור	קיים ומוכח/מאומת		("dynamical_systems", "Discrete dynamical systems", "מערכות דינמיות בדידות", ⏎   "Traje
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4751**
  ```
  P1-009402	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 174
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4752**
  ```
  P1-009417	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	Valid	distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4753**
  ```
  P1-009428	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	11 is a reduced test run	distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory g
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:5757**
  ```
  P1-005551	DS-M3	DS	מדד	התאמה מלאה	בטקסונומיית התחומים מוגדר התחום «מערכות דינמיות בדידות»: מסלול במרחב מצבים סופי, העתקה f : D → D, אופרטור ההפרש Δz, מסלולים ומחזורים, מעברים בין מצבים עוקבים ווקטור מצב X_t.	לא מצוין במקור	קיים ומוכח/מאומת		("dynamical_systems", "Discrete dynamical systems", "מערכות דינמיות בדידות", ⏎   "Trajectory in a finite state space, map f: D->D, differen
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_analysis/00_load.py`:2**
  ```
  """S11 trajectory loader.  Input: stage2_colex_formal.csv (from R1/data/, sha256 fd6e00da...).
  ```
- **[Mor] `archive/unmerged_commits/mor99/Titi/0015-Tomi1-completion-work-in-progress-snapshot-while-age.patch`:78**
  ```
  +# Trajectories = list of blocks; every block starts in the reset state q0 = 0 (modes *_free: only the first block;
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_language.md`:54**
  ```
  - **DS-C4:** "גרף המסלול", "מסלול פשוט עם b₀ = 1 ו־b₁ = 0" (system_identity/REPORT.md:146; system_identity/META_COGNITION.md:92); "trajectory graph" (system_identity/identity_log.txt:51).
  ```


---

## סעיף 11 — Structural Asymmetry / skew

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `skew product` | 586 | 51572 |  |
| `base not read fib` | 98 | 172 |  |
| `indep of fiber` | 0 | 0 | אפס |

### `base not read fib` — 32 שורות ייחודיות

- **[Mor99] `titi2/angel33/s11_feasible/computations/f1_f4_out.txt`:34**
  ```
  |F(m_n)| does not depend on nT(m_n): all hard constraints except the j-rule are static (same F0 at every step).
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0073-S11-feasible-set-computations-3-4-final-output.patch`:31**
  ```
  +|F(m_n)| does not depend on nT(m_n): all hard constraints except the j-rule are static (same F0 at every step).
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3989**
  ```
  P1-003988	CO-K3	CO	בדיקה	symbol	התאמה מלאה	lost_tr = int((oth[:-1] | oth[1:]).sum()) ⏎ out(f"transitions with an endpoint on another weekday (removed if those days are excluded): {lost_tr} of {n-1}") ⏎ out(f"|Delta| does not depend on w: |Delta| = C(37,6) = {comb(37,6):,} with or without the other days") ⏎ out("") ⏎ out(f">> מנקודות השריג Δ: לא מוחרגות. ה־s של כל {int(oth.sum()
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:4109**
  ```
  P1-004108	PG-M5	PG	מדד	term	התאמה מלאה	rows on Sun/Mon/Wed/Thu/Fri: 232; their s in Delta: 232/232; their C in [7]: 232 ⏎ by weekday: {'Sun': 37, 'Mon': 9, 'Wed': 21, 'Thu': 164, 'Fri': 1} ⏎ distinct lattice points s on Tue/Sat rows: 1517; on other rows: 232; shared: 0 ⏎ transitions with an endpoint on another weekday (removed if those days are excluded): 460 of 1748 ⏎ |Delta| 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:4110**
  ```
  P1-004109	CO-K3	CO	בדיקה	symbol	התאמה מלאה	distinct lattice points s on Tue/Sat rows: 1517; on other rows: 232; shared: 0 ⏎ transitions with an endpoint on another weekday (removed if those days are excluded): 460 of 1748 ⏎ |Delta| does not depend on w: |Delta| = C(37,6) = 2,324,784 with or without the other days ⏎  ⏎ >> מנקודות השריג Δ: לא מוחרגות. ה־s של כל 232 השורות בימים ה
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:6188**
  ```
  P1-006187	DS-C6	DS	חישוב	term	התאמה מלאה	    -> the sum 36 does not depend on the value of C ⏎  ⏎ Q4  exact conservation law between s and C?  rank of [s1..s7, C, 1] over Q = 8 of 9 columns -> number of independent affine relations = 1 ⏎     the single relation is sum(s) = 31 (it does not contain C), so no affine law a.s + b.C = const with b != 0 holds ⏎ 	s11_alphabet/V8_sum36_
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/decisions_package/d04_Q.py`:45**
  ```
  print('at degree 2 does not depend on the reduction mod 37.')
  ```
- **[Mor] `corpus/recovered/Mor/_history/78e39533af8d_branch_mapping_report.zip ! MOR_mapping/╫ó╫á╫ú_1_hopeful-darwin-6rj5pd/hd_seg.txt`:4**
  ```
  [PASS] RECOMP | colex rank does not depend on N_A (same formula in every segment; only the bound rank < C(N_A,6) changes)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:121**
  ```
  label	ANALYTIC	definition	paren	RX44 report_explanatory_items.tsv (read manually, checked on raw) GENERATOR_REPORT.md:29; TOMI1 P015 (none on line) S1–S11 colex rank does not depend on N: the same sextuple gets the same rank in every regime definition of colex rank (Σ C(x_k−1,k)) →	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	21135	16
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:2828**
  ```
  label	P015	none on line	paren	RX44 report_explanatory_items.tsv (read manually, checked on raw) GENERATOR_REPORT.md:29; TOMI1 P015 (none on line) S1–S11 colex rank does not depend on N: the same sextuple gets the same rank in every regime definition of colex rank (Σ C(x_k−1,k)) →	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	21135	16
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/report_explanatory_items.tsv`:45**
  ```
  RX44	GENERATOR_REPORT.md:29; TOMI1 P015	(none on line)	S1–S11	colex rank does not depend on N: the same sextuple gets the same rank in every regime	definition of colex rank (Σ C(x_k−1,k))	ANALYTIC (definition)
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1109**
  ```
  P1-003988	CO-K3	CO	בדיקה	התאמה מלאה	∣Δ∣ אינו תלוי ב-w: ∣Δ∣ = C(37,6) = 2,324,784 עם הימים האחרים או בלעדיהם.	אובייקט אחר: Δ של x בלבד (31·Δ_6); K=לא מצוין; abc כלול: לא; אוכלוסייה: S11	קיים ומוכח/מאומת		lost_tr = int((oth[:-1] ∣ oth[1:]).sum()) ⏎ out(f"transitions with an endpoint on another weekday (removed if those days are excluded): {lost_tr} of {n-1}") ⏎ out(f"∣Delta∣ does
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:5126**
  ```
  P1-006187	DS-C6	DS	חישוב	התאמה מלאה	Q4: הדרגה של [s₁..s₇, C, 1] מעל ℚ היא 8 מתוך 9, כלומר יחס אפיני בלתי תלוי אחד; היחס היחיד הוא Σs = 31 (ללא C), ולכן אין חוק אפיני a·s + b·C = const עם b ≠ 0; הסכום 36 אינו תלוי בערך C.	אובייקט אחר: הקידוד 31·Δ_6 × [7] של (s, C); K=7; abc כלול: כן; אוכלוסייה: SYS (2,505 רשומות, S1–S11 מסונן)	קיים ומוכח/מאומת		-> the sum 36 does not depend on t
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10430**
  ```
  P2-007642	PG-M5	PG	מדד	התאמה מלאה	מנקודות השריג Δ: לא מוחרגות – ה-s של כל השורות בימים האחרים נמצא ב-Δ; Δ אינו תלוי בזמן, ∣Δ∣ = C(37,6) עם הימים האחרים או בלעדיהם. (מ-D = Δ × [7] × W: כן, מוחרגות לפי ההגדרה.)	אובייקט אחר: Δ של x בלבד (31·Δ_6); K=לא מצוין; abc כלול: לא; אוכלוסייה: S11	קיים ומוכח/מאומת		out(f"∣Delta∣ does not depend on w: ∣Delta∣ = C(37,6) = {comb(37,6):,} with o
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10435**
  ```
  P2-007816	PG-M5	PG	מדד	התאמה מלאה	מנקודות השריג Δ: לא מוחרגות – ה-s של כל 232 השורות בימים האחרים נמצא ב-Δ (232/232); Δ אינו תלוי בזמן; ∣Δ∣ = C(37,6) = 2,324,784 עם הימים האחרים או בלעדיהם. (מ-D = Δ × [7] × W: מוחרגות לפי ההגדרה; 232 נקודות ו-460 מתוך 1748 מעברים יוצאים מהמרחב.)	אובייקט אחר: Δ של x בלבד (31·Δ_6); K=לא מצוין; abc כלול: לא; אוכלוסייה: S11	קיים ומוכח/מאומת		∣Delta
  ```
- **[Mor] `corpus/recovered/Mor/_history/bb444a0359c8_V8_sum36_question_output.txt`:9**
  ```
  -> the sum 36 does not depend on the value of C
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/CHECKLIST.md`:1885**
  ```
  - [x] (בדיקה) discrete_combinatorial_system/verification/segments_checks_log.txt:4 [PASS] RECOMP | colex rank does not depend on N_A (same formula in every segment; only the bound rank < C(N_A,6) changes)
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:21134**
  ```
  RX44	report_explanatory_items.tsv (read manually, checked on raw)	GENERATOR_REPORT.md:29; TOMI1 P015	(none on line)	S1–S11	colex rank does not depend on N: the same sextuple gets the same rank in every regime	definition of colex rank (Σ C(x_k−1,k)) → ANALYTIC (definition)
  ```
- **[Mor] `corpus/recovered/Mor/_history/cf77041e54ec_spec_numbers.py`:76**
  ```
  # [N15] chart invariance: the space of polynomial functions of degree <= d on Delta does not depend on which gap is dropped.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/state.json`:11292**
  ```
  "text": "discrete_combinatorial_system/verification/segments_checks_log.txt:4 [PASS] RECOMP | colex rank does not depend on N_A (same formula in every segment; only the bound rank < C(N_A,6) changes)",
  ```
- **[Mor] `branch_docs/Mor/dazzling-edison-5c0ijv/simplx/outputs/q07_otherdays.txt`:6**
  ```
  |Delta| does not depend on w: |Delta| = C(37,6) = 2,324,784 with or without the other days
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/analysis_scripts/recheck_table.py`:2**
  ```
  Does not read constraints.json. Prints each claimed value next to the recomputed value."""
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7642**
  ```
  P2-007641	CO-K3	CO	בדיקה	symbol	התאמה מלאה	lost_tr = int((oth[:-1] | oth[1:]).sum()) ⏎ out(f"transitions with an endpoint on another weekday (removed if those days are excluded): {lost_tr} of {n-1}") ⏎ out(f"|Delta| does not depend on w: |Delta| = C(37,6) = {comb(37,6):,} with or without the other days") ⏎ out("") ⏎ out(f">> מנקודות השריג Δ: לא מוחרגות. ה־s של כל {int(oth.sum()
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7643**
  ```
  P2-007642	PG-M5	PG	מדד	term	התאמה מלאה	out(f"|Delta| does not depend on w: |Delta| = C(37,6) = {comb(37,6):,} with or without the other days") ⏎ out("") ⏎ out(f">> מנקודות השריג Δ: לא מוחרגות. ה־s של כל {int(oth.sum())} השורות בימים האחרים נמצא ב־Δ ({in_delta}/{int(oth.sum())}). " ⏎     "Δ אינו תלוי בזמן.") ⏎ out(f">> מ־D = Δ × [7] × W: כן, מוחרגות לפי ההגדרה, כי יום שאינו שליש
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7815**
  ```
  P2-007814	PG-M5	PG	מדד	term	התאמה מלאה	rows on Sun/Mon/Wed/Thu/Fri: 232; their s in Delta: 232/232; their C in [7]: 232 ⏎ by weekday: {'Sun': 37, 'Mon': 9, 'Wed': 21, 'Thu': 164, 'Fri': 1} ⏎ distinct lattice points s on Tue/Sat rows: 1517; on other rows: 232; shared: 0 ⏎ transitions with an endpoint on another weekday (removed if those days are excluded): 460 of 1748 ⏎ |Delta| 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7816**
  ```
  P2-007815	CO-K3	CO	בדיקה	symbol	התאמה מלאה	distinct lattice points s on Tue/Sat rows: 1517; on other rows: 232; shared: 0 ⏎ transitions with an endpoint on another weekday (removed if those days are excluded): 460 of 1748 ⏎ |Delta| does not depend on w: |Delta| = C(37,6) = 2,324,784 with or without the other days ⏎  ⏎ >> מנקודות השריג Δ: לא מוחרגות. ה־s של כל 232 השורות בימים ה
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:7817**
  ```
  P2-007816	PG-M5	PG	מדד	term	התאמה מלאה	|Delta| does not depend on w: |Delta| = C(37,6) = 2,324,784 with or without the other days ⏎  ⏎ >> מנקודות השריג Δ: לא מוחרגות. ה־s של כל 232 השורות בימים האחרים נמצא ב־Δ (232/232). Δ אינו תלוי בזמן. ⏎ >> מ־D = Δ × [7] × W: כן, מוחרגות לפי ההגדרה, כי יום שאינו שלישי או שבת אינו ערך של W. המחיר: 232 נקודות נצפות ו־460 מתוך 1748 מעברים יוצאי
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:10179**
  ```
  P2-010178	DS-C6	DS	חישוב	term	התאמה מלאה	    -> the sum 36 does not depend on the value of C ⏎  ⏎ Q4  exact conservation law between s and C?  rank of [s1..s7, C, 1] over Q = 8 of 9 columns -> number of independent affine relations = 1 ⏎     the single relation is sum(s) = 31 (it does not contain C), so no affine law a.s + b.C = const with b != 0 holds ⏎ 	s11_alphabet/V8_sum36_
  ```
- **[Mor99] `angel33/s11_feasible/computations/f1_f2_f3_f4.py`:100**
  ```
  P('|F(m_n)| does not depend on nT(m_n): all hard constraints except the j-rule are static (same F0 at every step).')
  ```
- **[Mor] `branch_docs/Mor/dazzling-edison-5c0ijv/simplx/decisions/outputs/d04_Q.txt`:16**
  ```
  at degree 2 does not depend on the reduction mod 37.
  ```
- **[Mor] `corpus/recovered/Mor/_history/a2a57782425d_V8_sum36_question.py`:23**
  ```
  print("    -> the sum 36 does not depend on the value of C")
  ```
- **[Mor] `spec/FORMAL_SPEC.md`:98**
  ```
  - בסיס ‏(B, σ): ‏σ: B → B חד-ערכית, נתונה מבחוץ (לוח השנה). היא **אינה קוראת את הסיב**.
  ```

### `skew product` — 30 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor99/copies/0086-Links-to-computations-transition-graphs-SNF-cones-Jo.patch`:113**
  ```
  +| ‏SFT על אלפבית המשטרים (מסדר 1 ו-2), אנטרופיה | Mor, `claude/festive-brown-05zgwx` | [A7_skew_product.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product.py) | [A7_skew_product_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product_output.txt) | — |
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0086-Links-to-computations-transition-graphs-SNF-cones-Jo.patch`:121**
  ```
  +| ‏SFT מסדר 1 ו-2 על אלפבית המשטרים: det(I − zA) | Mor, `claude/festive-brown-05zgwx` | [A7_skew_product.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product.py) | [A7_skew_product_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product_output.txt) | — |
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:393**
  ```
  | A7: מכפלה מעוותת; SFT מסדר 1 ו-2 על אלפבית המשטרים, det(I − ζA), אנטרופיה | Mor, `claude/festive-brown-05zgwx` | [s11_alphabet/A7_skew_product.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product.py) | [A7_skew_product_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabe
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:746**
  ```
  +COc-587	co03_catalog_rows.tsv (secondary catalog of quotes; status = cataloger tag; not checked row by row)	C__03_CO.md:679 (CO-C3) ← s11_alphabet/s11_alphabet_package.zip!s11_alphabet/A7_skew_product_output.txt:48 @claude/festive-brown-05zgwx	קיים ומוכח/מאומת [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	SFT מסדר 1 על אלפבית המשטרים: det(I − zA) = 1 − 3z, ‏ζ(z) = 1/det(
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:2313**
  ```
  +COc-587	C__03_CO.md:679 (CO-C3)	קיים ומוכח/מאומת [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	SFT מסדר 1 על אלפבית המשטרים: det(I − zA) = 1 − 3z, ‏ζ(z) = 1/det(I − zA); אנטרופיה טופולוגית log₂ λ_max = 1.584963 (λ_max = 3); SFT מסדר 2 (המצבים = המילים המותרות באורך 2): אנטרופיה 1.237141; מילים אסורות באורך 3: 6 מתוך 27.	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/
  ```
- **[Mor99] `Titi/exports/RUNS_CODE_AND_OUTPUTS.zip ! investigation8_v5_audit/agent_code/15_decision.py`:26**
  ```
  if coupled.get("FEEDBACK"): caseBC = "C (next time coordinate depends on the state: not a skew product)"
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:5717**
  ```
  <td>✔ תואם להגדרה בקונפיגורציה (“not a skew product”)</td>
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0004-recovery_gmr-extracted-transition-Theta-selection-ge.patch`:33**
  ```
  +| **SKEW** | Mor | `b87f0e6` (ענף המקור: `festive-brown-05zgwx`) | `branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py` | `7943083b` |
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12538**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/charming-lamport-c9gm0d	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12539**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/modest-cray-17n6ig	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12540**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/s1-s11-full-recovery-verification-kfc7lq	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12541**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/upbeat-archimedes-lhx59l	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12542**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/titi	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12543**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/titi2	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12544**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/titi3	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:18733**
  ```
  7943083bee256416fbd415a3ff140d55c25b4954	12329	no	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py	4	Mor	origin/claude/charming-lamport-c9gm0d	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:27187**
  ```
  ae21e1bd252dc437a58c4c6659c632eb984c3488	4301	no	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt	4	Mor	origin/claude/charming-lamport-c9gm0d	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:37853**
  ```
  f6a02c1807a968252dda39407f3dc90ba3cdcd88	12285	no	corpus/recovered/Mor/origin__claude__festive-brown-05zgwx/s11_alphabet/A7_skew_product.py	1	Mor	origin/claude/festive-brown-05zgwx	s11_alphabet/A7_skew_product.py
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:100**
  ```
  b0b48bed28d344d56d3607a440f9ff67b501b560712d594c5ec8831d457d64c8	s11_alphabet/A7_skew_product.py	נקרא-עומק ללא טענה במסננים — קוד; הטענות נלקחו מקובץ הפלט המתאים	0
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:101**
  ```
  34bf9325fa9c05d5d6af8661e0465bf6a9849760ca90cc31f7073d5c77ff0064	s11_alphabet/A7_skew_product_output.txt	נקרא-עומק ותרם טענות	4
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:165**
  ```
  550f6dc4f121619f9b24e9c1e231396faa64db5a4d91f1f5d43956fd16c61b6b	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/A7_skew_product.py	נקרא-עומק ללא טענה במסננים — עותק זהה בתוכן ל-s11_alphabet/A7_skew_product.py (הבדל בשורות אזהרה/ייבוא בלבד)	0
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:166**
  ```
  6e55069f5a8b1c086e74b58e7f09d3b5464296e036bfac21ba71bbbde523a9f5	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/A7_skew_product_output.txt	נקרא-עומק ללא טענה במסננים — עותק זהה בתוכן ל-s11_alphabet/A7_skew_product_output.txt (הבדל בשורות אזהרה/ייבוא בלבד)	0
  ```
- **[Mor99] `angel/Tomi1/computations/c6_main.py`:111**
  ```
  P("3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)")
  ```
- **[Mor99] `Titi/exports/RUNS_CODE_AND_OUTPUTS.zip ! investigation8_v5_audit/agent_code/config_v5.json`:20**
  ```
  "FEEDBACK": "the next time coordinate depends on the state: not a skew product -> extended phase space with two-way coupling (case C)"}}
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00274.output.txt`:69**
  ```
  48bd4bc 2026-11-14 Protocol v2: five clocks integrated, skew products, Mealy machines, nested classes, invariance, confirmation; audit again
  ```
- **[Mor] `kim3/tests/test_tools.py`:10**
  ```
  from kim3.skew import Base, FiberRule, SkewProduct, path_is_functional
  ```
- **[Mor] `kim3/tests/test_tools.py`:92**
  ```
  # ---------------- skew product
  ```
- **[Mor] `kim3/tests/test_tools.py`:93**
  ```
  def test_skew_product_laws():
  ```
- **[Mor] `kim3/tests/test_tools.py`:96**
  ```
  P = SkewProduct(base, rule)
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__statistical-order-file-y5yu17__COMMITS.txt`:36**
  ```
  48bd4bc | 2026-11-14 06:35:14 +0000 | Protocol v2: five clocks integrated, skew products, Mealy machines, nested classes, invariance, confirmation; audit against the literature (added/removed tests)
  ```


---

## סעיף 12 — Asymmetric Dependence + Control

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `supervisory` | 228 | 21369 |  |
| `skew product tok` | 586 | 51572 |  |

### `skew product tok` — 30 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor99/copies/0086-Links-to-computations-transition-graphs-SNF-cones-Jo.patch`:113**
  ```
  +| ‏SFT על אלפבית המשטרים (מסדר 1 ו-2), אנטרופיה | Mor, `claude/festive-brown-05zgwx` | [A7_skew_product.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product.py) | [A7_skew_product_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product_output.txt) | — |
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0086-Links-to-computations-transition-graphs-SNF-cones-Jo.patch`:121**
  ```
  +| ‏SFT מסדר 1 ו-2 על אלפבית המשטרים: det(I − zA) | Mor, `claude/festive-brown-05zgwx` | [A7_skew_product.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product.py) | [A7_skew_product_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product_output.txt) | — |
  ```
- **[Mor99] `titi2/angel33/computations_catalog/COMPUTATIONS_FULL_CATALOG.md`:393**
  ```
  | A7: מכפלה מעוותת; SFT מסדר 1 ו-2 על אלפבית המשטרים, det(I − ζA), אנטרופיה | Mor, `claude/festive-brown-05zgwx` | [s11_alphabet/A7_skew_product.py](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabet/A7_skew_product.py) | [A7_skew_product_output.txt](https://github.com/beautiti/Mor/blob/263a2507fe5f1c21c0162d4c18e0a3aa1a5903ac/s11_alphabe
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:746**
  ```
  +COc-587	co03_catalog_rows.tsv (secondary catalog of quotes; status = cataloger tag; not checked row by row)	C__03_CO.md:679 (CO-C3) ← s11_alphabet/s11_alphabet_package.zip!s11_alphabet/A7_skew_product_output.txt:48 @claude/festive-brown-05zgwx	קיים ומוכח/מאומת [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	SFT מסדר 1 על אלפבית המשטרים: det(I − zA) = 1 − 3z, ‏ζ(z) = 1/det(
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:2313**
  ```
  +COc-587	C__03_CO.md:679 (CO-C3)	קיים ומוכח/מאומת [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	SFT מסדר 1 על אלפבית המשטרים: det(I − zA) = 1 − 3z, ‏ζ(z) = 1/det(I − zA); אנטרופיה טופולוגית log₂ λ_max = 1.584963 (λ_max = 3); SFT מסדר 2 (המצבים = המילים המותרות באורך 2): אנטרופיה 1.237141; מילים אסורות באורך 3: 6 מתוך 27.	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/
  ```
- **[Mor99] `Titi/exports/RUNS_CODE_AND_OUTPUTS.zip ! investigation8_v5_audit/agent_code/15_decision.py`:26**
  ```
  if coupled.get("FEEDBACK"): caseBC = "C (next time coordinate depends on the state: not a skew product)"
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:5717**
  ```
  <td>✔ תואם להגדרה בקונפיגורציה (“not a skew product”)</td>
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0004-recovery_gmr-extracted-transition-Theta-selection-ge.patch`:33**
  ```
  +| **SKEW** | Mor | `b87f0e6` (ענף המקור: `festive-brown-05zgwx`) | `branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py` | `7943083b` |
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12538**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/charming-lamport-c9gm0d	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12539**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/modest-cray-17n6ig	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12540**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/s1-s11-full-recovery-verification-kfc7lq	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12541**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/claude/upbeat-archimedes-lhx59l	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12542**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/titi	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12543**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/titi2	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:12544**
  ```
  4fb7ef97b62ca1d897a972b7fadf0667899a58b3	4521	yes	-	7	Mor	origin/titi3	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:18733**
  ```
  7943083bee256416fbd415a3ff140d55c25b4954	12329	no	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py	4	Mor	origin/claude/charming-lamport-c9gm0d	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:27187**
  ```
  ae21e1bd252dc437a58c4c6659c632eb984c3488	4301	no	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt	4	Mor	origin/claude/charming-lamport-c9gm0d	branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt
  ```
- **[Mor] `corpus/index/MANIFEST.tsv`:37853**
  ```
  f6a02c1807a968252dda39407f3dc90ba3cdcd88	12285	no	corpus/recovered/Mor/origin__claude__festive-brown-05zgwx/s11_alphabet/A7_skew_product.py	1	Mor	origin/claude/festive-brown-05zgwx	s11_alphabet/A7_skew_product.py
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:100**
  ```
  b0b48bed28d344d56d3607a440f9ff67b501b560712d594c5ec8831d457d64c8	s11_alphabet/A7_skew_product.py	נקרא-עומק ללא טענה במסננים — קוד; הטענות נלקחו מקובץ הפלט המתאים	0
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:101**
  ```
  34bf9325fa9c05d5d6af8661e0465bf6a9849760ca90cc31f7073d5c77ff0064	s11_alphabet/A7_skew_product_output.txt	נקרא-עומק ותרם טענות	4
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:165**
  ```
  550f6dc4f121619f9b24e9c1e231396faa64db5a4d91f1f5d43956fd16c61b6b	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/A7_skew_product.py	נקרא-עומק ללא טענה במסננים — עותק זהה בתוכן ל-s11_alphabet/A7_skew_product.py (הבדל בשורות אזהרה/ייבוא בלבד)	0
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A5_files.tsv`:166**
  ```
  6e55069f5a8b1c086e74b58e7f09d3b5464296e036bfac21ba71bbbde523a9f5	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/A7_skew_product_output.txt	נקרא-עומק ללא טענה במסננים — עותק זהה בתוכן ל-s11_alphabet/A7_skew_product_output.txt (הבדל בשורות אזהרה/ייבוא בלבד)	0
  ```
- **[Mor99] `angel/Tomi1/computations/c6_main.py`:111**
  ```
  P("3b.1 skew product T_b per base state b (one permutation of [37] / affine map on m per b)")
  ```
- **[Mor99] `Titi/exports/RUNS_CODE_AND_OUTPUTS.zip ! investigation8_v5_audit/agent_code/config_v5.json`:20**
  ```
  "FEEDBACK": "the next time coordinate depends on the state: not a skew product -> extended phase space with two-way coupling (case C)"}}
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/MOR_complete_export_all_scripts_and_outputs/complete_export/A_conversation_message_by_message/shell_commands/00274.output.txt`:69**
  ```
  48bd4bc 2026-11-14 Protocol v2: five clocks integrated, skew products, Mealy machines, nested classes, invariance, confirmation; audit again
  ```
- **[Mor] `kim3/tests/test_tools.py`:10**
  ```
  from kim3.skew import Base, FiberRule, SkewProduct, path_is_functional
  ```
- **[Mor] `kim3/tests/test_tools.py`:92**
  ```
  # ---------------- skew product
  ```
- **[Mor] `kim3/tests/test_tools.py`:93**
  ```
  def test_skew_product_laws():
  ```
- **[Mor] `kim3/tests/test_tools.py`:96**
  ```
  P = SkewProduct(base, rule)
  ```
- **[Mor99] `Titi/angel/inventory/Mor__claude__statistical-order-file-y5yu17__COMMITS.txt`:36**
  ```
  48bd4bc | 2026-11-14 06:35:14 +0000 | Protocol v2: five clocks integrated, skew products, Mealy machines, nested classes, invariance, confirmation; audit against the literature (added/removed tests)
  ```

### `supervisory` — אין שורות שעברו סינון רעש


---

## סעיף 13 — Base Dependence

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `r = regime of b` | 28 | 88 |  |
| `depends on base` | 0 | 0 | אפס |
| `varphi_1/2/3` | 217 | 581 |  |

### `r = regime of b` — 38 שורות ייחודיות

- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:42**
  ```
  | ‏`skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}` | [פ] A7 שורה 13 |
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:85**
  ```
  - **ה"עיוות":** מפת הסיב תלויה בנקודת הבסיס, ‏`F_r, r = regime of b_{t+1}` (A7 שורה 13). המשטר נקבע כ-1-block מתאי הבסיס: ‏`R1 = {(0,3),(4,4)} ; R2 = {(phi,2)} ; R3 = all other occupied cells`. מקור: [פ] ‏`identity_log.txt` שורות 97–99.
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:42**
  ```
  print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product_output.txt`:11**
  ```
  skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT3_KIKI_COMPARISON.md`:36**
  ```
  | | | "skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}" | [פ] ‏`Kiki2/laws_review/main/src/evidence_outputs/A7_skew_product_output.txt` (4fb7ef97) שורה 13 | |
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8666**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	41703	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies):13` — skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8703**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	44251	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies):13` — skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:42122**
  ```
  skew_product	Mor	4fb7ef97b62c	Kiki2/laws_review/main/src/evidence_outputs/A7_skew_product_output.txt	13	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:42771**
  ```
  skew_product	Mor	7943083bee25	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:42993**
  ```
  skew_product	Mor	ae21e1bd252d	corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:45549**
  ```
  skew_product	Mor	f6a02c1807a9	corpus/recovered/Mor/origin__claude__festive-brown-05zgwx/s11_alphabet/A7_skew_product.py	41	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:56542**
  ```
  skew_product	Mor!x	6b17ad37655c	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:56549**
  ```
  skew_product	Mor!x	ec93f1cff9fb	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:56557**
  ```
  skew_product	Mor!x	ec93f1cff9fb	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:56571**
  ```
  skew_product	Mor!x	a64ce4a068d0	outputs_A7_skew_product_output.txt	13	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:58397**
  ```
  skew_product	Mor!x	41e404d843da	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:65214**
  ```
  skew_product	Mor!x	edec7572d5f2	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:65330**
  ```
  skew_product	Mor!x	edec7572d5f2	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:66707**
  ```
  skew_product	Mor!x	2c71cafd21ba	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:66750**
  ```
  skew_product	Mor!x	92b84da9f2d2	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:74538**
  ```
  skew_product	Mor!x	41e404d843da	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:83332**
  ```
  skew_product	Mor!x	154d29d73d1a	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:84410**
  ```
  skew_product	Mor!x	2c71cafd21ba	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:89663**
  ```
  skew_product	Mor!x	692c71f15c45	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:100764**
  ```
  skew_product	Mor!x	6b17ad37655c	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:101019**
  ```
  skew_product	Mor!x	692c71f15c45	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:109318**
  ```
  skew_product	Mor!x	75d18e73a001	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:110045**
  ```
  skew_product	Mor!x	92b84da9f2d2	s11_alphabet_A7_skew_product_output.txt	11	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:110075**
  ```
  skew_product	Mor!x	154d29d73d1a	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:110389**
  ```
  skew_product	Mor!x	75d18e73a001	s11_alphabet_A7_skew_product.py	42	print("skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}")
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md`:41703**
  ```
  - `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies):13` — skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/tree/out/content/59bc2243fb04.txt`:38069**
  ```
  b	Latin letter with sub/superscript (and bare in math context)	claude	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies)	13	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `Kiki2/tree/out/content/59bc2243fb04.txt`:41008**
  ```
  r	Latin letter with sub/superscript (and bare in math context)	claude	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies)	13	skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT2_MACHINE_CONDITIONS.md`:107**
  ```
  > `skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}`
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT2_MACHINE_CONDITIONS.md`:117**
  ```
  | T5 | **הסיב קורא את נקודת הבסיס החדשה** (r = regime of b_{t+1}) | R2 ש' 13 | [ג] |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT2_MACHINE_CONDITIONS.md`:172**
  ```
  - ‏`fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}` [ג] R2 ש' 13.
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT_SKEW_MEALY.md`:83**
  ```
  **המבנה עצמו מופיע במילים האלה:** ‏[M17:L13] "base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}".
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/AGENT_SKEW_MEALY.md`:128**
  ```
  | 17 | השהיות תגובה | הבסיס זז לפני הסיב, והסיב קורא את b_{t+1} (r = regime of b_{t+1}), כלומר פלט באותו צעד בלי השהיה. זיכרון סופי k* | [K3:L257], [M17:L13], [M4:L12–22] |
  ```

### `varphi_1/2/3` — 7 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/duplicate_tokens/duplicate_tokens_report.zip ! R3_variant_spellings.tsv`:237**
  ```
  φ	φ_{2}	2	φ₂×3 | φ_2×1	4
  ```
- **[Mor] `Kiki2/agent/laws_review/src/06_LAWS.md`:132**
  ```
  | $\varphi$ | היום בשבוע. בקידוד הקנוני: $\varphi_n = t_n \bmod 7 \in \{0,\dots,6\}$ כאשר ראשון = 0 ושבת = 6 (שקול ל-$(\varphi_{2.1} + 1) \bmod 7$ ביחס להגדרה 2.1 שבה שני = 0). |
  ```
- **[Mor] `Kiki2/agent/laws_review/src/06_LAWS.md`:266**
  ```
  - **המרה:** ‏φ_canon = φ_{2.1} + 1 (mod 7).
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:9726**
  ```
  P1-006528	PG-K3	PG	בדיקה	התאמה מלאה	לזוג מעטפות conv(E_φ1), conv(E_φ2): חיתוך בממד מלא והכלה על כל הנתונים ועל הבלוקים; אם עקבי ו"פנימים זרים" — ממצא "מעטפות זרות"; אם עקבי ו"מוכל" — ממצא הכלה.	S11	קיים ומוכח/מאומת	archive_superseded	log("[4.9] hulls %s, %s: whole data - full-dimensional intersection %s, containment %s/%s ; blocks intersection %s -> %s ; blocks containment %s -
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:129**
  ```
  φ	7	phi.mon0	φ לפי הגדרה 2.1, שני = 0	- `φ_n = (t_n − 1) mod 7`, כאשר שני = 0, שלישי = 1, …, ראשון = 6.	mor99:commit cd6db52faf:angel33/formal_map/SYSTEM_MAP_FORMAL.md	45	2026-12-02..2026-12-02	session_01UxBFa478fRuzJqRR81QHyt	claude	58	2026-12-01	2026-12-06	3	curated	mine (auditor): line contains the string and matches /שני ?= ?0|φ_2\.1/; first matching rule wins	yes:   - סדרו
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:132**
  ```
  φ	7	phi.mon0	φ לפי הגדרה 2.1, שני = 0	- **המרה:** φ_canon = φ_2.1 + 1 (mod 7).	Mor:commit 183396ce0c:robot/06_LAWS_DEFINITIONS_S.md	266	2026-12-03..2026-12-03	session_01BnjUbLj1j7AaBSRTxw5DYf	claude	58	2026-12-01	2026-12-06	3	curated	mine (auditor): line contains the string and matches /שני ?= ?0|φ_2\.1/; first matching rule wins	yes:   - סדרות שמתנגשות קיבלו את מספר הסעיף: ‏`E
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:133**
  ```
  φ	7	phi.mon0	φ לפי הגדרה 2.1, שני = 0	| הגדרה 2.1 (שני = 0) | week(t) = t − ((φ + 2) mod 7) | [נקבע] |	Mor:commit 183396ce0c:robot/06_LAWS_DEFINITIONS_S.md	313	2026-12-03..2026-12-03	session_01BnjUbLj1j7AaBSRTxw5DYf	claude	58	2026-12-01	2026-12-06	3	curated	mine (auditor): line contains the string and matches /שני ?= ?0|φ_2\.1/; first matching rule wins	yes:   - סדרות שמתנגשות 
  ```


---

## סעיף 14 — COCYCLE PROPERTY

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `cocycle literal` | 0 | 0 | **רק Claude — אפס במאגר** |
| `phi(t+s,b)` | 0 | 0 | **רק Claude — אפס במאגר** |
| `arcs compose` | 68 | 326 |  |
| `(phi,a) then` | 68 | 176 |  |
| `F_7 = F_4 o F_3` | 73 | 255 |  |
| `associativity` | 13 | 20 |  |
| `semigroup/monoid` | 47 | 50 |  |
| `groupoid` | 66 | 109 |  |
| `homomorphism` | 132 | 2641 |  |
| `phi(0,b)=id` | 0 | 0 | אפס |

### `(phi,a) then` — 32 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts.py`:97**
  ```
  verdict("H11b", "the fibre follows regime rules determined by the base: in some base cell (phi,h) of the arriving element the affine law s+ = A s + b(C) mod 31 holds",
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/12_joint_geometry.txt`:92**
  ```
  occupied (phi,h) of 70: 24 ; max points in one cell 965
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/12_joint_geometry.txt`:216**
  ```
  occupied (phi,h) of 70: 22 ; max points in one cell 712
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts_output.txt`:28**
  ```
  H11b  FALSE | the fibre follows regime rules determined by the base: in some base cell (phi,h) of the arriving element the affine law s+ = A s + b(C) mod 31 holds
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch`:40**
  ```
  +E18-B1	epistemic18_items.tsv (read; checked on raw)	C__18_SUMMARY_EPISTEMIC.md part B §1	[תעודה]/[פותר]/[חושב בסשן]	S11 (1,749)	refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1, also per day/cls/nominal-vs-shifted); QCG M > 2 (G₂ = 2, not solvable mod 12 
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch`:179**
  ```
  +E18-B1	C__18_SUMMARY_EPISTEMIC.md part B §1	[תעודה]/[פותר]/[חושב בסשן]	S11 (1,749)	refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1, also per day/cls/nominal-vs-shifted); QCG M > 2 (G₂ = 2, not solvable mod 12 prime powers); LCG on colex and lex rank; GF(
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/deterministic_system_map/00_MAP.md`:108**
  ```
  > `arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7: objects = phases, arrows = lengths, composition = addition, the end map Delta -> Delta mod 7 is a homomorphism.`
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/deterministic_system_map/00_MAP.md`:109**
  ```
  > `composition (phi, a) then (phi + a, b) = (phi, a + b) checked on all 1747 consecutive pairs of arcs: True`
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round2/agents_out/A3_claims.tsv`:93**
  ```
  A3v2-0092	DS-C1	מערכות דינמיות בדידות	חישוב	קשתות h	חוק הגליל φ_t = φ_{t−1} + Δ_t (mod 7) על 1,748 קשתות; הרכבה (φ,a)∘(φ+a,b) = (φ,a+b) – גרופואיד הפעולה של (ℤ,+) על ℤ/7; 571 קשתות (שלישי,4), 712 (שבת,3)	h	simplx/structure_Ch/STRUCTURE_C_h.md:46-49	simplx	Mor	2026-11-19	קיים ומוכח/מאומת	אובייקט אחר: רכיב h/לוח שנה בלבד (פערי ימים ופאזה), אוכלוסייה S11
  ```
- **[Mor] `branch_docs/Mor/simplx/simplx/structure_Ch/outputs/h_structure.txt`:6**
  ```
  A1. composition (phi, a) then (phi + a, b) = (phi, a + b) checked on all 1747 consecutive pairs of arcs: True
  ```
- **[Mor] `Kiki2/tree/out/content/c3fa7cb4c2b0.txt`:21672**
  ```
  E18-B1	epistemic18_items.tsv (read; checked on raw)	C__18_SUMMARY_EPISTEMIC.md part B §1	[תעודה]/[פותר]/[חושב בסשן]	S11 (1,749)	refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1, also per day/cls/nominal-vs-shifted); QCG M > 2 (G₂ = 2, not solvable mod 12 p
  ```
- **[Mor] `branch_docs/Mor/simplx/simplx/structure_Ch/structure_Ch_package.zip ! h_structure.py`:13**
  ```
  A1 (algebra) arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7:
  ```
- **[Mor] `branch_docs/Mor/simplx/simplx/structure_Ch/structure_Ch_package.zip ! h_structure.py`:41**
  ```
  print('A1. composition (phi, a) then (phi + a, b) = (phi, a + b) checked on all', n - 2, 'consecutive pairs of arcs:', comp_ok)
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/code/12_joint_geometry.py`:155**
  ```
  for nm_, cols in [("(phi,h) of 70", (phi, h)), ("(C,phi) of 49", (C, phi)), ("(C,h) of 70", (C, h)), ("(C,phi,h) of 490", (C, phi, h))]:
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1740**
  ```
  mealy_transducer	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	21672	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:2010**
  ```
  mealy_transducer	Mor	fb920df1bb6b	archive/unmerged_commits/mor/titi2/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch	40	+E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certif
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:4309**
  ```
  mealy_transducer	Mor	a27be0b2bd27	Kiki2/tree/out/content/8df7f8163ed8.txt	21680	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:5774**
  ```
  mealy_transducer	Mor	fc0ca9933170	Kiki2/tree/out/content/a8d004ce97e2.txt	21672	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:19905**
  ```
  mealy_transducer	Mor	769853b55fca	Kiki2/tree/out/content/5616f832347f.txt	21680	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:20726**
  ```
  mealy_transducer	Mor	9e8c7de509ec	Kiki2/tree/out/content/01b826cd60f8.txt	21680	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:27280**
  ```
  cylinder	Mor	36a500a9ddf9	Kiki2/tree/out/content/007372d6b52a.txt	15776	9f4130be65a2f8b54dbefc27bae0a2781e57bc07 tsv 93 he_law A3v2-0092 DS-C1 מערכות דינמיות בדידות חישוב קשתות h חוק הגליל φ_t = φ_{t−1} + Δ_t (mod 7) על 1,748 קשתות; הרכבה (φ,a)∘(φ+a,b) = (φ,a+b) – גרופואיד הפעולה של (ℤ,+) על ℤ/7; 571 קשתות (שלישי,4), 712 (שבת,3) h simplx/structure_Ch/STRUCTURE_C_h.md:46
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:29475**
  ```
  mealy_transducer	Mor	2c66410411ac	Kiki2/tree/out/content/0a9429f430f9.txt	21680	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:33856**
  ```
  mealy_transducer	Mor	b64faf0b7492	Kiki2/tree/out/content/c49a26530eb7.txt	6	E18-B1 C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1, also per day/cls/nominal-vs-shifted); QCG M
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:35864**
  ```
  cylinder	Mor	1dfb0af871cb	corpus/recovered/Mor/_history/1dfb0af871cb_A3_claims.tsv	93	A3v2-0092 DS-C1 מערכות דינמיות בדידות חישוב קשתות h חוק הגליל φ_t = φ_{t−1} + Δ_t (mod 7) על 1,748 קשתות; הרכבה (φ,a)∘(φ+a,b) = (φ,a+b) – גרופואיד הפעולה של (ℤ,+) על ℤ/7; 571 קשתות (שלישי,4), 712 (שבת,3) h simplx/structure_Ch/STRUCTURE_C_h.md:46-49 simplx Mor 2026-11-19 קיים ומוכח/מאומת אובייק
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:36302**
  ```
  mealy_transducer	Mor	6c9d75ab7b4d	archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch	40	+E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 c
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:37573**
  ```
  cylinder	Mor	aebe5e8360d4	corpus/recovered/Mor/_history/aebe5e8360d4_A3_claims.tsv	93	A3v2-0092 DS-C1 מערכות דינמיות בדידות חישוב קשתות h חוק הגליל φ_t = φ_{t−1} + Δ_t (mod 7) על 1,748 קשתות; הרכבה (φ,a)∘(φ+a,b) = (φ,a+b) – גרופואיד הפעולה של (ℤ,+) על ℤ/7; 571 קשתות (שלישי,4), 712 (שבת,3) h simplx/structure_Ch/STRUCTURE_C_h.md:46-49 simplx Mor 2026-11-19 קיים ומוכח/מאומת אובייק
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:40600**
  ```
  mealy_transducer	Mor	160b90f366a7	Kiki2/tree/out/content/5cb5924d78ae.txt	21680	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:41861**
  ```
  mealy_transducer	Mor	01160f06b4ed	Kiki2/tree/out/content/21d50cd1aaff.txt	21680	E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certificate]; 14 ≤ k ≤ 17 [solver]; LCG on z any M > 1 (gcd = 1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:41968**
  ```
  cylinder	Mor	9f4130be65a2	branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/work_in_progress/round2/agents_out/A3_claims.tsv	93	A3v2-0092 DS-C1 מערכות דינמיות בדידות חישוב קשתות h חוק הגליל φ_t = φ_{t−1} + Δ_t (mod 7) על 1,748 קשתות; הרכבה (φ,a)∘(φ+a,b) = (φ,a+b) – גרופואיד הפעולה של (ℤ,+) על ℤ/7; 571 קשתות (שלישי,4), 712 (שבת,3) h simplx/structure_Ch/S
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:49260**
  ```
  mealy_transducer	Mor	09d32b7018c3	archive/unmerged_commits/mor/kill1/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch	40	+E18-B1 epistemic18_items.tsv (read; checked on raw) C__18_SUMMARY_EPISTEMIC.md part B §1 [תעודה]/[פותר]/[חושב בסשן] S11 (1,749) refuted maps on S11: Mealy k ≤ 13 (output C, input (φ,Δ) or calendar B, plus each of 7 calendar parameters) [certif
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:54928**
  ```
  cylinder	mor99	9f4130be65a2	claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round2/agents_out/A3_claims.tsv	93	A3v2-0092 DS-C1 מערכות דינמיות בדידות חישוב קשתות h חוק הגליל φ_t = φ_{t−1} + Δ_t (mod 7) על 1,748 קשתות; הר
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/curated_quotes.tsv`:59**
  ```
  label	A1	__unmatched		A1 (algebra) arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7:	Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/simplx/simplx/structure_Ch/structure_Ch_package/h_structure.py	13	2026-11-19..2026-12-03	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa3xcCQ2X5n4tcJkPPM	claude	Mor:claude/upbeat-arc
  ```

### `F_7 = F_4 o F_3` — 38 שורות ייחודיות

- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:5405**
  ```
  U05404	SPEC_AND_MAPPING	B_spec	86e1eb2db69a	48	T	3.4	0		S3	G04751	| 3.4 | הרכבה F7 = F4∘F3 | `t3.composition` | חוקים מ־3.3 | `S3.4` | בדיקה מדויקת | רק אם F3 ו־F4 קיימים | הרכבה שתולה |	7	Mor:claude/modest-cray-17n6ig:investigation7/SPEC_AND_MAPPING.md ; Mor:claude/upbeat-archimedes-lhx59l:investigation7/SPEC_AND_MAPPING.md ; Mor:titi3:MOR_complete_export_all_scripts_and_outpu
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/examiner_review/WORK_PROTOCOL_TIME.md`:93**
  ```
  | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת |
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation6/t_stage3.py`:6**
  ```
  3.4 composition F_7 = F_4 o F_3 (only meaningful if F_3 and F_4 exist)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:7793**
  ```
  token	F_3	only meaningful if F_3 and F_4 exist	paren	3.4 composition F_7 = F_4 o F_3 (only meaningful if F_3 and F_4 exist)	Mor:Titi:MOR_complete_export_all_scripts_and_outputs.zip :: complete_export/A_conversation_message_by_message/files_written/00131__home_user_Mor_investigation6_t_stage3.py	6	8
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:3892**
  ```
  P2-003234	DS-C1	DS	חישוב	התאמה מלאה	שלב 3.5: לא-אוטונומי (מכפלה מוטה) – π(next) בהינתן (π(prev), קואורדינטת שעון); חוקים אפיניים לפי סוג צעד.	S11; וגם אובייקט אחר: FULL (לא מוגדר בקובץ); K=לא מצוין; abc כלול: לא מצוין; אוכלוסייה: FULL	קיים ומוכח/מאומת		3.3 autonomous transition laws per h: affine over GF(p) (exact consistency) and AGL(1,37) actions (N = 37 only) ⏎ 3.4 compositi
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:3955**
  ```
  P2-003976	DS-C1	DS	חישוב	התאמה מלאה	שלב 3.5: לא-אוטונומי (מכפלה מוטה) – π(next) בהינתן (π(prev), קואורדינטת שעון); חוקים אפיניים לפי סוג צעד.	S11; וגם אובייקט אחר: FULL (לא מוגדר בקובץ); K=לא מצוין; abc כלול: לא מצוין; אוכלוסייה: FULL	קיים ומוכח/מאומת		3.3 autonomous transition laws per h: affine over GF(p) (exact consistency) and AGL(1,37) actions (N = 37 only) ⏎ 3.4 compositi
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/A_conversation_message_by_message/files_written/00211__home_user_Mor_investigation7_SPEC_AND_MAPPING.md`:48**
  ```
  | 3.4 | הרכבה F7 = F4∘F3 | `t3.composition` | חוקים מ־3.3 | `S3.4` | בדיקה מדויקת | רק אם F3 ו־F4 קיימים | הרכבה שתולה |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/CHECKLIST.md`:7617**
  ```
  - [x] (שיטה) examiner_review/WORK_PROTOCOL_TIME.md:93 | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round2/agents_out/A2_claims.tsv`:95**
  ```
  A2-0094	DS-C1	מערכות דינמיות בדידות	חישוב	𝒟=Δ×[7] / S11 — S11/FULL, זמן = מספר יום, חקירה 6	3.3 חוקי מעבר אוטונומיים לכל הפרש ימים h: אפיני מעל GF(p) (עקביות מדויקת) ופעולות AGL(1,37); 3.4 הרכבה F_7 = F_4∘F_3; 3.5 מכפלה מעוותת π(next) בהינתן (π(prev), קואורדינטת שעון) (קוד)	stage 3 docstring	MOR_complete_export_all_scripts_and_outputs.zip!complete_export/A_conversation_message_
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round2/agents_out/A2_claims.tsv`:169**
  ```
  A2-0168	DS-C1	מערכות דינמיות בדידות	חישוב	𝒟=Δ×[7] / S11 — S11, חקירה 6	3.4 הרכבה F_7=F_4∘F_3: לא ישימה — לא נמצא חוק עקבי ל-h=3 או h=4	S3_4_composition	MOR_complete_export_all_scripts_and_outputs.zip!complete_export/B_repository_files_final_state/investigation6/results/S11_stage3.json:610	claude/admiring-babbage-6frgmj;claude/blissful-gauss-a9wsla;claude/branch2-scientific-prot
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:6474**
  ```
  RG-U05404	registry_enriched.tsv [B_spec] (auto-extracted unit)	SPEC_AND_MAPPING:48 blob 86e1eb2db69a	(none on line)	S3	| 3.4 | הרכבה F7 = F4∘F3 | `t3.composition` | חוקים מ־3.3 | `S3.4` | בדיקה מדויקת | רק אם F3 ו־F4 קיימים | הרכבה שתולה |	-
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/state.json`:34040**
  ```
  "text": "examiner_review/WORK_PROTOCOL_TIME.md:93 | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת |",
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3185**
  ```
  P2-003184	DS-M3	DS	מדד	term	התאמה מלאה	| 3.3ג | פעולת סריג לכל h: join עם c, meet עם c | `t3.lattice_laws` | זוגות | `S3.3.lattice` | עקביות מדויקת | חוק רק אם קיים c שמתאים לכל הזוגות | join שתול | ⏎ | 3.4 | הרכבה F7 = F4∘F3 | `t3.composition` | חוקים מ־3.3 | `S3.4` | בדיקה מדויקת | רק אם F3 ו־F4 קיימים | הרכבה שתולה | ⏎ | 3.5 | מכפלה מעוותת עם משבצת, פער, d mod m; וחוקים לפי 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3235**
  ```
  P2-003234	DS-C1	DS	חישוב	term	התאמה מלאה	3.3 autonomous transition laws per h: affine over GF(p) (exact consistency) and AGL(1,37) actions (N = 37 only) ⏎ 3.4 composition F_7 = F_4 o F_3 (only meaningful if F_3 and F_4 exist) ⏎ 3.5 non-autonomous (skew product): pi(next) given (pi(prev), clock coordinate); affine laws per step type ⏎ 3.6 hidden state: memory k on the event cloc
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3837**
  ```
  P2-003836	DS-C1	DS	חישוב	term	התאמה מלאה	| 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎ | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎ | 3.5 **מעבר לא אוטונומי (מכפלה מעוותת, skew product)** | φ(next) = F(φ(prev), c), כאשר c הוא קואורדינטת שעון: משבצת, פע
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3838**
  ```
  P2-003837	DS-M3	DS	מדד	term	התאמה מלאה	| 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎ | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎ | 3.5 **מעבר לא אוטונומי (מכפלה מעוותת, skew product)** | φ(next) = F(φ(prev), c), כאשר c הוא קואורדינטת שעון: משבצת, פער,
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3905**
  ```
  P2-003904	DS-C1	DS	חישוב	term	התאמה מלאה	| 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎ | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎ | 3.5 **מעבר לא אוטונומי (מכפלה מעוותת, skew product)** | φ(next) = F(φ(prev), c), כאשר c הוא קואורדינטת שעון: משבצת, פע
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3906**
  ```
  P2-003905	DS-M3	DS	מדד	term	התאמה מלאה	| 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎ | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎ | 3.5 **מעבר לא אוטונומי (מכפלה מעוותת, skew product)** | φ(next) = F(φ(prev), c), כאשר c הוא קואורדינטת שעון: משבצת, פער,
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:3977**
  ```
  P2-003976	DS-C1	DS	חישוב	term	התאמה מלאה	3.3 autonomous transition laws per h: affine over GF(p) (exact consistency) and AGL(1,37) actions (N = 37 only) ⏎ 3.4 composition F_7 = F_4 o F_3 (only meaningful if F_3 and F_4 exist) ⏎ 3.5 non-autonomous (skew product): pi(next) given (pi(prev), clock coordinate); affine laws per step type ⏎ 3.6 hidden state: memory k on the event cloc
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:12917**
  ```
  P2-012916	DS-C1	DS	חישוב	term	התאמה מלאה	  - [x] (שיטה) examiner_review/WORK_PROTOCOL_TIME.md:92 | 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎   - [x] (שיטה) examiner_review/WORK_PROTOCOL_TIME.md:93 | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎   - [x] 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:12918**
  ```
  P2-012917	DS-M3	DS	מדד	term	התאמה מלאה	  - [x] (שיטה) examiner_review/WORK_PROTOCOL_TIME.md:92 | 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎   - [x] (שיטה) examiner_review/WORK_PROTOCOL_TIME.md:93 | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎   - [x] (ש
  ```
- **[Mor] `corpus/recovered/Mor/_history/cf8e6b408da7_WORK_PROTOCOL_TIME.md`:79**
  ```
  | 3.5 הרכבה | האם F_7 = F_4 ∘ F_3 (השבוע כהרכבה של שני המעברים) | בדיקה מדויקת על הזוגות הקיימים |
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_complete_export_all_scripts_and_outputs.zip ! complete_export/B_repository_files_final_state/investigation7/spec_frozen.json`:523**
  ```
  "what": "composition F7 = F4 o F3 on existing pairs",
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/MOR_handoff_all_scripts_and_outputs.zip ! investigation7/spec_v1.json`:53**
  ```
  {"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not applicable", "expected_count": "1", "unit_test": "planted F3, F4 -> composition holds", "brute_force": "-"},
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:58399**
  ```
  label	expected_count	dict	planted F3, F4 -> composition holds	{"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not applicable", "expected_count": "1", "unit_test": "plant
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:58414**
  ```
  label	expected_count	dict	planted F3, F4 -> composition holds	fc0ecb4fe922b3bacfbb6eb38e2a7be192fb05e7 json 53 en_law {"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:137496**
  ```
  label	unit_test	dict	planted F3, F4 -> composition holds	{"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not applicable", "expected_count": "1", "unit_test": "planted F3
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:137516**
  ```
  label	unit_test	dict	planted F3, F4 -> composition holds	fc0ecb4fe922b3bacfbb6eb38e2a7be192fb05e7 json 53 en_law {"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not appl
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:12430**
  ```
  label	expected_count	9	planted F3, F4 -> composition holds	dict	{"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not applicable", "expected_count": "1", "	Mor:Titi:invest
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:13570**
  ```
  label	unit_test	3	planted F3, F4 -> composition holds	dict	{"id": "3.4", "stage": 3, "what": "composition F7 = F4 o F3 on existing pairs", "datasets": ["S11"], "function": "t3.composition", "input": "laws of 3.3", "output": "S3.4", "reference": "exact check", "decision": "only if F3 and F4 exist; otherwise stated as not applicable", "expected_count": "1", "	Mor:Titi:investigati
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:4801**
  ```
  skew_product	Mor	ad7cc29376de	corpus/recovered/Mor/_history/ad7cc29376de_A2_claims.tsv	95	A2-0094 DS-C1 מערכות דינמיות בדידות חישוב 𝒟=Δ×[7] / S11 — S11/FULL, זמן = מספר יום, חקירה 6 3.3 חוקי מעבר אוטונומיים לכל הפרש ימים h: אפיני מעל GF(p) (עקביות מדויקת) ופעולות AGL(1,37); 3.4 הרכבה F_7 = F_4∘F_3; 3.5 מכפלה מעוותת π(next) בהינתן (π(prev), קואורדינטת שעון) (קוד) stage 3 docstri
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:18825**
  ```
  skew_product	Mor	1b028409ba24	branch_docs/Mor/github-documentation-system-pm8w4q/domain_documentation_K7/work_in_progress/round2/agents_out/A2_claims.tsv	95	A2-0094 DS-C1 מערכות דינמיות בדידות חישוב 𝒟=Δ×[7] / S11 — S11/FULL, זמן = מספר יום, חקירה 6 3.3 חוקי מעבר אוטונומיים לכל הפרש ימים h: אפיני מעל GF(p) (עקביות מדויקת) ופעולות AGL(1,37); 3.4 הרכבה F_7 = F_4∘F_3; 3.5 מכפלה מעו
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:26787**
  ```
  skew_product	Mor	36a500a9ddf9	Kiki2/tree/out/content/007372d6b52a.txt	3469	1b028409ba2433b30ef0b8e1b49b5a167a3b72e2 tsv 95 he_law A2-0094 DS-C1 מערכות דינמיות בדידות חישוב 𝒟=Δ×[7] / S11 — S11/FULL, זמן = מספר יום, חקירה 6 3.3 חוקי מעבר אוטונומיים לכל הפרש ימים h: אפיני מעל GF(p) (עקביות מדויקת) ופעולות AGL(1,37); 3.4 הרכבה F_7 = F_4∘F_3; 3.5 מכפלה מעוותת π(next) בהינתן (π(
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:31494**
  ```
  skew_product	Mor	f151f0fff61e	corpus/recovered/Mor/_history/f151f0fff61e_A2_claims.tsv	95	A2-0094 DS-C1 מערכות דינמיות בדידות חישוב 𝒟=Δ×[7] / S11 — S11/FULL, זמן = מספר יום, חקירה 6 3.3 חוקי מעבר אוטונומיים לכל הפרש ימים h: אפיני מעל GF(p) (עקביות מדויקת) ופעולות AGL(1,37); 3.4 הרכבה F_7 = F_4∘F_3; 3.5 מכפלה מעוותת π(next) בהינתן (π(prev), קואורדינטת שעון) (קוד) stage 3 docstri
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:44115**
  ```
  skew_product	Mor	d8eb6172532e	corpus/recovered/Mor/_history/d8eb6172532e_A2_claims.tsv	95	A2-0094 DS-C1 מערכות דינמיות בדידות חישוב 𝒟=Δ×[7] / S11 — S11/FULL, זמן = מספר יום, חקירה 6 3.3 חוקי מעבר אוטונומיים לכל הפרש ימים h: אפיני מעל GF(p) (עקביות מדויקת) ופעולות AGL(1,37); 3.4 הרכבה F_7 = F_4∘F_3; 3.5 מכפלה מעוותת π(next) בהינתן (π(prev), קואורדינטת שעון) (קוד) stage 3 docstri
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81260**
  ```
  skew_product	Mor!x	546845ccba35	gunz	3185	P2-003184 DS-M3 DS מדד term התאמה מלאה | 3.3ג | פעולת סריג לכל h: join עם c, meet עם c | `t3.lattice_laws` | זוגות | `S3.3.lattice` | עקביות מדויקת | חוק רק אם קיים c שמתאים לכל הזוגות | join שתול | ⏎ | 3.4 | הרכבה F7 = F4∘F3 | `t3.composition` | חוקים מ־3.3 | `S3.4` | בדיקה מדויקת | רק אם F3 ו־F4 ק
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81267**
  ```
  skew_product	Mor!x	546845ccba35	gunz	3235	P2-003234 DS-C1 DS חישוב term התאמה מלאה 3.3 autonomous transition laws per h: affine over GF(p) (exact consistency) and AGL(1,37) actions (N = 37 only) ⏎ 3.4 composition F_7 = F_4 o F_3 (only meaningful if F_3 and F_4 exist) ⏎ 3.5 non-autonomous (skew product): pi(next) given (pi(prev), clock coord
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81349**
  ```
  skew_product	Mor!x	546845ccba35	gunz	3837	P2-003836 DS-C1 DS חישוב term התאמה מלאה | 3.3 מעבר אוטונומי לפי h | φ(d+h) = F_h(φ(d)): אפיני מעל GF(p), פעולת חבורה, פעולת סריג | עקביות של מערכת משוואות. ספירת התאמות לכל איבר חבורה | ⏎ | 3.4 הרכבה | האם F_7 = F_4 ∘ F_3 על הזוגות הקיימים | בדיקה מדויקת | ⏎ | 3.5 **מעבר לא אוטונומי (מכפלה מעוותת,
  ```

### `arcs compose` — 24 שורות ייחודיות

- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:1231**
  ```
  1230,blind_audit T14,T14,composition check failures = 0,,S11/D,V-SPACE,✅,"עובדה על המרחב Δ/D, במנייה מלאה או משפט. תקף, אבל אינו ממצא על הנתונים"
  ```
- **[Mor99] `angel33/limit/maps3/code/a_maps.py`:38**
  ```
  # composition law of Aff(Z_K) = Z_K x| Z_K^*: (a,u)*(b,v) = (a+u b, u v); action (a,u).c = u c + a
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:668**
  ```
  P1-000667	DS-M4	DS	מדד	symbol	התאמה מלאה	      id        id        mu_x        mu_K   mu_x*mu_K ⏎     mu_x      mu_x          id   mu_x*mu_K        mu_K ⏎     mu_K      mu_K   mu_x*mu_K          id        mu_x ⏎ mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0	analysis_scripts/blind_audit/agent_workspace/outputs/T14.txt:28	claude/brave-br
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:669**
  ```
  P1-000668	DS-M4	DS	מדד	symbol	התאמה מלאה	    mu_x      mu_x          id   mu_x*mu_K        mu_K ⏎     mu_K      mu_K   mu_x*mu_K          id        mu_x ⏎ mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2}	analysis_scripts/blind_audit/agent_workspace/outputs/T14.txt:29	claude
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:670**
  ```
  P1-000669	DS-M4	DS	מדד	symbol	התאמה מלאה	mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2} ⏎ isomorphism type: Z2 x Z2 (Klein four-group) ⏎ dual-rank claim rank(mu_x(x)) == 2324783 - rank(x): holds for 4 of 2324784 ; fails for 2324780	analysis_scripts/blind_audit/agent_works
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2023**
  ```
  P1-002022	DS-M4	DS	מדד	symbol	התאמה מלאה	      id        id        mu_x        mu_K   mu_x*mu_K ⏎     mu_x      mu_x          id   mu_x*mu_K        mu_K ⏎     mu_K      mu_K   mu_x*mu_K          id        mu_x ⏎ mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0	analysis_scripts/blind_audit.tar.gz:2050	claude/brave-brown-zobtpd	Mor	2026-11-
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2024**
  ```
  P1-002023	DS-M4	DS	מדד	symbol	התאמה מלאה	    mu_x      mu_x          id   mu_x*mu_K        mu_K ⏎     mu_K      mu_K   mu_x*mu_K          id        mu_x ⏎ mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2}	analysis_scripts/blind_audit.tar.gz:2051	claude/brave-brown-zobtpd	Mor
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:2025**
  ```
  P1-002024	DS-M4	DS	מדד	symbol	התאמה מלאה	mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2} ⏎ isomorphism type: Z2 x Z2 (Klein four-group) ⏎ dual-rank claim rank(mu_x(x)) == 2324783 - rank(x): holds for 4 of 2324784 ; fails for 2324780	analysis_scripts/blind_audit.tar.gz:2053
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3272**
  ```
  P1-003271	DS-M4	DS	מדד	symbol	התאמה מלאה	| 1226 | T14 | id id mu_x mu_K mu_x*mu_K |  | S11/D | מרחב ✅ | ⏎ | 1227 | T14 | mu_x mu_x id mu_x*mu_K mu_K |  | S11/D | מרחב ✅ | ⏎ | 1228 | T14 | mu_K mu_K mu_x*mu_K id mu_x |  | S11/D | מרחב ✅ | ⏎ | 1229 | T14 | mu_x*mu_K mu_x*mu_K mu_K mu_x id |  | S11/D | מרחב ✅ | ⏎ | 1230 | T14 | composition check failures = 0 |  | S11/D | מרחב ✅ |	
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3273**
  ```
  P1-003272	DS-M4	DS	מדד	symbol	התאמה מלאה	| 1227 | T14 | mu_x mu_x id mu_x*mu_K mu_K |  | S11/D | מרחב ✅ | ⏎ | 1228 | T14 | mu_K mu_K mu_x*mu_K id mu_x |  | S11/D | מרחב ✅ | ⏎ | 1229 | T14 | mu_x*mu_K mu_x*mu_K mu_K mu_x id |  | S11/D | מרחב ✅ | ⏎ | 1230 | T14 | composition check failures = 0 |  | S11/D | מרחב ✅ | ⏎ | 1231 | T14 | element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3274**
  ```
  P1-003273	DS-M4	DS	מדד	symbol	התאמה מלאה	| 1229 | T14 | mu_x*mu_K mu_x*mu_K mu_K mu_x id |  | S11/D | מרחב ✅ | ⏎ | 1230 | T14 | composition check failures = 0 |  | S11/D | מרחב ✅ | ⏎ | 1231 | T14 | element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2} |  | S11/D | מרחב ✅ | ⏎ | 1232 | T14 | isomorphism type: Z2 x Z2 (Klein four-group) |  | S11/D | מרחב ✅ | ⏎ | 1233 | T
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3369**
  ```
  P1-003368	DS-M4	DS	מדד	symbol	התאמה מלאה	1229,blind_audit T14,T14,mu_x*mu_K mu_x*mu_K mu_K mu_x id,,S11/D,V-SPACE,✅,"עובדה על המרחב Δ/D, במנייה מלאה או משפט. תקף, אבל אינו ממצא על הנתונים" ⏎ 1230,blind_audit T14,T14,composition check failures = 0,,S11/D,V-SPACE,✅,"עובדה על המרחב Δ/D, במנייה מלאה או משפט. תקף, אבל אינו ממצא על הנתונים" ⏎ 1231,blind_audit T14,T14,"element orders:
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3537**
  ```
  P1-003536	DS-M4	DS	מדד	symbol	התאמה מלאה	1229,blind_audit T14,T14,mu_x*mu_K mu_x*mu_K mu_K mu_x id,S11/D,V-SPACE,INFRA,I0,נקודת ייחוס או מבנה שבדיקות המעבר נשענות עליו. לא בדיקה, ⏎ 1230,blind_audit T14,T14,composition check failures = 0,S11/D,V-SPACE,OUT,-,עובדה על המרחב שאינה נדרשת לבדיקת F, ⏎ 1231,blind_audit T14,T14,"element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3778**
  ```
  P1-003777	DS-M4	DS	מדד	symbol	התאמה מלאה	1229,blind_audit T14,T14,mu_x*mu_K mu_x*mu_K mu_K mu_x id,S11/D,V-SPACE,KEEP: theorem/enumeration in layer 1 (not a data finding),L1.1 ⏎ 1230,blind_audit T14,T14,composition check failures = 0,S11/D,V-SPACE,KEEP: theorem/enumeration in layer 1 (not a data finding),L1.1 ⏎ 1231,blind_audit T14,T14,"element orders: {'id': 1, 'mu_x': 2, 'mu_
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6592**
  ```
  P1-000667	DS-M4	DS	מדד	התאמה מלאה	טבלת הכפל: μ_K·{id, μ_x, μ_K, μ_x∘μ_K} = {μ_K, μ_x∘μ_K, id, μ_x}.	S11	קיים ומוכח/מאומת		id        id        mu_x        mu_K   mu_x*mu_K ⏎     mu_x      mu_x          id   mu_x*mu_K        mu_K ⏎     mu_K      mu_K   mu_x*mu_K          id        mu_x ⏎ mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0	anal
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6593**
  ```
  P1-000668	DS-M4	DS	מדד	התאמה מלאה	טבלת הכפל: (μ_x∘μ_K)·{id, μ_x, μ_K, μ_x∘μ_K} = {μ_x∘μ_K, μ_K, μ_x, id}.	S11	קיים ומוכח/מאומת		mu_x      mu_x          id   mu_x*mu_K        mu_K ⏎     mu_K      mu_K   mu_x*mu_K          id        mu_x ⏎ mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6594**
  ```
  P1-000669	DS-M4	DS	מדד	התאמה מלאה	סדרי האיברים: id — 1, ‏μ_x — 2, ‏μ_K — 2, ‏μ_x∘μ_K — 2.	S11	קיים ומוכח/מאומת		mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2} ⏎ isomorphism type: Z2 x Z2 (Klein four-group) ⏎ dual-rank claim rank(mu_x(x)) == 2324783 - rank(x): holds for 4 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6666**
  ```
  P1-002024	DS-M4	DS	מדד	התאמה מלאה	כשלי בדיקת ההרכבה: 0; סדרי האיברים: id:1, μ_x:2, μ_K:2, μ_x∘μ_K:2; טיפוס האיזומורפיזם ℤ_2×ℤ_2 (חבורת קליין); הטענה rank(μ_x(x)) = 2324783 − rank(x) מתקיימת ב-4 מתוך 2324784 ונכשלת ב-2324780.	S11	קיים ומוכח/מאומת		mu_x*mu_K mu_x*mu_K        mu_K        mu_x          id ⏎ composition check failures = 0 ⏎ element orders: {'id': 1, 'mu_x': 2, 'mu_K
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6683**
  ```
  P1-003273	DS-M4	DS	מדד	התאמה מלאה	T14: סדרי האיברים – id:1, μ_x:2, μ_K:2, μ_x·μ_K:2; טיפוס האיזומורפיזם Z₂×Z₂ (חבורת קליין); 0 כשלי הרכבה; טענת הדירוג הדואלי rank(μ_x(x)) = 2324783 − rank(x) מתקיימת רק ב-4 מתוך 2324784; מרחב ✅.	S11	קיים ומוכח/מאומת	מרחב ✅	∣ 1229 ∣ T14 ∣ mu_x*mu_K mu_x*mu_K mu_K mu_x id ∣  ∣ S11/D ∣ מרחב ✅ ∣ ⏎ ∣ 1230 ∣ T14 ∣ composition check failures = 0 ∣  ∣ S
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6699**
  ```
  P1-003536	DS-M4	DS	מדד	התאמה מלאה	סדרי האיברים: id = 1, μ_x = 2, μ_K = 2, μ_x·μ_K = 2.	S11	קיים ומוכח/מאומת	V-SPACE / INFRA	1229,blind_audit T14,T14,mu_x*mu_K mu_x*mu_K mu_K mu_x id,S11/D,V-SPACE,INFRA,I0,נקודת ייחוס או מבנה שבדיקות המעבר נשענות עליו. לא בדיקה, ⏎ 1230,blind_audit T14,T14,composition check failures = 0,S11/D,V-SPACE,OUT,-,עובדה על המרחב שאינה נדרשת לבדיקת F, ⏎ 1
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:6708**
  ```
  P1-003777	DS-M4	DS	מדד	התאמה מלאה	סדרי האיברים: id = 1, μ_x = 2, μ_K = 2, μ_x·μ_K = 2.	S11	קיים ומוכח/מאומת	V-SPACE / KEEP: theorem/enumeration in layer 1 (not a data finding)	1229,blind_audit T14,T14,mu_x*mu_K mu_x*mu_K mu_K mu_x id,S11/D,V-SPACE,KEEP: theorem/enumeration in layer 1 (not a data finding),L1.1 ⏎ 1230,blind_audit T14,T14,composition check failures = 0,S11/D,V-SPA
  ```
- **[Mor] `branch_docs/Mor/branch2-scientific-protocol-6m3gms/spec_v2/disposition_2287.csv`:1231**
  ```
  1230,blind_audit T14,T14,composition check failures = 0,S11/D,V-SPACE,KEEP: theorem/enumeration in layer 1 (not a data finding),L1.1
  ```
- **[Mor99] `angel33/limit/maps3/code/b_maps.py`:81**
  ```
  # composition law testable triples: n with (h_n=a, h_n+1=b) and some n' with h_n'=a+b and s_n' = s_n
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/deterministic_system_map/00_MAP.md`:108**
  ```
  > `arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7: objects = phases, arrows = lengths, composition = addition, the end map Delta -> Delta mod 7 is a homomorphism.`
  ```

### `associativity` — 2 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__dazzling-edison-5c0ijv/simplx/structure2/S1_C.py`:45**
  ```
  '; associative on all 343 triples:', all(add(add(a, b), c) == add(a, add(b, c)) for a in V for b in V for c in V),
  ```
- **[Mor] `branch_docs/Mor/dazzling-edison-5c0ijv/simplx/structure2/outputs/S1_C.txt`:6**
  ```
  [ALG] (Z/7,+) closed on all 49 pairs: True ; associative on all 343 triples: True ; identity 1 (=0): True ; inverses: True ; group automorphisms: 6 ; symmetries of the cycle (dihedral): 14
  ```

### `cocycle literal` — אין שורות שעברו סינון רעש

### `groupoid` — 17 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:45**
  ```
  RI-2	reviewer_integration_items.tsv (read; checked on raw)	04_REVIEWER_INTEGRATION_FULL.md §2	[עובדת מערכת]; [מאגר]; [חושב]	S11	fourteen laws in five layers: L1 calendar θ_cal (Tue/Sat skeleton, Thursday additions alternately, holiday shifts; hour 23:00–23:40 ⇒ variant B; 0 on Yom Tov; one record on Shabbat, Friday 2012-07-27); L2 phase; L3 interval; L4 groupoid; L5 regimes; L6
  ```
- **[Mor] `corpus/recovered/Mor/_history/ec93f1cff9fb_s11_alphabet_package.zip ! s11_alphabet/ANSWERS_STANDARD.md`:199**
  ```
  - [Groupoid morphisms as an algebraic structure for nonautonomous dynamics (2023)](https://arxiv.org/pdf/2306.17655)
  ```
- **[Mor] `corpus/recovered/Mor/_history/ec93f1cff9fb_s11_alphabet_package.zip ! s11_alphabet/ANSWERS_STANDARD.md`:200**
  ```
  - [Generalized nonautonomous dynamics through groupoid morphisms (2024)](https://arxiv.org/pdf/2406.16887)
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__upbeat-archimedes-lhx59l/0038-law-list-SYSTEM_UNDERSTANDING-6-disputed-points-SYST.patch`:52**
  ```
  +SYSTEM_UNDERSTANDING.md (statistical-order-file-y5yu17) — "טיוטה לאישורך"	§6ג	base groupoid: (Tue,4)∘(Sat,3) is a week loop in 719 of 759	S11?	S11: (Tue,4) followed by (Sat,3) 539 of 570; S8–S11: 976 of 1,028 — 719/759 not reproduced with either reading	NOT REPRODUCED (counting rule not stated)
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:3256**
  ```
  label	REPRODUCED	counting rule not stated	paren	DC106 doc_claims_raw_checks.tsv SYSTEM_UNDERSTANDING.md (statistical-order-file-y5yu17) — "טיוטה לאישורך" §6ג (see source) S11? base groupoid: (Tue,4)∘(Sat,3) is a week loop in 719 of 759 S11: (Tue,4) followed by (Sat,3) 539 of 570; S8–S11: 976 of 1,	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	268	21
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/report_explanatory_items.tsv`:3**
  ```
  RX02	REVIEWER_INTEGRATION_FULL.md:32	(none on line)	base (φ,h)	groupoid law: b_n=(φ_n,h_n) ↦ (φ_n+h_{n+1} mod 7, h_{n+1}); the calendar law completes the 8 open base points	arithmetic identity of weekday counting	ANALYTIC IDENTITY (holds by definition; LAW_DEFINITION: identities are not laws)
  ```
- **[Mor] `corpus/recovered/Mor/origin__titi2/michel/08_d3f57b6/mapping/sources_inventory/doc_claims_raw_checks.tsv`:107**
  ```
  SYSTEM_UNDERSTANDING.md (statistical-order-file-y5yu17) — "טיוטה לאישורך"	§6ג	base groupoid: (Tue,4)∘(Sat,3) is a week loop in 719 of 759	S11?	S11: (Tue,4) followed by (Sat,3) 539 of 570; S8–S11: 976 of 1,028 — 719/759 not reproduced with either reading	NOT REPRODUCED (counting rule not stated)
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/deterministic_system_map/00_MAP.md`:108**
  ```
  > `arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7: objects = phases, arrows = lengths, composition = addition, the end map Delta -> Delta mod 7 is a homomorphism.`
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:268**
  ```
  DC106	doc_claims_raw_checks.tsv	SYSTEM_UNDERSTANDING.md (statistical-order-file-y5yu17) — "טיוטה לאישורך" §6ג	(see source)	S11?	base groupoid: (Tue,4)∘(Sat,3) is a week loop in 719 of 759	S11: (Tue,4) followed by (Sat,3) 539 of 570; S8–S11: 976 of 1,028 — 719/759 not reproduced with either reading → NOT REPRODUCED (counting rule not stated)
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:21092**
  ```
  RX02	report_explanatory_items.tsv (read manually, checked on raw)	REVIEWER_INTEGRATION_FULL.md:32	(none on line)	base (φ,h)	groupoid law: b_n=(φ_n,h_n) ↦ (φ_n+h_{n+1} mod 7, h_{n+1}); the calendar law completes the 8 open base points	arithmetic identity of weekday counting → ANALYTIC IDENTITY (holds by definition; LAW_DEFINITION: identities are not laws)
  ```
- **[Mor99] `Titi/angel/inventory/Mor__simplx__COMMITS.txt`:5**
  ```
  aaed23e | 2026-11-19 14:32:28 +0000 | simplx/structure_Ch: h as interval with phase (arc on Z/7 x lengths, action groupoid), deviation from the nominal of the phase, weeks as lattice points; C shape stated explicitly
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0044-Add-reviewer-integration-items-RI-1.RI-4-freeze-cale.patch`:33**
  ```
  +RI-2	reviewer_integration_items.tsv (read; checked on raw)	04_REVIEWER_INTEGRATION_FULL.md §2	[עובדת מערכת]; [מאגר]; [חושב]	S11	fourteen laws in five layers: L1 calendar θ_cal (Tue/Sat skeleton, Thursday additions alternately, holiday shifts; hour 23:00–23:40 ⇒ variant B; 0 on Yom Tov; one record on Shabbat, Friday 2012-07-27); L2 phase; L3 interval; L4 groupoid; L5 regimes; L
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0044-Add-reviewer-integration-items-RI-1.RI-4-freeze-cale.patch`:104**
  ```
  +RI-2	04_REVIEWER_INTEGRATION_FULL.md §2	[עובדת מערכת]; [מאגר]; [חושב]	S11	fourteen laws in five layers: L1 calendar θ_cal (Tue/Sat skeleton, Thursday additions alternately, holiday shifts; hour 23:00–23:40 ⇒ variant B; 0 on Yom Tov; one record on Shabbat, Friday 2012-07-27); L2 phase; L3 interval; L4 groupoid; L5 regimes; L6 order and non-return (id=2234+n, no fixed point, ½‖v
  ```
- **[Mor] `branch_docs/Mor/simplx/simplx/structure_Ch/structure_Ch_package.zip ! h_structure.py`:13**
  ```
  A1 (algebra) arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7:
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/curated_quotes.tsv`:59**
  ```
  label	A1	__unmatched		A1 (algebra) arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z, +) acting on Z/7:	Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/simplx/simplx/structure_Ch/structure_Ch_package/h_structure.py	13	2026-11-19..2026-12-03	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa3xcCQ2X5n4tcJkPPM	claude	Mor:claude/upbeat-arc
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0040-Sources-inventory-specs-read-unified-FULL_LIST.tsv-n.patch`:260**
  ```
  +DC106	doc_claims_raw_checks.tsv	SYSTEM_UNDERSTANDING.md (statistical-order-file-y5yu17) — "טיוטה לאישורך" §6ג	(see source)	S11?	base groupoid: (Tue,4)∘(Sat,3) is a week loop in 719 of 759	S11: (Tue,4) followed by (Sat,3) 539 of 570; S8–S11: 976 of 1,028 — 719/759 not reproduced with either reading → NOT REPRODUCED (counting rule not stated)
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/reviewer_integration_items.tsv`:3**
  ```
  RI-2	04_REVIEWER_INTEGRATION_FULL.md §2	[עובדת מערכת]; [מאגר]; [חושב]	S11	fourteen laws in five layers: L1 calendar θ_cal (Tue/Sat skeleton, Thursday additions alternately, holiday shifts; hour 23:00–23:40 ⇒ variant B; 0 on Yom Tov; one record on Shabbat, Friday 2012-07-27); L2 phase; L3 interval; L4 groupoid; L5 regimes; L6 order and non-return (id=2234+n, no fixed point, ½‖v‖
  ```

### `homomorphism` — 45 שורות ייחודיות

- **[Mor99] `titi2/angel33/limit/maps3/out/B/B_S11.json`:270**
  ```
  "homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"
  ```
- **[Mor99] `angel33/claude/code/algebraic_maps.py`:2**
  ```
  A) automaton homomorphism / quotient: every partition pi of C-values (Bell(K)) as state set Q,
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:324**
  ```
  | S1 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:325**
  ```
  | S2 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:326**
  ```
  | S3 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:327**
  ```
  | S4 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:328**
  ```
  | S5 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:329**
  ```
  | S6 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:330**
  ```
  | S7 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:331**
  ```
  | S8 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:332**
  ```
  | S9 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:333**
  ```
  | S10 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:334**
  ```
  | S11 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2691**
  ```
  U02690	REPORT_maps3	C_report	3b55d071421a	324	T	S1	1	[מופרך]	S1	G02443	\"\"\"| S1 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2692**
  ```
  U02691	REPORT_maps3	C_report	3b55d071421a	325	T	S2	1	[מופרך]	S2	G02444	\"\"\"| S2 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2693**
  ```
  U02692	REPORT_maps3	C_report	3b55d071421a	326	T	S3	1	[מופרך]	S3	G02445	\"\"\"| S3 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2694**
  ```
  U02693	REPORT_maps3	C_report	3b55d071421a	327	T	S4	1	[מופרך]	S4	G02446	\"\"\"| S4 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2695**
  ```
  U02694	REPORT_maps3	C_report	3b55d071421a	328	T	S5	1	[מופרך]	S5	G02447	\"\"\"| S5 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2696**
  ```
  U02695	REPORT_maps3	C_report	3b55d071421a	329	T	S6	1	[מופרך]	S6	G02448	\"\"\"| S6 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2697**
  ```
  U02696	REPORT_maps3	C_report	3b55d071421a	330	T	S7	1	[מופרך]	S7	G02449	\"\"\"| S7 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2698**
  ```
  U02697	REPORT_maps3	C_report	3b55d071421a	331	T	S8	1	[מופרך]	S8	G02450	\"\"\"| S8 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2699**
  ```
  U02698	REPORT_maps3	C_report	3b55d071421a	332	T	S9	1	[מופרך]	S9	G02451	\"\"\"| S9 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2700**
  ```
  U02699	REPORT_maps3	C_report	3b55d071421a	333	T	S10	1	[מופרך]	S10	G02452	\"\"\"| S10 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2701**
  ```
  U02700	REPORT_maps3	C_report	3b55d071421a	334	T	S11	1	[מופרך]	S11	G02453	\"\"\"| S11 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {\"\"\"\"homomorphism_to_smaller_automaton\"\"\"\": \"\"\"\"a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no 
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:8115**
  ```
  U08114	G3_claims	C_report	c4b92de91bef	77	T	G3-063	0		S11	G06915	| G3-063 | DDS | בדיקה | סגירת דיאגרמה: f(x∧y)=f(x)∧f(y), f(x∨y)=f(x)∨f(y) | שלשות נצפות עם meet/join נצפה | 1420 שלשות; 214,449 מופעים ברי-בדיקה; satisfied 0, violated 214,449; exact_lattice_homomorphism=false | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/branch2-scientific-protocol-6m3gms:s11_questions/s11_
  ```
- **[Mor] `branch_docs/Mor/branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests_output.json`:81**
  ```
  "T3_homomorphism": {
  ```
- **[Mor] `branch_docs/Mor/branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests_output.json`:84**
  ```
  "homomorphism_satisfied": 0,
  ```
- **[Mor] `branch_docs/Mor/branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests_output.json`:85**
  ```
  "homomorphism_violated": 214449,
  ```
- **[Mor] `branch_docs/Mor/branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests_output.json`:86**
  ```
  "exact_lattice_homomorphism": false,
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:57**
  ```
  +M3-10	maps3_items.tsv (read; checked on raw)	C__REPORT_maps3.md §2 B14,B15,B17,B20	as written	per segment	B14 output map λ: undecidable/no reduction; B15 automaton homomorphism: refuted (no non-trivial congruence); B17 retraction: S2 proved (1913112 states, static), type I undecidable (j takes 0..6); B20 interior operator: refuted (interior empty, truth never inside)	j range t
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:427**
  ```
  +M3-10	C__REPORT_maps3.md §2 B14,B15,B17,B20	as written	per segment	B14 output map λ: undecidable/no reduction; B15 automaton homomorphism: refuted (no non-trivial congruence); B17 retraction: S2 proved (1913112 states, static), type I undecidable (j takes 0..6); B20 interior operator: refuted (interior empty, truth never inside)	j range type I: max j 6 in S1,S3–S8 (min 0)	PART
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests.py`:6**
  ```
  T3  lattice homomorphism f(x^y)=f(x)^f(y), f(xvy)=f(x)vf(y): how many observations make it testable
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests.py`:83**
  ```
  # ======================= T2/T3: order preservation, homomorphism =======================
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__branch2-scientific-protocol-6m3gms/s11_questions/s11_operator_tests.py`:126**
  ```
  O["T3_homomorphism"] = dict(observed_triples_with_meet_or_join_observed=len(hits), testable_instances=testable, homomorphism_satisfied=hom_ok, homomorphism_violated=hom_bad, exact_lattice_homomorphism=(testable > 0 and hom_bad == 0),
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3925**
  ```
  P1-003924	CO-M3	CO	מדד	symbol	התאמה מלאה	    'affine map extracted from 9 affinely independent states (HNF)': r'affinely independent', ⏎     'order preservation / lattice homomorphism of f': FEAT['order-preservation of f / lattice hom.'], ⏎     'behaviour of f at the boundary faces s_i = 0 (transitions from boundary points)': r'boundary condition|from boundary|face s_i ?= ?0.*t
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:3931**
  ```
  P1-003930	CO-M3	CO	מדד	symbol	התאמה מלאה	  order preservation / lattice homomorphism of f ⏎      /f\(p\) ?<= ?f\(q\)|lattice homomorphism|order.preserving map|isotone/ -> 2 file(s): ['investigation3/i3_selftest3.py', 'investigation3/i3_space.py'] ⏎   behaviour of f at the boundary faces s_i = 0 (transitions from boundary points) ⏎      /boundary condition|from boundary|face s_i
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9535**
  ```
  P1-009534	PG-M5	PG	מדד	term	התאמה מלאה	               objects = phases, arrows = lengths, composition = addition, the end map Delta -> Delta mod 7 is a homomorphism. ⏎   A2 the nominal cycle: (0,4) then (4,3) = (0,7), a loop at Tuesday of length 7 (one week). (4,3) and (3,4) differ by rotation. ⏎   G3 the nominal week as a lattice point: the composition (4,3) of 7 -> (4-1, 3-1)
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:564**
  ```
  +| S1 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:565**
  ```
  +| S2 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:566**
  ```
  +| S3 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:567**
  ```
  +| S4 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:568**
  ```
  +| S5 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:569**
  ```
  +| S6 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:570**
  ```
  +| S7 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```
- **[Mor] `archive/unmerged_commits/mor99/titi2/0044-angel33-limit-maps3-interim-B7-B21-and-Q-computation.patch`:571**
  ```
  +| S8 | — | — | — | — | [מופרך] (אין קונגרואנציה לא-טריוויאלית) | {"homomorphism_to_smaller_automaton": "a homomorphism onto a smaller automaton is a congruence of the data automaton; by B10 the only congruence on the record path separating outputs is the identity, and by B11 no non-trivial partition of C or j is a congruence (see verdict counts)"} |
  ```

### `phi(t+s,b)` — אין שורות שעברו סינון רעש

### `semigroup/monoid` — 15 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:58**
  ```
  +M3-11	maps3_items.tsv (read; checked on raw)	C__REPORT_maps3.md §2 B7,B21	זמן [מוכח]; תוכן [מופרך]/[לא ניתן להכרעה]	per segment	B7 time-monoid endomorphism τ_h and B21 quantale t⊗x: time proved, content refuted (via B12) or undecidable (injective key)	time part = M3-1 identity → time part REPRODUCED (identity); content part not recomputed
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:428**
  ```
  +M3-11	C__REPORT_maps3.md §2 B7,B21	זמן [מוכח]; תוכן [מופרך]/[לא ניתן להכרעה]	per segment	B7 time-monoid endomorphism τ_h and B21 quantale t⊗x: time proved, content refuted (via B12) or undecidable (injective key)	time part = M3-1 identity	time part REPRODUCED (identity); content part not recomputed
  ```
- **[Mor] `branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/session_scripts/evidence/convS.out`:8**
  ```
  rank of recession monoid = 0 (polyhedron is polytope)
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0065-angel33-user-s-message-for-limit-task-4-verbatim-USE.patch`:117**
  ```
  +בקר הזמן, שעונים ואיפוסים	פעולת מונואיד עם אידמפוטנטים (Band / Semigroup Action)	איפוס שעון הוא איבר אידמפוטנטי (\(e^2 = e\)) שמאפס את הצטברות ההיסטוריה.
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:3260**
  ```
  label	REPRODUCED	identity	paren	M3-11 maps3_items.tsv (read; checked on raw) C__REPORT_maps3.md §2 B7,B21 זמן [מוכח]; תוכן [מופרך]/[לא ניתן להכרעה] per segment B7 time-monoid endomorphism τ_h and B21 quantale t⊗x: time proved, content refuted (via B12) or undecidable (injective key	Mor:@ff6cb0e69c:mapping/sources_inventory/FULL_LIST.tsv	21585	13
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0055-angel33-BRIEF_maps3-21-maps-20-user-questions-ACK-an.patch`:56**
  ```
  +19. פעולת מונואיד עם אידמפוטנטים (Band / Semigroup Action): איפוס שעון ואיפוס משטר.
  ```
- **[Mor99] `angel33/limit/maps3/code/b_maps.py`:77**
  ```
  # ---- B7 time monoid action
  ```
- **[Mor99] `titi2/angel33/BRIEF_maps3.md`:37**
  ```
  19. פעולת מונואיד עם אידמפוטנטים (Band / Semigroup Action): איפוס שעון ואיפוס משטר.
  ```
- **[Mor99] `titi2/angel33/USER_MESSAGE_maps4.md`:98**
  ```
  בקר הזמן, שעונים ואיפוסים	פעולת מונואיד עם אידמפוטנטים (Band / Semigroup Action)	איפוס שעון הוא איבר אידמפוטנטי (\(e^2 = e\)) שמאפס את הצטברות ההיסטוריה.
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0060-angel33-limit-maps3-interim-A1-A6-computed-for-S1-S1.patch`:506**
  ```
  +    # ---- B7 time monoid action
  ```
- **[Mor] `Kiki2/tree/out/content/4b82e5b0133a.txt`:21577**
  ```
  M3-11	maps3_items.tsv (read; checked on raw)	C__REPORT_maps3.md §2 B7,B21	זמן [מוכח]; תוכן [מופרך]/[לא ניתן להכרעה]	per segment	B7 time-monoid endomorphism τ_h and B21 quantale t⊗x: time proved, content refuted (via B12) or undecidable (injective key)	time part = M3-1 identity → time part REPRODUCED (identity); content part not recomputed
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md`:45855**
  ```
  - `Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/USER_MESSAGE_maps4.md (+3 copies):98` — בקר הזמן, שעונים ואיפוסים פעולת מונואיד עם אידמפוטנטים (Band / Semigroup Action) איפוס שעון הוא איבר אידמפוטנטי (\(e^2 = e\)) שמאפס את הצטברות ההיסטוריה.
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/inputs/truth_v2_all.zip!truth_v2/token_occurrence_index.tsv`:17326**
  ```
  TAG-5ea09036	[מוכח]	Mor	commit 27199f9	mapping/duplicates/raw/weak_usage.tsv	3260	label REPRODUCED identity paren M3-11 maps3_items.tsv (read; checked on raw) C__REPORT_maps3.md §2 B7,B21 זמן [מוכח]; תוכן [מופרך]/[לא ניתן להכרעה] per segment B7 time-monoid endomorphism τ_h and B21 quantale t⊗x: time proved, content refuted (via B12) or undecidable (injective key Mor:@ff6cb0e69c
  ```
- **[Mor] `Kiki2/tree/out/content/59bc2243fb04.txt`:42859**
  ```
  e	Latin letter with sub/superscript (and bare in math context)	claude	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/USER_MESSAGE_maps4.md (+3 copies)	98	בקר הזמן, שעונים ואיפוסים פעולת מונואיד עם אידמפוטנטים (Band / Semigroup Action) איפוס שעון הוא איבר אידמפוטנטי (\\(e^2 = e\\)) שמאפס את הצטברות ההיסטוריה.
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/maps3_items.tsv`:12**
  ```
  M3-11	C__REPORT_maps3.md §2 B7,B21	זמן [מוכח]; תוכן [מופרך]/[לא ניתן להכרעה]	per segment	B7 time-monoid endomorphism τ_h and B21 quantale t⊗x: time proved, content refuted (via B12) or undecidable (injective key)	time part = M3-1 identity	time part REPRODUCED (identity); content part not recomputed
  ```


---

## סעיף 15 — Base/Control Shift Operators

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `ThetaHat` | 158 | 270 |  |
| `theta(phi,Delta)` | 95 | 590 |  |
| `shift of control` | 56 | 3252 |  |
| `(theta(b), T_b(s))` | 208 | 3934 |  |

### `(theta(b), T_b(s))` — 54 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:2**
  ```
  P-001	מוכח כסיווג	SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2	-	**P-001.** המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג] *[SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2]*
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/formulas14/raw/pairs_stage1.tsv`:46**
  ```
  PR-3bd5fa68ce04	55145b4bffd08dd2806b3156d2d53f3bbfacde6bc4318e9c7053b89ead62e2e4	9	T.operator	T	token	T = אופרטור מעבר x_{n+1} = T(x_n, u_n)	אסימון	default:token	לא נמצא	quote	raw/curated_quotes.tsv:3034	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md:37	מוכח	δ: S×Σ→S / automaton	| צורה | מכפלה מעוותת `Θ(b, x) = (θ(b), T_b(x))`. שקולה 
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/formulas14/raw/pairs_stage1.tsv`:73**
  ```
  PR-2e31c965b97a	e4c759e0775e9435f28b53f636e362b9eaad8595eabe68da9b26798f7a6dbf56	8	Th.skew	Θ	token	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	אסימון	default:token	לא נמצא	quote	raw/curated_quotes.tsv:3838	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md:571		determinism / single-valuedness wording	- מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונו
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/formulas14/raw/pairs_stage1.tsv`:74**
  ```
  PR-aee70f7b44f3	55145b4bffd08dd2806b3156d2d53f3bbfacde6bc4318e9c7053b89ead62e2e4	9	Th.skew	Θ	token	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	אסימון	default:token	לא נמצא	quote	raw/curated_quotes.tsv:3836	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md:37	מוכח	δ: S×Σ→S / automaton	| צורה | מכפלה מעוותת `Θ(b, x) = (θ(b), T_b(x))`. שקול
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/formulas14/raw/pairs_stage1.tsv`:81**
  ```
  PR-5fa24f451a0b	55145b4bffd08dd2806b3156d2d53f3bbfacde6bc4318e9c7053b89ead62e2e4	9	th.base	θ	token	θ(b) רכיב הבסיס במכפלה משופעת	אסימון	default:token	לא נמצא	quote	raw/curated_quotes.tsv:4025	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md:37	מוכח	δ: S×Σ→S / automaton	| צורה | מכפלה מעוותת `Θ(b, x) = (θ(b), T_b(x))`. שקולה למתמר Mealy 
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:315**
  ```
  - 🟢 ממצא חיובי: סיווג: "מערכת דינמית בדידה דטרמיניסטית, לא-אוטונומית, בעלת קלט, בצורת מכפלה מעוותת", ושקולה ל"מתמר Mealy דטרמיניסטי". הצורה: ‏Θ(b, x) = (θ(b), T_b(x)), ו-θ(φ, Δ) = φ + Δ mod 7 בצורה סגורה, ‏1,748/1,748. מה שטרם נוסח הוא רק הצורה הסגורה של רכיב ה-x של T: "קיומה וחד-ערכיותה אינם בספק"
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/PREVIOUS_USER_BRIEF_run2.md`:76**
  ```
  * [מאגר]: זו השערת המנגנון שלך, ‏§4.3 ‏(S017): ‏Θ(b, x) = (θ(b), T_b(x)).
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:3152**
  ```
  U03151	19_LAWS_TAXONOMY	A_formal_laws	499cf656de66	75	T	V.4	0	[מאגר]		G02874	| V.4 | **המנגנון לפי ההשערה שלך:** ‏PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון שלם |	3	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/19_LAWS_TAXONOMY.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/serene-meitner-ufbwlj
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:4985**
  ```
  U04984	MATH_REPORT	C_report	6d9a047213a7	15	H		0			G04417	**הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001).	3	Mor:claude/modest-cray-17n6ig:branch_reports/1_three-agents/MATH_REPORT.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_reports/1_three-agents/MATH_REPORT.md ; Mor:titi3:
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:6916**
  ```
  U06915	TOMI1_REPORT_POSITIVE	C_report	a2a450c5a9ed	177	T	P140	0	[הגדרה/סיווג] [U01] [SU]		G06106	| P140 | ‏T: D × 𝓑 → D, ‏X_{n+1} = T(X_n, u_n), ‏u_n = (φ_n, Δ_{n+1}); מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)); שקולה למתמר Mealy | [הגדרה/סיווג] | [U01] §10; [SU] §1 |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/angel
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:9632**
  ```
  U09631	TOMI1_GAPS_DECISIONS_CONTRADICTIONS	C_report	ea09ceacc7fc	38	T	G2.3	0	[SU]		G07909	| G2.3 | **הזמן: רכיב של המצב (D2) מול קלט (SYSTEM_MODEL §2.3)** | במכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)) שני הניסוחים נכונים: (φ,h) קואורדינטות של X ומתקדמים בחוק משלהם θ. לפי סדר הקדימות D2 גובר ([SU] §9 #1) | אופס |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/Titi/angel/Tomi1/TOMI1
  ```
- **[Mor] `Kiki2/agent/laws_review/src/06_LAWS.md`:764**
  ```
  | **מכפלה מוטה** ‏Θ(b, x) = (θ(b), T_b(x)) | — | שקולה למתמר Mealy. בסיס הזמן: ‏φ⁺ = φ + h mod 7, ‏(N_A, K) = reg(date) |
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0001-recovery_gmr-full-history-scan-of-Mor-Mor99-independ.patch`:98**
  ```
  +**הערה על `(Q, Σ, Γ, δ, λ)`:** החמישייה הזו לא מופיעה מילולית במאגר (0 התאמות). הצורה שמופיעה היא δ_A, ‏λ_A שלמעלה, וגם ‏Θ(b, x) = (θ(b), T_b(x)) כמכפלה מוטה ששקולה למתמר Mealy [06 §10.8].
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:418**
  ```
  <li>🟢 ממצא חיובי: סיווג: "מערכת דינמית בדידה דטרמיניסטית, לא-אוטונומית, בעלת קלט, בצורת מכפלה מעוותת", ושקולה ל"מתמר Mealy דטרמיניסטי". הצורה: ‏Θ(b, x) = (θ(b), T_b(x)), ו-θ(φ, Δ) = φ + Δ mod 7 בצורה סגורה, ‏1,748/1,748. מה שטרם נוסח הוא רק הצורה הסגורה של רכיב ה-x של T: "קיומה וחד-ערכיותה אינם בספק"<ul>
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/deterministic_catalog/build_catalog.py`:64**
  ```
  ('DD03','Θ(b,x) — מכפלה משופעת',F,'Θ(b, x) = (θ(b), T_b(x)) על 𝓑 × 𝒟','b, x, θ, T_b',['MEA-528b076e']),
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:593**
  ```
  label	D2	G2.3 [אופס] all time as state component	revparen	TG-2.3 tomi1_gaps_items.tsv (read; checked on raw) C__TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md G2.3 [אופס] all time as state component (D2) vs input (SYSTEM_MODEL §2.3): in a skew product Θ(b,x) = (θ(b), T_b(x)) both hold; by precedence D2 wins definit	Mor:@ff6cb0e69c:mapping/sources_inventory/FULL_LIST.tsv	21624	11
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:2788**
  ```
  label	P-001	= φ + Δ mod 7	revparen	RG-U04984 registry_enriched.tsv [C_report] (auto-extracted unit) MATH_REPORT:15 blob 6d9a047213a7 (none on line) (none written) **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ,	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	6055	22
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/raw/weak_usage.tsv`:5668**
  ```
  label	[מאגר]	none written	paren	ID-V.4 law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs) 19_LAWS_TAXONOMY [מאגר] (none written) | V.4 | **המנגנון לפי ההשערה שלך:** ‏PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון	Mor:@ca5b027eee:mapping/sources_inventory/FULL_LIST.tsv	993	17
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/deterministic_catalog.zip ! DETERMINISTIC_CATALOG.tsv`:40**
  ```
  DD03	Θ(b,x) — מכפלה משופעת	פונקציה דטרמיניסטית	Θ(b, x) = (θ(b), T_b(x)) על 𝓑 × 𝒟	b, x, θ, T_b	אסימון	Θ: Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	MEA-528b076e	UNSCOPED [ללא אוכלוסייה (הגדרה)]	0	[MEA-528b076e] - Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7. @ Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECH
  ```
- **[Mor99] `Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md`:177**
  ```
  | P140 | ‏T: D × 𝓑 → D, ‏X_{n+1} = T(X_n, u_n), ‏u_n = (φ_n, Δ_{n+1}); מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)); שקולה למתמר Mealy | [הגדרה/סיווג] | [U01] §10; [SU] §1 |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:21**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	- Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7.	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md	77	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	61	2026-11-28	2
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:22**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	| צורה | מכפלה מעוותת `Θ(b, x) = (θ(b), T_b(x))`. שקולה למתמר Mealy `(𝒟, 𝓑, Y, T, g)` | [מוכח] |	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md	37	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	61	2
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:23**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	**ההנחה:** המערכת היא מכפלה מעוותת, Θ(b,x) = (θ(b), T_b(x)) (P114).	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/03_ANSWERS_AND_MAPPING_v2.md	107	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	61	2026-11-28	2026-12-06	7	curate
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:24**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	- מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, בצורת מכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)).	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md	571	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	61	
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:25**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	| V.4 | **המנגנון לפי ההשערה שלך:** PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון שלם |	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/19_LAWS_TAXONOMY.md	75	2026-12-01..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:26**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	- **[מאגר]:** זו השערת המנגנון שלך, §4.3 (S017): Θ(b, x) = (θ(b), T_b(x)).	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.md	98	2026-12-01..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	61	2026-11-28	2026-12-06	7	curat
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:47**
  ```
  T	7	T.operator	T = אופרטור מעבר x_{n+1} = T(x_n, u_n)	| צורה | מכפלה מעוותת `Θ(b, x) = (θ(b), T_b(x))`. שקולה למתמר Mealy `(𝒟, 𝓑, Y, T, g)` | [מוכח] |	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md	37	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	70	202
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:50**
  ```
  T	7	T.operator	T = אופרטור מעבר x_{n+1} = T(x_n, u_n)	| P140 | T: D × 𝓑 → D, X_n+1 = T(X_n, u_n), u_n = (φ_n, Δ_n+1); מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)); שקולה למתמר Mealy | [הגדרה/סיווג] | [U01] §10; [SU]…	Mor:Titi:branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md	177	2026-12-01..2026-12-04	session_01BnjUbLba
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:860**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	- Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7.	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md	77	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	65	2026-11-28	2026-12-06	7	cu
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:861**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	| צורה | מכפלה מעוותת `Θ(b, x) = (θ(b), T_b(x))`. שקולה למתמר Mealy `(𝒟, 𝓑, Y, T, g)` | [מוכח] |	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/SYSTEM_MODEL.md	37	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	65	2026-11-28	2026
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:862**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	**ההנחה:** המערכת היא מכפלה מעוותת, Θ(b,x) = (θ(b), T_b(x)) (P114).	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/03_ANSWERS_AND_MAPPING_v2.md	107	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	65	2026-11-28	2026-12-06	7	curated	mine (audito
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:863**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	- מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, בצורת מכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)).	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/01_POSITIVE_UNITS_v2.md	571	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	65	2026-11-28	202
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:864**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	= (θ(b), T_b(x)).</li>	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.html	406	2026-12-01..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	65	2026-11-28	2026-12-06	7	curated	mine (auditor): line contains the string and matches /θ\(b/;
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:865**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	| V.4 | **המנגנון לפי ההשערה שלך:** PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון שלם |	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/19_LAWS_TAXONOMY.md	75	2026-12-01..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa34sTGJMRoDcYZ75YA;session_01UxBFa478fRuzJqRR81QHyt	claude	65
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/labels_meanings.tsv`:3959**
  ```
  [מאגר]	9	auto.3	אוטומטי: המנגנון θ שערת השערת שלך מנגנון	זו השערת המנגנון שלך, §# (s#): θ(b, x) = (θ(b), t_b(x)).	Mor:Titi:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/18_SUMMARY_EPISTEMIC.md:98					4				auto (unverified)	mine (auditor): average-linkage Jaccard>=0.2 over content words of the gloss (03_group.py); NOT read by a human
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/labels_meanings.tsv`:5864**
  ```
  P140	2	auto.2	אוטומטי: קולה בעלת בדידה φ ערכת למתמר	[col=#] היחידה: t: d × 𝓑 → d, x_n+# = t(x_n, u_n), u_n = (φ_n, δ_n+#); מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת θ(b,x) = (θ(b), t_b	Mor:Titi:branch_docs/Mor99/Titi/angel/Tomi1/TOMI1_REPORT_POSITIVE.md:177					1				auto (unverified)	mine (auditor): average-linkage Jaccard>=0.2 over content words of 
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch`:43**
  ```
  +E18-3B	epistemic18_items.tsv (read; checked on raw)	C__18_SUMMARY_EPISTEMIC.md part B §3ב	as written ([מאגר]/[נימוק])	S11 / S1–S11	better maps from the repo not proposed: skew product Θ(b,x) = (θ(b), T_b(x)) varying with Hebrew calendar (owner mechanism hypothesis S017); x_{n+1} = T_{C_n}(x_n) (C selects the map; T7-18 not tested); unrank → permutation → rank calendar-dependen
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0048-Read-18_SUMMARY_EPISTEMIC-owner-three-laws-checked-o.patch`:182**
  ```
  +E18-3B	C__18_SUMMARY_EPISTEMIC.md part B §3ב	as written ([מאגר]/[נימוק])	S11 / S1–S11	better maps from the repo not proposed: skew product Θ(b,x) = (θ(b), T_b(x)) varying with Hebrew calendar (owner mechanism hypothesis S017); x_{n+1} = T_{C_n}(x_n) (C selects the map; T7-18 not tested); unrank → permutation → rank calendar-dependent (K005, K013, C007: m_t = A_{j_t}·u_t + b_{j
  ```
- **[Mor] `Kiki2/laws_review/main/src/499cf656de`:75**
  ```
  | V.4 | **המנגנון לפי ההשערה שלך:** ‏PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון שלם |
  ```
- **[Mor99] `Titi/angel/Tomi1/TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md`:38**
  ```
  | G2.3 | **הזמן: רכיב של המצב (D2) מול קלט (SYSTEM_MODEL §2.3)** | במכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)) שני הניסוחים נכונים: (φ,h) קואורדינטות של X ומתקדמים בחוק משלהם θ. לפי סדר הקדימות D2 גובר ([SU] §9 #1) | אופס |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/01_POSITIVE_UNITS_v2.md`:571**
  ```
  - מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, בצורת מכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)).
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/deterministic_system_map/00_MAP.md`:80**
  ```
  > בניסוח המכפלה המעוותת: ‏`Θ(b, x) = (θ(b), T_b(x))`.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md`:77**
  ```
  - Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/formal_system_mapping/00_MAPPING.md`:199**
  ```
  `Θ: 𝓑 × 𝒟 → 𝓑 × 𝒟`, ‏`Θ(b, x) = (θ(b), T_b(x))`,
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/formal_system_mapping/00_MAPPING.md`:649**
  ```
  > **המעבר:** `Θ(b, x) = (θ(b), T_b(x))`, ‏`T_b` חד־ערכית וטוטלית.
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:118**
  ```
  CL-F007	coverage_ledger.tsv (all units, status as written)	Mor:modest-cray-17n6ig:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/coverage_ledger.tsv ← 00_MAPPING §6.1–6.4	מאגר	(none written)	סיווג: מערכת דינמית בדידה דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת; T_n ≠ T — החוק תלוי בפאזה ובמרווח; x_{n+1}=T(x_n,u_n), u_n=(φ_n,Δ_{n+1}); Θ(b,x)=(θ(b),T_b(x)
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:131**
  ```
  CL-F020	coverage_ledger.tsv (all units, status as written)	Mor:modest-cray-17n6ig:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/coverage_ledger.tsv ← 00_MAPPING §20.1	מאגר	(none written)	ההגדרה המאוחדת: X = (36Δ7∩Z⁸)×{1..7}×Z/7×T; בסיס B=Z/7×T; Θ(b,x)=(θ(b),T_b(x)); הצורה הסגורה של רכיב ה־x של T טרם נוסחה	-
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:992**
  ```
  ID-V.4	law_ids_by_source.tsv (IDs defined in formal law docs; same ID ≠ same law across docs)	19_LAWS_TAXONOMY	[מאגר]	(none written)	| V.4 | **המנגנון לפי ההשערה שלך:** ‏PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון שלם |	-
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:4221**
  ```
  RG-U03151	registry_enriched.tsv [A_formal_laws] (auto-extracted unit)	19_LAWS_TAXONOMY:75 blob 499cf656de66	[מאגר]	(none written)	| V.4 | **המנגנון לפי ההשערה שלך:** ‏PRNG עם מכפלה מעוותת לפי הלוח, Θ(b, x) = (θ(b), T_b(x)) [מאגר] | לא נבחן כמנגנון שלם |	-
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:6054**
  ```
  RG-U04984	registry_enriched.tsv [C_report] (auto-extracted unit)	MATH_REPORT:15 blob 6d9a047213a7	(none on line)	(none written)	**הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001).	-
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:7985**
  ```
  RG-U06915	registry_enriched.tsv [C_report] (auto-extracted unit)	TOMI1_REPORT_POSITIVE:177 blob a2a450c5a9ed	[הגדרה/סיווג] [U01] [SU] || col:מעמד=[הגדרה/סיווג]	heading:S1–S11 @דוח המידע החיובי על המערכת S1–S11 — Tomi1 (סוכן 1)	| P140 | ‏T: D × 𝓑 → D, ‏X_{n+1} = T(X_n, u_n), ‏u_n = (φ_n, Δ_{n+1}); מערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת Θ(b,x) = (θ(
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:10701**
  ```
  RG-U09631	registry_enriched.tsv [C_report] (auto-extracted unit)	TOMI1_GAPS_DECISIONS_CONTRADICTIONS:38 blob ea09ceacc7fc	[SU] || col:מעמד=אופס	heading:S1–S11 @הפערים, ההכרעות והסתירות של המערכת S1–S11, ואיך איפסתי אותם	| G2.3 | **הזמן: רכיב של המצב (D2) מול קלט (SYSTEM_MODEL §2.3)** | במכפלה מעוותת Θ(b,x) = (θ(b), T_b(x)) שני הניסוחים נכונים: (φ,h) קואורדינטות של X ומתקדמים בח
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:13294**
  ```
  OS1636	owner_section_units.tsv (section heading says owner text)	USER_BRIEF:76 under "# הנחיית המשתמשת — מועתקת מילה במילה (מקור ההקשר לשלושת הסוכנים)"	heading: # הנחיית המשתמשת — מועתקת מילה במילה (מקור ההקשר לשלושת הסוכנים) | yes	(none written)	* [מאגר]: זו השערת המנגנון שלך, ‏§4.3 ‏(S017): ‏Θ(b, x) = (θ(b), T_b(x)).	-
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:15705**
  ```
  LG-F007	LEDGER_units_by_law.tsv (secondary catalog)	Mor/fix-dynamic-system-state-1749 coverage_ledger.tsv ← 00_MAPPING §6.1–6.4	ידוע | laws: ח1,ח6,ח7	(none written)	סיווג: מערכת דינמית בדידה דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת; T_n ≠ T — החוק תלוי בפאזה ובמרווח; x_{n+1}=T(x_n,u_n), u_n=(φ_n,Δ_{n+1}); Θ(b,x)=(θ(b),T_b(x)), θ(φ,Δ)=φ+Δ mod 7; מתמר Mealy דטרמיניסטי ::
  ```

### `ThetaHat` — אין שורות שעברו סינון רעש

### `shift of control` — 60 שורות ייחודיות

- **[Mor99] `angel33/claude/code/algebraic_maps.py`:36**
  ```
  better_than_all_shifts=(nbeat if K<=8 else 'shift control skipped: K>8'),best=str(best))
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:53**
  ```
  +M3-6	maps3_items.tsv (read; checked on raw)	C__REPORT_maps3.md §1	as written (finding)	S1–S11	no forward content reduction: every one of 21 maps A1–B21 either drops the truth (counterexample) or covers ≈Ω like control	not recomputed (21 maps × 11 segments × shift control) → NOT RECOMPUTED — open
  ```
- **[Mor] `archive/unmerged_commits/mor/kill1/0045-Read-REPORT_maps3-and-AUDIT_77-raw-checks-incl.-own-.patch`:423**
  ```
  +M3-6	C__REPORT_maps3.md §1	as written (finding)	S1–S11	no forward content reduction: every one of 21 maps A1–B21 either drops the truth (counterexample) or covers ≈Ω like control	not recomputed (21 maps × 11 segments × shift control)	NOT RECOMPUTED — open
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:12**
  ```
  | 1 | [chunk000.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk000.agg.json) | פלט/נתונים | 2.7 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:13**
  ```
  | 2 | [chunk000.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk000.csv.gz) | .gz | 145.8 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:14**
  ```
  | 3 | [chunk000.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk000.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:15**
  ```
  | 4 | [chunk001.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk001.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:16**
  ```
  | 5 | [chunk001.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk001.csv.gz) | .gz | 153.5 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:17**
  ```
  | 6 | [chunk001.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk001.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:18**
  ```
  | 7 | [chunk002.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk002.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:19**
  ```
  | 8 | [chunk002.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk002.csv.gz) | .gz | 162.1 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:20**
  ```
  | 9 | [chunk002.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk002.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:21**
  ```
  | 10 | [chunk003.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk003.agg.json) | פלט/נתונים | 1.4 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:22**
  ```
  | 11 | [chunk003.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk003.csv.gz) | .gz | 163.0 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:23**
  ```
  | 12 | [chunk003.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk003.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:24**
  ```
  | 13 | [chunk004.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk004.agg.json) | פלט/נתונים | 1.2 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:25**
  ```
  | 14 | [chunk004.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk004.csv.gz) | .gz | 156.9 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:26**
  ```
  | 15 | [chunk004.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk004.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:27**
  ```
  | 16 | [chunk005.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk005.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:28**
  ```
  | 17 | [chunk005.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk005.csv.gz) | .gz | 157.3 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:29**
  ```
  | 18 | [chunk005.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk005.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:30**
  ```
  | 19 | [chunk006.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk006.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:31**
  ```
  | 20 | [chunk006.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk006.csv.gz) | .gz | 158.9 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:32**
  ```
  | 21 | [chunk006.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk006.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:33**
  ```
  | 22 | [chunk007.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk007.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:34**
  ```
  | 23 | [chunk007.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk007.csv.gz) | .gz | 159.0 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:35**
  ```
  | 24 | [chunk007.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk007.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:36**
  ```
  | 25 | [chunk008.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk008.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:37**
  ```
  | 26 | [chunk008.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk008.csv.gz) | .gz | 158.5 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:38**
  ```
  | 27 | [chunk008.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk008.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:39**
  ```
  | 28 | [chunk009.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk009.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:40**
  ```
  | 29 | [chunk009.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk009.csv.gz) | .gz | 166.5 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:41**
  ```
  | 30 | [chunk009.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk009.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:42**
  ```
  | 31 | [chunk010.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk010.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:43**
  ```
  | 32 | [chunk010.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk010.csv.gz) | .gz | 164.5 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:44**
  ```
  | 33 | [chunk010.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk010.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:45**
  ```
  | 34 | [chunk011.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk011.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:46**
  ```
  | 35 | [chunk011.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk011.csv.gz) | .gz | 155.9 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:47**
  ```
  | 36 | [chunk011.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk011.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:48**
  ```
  | 37 | [chunk012.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk012.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:49**
  ```
  | 38 | [chunk012.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk012.csv.gz) | .gz | 157.1 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:50**
  ```
  | 39 | [chunk012.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk012.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:51**
  ```
  | 40 | [chunk013.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk013.agg.json) | פלט/נתונים | 61 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:52**
  ```
  | 41 | [chunk013.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk013.csv.gz) | .gz | 190.0 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:53**
  ```
  | 42 | [chunk013.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk013.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:54**
  ```
  | 43 | [chunk014.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk014.agg.json) | פלט/נתונים | 48 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:55**
  ```
  | 44 | [chunk014.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk014.csv.gz) | .gz | 222.9 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:56**
  ```
  | 45 | [chunk014.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk014.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:57**
  ```
  | 46 | [chunk015.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk015.agg.json) | פלט/נתונים | 48 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:58**
  ```
  | 47 | [chunk015.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk015.csv.gz) | .gz | 222.4 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:59**
  ```
  | 48 | [chunk015.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk015.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:60**
  ```
  | 49 | [chunk016.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk016.agg.json) | פלט/נתונים | 48 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:61**
  ```
  | 50 | [chunk016.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk016.csv.gz) | .gz | 225.3 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:62**
  ```
  | 51 | [chunk016.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk016.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:63**
  ```
  | 52 | [chunk017.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk017.agg.json) | פלט/נתונים | 61 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:64**
  ```
  | 53 | [chunk017.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk017.csv.gz) | .gz | 198.1 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:65**
  ```
  | 54 | [chunk017.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk017.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:66**
  ```
  | 55 | [chunk018.agg.json](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk018.agg.json) | פלט/נתונים | 62 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:67**
  ```
  | 56 | [chunk018.csv.gz](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk018.csv.gz) | .gz | 157.6 KB | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__limit__out__qa__S2--S3.md`:68**
  ```
  | 57 | [chunk018.done](https://github.com/beautiti/Mor99/blob/7d6bb1a240059b1f4d42772b2b5a10807f91f3d3/angel33/limit/out/qa/S2/chunk018.done) | .done | 3 B | 2026-12-02 ‏`3199661` angel33/claude: actual C and j transition matrices per regime with cyclic-shift control | — |
  ```

### `theta(phi,Delta)` — 40 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:2**
  ```
  P-001	מוכח כסיווג	SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2	-	**P-001.** המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג] *[SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2]*
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! TREE.md`:315**
  ```
  - 🟢 ממצא חיובי: סיווג: "מערכת דינמית בדידה דטרמיניסטית, לא-אוטונומית, בעלת קלט, בצורת מכפלה מעוותת", ושקולה ל"מתמר Mealy דטרמיניסטי". הצורה: ‏Θ(b, x) = (θ(b), T_b(x)), ו-θ(φ, Δ) = φ + Δ mod 7 בצורה סגורה, ‏1,748/1,748. מה שטרם נוסח הוא רק הצורה הסגורה של רכיב ה-x של T: "קיומה וחד-ערכיותה אינם בספק"
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:4985**
  ```
  U04984	MATH_REPORT	C_report	6d9a047213a7	15	H		0			G04417	**הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001).	3	Mor:claude/modest-cray-17n6ig:branch_reports/1_three-agents/MATH_REPORT.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_reports/1_three-agents/MATH_REPORT.md ; Mor:titi3:
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__s1-s11-full-recovery-verification-kfc7lq/0001-recovery_gmr-full-history-scan-of-Mor-Mor99-independ.patch`:197**
  ```
  +- **בסיס:** ‏θ(φ, Δ) = (φ + Δ) mod 7, ‏(N_A, K) = reg(date). דטרמיניסטי וסגור [נקבע, אומת דרך Z1].
  ```
- **[Mor] `Kiki2/tree/export/TREE.html`:418**
  ```
  <li>🟢 ממצא חיובי: סיווג: "מערכת דינמית בדידה דטרמיניסטית, לא-אוטונומית, בעלת קלט, בצורת מכפלה מעוותת", ושקולה ל"מתמר Mealy דטרמיניסטי". הצורה: ‏Θ(b, x) = (θ(b), T_b(x)), ו-θ(φ, Δ) = φ + Δ mod 7 בצורה סגורה, ‏1,748/1,748. מה שטרם נוסח הוא רק הצורה הסגורה של רכיב ה-x של T: "קיומה וחד-ערכיותה אינם בספק"<ul>
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__charming-lamport-c9gm0d/reports/deterministic_catalog.zip ! DETERMINISTIC_CATALOG.tsv`:40**
  ```
  DD03	Θ(b,x) — מכפלה משופעת	פונקציה דטרמיניסטית	Θ(b, x) = (θ(b), T_b(x)) על 𝓑 × 𝒟	b, x, θ, T_b	אסימון	Θ: Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	MEA-528b076e	UNSCOPED [ללא אוכלוסייה (הגדרה)]	0	[MEA-528b076e] - Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7. @ Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECH
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:21**
  ```
  Θ	8	Th.skew	Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	- Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7.	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md	77	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	61	2026-11-28	2
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/inputs/duplicates_27199f9/tokens_meanings.tsv`:860**
  ```
  θ	2	th.base	θ(b) רכיב הבסיס במכפלה משופעת	- Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7.	Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md	77	2026-11-30..2026-12-04	session_01BnjUbLbajrXExtiBTi6Wbd;session_01BnjUbMsu3h1kBTY93tgKkc;session_01UxBFa478fRuzJqRR81QHyt	claude	65	2026-11-28	2026-12-06	7	cu
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MECHANISMS.md`:77**
  ```
  - Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/formal_system_mapping/00_MAPPING.md`:200**
  ```
  כאשר `θ` היא העתקת הבסיס `θ(φ, Δ) = (φ + Δ mod 7, ·)` — **מאומתת בזהות על כל 1,748 הקשתות** — ו-`T_b` הוא הסיב.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/formal_system_mapping/00_MAPPING.md`:648**
  ```
  > **הבסיס:** `𝓑 = ℤ/7 × T`, גרופואיד הפעולה של `(ℤ,+)` על `ℤ/7`, עם העתקת הבסיס `θ(φ,Δ) = φ + Δ (mod 7)` — מאומתת בזהות על כל 1,748 הקשתות.
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:118**
  ```
  CL-F007	coverage_ledger.tsv (all units, status as written)	Mor:modest-cray-17n6ig:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/coverage_ledger.tsv ← 00_MAPPING §6.1–6.4	מאגר	(none written)	סיווג: מערכת דינמית בדידה דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת; T_n ≠ T — החוק תלוי בפאזה ובמרווח; x_{n+1}=T(x_n,u_n), u_n=(φ_n,Δ_{n+1}); Θ(b,x)=(θ(b),T_b(x)
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:6054**
  ```
  RG-U04984	registry_enriched.tsv [C_report] (auto-extracted unit)	MATH_REPORT:15 blob 6d9a047213a7	(none on line)	(none written)	**הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001).	-
  ```
- **[Mor] `Kiki2/tree/out/content/7e9076db72d9.txt`:15705**
  ```
  LG-F007	LEDGER_units_by_law.tsv (secondary catalog)	Mor/fix-dynamic-system-state-1749 coverage_ledger.tsv ← 00_MAPPING §6.1–6.4	ידוע | laws: ח1,ח6,ח7	(none written)	סיווג: מערכת דינמית בדידה דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת; T_n ≠ T — החוק תלוי בפאזה ובמרווח; x_{n+1}=T(x_n,u_n), u_n=(φ_n,Δ_{n+1}); Θ(b,x)=(θ(b),T_b(x)), θ(φ,Δ)=φ+Δ mod 7; מתמר Mealy דטרמיניסטי ::
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent1_positive_findings/AGENT1_POSITIVE_FINDINGS.md`:90**
  ```
  - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__statistical-order-file-y5yu17/files/LEDGER_units_by_law.tsv`:1111**
  ```
  F007	ידוע	ח1,ח6,ח7	מוסבר: מקבל סיבה מתוך החוק/ים	סיווג: מערכת דינמית בדידה דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת; T_n ≠ T — החוק תלוי בפאזה ובמרווח; x_{n+1}=T(x_n,u_n), u_n=(φ_n,Δ_{n+1}); Θ(b,x)=(θ(b),T_b(x)), θ(φ,Δ)=φ+Δ mod 7; מתמר Mealy דטרמיניסטי	Mor/fix-dynamic-system-state-1749 coverage_ledger.tsv ← 00_MAPPING §6.1–6.4
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/agent1_positive_findings/AGENT1_UNITS_INDEX.tsv`:2**
  ```
  P-001	1. המערכת	SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2	המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג]
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/system_model/coverage_ledger.tsv`:58**
  ```
  F007	יסוד	סיווג: מערכת דינמית בדידה דטרמיניסטית, לא־אוטונומית, בעלת קלט, מכפלה מעוותת; T_n ≠ T — החוק תלוי בפאזה ובמרווח; x_{n+1}=T(x_n,u_n), u_n=(φ_n,Δ_{n+1}); Θ(b,x)=(θ(b),T_b(x)), θ(φ,Δ)=φ+Δ mod 7; מתמר Mealy דטרמיניסטי	מאגר	00_MAPPING §6.1–6.4
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:2189**
  ```
  B	ST-310fe16a139b	1		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:154010	P-001 מוכח כסיווג SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 - **P-001.** המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג] *[SM §0–§1; ‏MAP §II
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:2190**
  ```
  B	ST-7855c3eb6bb6	8		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:154010	P-001 מוכח כסיווג SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 - **P-001.** המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג] *[SM §0–§1; ‏MAP §II
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:2191**
  ```
  B	ST-2fb18f7fc329	12		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:154010	P-001 מוכח כסיווג SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 - **P-001.** המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג] *[SM §0–§1; ‏MAP §I
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:2216**
  ```
  B	ST-40cb1a205684	1		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:154092	P-001 1. המערכת SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג]
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:2217**
  ```
  B	ST-15fc9efffd7f	8		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:154092	P-001 1. המערכת SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג]
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/formulas14/bundle/formulas14_bundle.tar.gz ! formulas14/ACCOUNTING.tsv`:2218**
  ```
  B	ST-06e27fc176d7	12		לא נמצא		UNSCOPED	raw/strong_defs.tsv.gz:154092	P-001 1. המערכת SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג]
  ```
- **[Mor] `archive/unmerged_commits/mor/claude__charming-lamport-c9gm0d/0028-Add-deterministic-functions-formulas-catalog-from-tr.patch`:240**
  ```
  +DD03	Θ(b,x) — מכפלה משופעת	פונקציה דטרמיניסטית	Θ(b, x) = (θ(b), T_b(x)) על 𝓑 × 𝒟	b, x, θ, T_b	אסימון	Θ: Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	MEA-528b076e	UNSCOPED [ללא אוכלוסייה (הגדרה)]	0	[MEA-528b076e] - Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = φ + Δ mod 7. @ Mor:Titi:branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/system_model/MY_SYSTEM_FOUNDATION_PRINCIPLES_MEC
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/inputs/truth_v2_all.zip!truth_v2/INVENTORY.tsv`:400**
  ```
  399	MEA-528b076e	MEA	Θ :: Th.skew :: Θ(b,x) = (θ(b), T_b(x)) מכפלה משופעת על 𝓑×𝒟	G5	אסימון	לא נמצא		כן	raw/curated_meanings.tsv:403		נכלל	משמעות נספרת בשכבה המאומתת (308 שורות ב-61 קבצים); כלל תווית default-token. שם המשמעות הוא ניסוח של המבקר הקודם, לא ציטוט; הציטוט המילולי בעמודה verbatim_quote	מתועד בקובץ	טרם אומת (שלב 2 לא בוצע; ממתין לאישורך)		- Θ(b, x) = (θ(b), T_b(x)), כ
  ```
- **[Mor] `archive/mor/claude__charming-lamport-c9gm0d/reports/formula_truth_14/formula_truth_14.zip ! formula_truth_14/inputs/truth_v2_all.zip!truth_v2/INVENTORY.tsv`:429**
  ```
  428	MEA-c71d260d	MEA	θ :: th.base :: θ(b) רכיב הבסיס במכפלה משופעת	G1	אסימון	לא נמצא		כן	raw/curated_meanings.tsv:430		נכלל	משמעות נספרת בשכבה המאומתת (316 שורות ב-65 קבצים); כלל תווית default-token. שם המשמעות הוא ניסוח של המבקר הקודם, לא ציטוט; הציטוט המילולי בעמודה verbatim_quote	מתועד בקובץ	טרם אומת (שלב 2 לא בוצע; ממתין לאישורך)		- Θ(b, x) = (θ(b), T_b(x)), כאשר θ(φ, Δ) = 
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:154010**
  ```
  token	u_n	prefix	(φ_n, Δ_n+1)	P-001 מוכח כסיווג SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 - **P-001.** המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג] *[SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2]*	2b9ef65bb65bc08b7941e
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:154092**
  ```
  token	u_n	prefix	(φ_n, Δ_n+1)	P-001 1. המערכת SM §0–§1; ‏MAP §II.1.3; ‏MYS §2.2 המערכת מסווגת כמערכת דינמית בדידה, דטרמיניסטית, לא־אוטונומית ובעלת קלט, בצורת **מכפלה מעוותת**: - `X_{n+1} = T(X_n, u_n)`, כאשר `u_n = (φ_n, Δ_{n+1})`; - `Θ(b, x) = (θ(b), T_b(x))`, כאשר `θ(φ, Δ) = φ + Δ mod 7`. [מוכח כסיווג]	cce663904167f7c8be8f59ae5b7a55043fd6f230	2	Mor:Titi:branch_docs/Mor99/Titi
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:156474**
  ```
  token	θ	prefix	העתקת הבסיס `θ(φ, Δ) = (φ + Δ mod 7, ·)` — **מאומתת בזהות על כל 1,748 הקשתות** — ו-`T_b` הוא הסיב.	כאשר `θ` היא העתקת הבסיס `θ(φ, Δ) = (φ + Δ mod 7, ·)` — **מאומתת בזהות על כל 1,748 הקשתות** — ו-`T_b` הוא הסיב.	5c0663d0230657ec3a47b51938f933c3fbe12f68	200	Mor:@:branch_docs/Mor/github-documentation-system-pm8w4q/formal_system_mapping/מיפוי_פורמלי.zip :: 00_MAPPING
  ```
- **[Mor] `Kiki2/tree/export/tree_export.zip ! tree.json`:1994**
  ```
  "text": "סיווג: \"מערכת דינמית בדידה דטרמיניסטית, לא-אוטונומית, בעלת קלט, בצורת מכפלה מעוותת\", ושקולה ל\"מתמר Mealy דטרמיניסטי\". הצורה: ‏Θ(b, x) = (θ(b), T_b(x)), ו-θ(φ, Δ) = φ + Δ mod 7 בצורה סגורה, ‏1,748/1,748. מה שטרם נוסח הוא רק הצורה הסגורה של רכיב ה-x של T: \"קיומה וחד-ערכיותה אינם בספק\"",
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/dump2.txt`:732**
  ```
  2  claud prefix    העתקת הבסיס `θ(φ, Δ) = (φ + Δ mod 7, ·)` — **מאומתת בזהות על כל 1,748 הקשתות** — ו-`T_b` הוא �
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:16975**
  ```
  token	θ	1	העתקת הבסיס `θ(φ, Δ) = (φ + Δ mod 7, ·)` — **מאומתת בזהות על כל 1,748 הקשתות** — ו-`T_b` הוא הסיב.	prefix	כאשר `θ` היא העתקת הבסיס `θ(φ, Δ) = (φ + Δ mod 7, ·)` — **מאומתת בזהות על כל 1,748 הקשתות** — ו-`T_b` הוא הסיב.	Mor:@:branch_docs/Mor/github-documentation-system-pm8w4q/formal_system_mapping/מיפוי_פורמלי.zip :: 00_MAPPING.md	200			claude	2
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:311**
  ```
  skew_product	Mor	c75448a69a44	Kiki2/tree/out/content/4b82e5b0133a.txt	6056	RG-U04984 registry_enriched.tsv [C_report] (auto-extracted unit) MATH_REPORT:15 blob 6d9a047213a7 (none on line) (none written) **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001). -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:1186**
  ```
  skew_product	Mor	30c79df90011	Kiki2/tree/out/content/c3fa7cb4c2b0.txt	6056	RG-U04984 registry_enriched.tsv [C_report] (auto-extracted unit) MATH_REPORT:15 blob 6d9a047213a7 (none on line) (none written) **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001). -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:3755**
  ```
  skew_product	Mor	a27be0b2bd27	Kiki2/tree/out/content/8df7f8163ed8.txt	6064	RG-U04984 registry_enriched.tsv [C_report] (auto-extracted unit) MATH_REPORT:15 blob 6d9a047213a7 (none on line) (none written) **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001). -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:5220**
  ```
  skew_product	Mor	fc0ca9933170	Kiki2/tree/out/content/a8d004ce97e2.txt	6056	RG-U04984 registry_enriched.tsv [C_report] (auto-extracted unit) MATH_REPORT:15 blob 6d9a047213a7 (none on line) (none written) **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001). -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:5979**
  ```
  skew_product	Mor	ef34586f8bc1	Kiki2/tree/out/content/36cae06f14e5.txt	6056	RG-U04984 registry_enriched.tsv [C_report] (auto-extracted unit) MATH_REPORT:15 blob 6d9a047213a7 (none on line) (none written) **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001). -
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8798**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	45797	- `Mor:claude/modest-cray-17n6ig:branch_reports/1_three-agents/MATH_REPORT.md (+2 copies):15` — **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001).
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8804**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	46103	- `Mor:claude/modest-cray-17n6ig:branch_reports/1_three-agents/MATH_REPORT.md (+2 copies):15` — **הגדרה 5 (המערכת כמכפלה מעוותת).** ‏`X_{n+1} = T(X_n, u_n)`, ‏`u_n = (φ_n, Δ_{n+1})`, ‏`Θ(b, x) = (θ(b), T_b(x))`, ‏`θ(φ, Δ) = φ + Δ mod 7` (P-001).
  ```


---

## סעיף 16 — Extended State Space

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `B x X` | 106 | 200 |  |
| `|X| = |B| x |F|` | 45 | 147 |  |
| `U x Omega x M` | 0 | 0 | אפס |
| `1139144160` | 100 | 3042 |  |

### `1139144160` — 50 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/_history/dc583de69704_system_identity_package.zip ! package/system_identity/identity_summary.json`:24**
  ```
  "X": 1139144160,
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:21**
  ```
  | מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:78**
  ```
  U00077	G4_claims	C_report	01191de69712	78	T	G4-062	0	[7]	1,749 S11	G00077	| G4-062 | DDS | מדד | f(A)⊆A — admissible set (גדלים) | 𝓑, 𝓕=(31Δ_6∩ℤ^7)×[7], 𝒳=𝓑⋉𝓕 | \\|𝓑\\|=70 (22 תאים מאוכלסים); \\|𝓕\\|=16,273,488 (1,749 = 1.075·10⁻⁴); \\|𝒳\\|=1,139,144,160 (1.535·10⁻⁶); H={2,3,4,5,7,9,11,21,33,39} | הוכח | VERIFIED | S11/K=36,7 | primary | Mor:claude/upbeat-brown-osjnq5:system_id
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/IDENTITY_SKEW.md`:25**
  ```
  - **המרחב הכולל:** 𝓧 = 𝓑 ⋉ 𝓕. כקבוצה זו פשוט המכפלה 𝓑 × 𝓕, בגודל 1,139,144,160. ההטיה, כלומר העובדה שהבסיס קובע מה קורה בסיב, נמצאת בדינמיקה:
  ```
- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:43**
  ```
  | ‏`|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22` ו-`|F| = 16273488 ; |X| = |B| x |F| = 1139144160` | [פ] A7 שורות 11–12 |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-29xco7/files/domain_filter_documentation/agents/G4_claims.md`:78**
  ```
  | G4-062 | DDS | מדד | f(A)⊆A — admissible set (גדלים) | 𝓑, 𝓕=(31Δ_6∩ℤ^7)×[7], 𝒳=𝓑⋉𝓕 | \|𝓑\|=70 (22 תאים מאוכלסים); \|𝓕\|=16,273,488 (1,749 = 1.075·10⁻⁴); \|𝒳\|=1,139,144,160 (1.535·10⁻⁶); H={2,3,4,5,7,9,11,21,33,39} | הוכח | VERIFIED | S11/K=36,7 | primary | Mor:claude/upbeat-brown-osjnq5:system_identity/REPORT.md:36,40-44 | 2026-11-20 |
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:6163**
  ```
  P1-006162	DS-K1	DS	בדיקה	role,symbol	התאמה מלאה	             evidence: core elements 2245 of 4558 ⏎ H15b  FALSE | the core K = {(Tue,3),(Sat,4)} is an attractor: forward-invariant under the native transitions [SYS] ⏎              evidence: transitions from K: 1640 ; leaving K: 243 ⏎ H15c  TRUE  | the 4,558 points are less than 0.01% of |X| = |31*Delta_6| x 7 x 7 x 10 = 11391441
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:6164**
  ```
  P1-006163	PG-M5	PG	מדד	term	התאמה מלאה	H15c  TRUE  | the 4,558 points are less than 0.01% of |X| = |31*Delta_6| x 7 x 7 x 10 = 1139144160 ⏎              evidence: fraction 0.00000400 ⏎ H16   TRUE  | (s,C) maps one-to-one to a lattice point of 36*Delta_7 together with a position label (merge of x and C) [SYS] ⏎              evidence: 8 parts >= 0 with sum 36 on all: True ; exact
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:6256**
  ```
  P1-006255	DS-K1	DS	בדיקה	role,symbol	התאמה מלאה	             evidence: core elements 2245 of 4558 ⏎ H15b  FALSE | the core K = {(Tue,3),(Sat,4)} is an attractor: forward-invariant under the native transitions [SYS] ⏎              evidence: transitions from K: 1640 ; leaving K: 243 ⏎ H15c  TRUE  | the 4,558 points are less than 0.01% of |X| = |31*Delta_6| x 7 x 7 x 10 = 11391441
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:6257**
  ```
  P1-006256	PG-M5	PG	מדד	term	התאמה מלאה	H15c  TRUE  | the 4,558 points are less than 0.01% of |X| = |31*Delta_6| x 7 x 7 x 10 = 1139144160 ⏎              evidence: fraction 0.00000400 ⏎ H16   TRUE  | (s,C) maps one-to-one to a lattice point of 36*Delta_7 together with a position label (merge of x and C) [SYS] ⏎              evidence: 8 parts >= 0 with sum 36 on all: True ; exact
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9366**
  ```
  P1-009365	PG-M5	PG	מדד	term	התאמה מלאה	| \|𝓑\| = \|ℤ/7 × T\| | 70 | ⏎ | \|𝒳\| = \|𝓑\| · \|𝓕\| | 1,139,144,160 | ⏎ | Lattice points with exactly k zeros: C(7,k)·C(30,6−k), k = 0..6 | 593,775 · 997,542 · 575,505 · 142,100 · 15,225 · 630 · 7 | ⏎  ⏎ (output 10 §1–2)	system_identity/FACTS_MAP.md:33	claude/upbeat-brown-osjnq5	Mor	2026-11-20	1	Mor:claude/upbeat-brown-osjnq5|system_ide
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9402**
  ```
  P1-009401	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9403**
  ```
  P1-009402	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	distinct X_t: 1749 | distinct (s_t,C_t): 1749 | distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness ⏎  ⏎ ======================================
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9417**
  ```
  P1-009416	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9418**
  ```
  P1-009417	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	distinct X_t: 1749 | distinct (s_t,C_t): 1749 | distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness ⏎  ⏎ ======================================
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9428**
  ```
  P1-009427	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9429**
  ```
  P1-009428	DS-C4	DS	חישוב	term	התאמה מילולית בלבד	distinct X_t: 1749 | distinct (s_t,C_t): 1749 | distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 1748 edges, in/out-degree max 1, b0 = 1, b1 = 0 (a simple path) — follows from distinctness ⏎  ⏎ ======================================
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A5_p2b01_labeled.tsv`:53**
  ```
  P2-005731	כיסוי הזהות: 1,749 מצבים X_t שונים, וגם (s, C) לבד ו-s לבד; מילוי 1,749 / 1,139,144,160 = 1.535×10⁻⁶ של 𝒳 ו-1.075×10⁻⁴ של 𝓕; δs כפונקציה של (r, C_{t−1}): 21 קבוצות, 0 חד-ערכיות; של (r, C, C′): 141 קבוצות, 9 צעדים בלי סתירה; של (r, C, C′, φ, h): 321 קבוצות, 116 צעדים בלי סתירה.	אובייקט אחר: X_t = (s, C, φ, h) (בסיס 𝓑, סיב 𝓕, מרחב כולל 𝒳); K=לא מצוין; abc כלול: כן; אוכל
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1228**
  ```
  P1-009401	CO-K3	CO	בדיקה	התאמה מלאה	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אוב
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1229**
  ```
  P1-009416	CO-K3	CO	בדיקה	התאמה מלאה	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אוב
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:1230**
  ```
  P1-009427	CO-K3	CO	בדיקה	התאמה מלאה	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אוב
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:3970**
  ```
  P2-005731	DS-C1	DS	חישוב	התאמה מלאה	כיסוי הזהות: 1,749 מצבים X_t שונים, וגם (s, C) לבד ו-s לבד; מילוי 1,749 / 1,139,144,160 = 1.535×10⁻⁶ של 𝒳 ו-1.075×10⁻⁴ של 𝓕; δs כפונקציה של (r, C_{t−1}): 21 קבוצות, 0 חד-ערכיות; של (r, C, C′): 141 קבוצות, 9 צעדים בלי סתירה; של (r, C, C′, φ, h): 321 קבוצות, 116 צעדים בלי סתירה.	אובייקט אחר: X_t = (s, C, φ, h) (בסיס 𝓑, סיב 𝓕, מרחב כולל 𝒳); K=לא
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4044**
  ```
  P2-014847	DS-C1	DS	חישוב	התאמה מלאה	‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים; תאי בסיס מאוכלסים (φ, h): 22 מתוך 70.	אובייקט אחר: מילת המשטרים ומילת הבסיס על 𝓑=ℤ/7×H (φ,h) כתת-הזזה; K=7; abc כלול: לא; אוכלוסייה: S11 (1,749 נקודות
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4049**
  ```
  P2-014872	DS-C1	DS	חישוב	התאמה מלאה	‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים; תאי בסיס מאוכלסים (φ, h): 22 מתוך 70.	אובייקט אחר: מילת המשטרים ומילת הבסיס על 𝓑=ℤ/7×H (φ,h) כתת-הזזה; K=7; abc כלול: לא; אוכלוסייה: S11 (1,749 נקודות
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4054**
  ```
  P2-014891	DS-C1	DS	חישוב	התאמה מלאה	‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים; תאי בסיס מאוכלסים (φ, h): 22 מתוך 70.	אובייקט אחר: מילת המשטרים ומילת הבסיס על 𝓑=ℤ/7×H (φ,h) כתת-הזזה; K=7; abc כלול: לא; אוכלוסייה: S11 (1,749 נקודות
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4751**
  ```
  P1-009402	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices, 174
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4752**
  ```
  P1-009417	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	Valid	distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory graph: 1749 vertices
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:4753**
  ```
  P1-009428	DS-C4	DS	חישוב	התאמה מילולית בלבד		אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	11 is a reduced test run	distinct X_t: 1749 ∣ distinct (s_t,C_t): 1749 ∣ distinct s_t: 1749 of 1749 ⏎ fill ratio of X: 1749 / 1139144160 = 1.535e-06 ;  of F: 1749 / 16273488 = 1.075e-04 ⏎ trajectory g
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10255**
  ```
  P1-006163	PG-M5	PG	מדד	התאמה מלאה	H16: ‏(s, C) מתאים חד-חד-ערכית לנקודת שריג של 36·Δ_7 יחד עם תווית מיקום [SYS] – אמת; עדות: 8 חלקים ≥ 0 עם סכום 36 בכולם, החזרה מדויקת, חד-חד-ערכיות, והנקודה הממוזגת לבדה חד-חד-ערכית.	S1–S11	קיים ומוכח/מאומת	TRUE	H15c  TRUE  ∣ the 4,558 points are less than 0.01% of ∣X∣ = ∣31*Delta_6∣ x 7 x 7 x 10 = 1139144160 ⏎              evidence: fraction 0
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10263**
  ```
  P1-006256	PG-M5	PG	מדד	התאמה מלאה	H16: ‏(s, C) מתאים חד-חד-ערכית לנקודת שריג של 36·Δ_7 יחד עם תווית מיקום [SYS] – אמת; עדות: 8 חלקים ≥ 0 עם סכום 36 בכולם, החזרה מדויקת, חד-חד-ערכיות, והנקודה הממוזגת לבדה חד-חד-ערכית.	S1–S11	קיים ומוכח/מאומת	TRUE	H15c  TRUE  ∣ the 4,558 points are less than 0.01% of ∣X∣ = ∣31*Delta_6∣ x 7 x 7 x 10 = 1139144160 ⏎              evidence: fraction 0
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10352**
  ```
  P1-009365	PG-M5	PG	מדד	התאמה מלאה	סעיף B, המרחבים: ‏∣𝓑∣ = ∣ℤ/7 × T∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160; מספר נקודות הסריג של 31Δ₆ עם בדיוק k אפסים הוא C(7,k)·C(30,6−k), ‏k = 0..6: ‏593,775 · 997,542 · 575,505 · 142,100 · 15,225 · 630 · 7.	אובייקט אחר: 31·Δ_6 ∩ ℤ⁷ (נקודות הסריג של s בלבד); K=7; abc כלול: לא; אוכלוסייה: כל 2,324,784 נקודות הסריג, מול ענן S11 (1,749)	קיים ומוכח/
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10488**
  ```
  P2-014761	PG-M5	PG	מדד	התאמה מלאה	טבלת המרחבים: ‏𝓑 = ℤ/7 × H, גודל 70, מאוכלסים 22; ‏𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); ‏𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת	[10:§1]	∣---∣---∣---∣---∣---∣ 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10497**
  ```
  P2-014786	PG-M5	PG	מדד	התאמה מלאה	טבלת המרחבים: בסיס 𝓑 = ℤ/7 × H, גודל 70, ‏22 תאים מאוכלסים; סיב 𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); כולל 𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶).	אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות)	קיים ומוכח/מאומת		∣---∣---∣---
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10503**
  ```
  P2-014846	PG-M5	PG	מדד	התאמה מלאה	T = H = קבוצת הצעדים שנצפו: {2, 3, 4, 5, 7, 9, 11, 21, 33, 39}, ‏∣H∣ = 10; כל s_t ≥ 0 עם סכום 31: מתקיים; C ∈ 1..7: מתקיים; ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימי
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10505**
  ```
  P2-014871	PG-M5	PG	מדד	התאמה מלאה	T = H = קבוצת הצעדים שנצפו: {2, 3, 4, 5, 7, 9, 11, 21, 33, 39}, ‏∣H∣ = 10; כל s_t ≥ 0 עם סכום 31: מתקיים; C ∈ 1..7: מתקיים; ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימי
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/registry_interim.tsv`:10507**
  ```
  P2-014890	PG-M5	PG	מדד	התאמה מלאה	T = H = קבוצת הצעדים שנצפו: {2, 3, 4, 5, 7, 9, 11, 21, 33, 39}, ‏∣H∣ = 10; כל s_t ≥ 0 עם סכום 31: מתקיים; C ∈ 1..7: מתקיים; ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימי
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:579**
  ```
  | CO-K3 | (1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏∣H∣=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣(31Δ₆ ∩ ℤ⁷)×[7]∣ = 16,273,488. (4) ‏∣𝓑∣ = ∣ℤ/7×H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים. | אובייקט אחר: X_t=(s_t,C_t,φ
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:1211**
  ```
  | DS-C1 | כיסוי הזהות: 1,749 מצבים X_t שונים, וגם (s, C) לבד ו-s לבד; מילוי 1,749 / 1,139,144,160 = 1.535×10⁻⁶ של 𝒳 ו-1.075×10⁻⁴ של 𝓕; δs כפונקציה של (r, C_{t−1}): 21 קבוצות, 0 חד-ערכיות; של (r, C, C′): 141 קבוצות, 9 צעדים בלי סתירה; של (r, C, C′, φ, h): 321 קבוצות, 116 צעדים בלי סתירה. | אובייקט אחר: X_t = (s, C, φ, h) (בסיס 𝓑, סיב 𝓕, מרחב כולל 𝒳); K=לא מצוין; abc כלול: כן; או
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:1328**
  ```
  | DS-C1 | ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים; תאי בסיס מאוכלסים (φ, h): 22 מתוך 70. | אובייקט אחר: מילת המשטרים ומילת הבסיס על 𝓑=ℤ/7×H (φ,h) כתת-הזזה; K=7; abc כלול: לא; אוכלוסייה: S11 (1,749 נקודות, 1,748 צעדים) | קיים ומ
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2785**
  ```
  | PG-M5 | סעיף B, המרחבים: ‏∣𝓑∣ = ∣ℤ/7 × T∣ = 70; ‏∣𝒳∣ = ∣𝓑∣·∣𝓕∣ = 1,139,144,160; מספר נקודות הסריג של 31Δ₆ עם בדיוק k אפסים הוא C(7,k)·C(30,6−k), ‏k = 0..6: ‏593,775 · 997,542 · 575,505 · 142,100 · 15,225 · 630 · 7. | אובייקט אחר: 31·Δ_6 ∩ ℤ⁷ (נקודות הסריג של s בלבד); K=7; abc כלול: לא; אוכלוסייה: כל 2,324,784 נקודות הסריג, מול ענן S11 (1,749) | קיים ומוכח/מאומת | system_ident
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2789**
  ```
  | PG-M5 | טבלת המרחבים: ‏𝓑 = ℤ/7 × H, גודל 70, מאוכלסים 22; ‏𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); ‏𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיים ומוכח/מאומת | system_identity/META_COGNITION.md:56 | claude/up
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2796**
  ```
  | PG-M5 | טבלת המרחבים: בסיס 𝓑 = ℤ/7 × H, גודל 70, ‏22 תאים מאוכלסים; סיב 𝓕 = (31Δ₆ ∩ ℤ⁷) × [7], גודל 16,273,488, מאוכלסים 1,749 (1.075·10⁻⁴); כולל 𝒳 = 𝓑 ⋉ 𝓕, גודל 1,139,144,160, מאוכלסים 1,749 (1.535·10⁻⁶). | אובייקט אחר: X_t=(s_t,C_t,φ_t,h_t) ∈ 𝒳=𝓑×𝓕, 𝓕=31Δ_6×{1..7}, 𝓑=ℤ/7×H; K=7; abc כלול: כן; אוכלוסייה: S11 (1,749 נקודות) | קיים ומוכח/מאומת | system_identity/REPORT.md:43 | 
  ```
- **[Mor99] `Titi/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/agent2_scratch/interim/interim_report/04_other_objects.md`:2807**
  ```
  | PG-M5 | T = H = קבוצת הצעדים שנצפו: {2, 3, 4, 5, 7, 9, 11, 21, 33, 39}, ‏∣H∣ = 10; כל s_t ≥ 0 עם סכום 31: מתקיים; C ∈ 1..7: מתקיים; ‏∣31Δ₆ ∩ ℤ⁷∣ = C(37,6) = 2,324,784; ‏∣𝓕∣ = ∣31Δ₆ ∩ ℤ⁷ × [7]∣ = 16,273,488; ‏∣𝓑∣ = ∣ℤ/7 × H∣ = 70; ‏∣𝒳∣ = ∣𝓑∣ × ∣𝓕∣ = 1,139,144,160; חוק הבסיס d_t = d_{t−1} + h_t ו-φ_t ≡ φ_{t−1} + h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים. | אובייקט אחר: X_t=(
  ```
- **[Mor] `corpus/recovered/Mor/_history/edec7572d5f2_s11_alphabet_package.zip ! s11_alphabet/V1_verdicts_output.txt`:42**
  ```
  H15c  TRUE  | the 4,558 points are less than 0.01% of |X| = |31*Delta_6| x 7 x 7 x 10 = 1139144160
  ```
- **[Mor] `pop/upbeat-brown-osjnq5/system_identity/META_COGNITION.md`:57**
  ```
  | ‏𝒳 | ‏𝓑 ⋉ 𝓕 | 1,139,144,160 | 1,749 (1.535·10⁻⁶) | `[10:§1]` |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__admiring-babbage-6frgmj/files/master_synthesis/05_S11_FILE_COVERAGE.md`:159**
  ```
  | הזהות | `identity_log.txt`, ‏`package/outputs/10_identity.txt`, ‏`11_identity_stubbed_section7_test.txt`, ‏`identity_summary.json` | ‏1,749 X_t שונים, וגם (s, C) לבד ו־s לבד. מילוי: ‏1,749 / 1,139,144,160 = 1.535×10⁻⁶ של 𝒳, ו־1.075×10⁻⁴ של 𝓕. צעדים לפי משטר שבועי: {1: 1,283, 2: 346, 3: 119}. ‏δs כפונקציה של (r, C_{t−1}): ‏21 קבוצות, 0 חד־ערכיות, עד 19 ערכי δs בקבוצה אחת. של (
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_b01_labeled.tsv`:35**
  ```
  P1-009365	סעיף B, המרחבים: ‏|𝓑| = |ℤ/7 × T| = 70; ‏|𝒳| = |𝓑|·|𝓕| = 1,139,144,160; מספר נקודות הסריג של 31Δ₆ עם בדיוק k אפסים הוא C(7,k)·C(30,6−k), ‏k = 0..6: ‏593,775 · 997,542 · 575,505 · 142,100 · 15,225 · 630 · 7.	אובייקט אחר: 31·Δ_6 ∩ ℤ⁷ (נקודות הסריג של s בלבד); K=7; abc כלול: לא; אוכלוסייה: כל 2,324,784 נקודות הסריג, מול ענן S11 (1,749)	קיים ומוכח/מאומת
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_b01_labeled.tsv`:71**
  ```
  P1-009401	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏|H|=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏|31Δ₆ ∩ ℤ⁷| = C(37,6) = 2,324,784; ‏|𝓕| = |(31Δ₆ ∩ ℤ⁷)×[7]| = 16,273,488. (4) ‏|𝓑| = |ℤ/7×H| = 70; ‏|𝒳| = |𝓑|·|𝓕| = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אובייקט אחר: X_t=(s_t,C_t,φ_t
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_b01_labeled.tsv`:86**
  ```
  P1-009416	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏|H|=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏|31Δ₆ ∩ ℤ⁷| = C(37,6) = 2,324,784; ‏|𝓕| = |(31Δ₆ ∩ ℤ⁷)×[7]| = 16,273,488. (4) ‏|𝓑| = |ℤ/7×H| = 70; ‏|𝒳| = |𝓑|·|𝓕| = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אובייקט אחר: X_t=(s_t,C_t,φ_t
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/out/A4_b01_labeled.tsv`:97**
  ```
  P1-009427	(1) H=T היא קבוצת הצעדים הנצפים {2,3,4,5,7,9,11,21,33,39}, ‏|H|=10. (2) לכל t: s_t ≥ 0 ו-Σs_t=31; ‏C ∈ {1..7}. (3) ‏|31Δ₆ ∩ ℤ⁷| = C(37,6) = 2,324,784; ‏|𝓕| = |(31Δ₆ ∩ ℤ⁷)×[7]| = 16,273,488. (4) ‏|𝓑| = |ℤ/7×H| = 70; ‏|𝒳| = |𝓑|·|𝓕| = 1,139,144,160. (5) חוק הבסיס d_t = d_{t−1}+h_t ו-φ_t ≡ φ_{t−1}+h_t (mod 7) מתקיים בכל 1,748 הצעדים הפנימיים.	אובייקט אחר: X_t=(s_t,C_t,φ_t
  ```

### `B x X` — 1 שורות ייחודיות

- **[Mor99] `angel33/limit/out/qa/S6/chunk053.csv.gz`:2056**
  ```
  bXx��N\
  ```

### `|X| = |B| x |F|` — 42 שורות ייחודיות

- **[Mor] `Kiki2/החרגות לא ברור/CLAUDE_MACHINE_CONDITIONS.md`:43**
  ```
  | ‏`|B| = |Z/7| x |T| = 7 x 10 = 70 ; occupied base points: 22` ו-`|F| = 16273488 ; |X| = |B| x |F| = 1139144160` | [פ] A7 שורות 11–12 |
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9382**
  ```
  P1-009381	CO-K3	CO	בדיקה	symbol	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	sy
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9402**
  ```
  P1-009401	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9417**
  ```
  P1-009416	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass1.tsv.gz ! gunzip`:9428**
  ```
  P1-009427	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor] `corpus/recovered/Mor/_history/41e404d843da_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product.py`:41**
  ```
  print("|F| = |31*Delta_6| x 7 = %d x 7 = %d ; |X| = |B| x |F| = %d" % (nD, 7 * nD, 7 * len(T) * 7 * nD))
  ```
- **[Mor] `corpus/recovered/Mor/_history/6b17ad37655c_s11_alphabet_package.zip ! s11_alphabet/A7_skew_product_output.txt`:10**
  ```
  |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14813**
  ```
  P2-014812	CO-K3	CO	בדיקה	symbol	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	sy
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14814**
  ```
  P2-014813	PG-M5	PG	מדד	term	התאמה מלאה	assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t	system
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14815**
  ```
  P2-014814	DS-C1	DS	חישוב	term	התאמה מלאה	P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:", ⏎   bool(
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14816**
  ```
  P2-014815	DS-C1	DS	חישוב	term	התאמה מלאה	P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all", n - 1, "internal steps:", ⏎   bool(((d[1:] - d[:-1]) == h[1:]).all() and ((phi[:-1] + h[1:]) % 7 == phi[1:]).all()))
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14846**
  ```
  P2-014845	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14847**
  ```
  P2-014846	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14848**
  ```
  P2-014847	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/identit
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14871**
  ```
  P2-014870	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14872**
  ```
  P2-014871	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14873**
  ```
  P2-014872	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/package
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14890**
  ```
  P2-014889	CO-K3	CO	בדיקה	symbol	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 inter
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14891**
  ```
  P2-014890	PG-M5	PG	מדד	term	התאמה מלאה	T = H = set of observed steps: [2, 3, 4, 5, 7, 9, 11, 21, 33, 39] | |H| = 10 ⏎ all s_t >= 0, sum 31: True | C in 1..7: True ⏎ |31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal 
  ```
- **[Mor99] `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/round3/registry_raw_pass2.tsv.gz ! gunzip`:14892**
  ```
  P2-014891	DS-C1	DS	חישוב	term	התאמה מלאה	|31Δ6 ∩ Z^7| = C(37,6) = 2324784 | |F| = |31Δ6 ∩ Z^7 x [7]| = 16273488 ⏎ |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160 ⏎ base law d_t = d_{t-1}+h_t and phi_t ≡ phi_{t-1}+h_t (mod 7) holds on all 1748 internal steps: True ⏎ occupied base cells (phi,h): 22 of 70 ⏎ h     2    3    4   5   7   9   11  21  33  39	system_identity/package
  ```
- **[Mor] `corpus/recovered/Mor/_history/dc583de69704_system_identity_package.zip ! package/code/10_identity.py`:71**
  ```
  P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX)
  ```
- **[Mor] `corpus/recovered/Mor/_history/e0547752f494_system_identity_package.zip ! package/outputs/11_identity_stubbed_section7_test.txt`:37**
  ```
  |B| = |Z/7 x H| = 70 | |X| = |B| x |F| = 1139144160
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:144466**
  ```
  token	F	table:c0	31*Delta_6	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	4fb7ef97b62ca1d897a972b7fadf0667899a58b3	12	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt	2026-11-21..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt	claude	3
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:144467**
  ```
  token	F	table:c0	31*Delta_6	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	ae21e1bd252dc437a58c4c6659c632eb984c3488	10	Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_product_output.txt	2026-11-20..2026-12-03	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiB
  ```
- **[Mor] `archive/mor/titi2/michel/42_639517b/short1/short1_bundle.zip ! short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!gunzip`:144468**
  ```
  token	F	table:c0	31*Delta_6	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	b7dffc7ff5131d1ee0ec99857fe24a349d824a3f	10	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package.zip :: s11_alphabet/A7_skew_product_output.txt	2026-11-20..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxB
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/Beni1/bundle/Beni1_bundle.tar.gz ! Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv`:15614**
  ```
  token	F	1	31*Delta_6	table:c0	|F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160	Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt	12	2026-11-21..2026-12-04	session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxBFa478fRuzJqRR81QHyt	claude	3
  ```
- **[Mor] `machine_core_17/Mor__29xco7/machine/code/time_layer.py`:73**
  ```
  chk("|X| = |B| x |F|", 70 * 16273488, 1139144160)
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:8621**
  ```
  skew_product	Mor	052eab0819c8	archive/mor/claude__upbeat-archimedes-lhx59l/mapping/tokens/ALL_TOKENS.md	39882	- `Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies):12` — |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:10488**
  ```
  skew_product	Mor	d58bef10ef4e	Kiki2/tree/out/content/59bc2243fb04.txt	35440	F Latin letter with sub/superscript (and bare in math context) claude Mor:claude/modest-cray-17n6ig:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt (+2 copies) 12 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:17162**
  ```
  skew_product	Mor	55caa4545446	Kiki2/tree/out/content/c63f672c608c.txt	15614	token F 1 31*Delta_6 table:c0 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt 12 2026-11-21..2026-12-04 session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wbd;session_01UxB
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:58298**
  ```
  skew_product	Mor!x	8105bc14d544	formulas14_inputs_duplicates_27199f9_raw_auto_quotes.tsv	15614	token F 1 31*Delta_6 table:c0 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt 12 2026-11-21..2026-12-04 session_01BnjUbJWhzeS8pcmda1DrPi;session_01BnjUbLbajrXExtiBTi6Wb
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:59533**
  ```
  skew_product	mor99!x	315ecab1ee35	gunz	9382	P1-009381 CO-K3 CO בדיקה symbol התאמה מלאה assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base l
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:60404**
  ```
  skew_product	Mor!x	315ecab1ee35	gunz	9382	P1-009381 CO-K3 CO בדיקה symbol התאמה מלאה assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base l
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:69530**
  ```
  skew_product	Mor!x	36f5956bf6f8	Beni1_inputs_duplicates_27199f9_raw_strong_defs.tsv.gz__gunz	144466	token F table:c0 31*Delta_6 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 4fb7ef97b62ca1d897a972b7fadf0667899a58b3 12 Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt 2026-11-21..2026-12-04 session_01BnjUbJWhze
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:69531**
  ```
  skew_product	Mor!x	36f5956bf6f8	Beni1_inputs_duplicates_27199f9_raw_strong_defs.tsv.gz__gunz	144467	token F table:c0 31*Delta_6 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 ae21e1bd252dc437a58c4c6659c632eb984c3488 10 Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_p
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:69532**
  ```
  skew_product	Mor!x	36f5956bf6f8	Beni1_inputs_duplicates_27199f9_raw_strong_defs.tsv.gz__gunz	144468	token F table:c0 31*Delta_6 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 b7dffc7ff5131d1ee0ec99857fe24a349d824a3f 10 Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package.zip :: s11_alphabet/A7_skew_product_output.txt 20
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:77635**
  ```
  skew_product	Mor!x	390508b28fce	short1_inputs_mapping_duplicates_raw_strong_defs.tsv.gz__gunz	144466	token F table:c0 31*Delta_6 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 4fb7ef97b62ca1d897a972b7fadf0667899a58b3 12 Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt 2026-11-21..2026-12-04 session_01BnjUbJWhz
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:77636**
  ```
  skew_product	Mor!x	390508b28fce	short1_inputs_mapping_duplicates_raw_strong_defs.tsv.gz__gunz	144467	token F table:c0 31*Delta_6 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 ae21e1bd252dc437a58c4c6659c632eb984c3488 10 Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package/s11_alphabet/A7_skew_
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:77637**
  ```
  skew_product	Mor!x	390508b28fce	short1_inputs_mapping_duplicates_raw_strong_defs.tsv.gz__gunz	144468	token F table:c0 31*Delta_6 |F| = |31*Delta_6| x 7 = 2324784 x 7 = 16273488 ; |X| = |B| x |F| = 1139144160 b7dffc7ff5131d1ee0ec99857fe24a349d824a3f 10 Mor:Titi:branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/s11_alphabet_package.zip :: s11_alphabet/A7_skew_product_output.txt 2
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81823**
  ```
  skew_product	Mor!x	546845ccba35	gunz	14813	P2-014812 CO-K3 CO בדיקה symbol התאמה מלאה assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base l
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81824**
  ```
  skew_product	Mor!x	546845ccba35	gunz	14814	P2-014813 PG-M5 PG מדד term התאמה מלאה assert (s >= 0).all() and set(C) <= set(range(1, 8)) ⏎ nF = comb(37, 6) * 7; nB = 7 * len(Hset); nX = nB * nF ⏎ P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:81825**
  ```
  skew_product	Mor!x	546845ccba35	gunz	14815	P2-014814 DS-C1 DS חישוב term התאמה מלאה P("|31Δ6 ∩ Z^7| = C(37,6) =", comb(37, 6), "| |F| = |31Δ6 ∩ Z^7 x [7]| =", nF) ⏎ P("|B| = |Z/7 x H| =", nB, "| |X| = |B| x |F| =", nX) ⏎ # base law (skew-product base): phi_t = phi_{t-1} + h_t mod 7 and d_t = d_{t-1} + h_t ⏎ P("base law d_t = d_{t-1}+h_t and
  ```


---

## סעיף 17 — Admissible Control Signals

| דפוס | בלובים | התאמות | סטטוס |
|---|---|---|---|
| `admissible` | 1157 | 33186 |  |
| `weak-*` | 0 | 0 | אפס |
| `L^infty` | 360 | 4094 |  |
| `compact` | 46 | 78928 |  |

### `L^infty` — 56 שורות ייחודיות

- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:245**
  ```
  +COc-86	co03_catalog_rows.tsv (secondary catalog of quotes; status = cataloger tag; not checked row by row)	C__03_CO.md:119 (CO-M3) ← archive_superseded/geometric_study_v5/4_time_layer.py:102 @claude/simplex-merge-identity-iilny6	קיים ומוכח/מאומת [תיוג המקטלג]; תג במקור: archive_superseded	S11	טבלת המעברים לכל n: h_{n+1}, ‏φ_n, ‏φ_{n+1}, ‏v_n, נורמות L1, ‏L2², ‏L∞ של v_n, ‏(j_n
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:1812**
  ```
  +COc-86	C__03_CO.md:119 (CO-M3)	קיים ומוכח/מאומת [תיוג המקטלג]; תג במקור: archive_superseded	S11	טבלת המעברים לכל n: h_{n+1}, ‏φ_n, ‏φ_{n+1}, ‏v_n, נורמות L1, ‏L2², ‏L∞ של v_n, ‏(j_n, j_{n+1}), ‏ρ, ‏Δ, המחלקות ומרחק השלד; טבלת מצבים (1,749: m_n, פאות הדוקות, ממד, מחלקה, j_n, f_n) וטבלת מעברים (1,748).	archive_superseded/geometric_study_v5/4_time_layer.py:102 @claude/simplex-mer
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/sp/tests.json`:21**
  ```
  "loo": {
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/sp/tests.json`:204**
  ```
  "hard_loo": {
  ```
- **[Mor99] `titi2/angel33/BRIEF_maps2.md`:48**
  ```
  - לבדוק גם עם מטריקות L∞ ו-L₂, ועם הפיצול לפי (h, מחלקה) ולפי (h, φ).
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:52**
  ```
  | B8 העתקות מכווצות (L1, L2, L∞) | [מופרך] | [לא ניתן להכרעה] | [מופרך] | [מופרך] | [מופרך] | [מופרך] | [מופרך] | [מופרך] | [מופרך] | [מופרך] | [מופרך] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:194**
  ```
  ### B8 — העתקות מכווצות (L1, L2, L∞)
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:198**
  ```
  | S1 | 15380937 | — | זוגות מפרים (L1, לפי h): 6670/14196 | L1 23/3; L∞ 11; L2 L^2=307/6 | [מופרך] | [6926, 7143, 6, 46] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:199**
  ```
  | S2 | 15582336 | — | זוגות מפרים (L1, לפי h): 0/1 | L1 45/53; L∞ 4/5; L2 L^2=451/691 | [לא ניתן להכרעה] | [7149, 7150, 53, 45] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:200**
  ```
  | S3 | 15380937 | — | זוגות מפרים (L1, לפי h): 63034/133903 | L1 11; L∞ 15; L2 L^2=220/3 | [מופרך] | [7209, 7401, 4, 44] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:201**
  ```
  | S4 | 18643560 | — | זוגות מפרים (L1, לפי h): 11140/24092 | L1 17/2; L∞ 8; L2 L^2=41 | [מופרך] | [8223, 8417, 4, 34] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:202**
  ```
  | S5 | 26978328 | — | זוגות מפרים (L1, לפי h): 9827/20765 | L1 13/2; L∞ 12; L2 L^2=354/5 | [מופרך] | [8938, 8951, 8, 52] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:203**
  ```
  | S6 | 45379620 | — | זוגות מפרים (L1, לפי h): 3850/8158 | L1 13/2; L∞ 23/2; L2 L^2=127/3 | [מופרך] | [9110, 9140, 8, 52] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:204**
  ```
  | S7 | 85900584 | — | זוגות מפרים (L1, לפי h): 22879/47818 | L1 9; L∞ 23/2; L2 L^2=175/2 | [מופרך] | [9501, 9621, 6, 54] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:205**
  ```
  | S8 | 45379620 | — | זוגות מפרים (L1, לפי h): 16459/34796 | L1 19/3; L∞ 19/2; L2 L^2=445/12 | [מופרך] | [1226, 1312, 6, 38] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:206**
  ```
  | S9 | 13449040 | — | זוגות מפרים (L1, לפי h): 27579/57350 | L1 41/3; L∞ 14; L2 L^2=103 | [מופרך] | [1516, 1638, 3, 41] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:207**
  ```
  | S10 | 18598272 | — | זוגות מפרים (L1, לפי h): 4526/9459 | L1 10; L∞ 8; L2 L^2=62 | [מופרך] | [2082, 2096, 4, 40] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/REPORT_maps3.md`:208**
  ```
  | S11 | 16273488 | — | זוגות מפרים (L1, לפי h): 246882/509039 | L1 35/2; L∞ 22; L2 L^2=129 | [מופרך] | [3128, 3495, 2, 35] |
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:3**
  ```
  "title": "העתקות מכווצות (L1, L2, L∞)",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:9**
  ```
  "control": "L1 23/3; L∞ 11; L2 L^2=307/6",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:22**
  ```
  "control": "L1 45/53; L∞ 4/5; L2 L^2=451/691",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:35**
  ```
  "control": "L1 11; L∞ 15; L2 L^2=220/3",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:48**
  ```
  "control": "L1 17/2; L∞ 8; L2 L^2=41",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:61**
  ```
  "control": "L1 13/2; L∞ 12; L2 L^2=354/5",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:74**
  ```
  "control": "L1 13/2; L∞ 23/2; L2 L^2=127/3",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:87**
  ```
  "control": "L1 9; L∞ 23/2; L2 L^2=175/2",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:100**
  ```
  "control": "L1 19/3; L∞ 19/2; L2 L^2=445/12",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:113**
  ```
  "control": "L1 41/3; L∞ 14; L2 L^2=103",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:126**
  ```
  "control": "L1 10; L∞ 8; L2 L^2=62",
  ```
- **[Mor99] `titi2/angel33/limit/maps3/out/items/B8.json`:139**
  ```
  "control": "L1 35/2; L∞ 22; L2 L^2=129",
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/interim_report/interim_report.zip ! interim_report/01_DS.md`:1375**
  ```
  | טבלת המעברים: n, ‏h_{n+1}, ‏φ_n, ‏φ_{n+1}, ‏v_n, ‏L1, ‏L2², ‏L∞, ‏j_n, ‏j_{n+1}, ‏ρ, ‏Δ, איזומטריה, v_n·v_{n+1}, מחלקות, מרחק שלד. | S11 | קיים ומוכח/מאומת | archive_superseded; rejected | archive_superseded/simplex_identity/rejected/time_layer_S11.py:157 | claude/simplex-merge-identity-iilny6 | Mor | 2026-11-21 |
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/interim_report/interim_report.zip ! interim_report/01_DS.md`:1410**
  ```
  | כותרת טבלת המעברים: n, ‏h_{n+1}, ‏φ_n, ‏φ_{n+1}, ‏v_n, ‏L1, ‏L2², ‏L∞, ‏j_n, ‏j_{n+1}, ‏ρ, ‏Δ, איזומטריה, v_n·v_{n+1}, מחלקות, מרחק שלד. | S11 | קיים ומוכח/מאומת | archive_superseded; rejected | archive_superseded/simplex_identity/rejected/time_layer_S11_transitions.csv:1 | claude/simplex-merge-identity-iilny6 | Mor | 2026-11-21 |
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:1461**
  ```
  U01460	FINDINGS_TABLE	C_report	1c0cdc1d0481	105	T	O22	0			G01329	| O22 | ‏A3 נשמר בכל 342 תת־הקבוצות (LOO, בלוקים, חצאים). יחס ערך לרוחב הטווח תחת מחיקת בלוקים: 3.68–36.25 | ניתוח רגישות (ג'קנייף) | structure_tests | — | יציבות של מדד תיאורי תחת מחיקות. לא מוסיף טענה על מקור התכונה | **DESC** |	3	Mor:claude/modest-cray-17n6ig:discrete_combinatorial_system/FINDINGS_TABLE.md ; Mo
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2614**
  ```
  U02613	REPORT_maps3	C_report	3b55d071421a	198	T	S1	1	[מופרך] [6926, 7143, 6, 46]	S1	G02366	| S1 | 15380937 | — | זוגות מפרים (L1, לפי h): 6670/14196 | L1 23/3; L∞ 11; L2 L^2=307/6 | [מופרך] | [6926, 7143, 6, 46] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limi
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2615**
  ```
  U02614	REPORT_maps3	C_report	3b55d071421a	199	T	S2	1	[לא ניתן להכרעה] [7149, 7150, 53, 45]	S2	G02367	| S2 | 15582336 | — | זוגות מפרים (L1, לפי h): 0/1 | L1 45/53; L∞ 4/5; L2 L^2=451/691 | [לא ניתן להכרעה] | [7149, 7150, 53, 45] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/t
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2616**
  ```
  U02615	REPORT_maps3	C_report	3b55d071421a	200	T	S3	1	[מופרך] [7209, 7401, 4, 44]	S3	G02368	| S3 | 15380937 | — | זוגות מפרים (L1, לפי h): 63034/133903 | L1 11; L∞ 15; L2 L^2=220/3 | [מופרך] | [7209, 7401, 4, 44] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limi
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2617**
  ```
  U02616	REPORT_maps3	C_report	3b55d071421a	201	T	S4	1	[מופרך] [8223, 8417, 4, 34]	S4	G02369	| S4 | 18643560 | — | זוגות מפרים (L1, לפי h): 11140/24092 | L1 17/2; L∞ 8; L2 L^2=41 | [מופרך] | [8223, 8417, 4, 34] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/m
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2618**
  ```
  U02617	REPORT_maps3	C_report	3b55d071421a	202	T	S5	1	[מופרך] [8938, 8951, 8, 52]	S5	G02370	| S5 | 26978328 | — | זוגות מפרים (L1, לפי h): 9827/20765 | L1 13/2; L∞ 12; L2 L^2=354/5 | [מופרך] | [8938, 8951, 8, 52] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limi
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2619**
  ```
  U02618	REPORT_maps3	C_report	3b55d071421a	203	T	S6	1	[מופרך] [9110, 9140, 8, 52]	S6	G02371	| S6 | 45379620 | — | זוגות מפרים (L1, לפי h): 3850/8158 | L1 13/2; L∞ 23/2; L2 L^2=127/3 | [מופרך] | [9110, 9140, 8, 52] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/lim
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2620**
  ```
  U02619	REPORT_maps3	C_report	3b55d071421a	204	T	S7	1	[מופרך] [9501, 9621, 6, 54]	S7	G02372	| S7 | 85900584 | — | זוגות מפרים (L1, לפי h): 22879/47818 | L1 9; L∞ 23/2; L2 L^2=175/2 | [מופרך] | [9501, 9621, 6, 54] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limi
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2621**
  ```
  U02620	REPORT_maps3	C_report	3b55d071421a	205	T	S8	1	[מופרך] [1226, 1312, 6, 38]	S8	G02373	| S8 | 45379620 | — | זוגות מפרים (L1, לפי h): 16459/34796 | L1 19/3; L∞ 19/2; L2 L^2=445/12 | [מופרך] | [1226, 1312, 6, 38] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2622**
  ```
  U02621	REPORT_maps3	C_report	3b55d071421a	206	T	S9	1	[מופרך] [1516, 1638, 3, 41]	S9	G02374	| S9 | 13449040 | — | זוגות מפרים (L1, לפי h): 27579/57350 | L1 41/3; L∞ 14; L2 L^2=103 | [מופרך] | [1516, 1638, 3, 41] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2623**
  ```
  U02622	REPORT_maps3	C_report	3b55d071421a	207	T	S10	1	[מופרך] [2082, 2096, 4, 40]	S10	G02375	| S10 | 18598272 | — | זוגות מפרים (L1, לפי h): 4526/9459 | L1 10; L∞ 8; L2 L^2=62 | [מופרך] | [2082, 2096, 4, 40] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/limit/ma
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:2624**
  ```
  U02623	REPORT_maps3	C_report	3b55d071421a	208	T	S11	1	[מופרך] [3128, 3495, 2, 35]	S11	G02376	| S11 | 16273488 | — | זוגות מפרים (L1, לפי h): 246882/509039 | L1 35/2; L∞ 22; L2 L^2=129 | [מופרך] | [3128, 3495, 2, 35] |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor99/titi2/angel33/limit/maps3/REPORT_maps3.md ; Mor:claude/upbeat-archimedes-lhx59l:branch_docs/Mor99/titi2/angel33/
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:3365**
  ```
  U03364	REGISTRY_LOG	C_report	523ac3aed9f1	77	T	A-3	0		S1–S7	G03014	| A-3 | `structure_tests.py` | 342 תת־קבוצות: ‏LOO ‏328, בלוקים 10, חציונים 4. ‏9 ייצוגים R1–R9 (CSV שני, Excel, ‏S1–S7, ספירמן, קנדל, שיקוף, מרווחים, וקטור 0/1). פירוק של מדדים מצרפיים לשורות ולזוגות. אות מול רעש. ביטים ואנטרופיה | ג'קנייף, אי־תלות בייצוג, אנטרופיה אמפירית | O, S |	3	Mor:claude/modest-cray-17n6
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:3382**
  ```
  U03381	REGISTRY_LOG	C_report	523ac3aed9f1	101	T	L-3	0			G03031	| L-3 | `structure_tests.txt` | full, ‏LOO ובלוקים לכל H ו־A. ‏rep: ‏173/173 בדיקות Excel. פירסון, ספירמן וקנדל: 15/15 חיוביים ודועכים. ‏kol: ‏34.064 → 23.956 ביט, ‏H_marg, ‏H_gaps, השלמות בהינתן Q |	3	Mor:claude/modest-cray-17n6ig:discrete_combinatorial_system/REGISTRY_LOG.md ; Mor:claude/upbeat-archimedes-lhx59l:d
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:3787**
  ```
  U03786	REGISTRY_LOG	C_report	5e9254462ead	77	T	A-3	0		S1–S7	G03014	| A-3 | `structure_tests.py` | 342 תת־קבוצות: ‏LOO ‏328, בלוקים 10, חציונים 4. ‏9 ייצוגים R1–R9 (CSV שני, Excel, ‏S1–S7, ספירמן, קנדל, שיקוף, מרווחים, וקטור 0/1). פירוק של מדדים מצרפיים לשורות ולזוגות. אות מול רעש. ביטים ואנטרופיה | ג'קנייף, אי־תלות בייצוג, אנטרופיה אמפירית | O, S |	4	Mor:claude/modest-cray-17n6
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:3804**
  ```
  U03803	REGISTRY_LOG	C_report	5e9254462ead	101	T	L-3	0			G03031	| L-3 | `structure_tests.txt` | full, ‏LOO ובלוקים לכל H ו־A. ‏rep: ‏173/173 בדיקות Excel. פירסון, ספירמן וקנדל: 15/15 חיוביים ודועכים. ‏kol: ‏34.064 → 23.956 ביט, ‏H_marg, ‏H_gaps, השלמות בהינתן Q |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/stoic-cannon-9xo0uh/discrete_combinatorial_system/REGISTRY_LOG.md ; M
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:4267**
  ```
  U04266	FINDINGS	C_report	623d4afe62eb	412	T	F0404	0			G03723	| F0404 | `discrete_combinatorial_system/FINDINGS_TABLE.md:105` | ללא שפה (מתודולוגיה/נתונים) | מדידה | system | מתועד בקובץ | O22: ‏A3 נשמר בכל 342 תת־הקבוצות (LOO, בלוקים, חצאים). יחס ערך לרוחב הטווח תחת מחיקת בלוקים: 3.68–36.25 — סטטוס: **DESC** | structure_tests |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/st
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:4442**
  ```
  U04441	FINDINGS	C_report	623d4afe62eb	587	T	F0579	0	[5.0612, 5.1284] [0.6809, 0.7033] [0.1665, 0.188] [0.0467, 0.0647] [0.0511, 0.0996]		G03898	| F0579 | `discrete_combinatorial_system/sources/zip_A_scripts_14/scripts_14/expected_logs/structure_tests.txt:1` | ללא שפה (מתודולוגיה/נתונים) | מדידה | המערכת כולה: הפרעות | שוחזר | loo (328): min_mean_gap [5.0612, 5.1284], adj_min [0
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:8000**
  ```
  U07999	G1_claims	C_report	c461ecdafb46	54	T	G1-036	0		S11	G06803	| G1-036 | DDS | חישוב | d(x_t,x_{t+1}) | נורמות צעד | L1: ממוצע 35.431350, מינ' 4, מקס' 115; L∞: ממוצע 11.181350, מינ' 2, מקס' 27 | — | VERIFIED | S11/K=36,7 | primary | Mor:claude/R1-blind:R1/outputs/10.9.txt:5-7 ; 10.10.txt:5-7 | 2026-11-12 |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/github-documentation-
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:8228**
  ```
  U08227	02_brave-brown_FULL_178_FILES	C_report	c75cd639e10f	121	T	2.3	0			G07027	\"\"\"| 2.3 | `structure_tests.py` | ‏342 תת־קבוצות, 9 ייצוגים, ‏\"\"\"\"Kolmogorov\"\"\"\", ‏\"\"\"\"signal vs noise\"\"\"\" (LOO על מתאמים) | 🟨. ‏\"\"\"\"Kolmogorov\"\"\"\" הוא log₂ של גודל המרחב, וזה לא קולמוגורוב. \"\"\"\"אות מול רעש\"\"\"\" על מתאם שנכפה ממיון |\"\"\"	4	Mor:claude/modest-cray-1
  ```
- **[Mor] `archive/mor/claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/registry_enriched.tsv`:10412**
  ```
  U10411	05_UNIT_MAP_ALL_INFORMATION	A_formal_laws	fd07457e24b7	562	T	MT3	0		S11	G08488	| MT3 | B | **קוטר L₁:** ב־Δ: ‏186 → ב־S11: ‏170, וב־W328: ‏162. **קוטר L∞:** ‏31 → ב־S11: ‏31, וב־W328: ‏30 | **אומת:** 6 × 31 = 186; ‏Σ הטווחים = 170 / 162; ‏max טווח = 31 / 30 |	4	Mor:claude/modest-cray-17n6ig:branch_docs/Mor/serene-meitner-ufbwlj/unified_units/05_UNIT_MAP_ALL_INFORMATION.m
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:239**
  ```
  238,structure_log.py,3-RULES,"A3 survives 342 deletions (from tests.json): decay LOO 328/328, blocks 10/10",PASS,W328,SORT,🟥,"מתאם, PCA או דעיכה על Q..y ממוינים: מודד את אילוץ המיון (K5)"
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:654**
  ```
  653,structure_tests.py,loo.chain,loo.chain = True,,W328 + 342 תת־קבוצות,TAUT,🟥,"טאוטולוגיה: נובע מהגדרת המרחב, מהמיון או מהשייכות ל־D. מוצג כממצא"
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/branch_mapping_zips/ענף_2_brave-brown-zobtpd.zip ! ╫ó╫á╫ú_2_brave-brown-zobtpd/02_brave-brown_CHECK_LEDGER.csv`:655**
  ```
  654,structure_tests.py,loo.n,loo.n = True,,W328 + 342 תת־קבוצות,TAUT,🟥,"טאוטולוגיה: נובע מהגדרת המרחב, מהמיון או מהשייכות ל־D. מוצג כממצא"
  ```

### `admissible` — 50 שורות ייחודיות

- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:115**
  ```
  P-114	מוכח+נתון	MYS §4.1ג; ‏PU §8; ‏MSA §11 (11.6)	22 arcs (φ_n,h) → MATCH	**P-114.** **מרחב הקלט:** ‏`U = ℤ/7 × [1, 39]`, ‏273 נקודות, ומהן נצפו 22 קשתות. ‏𝓑 = ℤ/7 × T: יש בו 70 נקודות, ו־22 מאוכלסות. מתוך 104 זוגות מעבר מותרים, 44 בשימוש. [מוכח+נתון] *[MYS §4.1ג; ‏PU §8; ‏MSA §11 (11.6)]*
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:117**
  ```
  P-116	הגדרת משתמשת	SPEC26	-	**P-116.** **חוזה 2026.1-LOCKED** (‏`spec_frozen.json`, ‏sha256 `53ab7b98…`): - 1,749 רשומות ו־1,748 מעברים. - `j_valid_values = [0..3]`. - מוסכמת לוח `variant_B_sunset_ordinal_plus_1`. - 23 משפחות הקשר מותרות. - מעטפת צעד: ‏`l1 ∈ [6, 60]`, ‏`linf ∈ [2, 26]`, ‏`nnz ∈ [4, 8]`. - פילוח פערים K3: מעברים 1001, 1002, 1050, 1395, 1586, 1587, 1669. - ‏z ו־r
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/mapping/sources_inventory/agent1_positive_items.tsv`:178**
  ```
  P-177	נתון+מוכח	PU §7; ‏SA out_01	-	**P-177.** **מדדי הקפיצה בקואורדינטות x ו־z:** - ‏`‖Δx‖₁`: ממוצע 35.43, טווח 4..115. - ‏`‖Δx‖∞`: ממוצע 11.18, טווח 2..27. - ‏`|Δz| ≥ 2,009` ו־`|Δrank| ≥ 287`. - ‏Δz בטווח −16,189,066..+15,706,594. - תחום הקפיצה המותר: `−z_t ≤ Δz ≤ |D| − 1 − z_t`. [נתון+מוכח] *[PU §7; ‏SA out_01]*
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/scripts/03_group.py`:83**
  ```
  def admissible(d):
  ```
- **[Mor] `corpus/recovered/Mor/origin__claude__upbeat-archimedes-lhx59l/Beni1/inputs/duplicates_27199f9/scripts/03_group.py`:127**
  ```
  lst = [d for d in allst if d[3].split(':')[0] in STRONG and admissible(d)]
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/zipB/structure_report.html`:22**
  ```
  <p><b>אסור:</b> כל תא (a,b) שמקיים b − a &lt; j − i. בטבלה הדו־ממדית של כל זוג, כל המשולש שמתחת לאלכסון המוזז אסור.</p><div class="tw"><table><thead><tr><th>זוג</th><th>הפרש מינימלי מותר</th><th>הפרש מקסימלי מותר</th><th>הפרש מינימלי בפועל</th><th>הפרש מקסימלי בפועל</th><th>שורות על הגבול התחתון</th><th>תאים מותרים</th><th>תאים תפוסים</th><th>תאים אסורים שתפוסים</th></tr></thea
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/zipB/structure_report.html`:23**
  ```
  <p><b>החוק:</b> כל צירוף של ערך של X_k עם ערך של ABC מותר: 32 ערכים × 7 ערכים = 224 תאים.</p>
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/zipB/structure_report.html`:27**
  ```
  <li>‏158 תאים מתוך 192 תאי עמודה × ערך מותרים.</li>
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/zipB/structure_report.html`:28**
  ```
  <li>בין 143 ל־223 תאים מתוך 528 תאים מותרים, בכל אחד מ־15 הזוגות בבלוק א'.</li>
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/recompute/zipB/structure_report.html`:29**
  ```
  <li>בין 97 ל־145 תאים מתוך 224 תאים מותרים, בכל אחד מ־6 הזוגות של ABC.</li></ul></body></html>
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:122**
  ```
  +T5-T6-5	tables05_items.tsv (read; checked on raw)	C__05_TABLES_duplicates_contradictions_versions_coverage.md T6 שרשרת 5	זהות הגדרתית / computed	S11 בסיס	φ_t=φ_{t−1}+h_t ב-1,748/1,748; 104 זוגות מעבר מותרים, 44 בשימוש; h_{t+1} פונקציה של b_t רק ב-14/22; 22 מחלקות c_n; מילה \"121\" אסורה, 122 לא הוכרעו	זהות שוחזרה (DSD-7) → משוחזר חלקית
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:382**
  ```
  +COc-223	co03_catalog_rows.tsv (secondary catalog of quotes; status = cataloger tag; not checked row by row)	C__03_CO.md:261 (CO-M3) ← examiner_recomputation/scripts/check_report.py:35 @claude/nice-pasteur-w3a30u	קיים חלקית – קוד בלבד [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	רשימת הקבועים המותרים בדוח והצדקתם: 31,36 סכומי slack ופערים; 37,38,39 = N, N+1, N+2; 41,182 
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:1760**
  ```
  +COc-34	C__03_CO.md:67 (CO-M3)	קיים ומוכח/מאומת [תיוג המקטלג]; תג במקור: PASS; מרחב ✅	S11	בדיקות G-SHAPE: (89) Δ = נקודות הסריג של 31·Δ_6 = {g ∈ ℤ^7 : g ≥ 0, Σg = 31}; (90) ∣Δ∣ = C(37,6); (91) העתקת ה-slack חח\"ע ועל; (92) Δ חסומה בתיבה [1,32]×[2,33]×…×[6,37], כל חלון קואורדינטה ברוחב 32; (93) המבנה המלא D = Δ × {1..7}: ‏7 שכבות מקבילות, ∣D∣ = 16,273,488.	branch_mapping_report.
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:1807**
  ```
  +COc-81	C__03_CO.md:114 (CO-M3)	קיים חלקית – קוד בלבד [תיוג המקטלג]; תג במקור: משפט 1.1	S11	משפט 1.1 (הצורה היא סימפלקס): ההעתקה g′(x) = (x_1−1, x_2−x_1−1, …, x_6−x_5−1, 37−x_6) מעתיקה את Δ בהתאמה חח\"ע ועל על נקודות הסריג של הסימפלקס Σ₃₁ = {g′ ∈ ℤ⁷ : g′ ≥ 0, Σg′ = 31}, סימפלקס בממד 6; לכן Δ קמורה, חסומה, בממד 6, עם 7 קודקודים, ו-D = Δ × {1..7} מורכב מ-7 עותקים מקבילים שלה.	dis
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:1949**
  ```
  +COc-223	C__03_CO.md:261 (CO-M3)	קיים חלקית – קוד בלבד [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	רשימת הקבועים המותרים בדוח והצדקתם: 31,36 סכומי slack ופערים; 37,38,39 = N, N+1, N+2; 41,182 גבולות E7; 46 = 228−182; 228 = 6·38; 8 = K+1 (μ_K); 11,23 ספי E5/E4.	examiner_recomputation/scripts/check_report.py:35 @claude/nice-pasteur-w3a30u
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:2313**
  ```
  +COc-587	C__03_CO.md:679 (CO-C3)	קיים ומוכח/מאומת [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	SFT מסדר 1 על אלפבית המשטרים: det(I − zA) = 1 − 3z, ‏ζ(z) = 1/det(I − zA); אנטרופיה טופולוגית log₂ λ_max = 1.584963 (λ_max = 3); SFT מסדר 2 (המצבים = המילים המותרות באורך 2): אנטרופיה 1.237141; מילים אסורות באורך 3: 6 מתוך 27.	s11_alphabet/s11_alphabet_package.zip!s11_alphabet/
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:2329**
  ```
  +COc-603	C__03_CO.md:709 (CO-K1)	קיים ומוכח/מאומת [תיוג המקטלג]; תווית: לא מצוין במקור	לא מצוין במקור	Stevens (1946), עמ' 678, טבלה 1, שורת ORDINAL: הפעולה האמפירית הבסיסית — קביעת גדול או קטן; מבנה החבורה — החבורה האיזוטונית x′ = f(x), כאשר f היא כל פונקציה מונוטונית עולה; הסטטיסטיים המותרים — חציון, אחוזונים.	literature_review_time/VERIFIED_QUOTES.md:10 @claude/youthful-lampo
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:2415**
  ```
  +COc-689	C__03_CO.md:811 (CO-K3)	קיים חלקית [תיוג המקטלג]; תג במקור: BLOCKED-D0	S11	L3.12: השרשרת והאנטי-שרשרת הארוכות ביותר בסדר הסריג לאורך הזמן (Dilworth, Mirsky); סוג: תיאור; שיטה: מדויקת (אלגוריתם מסוג patience על הקבוצה הסדורה חלקית); כלל הכרעה: אין – תיאור; חבורה מותרת: תלוי סדר (D0); תלוי ב-L1.3.	spec_v2/build_spec.py:213 @claude/branch2-scientific-protocol-6m3gms
  ```
- **[Mor] `archive/unmerged_commits/mor/titi2/0056-sources_inventory-05_TABLES-02_PG-03_CO-report-catal.patch`:2898**
  ```
  +T5-T6-5	C__05_TABLES_duplicates_contradictions_versions_coverage.md T6 שרשרת 5	זהות הגדרתית / computed	S11 בסיס	φ_t=φ_{t−1}+h_t ב-1,748/1,748; 104 זוגות מעבר מותרים, 44 בשימוש; h_{t+1} פונקציה של b_t רק ב-14/22; 22 מחלקות c_n; מילה \"121\" אסורה, 122 לא הוכרעו	זהות שוחזרה (DSD-7)	משוחזר חלקית
  ```
- **[Mor99] `titi2/angel33/exports/angel33_package.zip ! angel33/USER_BRIEF_run3b.md`:1**
  ```
  # ההנחיה של המשתמשת לריצה 3ב (הסוכן limit, ובמקביל Claude). מועתקת מילה במילה
  ```
- **[Mor99] `titi2/angel33/exports/angel33_package.zip ! angel33/USER_BRIEF_run3b.md`:6**
  ```
  אני רוצה שגם אתה קלוד וגם הסוכן עצמאי יבצעו את אותו מחקר בדיוק במקביל:
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A3_report.md`:9**
  ```
  **DS.** המצב הוא p = (x, C) ∈ D (או D = Δ×K); C = Abc; בענפי simplx מתווסף w (יום בשבוע, ℤ/7) ו־h = (φ, Δ) (פאזה ומרווח). ההעתקה נקראת f: D → D (או F), הצעדים הם "מעברים" x_t → x_{t+1}, ו־f^h היא "תצפית בפער h ימים". הקבוצה הקבילה היא D עצמה ("f(D) ⊆ D"). המונחים: "גרף פונקציונלי", "דרגת יציאה 1", "פקטור" (היטל π), "מסלול סגור", "transient + period", "מוטנט מצמד" μ_K'' לבדיקת ח
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:441**
  ```
  <th>מקביל בהנחיה</th>
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:2101**
  ```
  המותרת וגודלה.</p>
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:2983**
  ```
  <td>שכבה 6: מנוע חיזוי ומעברים: כלל מעבר, מרחב צעדים מותרים, דירוג
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! exports/pdf/ALL_REPORTS.html`:2987**
  ```
  כקבוצת מועמדים מותרת בלבד — §9, §11 (בלי דירוג: אין כלל מאומת)</td>
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/COMPLETIONS_REPORT.md`:98**
  ```
  | `claude_parallel/CLAUDE_PARALLEL_REPORT.md` | המחקר המקביל הראשון |
  ```
- **[Mor] `Kiki2/laws_review/main/LAWS_REVIEW.md`:98**
  ```
  **1.10 שלוש חלוקות משטרים מקבילות, ושלוש גרסאות של קובץ הגולמי.** [קובץ]
  ```
- **[Mor] `Kiki2/laws_review/main/LAWS_REVIEW.md`:185**
  ```
  - קליקות CAL של 31–258 מול k מותר 2–10.
  ```
- **[Mor99] `titi2/angel33/registry/titi2/angel33__root.md`:3**
  ```
  **ריצה 3: הסוכן limit, ‏Claude במקביל, המיפוי הפורמלי וחוזה S11**
  ```
- **[Mor] `archive/unmerged_commits/mor99/copies/0024-Systematic-map-of-the-full-S1-S11-system-time-clocks.patch`:26**
  ```
  | 2026-12-01 20:10 | Claude סיים את המחקר המקביל: CLAUDE_PARALLEL_REPORT.md ו-computations (cp0–cp3). כל הריצות רצו בלי מגבלת זמן וכולן הסתיימו (DONE). limit עדיין רץ. |
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/s11_work_spec/spec_draft.json`:16**
  ```
  "R2 נקודות ייחוס מותרות בלבד: מנייה מדויקת, משפט (כולל משפטי קיצון), זהות אלגברית, אורך תיאור (MDL) עם מחיר בחירה log2(R).",
  ```
- **[Mor] `pop/blissful-gauss-a9wsla/s11_work_spec/spec_draft.json`:17**
  ```
  "R3 הזמן הוא מספר היום d; מספר שורה (שעון אירועים) מותר רק כהשערה מתחרה מסומנת, לעולם לא כתחליף.",
  ```
- **[Mor] `pop/admiring-babbage-6frgmj/analysis_scripts/full_4558/pasted_4558_regimes_k1_generator.md`:119**
  ```
  Bullet הצעדים אינם "מחליקים" ברציפות אלא מבצעים קפיצות דיסקרטיות (Jumps) המוגבלות על ידי גבולות הסימפלקס המותרים (אקסיומות P1–P3).
  ```
- **[Mor] `corpus/recovered/Mor/_history/6cf5b72340eb_FINDINGS.md`:59**
  ```
  | F0051 | `analysis_scripts/README.md:27` | קומבינטוריקה | בדיקה | המערכת כולה: פונקציה מציינת χ_D | מתועד בקובץ | chi_D.py --file table7_sorted.csv: 328 מתוך 328 מותרות |  |
  ```
- **[Mor] `corpus/recovered/Mor/_history/6cf5b72340eb_FINDINGS.md`:84**
  ```
  | F0076 | `analysis_scripts/chi_D.py:79` | קומבינטוריקה | בדיקה | המערכת כולה: חלון 328 | שוחזר | חישוב חוזר: χ_D מותרות 328/328 (מבנה), 328/328 (+D5), 328/328 (+תצפיות) | mapping/recompute/chi_D.output.txt; README.md:27 (F0051) |
  ```
- **[Mor] `corpus/recovered/Mor/_history/6cf5b72340eb_FINDINGS.md`:97**
  ```
  | F0089 | `analysis_scripts/verify_structure.py:102` | קומבינטוריקה | מדידה | המערכת כולה: תפוסת תאים בחלון 328 | שוחזר | חישוב חוזר: מתוך 192 תאי (ערך, מקום) מותרים, 158 תפוסים ו־34 ריקים, למשל (24..32, Q), (27..33, W) |  |
  ```
- **[Mor99] `Titi/exports/ALL_REPORTS_AND_LOGS.zip ! master_synthesis/CHECKLIST.md`:141**
  ```
  | P.6 | שכבה 6: מנוע חיזוי ומעברים: כלל מעבר, מרחב צעדים מותרים, דירוג מועמדים | [x] | ≡ S. **בדיקה:** אין כלל מעבר מאומת, ולכן "דירוג" יוצג כקבוצת מועמדים מותרת בלבד — §9, §11 (בלי דירוג: אין כלל מאומת) |
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/06_regimes_clocks.out`:15**
  ```
  == 2. common core admissible in every regime: X in Delta(34), C in [1..7] ==
  ```
- **[Mor99] `angel33/formal_map/SYSTEM_MAP_FORMAL.md`:244**
  ```
  | **כמה מושכים במקביל (רב-יציבות)** | **לא נמצא מחקר כזה.** יש רק טענות על "בור פוטנציאל" ועל מעריך ליאפונוב. הביקורת העיוורת סימנה את המונח "אטרקטור" כפרשנות שאינה נתמכת | https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/analysis_scripts/full_4558/pasted_formulas_7_components.md <br>https://github.com/beautiti/Mor/blob/claude/admiring-babbage-6frgmj/AUDIT_RE
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/work_in_progress/stage0/qmatrix.py`:9**
  ```
  "DS|compute|term":r"recurrence|נסיגה|iteration|איטרצי|admissible|תחום מותר|Lyapunov|ליאפונוב|ליפאנוב",
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/01_structure.py`:32**
  ```
  # shape admissibility is regime-free: a shape with span s is admissible in regime N iff s<=N-1; translation range 1..N-s
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/limit/computations/01_structure.py`:33**
  ```
  print('shapes observed in a regime that would be inadmissible in the smallest regime N=34 (span>33):',sum(1 for sh in allsh if sum(sh)>33))
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A1_report.md`:35**
  ```
  - **הקבוצה המותרת A:** ‏`Phi_Axiomatic` ו־`Phi_Total`, עם המסננים E1–E7, ‏D_eff ו־Δ_eff.
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A1_report.md`:144**
  ```
  - x_{n+1} ∈ F(x_n): הקבוצה המותרת לקפיצה היא −z_t ≤ Δz_t ≤ |D| − 1 − z_t (A1-DS-048).
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A1_report.md`:147**
  ```
  - admissible set A:
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/domain_documentation_K7/registry/A1_report.md`:195**
  ```
  | משטרים R1–R8: N_viable = C(N_A,6)·(N_A − 6) ב־R1–R6 (Abc ∉ A); ‏C(34,6)·10; ‏C(37,6)·8 | 39, 40, 42, 45, 49, 45, 10, 8 | כן; ב־R1–R6 Abc נבחר מהמאגר שהששייה לא תפסה | מקבילים ל־S1–S10 | GR:66–75 |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:47**
  ```
  | ‏`[PASS] AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion` | ‏`math_axioms.txt`, שורה 29 |
  ```
- **[Mor] `machine_core_17/Mor__Kim/Kiki2/החרגות לא ברור/CLAUDE_MACHINE_NAME.md`:48**
  ```
  | ‏`[PASS] AX3-NESTED | nesting identity: completions(prefix..x_k) = sum over admissible x_(k+1) of completions(prefix..x_(k+1))` | ‏`math_axioms.txt`, שורה 28 |
  ```
- **[Mor99] `angel33/exports/angel33_package.zip ! angel33/claude_parallel/CLAUDE_PARALLEL_REPORT.md`:1**
  ```
  # מחקר מקביל של Claude: המערכת S1–S11 כמערכת אחת
  ```

### `compact` — 18 שורות ייחודיות

- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/13_SPEC_TRACE.docx ! word/styles.xml`:37**
  ```
  <w:style w:customStyle="1" w:styleId="Compact" w:type="paragraph">
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/13_SPEC_TRACE.docx ! word/styles.xml`:38**
  ```
  <w:name w:val="Compact" />
  ```
- **[Mor99] `claude/three-agents-system-analysis-23x08h/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__stoic-cannon-9xo0uh/files/mapping/vocab/terms_en.tsv`:4535**
  ```
  compact	1	1
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:19119**
  ```
  top_entropy	Mor	35d0e79875e8	system_aspect_map/out/output_claims.csv	46402	O046401,LITERATURE,META,,,1,2,mapping/sources/topological_entropy__wikipedia.txt:44,"*Let <math>f:X \rightarrow X</math> be a continuous transformation of a compact metric space <math>X</math>, let <math>h_{\mu}(f)</math> be the [[measure-theoretic entropy]] of <math>f</math> with respect to <math>\
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:19125**
  ```
  sliding_block	Mor	35d0e79875e8	system_aspect_map/out/output_claims.csv	46551	O046550,LITERATURE,META,,,1,2,mapping/sources/dyn_system__wikipedia.txt:277,"A [[topological dynamical system]] is a dynamical system ('''T''', ''X'', Φ) on a [[locally compact]] and/or  [[Hausdorff space|Hausdorff topological space]] ''X''.<ref>most authors assume both conditions, i.e. the standard
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:19137**
  ```
  two_copies	Mor	35d0e79875e8	system_aspect_map/out/output_claims.csv	47779	O047778,LITERATURE,META,CMB14,stage5c:text,1,2,mapping/sources/svd__wikipedia.txt:22,"The term ''SVD'' sometimes refers to the '''compact SVD''', a similar decomposition {{tmath|\mathbf{M} {{=}} \mathbf{U}_r \mathbf{\Sigma}_r \mathbf{V}_r^*}}, in which {{tmath|\mathbf{\Sigma}_r}} is an {{tmath|r \ti
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:82732**
  ```
  top_entropy	Mor!x	54a92e6fc0e0	gunz	46402	O046401,LITERATURE,META,,,1,2,mapping/sources/topological_entropy__wikipedia.txt:44,"*Let <math>f:X \rightarrow X</math> be a continuous transformation of a compact metric space <math>X</math>, let <math>h_{\mu}(f)</math> be the [[measure-theoretic entropy]] of <math>f</math> with respect to <math>\
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:82738**
  ```
  sliding_block	Mor!x	54a92e6fc0e0	gunz	46551	O046550,LITERATURE,META,,,1,2,mapping/sources/dyn_system__wikipedia.txt:277,"A [[topological dynamical system]] is a dynamical system ('''T''', ''X'', Φ) on a [[locally compact]] and/or  [[Hausdorff space|Hausdorff topological space]] ''X''.<ref>most authors assume both conditions, i.e. the standard
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:82750**
  ```
  two_copies	Mor!x	54a92e6fc0e0	gunz	47779	O047778,LITERATURE,META,CMB14,stage5c:text,1,2,mapping/sources/svd__wikipedia.txt:22,"The term ''SVD'' sometimes refers to the '''compact SVD''', a similar decomposition {{tmath|\mathbf{M} {{=}} \mathbf{U}_r \mathbf{\Sigma}_r \mathbf{V}_r^*}}, in which {{tmath|\mathbf{\Sigma}_r}} is an {{tmath|r \ti
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:83681**
  ```
  top_entropy	Mor!x	60415f9b89df	gunz	46402	O046401,LITERATURE,META,,,1,2,mapping/sources/topological_entropy__wikipedia.txt:44,"*Let <math>f:X \rightarrow X</math> be a continuous transformation of a compact metric space <math>X</math>, let <math>h_{\mu}(f)</math> be the [[measure-theoretic entropy]] of <math>f</math> with respect to <math>\
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:83687**
  ```
  sliding_block	Mor!x	60415f9b89df	gunz	46551	O046550,LITERATURE,META,,,1,2,mapping/sources/dyn_system__wikipedia.txt:277,"A [[topological dynamical system]] is a dynamical system ('''T''', ''X'', Φ) on a [[locally compact]] and/or  [[Hausdorff space|Hausdorff topological space]] ''X''.<ref>most authors assume both conditions, i.e. the standard
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:83699**
  ```
  two_copies	Mor!x	60415f9b89df	gunz	47779	O047778,LITERATURE,META,CMB14,stage5c:text,1,2,mapping/sources/svd__wikipedia.txt:22,"The term ''SVD'' sometimes refers to the '''compact SVD''', a similar decomposition {{tmath|\mathbf{M} {{=}} \mathbf{U}_r \mathbf{\Sigma}_r \mathbf{V}_r^*}}, in which {{tmath|\mathbf{\Sigma}_r}} is an {{tmath|r \ti
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:99817**
  ```
  top_entropy	Mor!x	bdb2d2876b02	gunz	46402	O046401,LITERATURE,META,,,1,2,mapping/sources/topological_entropy__wikipedia.txt:44,"*Let <math>f:X \rightarrow X</math> be a continuous transformation of a compact metric space <math>X</math>, let <math>h_{\mu}(f)</math> be the [[measure-theoretic entropy]] of <math>f</math> with respect to <math>\
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:99823**
  ```
  sliding_block	Mor!x	bdb2d2876b02	gunz	46551	O046550,LITERATURE,META,,,1,2,mapping/sources/dyn_system__wikipedia.txt:277,"A [[topological dynamical system]] is a dynamical system ('''T''', ''X'', Φ) on a [[locally compact]] and/or  [[Hausdorff space|Hausdorff topological space]] ''X''.<ref>most authors assume both conditions, i.e. the standard
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:99835**
  ```
  two_copies	Mor!x	bdb2d2876b02	gunz	47779	O047778,LITERATURE,META,CMB14,stage5c:text,1,2,mapping/sources/svd__wikipedia.txt:22,"The term ''SVD'' sometimes refers to the '''compact SVD''', a similar decomposition {{tmath|\mathbf{M} {{=}} \mathbf{U}_r \mathbf{\Sigma}_r \mathbf{V}_r^*}}, in which {{tmath|\mathbf{\Sigma}_r}} is an {{tmath|r \ti
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:106828**
  ```
  top_entropy	Mor!x	9830f75d119b	gunz	46402	O046401,LITERATURE,META,,,1,2,mapping/sources/topological_entropy__wikipedia.txt:44,"*Let <math>f:X \rightarrow X</math> be a continuous transformation of a compact metric space <math>X</math>, let <math>h_{\mu}(f)</math> be the [[measure-theoretic entropy]] of <math>f</math> with respect to <math>\
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:106834**
  ```
  sliding_block	Mor!x	9830f75d119b	gunz	46551	O046550,LITERATURE,META,,,1,2,mapping/sources/dyn_system__wikipedia.txt:277,"A [[topological dynamical system]] is a dynamical system ('''T''', ''X'', Φ) on a [[locally compact]] and/or  [[Hausdorff space|Hausdorff topological space]] ''X''.<ref>most authors assume both conditions, i.e. the standard
  ```
- **[Mor] `Kiki2/agent2/out/hits2.tsv.gz ! gunzip`:106846**
  ```
  two_copies	Mor!x	9830f75d119b	gunz	47779	O047778,LITERATURE,META,CMB14,stage5c:text,1,2,mapping/sources/svd__wikipedia.txt:22,"The term ''SVD'' sometimes refers to the '''compact SVD''', a similar decomposition {{tmath|\mathbf{M} {{=}} \mathbf{U}_r \mathbf{\Sigma}_r \mathbf{V}_r^*}}, in which {{tmath|\mathbf{\Sigma}_r}} is an {{tmath|r \ti
  ```
