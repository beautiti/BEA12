# machine_core_17 — the machine's core files, mapped to the 17 components

64 files, collected from four branches across two repositories, copied byte-for-byte.
Nothing edited. Original paths preserved under an origin marker:

| folder | origin |
|---|---|
| `Mor__Kim/` | Mor, branch `Kim` (holds `Kiki/` and `Kiki2/`) |
| `Mor__titi3/` | Mor, branch `titi3` (default) |
| `Mor__29xco7/` | Mor, branch `claude/github-documentation-system-29xco7` (`machine/`) |
| `Mor99__titi2/` | Mor99, branch `titi2` (`angel33/`) |

A note on how this list was built, stated plainly: an earlier search of mine looked for
the ENGLISH NAME of each component and reported two of the seventeen as "never computed".
That was wrong. Searching for the MATHEMATICAL FORM instead found all seventeen computed.
The cocycle property in particular is verified in four independent places, none of which
uses the word "cocycle". The repository owner was right and the search was at fault.

---

## 1. Base State — b in B

| file | the line |
|---|---|
| `Mor__Kim/.../A7_skew_product_output.txt` | `\|B\| = \|Z/7\| x \|T\| = 7 x 10 = 70 ; occupied base points: 22` |
| `Mor__Kim/Kiki2/agent2/out/verify_machine.txt` | `E2 occupied base cells 22 ; used pairs 44 ; law-admissible pairs 104 ; used but not admissible 0` |
| `Mor99__titi2/angel33/limit/computations/06_regimes_clocks.out` | the clock/regime enumeration per base point |

## 2. Fiber State — x in X

| file | the line |
|---|---|
| `Mor__Kim/.../A7_skew_product_output.txt` | `\|F\| = \|31*Delta_6\| x 7 = 2324784 x 7 = 16273488` |
| `Mor__29xco7/machine/out/encode.out` | Psi = (Phi, j) invertible on 16,273,488 states; FAILED CHECKS: 0 |
| `Mor__29xco7/machine/code/encode.py` | the enumeration itself |

## 3. Base Evolution Law — theta(t, b)

| file | the line |
|---|---|
| `Mor__Kim/.../A7_skew_product_output.txt` | `phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)` |
| `Mor__Kim/Kiki2/agent2/out/verify_machine.txt` | `E1 base law phi_{t+1} = phi_t + h_{t+1} mod 7 on 1748 of 1748 steps` |
| `Mor__29xco7/machine/out/time_layer.out` | 1748/1748 on S11 and 4557/4557 on all 4,558 rows |

## 4. Fiber Evolution Law — phi(t, b) x

| file | the line |
|---|---|
| `Mor__Kim/.../A7_skew_product_output.txt` | `fibre map (s,C)_{t+1} = F_{r}((s,C)_t), r = regime of b_{t+1}` |
| `Mor__Kim/.../A7_skew_product_output.txt` | sections 3-5: step vectors delta s per regime, algebraic and geometric proofs |

## 5. System State — (b, x) in B x X

| file | the line |
|---|---|
| `pop/upbeat-brown-osjnq5/system_identity/identity.py` (already in pop1) | `X_t = (s_t, C_t, phi_t, h_t)` |
| `Mor__Kim/.../A7_skew_product_output.txt` | `THE ELEMENT X_t = (s_t, C_t, phi_t, h_t) : 7+1+1+1 = 10 integer coordinates` |
| `Mor__Kim/Kiki2/agent2/out/verify_machine.txt` | `E17 distinct full states (b,x,C): 1749 of 1749` |

## 6. Control Signal — u in U

| file | the line |
|---|---|
| `Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md` | section B-11: `Gamma`, `Theta_filter` (supervisor), `Sel` (actor) |
| `Mor__Kim/Kiki2/.../CLAUDE_MACHINE_CONDITIONS.md` | the control-signal conditions |

## 7. Uncontrolled Dynamics — u identically 0

| file | the line |
|---|---|
| `Mor99__titi2/angel33/limit/computations/07_reset_conflict.out` | `== input = no input (autonomous) ==` — all 11 segments run with no input |
| `Mor99__titi2/angel33/limit/computations/05_mealy.py` | the autonomous minimal-machine computation |
| `Mor99__titi2/.../05_mealy_S1..S11.out` | per segment, e.g. `S1: single block, 169 outputs; exact minimal autonomous machine size = 168` |

## 8. Control Influence on Dynamics

| file | the line |
|---|---|
| `Mor99__titi2/.../07_reset_conflict.out` | `== input = calendar (day,h) ==` vs the autonomous run — S11: 6 conflicting pairs with input, 15 without |
| `Mor__Kim/Kiki2/.../CLAUDE_MACHINE_NAME.md` | section 2: forced events, 9/9 and 14/22 |
| `Mor__Kim/Kiki2/agent2/out/sft_check_rerun.txt` | weekly transition structure |

## 9. Dynamic Environment / Background Flow

| file | the line |
|---|---|
| `Mor99__titi2/.../06_regimes_clocks.out` | the regimes and clocks, 9,017 bytes of enumeration |
| `Mor__Kim/Kiki2/laws_review/main/recompute/sft_check.py` + `sft_check.txt` | `lambda_max of 0/1 matrix 7.0 ; ln = 1.9459` |

## 10. Control Actions Affecting the Trajectory

| file | the line |
|---|---|
| `Mor__titi3/analysis_scripts/expected_logs/math_axioms.txt` | `it reaches 1 at step t<6 iff x_t = 31+t (rest forced)` |
| `Mor__titi3/analysis_scripts/math_axioms.py` | the computation |
| `Mor__Kim/Kiki2/.../CLAUDE_MACHINE_NAME.md` | the four forced-event families |

## 11. Structural Asymmetry / Skew Product

| file | the line |
|---|---|
| `Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md` | section B-11: the base is given from outside and DOES NOT READ THE FIBER |
| `Mor__Kim/.../A7_skew_product_output.txt` | `skew structure: base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1})` |
| `Mor__Kim/Kiki2/agent2/out/verify_machine.txt` | `E15 input letters carrying >1 output: 14 of 22` ; `E16 440140 pairs, 377246 with different output` |

## 12. Asymmetric Dependence and Trajectory Control

| file | the line |
|---|---|
| `Mor__Kim/Kiki2/.../AGENT_SKEW_MEALY.md` | the skew-Mealy analysis |
| `Mor__Kim/Kiki2/.../CLAUDE_MACHINE_NAME.md` | the machine's name, with an evidence table per component |

## 13. Base Dependence

| file | the line |
|---|---|
| `Mor__Kim/.../A7_skew_product_output.txt` | section 2: `base points carrying more than one regime: 7 of 22 -> the regime needs the week context in addition to (phi, h)` |
| `Mor__Kim/.../A7_skew_product_output.txt` | section 4(c): `base points b_t that determine the next regime: 12 of 22` |

## 14. Cocycle Property — phi(t+s, b) = phi(s, theta_t b) o phi(t, b)

**Verified in four independent places. None uses the word "cocycle".**

| file | the line |
|---|---|
| `Mor__Kim/.../00_MAP.md` line 108 | `arcs compose: (phi, a) then (phi + a, b) = (phi, a + b). This is the action groupoid of (Z,+) acting on Z/7` |
| `Mor__Kim/.../00_MAP.md` line 109 | `composition (phi, a) then (phi + a, b) = (phi, a + b) checked on all 1747 consecutive pairs of arcs: True` |
| `Mor__Kim/.../00_MAP.md` line 115 | `W1. Tuesday-to-Tuesday loops of exactly 7 days: 719 of 759 ; every loop is a composition of 7: True` |
| `Mor__titi3/.../outputs/T14.txt` line 30 | `composition check failures = 0` |
| `Mor__titi3/.../gen/T14_symmetry.py` | `# verify mult via action: composing maps` / `# verify composition by action` |
| `Mor99__titi2/angel33/limit/maps3/code/a_maps.py` line 38, 47 | `composition law of Aff(Z_K): (a,u)*(b,v) = (a+u b, u v)` ; `composition_law_verified_exhaustively` |
| `Mor99__titi2/angel33/limit/maps4/code/a_maps.py` | the same, rerun |
| `Mor99__titi2/angel33/limit/maps3/code/b_maps.py` line 81 | `composition law testable triples: n with (h_n=a, h_n+1=b) and some n' with h_n'=a+b and s_n' = s_n` |
| `Mor99__titi2/angel33/limit/maps2/code/m2.py` line 25 | `def compose(a, b)` — the composition operator itself |

The FIBER cocycle `F_7 = F_4 o F_3` was tested under the key `S3_4_composition`.
Its recorded result is `not applicable: no consistent law for h = 3 or h = 4 was found in 3.3`
— tested and not refuted, not untested.

## 15. Base State and Control Update / Shift Operators

| file | the line |
|---|---|
| `Mor__29xco7/machine/00_TASKS_AND_EXCLUSIONS.md` | `ThetaHat(b, s) = (theta(b), T_b(s))`, `theta(phi, Delta) = phi + Delta mod 7` |
| `Mor__Kim/.../A7_skew_product_output.txt` | the base map, computed |

## 16. Extended State Space — B x X

| file | the line |
|---|---|
| `Mor__Kim/.../A7_skew_product_output.txt` | `\|X\| = \|B\| x \|F\| = 1139144160` |

Checked here: 70 x 16,273,488 = 1,139,144,160 exactly.

## 17. Admissible Control Signals

| file | the line |
|---|---|
| `Mor__Kim/Kiki2/agent2/out/verify_machine.txt` | `E5 law-admissible successor-set sizes (min,max) 1 7 ; every observed successor inside the admissible set: True` |
| `Mor__Kim/Kiki2/agent2/out/verify_machine.txt` | `E2 law-admissible pairs on occupied cells 104 ; used but not admissible 0 ; admissible but unused 60` |
| `Mor__Kim/Kiki2/EXCLUSIONS.md` / `.../AGENT_EXCLUSIONS.md` | the exclusion sets |

---

## Also included, as the machine's own statement of itself

- `Mor__Kim/Kiki2/MACHINE_STATES_LIST.md` (91,511 B) — the list of machine states
- `Mor__Kim/Kiki2/.../AGENT_MACHINE_NAME.md`, `CLAUDE_MACHINE_NAME.md` — the name, with per-component evidence
- `Mor__Kim/Kiki2/.../AGENT2_MACHINE_CONDITIONS.md`, `CLAUDE_MACHINE_CONDITIONS.md` — the conditions
- `Mor__Kim/Kiki2/.../AGENT_MEALY17.md`, `CLAUDE_MEALY17.md`, `PROGRESS_MEALY17.md` — the 17-state Mealy work
- `Mor__Kim/Kiki/{code,out}/mealy_decompose.*` — the Krohn-Rhodes / Mealy decomposition per segment
- `Mor__Kim/Kiki2/restore/Titi_efff515/robot/automata/` — a2_mealy.py, a2_k13_proof.txt, registry_automata.tsv
- `Mor__Kim/Kiki2/.../CLAUDE_MAIN.md` — contains, at line 13, a prior self-criticism of exactly the
  search-by-name error described at the top of this file

## Not included, and why

The two k=13 DRAT certificates (`k13_v0_free_canon.drat.gz`, 5,925,459 B and
`k13_v2_free_canon.drat.gz`, 7,735,114 B) stay where they are, on branch `Kim` under
`Kiki2/restore/k13_free_canon_REGENERATED/`. They have not been decompressed or
checked here, so nothing in this folder should be read as verifying them.
