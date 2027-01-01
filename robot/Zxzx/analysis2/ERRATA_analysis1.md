# Errata: what in `../analysis/` is superseded by round 2, and why

The files in `../analysis/` are unchanged (no deletion). This list says which statements there are no longer valid.

| analysis/ item | Status | Reason |
|---|---|---|
| `out/s00_freeze.txt` readings φ-1 (d=C−1) and φ-2 (row index t mod 7) of "φ = t mod 7, ראשון=0" | **Superseded** | Neither is the encoding. φ = d mod 7, with d = the calendar day number (Rata Die / `toordinal()`), Sunday = 0. Verified in `analysis2/out/s02_calendar_sunday.txt`. Φ(x,C)=7·rank+(C−1) stays as an encoding of the record, but it is not φ. |
| `out/s07_identities.txt` line "reading φ-2 'C-1 = t mod 7' … 1510/1749" | Superseded (test of a wrong φ) | Same reason |
| `out/rows_raw_annotated.csv` columns `phi1_d`, `phi2_t_mod_7` | Superseded | Same reason |
| Every use of `data_raw/stage2_colex_formal.csv` (s00 CONTRADICTION line, s01 S11 cross-check, s05 z-column check, s07 CSV flags, the `segment` label) | **Superseded** | F2: do not work against the derived file. Round 2 never opens it. |
| `out/s13_regimes.txt` (θ learned from the derived `segment` label) | **Superseded** | F2 and F3: the label is from the derived file and may come from a random-model process. Round 2 uses only a-priori identities, from RAW (`analysis2/out/s04_partition.txt`). |
| `DECISIONS_NEEDED.md` D3 | Closed by F2 | The derived file is not used, so its flags play no role. |
| D2 (irreducibility) | Redone | Under section 1, see `analysis2/out/s01_irreducibility.txt`. Still open, because the ambient is not fixed. |
| D5 (regimes) | Redone | Under section 4, see `analysis2/out/s04_partition.txt`. Now D7. |
| D6 (φ) | Closed | φ = d mod 7, Sunday = 0 |
| `out/s14_errata.txt` | Remains valid | — |
| Everything else in analysis/ (Ω enumeration, P1–P3, I1–I3, Ehrhart, S_7, round trip, O = 1749 from RAW, anomalies) | Remains valid | It is computed from RAW only. |
| `zxzx_run.py`, `zxzx_regimes.py`: the wait to 180 s (`time.sleep`) | Superseded | User decision 2026-12-17 (second): 3 minutes is a minimum time budget, not padding. The scripts and logs in analysis/ are kept as they were. Round-2 scripts have no padding, and completeness is checked in `analysis2/out/s99_output_check.txt`. |
| D1 (2020 gaps) | Decided by the check | `analysis2/out/s08_decisions_by_check.txt` |
