# חקירה 3, שלב ראשון: המטריקות (U1), והאם סדר הזמן נושא מידע (U2)

## מבוא

- **השאלות:** ‏U1: אילו מטריקות מגדירות "קרוב" במרחב. ‏U2: האם הרשומה הנוכחית מספרת משהו על הרשומה הבאה, מעבר למה שקורה כשסדר הרשומות מעורבב.
- **עיקרון:** אין שום הנחה על מקור הנתונים, ואין שום התפלגות. מודל ההשוואה היחיד הוא ערבוב של סדר הרשומות הקיימות.
- **מקור המספרים:** כל מספר בדוח נלקח מפלט המכונה (`results/*.json`) על ידי `i3_render.py`. הבודק `i3_check.py` משווה כל מספר לפלט, ונכשל אם יש מספר בלי מקור.

## חלק א: הנתונים

- מספר הרשומות בקובץ: ⟦data.json|D1_file_records|4,558⟧. מספר הרשומות ב־S11: ⟦data.json|D1_s11_records|1,749⟧, מ־⟦data.json|D1_s11_first_last_date.0|2011-03-05⟧ עד ⟦data.json|D1_s11_first_last_date.1|2026-11-07⟧.
- רשומות ב־S11 שבהן הצירוף אינו בסדר עולה ממש: ⟦data.json|D1_s11_rows_not_strictly_increasing|0⟧. כל הערכים בטווח: ⟦data.json|D1_s11_values_in_1_37|אמת⟧. ערכי Abc: ⟦data.json|D1_s11_abc_values|[1, 2, 3, 4, 5, 6, 7]⟧.
- צירופים שונים: ⟦data.json|D1_s11_distinct_x|1,749⟧. זוגות (צירוף, Abc) שונים: ⟦data.json|D1_s11_distinct_x_abc|1,749⟧.
- הרצף שחולץ זהה לרצף של חקירה 2 (`seq.json`), בכל השדות: ⟦data.json|D1_crosscheck_inv2_seq_equal|אמת⟧.

## חלק ב: U1, המטריקות

### ב.1 ההגדרות

כל המטריקות מוגדרות על האובייקט עצמו, הצירוף x או הערך Abc, ולא על הכתובת z. לכן הן לא תלויות בבחירת הקידוד.

| שם | ההגדרה | מה היא מודדת |
|---|---|---|
| `d_J` | מספר האיברים שאינם משותפים: `6 − |x ∩ y|`, שהוא חצי מגודל ההפרש הסימטרי | כמה מספרים מחליפים כדי לעבור מצירוף לצירוף. לא תלוי בערכי המספרים, רק בזהותם (מטריקת Johnson) |
| `d_L1x` | `Σ |x_k − y_k|` על הקואורדינטות הממוינות | המרחק בסריג (Δ, ≤): מספר צעדי הכיסוי הקצר ביותר בין שני צירופים |
| `d_L1S` | `Σ |S_k − S'_k|` על שבעת הפערים | כמה שונה "הצורה" של הצירוף: הרווחים בין המספרים |
| `d_eq` | `0` אם ערכי Abc שווים, ו־`1` אחרת | שוויון בלבד. לא מניח שום סדר או מבנה על ערכי Abc |

### ב.2 אימות חישובי

- **`d_J`:** הזהות `6 − |x ∩ y| = |x △ y| / 2` נבדקה על ⟦metrics.json|M1_pairs_checked|3,059,001⟧ זוגות רשומות. אי־התאמות: ⟦metrics.json|M1_johnson_identity_mismatches|0⟧.
- **`d_L1x` הוא המרחק בסריג, הוכחה:**
  - המקסימום והמינימום רכיב־רכיב של שני צירופים ממוינים נשארים צירופים ממוינים. לכן הם ה־join וה־meet ב־(Δ, ≤).
  - פונקציית הדרגה היא `r(x) = Σ(x_k − k)`, והסריג מודולרי. לכן מרחק הכיסוי הוא `r(x∨y) − r(x∧y) = Σ(max − min) = Σ|x_k − y_k|`.
- **`d_L1x`, אימות על כל הסריג:** נבנה גרף הכיסוי של כל Δ: ⟦metrics.json|M2_delta_size|2,324,784⟧ צירופים, ⟦metrics.json|M2_covering_pairs|11,686,752⟧ זוגות כיסוי. דירוגי colex הם בדיוק טווח האינדקסים: ⟦metrics.json|M2_colex_ranks_are_0_to_size_minus_1|אמת⟧. חיפוש לרוחב (BFS) מארבעה מקורות, והשוואה ל־`d_L1x` בכל הצירופים:

| מקור | הצירוף | צירופים שהושגו | מרחק מרבי | אי־התאמות מול `d_L1x` |
|---|---|---|---|---|
| התחתון | ⟦metrics.json|M2_bfs_vs_L1.bottom.source|[1, 2, 3, 4, 5, 6]⟧ | ⟦metrics.json|M2_bfs_vs_L1.bottom.reached|2,324,784⟧ | ⟦metrics.json|M2_bfs_vs_L1.bottom.max_distance|186⟧ | ⟦metrics.json|M2_bfs_vs_L1.bottom.mismatches_vs_L1|0⟧ |
| העליון | ⟦metrics.json|M2_bfs_vs_L1.top.source|[32, 33, 34, 35, 36, 37]⟧ | ⟦metrics.json|M2_bfs_vs_L1.top.reached|2,324,784⟧ | ⟦metrics.json|M2_bfs_vs_L1.top.max_distance|186⟧ | ⟦metrics.json|M2_bfs_vs_L1.top.mismatches_vs_L1|0⟧ |
| הרשומה הראשונה ב־S11 | ⟦metrics.json|M2_bfs_vs_L1.s11_first.source|[2, 17, 19, 21, 26, 31]⟧ | ⟦metrics.json|M2_bfs_vs_L1.s11_first.reached|2,324,784⟧ | ⟦metrics.json|M2_bfs_vs_L1.s11_first.max_distance|95⟧ | ⟦metrics.json|M2_bfs_vs_L1.s11_first.mismatches_vs_L1|0⟧ |
| הרשומה האחרונה ב־S11 | ⟦metrics.json|M2_bfs_vs_L1.s11_last.source|[2, 27, 28, 32, 35, 36]⟧ | ⟦metrics.json|M2_bfs_vs_L1.s11_last.reached|2,324,784⟧ | ⟦metrics.json|M2_bfs_vs_L1.s11_last.max_distance|139⟧ | ⟦metrics.json|M2_bfs_vs_L1.s11_last.mismatches_vs_L1|0⟧ |

- **הנוסחה על זוגות S11:** זוגות שבהם ה־join או ה־meet יוצאים מ־Δ: ⟦metrics.json|M2_join_meet_leave_delta|0⟧. אי־התאמות ל־`r(x∨y) − r(x∧y)`: ⟦metrics.json|M2_L1_eq_rjoin_minus_rmeet_mismatches|0⟧. אי־התאמות ל־`r(x) + r(y) − 2·r(x∧y)`: ⟦metrics.json|M2_L1_eq_modular_formula_mismatches|0⟧.
- **אינווריאנטיות להיפוך μ** של חקירה 1, על כל זוגות S11. אי־התאמות: `d_J`: ⟦metrics.json|M3_mu_invariance_mismatches.d_J|0⟧, ‏`d_L1x`: ⟦metrics.json|M3_mu_invariance_mismatches.d_L1x|0⟧, ‏`d_L1S`: ⟦metrics.json|M3_mu_invariance_mismatches.d_L1S|0⟧.
- **למה לא מרחק בכתובת:** צעד כיסוי אחד, כלומר `d_L1x` שווה ל־`1`, משנה את דירוג colex בין ⟦metrics.json|M2_colex_jump_over_one_covering_step_min_max.0|1⟧ ל־⟦metrics.json|M2_colex_jump_over_one_covering_step_min_max.1|324,632⟧. הפרש בכתובת לא מודד קרבה.
- **אקסיומות המטריקה על מטריצות S11:**
  - `d_J`: אלכסון אפס: ⟦metrics.json|M4_metric_axioms_on_matrices.d_J.zero_diagonal|אמת⟧. סימטרית: ⟦metrics.json|M4_metric_axioms_on_matrices.d_J.symmetric|אמת⟧. חיובית בין רשומות שונות: ⟦metrics.json|M4_metric_axioms_on_matrices.d_J.positive_off_diagonal_for_distinct|אמת⟧.
  - `d_L1x`: אלכסון אפס: ⟦metrics.json|M4_metric_axioms_on_matrices.d_L1x.zero_diagonal|אמת⟧. סימטרית: ⟦metrics.json|M4_metric_axioms_on_matrices.d_L1x.symmetric|אמת⟧. חיובית בין רשומות שונות: ⟦metrics.json|M4_metric_axioms_on_matrices.d_L1x.positive_off_diagonal_for_distinct|אמת⟧.
  - `d_L1S`: אלכסון אפס: ⟦metrics.json|M4_metric_axioms_on_matrices.d_L1S.zero_diagonal|אמת⟧. סימטרית: ⟦metrics.json|M4_metric_axioms_on_matrices.d_L1S.symmetric|אמת⟧. חיובית בין רשומות שונות: ⟦metrics.json|M4_metric_axioms_on_matrices.d_L1S.positive_off_diagonal_for_distinct|אמת⟧.
  - `d_eq_Abc`: אלכסון אפס: ⟦metrics.json|M4_metric_axioms_on_matrices.d_eq_Abc.zero_diagonal|אמת⟧. סימטרית: ⟦metrics.json|M4_metric_axioms_on_matrices.d_eq_Abc.symmetric|אמת⟧. חיובית בין רשומות שונות: ⟦metrics.json|M4_metric_axioms_on_matrices.d_eq_Abc.positive_off_diagonal_for_distinct|not applicable (Abc values repeat)⟧.

### ב.3 התפלגות המרחקים בין כל ⟦metrics.json|M4_unordered_distinct_pairs|1,528,626⟧ זוגות הרשומות ב־S11

| מטריקה | מינימום | מקסימום | ממוצע (שבר מדויק) | ממוצע |
|---|---|---|---|---|
| `d_J` | ⟦metrics.json|M4_pair_distributions.d_J.min|1⟧ | ⟦metrics.json|M4_pair_distributions.d_J.max|6⟧ | ⟦metrics.json|M4_pair_distributions.d_J.mean_exact|3842360/764313⟧ | ⟦metrics.json|M4_pair_distributions.d_J.mean_6dp|5.027207⟧ |
| `d_L1x` | ⟦metrics.json|M4_pair_distributions.d_L1x.min|1⟧ | ⟦metrics.json|M4_pair_distributions.d_L1x.max|148⟧ | ⟦metrics.json|M4_pair_distributions.d_L1x.mean_exact|2460280/69483⟧ | ⟦metrics.json|M4_pair_distributions.d_L1x.mean_6dp|35.408373⟧ |
| `d_L1S` | ⟦metrics.json|M4_pair_distributions.d_L1S.min|2⟧ | ⟦metrics.json|M4_pair_distributions.d_L1S.max|62⟧ | ⟦metrics.json|M4_pair_distributions.d_L1S.mean_exact|8087724/254771⟧ | ⟦metrics.json|M4_pair_distributions.d_L1S.mean_6dp|31.745073⟧ |
| `d_eq_Abc` | ⟦metrics.json|M4_pair_distributions.d_eq_Abc.min|0⟧ | ⟦metrics.json|M4_pair_distributions.d_eq_Abc.max|1⟧ | ⟦metrics.json|M4_pair_distributions.d_eq_Abc.mean_exact|1310599/1528626⟧ | ⟦metrics.json|M4_pair_distributions.d_eq_Abc.mean_6dp|0.857371⟧ |

### ב.4 האם המטריקות מודדות דברים שונים? מתאם Pearson על פני כל הזוגות

| צמד | מתאם |
|---|---|
| `d_J~d_L1x` | ⟦metrics.json|M5_pearson_between_metrics_over_pairs.d_J~d_L1x|0.209776⟧ |
| `d_J~d_L1S` | ⟦metrics.json|M5_pearson_between_metrics_over_pairs.d_J~d_L1S|0.153358⟧ |
| `d_J~d_eq_Abc` | ⟦metrics.json|M5_pearson_between_metrics_over_pairs.d_J~d_eq_Abc|-0.000543⟧ |
| `d_L1x~d_L1S` | ⟦metrics.json|M5_pearson_between_metrics_over_pairs.d_L1x~d_L1S|0.606417⟧ |
| `d_L1x~d_eq_Abc` | ⟦metrics.json|M5_pearson_between_metrics_over_pairs.d_L1x~d_eq_Abc|0.000651⟧ |
| `d_L1S~d_eq_Abc` | ⟦metrics.json|M5_pearson_between_metrics_over_pairs.d_L1S~d_eq_Abc|0.000631⟧ |

### ב.5 ההכרעה על U1

- **אין מטריקה "נכונה" אחת.** כל אחת מהשלוש מגדירה מושג אחר של קרבה, והמתאמים ביניהן (ב.4) מראים שהן לא ניתנות להחלפה זו בזו.
- **`d_L1x` מוצדקת יותר מהאחרות:** זה מרחק הגרף של מבנה הסדר שהוכח בחקירה 1, וזה אומת כאן על כל הסריג.
- **`d_J` ו־`d_L1S` נשמרות** כי הן מודדות היבטים שאינם תלויים בסדר: זהות המספרים, וצורת הרווחים.
- **Abc נמדד בנפרד, ב־`d_eq`.** כך לא מערבבים את שני הרכיבים, ולא מניחים מבנה על Abc.
- **הכרעה, שנקבעה לפני חלק ג:** כל שלוש המטריקות של x, ו־`d_eq` ל־Abc, נכנסות למבחנים. הן נבדקות כמשפחה אחת, עם תיקון לריבוי מבחנים.

## חלק ג: U2, האם סדר הזמן נושא מידע

### ג.1 מודל ההשוואה והפרמטרים, שנקבעו לפני ההרצה

- **מודל ההשוואה:** ערבוב אחיד של סדר הרשומות. כל רשומה (x, Abc) נשמרת שלמה. ‏⟦order.json|O0_prereg.permutations|2,000⟧ ערבובים, זרע ⟦order.json|O0_prereg.seed|20,261,113⟧.
- **מבחן דו־צדדי. תיקון Holm** על כל ⟦order.json|O2_tests_total|14⟧ המבחנים, ברמה ⟦order.json|O0_prereg.alpha|1/20⟧. ערך p הקטן ביותר שאפשר לקבל: ⟦order.json|O2_min_attainable_p_exact|1/2001⟧. הוא קטן מהסף הראשון של Holm: ⟦order.json|O2_min_p_below_first_holm_threshold|אמת⟧. לכן מספר הערבובים מספיק כדי שמבחן יוכל להידחות.
- **למה המודל הזה מוצדק:** הוא משתמש רק ברשומות הקיימות. הוא הורס דבר אחד בלבד, את הקשר בין רשומה לרשומה שאחריה, וזה בדיוק מה שנבדק.
- **מבחני A, קרבה בין רשומות עוקבות:** ממוצע המרחק בין רשומה לרשומה שאחריה, מול הממוצע תחת ערבוב.
  - **הוכחה שממוצע ההשוואה מדויק:** בסדר אקראי אחיד, כל זוג עוקב הוא זוג אקראי אחיד של רשומות שונות. לכן ממוצע ההשוואה הוא בדיוק הממוצע בטבלה ב.3.
- **מבחני B, "קרוב מוביל לקרוב" (מתאם Mantel, פיגור `1`):** המתאם, על פני כל זוגות הזמנים (s, t), בין המרחק של הרשומות s ו־t לבין המרחק של הרשומות שבאות אחריהן. כולל כיוונים צולבים: x אל Abc, ו־Abc אל x.

### ג.2 התוצאות

| מבחן | מטריקה (בזמן `t` ← בזמן `t+1`) | נצפה | ממוצע תחת ערבוב | סטיית תקן תחת ערבוב | p | סף Holm | נדחה |
|---|---|---|---|---|---|---|---|
| A1 | `d_J` | ⟦order.json|O2_results.A1.observed_6dp|5.007437⟧ | ⟦order.json|O2_results.A1.perm_mean_6dp|5.026507⟧ | ⟦order.json|O2_results.A1.perm_sd_6dp|0.020305⟧ | ⟦order.json|O2_results.A1.p_6dp|0.333833⟧ | ⟦order.json|O2_results.A1.holm_threshold_exact|1/140⟧ | ⟦order.json|O2_results.A1.holm_reject|שקר⟧ |
| A2 | `d_L1x` | ⟦order.json|O2_results.A2.observed_6dp|35.431350⟧ | ⟦order.json|O2_results.A2.perm_mean_6dp|35.402229⟧ | ⟦order.json|O2_results.A2.perm_sd_6dp|0.314135⟧ | ⟦order.json|O2_results.A2.p_6dp|0.941029⟧ | ⟦order.json|O2_results.A2.holm_threshold_exact|1/40⟧ | ⟦order.json|O2_results.A2.holm_reject|שקר⟧ |
| A3 | `d_L1S` | ⟦order.json|O2_results.A3.observed_6dp|31.684211⟧ | ⟦order.json|O2_results.A3.perm_mean_6dp|31.740886⟧ | ⟦order.json|O2_results.A3.perm_sd_6dp|0.181640⟧ | ⟦order.json|O2_results.A3.p_6dp|0.720640⟧ | ⟦order.json|O2_results.A3.holm_threshold_exact|1/60⟧ | ⟦order.json|O2_results.A3.holm_reject|שקר⟧ |
| A4 | `d_eq_Abc` | ⟦order.json|O2_results.A4.observed_6dp|0.867277⟧ | ⟦order.json|O2_results.A4.perm_mean_6dp|0.857184⟧ | ⟦order.json|O2_results.A4.perm_sd_6dp|0.008438⟧ | ⟦order.json|O2_results.A4.p_6dp|0.256872⟧ | ⟦order.json|O2_results.A4.holm_threshold_exact|1/200⟧ | ⟦order.json|O2_results.A4.holm_reject|שקר⟧ |
| B1 | `d_J` ← `d_J` | ⟦order.json|O2_results.B1.observed_6dp|-0.000522⟧ | ⟦order.json|O2_results.B1.perm_mean_6dp|-0.000014⟧ | ⟦order.json|O2_results.B1.perm_sd_6dp|0.000826⟧ | ⟦order.json|O2_results.B1.p_6dp|0.538231⟧ | ⟦order.json|O2_results.B1.holm_threshold_exact|1/120⟧ | ⟦order.json|O2_results.B1.holm_reject|שקר⟧ |
| B2 | `d_L1x` ← `d_L1x` | ⟦order.json|O2_results.B2.observed_6dp|-0.014192⟧ | ⟦order.json|O2_results.B2.perm_mean_6dp|0.000172⟧ | ⟦order.json|O2_results.B2.perm_sd_6dp|0.009647⟧ | ⟦order.json|O2_results.B2.p_6dp|0.139930⟧ | ⟦order.json|O2_results.B2.holm_threshold_exact|1/280⟧ | ⟦order.json|O2_results.B2.holm_reject|שקר⟧ |
| B3 | `d_L1S` ← `d_L1S` | ⟦order.json|O2_results.B3.observed_6dp|-0.008843⟧ | ⟦order.json|O2_results.B3.perm_mean_6dp|0.000069⟧ | ⟦order.json|O2_results.B3.perm_sd_6dp|0.007759⟧ | ⟦order.json|O2_results.B3.p_6dp|0.247876⟧ | ⟦order.json|O2_results.B3.holm_threshold_exact|1/220⟧ | ⟦order.json|O2_results.B3.holm_reject|שקר⟧ |
| B4 | `d_eq_Abc` ← `d_eq_Abc` | ⟦order.json|O2_results.B4.observed_6dp|0.001015⟧ | ⟦order.json|O2_results.B4.perm_mean_6dp|-0.000023⟧ | ⟦order.json|O2_results.B4.perm_sd_6dp|0.000806⟧ | ⟦order.json|O2_results.B4.p_6dp|0.193403⟧ | ⟦order.json|O2_results.B4.holm_threshold_exact|1/260⟧ | ⟦order.json|O2_results.B4.holm_reject|שקר⟧ |
| B5 | `d_J` ← `d_eq_Abc` | ⟦order.json|O2_results.B5.observed_6dp|0.000821⟧ | ⟦order.json|O2_results.B5.perm_mean_6dp|-0.000021⟧ | ⟦order.json|O2_results.B5.perm_sd_6dp|0.000816⟧ | ⟦order.json|O2_results.B5.p_6dp|0.303348⟧ | ⟦order.json|O2_results.B5.holm_threshold_exact|1/160⟧ | ⟦order.json|O2_results.B5.holm_reject|שקר⟧ |
| B6 | `d_L1x` ← `d_eq_Abc` | ⟦order.json|O2_results.B6.observed_6dp|0.000007⟧ | ⟦order.json|O2_results.B6.perm_mean_6dp|-0.000036⟧ | ⟦order.json|O2_results.B6.perm_sd_6dp|0.000715⟧ | ⟦order.json|O2_results.B6.p_6dp|0.949025⟧ | ⟦order.json|O2_results.B6.holm_threshold_exact|1/20⟧ | ⟦order.json|O2_results.B6.holm_reject|שקר⟧ |
| B7 | `d_L1S` ← `d_eq_Abc` | ⟦order.json|O2_results.B7.observed_6dp|-0.000458⟧ | ⟦order.json|O2_results.B7.perm_mean_6dp|-0.000017⟧ | ⟦order.json|O2_results.B7.perm_sd_6dp|0.000749⟧ | ⟦order.json|O2_results.B7.p_6dp|0.573213⟧ | ⟦order.json|O2_results.B7.holm_threshold_exact|1/100⟧ | ⟦order.json|O2_results.B7.holm_reject|שקר⟧ |
| B8 | `d_eq_Abc` ← `d_J` | ⟦order.json|O2_results.B8.observed_6dp|-0.000853⟧ | ⟦order.json|O2_results.B8.perm_mean_6dp|0.000003⟧ | ⟦order.json|O2_results.B8.perm_sd_6dp|0.000829⟧ | ⟦order.json|O2_results.B8.p_6dp|0.299350⟧ | ⟦order.json|O2_results.B8.holm_threshold_exact|1/180⟧ | ⟦order.json|O2_results.B8.holm_reject|שקר⟧ |
| B9 | `d_eq_Abc` ← `d_L1x` | ⟦order.json|O2_results.B9.observed_6dp|-0.000868⟧ | ⟦order.json|O2_results.B9.perm_mean_6dp|-0.000013⟧ | ⟦order.json|O2_results.B9.perm_sd_6dp|0.000731⟧ | ⟦order.json|O2_results.B9.p_6dp|0.228886⟧ | ⟦order.json|O2_results.B9.holm_threshold_exact|1/240⟧ | ⟦order.json|O2_results.B9.holm_reject|שקר⟧ |
| B10 | `d_eq_Abc` ← `d_L1S` | ⟦order.json|O2_results.B10.observed_6dp|-0.000412⟧ | ⟦order.json|O2_results.B10.perm_mean_6dp|-0.000005⟧ | ⟦order.json|O2_results.B10.perm_sd_6dp|0.000745⟧ | ⟦order.json|O2_results.B10.p_6dp|0.590705⟧ | ⟦order.json|O2_results.B10.holm_threshold_exact|1/80⟧ | ⟦order.json|O2_results.B10.holm_reject|שקר⟧ |

**הממוצע המדויק תחת ערבוב במבחני A:**
- A1: ⟦order.json|O1_observed_A_consecutive_means.A1.null_mean_exact|3842360/764313⟧, כלומר ⟦order.json|O1_observed_A_consecutive_means.A1.null_mean_6dp|5.027207⟧.
- A2: ⟦order.json|O1_observed_A_consecutive_means.A2.null_mean_exact|2460280/69483⟧, כלומר ⟦order.json|O1_observed_A_consecutive_means.A2.null_mean_6dp|35.408373⟧.
- A3: ⟦order.json|O1_observed_A_consecutive_means.A3.null_mean_exact|8087724/254771⟧, כלומר ⟦order.json|O1_observed_A_consecutive_means.A3.null_mean_6dp|31.745073⟧.
- A4: ⟦order.json|O1_observed_A_consecutive_means.A4.null_mean_exact|1310599/1528626⟧, כלומר ⟦order.json|O1_observed_A_consecutive_means.A4.null_mean_6dp|0.857371⟧.

- מבחנים שנדחו אחרי Holm: ⟦order.json|O2_rejected_after_holm|[]⟧. מבחנים עם p ≤ α לפני התיקון: ⟦order.json|O2_unadjusted_p_le_alpha|[]⟧.
- החישוב בשברים מדויקים והחישוב בנקודה צפה מתאימים במבחני B: ⟦order.json|O1_float_vs_exact_B_max_abs_diff_below_1e-9|אמת⟧.

### ג.3 אימות יכולת הגילוי: אותן רשומות, בסדרים שהתשובה עליהם ידועה מראש

| סדר מבחן | מה נבנה | מבחנים שנדחו אחרי Holm | ערבובים | אפשר לדחות מבחן במספר הערבובים הזה |
|---|---|---|---|---|
| `P0_shuffled` | ערבוב: אין תלות, מעצם הבנייה | ⟦selftest.json|P0_shuffled.rejected_after_holm|[]⟧ | ⟦selftest.json|P0_shuffled.permutations|500⟧ | ⟦selftest.json|P0_shuffled.min_p_below_first_holm_threshold|אמת⟧ |
| `P1_nn_chain_L1x` | שרשרת שכן קרוב לפי `d_L1x`: תלות חזקה | ⟦selftest.json|P1_nn_chain_L1x.rejected_after_holm|[A1, A2, A3, B1, B2, B3]⟧ | ⟦selftest.json|P1_nn_chain_L1x.permutations|500⟧ | ⟦selftest.json|P1_nn_chain_L1x.min_p_below_first_holm_threshold|אמת⟧ |
| `P2_partial_chain_every5` | שרשרת חלקית, צעד שכן קרוב בכל חמישה צעדים: תלות חלשה | ⟦selftest.json|P2_partial_chain_every5.rejected_after_holm|[A1, A2, A3, B1, B2, B3]⟧ | ⟦selftest.json|P2_partial_chain_every5.permutations|500⟧ | ⟦selftest.json|P2_partial_chain_every5.min_p_below_first_holm_threshold|אמת⟧ |
| `P3_grouped_by_Abc` | קיבוץ לפי Abc: תלות חזקה ב־Abc | ⟦selftest.json|P3_grouped_by_Abc.rejected_after_holm|[A4, B4]⟧ | ⟦selftest.json|P3_grouped_by_Abc.permutations|500⟧ | ⟦selftest.json|P3_grouped_by_Abc.min_p_below_first_holm_threshold|אמת⟧ |

### ג.4 ההכרעה על U2

- **הממצא, בניסוח המדויק:** אין עדות ל**תלות מטרית בפיגור של צעד אחד**. כלומר, אף מבחן לא מצא שרשומות עוקבות קרובות או רחוקות יותר מהרגיל, או שזוגות קרובים מובילים לזוגות קרובים, בארבע המטריקות. אף מבחן לא נדחה אחרי תיקון Holm.
- **מה המבחנים האלה לא רואים:** תלות שאינה משנה את יחסי המרחק. למשל, כלל מעבר דטרמיניסטי ששולח מצבים קרובים למצבים רחוקים ומפוזרים. כלל כזה היה עובר את כל ארבעה־עשר המבחנים בלי להתגלות. האימות בסעיף ג.3 בנה רק תלות מטרית, ולכן הוא מראה יכולת גילוי של תלות מטרית בלבד.
- **למה הגבלה כזו בלתי נמנעת:** מול מרחב של ⟦metrics.json|M2_delta_size|2,324,784⟧ צירופים (ועוד Abc) ו־⟦data.json|D1_s11_records|1,749⟧ תצפיות, אף מבחן לא יכול לזהות "כל תלות". כל מבחן בוחר מחלקה של תלויות שהוא רגיש אליה. מה שנדרש הוא להצהיר על המחלקה, וזה מה שנעשה כאן.
- **לכן U2 לא נסגר.** הוא נענה רק עבור מחלקת התלויות המטריות בפיגור של צעד אחד, על פני כל התקופה כמקשה אחת.
- **מה נשאר פתוח:** זיכרון ארוך יותר (U5), השפעת הזמן (U6), יציבות לאורך התקופה (U7), שימור הסדר בסריג (U8), ורכיב נסתר (U10).

## חלק ד: שחזור

- `run_i3.sh` מריץ הכול לפי הסדר: `i3_data.py`, ‏`i3_metrics.py`, ‏`i3_order.py`, ‏`i3_selftest.py`, ‏`i3_render.py`, ‏`i3_check.py`.
- הפלטים הגולמיים נמצאים ב־`results/`, וכוללים את הפלט המלא של כל סקריפט.
