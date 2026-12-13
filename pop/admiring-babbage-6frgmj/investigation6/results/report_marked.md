# חקירה 6: האם הזמן נושא מידע, ואיזה סוג מידע (לפי פרוטוקול העבודה, גרסה ב)

כל מספר בדוח נלקח מקובצי ה־JSON בתיקייה `results/`, שהופקו על ידי הסקריפטים `t_*.py`. בודק אוטומטי (`t_check.py`) מאמת כל מספר מול הפלט. אין בחקירה מודל הסתברותי, ואין ערבוב או דגימה.

## פתיחה: מה הורץ, וכלל ההכרעה

- **S11:** מספר הכללים שנוסו בסך הכול ⟦aggregate.json§S11_R_total§25,721,018⟧. מחיר הבחירה (log2 של המספר הזה) הוא ⟦aggregate.json§S11_selection_cost_bits_3dp§24.616⟧ ביטים.
- **כלל ההכרעה (נקבע בפרוטוקול מראש):** יש מידע רק אם הכלל מקצר את התיאור ביותר ממחיר הבחירה. לחוקים אלגבריים, ההכרעה היא אם קיימת מערכת משוואות עקבית. למנייה מדויקת, ההכרעה היא אם החלק הקיצוני קטן ממספר הקצוות שנבדקו.
- **רווח גולמי** = אורך התיאור בלי זמן, פחות אורך התיאור עם הכלל, בביטים, לפני מחיר הבחירה.

## שלב 0 ושלב 1 (S11): הכנת הזמן ועמודת הזמן לבדה

- **רשומות:** ⟦S11_stage01.json§S0_records§1,749⟧, מ־⟦S11_stage01.json§S0_first_last_date§0§2011-03-05⟧ עד ⟦S11_stage01.json§S0_first_last_date§1§2026-11-07⟧. טווח של ⟦S11_stage01.json§S0_span_days§5,726⟧ ימים.
- **המרה למספר יום והחזרה לתאריך:** ⟦S11_stage01.json§S0_round_trip_errors§0⟧ שגיאות. ימים עם יותר מרשומה אחת: ⟦S11_stage01.json§S0_days_with_two_or_more_records§0⟧.
- **ימים בשבוע:** Sun ⟦S11_stage01.json§S1_4_weekday_counts§Sun§37⟧, Mon ⟦S11_stage01.json§S1_4_weekday_counts§Mon§9⟧, Tue ⟦S11_stage01.json§S1_4_weekday_counts§Tue§760⟧, Wed ⟦S11_stage01.json§S1_4_weekday_counts§Wed§21⟧, Thu ⟦S11_stage01.json§S1_4_weekday_counts§Thu§164⟧, Fri ⟦S11_stage01.json§S1_4_weekday_counts§Fri§1⟧, Sat ⟦S11_stage01.json§S1_4_weekday_counts§Sat§757⟧.
- **מילת הפערים:** אף תת־מילה לא חוזרת החל מאורך ⟦S11_stage01.json§S1_1_first_k_all_factors_distinct§147⟧. המחזור הקטן ביותר של המילה כולה הוא ⟦S11_stage01.json§S1_2_smallest_period_whole_gap_word§1,742⟧. המילה מאוזנת: ⟦S11_stage01.json§S1_3_balanced§שקר⟧ (חוסר האיזון המרבי הוא ⟦S11_stage01.json§S1_3_max_imbalance_k_le_50§18⟧).
- **אורך קבוצת ההפרשים T−T:** ⟦S11_stage01.json§S1_5_distinct_differences§5,706⟧ הפרשים שונים.
- **משטרים של התבנית השבועית:** ⟦S11_stage01.json§S1_6_segments§2⟧ מקטעים. אורך התיאור עם חלוקה הוא ⟦S11_stage01.json§S1_6_bits_segmented_3dp§1676.219⟧ ביטים, ובלי חלוקה ⟦S11_stage01.json§S1_6_bits_one_segment_3dp§1698.040⟧.

| מקטע | משבוע | עד שבוע | שבועות | משבצות קבועות |
|---|---|---|---|---|
| `א` | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§0§first_week_sunday§2011-02-27⟧ | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§0§last_week_sunday§2017-03-12⟧ | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§0§weeks§316⟧ | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§0§canonical_slots§[Tue, Sat]⟧ |
| `ב` | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§1§first_week_sunday§2017-03-19⟧ | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§1§last_week_sunday§2026-11-01⟧ | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§1§weeks§503⟧ | ⟦S11_stage01.json§S1_6_weekly_pattern_segments§1§canonical_slots§[Tue, Sat]⟧ |

- **רשומות במשבצת לא קבועה:** ⟦S11_stage01.json§S1_7_records_off_canonical_slot§232⟧.

## שלב 0 ושלב 1 (FULL): הכנת הזמן ועמודת הזמן לבדה

- **רשומות:** ⟦FULL_stage01.json§S0_records§4,558⟧, מ־⟦FULL_stage01.json§S0_first_last_date§0§1968-09-03⟧ עד ⟦FULL_stage01.json§S0_first_last_date§1§2026-11-07⟧. טווח של ⟦FULL_stage01.json§S0_span_days§21,249⟧ ימים.
- **המרה למספר יום והחזרה לתאריך:** ⟦FULL_stage01.json§S0_round_trip_errors§0⟧ שגיאות. ימים עם יותר מרשומה אחת: ⟦FULL_stage01.json§S0_days_with_two_or_more_records§0⟧.
- **ימים בשבוע:** Sun ⟦FULL_stage01.json§S1_4_weekday_counts§Sun§47⟧, Mon ⟦FULL_stage01.json§S1_4_weekday_counts§Mon§16⟧, Tue ⟦FULL_stage01.json§S1_4_weekday_counts§Tue§2,881⟧, Wed ⟦FULL_stage01.json§S1_4_weekday_counts§Wed§62⟧, Thu ⟦FULL_stage01.json§S1_4_weekday_counts§Thu§251⟧, Fri ⟦FULL_stage01.json§S1_4_weekday_counts§Fri§19⟧, Sat ⟦FULL_stage01.json§S1_4_weekday_counts§Sat§1,282⟧.
- **מילת הפערים:** אף תת־מילה לא חוזרת החל מאורך ⟦FULL_stage01.json§S1_1_first_k_all_factors_distinct§343⟧. המחזור הקטן ביותר של המילה כולה הוא ⟦FULL_stage01.json§S1_2_smallest_period_whole_gap_word§4,557⟧. המילה מאוזנת: ⟦FULL_stage01.json§S1_3_balanced§שקר⟧ (חוסר האיזון המרבי הוא ⟦FULL_stage01.json§S1_3_max_imbalance_k_le_50§50⟧).
- **אורך קבוצת ההפרשים T−T:** ⟦FULL_stage01.json§S1_5_distinct_differences§20,408⟧ הפרשים שונים.
- **משטרים של התבנית השבועית:** ⟦FULL_stage01.json§S1_6_segments§7⟧ מקטעים. אורך התיאור עם חלוקה הוא ⟦FULL_stage01.json§S1_6_bits_segmented_3dp§3451.574⟧ ביטים, ובלי חלוקה ⟦FULL_stage01.json§S1_6_bits_one_segment_3dp§6261.860⟧.

| מקטע | משבוע | עד שבוע | שבועות | משבצות קבועות |
|---|---|---|---|---|
| `א` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§0§first_week_sunday§1968-09-01⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§0§last_week_sunday§1985-09-08⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§0§weeks§889⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§0§canonical_slots§[Tue]⟧ |
| `ב` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§1§first_week_sunday§1985-09-15⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§1§last_week_sunday§1985-10-06⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§1§weeks§4⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§1§canonical_slots§[Thu]⟧ |
| `ג` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§2§first_week_sunday§1985-10-13⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§2§last_week_sunday§2000-06-25⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§2§weeks§768⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§2§canonical_slots§[Tue]⟧ |
| `ד` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§3§first_week_sunday§2000-07-02⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§3§last_week_sunday§2003-12-28⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§3§weeks§183⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§3§canonical_slots§[Tue, Sat]⟧ |
| `ה` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§4§first_week_sunday§2004-01-04⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§4§last_week_sunday§2004-03-07⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§4§weeks§10⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§4§canonical_slots§[Tue, Fri]⟧ |
| `ו` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§5§first_week_sunday§2004-03-14⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§5§last_week_sunday§2017-06-04⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§5§weeks§691⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§5§canonical_slots§[Tue, Sat]⟧ |
| `ז` | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§6§first_week_sunday§2017-06-11⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§6§last_week_sunday§2026-11-01⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§6§weeks§491⟧ | ⟦FULL_stage01.json§S1_6_weekly_pattern_segments§6§canonical_slots§[Tue, Sat]⟧ |

**משטרי המרחב בכל הקובץ** (חלוקה לפי אורך תיאור: בכל מקטע הרשומה מקודדת כקבוצה של שישה מתוך N, ו־Abc מתוך הטווח שלו):

| מתאריך | עד תאריך | רשומות | המספר הגדול ביותר | Abc מרבי |
|---|---|---|---|---|
| ⟦FULL_stage01.json§S1_6_space_regimes§0§first_date§1968-09-03⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§0§last_date§1982-01-12⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§0§records§694⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§0§N_max§39⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§0§Abc_max§39⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§1§first_date§1982-01-19⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§1§last_date§1986-06-10⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§1§records§230⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§1§N_max§40⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§1§Abc_max§40⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§2§first_date§1986-06-17⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§2§last_date§1990-11-06⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§2§records§230⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§2§N_max§42⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§2§Abc_max§42⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§3§first_date§1990-11-13⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§3§last_date§1993-09-07⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§3§records§147⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§3§N_max§45⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§3§Abc_max§45⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§4§first_date§1993-09-14⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§4§last_date§2000-07-04⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§4§records§354⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§4§N_max§49⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§4§Abc_max§49⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§5§first_date§2000-07-08⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§5§last_date§2004-03-09⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§5§records§384⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§5§N_max§45⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§5§Abc_max§45⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§6§first_date§2004-03-12⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§6§last_date§2009-02-24⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§6§records§549⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§6§N_max§34⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§6§Abc_max§10⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§7§first_date§2009-02-28⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§7§last_date§2011-03-01⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§7§records§221⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§7§N_max§37⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§7§Abc_max§8⟧ |
| ⟦FULL_stage01.json§S1_6_space_regimes§8§first_date§2011-03-05⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§8§last_date§2026-11-07⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§8§records§1,749⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§8§N_max§37⟧ | ⟦FULL_stage01.json§S1_6_space_regimes§8§Abc_max§7⟧ |

- **רשומות במשבצת לא קבועה:** ⟦FULL_stage01.json§S1_7_records_off_canonical_slot§381⟧.

## שלב 2 (S11): הערכים כפונקציה של הזמן

מספר הכללים שנוסו בשלב הזה: ⟦S11_stage2.json§S2_rules_tried_total§25,187,861⟧. לכל מחלקה מוצג הרווח הגולמי הגבוה ביותר מבין כל ההיטלים, וההיטל שבו הוא התקבל.

| מחלקה | היטל | הכלל הטוב ביותר | רווח גולמי | הכרעה |
|---|---|---|---|---|
| `2.10_regimes` | `b26` | ⟦S11_stage2.json§S2_projections§b26§classes§2.10_regimes§rule§weekly_pattern_segments⟧ | ⟦S11_stage2.json§S2_projections§b26§classes§2.10_regimes§raw_gain_3dp§-9.816⟧ | אין מידע |
| `2.2_periodic_c1` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.2_periodic_c1§rule§p2430⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.2_periodic_c1§raw_gain_3dp§11.564⟧ | אין מידע |
| `2.2_periodic_c2` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.2_periodic_c2§rule§p688⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.2_periodic_c2§raw_gain_3dp§9.108⟧ | אין מידע |
| `2.2_periodic_c3` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.2_periodic_c3§rule§weekmod47_slot⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.2_periodic_c3§raw_gain_3dp§6.411⟧ | אין מידע |
| `2.3_poly_c1` | `rank` | ⟦S11_stage2.json§S2_projections§rank§classes§2.3_poly_c1§rule§mod3_deg1⟧ | ⟦S11_stage2.json§S2_projections§rank§classes§2.3_poly_c1§raw_gain_3dp§3.518⟧ | אין מידע |
| `2.3_poly_c2` | `x4` | ⟦S11_stage2.json§S2_projections§x4§classes§2.3_poly_c2§rule§mod13_deg2⟧ | ⟦S11_stage2.json§S2_projections§x4§classes§2.3_poly_c2§raw_gain_3dp§10.683⟧ | אין מידע |
| `2.4_crt_c1` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.4_crt_c1§rule§crt61x71⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.4_crt_c1§raw_gain_3dp§9.261⟧ | אין מידע |
| `2.4_crt_c2` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.4_crt_c2§rule§crt19x97⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.4_crt_c2§raw_gain_3dp§4.865⟧ | אין מידע |
| `2.5_toeplitz_c1` | `b11` | ⟦S11_stage2.json§S2_projections§b11§classes§2.5_toeplitz_c1§rule§p59⟧ | ⟦S11_stage2.json§S2_projections§b11§classes§2.5_toeplitz_c1§raw_gain_3dp§6.155⟧ | אין מידע |
| `2.5_toeplitz_c2` | `b9` | ⟦S11_stage2.json§S2_projections§b9§classes§2.5_toeplitz_c2§rule§p34⟧ | ⟦S11_stage2.json§S2_projections§b9§classes§2.5_toeplitz_c2§raw_gain_3dp§7.257⟧ | אין מידע |
| `2.6_rotation_c4` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.6_rotation_c4§rule§rot3227/5003_K6⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.6_rotation_c4§raw_gain_3dp§11.337⟧ | אין מידע |
| `2.7_automatic_c1` | `rank` | ⟦S11_stage2.json§S2_projections§rank§classes§2.7_automatic_c1§rule§base_8⟧ | ⟦S11_stage2.json§S2_projections§rank§classes§2.7_automatic_c1§raw_gain_3dp§9352.882⟧ | לא הוכרע |
| `2.7_automatic_c2` | `b18` | ⟦S11_stage2.json§S2_projections§b18§classes§2.7_automatic_c2§rule§base_2⟧ | ⟦S11_stage2.json§S2_projections§b18§classes§2.7_automatic_c2§raw_gain_3dp§-835.037⟧ | נשלל |
| `2.8_mealy` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.8_mealy§rule§2states_input_slot⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.8_mealy§raw_gain_3dp§-9.563⟧ | אין מידע |
| `2.9_calendar_c5` | `Abc` | ⟦S11_stage2.json§S2_projections§Abc§classes§2.9_calendar_c5§rule§DDMMYYYY_mod128⟧ | ⟦S11_stage2.json§S2_projections§Abc§classes§2.9_calendar_c5§raw_gain_3dp§6.178⟧ | אין מידע |

**הערה על מחלקה `2.7` (אוטומטית).** לזיהוי מדויק של האוטומט המינימלי אין אלגוריתם יעיל. לכן חושב רק חסם תחתון על מספר המצבים, ומתוכו חסם עליון על הרווח. בשעון האירועים החסם שולל את המחלקה. בשעון הימים הרשומות דלילות מדי, והחסם לא מכריע.

## שלב 3 (S11): דינמיקה בזמן

### `3.1` כל הפרשי הימים (⟦S11_stage3.json§S3_1_pairs_total§1,528,626⟧ זוגות)

| מידה | הפרשים שנבדקו | ההפרש הטוב ביותר | זוגות בו | רווח גולמי | הפרשים עם רווח חיובי |
|---|---|---|---|---|---|
| `johnson_intersection` | ⟦S11_stage3.json§S3_1_by_difference§johnson_intersection§differences_tested§5,706⟧ | ⟦S11_stage3.json§S3_1_by_difference§johnson_intersection§best_h§5,349⟧ | ⟦S11_stage3.json§S3_1_by_difference§johnson_intersection§best_h_pairs§3⟧ | ⟦S11_stage3.json§S3_1_by_difference§johnson_intersection§best_raw_gain_3dp§8.557⟧ | ⟦S11_stage3.json§S3_1_by_difference§johnson_intersection§differences_with_positive_raw_gain§6⟧ |
| `abc_equal` | ⟦S11_stage3.json§S3_1_by_difference§abc_equal§differences_tested§5,706⟧ | ⟦S11_stage3.json§S3_1_by_difference§abc_equal§best_h§550⟧ | ⟦S11_stage3.json§S3_1_by_difference§abc_equal§best_h_pairs§671⟧ | ⟦S11_stage3.json§S3_1_by_difference§abc_equal§best_raw_gain_3dp§5.348⟧ | ⟦S11_stage3.json§S3_1_by_difference§abc_equal§differences_with_positive_raw_gain§186⟧ |
| `mu_intersection` | ⟦S11_stage3.json§S3_1_by_difference§mu_intersection§differences_tested§5,706⟧ | ⟦S11_stage3.json§S3_1_by_difference§mu_intersection§best_h§2,652⟧ | ⟦S11_stage3.json§S3_1_by_difference§mu_intersection§best_h_pairs§41⟧ | ⟦S11_stage3.json§S3_1_by_difference§mu_intersection§best_raw_gain_3dp§5.042⟧ | ⟦S11_stage3.json§S3_1_by_difference§mu_intersection§differences_with_positive_raw_gain§12⟧ |

נקודת הייחוס של התוכן (לא של הזמן) היא ההפרש בין ספירת המרחב לבין כל זוגות הנתונים: ⟦S11_stage3.json§S3_1_by_difference§johnson_intersection§content_reference_space_minus_pooled_bits_3dp§1.865⟧ ביטים.

### `3.2` עקביות דטרמיניסטית לפי הפרש ימים

הרווח הגבוה ביותר הוא ⟦S11_stage3.json§S3_2_by_projection§b32§best_raw_gain_3dp§9.992⟧, בהיטל `b32` בהפרש ⟦S11_stage3.json§S3_2_by_projection§b32§best_h§729⟧. היטלים שבהם אין אף סתירה: ⟦S11_stage3.json§S3_2_projections_with_zero_contradictions§[]⟧.

### `3.3` חוקי מעבר אוטונומיים לפי הפרש ימים

| משפחה | הפרשים שנבדקו | נעלמים לרכיב | הפרשים עם חוק עקבי |
|---|---|---|---|
| `b_GF2` | ⟦S11_stage3.json§S3_3_autonomous_laws§b_GF2§differences_tested§3,532⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§b_GF2§unknowns_per_output§38⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§b_GF2§differences_with_a_consistent_output§0⟧ |
| `x_GF37` | ⟦S11_stage3.json§S3_3_autonomous_laws§x_GF37§differences_tested§5,322⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§x_GF37§unknowns_per_output§7⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§x_GF37§differences_with_a_consistent_output§0⟧ |
| `S_GF2` | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF2§differences_tested§5,247⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF2§unknowns_per_output§8⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF2§differences_with_a_consistent_output§0⟧ |
| `S_GF3` | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF3§differences_tested§5,247⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF3§unknowns_per_output§8⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF3§differences_with_a_consistent_output§0⟧ |
| `S_GF5` | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF5§differences_tested§5,247⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF5§unknowns_per_output§8⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF5§differences_with_a_consistent_output§0⟧ |
| `S_GF7` | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF7§differences_tested§5,247⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF7§unknowns_per_output§8⟧ | ⟦S11_stage3.json§S3_3_autonomous_laws§S_GF7§differences_with_a_consistent_output§0⟧ |

- **פעולות `AGL(1,37)`**, ⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§group_elements§1,332⟧ איברים על ⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§differences§82⟧ הפרשים: הרווח הגולמי הטוב ביותר הוא ⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§best_raw_gain_3dp§-2.010⟧ (a=⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§best_a§26⟧, b=⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§best_b§10⟧, הפרש ⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§best_h§8⟧). זוגות שבהם התמונה מדויקת: ⟦S11_stage3.json§S3_3_autonomous_laws§AGL_1_37_actions§pairs_with_exact_image§59⟧.
- **`3.4` הרכבה:** ⟦S11_stage3.json§S3_4_composition§not applicable: no consistent law for h = 3 or h = 4 was found in 3.3⟧.

### `3.5–3.6` מכפלה מעוותת ומצב נסתר

הרווח הגבוה ביותר מכל ההקשרים (העבר, העבר יחד עם השעון, ואותה משבצת בשבועות קודמים) הוא ⟦S11_stage3.json§S3_5_6_skew_and_hidden_state§b7§best_raw_gain_3dp§2.562⟧, בהיטל `b7` עם ההקשר ⟦S11_stage3.json§S3_5_6_skew_and_hidden_state§b7§best_context§memory1⟧.

| סוג צעד | צעדים | רכיבי b עם חוק עקבי מעל `GF(2)` | רכיבי x עם חוק עקבי מעל `GF(37)` |
|---|---|---|---|
| `Sat->Tue` | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Sat->Tue§steps§712⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Sat->Tue§b_GF2_consistent_outputs§0⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Sat->Tue§x_GF37_consistent_outputs§0⟧ |
| `Tue->Sat` | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Tue->Sat§steps§573⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Tue->Sat§b_GF2_consistent_outputs§0⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Tue->Sat§x_GF37_consistent_outputs§0⟧ |
| `Tue->Thu` | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Tue->Thu§steps§151⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Tue->Thu§b_GF2_consistent_outputs§0⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Tue->Thu§x_GF37_consistent_outputs§0⟧ |
| `Thu->Sat` | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Thu->Sat§steps§151⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Thu->Sat§b_GF2_consistent_outputs§0⟧ | ⟦S11_stage3.json§S3_5_affine_laws_per_step_type§Thu->Sat§x_GF37_consistent_outputs§0⟧ |

**`3.7` מפת חזרות** בקואורדינטות ימים: `results/S11_recurrence_plot.png`. זה כלי אבחון בלבד, ולא מכריעים לפיו.

## שלבים 4–5 (S11): סימני דטרמיניזם ופעולות על המצב המלא

| סדרה | אורך דפוס | חלונות | דפוסים אפשריים | חסרים | חסרים שמחויבים | רווח גולמי |
|---|---|---|---|---|---|---|
| `z_event_clock` | `k3` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k3§windows§1,747⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k3§patterns§6⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k3§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k3§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k3§raw_gain_3dp§0.000⟧ |
| `z_event_clock` | `k4` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k4§windows§1,746⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k4§patterns§24⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k4§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k4§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k4§raw_gain_3dp§0.000⟧ |
| `z_event_clock` | `k5` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k5§windows§1,745⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k5§patterns§120⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k5§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k5§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k5§raw_gain_3dp§0.000⟧ |
| `z_event_clock` | `k6` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k6§windows§1,744⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k6§patterns§720⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k6§missing§59⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k6§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_event_clock§k6§raw_gain_3dp§-75.152⟧ |
| `rank_event_clock` | `k3` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k3§windows§1,747⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k3§patterns§6⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k3§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k3§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k3§raw_gain_3dp§0.000⟧ |
| `rank_event_clock` | `k4` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k4§windows§1,746⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k4§patterns§24⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k4§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k4§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k4§raw_gain_3dp§0.000⟧ |
| `rank_event_clock` | `k5` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k5§windows§1,745⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k5§patterns§120⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k5§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k5§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k5§raw_gain_3dp§0.000⟧ |
| `rank_event_clock` | `k6` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k6§windows§1,744⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k6§patterns§720⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k6§missing§53⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k6§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_event_clock§k6§raw_gain_3dp§-76.548⟧ |
| `z_same_weekday_7_days` | `k3` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k3§windows§1,366⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k3§patterns§6⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k3§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k3§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k3§raw_gain_3dp§0.000⟧ |
| `z_same_weekday_7_days` | `k4` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k4§windows§1,294⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k4§patterns§24⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k4§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k4§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k4§raw_gain_3dp§0.000⟧ |
| `z_same_weekday_7_days` | `k5` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k5§windows§1,228⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k5§patterns§120⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k5§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k5§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k5§raw_gain_3dp§0.000⟧ |
| `z_same_weekday_7_days` | `k6` | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k6§windows§1,163⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k6§patterns§720⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k6§missing§132⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k6§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§z_same_weekday_7_days§k6§raw_gain_3dp§-150.358⟧ |
| `rank_same_weekday_7_days` | `k3` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k3§windows§1,366⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k3§patterns§6⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k3§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k3§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k3§raw_gain_3dp§0.000⟧ |
| `rank_same_weekday_7_days` | `k4` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k4§windows§1,294⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k4§patterns§24⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k4§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k4§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k4§raw_gain_3dp§0.000⟧ |
| `rank_same_weekday_7_days` | `k5` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k5§windows§1,228⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k5§patterns§120⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k5§missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k5§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k5§raw_gain_3dp§0.000⟧ |
| `rank_same_weekday_7_days` | `k6` | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k6§windows§1,163⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k6§patterns§720⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k6§missing§146⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k6§forced_missing§0⟧ | ⟦S11_stage45.json§S4_1_ordinal_patterns§rank_same_weekday_7_days§k6§raw_gain_3dp§-138.767⟧ |

**`4.2` מילים אסורות:** הרווח הגבוה ביותר הוא ⟦S11_stage45.json§S4_2_forbidden_words§b7§k2§raw_gain_3dp§2.562⟧, בהיטל `b7` באורך `k2`.

| סוג צעד | צעדים | a | b | תמונות מדויקות | רווח גולמי |
|---|---|---|---|---|---|
| `all_steps` | ⟦S11_stage45.json§S5_1_group_actions§all_steps§steps§1,748⟧ | ⟦S11_stage45.json§S5_1_group_actions§all_steps§a§12⟧ | ⟦S11_stage45.json§S5_1_group_actions§all_steps§b§33⟧ | ⟦S11_stage45.json§S5_1_group_actions§all_steps§exact_images§0⟧ | ⟦S11_stage45.json§S5_1_group_actions§all_steps§raw_gain_3dp§-13.421⟧ |
| `Sat->Tue` | ⟦S11_stage45.json§S5_1_group_actions§Sat->Tue§steps§712⟧ | ⟦S11_stage45.json§S5_1_group_actions§Sat->Tue§a§18⟧ | ⟦S11_stage45.json§S5_1_group_actions§Sat->Tue§b§4⟧ | ⟦S11_stage45.json§S5_1_group_actions§Sat->Tue§exact_images§0⟧ | ⟦S11_stage45.json§S5_1_group_actions§Sat->Tue§raw_gain_3dp§-18.437⟧ |
| `Tue->Sat` | ⟦S11_stage45.json§S5_1_group_actions§Tue->Sat§steps§573⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Sat§a§12⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Sat§b§33⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Sat§exact_images§0⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Sat§raw_gain_3dp§-14.753⟧ |
| `Tue->Thu` | ⟦S11_stage45.json§S5_1_group_actions§Tue->Thu§steps§151⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Thu§a§26⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Thu§b§22⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Thu§exact_images§0⟧ | ⟦S11_stage45.json§S5_1_group_actions§Tue->Thu§raw_gain_3dp§-8.559⟧ |
| `Thu->Sat` | ⟦S11_stage45.json§S5_1_group_actions§Thu->Sat§steps§151⟧ | ⟦S11_stage45.json§S5_1_group_actions§Thu->Sat§a§21⟧ | ⟦S11_stage45.json§S5_1_group_actions§Thu->Sat§b§22⟧ | ⟦S11_stage45.json§S5_1_group_actions§Thu->Sat§exact_images§0⟧ | ⟦S11_stage45.json§S5_1_group_actions§Thu->Sat§raw_gain_3dp§-10.484⟧ |

**`5.2` אוטומט תאי:** הרווח הגבוה ביותר מבין כל הגרסאות הוא ⟦S11_stage45.json§S5_2_cellular_automata§r1_linear_autonomous§raw_gain_3dp§-33.981⟧, בגרסה `r1_linear_autonomous`.

## שלבים 6–7 (S11): שיטות סריג ומבנה קומבינטורי

- **`6.1` ניתוח מושגים פורמלי:** ⟦S11_stage67.json§S6_1_time_attributes§51⟧ תכונות זמן ו־⟦S11_stage67.json§S6_1_record_attributes§81⟧ תכונות רשומה. נמצאו ⟦S11_stage67.json§S6_1_exact_implications§3,088⟧ השלכות מדויקות. הרווח הגולמי הגבוה ביותר של השלכה הוא ⟦S11_stage67.json§S6_1_max_raw_gain_3dp§10.552⟧.
  ההשלכה המובילה: ⟦S11_stage67.json§S6_1_top_implications§0§premise§[slot=Mon, month=4]⟧ ← ⟦S11_stage67.json§S6_1_top_implications§0§conclusion§2 in x⟧, על ⟦S11_stage67.json§S6_1_top_implications§0§support§4⟧ רשומות.
- **`6.2` כיוון הזמן מול הסדר בסריג:** מנייה מדויקת על ⟦S11_stage67.json§S6_2_windows§145⟧ חלונות בגודל ⟦S11_stage67.json§S6_2_window_size§12⟧. הקצה הקיצוני ביותר הוא ⟦S11_stage67.json§S6_2_min_log2_share_any_tail§-8.355⟧ ביטים, ומספר הקצוות שנבדקו (log2) הוא ⟦S11_stage67.json§S6_2_log2_number_of_tails§8.180⟧.
- **`7.1` בתוך שבוע:** ⟦S11_stage67.json§S7_1_same_week§all_same_week_pairs§pairs§1,110⟧ זוגות באותו שבוע. רווח גולמי מול כל הזוגות: ⟦S11_stage67.json§S7_1_same_week§all_same_week_pairs§raw_gain_3dp§-28.988⟧.
- **`7.2` תכנון פתיר ואריזה:** ⟦S11_stage67.json§S7_2_weeks_pairwise_disjoint§186⟧ מתוך ⟦S11_stage67.json§S7_2_weeks_with_two_or_more_records§772⟧ שבועות הם זרים בזוגות. החלק של זוגות זרים בכל הנתונים הוא ⟦S11_stage67.json§S7_2_share_of_all_pairs_disjoint_6dp§0.316962⟧. הזוג הראשון שחוזר מופיע ברישא באורך ⟦S11_stage67.json§S7_2_first_prefix_with_repeated_pair§5⟧, כשחסם Johnson לאריזה הוא ⟦S11_stage67.json§S7_2_johnson_bound_pair_packing§43⟧.

| t | חסם Schönheim | הרישא הראשונה שמכסה הכול | צל אחרי מאה רשומות | מינימום Kruskal–Katona | מקסימום |
|---|---|---|---|---|---|
| `t2` | ⟦S11_stage67.json§S7_3_shadows_coverings§t2§schonheim_lower_bound§50⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t2§first_prefix_covering_all§316⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t2§prefix_curve§m100§shadow§595⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t2§prefix_curve§m100§kruskal_katona_minimum§43⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t2§prefix_curve§m100§maximum§666⟧ |
| `t3` | ⟦S11_stage67.json§S7_3_shadows_coverings§t3§schonheim_lower_bound§401⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t3§first_prefix_covering_all§אין⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t3§prefix_curve§m100§shadow§1,777⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t3§prefix_curve§m100§kruskal_katona_minimum§105⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t3§prefix_curve§m100§maximum§2,000⟧ |
| `t4` | ⟦S11_stage67.json§S7_3_shadows_coverings§t4§schonheim_lower_bound§4,662⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t4§first_prefix_covering_all§אין⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t4§prefix_curve§m100§shadow§1,486⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t4§prefix_curve§m100§kruskal_katona_minimum§161⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t4§prefix_curve§m100§maximum§1,500⟧ |
| `t5` | ⟦S11_stage67.json§S7_3_shadows_coverings§t5§schonheim_lower_bound§74,993⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t5§first_prefix_covering_all§אין⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t5§prefix_curve§m100§shadow§600⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t5§prefix_curve§m100§kruskal_katona_minimum§159⟧ | ⟦S11_stage67.json§S7_3_shadows_coverings§t5§prefix_curve§m100§maximum§600⟧ |

## שלבים 6–7 (FULL): שיטות סריג ומבנה קומבינטורי

- **`6.1` ניתוח מושגים פורמלי:** ⟦FULL_stage67.json§S6_1_time_attributes§51⟧ תכונות זמן ו־⟦FULL_stage67.json§S6_1_record_attributes§147⟧ תכונות רשומה. נמצאו ⟦FULL_stage67.json§S6_1_exact_implications§7,571⟧ השלכות מדויקות. הרווח הגולמי הגבוה ביותר של השלכה הוא ⟦FULL_stage67.json§S6_1_max_raw_gain_3dp§42.887⟧.
  ההשלכה המובילה: ⟦FULL_stage67.json§S6_1_top_implications§0§premise§[gap=2]⟧ ← ⟦FULL_stage67.json§S6_1_top_implications§0§conclusion§38 not in x⟧, על ⟦FULL_stage67.json§S6_1_top_implications§0§support§449⟧ רשומות.
- **`7.1` בתוך שבוע:** ⟦FULL_stage67.json§S7_1_same_week§all_same_week_pairs§pairs§1,764⟧ זוגות באותו שבוע. רווח גולמי מול כל הזוגות: ⟦FULL_stage67.json§S7_1_same_week§all_same_week_pairs§raw_gain_3dp§-12.039⟧.
- **`7.2` תכנון פתיר ואריזה:** ⟦FULL_stage67.json§S7_2_weeks_pairwise_disjoint§348⟧ מתוך ⟦FULL_stage67.json§S7_2_weeks_with_two_or_more_records§1,320⟧ שבועות הם זרים בזוגות. החלק של זוגות זרים בכל הנתונים הוא ⟦FULL_stage67.json§S7_2_share_of_all_pairs_disjoint_6dp§0.360436⟧. הזוג הראשון שחוזר מופיע ברישא באורך ⟦FULL_stage67.json§S7_2_first_prefix_with_repeated_pair§6⟧, כשחסם Johnson לאריזה הוא ⟦FULL_stage67.json§S7_2_johnson_bound_pair_packing§73⟧.

| t | חסם Schönheim | הרישא הראשונה שמכסה הכול | צל אחרי מאה רשומות | מינימום Kruskal–Katona | מקסימום |
|---|---|---|---|---|---|
| `t2` | ⟦FULL_stage67.json§S7_3_shadows_coverings§t2§schonheim_lower_bound§82⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t2§first_prefix_covering_all§אין⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t2§prefix_curve§m100§shadow§661⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t2§prefix_curve§m100§kruskal_katona_minimum§43⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t2§prefix_curve§m100§maximum§1,176⟧ |
| `t3` | ⟦FULL_stage67.json§S7_3_shadows_coverings§t3§schonheim_lower_bound§948⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t3§first_prefix_covering_all§אין⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t3§prefix_curve§m100§shadow§1,829⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t3§prefix_curve§m100§kruskal_katona_minimum§105⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t3§prefix_curve§m100§maximum§2,000⟧ |
| `t4` | ⟦FULL_stage67.json§S7_3_shadows_coverings§t4§schonheim_lower_bound§14,741⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t4§first_prefix_covering_all§אין⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t4§prefix_curve§m100§shadow§1,494⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t4§prefix_curve§m100§kruskal_katona_minimum§161⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t4§prefix_curve§m100§maximum§1,500⟧ |
| `t5` | ⟦FULL_stage67.json§S7_3_shadows_coverings§t5§schonheim_lower_bound§325,205⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t5§first_prefix_covering_all§אין⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t5§prefix_curve§m100§shadow§600⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t5§prefix_curve§m100§kruskal_katona_minimum§159⟧ | ⟦FULL_stage67.json§S7_3_shadows_coverings§t5§prefix_curve§m100§maximum§600⟧ |

## הכרעות

### S11

- בדיקות שהוכרעו כ"מידע": ⟦aggregate.json§S11_tests_with_information§[]⟧.
- בדיקות שלא הוכרעו (יש להן רק חסם עליון על הרווח): ⟦aggregate.json§S11_undecided_count§52⟧, כולן מהמחלקה ⟦aggregate.json§S11_undecided_test_names§[2.7_automatic_c1]⟧. החסם העליון הגבוה ביותר הוא ⟦aggregate.json§S11_undecided_max_upper_bound_3dp§9352.882⟧. החסם הזה לא מוכיח שיש מידע. הוא רק לא מצליח לשלול אוטומט.

הרווחים הגולמיים הגבוהים ביותר מבין הבדיקות המוכרעות:

| שלב | בדיקה | איפה | רווח גולמי | הכרעה |
|---|---|---|---|---|
| ⟦aggregate.json§S11_largest_raw_gains§0§stage§2⟧ | ⟦aggregate.json§S11_largest_raw_gains§0§test§2.2_periodic_c1⟧ | ⟦aggregate.json§S11_largest_raw_gains§0§where§Abc: p2430⟧ | ⟦aggregate.json§S11_largest_raw_gains§0§raw_gain_3dp§11.564⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§1§stage§2⟧ | ⟦aggregate.json§S11_largest_raw_gains§1§test§2.6_rotation_c4⟧ | ⟦aggregate.json§S11_largest_raw_gains§1§where§Abc: rot3227/5003_K6⟧ | ⟦aggregate.json§S11_largest_raw_gains§1§raw_gain_3dp§11.337⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§2§stage§2⟧ | ⟦aggregate.json§S11_largest_raw_gains§2§test§2.3_poly_c2⟧ | ⟦aggregate.json§S11_largest_raw_gains§2§where§x4: mod13_deg2⟧ | ⟦aggregate.json§S11_largest_raw_gains§2§raw_gain_3dp§10.683⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§3§stage§6.1⟧ | ⟦aggregate.json§S11_largest_raw_gains§3§test§FCA implication⟧ | ⟦aggregate.json§S11_largest_raw_gains§3§where§slot=Mon & month=4 -> 2 in x (support 4)⟧ | ⟦aggregate.json§S11_largest_raw_gains§3§raw_gain_3dp§10.552⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§4§stage§3.2⟧ | ⟦aggregate.json§S11_largest_raw_gains§4§test§conditional on pi(d) at difference h⟧ | ⟦aggregate.json§S11_largest_raw_gains§4§where§b32: h=729⟧ | ⟦aggregate.json§S11_largest_raw_gains§4§raw_gain_3dp§9.992⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§5§stage§3.2⟧ | ⟦aggregate.json§S11_largest_raw_gains§5§test§conditional on pi(d) at difference h⟧ | ⟦aggregate.json§S11_largest_raw_gains§5§where§Abc: h=378⟧ | ⟦aggregate.json§S11_largest_raw_gains§5§raw_gain_3dp§9.987⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§6§stage§2⟧ | ⟦aggregate.json§S11_largest_raw_gains§6§test§2.6_rotation_c4⟧ | ⟦aggregate.json§S11_largest_raw_gains§6§where§b29: rot4577/5003_K2⟧ | ⟦aggregate.json§S11_largest_raw_gains§6§raw_gain_3dp§9.532⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§7§stage§3.2⟧ | ⟦aggregate.json§S11_largest_raw_gains§7§test§conditional on pi(d) at difference h⟧ | ⟦aggregate.json§S11_largest_raw_gains§7§where§b2: h=3455⟧ | ⟦aggregate.json§S11_largest_raw_gains§7§raw_gain_3dp§9.440⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§8§stage§2⟧ | ⟦aggregate.json§S11_largest_raw_gains§8§test§2.4_crt_c1⟧ | ⟦aggregate.json§S11_largest_raw_gains§8§where§Abc: crt61x71⟧ | ⟦aggregate.json§S11_largest_raw_gains§8§raw_gain_3dp§9.261⟧ | אין מידע |
| ⟦aggregate.json§S11_largest_raw_gains§9§stage§2⟧ | ⟦aggregate.json§S11_largest_raw_gains§9§test§2.6_rotation_c4⟧ | ⟦aggregate.json§S11_largest_raw_gains§9§where§b11: rot3006/5003_K2⟧ | ⟦aggregate.json§S11_largest_raw_gains§9§raw_gain_3dp§9.151⟧ | אין מידע |

בדיקות מדויקות (אלגברה ומנייה):

- `3.3 b_GF2`: tested ⟦aggregate.json§S11_exact_tests§3.3 b_GF2§tested§3,532⟧, consistent ⟦aggregate.json§S11_exact_tests§3.3 b_GF2§consistent§0⟧
- `3.3 x_GF37`: tested ⟦aggregate.json§S11_exact_tests§3.3 x_GF37§tested§5,322⟧, consistent ⟦aggregate.json§S11_exact_tests§3.3 x_GF37§consistent§0⟧
- `3.3 S_GF2`: tested ⟦aggregate.json§S11_exact_tests§3.3 S_GF2§tested§5,247⟧, consistent ⟦aggregate.json§S11_exact_tests§3.3 S_GF2§consistent§0⟧
- `3.3 S_GF3`: tested ⟦aggregate.json§S11_exact_tests§3.3 S_GF3§tested§5,247⟧, consistent ⟦aggregate.json§S11_exact_tests§3.3 S_GF3§consistent§0⟧
- `3.3 S_GF5`: tested ⟦aggregate.json§S11_exact_tests§3.3 S_GF5§tested§5,247⟧, consistent ⟦aggregate.json§S11_exact_tests§3.3 S_GF5§consistent§0⟧
- `3.3 S_GF7`: tested ⟦aggregate.json§S11_exact_tests§3.3 S_GF7§tested§5,247⟧, consistent ⟦aggregate.json§S11_exact_tests§3.3 S_GF7§consistent§0⟧
- `3.5 Sat->Tue`: steps ⟦aggregate.json§S11_exact_tests§3.5 Sat->Tue§steps§712⟧, b_GF2_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Sat->Tue§b_GF2_consistent_outputs§0⟧, x_GF37_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Sat->Tue§x_GF37_consistent_outputs§0⟧
- `3.5 Tue->Sat`: steps ⟦aggregate.json§S11_exact_tests§3.5 Tue->Sat§steps§573⟧, b_GF2_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Tue->Sat§b_GF2_consistent_outputs§0⟧, x_GF37_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Tue->Sat§x_GF37_consistent_outputs§0⟧
- `3.5 Tue->Thu`: steps ⟦aggregate.json§S11_exact_tests§3.5 Tue->Thu§steps§151⟧, b_GF2_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Tue->Thu§b_GF2_consistent_outputs§0⟧, x_GF37_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Tue->Thu§x_GF37_consistent_outputs§0⟧
- `3.5 Thu->Sat`: steps ⟦aggregate.json§S11_exact_tests§3.5 Thu->Sat§steps§151⟧, b_GF2_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Thu->Sat§b_GF2_consistent_outputs§0⟧, x_GF37_consistent_outputs ⟦aggregate.json§S11_exact_tests§3.5 Thu->Sat§x_GF37_consistent_outputs§0⟧
- `3.4 composition`: ⟦aggregate.json§S11_exact_tests§3.4 composition§not applicable: no consistent law for h = 3 or h = 4 was found in 3.3⟧
- `6.2 window enumeration`: min_minus_log2_share ⟦aggregate.json§S11_exact_tests§6.2 window enumeration§min_minus_log2_share§8.355⟧, log2_tails ⟦aggregate.json§S11_exact_tests§6.2 window enumeration§log2_tails§8.180⟧, information ⟦aggregate.json§S11_exact_tests§6.2 window enumeration§information§אמת⟧

## שלב 8: אימות

לכל משפחת בדיקות נשתל בנתוני S11 כלל ידוע, על אותם ימים, בחלק מוגדר של הימים. הסקריפט של השלב רץ ללא שינוי על הנתונים השתולים. **זיהוי** פירושו: רווח מעל מחיר הבחירה, **וגם** הכלל שנמצא הוא הכלל שנשתל.

| כלל שנשתל | האחוזים שבהם זוהה | האחוז הקטן ביותר שזוהה |
|---|---|---|
| `P_ca_shift` | ⟦aggregate.json§V_summary§P_ca_shift§detected_at_percent§[100, 75, 50, 25, 10]⟧ | ⟦aggregate.json§V_summary§P_ca_shift§smallest_percent_detected§10⟧ |
| `P_fca_thu7` | ⟦aggregate.json§V_summary§P_fca_thu7§detected_at_percent§[100]⟧ | ⟦aggregate.json§V_summary§P_fca_thu7§smallest_percent_detected§100⟧ |
| `P_forbidden_11_b7` | ⟦aggregate.json§V_summary§P_forbidden_11_b7§detected_at_percent§[100]⟧ | ⟦aggregate.json§V_summary§P_forbidden_11_b7§smallest_percent_detected§100⟧ |
| `P_lattice_windows` | ⟦aggregate.json§V_summary§P_lattice_windows§detected_at_percent§[100, 75, 50, 25, 10]⟧ | ⟦aggregate.json§V_summary§P_lattice_windows§smallest_percent_detected§10⟧ |
| `P_same_week_share` | ⟦aggregate.json§V_summary§P_same_week_share§detected_at_percent§[100, 75, 50, 25, 10]⟧ | ⟦aggregate.json§V_summary§P_same_week_share§smallest_percent_detected§10⟧ |
| `P_step_agl` | ⟦aggregate.json§V_summary§P_step_agl§detected_at_percent§[100, 75, 50, 25, 10]⟧ | ⟦aggregate.json§V_summary§P_step_agl§smallest_percent_detected§10⟧ |
| `P_tent_z` | ⟦aggregate.json§V_summary§P_tent_z§detected_at_percent§[100, 75, 50]⟧ | ⟦aggregate.json§V_summary§P_tent_z§smallest_percent_detected§50⟧ |

כללים שלא זוהו באף אחוז: ⟦aggregate.json§V_jobs_never_detected§[]⟧.

## שלב 9: אישוש

כללים שעברו את סף ההכרעה ודורשים אישוש: ⟦aggregate.json§C9_rules_to_confirm§0⟧. ⟦aggregate.json§C9_note§no rule passed the decision threshold, so there is nothing to confirm⟧.

## מסקנות שנגזרות מהפלטים

1. **עמודת הזמן עצמה מובנית.** זה מידע בתוך T, לא על הערכים. בשבוע יש משבצות קבועות, ויש משטרים: נוספה משבצת, ובכל הקובץ המרחב עצמו מתחלף. (שלב 1)
2. **בכל המחלקות ובכל השעונים שנבדקו, הזמן לא נושא מידע על הערכים.** אף כלל לא קיצר את התיאור מעבר למחיר הבחירה. אף חוק אלגברי לא נמצא עקבי. אף מנייה מדויקת לא הייתה קיצונית מעבר למספר הקצוות. (שלבים 2–7)
3. **המסקנה תקפה רק למחלקות שבהן האימות זיהה את הכלל השתול.** בכל מחלקה, תוקף ה"אין מידע" מוגבל לאחוז הימים הקטן ביותר שזוהה בטבלת האימות. כלל חלש מזה יכול להתקיים ולא להתגלות.
4. **בכל הקובץ, לשינויי המרחב לאורך הזמן יש מידע טריוויאלי:** המרחב עצמו משתנה. זה מידע על התקופה, ולא חוק שמחשב רשומה.

## לא נבדק

- **זיהוי מדויק של אוטומט מינימלי:** בעיה קשה מבחינה חישובית (NP). חושב רק חסם, ובשעון הימים החסם לא הכריע.
- **מכונת Mealy עם ארבעה מצבים או יותר,** וגם עם שלושה מצבים כשהקלט הוא הפער. על כל הקובץ נבדקו רק שני מצבים.
- **פעולות סריג עם פרמטר כללי** (meet או join עם רשומה קבועה כלשהי). נבדקו פעולות החבורה, μ וחוקים אפיניים.
- **שלב 5 על כל הקובץ:** הוא מוגדר על מרחב של שלושים ושבעה מספרים, ולכן רץ על S11 בלבד.
- **ניתוח מושגים פורמלי:** נבדקו הנחות של תכונה אחת או שתיים, ולא בסיס Duquenne–Guigues המלא.
- לפי Kolmogorov ו־Chaitin, אין רשימה שלמה של בדיקות.

