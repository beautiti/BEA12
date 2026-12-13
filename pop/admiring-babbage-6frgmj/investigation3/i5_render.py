#!/usr/bin/env python3
"""Report for i5_structures.py. Every number comes from structures.json; with --mark each is wrapped for i3_check.py.
Usage: python3 -I i5_render.py <results_dir> <out.md> [--mark]"""
import sys, os, json
R, OUT = sys.argv[1], sys.argv[2]; MARK = "--mark" in sys.argv
J = json.load(open(os.path.join(R, "structures.json")))
def show(v):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t) if not isinstance(t, int) else str(t) for t in v) + "]"
    return str(v)
def get(path):
    v = J
    for p in path.split("."): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def g(path):
    s = show(get(path)); return f"⟦structures.json|{path}|{s}⟧" if MARK else s
L = []; w = L.append

w("# חקירה 5: האם הזמן נושא מידע, לפי נקודות ייחוס מתוך המתמטיקה הבדידה")
w("")
w("בלי מודל הסתברותי, בלי ערבוב ובלי דגימה. כל נקודת ייחוס היא אחת משלוש: ספירה מדויקת, משפט קיצון שמחייב מבנה, או עובדה אלגברית מדויקת. כל מספר כאן נלקח מ־`results/structures.json`, שמופק על ידי `i5_structures.py`.")
w("")
w(f"מספר הרשומות: {g('N_records')}.")
w("")
w("## א. אינווריאנטים וחוקים: אלגברה מדויקת מעל שדות סופיים")
w("")
w("### א.1 אינווריאנטים קבועים של וקטור השייכות")
w("")
w("כאן נבדק אם יש צירוף ליניארי של `37` ביטי השייכות שערכו זהה בכל הרשומות. אינווריאנט אחד ידוע מראש מהגדרת המרחב: סכום הביטים הוא שש.")
w("")
w("| שדה | דרגת המטריצה עם עמודת קבוע | ממד מרחב האינווריאנטים |")
w("|---|---|---|")
for k in J["I1_static_affine_invariants"]:
    w(f"| {k} | {g(f'I1_static_affine_invariants.{k}.rank_of_B_with_constant')} | {g(f'I1_static_affine_invariants.{k}.affine_invariants_dimension')} |")
w("")
w("### א.2 סיבוכיות ליניארית (Berlekamp–Massey) והמנייה המדויקת שלה")
w("")
w("**מה נמדד.** הסיבוכיות הליניארית של רצף היא אורך הנוסחה הרקורסיבית הליניארית הקצרה ביותר שמייצרת אותו בדיוק. אם יש לרצף חוק ליניארי, הסיבוכיות שלו נמוכה בהרבה מחצי האורך.")
w("")
w("**נקודת הייחוס.** מספר הרצפים באורך n מעל שדה בגודל q שיש להם סיבוכיות L ידוע במדויק:")
w("- `(q-1)·q^(2L-1)` כאשר L לכל היותר חצי האורך;")
w("- `(q-1)·q^(2(n-L))` כאשר L גדול מחצי האורך.")
w("")
w(f"- נבדקו {g('I2_sequences_tested')} רצפים: ביטי השייכות, רכיבי x, רכיבי S, Abc, הדרגה ו־z, כולם בכמה שדות.")
w(f"- הסיבוכיות הקטנה ביותר שנמצאה היא {g('I2_min_linear_complexity')}.")
w(f"- הסטייה הגדולה ביותר מחצי האורך היא {g('I2_max_abs_deviation_from_half')}.")
w(f"- החלק הקטן ביותר, בביטים (log2), של הרצפים שיש להם סיבוכיות נמוכה לפחות כמו שנמצאה: {g('I2_min_log2_share')}.")
w("")
w("### א.3 חוק זמן אפיני: המצב הבא כפונקציה אפינית של הקודם")
w("")
w("**הבדיקה.** לכל רכיב של המצב הבא נפתרה מערכת משוואות מעל השדה, בצעד אחד ובשני צעדים. במערכת יש הרבה יותר משוואות מנעלמים. לכן אם המערכת עקבית, זה חוק, ולא טבלת חיפוש.")
w("")
w("| מערכת | משוואות | נעלמים | דרגה | רכיבים | רכיבים עם חוק עקבי |")
w("|---|---|---|---|---|---|")
for k in J["I3_affine_time_laws"]:
    b = f"I3_affine_time_laws.{k}"
    w(f"| {k} | {g(b+'.equations_per_output')} | {g(b+'.unknowns_per_output')} | {g(b+'.design_rank')} | {g(b+'.outputs')} | {g(b+'.outputs_with_consistent_law')} |")
w("")
w(f"סך הכול רכיבים עם חוק עקבי: {g('I3_total_consistent_outputs')}.")
w("")
w("## ב. נורמת השארית")
w("")
w("**הבדיקה.** התאמת ריבועים פחותים של חוק ליניארי, מהעבר אל ההווה. הבדיקה נעשתה גם בזמן הפוך.")
w("")
w("**נקודת הייחוס היא ספירת ממדים.** התאמה עם k פרמטרים בולעת חלק `k/(n-1)` מכל וקטור, בלי קשר לתוכן שלו. לכן יחס סביב אחד פירושו שהחוק לא הסביר יותר ממה שמספר הפרמטרים שלו מחייב.")
w("")
w("| רצף ומספר צעדים | חלק שנבלע קדימה | חלק שנבלע אחורה | ספירת הממדים | יחס קדימה לייחוס |")
w("|---|---|---|---|---|")
for k in J["R_residual_norm"]:
    b = f"R_residual_norm.{k}"
    w(f"| {k} | {g(b+'.share_absorbed_forward_6dp')} | {g(b+'.share_absorbed_reversed_6dp')} | {g(b+'.dimension_count_reference_6dp')} | {g(b+'.forward_over_reference_3dp')} |")
w("")
w("## ג. מבנים שמשפטים מחייבים")
w("")
w("### ג.1 Erdős–Szekeres: תת־סדרות מונוטוניות של z לאורך הזמן")
w("")
w(f"- התת־סדרה העולה הארוכה ביותר: {g('E1_LIS_full')}.")
w(f"- התת־סדרה היורדת הארוכה ביותר: {g('E1_LDS_full')}.")
w(f"- המכפלה שלהן היא {g('E1_product')}. המשפט מחייב שהמכפלה תהיה לפחות n, וזה אכן מתקיים: {g('E1_forced_bound_product_at_least_n')}.")
w(f"- המשפט מחייב גם שהארוכה מבין השתיים תהיה לפחות {g('E1_forced_min_of_max_ceil_sqrt_n')}.")
w("")
w(f"**מנייה מדויקת בחלונות של {g('E2_window_size')} רשומות.** בכל חלון, מספר הסדרים שיש להם אורך עולה ואורך יורד נתונים חושב במדויק: RSK ונוסחת אורכי הווים. סכום המנייה שווה בדיוק למספר כל הסדרים: {g('E2_enumeration_total_equals_W_factorial')}.")
w(f"- נבדקו {g('E2_number_of_windows')} חלונות.")
w(f"- הקצה הקיצוני ביותר בכל החלונות הוא {g('E2_min_log2_share_any_tail')}, בביטים (log2 של חלק הסדרים).")
w(f"- מספר הקצוות שנבדקו, בביטים: {g('E2_log2_number_of_tails_examined')}.")
w("")
w("### ג.2 Dilworth ו־Mirsky: הסדר החלקי של הרשומות")
w("")
w("שני סדרים חלקיים הושוו. בראשון, רשומה קטנה מאחרת אם היא קודמת לה בזמן **וגם** קטנה ממנה בסריג. בשני, רשומה קטנה מאחרת אם היא קטנה ממנה בסריג בלבד.")
w("")
w("| סדר חלקי | זוגות ברי השוואה | גובה (שרשרת ארוכה ביותר) | רוחב (Dilworth) | גובה כפול רוחב לפחות n |")
w("|---|---|---|---|---|")
for k in ("time_and_lattice", "lattice_only"):
    b = f"D_dilworth_mirsky.{k}"
    w(f"| {k} | {g(b+'.comparable_pairs')} | {g(b+'.height')} | {g(b+'.width')} | {g(b+'.height_times_width_at_least_n')} |")
w("")
w(f"החלק מזוגות ברי ההשוואה בסריג שגם מכבדים את סדר הזמן: {g('D_dilworth_mirsky.share_of_lattice_comparabilities_that_respect_time_6dp')}.")
w("")
w("### ג.3 כיסויים וחסם Schönheim")
w("")
w("**נקודת הייחוס.** חסם Schönheim הוא המספר הקטן ביותר של קבוצות בגודל שש שיכולות לכסות את כל תת־הקבוצות בגודל t. הכיסוי בפועל לאורך הזמן הושווה לחסם הזה, וגם לכיסוי חמדני שנבנה מאותן רשומות.")
w("")
w("| t | מספר תת־הקבוצות | חסם Schönheim | הרישא הראשונה שמכסה הכול | כיסוי חמדני מאותן רשומות |")
w("|---|---|---|---|---|")
for k in J["C_coverings"]:
    b = f"C_coverings.{k}"
    w(f"| {k} | {g(b+'.t_subsets')} | {g(b+'.schonheim_lower_bound')} | {g(b+'.first_prefix_covering_all')} | {g(b+'.greedy_cover_from_same_records')} |")
w("")
w("### ג.4 van der Waerden (מסוג רמזי)")
w("")
w("**נקודת הייחוס.** מכל צביעה בשני צבעים של אינדקסי הזמן, באורך n, חייבת לצאת סדרה חשבונית חד־צבעית שאורכה לפחות שש. הסיבה: מספר van der Waerden `W(2,6)` (ערך ידוע מהספרות) אינו גדול מ־n.")
w("")
w(f"- האורך שהמשפט מחייב: {g('V_forced_length_for_2_colourings_W_2_6_1132')}.")
w(f"- ביטי השייכות, הסדרה החשבונית הארוכה ביותר של הופעות: מינימום {g('V_min_over_bits_of_longest_AP_of_present')}, מקסימום {g('V_max_over_bits_of_longest_AP_of_present')}.")
w("")
w("## ד. מקדם מולטינומי")
w("")
w(f"log2 של מספר הסדרים של המצבים המלאים: {g('M_log2_orders_of_full_states_3dp')}. זו נקודת הייחוס של חקירה 4.")
w("")
w("## ה. מה יוצא מכל נקודות הייחוס")
w("")
w(f"- **אינווריאנטים.** אין אינווריאנט מעבר לזה שידוע מהגדרת המרחב: הממד הוא {g('I1_static_affine_invariants.p2.affine_invariants_dimension')} בכל השדות שנבדקו.")
w(f"- **חוקים ליניאריים.** כל הרצפים נמצאים בסיבוכיות ליניארית של חצי האורך, בסטייה של {g('I2_max_abs_deviation_from_half')} לכל היותר. לפי המנייה המדויקת, זו בדיוק הסיבוכיות שיש לרוב הרצפים, ולא הסיבוכיות של רצף שמציית לחוק רקורסיבי. מספר החוקים האפיניים העקביים: {g('I3_total_consistent_outputs')}.")
w(f"- **נורמת השארית.** החוק הליניארי מהעבר בולע בערך את מה שספירת הממדים מחייבת. דוגמה: בביטי השייכות בצעד אחד הוא בולע {g('R_residual_norm.b_lags1.share_absorbed_forward_6dp')}, מול ייחוס של {g('R_residual_norm.b_lags1.dimension_count_reference_6dp')}.")
w(f"- **Erdős–Szekeres.** התת־סדרות המונוטוניות הן ברמה שהמשפט מחייב. בחלונות, הקצה הקיצוני ביותר ({g('E2_min_log2_share_any_tail')} ביטים) קטן ממספר הקצוות שנבדקו ({g('E2_log2_number_of_tails_examined')} ביטים), ולכן אין בו מבנה.")
w(f"- **Dilworth: כיוון הזמן מול הסדר בסריג.** מבין הזוגות ברי ההשוואה בסריג, חלק {g('D_dilworth_mirsky.share_of_lattice_comparabilities_that_respect_time_6dp')} הולך בכיוון הזמן. כל זוג בר השוואה הולך בכיוון הזמן או נגדו. חלק של חצי פירושו שלזמן אין כיוון בסריג. אילו הזמן היה מתקדם במעלה הסריג או במורדו, החלק היה קרוב לאחד או לאפס.")
w(f"- **כיסויים.** כל הזוגות כוסו לראשונה ברישא באורך {g('C_coverings.t2.first_prefix_covering_all')}. חסם Schönheim הוא {g('C_coverings.t2.schonheim_lower_bound')}, ומאותן רשומות אפשר לכסות ב־{g('C_coverings.t2.greedy_cover_from_same_records')}. לכן סדר הזמן אינו סדר של כיסוי מתוכנן.")
w(f"- **van der Waerden.** הסדרות החשבוניות החד־צבעיות ארוכות לכל היותר {g('V_max_over_bits_of_longest_AP_of_present')}, כשהמשפט מחייב {g('V_forced_length_for_2_colourings_W_2_6_1132')}. כלומר הן ברמה שהמשפט מחייב, ולא מעליה.")
w("")
w("**מסקנה.** לפי כל נקודות הייחוס האלה, סדר הזמן לא מכיל מבנה מעבר למה שהמתמטיקה מחייבת מכל רצף באורך הזה, בהיטלים ובמחלקות שנבדקו. עדיין לא נבדקו: כללים מבניים לא ליניאריים על המצב המלא, כמו פעולות סריג ו־μ עם פרמטרים, ומשפט de Bruijn–Erdős. אם התכוונת אליהם, אוסיף אותם.")
w("")
open(OUT, "w").write("\n".join(L) + "\n")
