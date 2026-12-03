# Decision log: methodological decisions of v6 (population S11)

Every row records who decided, the justification, and the exact computation that verifies the **consequence** of the decision. A decision is a convention. What can be verified is its consequence; the decision itself is not verified.

| # | Decision | Who decided, and when | Consequence (exact, verified) | Evidence |
|---|---|---|---|---|
| D1 | Time-class resolution = 22 classes (φ_n, φ_n+1, ⌊h/7⌋) | Owner: the specification (section 4, "transition classes: all occurring (φ_n, φ_n+1, w_n+1)") | 4 cones and 2 separations. At 18 classes (w merged): the same 4 cones, but only 1 separation. Thu→Tue ∣ Sat→Mon disappears when the single w = 4 vector joins Thu→Tue | code 7 [P2] |
| D1b | A "remainder block w = 0" (14 classes, 157 transitions) | **Not used in any run of codes 1–7.** It is not in the specification. The claim that it "hides 6 constraints" is not verified here | none | none |
| D2 | Threshold per side (not on the union) | Owner, message of 2026-11-22 ("כן נכנס") | Union rule: 113 separations, 93 of them with a single point on one side. Per side: 2 separations (9 against 9) | code 4 (4.9, 4.11) ; earlier union run recorded in this conversation |
| D3 | A cone enters when M ≥ 8 | Owner, answer to the threshold question ("M ≥ 8 לקונוס") | The 4 cones have M = 9, 9, 9, 12 | code 4 (4.8) |
| D3a | Is M = 9 informative for a cone in dimension 7? | Not a decision. It is a measured fact | Exact count on the actual vectors (general position verified, every 7 of them independent): 494 of 512 sign patterns lie in an open half-space (= W(9,7)). For M = 12: 2,972 of 4,096. A cone of 9 vectors in ℝ⁷ is satisfied by 96.5 % of all sign patterns of the same vectors | code 7 [P1] |
| D4 | Σ_N outside the decision and outside layer IV | Owner, 2026-11-22 | none of codes 4–7 uses Σ_N | codes 4–7 |
| D5 | Exclusion enters the decision | Owner, 2026-11-22 ("נכנס") | 217 exclusions meet the threshold per side (class ≥ 9 points, item ≥ 9 points of the other classes) | code 4 (4.9) |
| D5a | "Gate rule" G1 / G2a–c (exclusion forced by cardinality, pigeonhole) | **Not part of any decision given in this session, and not implemented.** K_type and "frequent item" are not defined | not computed | none |

## Two meanings of "B" and "C"
- **In the specification (section 2):** B = non-autonomous / skew-product Θ depending on (φ_n, h_n+1, m_n, j_n) ; C = extended phase space ℤ₇ × P₁₂₈ × {0..6}.
- **In LOG.md / COMPARISON.md as quoted by the owner:** B = valid constraints only in w = 0 classes ; C = a valid constraint also in w ≥ 1 classes. These two files were not received.
- **Code 4, line [4.11]**, uses the specification's meaning: "not case A ; B versus C not separable".
- **Under the LOG.md meaning, the same output is B:** every constraint is in a w = 0 class, and no w ≥ 1 class reaches the threshold.
