# חקירה 5: האם הזמן נושא מידע, לפי נקודות ייחוס מתוך המתמטיקה הבדידה

בלי מודל הסתברותי, בלי ערבוב ובלי דגימה. כל נקודת ייחוס היא אחת משלוש: ספירה מדויקת, משפט קיצון שמחייב מבנה, או עובדה אלגברית מדויקת. כל מספר כאן נלקח מ־`results/structures.json`, שמופק על ידי `i5_structures.py`.

מספר הרשומות: ⟦structures.json|N_records|1,749⟧.

## א. אינווריאנטים וחוקים: אלגברה מדויקת מעל שדות סופיים

### א.1 אינווריאנטים קבועים של וקטור השייכות

כאן נבדק אם יש צירוף ליניארי של `37` ביטי השייכות שערכו זהה בכל הרשומות. אינווריאנט אחד ידוע מראש מהגדרת המרחב: סכום הביטים הוא שש.

| שדה | דרגת המטריצה עם עמודת קבוע | ממד מרחב האינווריאנטים |
|---|---|---|
| p2 | ⟦structures.json|I1_static_affine_invariants.p2.rank_of_B_with_constant|37⟧ | ⟦structures.json|I1_static_affine_invariants.p2.affine_invariants_dimension|1⟧ |
| p3 | ⟦structures.json|I1_static_affine_invariants.p3.rank_of_B_with_constant|37⟧ | ⟦structures.json|I1_static_affine_invariants.p3.affine_invariants_dimension|1⟧ |
| p5 | ⟦structures.json|I1_static_affine_invariants.p5.rank_of_B_with_constant|37⟧ | ⟦structures.json|I1_static_affine_invariants.p5.affine_invariants_dimension|1⟧ |
| p7 | ⟦structures.json|I1_static_affine_invariants.p7.rank_of_B_with_constant|37⟧ | ⟦structures.json|I1_static_affine_invariants.p7.affine_invariants_dimension|1⟧ |
| p37 | ⟦structures.json|I1_static_affine_invariants.p37.rank_of_B_with_constant|37⟧ | ⟦structures.json|I1_static_affine_invariants.p37.affine_invariants_dimension|1⟧ |

### א.2 סיבוכיות ליניארית (Berlekamp–Massey) והמנייה המדויקת שלה

**מה נמדד.** הסיבוכיות הליניארית של רצף היא אורך הנוסחה הרקורסיבית הליניארית הקצרה ביותר שמייצרת אותו בדיוק. אם יש לרצף חוק ליניארי, הסיבוכיות שלו נמוכה בהרבה מחצי האורך.

**נקודת הייחוס.** מספר הרצפים באורך n מעל שדה בגודל q שיש להם סיבוכיות L ידוע במדויק:
- `(q-1)·q^(2L-1)` כאשר L לכל היותר חצי האורך;
- `(q-1)·q^(2(n-L))` כאשר L גדול מחצי האורך.

- נבדקו ⟦structures.json|I2_sequences_tested|109⟧ רצפים: ביטי השייכות, רכיבי x, רכיבי S, Abc, הדרגה ו־z, כולם בכמה שדות.
- הסיבוכיות הקטנה ביותר שנמצאה היא ⟦structures.json|I2_min_linear_complexity|873⟧.
- הסטייה הגדולה ביותר מחצי האורך היא ⟦structures.json|I2_max_abs_deviation_from_half|4⟧.
- החלק הקטן ביותר, בביטים (log2), של הרצפים שיש להם סיבוכיות נמוכה לפחות כמו שנמצאה: ⟦structures.json|I2_min_log2_share|-7.229⟧.

### א.3 חוק זמן אפיני: המצב הבא כפונקציה אפינית של הקודם

**הבדיקה.** לכל רכיב של המצב הבא נפתרה מערכת משוואות מעל השדה, בצעד אחד ובשני צעדים. במערכת יש הרבה יותר משוואות מנעלמים. לכן אם המערכת עקבית, זה חוק, ולא טבלת חיפוש.

| מערכת | משוואות | נעלמים | דרגה | רכיבים | רכיבים עם חוק עקבי |
|---|---|---|---|---|---|
| b_GF2_lags1 | ⟦structures.json|I3_affine_time_laws.b_GF2_lags1.equations_per_output|1,748⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags1.unknowns_per_output|38⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags1.design_rank|37⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags1.outputs|37⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags1.outputs_with_consistent_law|0⟧ |
| x_GF37_lags1 | ⟦structures.json|I3_affine_time_laws.x_GF37_lags1.equations_per_output|1,748⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags1.unknowns_per_output|7⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags1.design_rank|7⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags1.outputs|6⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags1.outputs_with_consistent_law|0⟧ |
| S_GF2_lags1 | ⟦structures.json|I3_affine_time_laws.S_GF2_lags1.equations_per_output|1,748⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags1.unknowns_per_output|8⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags1.design_rank|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags1.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags1.outputs_with_consistent_law|0⟧ |
| S_GF3_lags1 | ⟦structures.json|I3_affine_time_laws.S_GF3_lags1.equations_per_output|1,748⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags1.unknowns_per_output|8⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags1.design_rank|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags1.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags1.outputs_with_consistent_law|0⟧ |
| S_GF5_lags1 | ⟦structures.json|I3_affine_time_laws.S_GF5_lags1.equations_per_output|1,748⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags1.unknowns_per_output|8⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags1.design_rank|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags1.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags1.outputs_with_consistent_law|0⟧ |
| S_GF7_lags1 | ⟦structures.json|I3_affine_time_laws.S_GF7_lags1.equations_per_output|1,748⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags1.unknowns_per_output|8⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags1.design_rank|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags1.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags1.outputs_with_consistent_law|0⟧ |
| b_GF2_lags2 | ⟦structures.json|I3_affine_time_laws.b_GF2_lags2.equations_per_output|1,747⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags2.unknowns_per_output|75⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags2.design_rank|73⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags2.outputs|37⟧ | ⟦structures.json|I3_affine_time_laws.b_GF2_lags2.outputs_with_consistent_law|0⟧ |
| x_GF37_lags2 | ⟦structures.json|I3_affine_time_laws.x_GF37_lags2.equations_per_output|1,747⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags2.unknowns_per_output|13⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags2.design_rank|13⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags2.outputs|6⟧ | ⟦structures.json|I3_affine_time_laws.x_GF37_lags2.outputs_with_consistent_law|0⟧ |
| S_GF2_lags2 | ⟦structures.json|I3_affine_time_laws.S_GF2_lags2.equations_per_output|1,747⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags2.unknowns_per_output|15⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags2.design_rank|13⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags2.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF2_lags2.outputs_with_consistent_law|0⟧ |
| S_GF3_lags2 | ⟦structures.json|I3_affine_time_laws.S_GF3_lags2.equations_per_output|1,747⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags2.unknowns_per_output|15⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags2.design_rank|13⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags2.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF3_lags2.outputs_with_consistent_law|0⟧ |
| S_GF5_lags2 | ⟦structures.json|I3_affine_time_laws.S_GF5_lags2.equations_per_output|1,747⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags2.unknowns_per_output|15⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags2.design_rank|13⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags2.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF5_lags2.outputs_with_consistent_law|0⟧ |
| S_GF7_lags2 | ⟦structures.json|I3_affine_time_laws.S_GF7_lags2.equations_per_output|1,747⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags2.unknowns_per_output|15⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags2.design_rank|13⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags2.outputs|7⟧ | ⟦structures.json|I3_affine_time_laws.S_GF7_lags2.outputs_with_consistent_law|0⟧ |

סך הכול רכיבים עם חוק עקבי: ⟦structures.json|I3_total_consistent_outputs|0⟧.

## ב. נורמת השארית

**הבדיקה.** התאמת ריבועים פחותים של חוק ליניארי, מהעבר אל ההווה. הבדיקה נעשתה גם בזמן הפוך.

**נקודת הייחוס היא ספירת ממדים.** התאמה עם k פרמטרים בולעת חלק `k/(n-1)` מכל וקטור, בלי קשר לתוכן שלו. לכן יחס סביב אחד פירושו שהחוק לא הסביר יותר ממה שמספר הפרמטרים שלו מחייב.

| רצף ומספר צעדים | חלק שנבלע קדימה | חלק שנבלע אחורה | ספירת הממדים | יחס קדימה לייחוס |
|---|---|---|---|---|
| b_lags1 | ⟦structures.json|R_residual_norm.b_lags1.share_absorbed_forward_6dp|0.019931⟧ | ⟦structures.json|R_residual_norm.b_lags1.share_absorbed_reversed_6dp|0.020198⟧ | ⟦structures.json|R_residual_norm.b_lags1.dimension_count_reference_6dp|0.021179⟧ | ⟦structures.json|R_residual_norm.b_lags1.forward_over_reference_3dp|0.941⟧ |
| b_lags2 | ⟦structures.json|R_residual_norm.b_lags2.share_absorbed_forward_6dp|0.040575⟧ | ⟦structures.json|R_residual_norm.b_lags2.share_absorbed_reversed_6dp|0.040896⟧ | ⟦structures.json|R_residual_norm.b_lags2.dimension_count_reference_6dp|0.042383⟧ | ⟦structures.json|R_residual_norm.b_lags2.forward_over_reference_3dp|0.957⟧ |
| b_lags5 | ⟦structures.json|R_residual_norm.b_lags5.share_absorbed_forward_6dp|0.103062⟧ | ⟦structures.json|R_residual_norm.b_lags5.share_absorbed_reversed_6dp|0.103760⟧ | ⟦structures.json|R_residual_norm.b_lags5.dimension_count_reference_6dp|0.106139⟧ | ⟦structures.json|R_residual_norm.b_lags5.forward_over_reference_3dp|0.971⟧ |
| x_lags1 | ⟦structures.json|R_residual_norm.x_lags1.share_absorbed_forward_6dp|0.002741⟧ | ⟦structures.json|R_residual_norm.x_lags1.share_absorbed_reversed_6dp|0.004546⟧ | ⟦structures.json|R_residual_norm.x_lags1.dimension_count_reference_6dp|0.003434⟧ | ⟦structures.json|R_residual_norm.x_lags1.forward_over_reference_3dp|0.798⟧ |
| x_lags2 | ⟦structures.json|R_residual_norm.x_lags2.share_absorbed_forward_6dp|0.006899⟧ | ⟦structures.json|R_residual_norm.x_lags2.share_absorbed_reversed_6dp|0.006466⟧ | ⟦structures.json|R_residual_norm.x_lags2.dimension_count_reference_6dp|0.006873⟧ | ⟦structures.json|R_residual_norm.x_lags2.forward_over_reference_3dp|1.004⟧ |
| x_lags5 | ⟦structures.json|R_residual_norm.x_lags5.share_absorbed_forward_6dp|0.017550⟧ | ⟦structures.json|R_residual_norm.x_lags5.share_absorbed_reversed_6dp|0.022087⟧ | ⟦structures.json|R_residual_norm.x_lags5.dimension_count_reference_6dp|0.017212⟧ | ⟦structures.json|R_residual_norm.x_lags5.forward_over_reference_3dp|1.020⟧ |
| S_lags1 | ⟦structures.json|R_residual_norm.S_lags1.share_absorbed_forward_6dp|0.004637⟧ | ⟦structures.json|R_residual_norm.S_lags1.share_absorbed_reversed_6dp|0.004382⟧ | ⟦structures.json|R_residual_norm.S_lags1.dimension_count_reference_6dp|0.004007⟧ | ⟦structures.json|R_residual_norm.S_lags1.forward_over_reference_3dp|1.157⟧ |
| S_lags2 | ⟦structures.json|R_residual_norm.S_lags2.share_absorbed_forward_6dp|0.007155⟧ | ⟦structures.json|R_residual_norm.S_lags2.share_absorbed_reversed_6dp|0.006815⟧ | ⟦structures.json|R_residual_norm.S_lags2.dimension_count_reference_6dp|0.008018⟧ | ⟦structures.json|R_residual_norm.S_lags2.forward_over_reference_3dp|0.892⟧ |
| S_lags5 | ⟦structures.json|R_residual_norm.S_lags5.share_absorbed_forward_6dp|0.018899⟧ | ⟦structures.json|R_residual_norm.S_lags5.share_absorbed_reversed_6dp|0.018439⟧ | ⟦structures.json|R_residual_norm.S_lags5.dimension_count_reference_6dp|0.020080⟧ | ⟦structures.json|R_residual_norm.S_lags5.forward_over_reference_3dp|0.941⟧ |
| rank_lags1 | ⟦structures.json|R_residual_norm.rank_lags1.share_absorbed_forward_6dp|0.000277⟧ | ⟦structures.json|R_residual_norm.rank_lags1.share_absorbed_reversed_6dp|0.000277⟧ | ⟦structures.json|R_residual_norm.rank_lags1.dimension_count_reference_6dp|0.000572⟧ | ⟦structures.json|R_residual_norm.rank_lags1.forward_over_reference_3dp|0.484⟧ |
| rank_lags2 | ⟦structures.json|R_residual_norm.rank_lags2.share_absorbed_forward_6dp|0.000287⟧ | ⟦structures.json|R_residual_norm.rank_lags2.share_absorbed_reversed_6dp|0.000309⟧ | ⟦structures.json|R_residual_norm.rank_lags2.dimension_count_reference_6dp|0.001145⟧ | ⟦structures.json|R_residual_norm.rank_lags2.forward_over_reference_3dp|0.250⟧ |
| rank_lags5 | ⟦structures.json|R_residual_norm.rank_lags5.share_absorbed_forward_6dp|0.004957⟧ | ⟦structures.json|R_residual_norm.rank_lags5.share_absorbed_reversed_6dp|0.004967⟧ | ⟦structures.json|R_residual_norm.rank_lags5.dimension_count_reference_6dp|0.002869⟧ | ⟦structures.json|R_residual_norm.rank_lags5.forward_over_reference_3dp|1.728⟧ |

## ג. מבנים שמשפטים מחייבים

### ג.1 Erdős–Szekeres: תת־סדרות מונוטוניות של z לאורך הזמן

- התת־סדרה העולה הארוכה ביותר: ⟦structures.json|E1_LIS_full|74⟧.
- התת־סדרה היורדת הארוכה ביותר: ⟦structures.json|E1_LDS_full|79⟧.
- המכפלה שלהן היא ⟦structures.json|E1_product|5,846⟧. המשפט מחייב שהמכפלה תהיה לפחות n, וזה אכן מתקיים: ⟦structures.json|E1_forced_bound_product_at_least_n|אמת⟧.
- המשפט מחייב גם שהארוכה מבין השתיים תהיה לפחות ⟦structures.json|E1_forced_min_of_max_ceil_sqrt_n|42⟧.

**מנייה מדויקת בחלונות של ⟦structures.json|E2_window_size|40⟧ רשומות.** בכל חלון, מספר הסדרים שיש להם אורך עולה ואורך יורד נתונים חושב במדויק: RSK ונוסחת אורכי הווים. סכום המנייה שווה בדיוק למספר כל הסדרים: ⟦structures.json|E2_enumeration_total_equals_W_factorial|אמת⟧.
- נבדקו ⟦structures.json|E2_number_of_windows|43⟧ חלונות.
- הקצה הקיצוני ביותר בכל החלונות הוא ⟦structures.json|E2_min_log2_share_any_tail|-7.15⟧, בביטים (log2 של חלק הסדרים).
- מספר הקצוות שנבדקו, בביטים: ⟦structures.json|E2_log2_number_of_tails_examined|7.426⟧.

### ג.2 Dilworth ו־Mirsky: הסדר החלקי של הרשומות

שני סדרים חלקיים הושוו. בראשון, רשומה קטנה מאחרת אם היא קודמת לה בזמן **וגם** קטנה ממנה בסריג. בשני, רשומה קטנה מאחרת אם היא קטנה ממנה בסריג בלבד.

| סדר חלקי | זוגות ברי השוואה | גובה (שרשרת ארוכה ביותר) | רוחב (Dilworth) | גובה כפול רוחב לפחות n |
|---|---|---|---|---|
| time_and_lattice | ⟦structures.json|D_dilworth_mirsky.time_and_lattice.comparable_pairs|260,162⟧ | ⟦structures.json|D_dilworth_mirsky.time_and_lattice.height|12⟧ | ⟦structures.json|D_dilworth_mirsky.time_and_lattice.width|475⟧ | ⟦structures.json|D_dilworth_mirsky.time_and_lattice.height_times_width_at_least_n|אמת⟧ |
| lattice_only | ⟦structures.json|D_dilworth_mirsky.lattice_only.comparable_pairs|516,111⟧ | ⟦structures.json|D_dilworth_mirsky.lattice_only.height|22⟧ | ⟦structures.json|D_dilworth_mirsky.lattice_only.width|268⟧ | ⟦structures.json|D_dilworth_mirsky.lattice_only.height_times_width_at_least_n|אמת⟧ |

החלק מזוגות ברי ההשוואה בסריג שגם מכבדים את סדר הזמן: ⟦structures.json|D_dilworth_mirsky.share_of_lattice_comparabilities_that_respect_time_6dp|0.504081⟧.

### ג.3 כיסויים וחסם Schönheim

**נקודת הייחוס.** חסם Schönheim הוא המספר הקטן ביותר של קבוצות בגודל שש שיכולות לכסות את כל תת־הקבוצות בגודל t. הכיסוי בפועל לאורך הזמן הושווה לחסם הזה, וגם לכיסוי חמדני שנבנה מאותן רשומות.

| t | מספר תת־הקבוצות | חסם Schönheim | הרישא הראשונה שמכסה הכול | כיסוי חמדני מאותן רשומות |
|---|---|---|---|---|
| t2 | ⟦structures.json|C_coverings.t2.t_subsets|666⟧ | ⟦structures.json|C_coverings.t2.schonheim_lower_bound|50⟧ | ⟦structures.json|C_coverings.t2.first_prefix_covering_all|316⟧ | ⟦structures.json|C_coverings.t2.greedy_cover_from_same_records|74⟧ |
| t3 | ⟦structures.json|C_coverings.t3.t_subsets|7,770⟧ | ⟦structures.json|C_coverings.t3.schonheim_lower_bound|401⟧ | ⟦structures.json|C_coverings.t3.first_prefix_covering_all|None⟧ | ⟦structures.json|C_coverings.t3.greedy_cover_from_same_records|964⟧ |
| t4 | ⟦structures.json|C_coverings.t4.t_subsets|66,045⟧ | ⟦structures.json|C_coverings.t4.schonheim_lower_bound|4,662⟧ | ⟦structures.json|C_coverings.t4.first_prefix_covering_all|None⟧ | ⟦structures.json|C_coverings.t4.greedy_cover_from_same_records|1,749⟧ |

### ג.4 van der Waerden (מסוג רמזי)

**נקודת הייחוס.** מכל צביעה בשני צבעים של אינדקסי הזמן, באורך n, חייבת לצאת סדרה חשבונית חד־צבעית שאורכה לפחות שש. הסיבה: מספר van der Waerden `W(2,6)` (ערך ידוע מהספרות) אינו גדול מ־n.

- האורך שהמשפט מחייב: ⟦structures.json|V_forced_length_for_2_colourings_W_2_6_1132|6⟧.
- ביטי השייכות, הסדרה החשבונית הארוכה ביותר של הופעות: מינימום ⟦structures.json|V_min_over_bits_of_longest_AP_of_present|6⟧, מקסימום ⟦structures.json|V_max_over_bits_of_longest_AP_of_present|8⟧.

## ד. מקדם מולטינומי

log2 של מספר הסדרים של המצבים המלאים: ⟦structures.json|M_log2_orders_of_full_states_3dp|16324.217⟧. זו נקודת הייחוס של חקירה 4.

## ה. מה יוצא מכל נקודות הייחוס

- **אינווריאנטים.** אין אינווריאנט מעבר לזה שידוע מהגדרת המרחב: הממד הוא ⟦structures.json|I1_static_affine_invariants.p2.affine_invariants_dimension|1⟧ בכל השדות שנבדקו.
- **חוקים ליניאריים.** כל הרצפים נמצאים בסיבוכיות ליניארית של חצי האורך, בסטייה של ⟦structures.json|I2_max_abs_deviation_from_half|4⟧ לכל היותר. לפי המנייה המדויקת, זו בדיוק הסיבוכיות שיש לרוב הרצפים, ולא הסיבוכיות של רצף שמציית לחוק רקורסיבי. מספר החוקים האפיניים העקביים: ⟦structures.json|I3_total_consistent_outputs|0⟧.
- **נורמת השארית.** החוק הליניארי מהעבר בולע בערך את מה שספירת הממדים מחייבת. דוגמה: בביטי השייכות בצעד אחד הוא בולע ⟦structures.json|R_residual_norm.b_lags1.share_absorbed_forward_6dp|0.019931⟧, מול ייחוס של ⟦structures.json|R_residual_norm.b_lags1.dimension_count_reference_6dp|0.021179⟧.
- **Erdős–Szekeres.** התת־סדרות המונוטוניות הן ברמה שהמשפט מחייב. בחלונות, הקצה הקיצוני ביותר (⟦structures.json|E2_min_log2_share_any_tail|-7.15⟧ ביטים) קטן ממספר הקצוות שנבדקו (⟦structures.json|E2_log2_number_of_tails_examined|7.426⟧ ביטים), ולכן אין בו מבנה.
- **Dilworth: כיוון הזמן מול הסדר בסריג.** מבין הזוגות ברי ההשוואה בסריג, חלק ⟦structures.json|D_dilworth_mirsky.share_of_lattice_comparabilities_that_respect_time_6dp|0.504081⟧ הולך בכיוון הזמן. כל זוג בר השוואה הולך בכיוון הזמן או נגדו. חלק של חצי פירושו שלזמן אין כיוון בסריג. אילו הזמן היה מתקדם במעלה הסריג או במורדו, החלק היה קרוב לאחד או לאפס.
- **כיסויים.** כל הזוגות כוסו לראשונה ברישא באורך ⟦structures.json|C_coverings.t2.first_prefix_covering_all|316⟧. חסם Schönheim הוא ⟦structures.json|C_coverings.t2.schonheim_lower_bound|50⟧, ומאותן רשומות אפשר לכסות ב־⟦structures.json|C_coverings.t2.greedy_cover_from_same_records|74⟧. לכן סדר הזמן אינו סדר של כיסוי מתוכנן.
- **van der Waerden.** הסדרות החשבוניות החד־צבעיות ארוכות לכל היותר ⟦structures.json|V_max_over_bits_of_longest_AP_of_present|8⟧, כשהמשפט מחייב ⟦structures.json|V_forced_length_for_2_colourings_W_2_6_1132|6⟧. כלומר הן ברמה שהמשפט מחייב, ולא מעליה.

**מסקנה.** לפי כל נקודות הייחוס האלה, סדר הזמן לא מכיל מבנה מעבר למה שהמתמטיקה מחייבת מכל רצף באורך הזה, בהיטלים ובמחלקות שנבדקו. עדיין לא נבדקו: כללים מבניים לא ליניאריים על המצב המלא, כמו פעולות סריג ו־μ עם פרמטרים, ומשפט de Bruijn–Erdős. אם התכוונת אליהם, אוסיף אותם.

