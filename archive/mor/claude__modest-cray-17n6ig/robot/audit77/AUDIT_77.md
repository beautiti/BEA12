# דוח ביקורת: 77 קובצי האוטומטים (Mor99, ענף Titi)

**המפרט:** 𝓢 = (𝒯, r, {Ω_r}, {M1–M4}, {SH1–SH5}, AP1, Θ), כפי שהוא מנוסח ב-titi2 (`angel33/formal_map/SYSTEM_MAP_FORMAL.md`). titi2 הוא נקודת הייחוס ונקודת ההשוואה.

**הקבצים:** ‏73 בקטגוריה B01 ו-4 בקטגוריה B02 (11_transducer).

## 1. מתודולוגיה

**שיטת הבדיקה:**
- כל קובץ, וכל רכיב בקובץ שיש לו כמה מצבים, עובר 10 בדיקות.
- תוצאה בינארית לכל בדיקה: **PASS**, **FAIL**, או **—** (הבדיקה לא חלה על הקובץ).
- היקפי החריגה מחושבים ב-[code/extents.py](code/extents.py). הפלט ב-[out/extents_out.txt](out/extents_out.txt), עם הקודים E1–E10.

| בדיקה | החוק | FAIL כאשר |
|---|---|---|
| Z1 | ‏𝒯: t_n, ‏h_n (ZT1–ZT2) | ‏t_n או h_n מוחלפים באינדקס שורה n (חלוקה, חלון או מרחק לפי שורה) |
| Z3 | ‏ZT3, הגדרה 2.4 | קלט הזמן לא כולל את hd_{n+1}, ולכן פסילת יום טוב (S6–S11) לא מיוצגת |
| CLS | הגדרות 2.5–2.6 | מחלקת השבוע העברי חסרה, או שאינה הכלל הקנוני של `records.csv` |
| Z4 | ‏ZT4, הגדרה 2.7 | שימוש ב-id שמתעלם מהפיצול 1999-08-24 / 1999-08-31 |
| R | הגדרות 3.2–3.3, ‏SH5 | פרמטרים של משטר אחר, איחוד משטרים, או אי-הבחנה בין סוג I לסוג II |
| A1 | ‏AP1, הגדרה 9.1 | יחידת החישוב לא נחתכת באירועי האיפוס, או שהאיפוס מתעלם מ-ρ_beg ∈ H_n |
| Ω | ‏M1–M4, הגדרות 1.3, 4.1, 4.2 | חישוב על D_r במקום על Ω_r, פירוק של x, או C מנותק מ-x |
| SH | ‏SH1–SH5 | הפרה של ‏Σg, ‏Σm, ‏ΣΔg = 0, ‏ΣΔm = 0 או ‏ΔC ≡ Δz (mod K) |
| ERR | Errata | ‏μ(x) = 39 − x, ‏Dual_Rank הישן, מביוס בלי x_k + 1 < x_{k+1}, נפח סימפלקס שגוי |
| Γ | ‏DN1 | מבנה סטטי (P₁₂₈, ‏A₇, קונוסים, הדרה, תכונות המכל) מוצג כמחולל של s_{n+1} |

**אירועי האיפוס בבדיקה A1, לפי טבלת AP1 ב-titi2:** כל אירוע מאפס את מה שרשום לצידו.
- **חילוף משטר:** N_A, ‏K, ‏Ω, ‏M1–M4.
- **1 בינואר בתקופה השנתית:** ‏ord של id. לא חל על S11.
- **שבוע עברי חדש:** מונה המשבצות והמחלקה. נבדק דרך CLS.
- **הפסקה, h ≥ 7 (S8–S11) או h ≥ 14 (S1–S7):** גבול בלוק, כלומר H_n.

**כלל ההכרעה:**

| הכרעה | הכלל |
|---|---|
| **פסול** | יש FAIL ב-A1, ב-R או ב-Γ, פירוק של x, חישוב על D_r, או נוסחה או פרמטר שגויים |
| **חלקי** | אין FAIL מהסוגים האלה. ה-FAIL היחיד הוא Z1, Z3, CLS, או "C מנותק מ-x" כשהחישוב הוא מסנן אילוצים על סדרת השורות |
| **תקין** | כלי מדידה של המרחב, או כלי בדיקה לוגי (בודק RUP, ביקורת עם מכונה שתולה), בלי FAIL |

## 2. קטגוריות הכשל

| קטגוריה | תוכן |
|---|---|
| 1 | עיוורון לציר הזמן: Z1, ‏Z3, ‏CLS, ‏Z4 |
| 2 | ערבוב משטרים ופרמטרים: R |
| 3 | מרקוביות או רציפות ללא איפוס: A1 |
| 4 | ניתוק C מ-x, ‏D_r במקום Ω_r, פירוק x: ‏Ω, ‏SH, ‏ERR |
| 5 | מבנה סטטי כמחולל של Θ: Γ |

## 3. מטריצה בינארית: 77 קבצים × 10 בדיקות

| # | קובץ | Z1 | Z3 | CLS | Z4 | R | A1 | Ω | SH | ERR | Γ | הכרעה |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [c8_control.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_control.py) | — | — | — | — | PASS | — | — | — | PASS | — | **תקין** |
| 2 | [c8_control_out.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_control_out.txt) | — | — | — | — | PASS | — | — | — | PASS | — | **תקין** |
| 3 | [c8_mealy.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_mealy.py) | PASS | FAIL | FAIL | — | FAIL | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 4 | [c8_reset_first_steps.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_reset_first_steps.py) | PASS | FAIL | FAIL | — | PASS | PASS | — | — | PASS | — | **חלקי** |
| 5 | [c8_reset_first_steps_out.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_reset_first_steps_out.txt) | PASS | FAIL | FAIL | — | PASS | PASS | — | — | PASS | — | **חלקי** |
| 6 | [c8_rupcheck](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_rupcheck) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 7 | [c8_rupcheck.c](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi1/computations/c8_rupcheck.c) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 8 | [t2_c1_c1b_out.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1_c1b_out.txt) | PASS | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | — | **פסול** |
| 9 | [t2_c1_mealy_reset.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1_mealy_reset.py) | PASS | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 10 | [t2_c1b_mealy_freestart.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1b_mealy_freestart.py) | PASS | FAIL | FAIL | — | PASS | PASS | FAIL | — | PASS | PASS | **חלקי** |
| 11 | [t2_c1c_mealy_all.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1c_mealy_all.py) | PASS | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | — | **פסול** |
| 12 | [t2_c1c_out.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1c_out.txt) | PASS | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | — | **פסול** |
| 13 | [t2_c1d_out_k14_17.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1d_out_k14_17.txt) | PASS | FAIL | FAIL | — | PASS | PASS | FAIL | — | PASS | PASS | **חלקי** |
| 14 | [t2_c1e_out_k17_v0_notimeout.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/angel/Tomi2/computations/t2_c1e_out_k17_v0_notimeout.txt) | — | — | — | — | — | — | — | — | — | — | **חלקי** |
| 15 | [T4_mealy.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/T4_mealy.py) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 16 | [out_T4_control.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/out_T4_control.txt) | FAIL | — | — | — | PASS | — | — | — | PASS | — | **חלקי** |
| 17 | [out_T4_mealy.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/out_T4_mealy.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 18 | [07_T4_T1B_RERUN_AND_CHECKS.md](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/07_T4_T1B_RERUN_AND_CHECKS.md) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | FAIL | **פסול** |
| 19 | [08_T4_k13_EXACT_PROOF.md](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/08_T4_k13_EXACT_PROOF.md) | PASS | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | — | **פסול** |
| 20 | [cal_fd.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/cal_fd.py) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 21 | [k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 22 | [k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 23 | [k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_heb_month_no%28Nisan=1%29_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 24 | [k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_heb_month_no%28Nisan=1%29_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 25 | [k13_B_leap_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_leap_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 26 | [k13_B_leap_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_leap_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 27 | [k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 28 | [k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 29 | [k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 30 | [k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 31 | [k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 32 | [k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 33 | [k13_B_year_length_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_year_length_v2_full_constr-on_sb-on_cadical153.cnf.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 34 | [k13_B_year_length_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/k13_B_year_length_v2_full_constr-on_sb-on_cadical153.drat.gz) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 35 | [log_cal13.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/log_cal13.txt) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 36 | [out_cal_fd.md](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/out_cal_fd.md) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 37 | [out_check.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/out_check.txt) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 38 | [runcal.sh](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/runcal.sh) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 39 | [t4_cal13.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/CAL_params/t4_cal13.py) | PASS | PASS | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 40 | [out_check_k13.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/out_check_k13.txt) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 41 | [rupcheck](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/rupcheck) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 42 | [rupcheck.c](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/rupcheck.c) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 43 | [t1.cnf](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/t1.cnf) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 44 | [t1.drat](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/t1.drat) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 45 | [t2.cnf](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/t2.cnf) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 46 | [t2.drat](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/checker/t2.drat) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 47 | [cones.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/cones.py) | PASS | — | FAIL | — | PASS | FAIL | PASS | PASS | PASS | PASS | **פסול** |
| 48 | [control_records.csv](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/control_records.csv) | — | — | — | — | — | — | — | — | — | — | **תקין** |
| 49 | [hidden.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/hidden.py) | PASS | — | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 50 | [k13_v0_split_constr-off_sb-off_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v0_split_constr-off_sb-off_cadical153.cnf.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 51 | [k13_v0_split_constr-off_sb-off_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v0_split_constr-off_sb-off_cadical153.drat.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 52 | [k13_v0_split_constr-off_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v0_split_constr-off_sb-on_cadical153.cnf.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 53 | [k13_v0_split_constr-off_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v0_split_constr-off_sb-on_cadical153.drat.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 54 | [k13_v2_full_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v2_full_constr-on_sb-on_cadical153.cnf.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 55 | [k13_v2_full_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v2_full_constr-on_sb-on_cadical153.drat.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 56 | [k13_v2_split_constr-on_sb-on_cadical153.cnf.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v2_split_constr-on_sb-on_cadical153.cnf.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 57 | [k13_v2_split_constr-on_sb-on_cadical153.drat.gz](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/k13_v2_split_constr-on_sb-on_cadical153.drat.gz) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 58 | [log_k13_exact.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_k13_exact.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 59 | [log_t1b_B.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_t1b_B.txt) | PASS | — | FAIL | — | PASS | FAIL | PASS | — | PASS | FAIL | **פסול** |
| 60 | [log_v0_full.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_v0_full.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 61 | [log_v0_split.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_v0_split.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 62 | [log_v2_full.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_v2_full.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 63 | [log_v2_split.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/log_v2_split.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 64 | [out_cones.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/out_cones.txt) | PASS | — | FAIL | — | PASS | FAIL | PASS | PASS | PASS | PASS | **פסול** |
| 65 | [out_hidden.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/out_hidden.txt) | PASS | — | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 66 | [out_space_check.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/out_space_check.txt) | — | — | — | — | PASS | — | PASS | PASS | PASS | — | **תקין** |
| 67 | [run.sh](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/run.sh) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 68 | [run13.sh](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/run13.sh) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 69 | [space_check.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/space_check.py) | — | — | — | — | PASS | — | PASS | PASS | PASS | — | **תקין** |
| 70 | [t1b_B.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/t1b_B.py) | PASS | — | FAIL | — | PASS | FAIL | PASS | — | PASS | FAIL | **פסול** |
| 71 | [t4_control.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/t4_control.py) | — | — | — | — | PASS | — | — | — | PASS | — | **תקין** |
| 72 | [t4_exact13.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/t4_exact13.py) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 73 | [t4_sb.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/t4_sb.py) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 74 | [11_transducer.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_analysis/11_transducer.py) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 75 | [out_11_transducer.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_analysis/out_11_transducer.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 76 | [11_transducer.py](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/step1749_analysis/11_transducer.py) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |
| 77 | [out_11_transducer.txt](https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__github-documentation-system-pm8w4q/files/step1749_analysis/out_11_transducer.txt) | FAIL | FAIL | FAIL | — | PASS | FAIL | FAIL | — | PASS | PASS | **פסול** |

## 4. טבלת הממצאים

| # | קובץ / רכיב | קטגוריית כשל | החוק המופר | היקף החריגה | הכרעה |
|---|---|---|---|---|---|
| 1 | c8_control.py · ביקורת שיטה עם מכונה שתולה | — | — | — | תקין |
| 2 | c8_control_out.txt · ביקורת שיטה עם מכונה שתולה | — | — | — | תקין |
| 3 | c8_mealy.py · מצב global | 2 | הגדרה 3.2, SH5, M3: N_A, K, סוג ו-Ω_r של 11 משטרים במכונה אחת | 11 משטרים, 4,558 רשומות, 10 גבולות משטר (E7); C ∈ [1..49] מול K_S11 = 7 | פסול |
| 3 | c8_mealy.py · מצב global | 3 | AP1: איפוס רק בחילוף משטר, הפסקות בתוך משטר לא נחתכות | S1–S11: 15 הפסקות (E8) | פסול |
| 3 | c8_mealy.py · מצב global | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 3 | c8_mealy.py · מצב global | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 3 | c8_mealy.py · מצב global | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 3 | c8_mealy.py · מצב per_segment_reset / per_segment_free | 3 | AP1: איפוס רק בחילוף משטר, הפסקות בתוך משטר לא נחתכות | S1–S11: 15 הפסקות (E8) | פסול |
| 3 | c8_mealy.py · מצב per_segment_reset / per_segment_free | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 3 | c8_mealy.py · מצב per_segment_reset / per_segment_free | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 3 | c8_mealy.py · מצב per_segment_reset / per_segment_free | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 3 | c8_mealy.py · מצב S11 (בלי איפוס) | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 3 | c8_mealy.py · מצב S11 (בלי איפוס) | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 3 | c8_mealy.py · מצב S11 (בלי איפוס) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 3 | c8_mealy.py · מצב S11 (בלי איפוס) | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 3 | c8_mealy.py · מצב S11_reset (q₀) | 3 | הגדרה 9.1: ρ_beg ∈ H_n; איפוס ל-q₀ יחיד מתעלם מ-ρ_beg | S11: 8 בלוקים; 5 זוגות התחלות סותרים (אותו קלט (Sat,3), C = 3/1/6/6) | פסול |
| 3 | c8_mealy.py · מצב S11_reset (q₀) | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 3 | c8_mealy.py · מצב S11_reset (q₀) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 3 | c8_mealy.py · מצב S11_reset (q₀) | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 3 | c8_mealy.py · מצב S11_free | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 3 | c8_mealy.py · מצב S11_free | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 3 | c8_mealy.py · מצב S11_free | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | חלקי |
| 4 | c8_reset_first_steps.py · רשימת צעדים ראשונים בבלוקי AP1 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 4 | c8_reset_first_steps.py · רשימת צעדים ראשונים בבלוקי AP1 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 5 | c8_reset_first_steps_out.txt · רשימת צעדים ראשונים בבלוקי AP1 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 5 | c8_reset_first_steps_out.txt · רשימת צעדים ראשונים בבלוקי AP1 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 6 | c8_rupcheck · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 7 | c8_rupcheck.c · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 8 | t2_c1_c1b_out.txt · שורות reset (q₀) | 3 | הגדרה 9.1: ρ_beg ∈ H_n; איפוס ל-q₀ יחיד מתעלם מ-ρ_beg | S11: 8 בלוקים; 5 זוגות התחלות סותרים (אותו קלט (Sat,3), C = 3/1/6/6) | פסול |
| 8 | t2_c1_c1b_out.txt · שורות reset (q₀) | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 8 | t2_c1_c1b_out.txt · שורות reset (q₀) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 8 | t2_c1_c1b_out.txt · שורות reset (q₀) | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 8 | t2_c1_c1b_out.txt · שורות freestart | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 8 | t2_c1_c1b_out.txt · שורות freestart | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 8 | t2_c1_c1b_out.txt · שורות freestart | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | חלקי |
| 9 | t2_c1_mealy_reset.py · איפוס ל-q₀ | 3 | הגדרה 9.1: ρ_beg ∈ H_n; איפוס ל-q₀ יחיד מתעלם מ-ρ_beg | S11: 8 בלוקים; 5 זוגות התחלות סותרים (אותו קלט (Sat,3), C = 3/1/6/6) | פסול |
| 9 | t2_c1_mealy_reset.py · איפוס ל-q₀ | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 9 | t2_c1_mealy_reset.py · איפוס ל-q₀ | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 9 | t2_c1_mealy_reset.py · איפוס ל-q₀ | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 10 | t2_c1b_mealy_freestart.py · התחלה חופשית, 8 בלוקי AP1 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 10 | t2_c1b_mealy_freestart.py · התחלה חופשית, 8 בלוקי AP1 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 10 | t2_c1b_mealy_freestart.py · התחלה חופשית, 8 בלוקי AP1 | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | חלקי |
| 11 | t2_c1c_mealy_all.py · RESET=q0 | 3 | הגדרה 9.1: ρ_beg ∈ H_n; איפוס ל-q₀ יחיד מתעלם מ-ρ_beg | S11: 8 בלוקים; 5 זוגות התחלות סותרים (אותו קלט (Sat,3), C = 3/1/6/6) | פסול |
| 11 | t2_c1c_mealy_all.py · RESET=q0 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 11 | t2_c1c_mealy_all.py · RESET=q0 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 11 | t2_c1c_mealy_all.py · RESET=q0 | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 11 | t2_c1c_mealy_all.py · GAPS=5 | 3 | AP1: הפסקה h ≥ 7; הקוד חותך רק ב-h > 7 | S11: 2 הפסקות (h = 7: 2020-05-02, 2025-06-28) לא נחתכות | פסול |
| 11 | t2_c1c_mealy_all.py · GAPS=5 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 11 | t2_c1c_mealy_all.py · GAPS=5 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 11 | t2_c1c_mealy_all.py · GAPS=5 | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 11 | t2_c1c_mealy_all.py · GAPS=7, RESET=free | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 11 | t2_c1c_mealy_all.py · GAPS=7, RESET=free | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 11 | t2_c1c_mealy_all.py · GAPS=7, RESET=free | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | חלקי |
| 11 | t2_c1c_mealy_all.py · planted | — | — | — | תקין |
| 12 | t2_c1c_out.txt · שורות planted | — | — | — | תקין |
| 12 | t2_c1c_out.txt · שורות reset=q0 (K=13, K=30) | 3 | הגדרה 9.1: ρ_beg ∈ H_n; איפוס ל-q₀ יחיד מתעלם מ-ρ_beg | S11: 8 בלוקים; 5 זוגות התחלות סותרים (אותו קלט (Sat,3), C = 3/1/6/6) | פסול |
| 12 | t2_c1c_out.txt · שורות reset=q0 (K=13, K=30) | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 12 | t2_c1c_out.txt · שורות reset=q0 (K=13, K=30) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 12 | t2_c1c_out.txt · שורות reset=q0 (K=13, K=30) | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 12 | t2_c1c_out.txt · שורות gaps(h>7) | 3 | AP1: הפסקה h ≥ 7; הקוד חותך רק ב-h > 7 | S11: 2 הפסקות (h = 7: 2020-05-02, 2025-06-28) לא נחתכות | פסול |
| 12 | t2_c1c_out.txt · שורות gaps(h>7) | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 12 | t2_c1c_out.txt · שורות gaps(h>7) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 12 | t2_c1c_out.txt · שורות gaps(h>7) | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 13 | t2_c1d_out_k14_17.txt · התחלה חופשית, 8 בלוקי AP1 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | חלקי |
| 13 | t2_c1d_out_k14_17.txt · התחלה חופשית, 8 בלוקי AP1 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | חלקי |
| 13 | t2_c1d_out_k14_17.txt · התחלה חופשית, 8 בלוקי AP1 | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | חלקי |
| 14 | t2_c1e_out_k17_v0_notimeout.txt · שורת כותרת בלבד; רכיב = התחלה חופשית v0, ללא תוצאה | — | — | — | חלקי |
| 15 | T4_mealy.py · T4 (Z3), בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: חיתוך בשורה 1,400 (348 שורות מבחן), לא בגבול בלוק (E9) | פסול |
| 15 | T4_mealy.py · T4 (Z3), בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 15 | T4_mealy.py · T4 (Z3), בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 15 | T4_mealy.py · T4 (Z3), בלי איפוס | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 15 | T4_mealy.py · T4 (Z3), בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 16 | out_T4_control.txt · ביקורת T4 עם סטטיסטיקה על חיתוך שורה | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: "0 מתוך 348" נמדד על חיתוך שורה 1,400 (E9) | חלקי |
| 17 | out_T4_mealy.txt · T4 (Z3), בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: חיתוך בשורה 1,400 (348 שורות מבחן), לא בגבול בלוק (E9) | פסול |
| 17 | out_T4_mealy.txt · T4 (Z3), בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 17 | out_T4_mealy.txt · T4 (Z3), בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 17 | out_T4_mealy.txt · T4 (Z3), בלי איפוס | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 17 | out_T4_mealy.txt · T4 (Z3), בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §1 T4 מחדש | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §1 T4 מחדש | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §1 T4 מחדש | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §1 T4 מחדש | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §2 T1B | 3 | AP1 + DN1: תועלת אחת לכל מחלקה על פני H_n שונים (הנחה מרקובית) | S11: 1,231 צעדים בכיסוי N_J1, מהם 4 חוצי הפסקה (E2) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §2 T1B | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §2 T1B | 5 | DN1: תועלת סטטית f = w(c)·(m, m²) על תכונות המכל כמחוללת של s_{n+1} | S11: 5 מחלקות, 1,231 צעדים | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.1 זיכרון על המצב המלא | — | — | — | תקין |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.2 קונוסים | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.2 קונוסים | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.3 מונים | 3 | AP1: מונים מצטברים מ-2011 ללא איפוס בהפסקה | S11: 748 רשומות (1001..1748) נושאות מצב מבלוקים קודמים (E3) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.3 מונים | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.3 מונים | 4 | הגדרה 1.3: x מפורק לרכיבים (Q_{n+1}=x₁, Y_{n+1}=x₆ כיעדים נפרדים) | יעדים Q, Y | פסול |
| 18 | 07_T4_T1B_RERUN_AND_CHECKS.md · §3.4 מרחק הקפאה–אירוע "באינדקס" | 1 | 𝒯: מרחק נמדד באינדקס שורה n ולא ב-t | S11: 232 הקפאות | חלקי |
| 19 | 08_T4_k13_EXACT_PROOF.md · §2–§4 הוכחת k = 13 | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 19 | 08_T4_k13_EXACT_PROOF.md · §2–§4 הוכחת k = 13 | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 19 | 08_T4_k13_EXACT_PROOF.md · §2–§4 הוכחת k = 13 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 19 | 08_T4_k13_EXACT_PROOF.md · §2–§4 הוכחת k = 13 | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 19 | 08_T4_k13_EXACT_PROOF.md · §4 TOOL4 1,748/1,748 | — | — | — | תקין |
| 20 | cal_fd.py · תלות פונקציונלית של פרמטרי לוח | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 20 | cal_fd.py · תלות פונקציונלית של פרמטרי לוח | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 20 | cal_fd.py · תלות פונקציונלית של פרמטרי לוח | 4 | הגדרה 1.3: x מפורק לרכיבים (Q_{n+1}=x₁, Y_{n+1}=x₆ כיעדים נפרדים) | S11: 1,748 מעברים, יעדים Q_{n+1}, Y_{n+1} | פסול |
| 21 | k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 21 | k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 21 | k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 22 | k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 22 | k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 22 | k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 23 | k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 23 | k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 23 | k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 24 | k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 24 | k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 24 | k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 25 | k13_B_leap_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 25 | k13_B_leap_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 25 | k13_B_leap_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 26 | k13_B_leap_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 26 | k13_B_leap_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 26 | k13_B_leap_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 27 | k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 27 | k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 27 | k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 28 | k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 28 | k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 28 | k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 29 | k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 29 | k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 29 | k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 30 | k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 30 | k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 30 | k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 31 | k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 31 | k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 31 | k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 32 | k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 32 | k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 32 | k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 33 | k13_B_year_length_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 33 | k13_B_year_length_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 33 | k13_B_year_length_v2_full_constr-on_sb-on_cadical153.cnf.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 34 | k13_B_year_length_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 34 | k13_B_year_length_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 34 | k13_B_year_length_v2_full_constr-on_sb-on_cadical153.drat.gz · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 35 | log_cal13.txt · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 35 | log_cal13.txt · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 35 | log_cal13.txt · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 36 | out_cal_fd.md · תלות פונקציונלית של פרמטרי לוח | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 36 | out_cal_fd.md · תלות פונקציונלית של פרמטרי לוח | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 36 | out_cal_fd.md · תלות פונקציונלית של פרמטרי לוח | 4 | הגדרה 1.3: x מפורק לרכיבים (Q_{n+1}=x₁, Y_{n+1}=x₆ כיעדים נפרדים) | S11: 1,748 מעברים, יעדים Q_{n+1}, Y_{n+1} | פסול |
| 37 | out_check.txt · פלט בודק RUP (אי-ספיקות CNF בלבד) | — | — | — | תקין |
| 38 | runcal.sh · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 38 | runcal.sh · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 38 | runcal.sh · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 39 | t4_cal13.py · k = 13 עם פרמטר לוח עברי, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 39 | t4_cal13.py · k = 13 עם פרמטר לוח עברי, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 39 | t4_cal13.py · k = 13 עם פרמטר לוח עברי, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 40 | out_check_k13.txt · פלט בודק RUP (אי-ספיקות CNF בלבד) | — | — | — | תקין |
| 41 | rupcheck · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 42 | rupcheck.c · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 43 | t1.cnf · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 44 | t1.drat · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 45 | t2.cnf · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 46 | t2.drat · בודק RUP / בדיקה עצמית | — | — | — | תקין |
| 47 | cones.py · קונוסים והפרדות על v_n = Δm | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 47 | cones.py · קונוסים והפרדות על v_n = Δm | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 48 | control_records.csv · נתוני ביקורת (C הוחלף ב-1,473 שורות) | — | — | — | תקין |
| 49 | hidden.py · מונים כמצב חבוי (G007) | 3 | AP1: מונים מצטברים מ-2011 ללא איפוס בהפסקה | S11: 748 רשומות (1001..1748) נושאות מצב מבלוקים קודמים (E3) | פסול |
| 49 | hidden.py · מונים כמצב חבוי (G007) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 49 | hidden.py · מונים כמצב חבוי (G007) | 4 | הגדרה 1.3: x מפורק לרכיבים (Q_{n+1}=x₁, Y_{n+1}=x₆ כיעדים נפרדים) | S11: 1,748 מעברים, יעדים Q_{n+1}, Y_{n+1} | פסול |
| 50 | k13_v0_split_constr-off_sb-off_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 50 | k13_v0_split_constr-off_sb-off_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 50 | k13_v0_split_constr-off_sb-off_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 50 | k13_v0_split_constr-off_sb-off_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 50 | k13_v0_split_constr-off_sb-off_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 51 | k13_v0_split_constr-off_sb-off_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 51 | k13_v0_split_constr-off_sb-off_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 51 | k13_v0_split_constr-off_sb-off_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 51 | k13_v0_split_constr-off_sb-off_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 51 | k13_v0_split_constr-off_sb-off_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 52 | k13_v0_split_constr-off_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 52 | k13_v0_split_constr-off_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 52 | k13_v0_split_constr-off_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 52 | k13_v0_split_constr-off_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 52 | k13_v0_split_constr-off_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 53 | k13_v0_split_constr-off_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 53 | k13_v0_split_constr-off_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 53 | k13_v0_split_constr-off_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 53 | k13_v0_split_constr-off_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 53 | k13_v0_split_constr-off_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 54 | k13_v2_full_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 54 | k13_v2_full_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 54 | k13_v2_full_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 54 | k13_v2_full_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 54 | k13_v2_full_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 55 | k13_v2_full_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 55 | k13_v2_full_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 55 | k13_v2_full_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 55 | k13_v2_full_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 55 | k13_v2_full_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 56 | k13_v2_split_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 56 | k13_v2_split_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 56 | k13_v2_split_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 56 | k13_v2_split_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 56 | k13_v2_split_constr-on_sb-on_cadical153.cnf.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 57 | k13_v2_split_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 57 | k13_v2_split_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 57 | k13_v2_split_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 57 | k13_v2_split_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 57 | k13_v2_split_constr-on_sb-on_cadical153.drat.gz · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 58 | log_k13_exact.txt · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 58 | log_k13_exact.txt · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 58 | log_k13_exact.txt · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 58 | log_k13_exact.txt · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 58 | log_k13_exact.txt · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 59 | log_t1b_B.txt · T1B: GARP / argmax על N_J1 | 3 | AP1 + DN1: תועלת אחת לכל מחלקה על פני H_n שונים (הנחה מרקובית) | S11: 1,231 צעדים בכיסוי N_J1, מהם 4 חוצי הפסקה (E2) | פסול |
| 59 | log_t1b_B.txt · T1B: GARP / argmax על N_J1 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 59 | log_t1b_B.txt · T1B: GARP / argmax על N_J1 | 5 | DN1: תועלת סטטית f = w(c)·(m, m²) על תכונות המכל כמחוללת של s_{n+1} | S11: 5 מחלקות, 1,231 צעדים | פסול |
| 60 | log_v0_full.txt · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 60 | log_v0_full.txt · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 60 | log_v0_full.txt · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 60 | log_v0_full.txt · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 60 | log_v0_full.txt · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 61 | log_v0_split.txt · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 61 | log_v0_split.txt · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 61 | log_v0_split.txt · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 61 | log_v0_split.txt · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 61 | log_v0_split.txt · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 62 | log_v2_full.txt · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 62 | log_v2_full.txt · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 62 | log_v2_full.txt · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 62 | log_v2_full.txt · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 62 | log_v2_full.txt · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 63 | log_v2_split.txt · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 63 | log_v2_split.txt · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 63 | log_v2_split.txt · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 63 | log_v2_split.txt · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 63 | log_v2_split.txt · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 64 | out_cones.txt · קונוסים והפרדות על v_n = Δm | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 64 | out_cones.txt · קונוסים והפרדות על v_n = Δm | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 65 | out_hidden.txt · מונים כמצב חבוי (G007) | 3 | AP1: מונים מצטברים מ-2011 ללא איפוס בהפסקה | S11: 748 רשומות (1001..1748) נושאות מצב מבלוקים קודמים (E3) | פסול |
| 65 | out_hidden.txt · מונים כמצב חבוי (G007) | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 65 | out_hidden.txt · מונים כמצב חבוי (G007) | 4 | הגדרה 1.3: x מפורק לרכיבים (Q_{n+1}=x₁, Y_{n+1}=x₆ כיעדים נפרדים) | S11: 1,748 מעברים, יעדים Q_{n+1}, Y_{n+1} | פסול |
| 66 | out_space_check.txt · בדיקות סטטיות: colex, z = 7·colex + C − 1, |D|, |Φ(D)|, מסיכת Ω | — | — | — | תקין |
| 67 | run.sh · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 67 | run.sh · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 67 | run.sh · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 67 | run.sh · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 67 | run.sh · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 68 | run13.sh · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 68 | run13.sh · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 68 | run13.sh · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 68 | run13.sh · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 68 | run13.sh · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 69 | space_check.py · בדיקות סטטיות: colex, z = 7·colex + C − 1, |D|, |Φ(D)|, מסיכת Ω | — | — | — | תקין |
| 70 | t1b_B.py · T1B: GARP / argmax על N_J1 | 3 | AP1 + DN1: תועלת אחת לכל מחלקה על פני H_n שונים (הנחה מרקובית) | S11: 1,231 צעדים בכיסוי N_J1, מהם 4 חוצי הפסקה (E2) | פסול |
| 70 | t1b_B.py · T1B: GARP / argmax על N_J1 | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 70 | t1b_B.py · T1B: GARP / argmax על N_J1 | 5 | DN1: תועלת סטטית f = w(c)·(m, m²) על תכונות המכל כמחוללת של s_{n+1} | S11: 5 מחלקות, 1,231 צעדים | פסול |
| 71 | t4_control.py · ביקורת שיטה עם מכונה שתולה | — | — | — | תקין |
| 72 | t4_exact13.py · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 72 | t4_exact13.py · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 72 | t4_exact13.py · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 72 | t4_exact13.py · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 72 | t4_exact13.py · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 73 | t4_sb.py · T4 מחדש / k = 13, בלי איפוס | 3 | AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7 | S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1) | פסול |
| 73 | t4_sb.py · T4 מחדש / k = 13, בלי איפוס | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה) | S11: מצב split חותך בשורה 1,400 (E9) | פסול |
| 73 | t4_sb.py · T4 מחדש / k = 13, בלי איפוס | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 73 | t4_sb.py · T4 מחדש / k = 13, בלי איפוס | 1 | הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1 | S11: 22 רשומות / 22 מעברים (E5) | פסול |
| 73 | t4_sb.py · T4 מחדש / k = 13, בלי איפוס | 4 | DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11) | S11: 1,741–1,748 פלטים | פסול |
| 74 | 11_transducer.py · מתמר בחלון 3 שורות | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה); חלון לפי 3 שורות ולא לפי ימים | S11: חיתוך בשורה 1,500 (248 מבחן) (E9) | פסול |
| 74 | 11_transducer.py · מתמר בחלון 3 שורות | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 74 | 11_transducer.py · מתמר בחלון 3 שורות | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 74 | 11_transducer.py · מתמר בחלון 3 שורות | 3 | AP1: חלון של 3 שורות חוצה הפסקה | S11: 17 חלונות מתוך 1,746 (10 אימון, 7 מבחן) (E4) | פסול |
| 74 | 11_transducer.py · מתמר בחלון 3 שורות | 4 | הגדרה 1.3: x מפורק ל-6 תבניות מקור לכל רכיב (τ_n) | S11: 1,746 מעברים | פסול |
| 74 | 11_transducer.py · מתמר בחלון 3 שורות | 4 | Ω_r (M1–M2): מודל אפס על D (כל תת-קבוצה בת 6 מ-1..37) | 2,324,784 מול 2,317,180 ב-Ω (E10) | פסול |
| 75 | out_11_transducer.txt · מתמר בחלון 3 שורות | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה); חלון לפי 3 שורות ולא לפי ימים | S11: חיתוך בשורה 1,500 (248 מבחן) (E9) | פסול |
| 75 | out_11_transducer.txt · מתמר בחלון 3 שורות | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 75 | out_11_transducer.txt · מתמר בחלון 3 שורות | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 75 | out_11_transducer.txt · מתמר בחלון 3 שורות | 3 | AP1: חלון של 3 שורות חוצה הפסקה | S11: 17 חלונות מתוך 1,746 (10 אימון, 7 מבחן) (E4) | פסול |
| 75 | out_11_transducer.txt · מתמר בחלון 3 שורות | 4 | הגדרה 1.3: x מפורק ל-6 תבניות מקור לכל רכיב (τ_n) | S11: 1,746 מעברים | פסול |
| 75 | out_11_transducer.txt · מתמר בחלון 3 שורות | 4 | Ω_r (M1–M2): מודל אפס על D (כל תת-קבוצה בת 6 מ-1..37) | 2,324,784 מול 2,317,180 ב-Ω (E10) | פסול |
| 76 | 11_transducer.py · מתמר בחלון 3 שורות | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה); חלון לפי 3 שורות ולא לפי ימים | S11: חיתוך בשורה 1,500 (248 מבחן) (E9) | פסול |
| 76 | 11_transducer.py · מתמר בחלון 3 שורות | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 76 | 11_transducer.py · מתמר בחלון 3 שורות | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 76 | 11_transducer.py · מתמר בחלון 3 שורות | 3 | AP1: חלון של 3 שורות חוצה הפסקה | S11: 17 חלונות מתוך 1,746 (10 אימון, 7 מבחן) (E4) | פסול |
| 76 | 11_transducer.py · מתמר בחלון 3 שורות | 4 | הגדרה 1.3: x מפורק ל-6 תבניות מקור לכל רכיב (τ_n) | S11: 1,746 מעברים | פסול |
| 76 | 11_transducer.py · מתמר בחלון 3 שורות | 4 | Ω_r (M1–M2): מודל אפס על D (כל תת-קבוצה בת 6 מ-1..37) | 2,324,784 מול 2,317,180 ב-Ω (E10) | פסול |
| 77 | out_11_transducer.txt · מתמר בחלון 3 שורות | 1 | 𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה); חלון לפי 3 שורות ולא לפי ימים | S11: חיתוך בשורה 1,500 (248 מבחן) (E9) | פסול |
| 77 | out_11_transducer.txt · מתמר בחלון 3 שורות | 1 | ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1} | S11: 465 מעברים מוזזים מתוך 1,748 (E6) | פסול |
| 77 | out_11_transducer.txt · מתמר בחלון 3 שורות | 1 | הגדרה 2.6: מחלקת השבוע העברי לא בקלט | S11: 1,748 מעברים; 232 רשומות replaced/added | פסול |
| 77 | out_11_transducer.txt · מתמר בחלון 3 שורות | 3 | AP1: חלון של 3 שורות חוצה הפסקה | S11: 17 חלונות מתוך 1,746 (10 אימון, 7 מבחן) (E4) | פסול |
| 77 | out_11_transducer.txt · מתמר בחלון 3 שורות | 4 | הגדרה 1.3: x מפורק ל-6 תבניות מקור לכל רכיב (τ_n) | S11: 1,746 מעברים | פסול |
| 77 | out_11_transducer.txt · מתמר בחלון 3 שורות | 4 | Ω_r (M1–M2): מודל אפס על D (כל תת-קבוצה בת 6 מ-1..37) | 2,324,784 מול 2,317,180 ב-Ω (E10) | פסול |

## 5. סיכום

| הכרעה | קבצים |
|---|---|
| פסול | 55 |
| חלקי | 6 |
| תקין | 16 |

| קטגוריה | ממצאים | קבצים |
|---|---|---|
| 1 עיוורון לציר הזמן | 137 | 60 |
| 2 ערבוב משטרים ופרמטרים | 1 | 1 |
| 3 מרקוביות / רציפות ללא איפוס | 63 | 55 |
| 4 ניתוק C מ-x, D_r במקום Ω_r, פירוק x | 66 | 53 |
| 5 מבנה סטטי כמחולל של Θ | 3 | 3 |

## 6. הערות על המפרט

**N1: החורים של x₆ ב-S11 חסרים ב-titi2.**
- הערכים x₆ = 12 ו-x₆ = 14 לא מופיעים באף רשומה של S11 (הטווח 11–37).
- לפי ההגדרה של M2, הם חורים (`Hol_{x₆} = {12, 14}`).
- titi2 מונה חורים רק ל-x₂ ול-x₅.
- ‏`t1b_B.py` ו-`space_check.py` מוציאים את שני הערכים, ולכן כאן הם עוברים את בדיקת Ω.
- ‏|Ω_S11| = 16,211,398 עם החורים האלה, ו-16,222,857 בלעדיהם.

**N2: ‏ZT3 (אין רשומה ביום טוב) מתקיים בנתונים, 0/3,404.** בבדיקה Z3 נכשל קובץ שקלט הזמן שלו (φ_n, ‏h_{n+1}) הוא הטלה שמשמיטה את hd_{n+1}. לכן הקלט אינו מבחין בין הזזה שנגרמה מיום טוב לבין הזזה אחרת.

## 7. הרצה מחדש

```bash
python3 code/extents.py records.csv 06_records_full.csv
cd code && python3 audit.py ../paths77.txt
```

**קובצי הקלט:**
- ‏`records.csv`: ‏titi2, ‏`angel33/claude/out/records.csv`.
- ‏`06_records_full.csv`: ‏Mor99/Titi, ‏`…/claude__serene-meitner-ufbwlj/files/unified_units/`.
- ‏`paths77.txt`: רשימת הקבצים, בתיקייה הזו.

**גרסאות מכונה:** [audit_matrix.tsv](audit_matrix.tsv), ‏[audit_findings.tsv](audit_findings.tsv).
