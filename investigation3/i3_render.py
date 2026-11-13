#!/usr/bin/env python3
"""Render the report ONLY from the machine outputs (data.json, metrics.json, order.json, selftest.json).
With --mark every number is wrapped as [[file|path|shown]] so that i3_check.py can verify it against the JSON.
Usage: python3 -I i3_render.py <results_dir> <out.md> [--mark]"""
import sys, os, json
R, OUTP = sys.argv[1], sys.argv[2]; MARK = "--mark" in sys.argv
J = {f: json.load(open(os.path.join(R, f))) for f in ["data.json", "metrics.json", "order.json", "selftest.json", "order2.json", "selftest2.json"]}
def get(f, path):
    v = J[f]
    for p in path.split("."): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def show(v):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t) if not isinstance(t, int) else str(t) for t in v) + "]"
    return str(v)
def V(f, path):
    s = show(get(f, path)); return f"⟦{f}|{path}|{s}⟧" if MARK else s
D = lambda p: V("data.json", p); M = lambda p: V("metrics.json", p); O = lambda p: V("order.json", p); T = lambda p: V("selftest.json", p); O2 = lambda p: V("order2.json", p); T2 = lambda p: V("selftest2.json", p)
L = []; w = lambda s="": L.append(s)
res = J["order.json"]["O2_results"]
w("# חקירה 3, שלב ראשון: המטריקות (U1), והאם סדר הזמן נושא מידע (U2)")
w()
w("**סדר הקריאה:** חלק ב עונה על U1. חלק ג הוא בדיקה ראשונה ומוגבלת של U2. חלק ה הוא הבדיקה המלאה של U2, וההכרעה עליו נמצאת שם.")
w()
w("## מבוא")
w()
w("- **השאלות:** ‏U1: אילו מטריקות מגדירות \"קרוב\" במרחב. ‏U2: האם הרשומה הנוכחית מספרת משהו על הרשומה הבאה, מעבר למה שקורה כשסדר הרשומות מעורבב.")
w("- **עיקרון:** אין שום הנחה על מקור הנתונים, ואין שום התפלגות. מודל ההשוואה היחיד הוא ערבוב של סדר הרשומות הקיימות.")
w("- **מקור המספרים:** כל מספר בדוח נלקח מפלט המכונה (`results/*.json`) על ידי `i3_render.py`. הבודק `i3_check.py` משווה כל מספר לפלט, ונכשל אם יש מספר בלי מקור.")
w()
w("## חלק א: הנתונים")
w()
w(f"- מספר הרשומות בקובץ: {D('D1_file_records')}. מספר הרשומות ב־S11: {D('D1_s11_records')}, מ־{D('D1_s11_first_last_date.0')} עד {D('D1_s11_first_last_date.1')}.")
w(f"- רשומות ב־S11 שבהן הצירוף אינו בסדר עולה ממש: {D('D1_s11_rows_not_strictly_increasing')}. כל הערכים בטווח: {D('D1_s11_values_in_1_37')}. ערכי Abc: {D('D1_s11_abc_values')}.")
w(f"- צירופים שונים: {D('D1_s11_distinct_x')}. זוגות (צירוף, Abc) שונים: {D('D1_s11_distinct_x_abc')}.")
w(f"- הרצף שחולץ זהה לרצף של חקירה 2 (`seq.json`), בכל השדות: {D('D1_crosscheck_inv2_seq_equal')}.")
w()
w("## חלק ב: U1, המטריקות")
w()
w("### ב.1 ההגדרות")
w()
w("כל המטריקות מוגדרות על האובייקט עצמו, הצירוף x או הערך Abc, ולא על הכתובת z. לכן הן לא תלויות בבחירת הקידוד.")
w()
w("| שם | ההגדרה | מה היא מודדת |")
w("|---|---|---|")
w("| `d_J` | מספר האיברים שאינם משותפים: `6 − |x ∩ y|`, שהוא חצי מגודל ההפרש הסימטרי | כמה מספרים מחליפים כדי לעבור מצירוף לצירוף. לא תלוי בערכי המספרים, רק בזהותם (מטריקת Johnson) |")
w("| `d_L1x` | `Σ |x_k − y_k|` על הקואורדינטות הממוינות | המרחק בסריג (Δ, ≤): מספר צעדי הכיסוי הקצר ביותר בין שני צירופים |")
w("| `d_L1S` | `Σ |S_k − S'_k|` על שבעת הפערים | כמה שונה \"הצורה\" של הצירוף: הרווחים בין המספרים |")
w("| `d_eq` | `0` אם ערכי Abc שווים, ו־`1` אחרת | שוויון בלבד. לא מניח שום סדר או מבנה על ערכי Abc |")
w()
w("### ב.2 אימות חישובי")
w()
w(f"- **`d_J`:** הזהות `6 − |x ∩ y| = |x △ y| / 2` נבדקה על {M('M1_pairs_checked')} זוגות רשומות. אי־התאמות: {M('M1_johnson_identity_mismatches')}.")
w(f"- **`d_L1x` הוא המרחק בסריג, הוכחה:**")
w("  - המקסימום והמינימום רכיב־רכיב של שני צירופים ממוינים נשארים צירופים ממוינים. לכן הם ה־join וה־meet ב־(Δ, ≤).")
w("  - פונקציית הדרגה היא `r(x) = Σ(x_k − k)`, והסריג מודולרי. לכן מרחק הכיסוי הוא `r(x∨y) − r(x∧y) = Σ(max − min) = Σ|x_k − y_k|`.")
w(f"- **`d_L1x`, אימות על כל הסריג:** נבנה גרף הכיסוי של כל Δ: {M('M2_delta_size')} צירופים, {M('M2_covering_pairs')} זוגות כיסוי. דירוגי colex הם בדיוק טווח האינדקסים: {M('M2_colex_ranks_are_0_to_size_minus_1')}. חיפוש לרוחב (BFS) מארבעה מקורות, והשוואה ל־`d_L1x` בכל הצירופים:")
w()
w("| מקור | הצירוף | צירופים שהושגו | מרחק מרבי | אי־התאמות מול `d_L1x` |")
w("|---|---|---|---|---|")
for nm, lab in [("bottom", "התחתון"), ("top", "העליון"), ("s11_first", "הרשומה הראשונה ב־S11"), ("s11_last", "הרשומה האחרונה ב־S11")]:
    w(f"| {lab} | {M(f'M2_bfs_vs_L1.{nm}.source')} | {M(f'M2_bfs_vs_L1.{nm}.reached')} | {M(f'M2_bfs_vs_L1.{nm}.max_distance')} | {M(f'M2_bfs_vs_L1.{nm}.mismatches_vs_L1')} |")
w()
w(f"- **הנוסחה על זוגות S11:** זוגות שבהם ה־join או ה־meet יוצאים מ־Δ: {M('M2_join_meet_leave_delta')}. אי־התאמות ל־`r(x∨y) − r(x∧y)`: {M('M2_L1_eq_rjoin_minus_rmeet_mismatches')}. אי־התאמות ל־`r(x) + r(y) − 2·r(x∧y)`: {M('M2_L1_eq_modular_formula_mismatches')}.")
w(f"- **אינווריאנטיות להיפוך μ** של חקירה 1, על כל זוגות S11. אי־התאמות: `d_J`: {M('M3_mu_invariance_mismatches.d_J')}, ‏`d_L1x`: {M('M3_mu_invariance_mismatches.d_L1x')}, ‏`d_L1S`: {M('M3_mu_invariance_mismatches.d_L1S')}.")
w(f"- **למה לא מרחק בכתובת:** צעד כיסוי אחד, כלומר `d_L1x` שווה ל־`1`, משנה את דירוג colex בין {M('M2_colex_jump_over_one_covering_step_min_max.0')} ל־{M('M2_colex_jump_over_one_covering_step_min_max.1')}. הפרש בכתובת לא מודד קרבה.")
w("- **אקסיומות המטריקה על מטריצות S11:**")
for nm in ["d_J", "d_L1x", "d_L1S", "d_eq_Abc"]:
    w(f"  - `{nm}`: אלכסון אפס: {M(f'M4_metric_axioms_on_matrices.{nm}.zero_diagonal')}. סימטרית: {M(f'M4_metric_axioms_on_matrices.{nm}.symmetric')}. חיובית בין רשומות שונות: {M(f'M4_metric_axioms_on_matrices.{nm}.positive_off_diagonal_for_distinct')}.")
w()
w(f"### ב.3 התפלגות המרחקים בין כל {M('M4_unordered_distinct_pairs')} זוגות הרשומות ב־S11")
w()
w("| מטריקה | מינימום | מקסימום | ממוצע (שבר מדויק) | ממוצע |")
w("|---|---|---|---|---|")
for nm in ["d_J", "d_L1x", "d_L1S", "d_eq_Abc"]:
    w(f"| `{nm}` | {M(f'M4_pair_distributions.{nm}.min')} | {M(f'M4_pair_distributions.{nm}.max')} | {M(f'M4_pair_distributions.{nm}.mean_exact')} | {M(f'M4_pair_distributions.{nm}.mean_6dp')} |")
w()
w("### ב.4 האם המטריקות מודדות דברים שונים? מתאם Pearson על פני כל הזוגות")
w()
w("| צמד | מתאם |")
w("|---|---|")
for k in J["metrics.json"]["M5_pearson_between_metrics_over_pairs"]:
    w(f"| `{k}` | {M('M5_pearson_between_metrics_over_pairs.' + k)} |")
w()
w("### ב.5 ההכרעה על U1")
w()
w("- **אין מטריקה \"נכונה\" אחת.** כל אחת מהשלוש מגדירה מושג אחר של קרבה, והמתאמים ביניהן (ב.4) מראים שהן לא ניתנות להחלפה זו בזו.")
w("- **`d_L1x` מוצדקת יותר מהאחרות:** זה מרחק הגרף של מבנה הסדר שהוכח בחקירה 1, וזה אומת כאן על כל הסריג.")
w("- **`d_J` ו־`d_L1S` נשמרות** כי הן מודדות היבטים שאינם תלויים בסדר: זהות המספרים, וצורת הרווחים.")
w("- **Abc נמדד בנפרד, ב־`d_eq`.** כך לא מערבבים את שני הרכיבים, ולא מניחים מבנה על Abc.")
w("- **הכרעה, שנקבעה לפני חלק ג:** כל שלוש המטריקות של x, ו־`d_eq` ל־Abc, נכנסות למבחנים. הן נבדקות כמשפחה אחת, עם תיקון לריבוי מבחנים.")
w()
w("## חלק ג: U2, האם סדר הזמן נושא מידע")
w()
pr = J["order.json"]["O0_prereg"]
w("### ג.1 מודל ההשוואה והפרמטרים, שנקבעו לפני ההרצה")
w()
w(f"- **מודל ההשוואה:** ערבוב אחיד של סדר הרשומות. כל רשומה (x, Abc) נשמרת שלמה. ‏{O('O0_prereg.permutations')} ערבובים, זרע {O('O0_prereg.seed')}.")
w(f"- **מבחן דו־צדדי. תיקון Holm** על כל {O('O2_tests_total')} המבחנים, ברמה {O('O0_prereg.alpha')}. ערך p הקטן ביותר שאפשר לקבל: {O('O2_min_attainable_p_exact')}. הוא קטן מהסף הראשון של Holm: {O('O2_min_p_below_first_holm_threshold')}. לכן מספר הערבובים מספיק כדי שמבחן יוכל להידחות.")
w("- **למה המודל הזה מוצדק:** הוא משתמש רק ברשומות הקיימות. הוא הורס דבר אחד בלבד, את הקשר בין רשומה לרשומה שאחריה, וזה בדיוק מה שנבדק.")
w("- **מבחני A, קרבה בין רשומות עוקבות:** ממוצע המרחק בין רשומה לרשומה שאחריה, מול הממוצע תחת ערבוב.")
w("  - **הוכחה שממוצע ההשוואה מדויק:** בסדר אקראי אחיד, כל זוג עוקב הוא זוג אקראי אחיד של רשומות שונות. לכן ממוצע ההשוואה הוא בדיוק הממוצע בטבלה ב.3.")
w("- **מבחני B, \"קרוב מוביל לקרוב\" (מתאם Mantel, פיגור `1`):** המתאם, על פני כל זוגות הזמנים (s, t), בין המרחק של הרשומות s ו־t לבין המרחק של הרשומות שבאות אחריהן. כולל כיוונים צולבים: x אל Abc, ו־Abc אל x.")
w()
w("### ג.2 התוצאות")
w()
w("| מבחן | מטריקה (בזמן `t` ← בזמן `t+1`) | נצפה | ממוצע תחת ערבוב | סטיית תקן תחת ערבוב | p | סף Holm | נדחה |")
w("|---|---|---|---|---|---|---|---|")
for t in ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10"]:
    r = res[t]
    met = f"`{r['metric']}`" if r["kind"] == "A" else f"`{r['input_metric']}` ← `{r['output_metric']}`"
    w(f"| {t} | {met} | {O(f'O2_results.{t}.observed_6dp')} | {O(f'O2_results.{t}.perm_mean_6dp')} | {O(f'O2_results.{t}.perm_sd_6dp')} | {O(f'O2_results.{t}.p_6dp')} | {O(f'O2_results.{t}.holm_threshold_exact')} | {O(f'O2_results.{t}.holm_reject')} |")
w()
w("**הממוצע המדויק תחת ערבוב במבחני A:**")
for t in ["A1", "A2", "A3", "A4"]:
    w(f"- {t}: {O(f'O1_observed_A_consecutive_means.{t}.null_mean_exact')}, כלומר {O(f'O1_observed_A_consecutive_means.{t}.null_mean_6dp')}.")
w()
w(f"- מבחנים שנדחו אחרי Holm: {O('O2_rejected_after_holm')}. מבחנים עם p ≤ α לפני התיקון: {O('O2_unadjusted_p_le_alpha')}.")
w(f"- החישוב בשברים מדויקים והחישוב בנקודה צפה מתאימים במבחני B: {O('O1_float_vs_exact_B_max_abs_diff_below_1e-9')}.")
w()
w("### ג.3 אימות יכולת הגילוי: אותן רשומות, בסדרים שהתשובה עליהם ידועה מראש")
w()
w("| סדר מבחן | מה נבנה | מבחנים שנדחו אחרי Holm | ערבובים | אפשר לדחות מבחן במספר הערבובים הזה |")
w("|---|---|---|---|---|")
lab = {"P0_shuffled": "ערבוב: אין תלות, מעצם הבנייה", "P1_nn_chain_L1x": "שרשרת שכן קרוב לפי `d_L1x`: תלות חזקה",
       "P2_partial_chain_every5": "שרשרת חלקית, צעד שכן קרוב בכל חמישה צעדים: תלות חלשה", "P3_grouped_by_Abc": "קיבוץ לפי Abc: תלות חזקה ב־Abc"}
for k in ["P0_shuffled", "P1_nn_chain_L1x", "P2_partial_chain_every5", "P3_grouped_by_Abc"]:
    w(f"| `{k}` | {lab[k]} | {T(k + '.rejected_after_holm')} | {T(k + '.permutations')} | {T(k + '.min_p_below_first_holm_threshold')} |")
w()
w("### ג.4 ההכרעה על U2")
w()
rej = J["order.json"]["O2_rejected_after_holm"]
if rej:
    w("- **סדר הזמן נושא מידע,** במבחנים שנדחו בטבלה ג.2. אלה הרכיבים והמטריקות שבהם צריך לחפש בהמשך.")
else:
    w("- **הממצא, בניסוח המדויק:** אין עדות ל**תלות מטרית בפיגור של צעד אחד**. כלומר, אף מבחן לא מצא שרשומות עוקבות קרובות או רחוקות יותר מהרגיל, או שזוגות קרובים מובילים לזוגות קרובים, בארבע המטריקות. אף מבחן לא נדחה אחרי תיקון Holm.")
    w("- **מה המבחנים האלה לא רואים:** תלות שאינה משנה את יחסי המרחק. למשל, כלל מעבר דטרמיניסטי ששולח מצבים קרובים למצבים רחוקים ומפוזרים. כלל כזה היה עובר את כל ארבעה־עשר המבחנים בלי להתגלות. האימות בסעיף ג.3 בנה רק תלות מטרית, ולכן הוא מראה יכולת גילוי של תלות מטרית בלבד.")
    w(f"- **למה הגבלה כזו בלתי נמנעת:** מול מרחב של {M('M2_delta_size')} צירופים (ועוד Abc) ו־{D('D1_s11_records')} תצפיות, אף מבחן לא יכול לזהות \"כל תלות\". כל מבחן בוחר מחלקה של תלויות שהוא רגיש אליה. מה שנדרש הוא להצהיר על המחלקה, וזה מה שנעשה כאן.")
    w("- **לכן U2 לא נסגר בחלק ג.** הוא נענה רק עבור מחלקת התלויות המטריות בפיגור של צעד אחד, על פני כל התקופה כמקשה אחת. חלק ה מרחיב את הבדיקה בלי ההגבלות האלה.")
w("- **מה נשאר פתוח:** זיכרון ארוך יותר (U5), השפעת הזמן (U6), יציבות לאורך התקופה (U7), שימור הסדר בסריג (U8), ורכיב נסתר (U10).")
w()
fr = J["order2.json"]["V2_family_results"]; pr2 = J["order2.json"]["V0_prereg"]
w("## חלק ה: U2 במלואו, בלי הגבלה לצעד אחד, לתלות מטרית או לתקופה אחידה")
w()
w("### ה.1 מה נבדק")
w()
w(f"- **מודל ההשוואה:** הרשומות (x, Abc) מעורבבות על פני מקומות הזמן. התאריכים, ימי השבוע, המרווחים והמקומות נשארים צמודים למקום. ‏{O2('V0_prereg.permutations')} ערבובים, זרע {O2('V0_prereg.seed')}.")
w(f"- **פיגורים:** {O2('V0_prereg.lags')}.")
w(f"- **{O2('V1_families')} משפחות, ובהן {O2('V1_statistics_total')} סטטיסטיים:**")
w("  - **PP:** הופעת מספר i ברשומה t מול הופעת מספר j ברשומה `t+k`, לכל זוג מספרים. זו תלות שאינה עוברת דרך מרחקים. למשל, כלל ששולח כל מספר למספר אחר.")
w("  - **AA, PA, AP:** אותו דבר עבור Abc, ובין המספרים ל־Abc בשני הכיוונים.")
w("  - **SS, XX:** ערכי הפערים, וערכי הצירוף הממוין, בין רשומה t לרשומה `t+k`.")
w("  - **MD:** ממוצע המרחק בפיגור k, בארבע המטריקות של חלק ב.")
w(f"  - **PW, AW:** מספרים ו־Abc מול יום בשבוע. ימי השבוע בנתונים, ומספר הרשומות בכל יום (`0` = שני): {O2('V0_weekday_counts')}.")
w(f"  - **PG, AG:** מול המרווח בימים מהרשומה הקודמת. הקטגוריות: {O2('V0_prereg.gap_categories')}. מספר הרשומות בכל קטגוריה: {O2('V0_gap_category_counts')}.")
w(f"  - **PB, AB, SB, XB:** מול {O2('V0_prereg.blocks')} תקופות רצופות: שינויי משטר ויציבות.")
w("  - **PT, AT, ST, XT:** מגמה לינארית לאורך הזמן.")
w("- **שני תיקונים לריבוי מבחנים:**")
w("  - **Westfall–Young maxT** על פני כל הסטטיסטיים יחד. התיקון שולט בטעות מכל סוג ושומר על עוצמה.")
w("  - **מבחן כולל לכל משפחה** (סכום ריבועי z), עם Holm על פני המשפחות.")
w(f"- ערך p הקטן ביותר שאפשר לקבל: {O2('V2_min_attainable_p_exact')}. הוא קטן מהסף הראשון של Holm: {O2('V2_min_p_below_first_holm_threshold')}. סטטיסטיים שהוצאו כי אין להם שונות תחת ערבוב: {O2('V1_statistics_with_zero_permutation_variance_excluded')}.")
w()
w("### ה.2 התוצאות לפי משפחה")
w()
w("| משפחה | סטטיסטיים | p כולל | סף Holm | נדחתה (Holm) | z מרבי בערך מוחלט | p מתוקן (maxT) הקטן ביותר | נדחה סטטיסטי (maxT) |")
w("|---|---|---|---|---|---|---|---|")
for f in fr:
    w(f"| {f} | {O2(f'V2_family_results.{f}.statistics')} | {O2(f'V2_family_results.{f}.omnibus_p_6dp')} | {O2(f'V2_family_results.{f}.holm_threshold_exact')} | {O2(f'V2_family_results.{f}.holm_reject')} | {O2(f'V2_family_results.{f}.max_abs_z_3dp')} | {O2(f'V2_family_results.{f}.min_maxT_adjusted_p_6dp')} | {O2(f'V2_family_results.{f}.maxT_reject_any')} |")
w()
w(f"- **משפחות שנדחו אחרי Holm:** {O2('V2_families_rejected_holm')}.")
w(f"- **משפחות עם סטטיסטי שנדחה ב־maxT:** {O2('V2_families_with_maxT_rejection')}. מספר הסטטיסטיים שנדחו: {O2('V2_statistics_rejected_maxT')}. ערך p המתוקן הקטן ביותר בכל הבדיקה: {O2('V2_global_min_maxT_adjusted_p_exact')}.")
w()
w("### ה.3 אימות: רצפים שהתשובה עליהם ידועה מראש")
w()
w("| רצף | מה נבנה בו | משפחות שנדחו (Holm) | משפחות עם דחייה ב־maxT | ערבובים | אפשר לדחות |")
w("|---|---|---|---|---|---|")
lab2 = {"V0_shuffled": "רשומות אמיתיות בסדר מעורבב: אין תלות",
        "V1_scatter_rule_every_step": "כלל דטרמיניסטי מפזר בכל צעד: `x_(t+1) = sort(σ(x_t))`, ‏`Abc_(t+1) = π(Abc_t)`",
        "V2_scatter_rule_every_5th_step": "אותו כלל, רק בצעד אחד מכל חמישה",
        "V3_scatter_rule_lag3_every_5th_step": "אותו כלל בפיגור `3`, בצעד אחד מכל חמישה",
        "V4_weekday_number1": "המספר `1` מוצב בכל מקום שלישי של יום השבוע הנפוץ",
        "V5_drift_sum_every_5th": "מגמה: הרשומות בכל מקום חמישי ממוינות לפי סכום x",
        "V6_nn_L1x_every_5th": "שכן קרוב לפי `d_L1x`, בצעד אחד מכל חמישה"}
for k in lab2:
    w(f"| `{k}` | {lab2[k]} | {T2(k + '.families_rejected_holm')} | {T2(k + '.families_with_maxT_rejection')} | {T2(k + '.permutations')} | {T2(k + '.min_p_below_first_holm_threshold')} |")
w()
w("### ה.4 ההכרעה על U2")
w()
rejf = J["order2.json"]["V2_families_rejected_holm"]; rejm = J["order2.json"]["V2_families_with_maxT_rejection"]
if rejf or rejm:
    w("- **סדר הזמן נושא מידע** במשפחות שנדחו בטבלה ה.2. אלה המקומות שבהם צריך לחפש את המצב ואת כלל המעבר.")
else:
    w("- **לא נמצא שסדר הזמן נושא מידע,** באף משפחה ובאף סטטיסטי. התוצאה כוללת פיגורים של עד עשרה צעדים, תלות שאינה מטרית (כל זוג מספרים, Abc, פערים וערכים), יום בשבוע, מרווח בימים, תקופות ומגמה.")
    w("- **המבחנים מסוגלים לגלות תלות כזו.** האימות בסעיף ה.3 מראה אילו מהתלויות שנבנו בכוונה זוהו. ביניהן כלל דטרמיניסטי מפזר, שמבחני המרחק של חלק ג לא היו רואים.")
    w("- **הגבול שנשאר, והוא נובע מגודל המרחב ולא מבחירה:** תלות שאינה משאירה עקבות באף אחד מ־" + O2('V1_statistics_total') + " הסטטיסטיים. למשל, כלל שתלוי בכל הצירוף בבת אחת באופן שאינו מתפרק לזוגות מספרים, או תלות בפיגור ארוך מעשרה צעדים. מול " + D('D1_s11_records') + " תצפיות אי אפשר לשלול כל כלל אפשרי.")
w()
w("## חלק ד: שחזור")
w()
w("- `run_i3.sh` מריץ הכול לפי הסדר: `i3_data.py`, ‏`i3_metrics.py`, ‏`i3_order.py`, ‏`i3_selftest.py`, ‏`i3_order2.py`, ‏`i3_selftest2.py`, ‏`i3_render.py`, ‏`i3_check.py`.")
w("- הפלטים הגולמיים נמצאים ב־`results/`, וכוללים את הפלט המלא של כל סקריפט.")
txt = "\n".join(L) + "\n"
open(OUTP, "w").write(txt)
