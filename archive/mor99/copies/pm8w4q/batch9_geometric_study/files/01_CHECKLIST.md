# Methodology checklist: Master Synthesis Document, population S11 (N = 1,749)

Source: your message 70 in the intake log (`00_INTAKE_LOG.md`). Duplicates in the source are merged: every item appears **once**, and the "sources" column lists every place in message 70 where it appears, so nothing is lost.

**Places in message 70 (labels used in the "sources" column)**
- **[EL]** — the paragraph "הפרדה קשיחה של שכבות" (Epistemic Layering), layers I–IV.
- **[ST]** — "טבלת מעמד לכל טענה".
- **[ID]** — "ספר זהויות סגורות (34)".
- **[PM]** — "מטריצת התאמה דו־כיוונית".
- **[L2]** — "שכבה II: אילוצי שיכון" and "התנהגות ההעתקות בתוך תאים".
- **[UN]** — "איחוד כל התגליות לפי תחום".
- **[SC]** — "סגירת זהויות וקשרים".
- **[CL]** — "מפת זהויות ואיזון".
- **[SEP]** — "הפרדה מוחלטת בין מרחב האפשרויות למימוש".
- **[HO]** — "רישום חורים, ניוונים וכוח נמוך".
- **[RE]** — "עקיבות שחזור".
- **[L3]** — "שכבה III" (both paragraphs with this title).
- **[L4]** — "שכבה IV" (both paragraphs with this title).
- **[CD]** — "מילון אילוצים" (the 4-row table).
- **[A6]** — "ארכיטקטורת 6 שכבות" (table).
- **[AN]** — "4 עוגנים מחייבים".
- **[HC]** — "מיפוי אילוצים קשיחים".
- **[NX]** — "כיצד זה משרת מציאת נקודות הבאות" (3 steps).

**Status values**
- ☐ open
- ◐ in progress
- ☑ done (the proof is the referenced file or line)
- ⛔ blocked (the missing input is named)
- ⚠ conflict found (the evidence is named)

---

## 0. Process
| ID | Item | Sources | Status |
|---|---|---|---|
| 0.1 | Intake log: full list of everything received from you | instruction 1 | ☑ `00_INTAKE_LOG.md` |
| 0.2 | Methodology checklist with duplicates merged | instruction 2 | ☑ this file |
| 0.3 | Mark each finished step here, with the proof | instruction 3 | ◐ ongoing (last update: codes 4 rerun, 5 rerun, 6 new) |
| 0.4 | Population fixed: S11 only, N = 1,749, n = 0..1748, 1,748 steps | heading, [EL] | ☑ codes 3, 4, 5 |
| 0.5 | Obtain `REPORT.pdf` (T1–T17, R1–R2, E1–E10, D1, the 34 identities, sections 5, 6.4, 8, 9) | [EL] [ST] [ID] [PM] [L2] [UN] [SC] [L3] [L4] | ⛔ not received → replaced by own computation where possible (owner's instruction 'compute yourself'): ledger Z01–Z19, B, T(m) in code 6 ; T1–T17, R1–R2, E1–E10, D1 remain undefined |
| 0.6 | Obtain `system_report/`, `investigation8_v4/`, `investigation8_v5/`, or confirm that the branches `investigation8_time_coupling` / `investigation8_time_element` are meant | [UN] | ⛔ not found ; integration uses `geometric_study` (codes 1–6) |
| 0.7 | Obtain the missing formula after "כל צעד חוקי חייב לעמוד בחיתוך" | [NX] | ⛔ missing ; 12.1 built from the constraints actually computed (code 4, 4.10) |
| 0.8 | Identify the numbered studies "01–18", "07, 11, 12, 13", "layers I–X", "the missing input file for 01" | [ST] [CD] [L4] | ⛔ not identified |

## 1. Architecture of the document
| ID | Item | Sources | Status |
|---|---|---|---|
| 1.1 | Map the 4 epistemic layers (I–IV) onto the 6 architecture layers (1–6) in one table, so that every object has exactly one layer | [EL] [A6] | ☐ |
| 1.2 | Layered graph structure, not a flat list of scripts; state for each layer how it connects to the next | [A6] | ☐ |
| 1.3 | Hard separation: "space of possibilities" (S = P₁₂₈ ∩ Λ) versus "observed realisation" (S11); every passage from the space to S11 is shown as a conditional subset with support and size | [SEP] [EL] | ☐ |

## 2. Layer I: the pure mathematical object (status: proof / certificate; independent of S11)
| ID | Item | Sources | Existing evidence | Status |
|---|---|---|---|---|
| 2.1 | Λ = ℤ⁸ ∩ {Σm = 36}, Q = 36Δ₇, lattice points, interior, faces | [EL] [A6] | code 3, A1–A3 | ☐ integrate |
| 2.2 | D = X × [7], Φ, Ψ = (Φ, j) injective, piecewise formula | [EL] [A6] | code 3, B1–B4 | ☐ integrate |
| 2.3 | Fibres f(m), D_j, S_dup, S_r; \|S\| = 10,898,616 | [EL] [A6] | code 3, A5–A6 | ☐ integrate |
| 2.4 | P₁₂₈: V- and H-representations (79 / 128 / 465), f-vector, Ehrhart L(t), h* | [EL] [A6] | codes 1, 2 | ☐ integrate |
| 2.5 | Lattice convexity S = P₁₂₈ ∩ Λ | [EL] | code 1, L1 ; code 2, L1 | ☐ integrate |
| 2.6 | Pulling triangulation, 2,915 simplices (and the exact placing triangulation, 5,198) | [EL] [A6] | codes 1, 2 (T0–T4) ; code 4 (4.5) | ☐ integrate |
| 2.7 | Facet families F1–F7 | [EL] | code 1, K2 | ☐ integrate |
| 2.8 | Aut(P₁₂₈) = {id} (coordinate permutations: verified ; general affine lattice automorphisms: **to verify**) | [EL] [A6] | code 3, C1 covers coordinate permutations only | ☑ code 6 [I2]: colour refinement discrete (207 classes) → combinatorial and affine automorphism group trivial |
| 2.9 | Root lattice A₇ = V₀ ∩ ℤ⁸ | [EL] [A6] | definition | ☐ |
| 2.10 | Stratification of S over the carrier faces: "954 carrier faces" (**to verify**: number of faces of P₁₂₈ carrying points of S) | [EL] | none | ☑ code 6 [I1]: 954 faces carry points of S (confirmed) |
| 2.11 | Stratification of S by dim F(m) and by T(m) (**T(m) not defined in the text**) | [EL] [A6] | none | ☑ code 6 [I1]: DEFINITION (mine) T(m) := set of tight facets ; strata by dim F(m) and by \|T(m)\| |
| 2.12 | Edge graph, L1 move metric, distances | [A6] | code 4 (4.5) | ☐ integrate |

## 3. Layer II: kinematic constraints (status: algebraic necessity)
| ID | Item | Sources | Existing evidence | Status |
|---|---|---|---|---|
| 3.1 | L1: v_n ∈ A₇ (1,748 / 1,748) | [L2] [L3] [HC] [CD] | code 4 (4.10) | ☐ integrate |
| 3.2 | L2: non-expansion in L1, on D × D and on the 1,528,626 = C(1749,2) pairs of S11 | [L2] [L3] [CL] | code 4: all n against all of D ; **all pairs of S11: to run** (removed from code 3 by your earlier decision; to be re-added only as a kinematic lemma, not as a metric) | ☑ code 6 [II1]: 0 violations on all 1,528,626 pairs ; code 4 (4.10): all n against all of D |
| 3.3 | L3: isometry inside a cell D_j; "829 / 829 steps with j_n = j_n+1" (**to verify**) | [L2] [L3] | code 4 (4.10): all n against all of D | ☑ code 6 [II2]: 829 of 1,748 steps with j_n = j_n+1, equality in all 829 (confirmed) ; [II1]: 721,354 same-cell pairs, all equal |
| 3.4 | L4: C ∈ x ⇒ f = 1 ; otherwise f ≥ j + 1 ; S_dup ⊂ ∂P₁₂₈ | [L3] [CD] [HC] | code 4 (4.10): all 16,273,488 pairs | ☑ code 4 (4.10) ; code 6 [I4]: \|S_dup\| = 2,638,944, all with f = 1, all on the boundary |
| 3.5 | h_n+1 ≡ φ_n+1 − φ_n (mod 7) | [L2] [CD] | code 4 (4.1) | ☐ integrate |
| 3.6 | Local affinity in a cell, m = A_j u + b_j, "equal singular values for every j" (**to verify**) | [L2] | none | ☑ code 6 [I5]: A_j = Dif·P_j ; characteristic polynomials of A_jᵀA_j equal for all 7 cells (exact) → identical singular values (confirmed) |
| 3.7 | Global non-affinity (R2) ; L2-expansion ratio "up to 1.85" (**to verify**) | [L2] [L3] | code 3, E8 (non-affinity witness) | ⚠ code 6 [II3]: maximal ratio ‖Δm‖₂/‖(Δx,ΔC)‖₂ over all pairs of S11 = √(94/25) ≈ 1.939, not 1.85 ; in y coordinates the ratio never exceeds 1 ; code 3 E8: non-affinity witness |
| 3.8 | Order-only invariants j, f, [C ∈ x] under strictly increasing g (e.g. v²) ; lattice dependence of P₁₂₈ and norms | [L2] | code 4 (4.2b) | ☐ integrate |
| 3.9 | "Maximal diameter 32" / "d_M ∈ {1..32}": **⚠ for S11 steps the computed range is ½‖v‖₁ ∈ {3..30}** (code 5, D3) ; diameter of S still to compute | [CD] [L3] | code 5, D3 | ☑ resolved: diameter of S = 32 (code 6 [I3]) ; S11 steps ½‖v‖₁ ∈ {3..30} (code 5 [D3]) — two different objects, both correct |

## 4. Layer III: empirics of the observed trajectory (status: data / count)
| ID | Item | Sources | Existing evidence | Status |
|---|---|---|---|---|
| 4.1 | All 1,749 states distinct | [L3] [L4] | code 4, line 3 ; code 5, D0 | ☐ integrate |
| 4.2 | Ψ⁻¹(m_n, j_n) = (x_n, C_n) for 1,749 / 1,749 | [L4] | code 4, section 1 | ☐ integrate |
| 4.3 | Distribution of fibres f and of dim F(m) | [L3] | code 4 (3A, 3C, 4.3) | ☐ integrate |
| 4.4 | "77 of 128 facets hit" (**to verify**) | [L3] | none | ☑ code 6 [III2]: 77 of 128 (confirmed) |
| 4.5 | Observed transition graphs ; "133 nodes" (**to verify**: which graph) | [L3] [CD] | code 4 (4.4: 424 face pairs) ; code 5, D2 | ☑ code 6 [III3]: 133 = distinct carrier faces among the 1,749 states (confirmed) ; 424 face-transition pairs |
| 4.6 | "Single overlap of an alternative fibre member: record 755 versus record 455" (**to verify**) | [L4] | none | ☑ code 6 [III5]: exactly one case, record 755 / record 455, C' = 6 (confirmed) |
| 4.7 | Covering chain, overlaps, blocks | [A6] | none (not defined in the text) | ⛔ definition |
| 4.8 | Degenerate sizes, e.g. number of vertices of P₁₂₈ occurring in E_φ ; sparse cells | [HO] | none | ☑ code 6 [III4]: states that are vertices of P₁₂₈: 0 |

## 5. Layer IV: transition mechanism and time coupling (status: hypothesis / open / decided under assumptions)
| ID | Item | Sources | Existing evidence | Status |
|---|---|---|---|---|
| 5.1 | Time coordinates (φ_n, φ_n+1, ⌊h/7⌋), transition classes, the 7 transitions with h ≥ 7 | [A6] [L4] | code 4 (4.1) | ☐ integrate |
| 5.2 | Θ: candidates for m_n+1 after L1–L4 and after the constraints | [L4] [NX] | code 4 (4.10) | ☑ code 4 (4.10), rerun: minimum 80 candidates (cone of Mon→Sat) ; **correction: the earlier '≥ 51,965' was a summary error (minimum of maxima)** |
| 5.3 | Markov property, dependence on φ_n, h_n, feedback, contextual dependence | [L4] | code 5, D2 (functionality only) | ☐ |
| 5.4 | Comparison with reference models Σ_N, uniform on D, uniform on S. **⚠ Conflict with your earlier decision** "Σ_N outside the decision, no statistics": to be confirmed whether these enter as description only | [L4] [A6] [HO] | archived v2 (rejected) | ☑ owner's decision: Σ_N does not enter layer IV |
| 5.5 | Decision criteria ; v4 versus v5 (and v6) methodological gaps | [A6] | archive v4, v5 ; code 4 = v6 | ☐ |
| 5.6 | Open decision in v6: threshold per side versus M = n_A + n_B (93 of 113 separations have one point on a side) | (v6) | code 4 (4.7–4.11) | ☑ owner's decision applied: threshold per side ; code 4 rerun (exit 0, 592 s): 2 separations, 4 cones |
| 5.7 | Exclusion as a constraint (never decided) | (message 65) | not implemented | ☑ owner's decision applied: exclusion enters ; code 4 (4.9): 217 exclusions meeting the threshold per side |
| 5.8 | Epistemic boundary statement: what is closed and what is [OPEN] | [L4] | none | ☐ |

## 6. External layer (layer 5)
| ID | Item | Sources | Status |
|---|---|---|---|
| 6.1 | R₂₅₀₅ and the 756 additional records ; identity \|S11\| + 756 = \|R₂₅₀₅\| (note: your heading says "population S11"; this enters only as an external layer) | [EL] [ID] [A6] | ☐ |
| 6.2 | Known versus Open table: missing files, unreproduced runs, gaps between documents and versions | [ST] [A6] [RE] | ☐ |

## 7. Status table for every claim
| ID | Item | Sources | Status |
|---|---|---|---|
| 7.1 | Every result labelled: proof / exhaustive verification / data-fact / open | [ST] [EL] | ☐ |

## 8. Closure ledger (double counting)
| ID | Item | Sources | Status |
|---|---|---|---|
| 8.1 | The 34 identities of REPORT.pdf section 8 | [ID] [SC] [AN] | ◐ the 34 of REPORT.pdf not received ; own ledger of 19 identities, all hold (code 6 [Z01]–[Z19]) |
| 8.2 | \|D\| = Σ_{m∈S} f(m) = Σ_j \|D_j\| = Σ_a M_aa = 16,273,488 (M not defined in the text) | [CL] [ID] | ☑ code 6 [Z01]–[Z02] (M_aa undefined in the text; replaced by Σ_j \|D_j\|) |
| 8.3 | N − 1 = 1,748 steps. "Σ_n v_n = 0": **⚠ false as written** — Σ_n v_n = m_1748 − m_0 (telescoping) ; what is 0 is the coordinate sum of every v_n | [CL] | ⚠ confirmed by code 6 [Z11]: Σ v_n = (0, −3, 13, −1, 2, −2, −4, −5) = m_1748 − m_0 ≠ 0 ; [Z12]: coordinate sum 0 for all 1,748 steps |
| 8.4 | Incidence closure: row sums = column sums, traces of BᵀB | [CL] [SC] | ☑ code 6 [III6], [Z14]–[Z15], with B DEFINED (mine) as state × facet incidence |
| 8.5 | Euler (f-vector), Ehrhart (Σh* = volume, h*₁ = L(1) − 8) | [ID] | ☑ code 6 [Z08] (Euler) ; code 2 [N2] (Ehrhart) |
| 8.6 | Every decomposition (layers, cells, faces, time runs) sums exactly to \|D\|, \|S\|, N or N − 1 | [AN] | ☐ |

## 9. Point ↔ finding ↔ layer matrix ; incidence B and relations G = BᵀB
| ID | Item | Sources | Status |
|---|---|---|---|
| 9.1 | From object to findings: point of Q ∩ Λ, pair (x, C), point m ∈ S, vertex (79), facet (128), state m_n, step v_n, record of R₂₅₀₅ | [PM] | ☐ |
| 9.2 | From finding to support and source: T1–T17, R1–R2, E1–E10, L1–L4, D1 → code, output, SHA-256 | [PM] | ⛔ T, R, E, D not defined without REPORT.pdf (L1–L4 known) |
| 9.3 | Incidence matrix B (point × finding) and G = BᵀB | [SC] [A6] | ☑ code 6 [III6]: B (1749 × 128) and G = BᵀB, DEFINITION (mine) |

## 10. Integration of all discoveries by domain
| ID | Item | Sources | Status |
|---|---|---|---|
| 10.1 | Merge `system_report`, `geometric_study`, `investigation8_v4`, `investigation8_v5` and every further investigation: what holds on the whole space, on the maps, on the series | [UN] | ⛔ (0.6) ; `geometric_study` available |
| 10.2 | Inventory of the other folders in the repository (`investigation3`, `investigation6`, `investigation7`, `analysis_scripts`, `discrete_combinatorial_system`, `examiner_*`, branches) and which belong to S11 / 36Δ₇ | [UN] | ☐ |

## 11. Constraint dictionary (4 rows) and hard constraints
| ID | Item | Sources | Status |
|---|---|---|---|
| 11.1 | Row "lattice and simplex": m_n+1 ∈ S (10,898,616) | [CD] [HC] | ☐ verify and integrate |
| 11.2 | Row "insertion cells j": L4 ; "tested empirically in 12 ; in 11, 13" | [CD] | ⛔ (0.8) for the numbered studies |
| 11.3 | Row "step vector": v_n ∈ A₇, diameter 32, mod-7 identity | [CD] | ⚠ (3.9) |
| 11.4 | Row "faces and dimension": S_dup ⇒ ∂P₁₂₈ ; "transition graph with 133 nodes" ; "tested in 07, 13" | [CD] | ☐ / ⛔ (0.8) |
| 11.5 | Structural relations inside a record or fibre (inner, j, f) | [HC] | ☐ |
| 11.6 | Time-axis constraints (when h or φ obey known class rules) | [HC] | ☐ |

## 12. Next point and next combination
| ID | Item | Sources | Status |
|---|---|---|---|
| 12.1 | Candidate space = intersection of the constraints (formula missing, 0.7) | [NX] | ⛔ |
| 12.2 | Reconstruction (x_n+1, C_n+1) = Ψ⁻¹(m_n+1, j_n+1) ; choice inside the fibre when f > 1 | [NX] | ☐ |
| 12.3 | Hard rule versus selection rule ; the reduction 32.22 M → 10.89 M → subset | [NX] | ☐ |
| 12.4 | Layer 6, "prediction engine": transition rule, allowed steps, ranking of points in the horizon. Current verified state: no transition law found (code 4: at least 51,965 candidates remain ; code 5) — this layer is [OPEN] | [A6] | ☐ |

## 13. Holes, degeneracies, low power
| ID | Item | Sources | Status |
|---|---|---|---|
| 13.1 | Degenerate or empty sizes, sparse cells | [HO] | ☐ |
| 13.2 | Low power of Σ_N on small subsets (statistical; see 5.4) | [HO] | ☑ removed: Σ_N not used (owner's decision, 5.4) |
| 13.3 | Multiple comparisons: "495 measures are not 495 independent tests" (source of the 495: **to identify**) | [HO] | ⛔ (0.8) |

## 14. Reproducibility, provenance, manifest
| ID | Item | Sources | Status |
|---|---|---|---|
| 14.1 | Unified SHA-256 manifest: every raw input, every script, every intermediate and final output | [RE] [AN] | ☐ |
| 14.2 | Seeds (none in the current codes 1–5) ; library versions (Qhull / scipy, numpy, pycddlib/GMP, lrs, Normaliz, Fraction / Bareiss) | [AN] | ☐ |
| 14.3 | Every table, matrix and graph in the document points uniquely to script, input, data version and SHA-256 ; missing or unreproduced items are recorded as status | [RE] | ☐ |

## 15. Final product
| ID | Item | Sources | Status |
|---|---|---|---|
| 15.1 | Master Synthesis Document, written only from verified outputs, with every claim labelled | all | ☐ |
| 15.2 | Commit and push ; package | process | ☐ |
