# DECISIONS_NEEDED (instruction 10)

Each item: the contradiction, both readings and results, file and line, numbers. The affected line of work is stopped at the point described; both results are kept in the outputs.

## D1: one 2020 break in the text, two in the data
- Instruction 4: "יש הפסקה גדולה ב 2020" (one break).
- Data (`analysis/out/s00_split.txt`, line 2): two gaps in 2020 within O: 39 days (2020-03-17 -> 2020-04-25, after t=1000, excel row 750/749, ids 3234->3235) and 33 days (2020-09-17 -> 2020-10-20, after t=1049, ids 3283->3284). The next largest gap in O is 21 days (2023-10-03 -> 2023-10-24).
- Computed readings (all in `analysis/out/s08_s10_s11_blocks.txt`): V1 split at the 39-day gap (blocks 1001+748, 1747 transitions); V2 at the 33-day gap (1050+699, 1747); V3 both (1001+49+699, 1746); V4 both with the 49 middle rows excluded (1001+699, 1698); V0 no split (1748).
- Step 0 requires one named split. V1 (largest gap) is used as the primary name; the choice is open. All identity counts (I1, I2, I3 = 0) and the structure verdict ("no structure detected") are the same under V0..V4; the counts |T|, |T|-b, min/max and Markov orders differ.

## D2: irreducibility (step 9, S2) depends on the representation
- `analysis/out/s09_irreducibility.txt`, lines 1-11.
- Reading R1 (x, ambient 𝒰): removing c1..c5 enlarges Ω (e.g. c3: 16,273,488 -> 422,610,300). Removing c6 (x1>=1), c7 (x6<=37), c8 (Σs=31), c9 (C∈[1,7]) does NOT enlarge Ω (they are already implied by 𝒰, or Σs telescopes to 31 on every x). Verdict: c6..c9 are redundant.
- Reading R2 (slack, s∈Z^7): removing Σs=31 or any s_i>=0 makes Ω infinite. Verdict: all are irreducible.
- Step 6 (P3) shows that Ω itself is the same in both representations, but the minimality verdict on Σs=31 is opposite. Which constraint set and ambient is canonical for S2 has to be decided.

## D3: the derived CSV contradicts RAW on the unsorted row
- RAW `data_raw/jspreadsheet.xlsx` excel row 3800, id 8316, 1983-04-19: Q..y = 6,12,13,31,34,33 (not increasing).
- Derived `data_raw/stage2_colex_formal.csv`, row id 8316: same Q..y, but `order_ok=1` and `equals_sorted_input=1`, and c5=32, c6=33 (it sorted silently).
- Here the row was fixed explicitly (sorted to 6,12,13,31,33,34, logged in `analysis/out/s00_corrections_exclusions.txt` and in the `correction` column of `rows_raw_annotated.csv`). The row is outside O (regime S4), so no O result depends on it. Whether the derived CSV's flags may be used anywhere needs a decision. Here they are not used.

## D4: instruction 11 ("לכל סשן ריצה אחת ההגבלה היא מינימום 3 דקות")
- Reading A: only one run per session. Reading B: every run must last at least 3 minutes.
- Two runs happened in this session: `zxzx_run.py` (180.5 s) and then `zxzx_regimes.py` (180.5 s). The second run was needed for the user decision of 2026-12-17 (USER_DECISIONS.md), which arrived after the first run. It also writes the errata (`s14_errata.txt`). Both runs satisfy B; under reading A the second run is a violation. Both runs reached the 180 s minimum only by an explicit wait, which is logged. The computation itself took 16.7 s and 0.4 s.

## D5: regime boundaries (user decision 2026-12-17). Only one is forced.
- `analysis/out/s13_regimes.txt`. Criterion: fixed domains θ=(N,K,μ); a cut is feasible iff every row on the left is in D(θ_L) and every row on the right is in D(θ_R). Not tautological: it rejects positions, e.g. 928 of 932 positions at S8|S9. The block-maxima definition (Test A) accepts every partition, so it is not used.
- An a-priori θ exists only for the last regime (𝒰 -> θ=(37,7,1)). For S1..S10, θ can only be learned from the data ([O], block maxima of the derived `segment` label).
- Result (reading 3a): FORCED: S2|S3 (first row of S3 = excel 4386, id 7201, 1972-01-04). NOT forced: S1|S2 (3 feasible cuts, 1971-12-07..12-21), S3|S4 (519), S4|S5 (230), S5|S6 (230), S6|S7 (147), S7|S8 (384), S8|S9 (4, 2004-03-12..03-23), S9|S10 (7, 2009-02-07..02-28), S10|S11 (1749 feasible; forced to 2011-03-05 only under the reading "regime = maximal final run inside 𝒰", witness excel 1751 id 2233 2011-03-01 C=8).
- Reading 3b keeps one duplicate row (in S3). The feasible counts differ by one row (S3|S4: 520). The forced/not-forced verdicts are the same.
- A decision is needed on two points: (a) supply a-priori θ for S1..S10, or accept learned θ with the intervals above; (b) whether the "maximal run" reading fixes the S10|S11 cut.

## D6: φ = t mod 7, ראשון=0
- Reading φ-1: C coded as d=C-1 (bijection, used in Φ). Reading φ-2: phase t mod 7 on the chronological index. The identity "C-1 = t mod 7" fails for 1510 of 1749 records (`s07_identities.txt`). Step 0 asks for one encoding. Φ uses φ-1; φ-2 is kept only as a column. Confirmation is needed.

---

# Round 2 status (2026-12-17). The items above are kept unchanged.

- **D1: decided by the check** (user decision: the gaps themselves decide). Counter-merge with the a-priori identity T2 (h<7) on O: each 2020 gap (39 d 2020-03-17|04-25; 33 d 2020-09-17|10-20) is a justified split, with 0 violations on each side and 1 in the union. Five more junctions are justified the same way: 2020-04-25|05-02 (7 d), 2023-10-03|10-24, 2025-06-12|06-21, 2025-06-21|06-28 and 2026-02-24|03-07. The coarsest valid partition has 8 blocks (1001, 1, 48, 345, 191, 1, 82, 80). V1, V2 and V3 are not valid. See `analysis2/out/s08_decisions_by_check.txt`.
- **D2: still open.** Section 1 fixes the definition (a witness that violates only c_i), not the ambient. In x within 𝒰, c6, c7, c8 and c9 have no witness. In slack, all constraints have one. `analysis2/out/s01_irreducibility.txt`.
- **D3: closed** by F2 (derived file not used).
- **D4: decided by the user.** The 3 minutes are a minimum time budget, not padding. Output completeness is checked.
- **D5: decided by the check (finding).** Forced: 1971-12-14|12-21 and 1971-12-21|1972-01-04 (R1); 1985-07-30|08-02 (T1, first weekday change); T2 holds continuously from 2000-07-04; R1 fails again from 2004-03-23; 2011-03-01|03-05 (R2). The N/K changes inside 1972–1985, 1985–2004 and 2004–2011 are not forced by any a-priori identity: the domain family with free θ is satisfied by one block. The finding is the interval. θ for S1..S10 is not identified.
- **D6: closed.** φ = d mod 7, d = Rata Die, Sunday = 0. Verified (`analysis2/out/s02_calendar_sunday.txt`).
- **D7 (new, open): the agent chose the a-priori identity family {R1 C∉x, R2 r∈Ω_def, T1 same weekday, T2 h<7}.** The texts name no family, and the D1/D5 findings depend on it. Another family, e.g. a weekly gate h≥14 for weekly eras (as in certificate A1a), would give other cuts before 2000. Also, the Hebrew-layer slot set {Tue, Thu, Sat} was taken as the weekdays with more than 100 rows in O. That threshold of 100 is the agent's choice. Thursday (164 rows) is included by it. The 26 residual rows (`s02_calendar_sunday.txt`) depend on this choice.
