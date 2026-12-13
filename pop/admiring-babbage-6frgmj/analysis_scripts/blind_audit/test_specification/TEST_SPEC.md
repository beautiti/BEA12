# Test specification (blind)

This list states WHAT to compute. It deliberately contains no expected values.

## Inputs (the only data)
- `data/jspreadsheet.xlsx` — raw table, Sheet1. Header: id, date, Q, W, E, R, T, y, Abc (two trailing empty columns). Cell types are mixed (numbers / strings; dates as datetime or 'dd/mm/yyyy' strings). Parse carefully and report any parsing issue.
- `data/segments.csv` — the structural segmentation: segment, start_date, end_date (inclusive), N_A, K, separation.

## Shared definitions (used by many tests)
- A row belongs to segment S if start_date <= date <= end_date.
- "S11" = rows of segment S11, ordered chronologically (oldest first), indexed 0..n-1.
- "Window W328" = rows with id in 3649..3976 inclusive. Report its row count and date range. Tests on W328 must be reported in TWO orders: (a) chronological (oldest first) and (b) reverse-chronological (newest first).
- x = (Q, W, E, R, T, y). For S11: N_A = 37, K = 7 (from segments.csv).
- Delta = { x in Z^6 : 1 <= Q < W < E < R < T < y <= 37 }. D = Delta x {1..7}.
- rank(x) = C(Q-1,1) + C(W-1,2) + C(E-1,3) + C(R-1,4) + C(T-1,5) + C(y-1,6)   (C = binomial, C(a,b)=0 if a<b)
- z(x, Abc) = K * rank(x) + (Abc - 1)
- Unranking: Abc = (z mod K) + 1; rank = z div K; for k = 6..1: x_k = 1 + max{ c >= k-1 : C(c,k) <= rem }, rem -= C(x_k - 1, k).
- A_gap = 7x6 matrix with rows e1, e2-e1, e3-e2, e4-e3, e5-e4, e6-e5, -e6. b_gap = [-1,0,0,0,0,0,37]^T, b_slack = [-1,-1,-1,-1,-1,-1,37]^T. G = A_gap x + b_gap, S = A_gap x + b_slack.
- Filters: E1 = no duplicate (x,Abc) rows in a set; E2 = Abc not in {R,T,y}; E3 = pos(Abc in sorted [Q,W,E,R,T,y,Abc]) <= 4 and its stated equivalent R >= Abc; E4 = Q <= 23; E5 = y >= 11; E6 = (T-Q > 4) and (y-W > 4); E7 = 41 <= Q+W+E+R+T+y <= 182.
- Phi_Axiomatic = (1<=Q<W<E<R<T<y<=37) and (1<=Abc<=7) and sum(G)==36 and sum(S)==31.
- Where a statistic is ambiguous (standard deviation, ordering, frequency cut), compute and print EVERY listed variant, each labelled.
- Print exact integers where possible; floats with at least 10 significant digits.

## Tests

T01 — |Delta|: count by full enumeration and by C(37,6). |K| = 7. |D| by enumeration-based count and by 7*C(37,6).
T02 — Vol = 31^6 / 6!: print 31^6, 6!, exact fraction, decimal to 12 places.
T03 — Row counts: total rows in the file; rows per segment S1..S11; rows in W328 and its first/last date.
T04 — Per segment: given N_A; observed max and min over Q..y; observed max/min Abc; given K; count of rows with any value > N_A or Abc > K.
T05 — Filters on S11: number of rows passing each of Phi_Axiomatic, E1 (duplicates count), E2, E3 (both forms; for the pos-form print results for both tie conventions: Abc placed before equal values / after equal values), E4, E5, E6, E7, and the conjunction Phi_Axiomatic & E1..E7. List every failing row (date, x, Abc, failed filters). Also count S11 rows with Q <= 24.
T06 — Over all of D (full enumeration): pass/reject counts and percentage (6 decimals) of each of E2, E3, E4, E5, E6, E7 separately; |Delta_eff| = tuples in Delta passing E4&E5&E6&E7; |D_eff| = states passing E2..E7; ratios n_S11/|D| and n_S11/|D_eff| (10 decimals and as %). Check whether E3 pos-form equals R>=Abc over all of D (count disagreements, both tie conventions). Check sum(G)==36 and sum(S)==31 over all of Delta (count failures).
T07 — Print A_gap, its rank, 1_7^T A_gap. For every S11 row: G, S; counts of rows with sum(G)==36, sum(S)==31, and [0,1,1,1,1,1,0]·G == y-Q.
T08 — E_supp (6x37), E_supp[k, v-1] = C(v-1,k)*C(37-v,5-k): compute by formula AND by enumeration of Delta (count of tuples with x_{k+1} = v); print full matrix, number of differing cells, row sums, column sums, and C(36,5). Also compute Ehrhart polynomial count L(t) = number of lattice points of t*(standard 6-simplex) = C(t+6,6) at t=31 and compare with |Delta|.
T09 — Bounds: over Delta, min and max of each coordinate and of the row sum. Over S11: min/max of each coordinate; row-sum min, max, mean, std (ddof=0 and ddof=1). Count Delta tuples with Q > 23 (enumeration) and test closed forms C(13,6) and C(14,6) against it; same for y < 11 vs C(10,6). Also states (x7).
T10 — Transfer tests on S11 (index 0..n-1). Splits: halves A (first 874 / last 875), halves B (first 875 / last 874), parity by 0-based index (even / odd), parity by 1-based index (even / odd), thirds (0..582, 583..1165, 1166..n-1). For each part: n, set of sum(G) values, set of sum(S) values, mean z, std z (ddof=0 and ddof=1), mean row sum, mean rank.
T11 — S11 marginals: mean, std (ddof=0 and 1), min, max of each of Q..y; theoretical means k*38/7 for k=1..6; mean, min, max of each gap g1..g7 where G=[g1..g7]; for each column, the list of values in [min,max] never observed. Contingency: number of distinct (Q,W) pairs observed, out of C(37,2), and max pair frequency; number of distinct (Q,W,E) triples, out of C(37,3), and max triple frequency.
T12 — Bijection: for ALL rows of the file, using each row's segment N_A and K: rank, z, decode z back; report how many rows are not strictly increasing as given, max |error| in z, rank, Abc, x (compare decoded x to the row as given and to the row sorted). Distinct z in S11. Additionally, over the full D of S11 (all z in 0..|D|-1): decode then re-encode, count mismatches; confirm decode output always lies in Delta.
T13 — Transitions on S11 (chronological) and W328 (both orders). dz_t = z_{t+1} - z_t; dx_t = x_{t+1} - x_t; d2z_t = z_{t+1} - 2 z_t + z_{t-1}. Report: number of steps; mean dz; std dz (ddof 0 and 1); min, max dz; ||dx||_1 mean/min/max; ||dx||_inf mean/min/max; count of steps with 1_7^T(G_{t+1}-G_t) != 0; Corr(z_t, dz_t) (pairs t=0..n-2); Corr(dz_t, dz_{t+1}); Corr(z_t - mean(z), d2z_t) (t=1..n-2); mean of dz at even and odd 0-based step index; high-frequency energy share of dz: periodogram |rfft(dz - mean(dz))|^2, share of power at frequency f > 0.25 cycles/step, printed in variants: (i) DC excluded, f>0.25; (ii) DC excluded, f>=0.25; (iii) no mean removal, DC included, f>0.25.
T14 — Symmetry: J_rev (6x6 anti-identity), J_rev_7. mu_x(x) = -J_rev x + 38*1_6; mu_K(Abc) = 8 - Abc. Over all Delta: mu_x maps into Delta (failures), involution (failures), G(mu_x x) == J_rev_7 G(x) and S(mu_x x) == J_rev_7 S(x) (failures); mu_K involution on {1..7}; mu_x and mu_K commute on D; order of the group generated and its isomorphism type (by multiplication table). Dual-rank claim rank(mu_x(x)) == 2,324,783 - rank(x): count tuples in Delta where it holds. Over S11 rows: count rows whose mu_x image is in Delta with sum(G)=36, sum(S)=31. Alternative operator 39 - x: count S11 rows whose image stays in [1,37]. Apply both 38-x and 39-x (then sort) to [2,17,19,21,26,31] and print.
T15 — Entropy/coding with >= 12 decimals (use exact integer arithmetic / decimal module): log2 C(37,6); log2 7; log2 |D|; 6*log2 37; 6*log2 37 + log2 7; difference; ratio.
T16 — Matrices on S11 (chronological): X_coord = [Q,W,E,R,T,y,Abc] (n x 7): rank; det of first 7 rows (exact, integer arithmetic, and float). M_inc (n x 37, 1 if v in x): rank, row sums set, all singular values (print all 37), top 5, min. M_abc one-hot (n x 7). M_full = [M_inc | M_abc]: rank; check M_inc 1_37 - 6 M_abc 1_7 = 0.
T17 — Lattice (Delta, componentwise <=): verify meet/join closure on (a) all pairs of S11 rows and (b) 10^6 random pairs from Delta; rank function r(x)=sum(x_k - k): min, max; bottom and top elements and their colex rank. Möbius function: compute exactly by recursion mu(x,x)=1, mu(x,y) = -sum_{x<=w<y} mu(x,w) on at least 900 intervals [x,y] in Delta with y_k - x_k in {0,1,2} (several base points x, including [1..6], and bases with adjacent coordinates); compare with the claimed formula: mu = (-1)^{sum(y-x)} if all y_k-x_k in {0,1}, else 0. Print number of intervals tested, number of disagreements, and the first 10 disagreements. Interval size: compare |[x,y]| by enumeration with prod(y_k - x_k + 1) on intervals where x_{k+1} > y_k for all k, and on intervals where that fails (count agreements/disagreements in each group).
T18 — D2 (4x6 second-difference matrix). D2 x over all S11 rows (4n values): mean, min, max. Rigidity: is x recovered uniquely from rank (check: number of distinct rank among distinct x in S11, and injectivity of rank on all Delta); from z for (x,Abc); from 5 coordinates + row sum (check over all Delta for each choice of the omitted coordinate). Canonical shift T(z) = (z+1) mod |D|: cycle structure (number of cycles and length). Repeated z values in S11.
T19 — Perturbation: for each S11 row, each coordinate, each of +1/-1: count perturbed vectors that remain in Delta and those that leave it; for those that remain, verify sum(G)==36 and that exactly two adjacent gaps change by +1/-1. Also print the specific case [2,17,19,21,26,31] with E set to 17.

## Output rules
- One standalone script per test: `tests/Txx_<name>.py`.
- One command per test, all listed in `run_all.sh`. Each command writes stdout+stderr to `outputs/Txx.txt` directly.
- Do not edit outputs after they are produced.
