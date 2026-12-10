# Specification for an independent computation (blind replication)

You are an independent analyst. Implement everything below **from scratch** in your own code.

## Hard isolation rules
- Read ONLY the two input files in `INPUT = /tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/input/`:
  `s11.json` and `hebrew_timeline_S11.csv`.
- Write ONLY inside `WORK = /tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work/`.
- Do NOT open, list, search or import anything under `/home/user/Mor`, under any other folder of the scratchpad, or any git history. Do not use the network. Do not commit or push anything.
- Use Python 3 (numpy available; install nothing else unless needed for exact arithmetic).

## Data
- `s11.json`: list of 1,749 records (index n = 0..1748), fields: `date` (ISO civil date), `id`, `x` (6 ascending integers in 1..37),
  `C` (1..7), `rank`, `z`. Field `phi` in this file uses a different convention: IGNORE it.
- `hebrew_timeline_S11.csv` (UTF-8 with BOM), one row per record in the same order; columns used here:
  `civil_date`, `phi(Sun=0)` (civil weekday, Sunday=0 … Saturday=6), `B_year_kind`, `B_leap`, `B_heb_month_no(Nisan=1)`, `B_categories`.
- Transitions: t = 0..1747, from record t to record t+1. "Train" = transitions with t+1 ≤ 1400; "test" = the other 348.

## Definitions (enforce with assertions in code)
1. **Order colex only**: rank_colex(x) = Σ_{k=1..6} C(x_k − 1, k), x ascending. z = 7·rank_colex(x) + C − 1. Verify against stored `z` for all records.
   Lexicographic order is forbidden.
2. **Spaces**: D = {(x, C)} has |D| = 7·C(37,6) = 16,273,488 (index z). Φ: D → S, y = sort(x ∪ {C}) as a multiset,
   m = (y1 − 1, y2 − y1, …, y7 − y6, 37 − y7) ∈ ℤ⁸ (sum 36); |S| = |Φ(D)| = 10,898,616. Never mix an index in D with a vector in S.
3. **j(x, C)** = #{i : x_i < C}.
4. **D_bounded** (hard): cell bounds Q∈[1,24], W∈[2,32], E∈[3,34], R∈[4,35], T∈[7,36], Y∈[11,37] for x = (Q,W,E,R,T,Y);
   holes W ∉ {29,30,31}, T ≠ 8, Y ∉ {12,14}; and R ≥ C. Expected |D_bounded| = 16,211,398, image in S = 10,855,528 (verify).
   Do NOT use any other threshold (E2, E4, E6, E7) as a filter.
5. **Modular invariant**: ΔC_t ≡ Δz_t (mod 7) on all 1,748 transitions (verify).
6. **Edge / interior**: record n+1 is "edge" iff C_{n+1} ∈ x_{n+1} (expected 294 records), else interior.
7. **Nominal transition**: civil weekday(t) = Tue and weekday(t+1) = Sat with h = 4 days, or Sat→Tue with h = 3 days (h = date difference).
   Expected: 1,283 nominal.
8. **Record class cls** (regular / added / replaced), expected 1,517 / 144 / 88:
   - Week = civil Saturday … Friday (Hebrew week of version B at 23:00). Nominal slots of a week: its Saturday (start) and its Tuesday (start + 3).
   - Records on Tue or Sat → regular.
   - Other records are abnormal. For a week with T records and a abnormal records: number added = min(a, max(0, T − 2)), the rest replaced.
     In a week that has both added and replaced, the replaced ones are the abnormal records closest in days to a missing nominal slot of that week
     (ties by date order).
9. **Regimes** (by civil phi of record t+1): TUE = phi 2 (760), SAT = phi 6 (756), SHIFTED_OTHER = otherwise (232).
   **cls regimes of transitions**: regular = the 1,283 nominal transitions; added = transitions whose record t+1 is added (144);
   replaced = record t+1 replaced (88). The remaining 233 transitions belong to S11 (the whole series) and to no cls regime.

## Mandatory planted positive controls
Before running a module on S11, run the identical function on a planted synthetic input of 1,748 transitions that obeys the tested law.
If the control is not recovered 100%, the S11 result of that module is invalid and must not be reported.

## Module P3-ext (operators on z, per regime and on the whole series; regimes = TUE, SAT, SHIFTED_OTHER, all, and the 3 cls regimes)
**P3-ext.1 LCG** z_{t+1} ≡ a·z_t + c (mod M): within each regime take the regime's transitions in order, form consecutive quadruples of pairs
(P_a, P_b, P_c, P_d) with P = (z_t, z_{t+1}), compute g = gcd of det = (y_a − y_b)(x_c − x_d) − (y_c − y_d)(x_a − x_b).
Report g and whether some divisor M > max z of g admits (a, c) consistent with all pairs.
Control: planted LCG with M = 2,324,784 split into two regimes (a1, c1) on TUE transitions and (a2, c2) on all others (a1, a2 invertible mod M);
must recover M and unique (a, c) per regime.

**P3-ext.2 QCG** z_{t+1} ≡ a2·z_t² + a1·z_t + c (mod M):
- Exact solvability of the linear system in (a2, a1, c) modulo each prime power 2, 4, 8, 16, 3, 7, 49, 11, 17, 37, 613, 1889, per regime.
  (16,273,488 = 2⁴·3·7²·11·17·37; 16,211,398 = 2·7·613·1889 and is smaller than max z.)
- Unknown M: G₂ = gcd of det([z², z, 1, z′]) (4×4) over quadruples of pairs: in TUE and SAT, 5,000 deterministic quadruples =
  all consecutive (i,i+1,i+2,i+3) first, then (i,i+s,i+2s,i+3s) for s = 2,3,… in index order until 5,000; in SHIFTED_OTHER all 229 consecutive
  quadruples; in the cls regimes and "all", consecutive quadruples. Report G₂ and any M > max z consistent.
- Control: M_planted = 16,211,383 (prime); coefficients TUE (3,5,7), SAT (11,13,17), SHIFTED_OTHER (19,23,29); z₀ = z₀ of S11 mod M;
  must recover M from G₂ and the coefficients UNIQUELY in each regime.

**P3-ext.3 GF(2)**: each z as a 24-bit vector. Berlekamp–Massey on each bit lane b_i(n), n = 0..1748 (report the 24 linear complexities).
Per regime: does a 24×24 matrix L over GF(2) exist with v_{t+1} = L·v_t on all transitions of the regime? Report rank[v_t] and rank[v_t | v_{t+1}].
Controls: planted Xorshift24 (v ^= v<<7 mod 2²⁴; v ^= v>>9; v ^= v<<8 mod 2²⁴) and LFSR24 (Fibonacci, polynomial x²⁴+x²³+x²²+x¹⁷+1):
recover the exact matrix and, by BM, the minimal polynomial of L on all 24 bits.

## Module P2-fiber
1. For each transition t, the valid fiber of record t+1: all (x′, C′) ∈ D with Φ(x′, C′) = m_{t+1}, kept iff (i) in D_bounded, (ii) j(x′,C′) ≤ 3,
   (iii) (C′ − C_t) ≡ (z′ − z_t) (mod 7). Report the distribution of f_valid on edge (294) and interior (1,454) transitions.
2. Domain: transitions with f_valid ≥ 2 (derive the number from data).
3. Exactly these 12 rules (no others). x_n = x_t, C_n = C_t:
   1 min z′ | 2 max z′ | 3 min L1(x′, x_n) | 4 max |x′ ∩ x_n| | 5 min j′ | 6 min |C′ − C_n| |
   7 (min L1, min z′) | 8 (min L1, max z′) | 9 (max |x′∩x_n|, min z′) | 10 (max |x′∩x_n|, max z′) | 11 (min j′, min z′) | 12 (min |C′ − C_n|, min z′).
   Pairs are lexicographic (second criterion only among ties of the first). Any tie remaining after rules 1–6 = UNDECIDED.
4. Report per regime (TUE / SAT / SHIFTED_OTHER, and the 3 cls regimes) and per rule: correct / undecided / total, train and test.
5. Control: planted chain over the same m_{t+1} values, starting at (x₀, C₀) of S11, where in a fiber with ≥ 2 candidates the chosen one is
   TUE → rule 9, SAT → rule 8, SHIFTED_OTHER → rule 12 (with 1 candidate it is that one); must identify the planted rule 100% in train and test.

## Module P1-cycle
Keys: every non-empty combination (63) of (B_year_kind, B_leap, B_heb_month_no, B_holiday_flag = [B_categories non-empty], B_weekday = civil phi of t+1,
cls of the transition). Fields taken at record t+1. Keys containing cls are evaluated only on the 1,515 transitions that have a cls label; others on all 1,748.
Targets: I_edge(t+1); I[ΔC_t = 0] (232 cases); j_{t+1}. Per row report: #contexts, #repeated contexts (and #transitions they cover), #contradictory contexts.
Control per row: a planted target that is a fixed function of the key on exactly the same contexts must give 0 contradictions.

## Output (write to WORK)
1. `REPORT.md` with exactly: (1) table of planted controls pass/fail per sub-module (P3-ext.1, P3-ext.2, P3-ext.3, P2-fiber, P1-cycle);
   (2) S11 results per regime; (3) epistemic decision:
   - if some rule/operator has 0 contradictions on train (1,400) and test (348): give its closed formula and exact parameters;
   - if all P3-ext and P2-fiber checks fail while all controls pass 100%: state that the family of low-degree generators and visible fiber rules is closed,
     and that given 1,749 observations without access to the hidden internal state of the generator (register/seed wider than the 24 bits of z_n),
     the decidability boundary of reconstructing the full mechanism from the observed series alone has been crossed.
2. `RESULTS.json` with all numbers above (counts, gcds, G₂, solvability table, BM list, ranks, f_valid distribution, per-rule tables, P1 rows, control flags).
3. Your code files.
Report faithfully; if any definition check (expected counts) fails, report the actual number and continue.
