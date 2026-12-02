# נספח א: כרטיס מפרט לכל בדיקה (נוצר אוטומטית מ־spec_v2.json)

מספר בדיקות: 49. כל שדה חובה לכל בדיקה: id, layer, scope, question, claim_type, method, reference, decision_rule, R, G2_group, severity, direction, mutant, calibration, outputs, depends_on, status, consensus, why_needed.

| מצב | מספר |
|---|---|
| BLOCKED-APPROVAL | 8 |
| BLOCKED-D0 | 12 |
| EXCLUDED | 2 |
| READY | 27 |

## L0.1: Is the input the frozen raw file?

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | full file (4,558) |
| שאלה | Is the input the frozen raw file? |
| סוג טענה | data-contract |
| שיטה | sha256 of raw/jspreadsheet.xlsx; abort if it differs from the frozen value |
| נקודת ייחוס | frozen sha256 92ef2eb4...4c3a |
| כלל הכרעה | exact equality |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | flip one byte in a copy; run must abort |
| כיול (G8) | n/a (exact fact) |
| פלטים | manifest line |
| תלויות | — |
| מצב | READY |
| קריטריוני קונצנזוס | R11 (FAIR, ACM badging) |
| למה נדרש | every number must trace to one input |

## L0.2: Parse all rows: 9 columns, integer values, all dates parse (mixed formats)

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | full file (4,558) |
| שאלה | Parse all rows: 9 columns, integer values, all dates parse (mixed formats) |
| סוג טענה | data-contract |
| שיטה | explicit parser; count rows, nulls, types; no silent coercion |
| נקודת ייחוס | 4,558 rows expected from the file itself |
| כלל הכרעה | 0 nulls, 0 parse failures, else abort |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | parse_report.json |
| תלויות | — |
| מצב | READY |
| קריטריוני קונצנזוס | R11, R12 |
| למה נדרש | parsing errors silently change every result |

## L0.3: Duplicate dates or ids?

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | full file (4,558) |
| שאלה | Duplicate dates or ids? |
| סוג טענה | data-contract |
| שיטה | exact counts |
| נקודת ייחוס | 0 |
| כלל הכרעה | report count; any duplicate stops the run until resolved by the owner |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | dup_report.json |
| תלויות | L0.2 |
| מצב | READY |
| קריטריוני קונצנזוס | R10, R11 |
| למה נדרש | duplicates break the time axis |

## L0.4: Is every row strictly increasing Q<W<E<R<T<y?

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | full file (4,558) |
| שאלה | Is every row strictly increasing Q<W<E<R<T<y? |
| סוג טענה | data-contract |
| שיטה | exact check per row; list every violating row (expected: 1983-04-19) |
| נקודת ייחוס | 0 violations |
| כלל הכרעה | report every violation verbatim; never sort silently; handling decided by owner and written into D0 |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | unsorted_rows.csv |
| תלויות | L0.2 |
| מצב | READY |
| קריטריוני קונצנזוס | R10, R11 (data provenance) |
| למה נדרש | branch 2 sorted silently (C10) |

## L0.5: Time axis = Rata Die; dates strictly increasing after chronological ordering

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | full file (4,558) |
| שאלה | Time axis = Rata Die; dates strictly increasing after chronological ordering |
| סוג טענה | data-contract |
| שיטה | RD = days since 0001-01-01 + 1 (Reingold & Dershowitz); assert strictly increasing |
| נקודת ייחוס | strict monotonicity |
| כלל הכרעה | assert; abort on failure |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | rd column in canonical table |
| תלויות | L0.2, L0.3 |
| מצב | READY |
| קריטריוני קונצנזוס | R9 (time direction) |
| למה נדרש | row index is not time (REV, 26 checks) |

## L0.6: Gap word in days

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Gap word in days |
| סוג טענה | description |
| שיטה | differences of RD; full histogram and the ordered word |
| נקודת ייחוס | none (description) |
| כלל הכרעה | none: description only |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | gap_word.txt, gap_hist.json |
| תלויות | L0.5, L0.8 |
| מצב | READY |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | time as data (layer 3) |

## L0.7: One regime partition S1..S11, boundaries as intervals

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | full file (4,558) |
| שאלה | One regime partition S1..S11, boundaries as intervals |
| סוג טענה | data-contract |
| שיטה | primary: documented changes from D0. Fallback (only if D0 has none): signature per record = (largest value admissible in Q..y, largest Abc, Abc disjoint from Q..y); boundary = interval from last record compatible with old signature to first record incompatible with it |
| נקודת ייחוס | D0 |
| כלל הכרעה | exactly one partition for the whole project; every boundary reported as an interval |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L0.7.json + claim card L0.7 |
| תלויות | L0.4, L0.5 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R10 (internal validity), R1 |
| למה נדרש | branch 2 used three contradicting partitions |

## L0.8: S11 = last maximal run of records with Abc <= 7

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | S11 = last maximal run of records with Abc <= 7 |
| סוג טענה | data-contract |
| שיטה | scan backward from the last record while Abc <= 7 |
| נקודת ייחוס | definition (model-free) |
| כלל הכרעה | report n, first and last date; expected 1,749, 2011-03-05..2026-11-07 (verified in REPORT_v2 [0]) |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | S11.csv + sha256 |
| תלויות | L0.5 |
| מצב | READY |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | the scope of every primary claim |

## L0.9: Manifest: every output has sha256, producing script, input sha

| שדה | ערך |
|---|---|
| שכבה | 0 |
| היקף | all outputs |
| שאלה | Manifest: every output has sha256, producing script, input sha |
| סוג טענה | data-contract |
| שיטה | make all regenerates everything; manifest diff |
| נקודת ייחוס | previous manifest |
| כלל הכרעה | byte-identical rerun |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | MANIFEST.sha256 |
| תלויות | L0.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R11 (ACM 'Results Reproduced') |
| למה נדרש | no pasted output without code (G9) |

## L1.1: |Delta| = C(37,6) = 2,324,784; |D| = 7 C(37,6) = 16,273,488

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D = Delta x K |
| שאלה | /Delta/ = C(37,6) = 2,324,784; /D/ = 7 C(37,6) = 16,273,488 |
| סוג טענה | theorem |
| שיטה | closed form + exhaustive enumeration |
| נקודת ייחוס | binomial theorem |
| כלל הכרעה | enumeration equals closed form |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | enumerate C(36,6); must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | L1_space.json |
| תלויות | — |
| מצב | READY |
| קריטריוני קונצנזוס | R6 (universal claim by full enumeration) |
| למה נדרש | baseline code L0 = n log2/D/ |

## L1.2: Gap map, incidence map, colex rank, lex rank are bijections

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D |
| שאלה | Gap map, incidence map, colex rank, lex rank are bijections |
| סוג טענה | theorem |
| שיטה | exhaustive: image size and inverse round-trip on all of Delta |
| נקודת ייחוס | Knuth TAOCP 4A (combinatorial number system) |
| כלל הכרעה | image size = /Delta/ and round trip exact |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | off-by-one in rank; must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.2.json + claim card L1.2 |
| תלויות | L1.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 |
| למה נדרש | z is an address only |

## L1.3: (Delta, componentwise <=) is isomorphic to J([6]x[31]); rank x -> sum(x_i - i); height 186

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D |
| שאלה | (Delta, componentwise <=) is isomorphic to J([6]x[31]); rank x -> sum(x_i - i); height 186 |
| סוג טענה | theorem |
| שיטה | cite Stanley EC1 ch.3; verify rank function and covering relation exhaustively |
| נקודת ייחוס | Stanley 2012, EC1 ch.3 |
| כלל הכרעה | exhaustive agreement |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.3.json + claim card L1.3 |
| תלויות | L1.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 |
| למה נדרש | lattice metrics in layer 3 |

## L1.4: Moebius function: mu(I,J) = (-1)^|J\I| if [I,J] boolean, else 0

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D |
| שאלה | Moebius function: mu(I,J) = (-1)^/J\I/ if [I,J] boolean, else 0 |
| סוג טענה | theorem |
| שיטה | cite theorem for distributive lattices; exhaustive verification on every interval of small analogues J([a]x[b]), a<=3, b<=5 (all intervals), not on samples |
| נקודת ייחוס | Stanley 2012, EC1 ch.3 |
| כלל הכרעה | theorem + exhaustive analogue agreement |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.4.json + claim card L1.4 |
| תלויות | L1.3 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 (no sampling, SAMPLE 9) |
| למה נדרש | branch 2 gave three different sampled answers |

## L1.5: Aut(Delta) trivial; Aut and anti-Aut of the product order Delta x K = {id, mu_x x mu_K} = Z2

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D |
| שאלה | Aut(Delta) trivial; Aut and anti-Aut of the product order Delta x K = {id, mu_x x mu_K} = Z2 |
| סוג טענה | theorem |
| שיטה | proof via J(P disjoint-union C6) (REPORT_v2, item 5); brute force on analogue |
| נקודת ייחוס | Birkhoff duality; REPORT_v2 [8] |
| כלל הכרעה | proof + analogue count 1 aut, 1 anti-aut |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | claim Z2xZ2 must be refuted by id x mu_K counterexample |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.5.json + claim card L1.5 |
| תלויות | L1.3 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 |
| למה נדרש | correct statement replaces the false Z2xZ2 |

## L1.6: Ehrhart: lattice points L(t) = C(t+6,6); L(31) = C(37,6). Continuous volume 31^6/6! is NOT a size of the system

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D |
| שאלה | Ehrhart: lattice points L(t) = C(t+6,6); L(31) = C(37,6). Continuous volume 31^6/6! is NOT a size of the system |
| סוג טענה | theorem |
| שיטה | cite + exhaustive count for t = 0..31 |
| נקודת ייחוס | Beck & Robins 2015 |
| כלל הכרעה | exact agreement for every t |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.6.json + claim card L1.6 |
| תלויות | L1.2 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 |
| למה נדרש | replaces the volume claim |

## L1.7: Counting references used later, all exact

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D and D x D |
| שאלה | Counting references used later, all exact |
| סוג טענה | counting-reference |
| שיטה | (a) marginal of each x_k and each gap g_k over Delta by enumeration; (b) row sum distribution; (c) overlap: #{(x,y): /x cap y/ = j} = C(37,6) C(6,j) C(31,6-j) closed form; (d) lattice L1 distance distribution over Delta x Delta by dynamic programming over coordinates (not by enumerating 5.4e12 pairs); (e) share of D with a in x = 6/37 by enumeration |
| נקודת ייחוס | enumeration / closed form |
| כלל הכרעה | closed form equals enumeration where both exist; DP verified against brute force on analogue Delta(12,4) |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | drop one term in DP; analogue check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.7.json + claim card L1.7 |
| תלויות | L1.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R7 (explicit discrete reference), K5 |
| למה נדרש | every later comparison needs an exact reference |

## L1.8: Identity appendix: every row-wise predicate with N_viol(D) = 0 (e.g. sum of gaps = 36, D1-D11, G1-G3 of branch 2)

| שדה | ערך |
|---|---|
| שכבה | 1 |
| היקף | D |
| שאלה | Identity appendix: every row-wise predicate with N_viol(D) = 0 (e.g. sum of gaps = 36, D1-D11, G1-G3 of branch 2) |
| סוג טענה | identity |
| שיטה | N_viol(P) = #{(x,a) in D : not P} by full enumeration; N_viol = 0 -> appendix with short proof |
| נקודת ייחוס | full enumeration |
| כלל הכרעה | N_viol = 0 -> identity, never counted as a finding |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | predicate with one strict inequality loosened must give N_viol > 0 |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L1.8.json + claim card L1.8 |
| תלויות | L1.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R4 (TAUT 349) |
| למה נדרש | tautologies were reported as findings |

## L2.1: Every S11 record lies in D

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Every S11 record lies in D |
| סוג טענה | fact |
| שיטה | exact membership test |
| נקודת ייחוס | D |
| כלל הכרעה | count of non-members (expected 0) |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | falsifiable: any non-member breaks it |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L2.1.json + claim card L2.1 |
| תלויות | L0.8, L1.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | precondition for every code on D |

## L2.2: E1: no repeated record (x,a) in S11

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | E1: no repeated record (x,a) in S11 |
| סוג טענה | fact |
| שיטה | exact count of repeats of x and of (x,a) |
| נקודת ייחוס | counting share: none needed for the fact itself |
| כלל הכרעה | report counts; fact, not law |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | falsifiable |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L2.2.json + claim card L2.2 |
| תלויות | L2.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R4 |
| למה נדרש | the only E-rule that is a plain fact |

## L2.3: E2-E7: violation count, counting reference, severity, one-sided code, direction

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | E2-E7: violation count, counting reference, severity, one-sided code, direction |
| סוג טענה | candidate-law |
| שיטה | for each rule P: k = violations in S11; expected share n/D\D_P///D/; one-sided code (gain credited only if k/n < /D\D_P///D/) |
| נקודת ייחוס | exact share of D\D_P in D (REPORT_v2 [3]) |
| כלל הכרעה | law iff direction = deficit AND net gain >= k_alpha after log2 R; else 'description of observed range' |
| R (גודל משפחת החיפוש) | declared per rule BEFORE rerun and including every variant tried in earlier branches |
| חבורה מותרת (G2) | from D0 (E4,E5,E7 depend on value labels) |
| חומרה (G1) | /D\D_P///D/ reported (0.009%..0.19%) |
| כיוון | deficit / excess / none |
| מוטנט (G7) | two-sided code variant must be rejected by the checker |
| כיול (G8) | G8 with a rule NOT holding in S11 |
| פלטים | outputs/L2.3.json + claim card L2.3 |
| תלויות | L2.1, L1.7 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R4, R7, R8, R5 |
| למה נדרש | branch 2 marked them PASS; the old protocol's code rewarded violations |

## L2.4: Marginals of x_k, gaps g_k, row sum, vs exact counting marginals

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Marginals of x_k, gaps g_k, row sum, vs exact counting marginals |
| סוג טענה | candidate-structure |
| שיטה | code length of S11 under the per-coordinate marginal code with parameters coded (two-part) or prequential KT, vs L0 |
| נקודת ייחוס | L1.7(a,b) |
| כלל הכרעה | structure iff net gain >= k_alpha after log2 R; otherwise description |
| R (גודל משפחת החיפוש) | number of marginal families declared (x_k, g_k, sum) x code variants |
| חבורה מותרת (G2) | from D0 |
| חומרה (G1) | n/a |
| כיוון | reported (which values over/under-represented) |
| מוטנט (G7) | planted marginal shift must be found (G8) |
| כיול (G8) | G8 levels |
| פלטים | outputs/L2.4.json + claim card L2.4 |
| תלויות | L1.7 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R7, R8; replaces SORT 34 and STAT on marginals |
| למה נדרש | correlations of sorted coordinates measure the sorting |

## L2.5: t-coverage (t = 2,3,4) of S11

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | t-coverage (t = 2,3,4) of S11 |
| סוג טענה | description |
| שיטה | exact counts of covered t-subsets; Schoenheim bound shown for context only |
| נקודת ייחוס | none for a decision |
| כלל הכרעה | none: description (no decision rule exists for this question) |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | coverage.json |
| תלויות | L2.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | REPORT_v2 item 31 |

## L2.6: Coupling: rows with Abc in x (294) vs counting share 6/37 (n*6/37 = 283.6)

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Coupling: rows with Abc in x (294) vs counting share 6/37 (n*6/37 = 283.6) |
| סוג טענה | candidate-structure |
| שיטה | one-sided/two-sided two-part code on the indicator, declared before run |
| נקודת ייחוס | L1.7(e) |
| כלל הכרעה | net gain >= k_alpha after log2 R |
| R (גודל משפחת החיפוש) | 1 if declared now |
| חבורה מותרת (G2) | from D0 (requires Abc and Q..y to share labels) |
| חומרה (G1) | n/a |
| כיוון | reported |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L2.6.json + claim card L2.6 |
| תלויות | L1.7 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R7, R8 |
| למה נדרש | replaces 'Abc vs product structure' with a defined rule |

## L2.7: Stabilizer of the set of S11 gap vectors under S7; minimal removals for a non-trivial stabilizer

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Stabilizer of the set of S11 gap vectors under S7; minimal removals for a non-trivial stabilizer |
| סוג טענה | fact |
| שיטה | for each of the 5,039 non-identity permutations: largest invariant subset = union of complete orbits; exact |
| נקודת ייחוס | exact |
| כלל הכרעה | report the stabilizer and the minimum removal count |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | S7 acts on gaps g0..g6 (declared) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L2.7.json + claim card L2.7 |
| תלויות | L2.1 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 |
| למה נדרש | precise version of 'data break S7' |

## L2.8: mu-symmetry of the set: |S11 cap mu(S11)|

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | mu-symmetry of the set: /S11 cap mu(S11)/ |
| סוג טענה | fact |
| שיטה | exact |
| נקודת ייחוס | exact |
| כלל הכרעה | report count |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L2.8.json + claim card L2.8 |
| תלויות | L2.1, L1.5 |
| מצב | READY |
| קריטריוני קונצנזוס | R6 |
| למה נדרש | defined symmetry fact |

## L2.9: Descriptive tables: frequencies, min, max, means vs exact counting means (E[x_k] = 38k/7)

| שדה | ערך |
|---|---|
| שכבה | 2 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Descriptive tables: frequencies, min, max, means vs exact counting means (E[x_k] = 38k/7) |
| סוג טענה | description |
| שיטה | exact |
| נקודת ייחוס | counting mean (labelled as such) |
| כלל הכרעה | none: description |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L2.9.json + claim card L2.9 |
| תלויות | L2.1, L1.7 |
| מצב | READY |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | DESC 331 kept, without PASS |

## L3.1: Calendar description: weekdays, gap word, schedule changes

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Calendar description: weekdays, gap word, schedule changes |
| סוג טענה | description |
| שיטה | exact tables from RD |
| נקודת ייחוס | none |
| כלל הכרעה | none: description |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L3.1.json + claim card L3.1 |
| תלויות | L0.6 |
| מצב | READY |
| קריטריוני קונצנזוס | R9, R10 |
| למה נדרש | time is the date itself (K3) |

## L3.2: Calendar functional rules: Abc_t (and each component feature) = f(d_t mod m), m <= M

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Calendar functional rules: Abc_t (and each component feature) = f(d_t mod m), m <= M |
| סוג טענה | candidate-law |
| שיטה | two-part code: log2 R + table cost (m log2 7) + exceptions (log2(n+1) + log2 C(n,k) + k log2 6); prequential exact-match counts reported alongside |
| נקודת ייחוס | baseline n log2 7 (counting code for Abc) |
| כלל הכרעה | net gain >= k_alpha after log2 R (governs); prequential matches are descriptive |
| R (גודל משפחת החיפוש) | M x (number of targets) declared |
| חבורה מותרת (G2) | Abc labels: relabelling-invariant (table code) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8: plant f(d mod m) for a declared m at each level |
| פלטים | outputs/L3.2.json + claim card L3.2 |
| תלויות | L0.5, L1.7 |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R7, R8, R9, R3; replaces chi2/ANOVA (stage1_time, abc_clock) |
| למה נדרש | exact calendar question |

## L3.3: Exact minimal period of the gap word and of Abc

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Exact minimal period of the gap word and of Abc |
| סוג טענה | fact |
| שיטה | failure function (Knuth-Morris-Pratt 1977) |
| נקודת ייחוס | exact |
| כלל הכרעה | report minimal period; a period > n/2 means 'no period' |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L3.3.json + claim card L3.3 |
| תלויות | L0.6 |
| מצב | READY |
| קריטריוני קונצנזוס | R6; replaces Fine-Wilf misuse |
| למה נדרש | REPORT_v2 item 12 |

## L3.4: Context (memory-k) codes on Abc and on overlap j_t, k <= k_max

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Context (memory-k) codes on Abc and on overlap j_t, k <= k_max |
| סוג טענה | candidate-structure |
| שיטה | prequential KT code (universal code; no claim about generation) vs counting code; order selection pays log2 R |
| נקודת ייחוס | Abc: n log2 7; overlap: exact reference P(j) = C(6,j)C(31,6-j)/C(37,6). The decomposition log2 C(37,6) = [code j] + log2 C(6,j) + log2 C(31,6-j) makes any gain on j an exact gain on the full x |
| כלל הכרעה | net gain >= k_alpha after log2 R |
| R (גודל משפחת החיפוש) | (k_max+1) x targets |
| חבורה מותרת (G2) | overlap: invariant under every relabelling of [37]; Abc: invariant |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8: plant order-k dependence at each level |
| פלטים | outputs/L3.4.json + claim card L3.4 |
| תלויות | L1.7 |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R7, R8, R9 (Dawid), R5 |
| למה נדרש | replaces 'consecutive vs all pairs' p-values (lattice_path) |

## L3.5: Affine maps x_{t+1} = a x_t + b over Z_37 acting element-wise on the set (AGL(1,37))

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Affine maps x_{t+1} = a x_t + b over Z_37 acting element-wise on the set (AGL(1,37)) |
| סוג טענה | candidate-law |
| שיטה | for each (a,b): exact match counts and two-part code of exceptions |
| נקודת ייחוס | counting code |
| כלל הכרעה | net gain >= k_alpha after log2(37*36) |
| R (גודל משפחת החיפוש) | 37 x 36 = 1,332 |
| חבורה מותרת (G2) | requires labels 1..37 mapped to Z_37 (declared in D0) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8 |
| פלטים | outputs/L3.5.json + claim card L3.5 |
| תלויות | L1.7 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R7, R8 |
| למה נדרש | defined version of 'affine over GF(37)' |

## L3.6: Lattice operations: x_{t+1} = (x_t meet u) join v; x_{t+1} = mu(x_t)

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Lattice operations: x_{t+1} = (x_t meet u) join v; x_{t+1} = mu(x_t) |
| סוג טענה | candidate-law |
| שיטה | exact match counts; code of exceptions |
| נקודת ייחוס | counting code |
| כלל הכרעה | net gain >= k_alpha after log2 R |
| R (גודל משפחת החיפוש) | declared (u,v range) before run |
| חבורה מותרת (G2) | order-dependent: from D0 |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8 |
| פלטים | outputs/L3.6.json + claim card L3.6 |
| תלויות | L1.3 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R7, R8 |
| למה נדרש | defined lattice class |

## L3.7: S7 on gaps: g_{t+1} = sigma(g_t)

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | S7 on gaps: g_{t+1} = sigma(g_t) |
| סוג טענה | candidate-law |
| שיטה | exact match counts for each of 5,040 permutations; code of exceptions |
| נקודת ייחוס | counting code |
| כלל הכרעה | net gain >= k_alpha after log2 5040 |
| R (גודל משפחת החיפוש) | 5,040 |
| חבורה מותרת (G2) | declared action on gaps |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8 |
| פלטים | outputs/L3.7.json + claim card L3.7 |
| תלויות | L1.2 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R7, R8 |
| למה נדרש | defined permutation class |

## L3.8: Autonomous finite-state machines, q <= q_max states, output = function of state

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Autonomous finite-state machines, q <= q_max states, output = function of state |
| סוג טענה | candidate-law |
| שיטה | G10 feasibility table first (search cost; log2 R vs maximum attainable gain at n = 1,749); run only classes that can pass |
| נקודת ייחוס | counting code |
| כלל הכרעה | net gain >= k_alpha after log2 R |
| R (גודל משפחת החיפוש) | number of machines with q states over the declared output alphabet |
| חבורה מותרת (G2) | output alphabet from D0 |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8 |
| פלטים | outputs/L3.8.json + claim card L3.8 |
| תלויות | L1.7 |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R7, R8; Gold 1978 (hardness) |
| למה נדרש | replaces undefined 'Mealy machines' |

## L3.9: Encoding-free transition metrics: overlap, lattice L1, slack L1, Abc difference vs exact references

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Encoding-free transition metrics: overlap, lattice L1, slack L1, Abc difference vs exact references |
| סוג טענה | candidate-structure |
| שיטה | code of the metric sequence vs exact reference distribution (L1.7 c,d) |
| נקודת ייחוס | L1.7(c,d) |
| כלל הכרעה | net gain >= k_alpha after log2 R |
| R (גודל משפחת החיפוש) | number of metrics x code variants |
| חבורה מותרת (G2) | overlap: all relabellings; L1: order-dependent (D0) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8 |
| פלטים | outputs/L3.9.json + claim card L3.9 |
| תלויות | L1.7 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R5, R7, R8; replaces ENC 151 (z, dz) |
| למה נדרש | z is an address |

## L3.10: Linear complexity of Abc over GF(7) (Berlekamp-Massey)

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Linear complexity of Abc over GF(7) (Berlekamp-Massey) |
| סוג טענה | candidate-structure |
| שיטה | BM with declared map {1..7} -> GF(7); profile; repeated for all 7! relabellings and reported as a range |
| נקודת ייחוס | exact count of sequences with given linear complexity over GF(q) (Gustavson 1976; Niederreiter 1988) |
| כלל הכרעה | code length of the LFSR description vs n log2 7, net gain >= k_alpha |
| R (גודל משפחת החיפוש) | 7! relabellings x 1 |
| חבורה מותרת (G2) | relabelling-dependent: reported over all 7! |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | G8: planted LFSR |
| פלטים | outputs/L3.10.json + claim card L3.10 |
| תלויות | L0.8 |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R5, R7, R8 |
| למה נדרש | replaces Fisher g on index |

## L3.11: Ordinal patterns (Bandt-Pompe)

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Ordinal patterns (Bandt-Pompe) |
| סוג טענה | excluded |
| שיטה | EXCLUDED: Abc has ties in 95% of windows of length 6 (REPORT_v2 [10]); no tie-free, label-invariant scalar series is defined |
| נקודת ייחוס | n/a |
| כלל הכרעה | n/a |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L3.11.json + claim card L3.11 |
| תלויות | — |
| מצב | EXCLUDED |
| קריטריוני קונצנזוס | R5 |
| למה נדרש | re-admit only if D0 defines a natural tie-free scalar series |

## L3.12: Longest chain / antichain in the lattice order along time (Dilworth, Mirsky)

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Longest chain / antichain in the lattice order along time (Dilworth, Mirsky) |
| סוג טענה | description |
| שיטה | exact (patience-type algorithm on the poset) |
| נקודת ייחוס | none for a decision |
| כלל הכרעה | none: description |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | order-dependent (D0) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L3.12.json + claim card L3.12 |
| תלויות | L1.3 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | REPORT_v2 item 32 |

## L3.13: Calibration (G8) for every candidate class L2.3-L2.6, L3.2-L3.10

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Calibration (G8) for every candidate class L2.3-L2.6, L3.2-L3.10 |
| סוג טענה | calibration |
| שיטה | plant a declared rule (not holding in S11) in a copy of S11 at each level; run the identical pipeline |
| נקודת ייחוס | planted truth |
| כלל הכרעה | report detection threshold per class; a class with no detection at 100% is reported as blind |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | itself |
| פלטים | outputs/L3.13.json + claim card L3.13 |
| תלויות | L2.3, L3.2, L3.4, L3.5, L3.6, L3.7, L3.8, L3.9, L3.10 |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R3 |
| למה נדרש | without it 'not found' has no content |

## L3.14: Prospective confirmation (G11)

| שדה | ערך |
|---|---|
| שכבה | 3 |
| היקף | S11 (1,749, chronological, d = Rata Die) |
| שאלה | Prospective confirmation (G11) |
| סוג טענה | confirmation |
| שיטה | every rule found is frozen with sha and tested on records dated after freeze_date |
| נקודת ייחוס | frozen rule |
| כלל הכרעה | pre-declared: rule confirmed iff it keeps net gain >= k_alpha on the prospective set at its pre-declared size |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L3.14.json + claim card L3.14 |
| תלויות | L3.13 |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R1 (secondary-data prereg.), R9 |
| למה נדרש | S11 was already explored; only new records are unseen |

## L4.1: Per regime: L0.4 facts, membership in its own space D_r, repeats

| שדה | ערך |
|---|---|
| שכבה | 4 |
| היקף | each regime S1..S10 separately |
| שאלה | Per regime: L0.4 facts, membership in its own space D_r, repeats |
| סוג טענה | fact |
| שיטה | as L2.1-L2.2 on D_r; D_r defined from D0 (N_A, K, Abc disjoint or not) |
| נקודת ייחוס | D_r |
| כלל הכרעה | exact counts |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L4.1.json + claim card L4.1 |
| תלויות | L0.7 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R10 (no pooling; POOL 245 dropped) |
| למה נדרש | full data set without crossing regimes |

## L4.2: Per regime descriptive tables (as L2.9, L3.1)

| שדה | ערך |
|---|---|
| שכבה | 4 |
| היקף | each regime separately |
| שאלה | Per regime descriptive tables (as L2.9, L3.1) |
| סוג טענה | description |
| שיטה | exact |
| נקודת ייחוס | counting means on D_r |
| כלל הכרעה | none: description |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L4.2.json + claim card L4.2 |
| תלויות | L4.1 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | S2 has 3 records: description only |

## L4.3: Retrospective confirmation of S11 rules on S10, S9

| שדה | ערך |
|---|---|
| שכבה | 4 |
| היקף | regimes with a declared mapping from D |
| שאלה | Retrospective confirmation of S11 rules on S10, S9 |
| סוג טענה | confirmation |
| שיטה | only rules whose mapping D -> D_r is declared before looking at S10/S9 |
| נקודת ייחוס | frozen rule |
| כלל הכרעה | as L3.14 |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L4.3.json + claim card L4.3 |
| תלויות | L3.13, L4.1 |
| מצב | BLOCKED-D0 |
| קריטריוני קונצנזוס | R9, R10 |
| למה נדרש | REPORT_v2 item 19 |

## L4.4: Pooled 4,558-row series

| שדה | ערך |
|---|---|
| שכבה | 4 |
| היקף | full file |
| שאלה | Pooled 4,558-row series |
| סוג טענה | excluded |
| שיטה | EXCLUDED: crosses regimes with different spaces (acf1 of Abc 0.507 pooled vs 0.055 in S11) |
| נקודת ייחוס | n/a |
| כלל הכרעה | n/a |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L4.4.json + claim card L4.4 |
| תלויות | — |
| מצב | EXCLUDED |
| קריטריוני קונצנזוס | R10 |
| למה נדרש | POOL 245 |

## L5.1: Claim checker: every claim card has all fields and passed G1-G12

| שדה | ערך |
|---|---|
| שכבה | 5 |
| היקף | all claims |
| שאלה | Claim checker: every claim card has all fields and passed G1-G12 |
| סוג טענה | process |
| שיטה | automatic; rejects missing field, unfrozen spec sha, literal in result field |
| נקודת ייחוס | this spec |
| כלל הכרעה | 0 rejected cards in the final report |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L5.1.json + claim card L5.1 |
| תלויות | L0.9 |
| מצב | READY |
| קריטריוני קונצנזוס | R12 |
| למה נדרש | gates enforced by machine, not by the agent's judgement |

## L5.2: Unit tests and implementation agreement (former IMPL 128) in CI

| שדה | ערך |
|---|---|
| שכבה | 5 |
| היקף | code |
| שאלה | Unit tests and implementation agreement (former IMPL 128) in CI |
| סוג טענה | process |
| שיטה | tests + mutation run: every test has a mutant that fails it |
| נקודת ייחוס | n/a |
| כלל הכרעה | all tests pass; all mutants killed |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L5.2.json + claim card L5.2 |
| תלויות | — |
| מצב | READY |
| קריטריוני קונצנזוס | R12 (DeMillo et al. 1978) |
| למה נדרש | unit tests are not findings |

## L5.3: Blind run + human statistical review

| שדה | ערך |
|---|---|
| שכבה | 5 |
| היקף | spec and report |
| שאלה | Blind run + human statistical review |
| סוג טענה | process |
| שיטה | executor sees spec and decision rules, not expected values; named statistician reviews spec before run and report after |
| נקודת ייחוס | n/a |
| כלל הכרעה | written review on file |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L5.3.json + claim card L5.3 |
| תלויות | — |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | R2 (MacCoun & Perlmutter 2015); peer review |
| למה נדרש | agent review is not independent |

## L5.4: Single corrections register

| שדה | ערך |
|---|---|
| שכבה | 5 |
| היקף | all earlier branches |
| שאלה | Single corrections register |
| סוג טענה | process |
| שיטה | one table: id, original value, corrected value, code, output sha, first place corrected |
| נקודת ייחוס | n/a |
| כלל הכרעה | no duplicate corrections; every earlier claim mapped (disposition_2287.csv) |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L5.4.json + claim card L5.4 |
| תלויות | — |
| מצב | READY |
| קריטריוני קונצנזוס | R11 |
| למה נדרש | corrections were done four times in branch 2 |

## L5.5: Robustness (multiverse): every claim under all pre-declared code variants and parameter values

| שדה | ערך |
|---|---|
| שכבה | 5 |
| היקף | report |
| שאלה | Robustness (multiverse): every claim under all pre-declared code variants and parameter values |
| סוג טענה | process |
| שיטה | report the full grid; a claim stands only if it holds across the declared grid |
| נקודת ייחוס | Steegen et al. 2016 |
| כלל הכרעה | declared before run |
| R (גודל משפחת החיפוש) | 1 (no selection) |
| חבורה מותרת (G2) | n/a (fact about the file) |
| חומרה (G1) | n/a |
| כיוון | n/a |
| מוטנט (G7) | corrupt one input value; check must FAIL |
| כיול (G8) | n/a (exact fact) |
| פלטים | outputs/L5.5.json + claim card L5.5 |
| תלויות | — |
| מצב | BLOCKED-APPROVAL |
| קריטריוני קונצנזוס | robustness / multiverse analysis |
| למה נדרש | a result tied to one arbitrary choice does not survive review |
