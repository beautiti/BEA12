#!/usr/bin/env python3
"""Report for investigation 6 (work protocol v2). Every number comes from a JSON file in results/.
With --mark every number is wrapped as ⟦file§path§shown⟧ for t_check.py.
Usage: python3 -I t_render.py <results_dir> <out.md> [--mark]"""
import sys, os, json
R, OUT = sys.argv[1], sys.argv[2]; MARK = "--mark" in sys.argv
cache = {}
def Jf(f):
    if f not in cache:
        p = os.path.join(R, f); cache[f] = json.load(open(p)) if os.path.exists(p) else None
    return cache[f]
def show(v):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}"
    if v is None: return "אין"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t) if not isinstance(t, int) else str(t) for t in v) + "]"
    return str(v)
def get(f, path):
    v = Jf(f)
    for p in path.split("§"): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def g(f, path):
    s = show(get(f, path)); return f"⟦{f}§{path}§{s}⟧" if MARK else s
def lab(s): return f"`{s}`"
L = []; w = L.append
AG = "aggregate.json"; A = Jf(AG)
HE_DEC = {"information": "**מידע**", "no information": "אין מידע", "undecided": "לא הוכרע", "excluded": "נשלל"}

w("# חקירה 6: האם הזמן נושא מידע, ואיזה סוג מידע (לפי פרוטוקול העבודה, גרסה ב)")
w("")
w("כל מספר בדוח נלקח מקובצי ה־JSON בתיקייה `results/`, שהופקו על ידי הסקריפטים `t_*.py`. בודק אוטומטי (`t_check.py`) מאמת כל מספר מול הפלט. אין בחקירה מודל הסתברותי, ואין ערבוב או דגימה.")
w("")
w("## פתיחה: מה הורץ, וכלל ההכרעה")
w("")
for DS in ("S11", "FULL"):
    if f"{DS}_R_total" not in A: continue
    w(f"- **{DS}:** מספר הכללים שנוסו בסך הכול {g(AG, f'{DS}_R_total')}. מחיר הבחירה (log2 של המספר הזה) הוא {g(AG, f'{DS}_selection_cost_bits_3dp')} ביטים.")
w("- **כלל ההכרעה (נקבע בפרוטוקול מראש):** יש מידע רק אם הכלל מקצר את התיאור ביותר ממחיר הבחירה. לחוקים אלגבריים, ההכרעה היא אם קיימת מערכת משוואות עקבית. למנייה מדויקת, ההכרעה היא אם החלק הקיצוני קטן ממספר הקצוות שנבדקו.")
w("- **רווח גולמי** = אורך התיאור בלי זמן, פחות אורך התיאור עם הכלל, בביטים, לפני מחיר הבחירה.")
w("")

# ---------------- stages 0-1
for DS in ("S11", "FULL"):
    f = f"{DS}_stage01.json"; s = Jf(f)
    if not s: continue
    w(f"## שלב 0 ושלב 1 ({DS}): הכנת הזמן ועמודת הזמן לבדה")
    w("")
    w(f"- **רשומות:** {g(f, 'S0_records')}, מ־{g(f, 'S0_first_last_date§0')} עד {g(f, 'S0_first_last_date§1')}. טווח של {g(f, 'S0_span_days')} ימים.")
    w(f"- **המרה למספר יום והחזרה לתאריך:** {g(f, 'S0_round_trip_errors')} שגיאות. ימים עם יותר מרשומה אחת: {g(f, 'S0_days_with_two_or_more_records')}.")
    w("- **ימים בשבוע:** " + ", ".join(f"{k} {g(f, 'S1_4_weekday_counts§' + k)}" for k in s["S1_4_weekday_counts"]) + ".")
    w(f"- **מילת הפערים:** אף תת־מילה לא חוזרת החל מאורך {g(f, 'S1_1_first_k_all_factors_distinct')}. המחזור הקטן ביותר של המילה כולה הוא {g(f, 'S1_2_smallest_period_whole_gap_word')}. המילה מאוזנת: {g(f, 'S1_3_balanced')} (חוסר האיזון המרבי הוא {g(f, 'S1_3_max_imbalance_k_le_50')}).")
    w(f"- **אורך קבוצת ההפרשים T−T:** {g(f, 'S1_5_distinct_differences')} הפרשים שונים.")
    w(f"- **משטרים של התבנית השבועית:** {g(f, 'S1_6_segments')} מקטעים. אורך התיאור עם חלוקה הוא {g(f, 'S1_6_bits_segmented_3dp')} ביטים, ובלי חלוקה {g(f, 'S1_6_bits_one_segment_3dp')}.")
    w("")
    w("| מקטע | משבוע | עד שבוע | שבועות | משבצות קבועות |")
    w("|---|---|---|---|---|")
    for i, sg in enumerate(s["S1_6_weekly_pattern_segments"]):
        b = f"S1_6_weekly_pattern_segments§{i}"
        w(f"| {lab(chr(0x5D0 + i))} | {g(f, b + '§first_week_sunday')} | {g(f, b + '§last_week_sunday')} | {g(f, b + '§weeks')} | {g(f, b + '§canonical_slots')} |")
    w("")
    if "S1_6_space_regimes" in s:
        w("**משטרי המרחב בכל הקובץ** (חלוקה לפי אורך תיאור: בכל מקטע הרשומה מקודדת כקבוצה של שישה מתוך N, ו־Abc מתוך הטווח שלו):")
        w("")
        w("| מתאריך | עד תאריך | רשומות | המספר הגדול ביותר | Abc מרבי |")
        w("|---|---|---|---|---|")
        for i, sg in enumerate(s["S1_6_space_regimes"]):
            b = f"S1_6_space_regimes§{i}"
            w(f"| {g(f, b + '§first_date')} | {g(f, b + '§last_date')} | {g(f, b + '§records')} | {g(f, b + '§N_max')} | {g(f, b + '§Abc_max')} |")
        w("")
    w(f"- **רשומות במשבצת לא קבועה:** {g(f, 'S1_7_records_off_canonical_slot')}.")
    w("")

# ---------------- stage 2
for DS in ("S11", "FULL"):
    f = f"{DS}_stage2.json"; s = Jf(f)
    if not s: continue
    w(f"## שלב 2 ({DS}): הערכים כפונקציה של הזמן")
    w("")
    w(f"מספר הכללים שנוסו בשלב הזה: {g(f, 'S2_rules_tried_total')}. לכל מחלקה מוצג הרווח הגולמי הגבוה ביותר מבין כל ההיטלים, וההיטל שבו הוא התקבל.")
    w("")
    w("| מחלקה | היטל | הכלל הטוב ביותר | רווח גולמי | הכרעה |")
    w("|---|---|---|---|---|")
    classes = sorted({c for p in s["S2_projections"].values() for c in p["classes"]})
    rows = A[f"{DS}_decisions"]
    for c in classes:
        best = max(((pn, pr["classes"][c]) for pn, pr in s["S2_projections"].items() if c in pr["classes"]), key=lambda t: t[1]["raw_gain"])
        pn = best[0]; b = f"S2_projections§{pn}§classes§{c}"
        idx = next(i for i, r in enumerate(rows) if r["stage"] == "2" and r["test"] == c and r["where"].startswith(pn + ":"))
        w(f"| {lab(c)} | {lab(pn)} | {g(f, b + '§rule')} | {g(f, b + '§raw_gain_3dp')} | {HE_DEC[rows[idx]['decision']]} |")
    w("")
    if any(c.startswith("2.7") for c in classes):
        w("**הערה על מחלקה 2.7 (אוטומטית).** לזיהוי מדויק של האוטומט המינימלי אין אלגוריתם יעיל. לכן חושב רק חסם תחתון על מספר המצבים, ומתוכו חסם עליון על הרווח. בשעון האירועים החסם שולל את המחלקה. בשעון הימים הרשומות דלילות מדי, והחסם לא מכריע.")
        w("")

# ---------------- stage 3
for DS in ("S11", "FULL"):
    f = f"{DS}_stage3.json"; s = Jf(f)
    if not s: continue
    w(f"## שלב 3 ({DS}): דינמיקה בזמן")
    w("")
    if "S3_1_by_difference" in s:
        w(f"### 3.1 כל הפרשי הימים ({g(f, 'S3_1_pairs_total')} זוגות)")
        w("")
        w("| מידה | הפרשים שנבדקו | ההפרש הטוב ביותר | זוגות בו | רווח גולמי | הפרשים עם רווח חיובי |")
        w("|---|---|---|---|---|---|")
        for m in s["S3_1_by_difference"]:
            b = f"S3_1_by_difference§{m}"
            w(f"| {lab(m)} | {g(f, b + '§differences_tested')} | {g(f, b + '§best_h')} | {g(f, b + '§best_h_pairs')} | {g(f, b + '§best_raw_gain_3dp')} | {g(f, b + '§differences_with_positive_raw_gain')} |")
        w("")
        if "content_reference_space_minus_pooled_bits_3dp" in s["S3_1_by_difference"]["johnson_intersection"]:
            w(f"נקודת הייחוס של התוכן (לא של הזמן) היא ההפרש בין ספירת המרחב לבין כל זוגות הנתונים: {g(f, 'S3_1_by_difference§johnson_intersection§content_reference_space_minus_pooled_bits_3dp')} ביטים.")
            w("")
    if "S3_2_by_projection" in s:
        top = max(s["S3_2_by_projection"].items(), key=lambda kv: kv[1]["best_raw_gain"])[0]
        b = f"S3_2_by_projection§{top}"
        w(f"### 3.2 עקביות דטרמיניסטית לפי הפרש ימים")
        w("")
        w(f"הרווח הגבוה ביותר הוא {g(f, b + '§best_raw_gain_3dp')}, בהיטל {lab(top)} בהפרש {g(f, b + '§best_h')}. היטלים שבהם אין אף סתירה: {g(f, 'S3_2_projections_with_zero_contradictions')}.")
        w("")
    if s.get("S3_3_autonomous_laws"):
        w("### 3.3 חוקי מעבר אוטונומיים לפי הפרש ימים")
        w("")
        w("| משפחה | הפרשים שנבדקו | נעלמים לרכיב | הפרשים עם חוק עקבי |")
        w("|---|---|---|---|")
        for k, v in s["S3_3_autonomous_laws"].items():
            if "differences_tested" in v:
                b = f"S3_3_autonomous_laws§{k}"
                w(f"| {lab(k)} | {g(f, b + '§differences_tested')} | {g(f, b + '§unknowns_per_output')} | {g(f, b + '§differences_with_a_consistent_output')} |")
        w("")
        b = "S3_3_autonomous_laws§AGL_1_37_actions"
        w(f"- **פעולות AGL(1,37)**, {g(f, b + '§group_elements')} איברים על {g(f, b + '§differences')} הפרשים: הרווח הגולמי הטוב ביותר הוא {g(f, b + '§best_raw_gain_3dp')} (a={g(f, b + '§best_a')}, b={g(f, b + '§best_b')}, הפרש {g(f, b + '§best_h')}). זוגות שבהם התמונה מדויקת: {g(f, b + '§pairs_with_exact_image')}.")
        w(f"- **3.4 הרכבה:** {g(f, 'S3_4_composition')}.")
        w("")
    if "S3_5_6_skew_and_hidden_state" in s:
        top = max(s["S3_5_6_skew_and_hidden_state"].items(), key=lambda kv: kv[1]["best_raw_gain"])[0]
        b = f"S3_5_6_skew_and_hidden_state§{top}"
        w("### 3.5–3.6 מכפלה מעוותת ומצב נסתר")
        w("")
        w(f"הרווח הגבוה ביותר מכל ההקשרים (העבר, העבר יחד עם השעון, ואותה משבצת בשבועות קודמים) הוא {g(f, b + '§best_raw_gain_3dp')}, בהיטל {lab(top)} עם ההקשר {g(f, b + '§best_context')}.")
        w("")
    if "S3_5_affine_laws_per_step_type" in s:
        w("| סוג צעד | צעדים | רכיבי b עם חוק עקבי מעל GF(2) | רכיבי x עם חוק עקבי מעל GF(37) |")
        w("|---|---|---|---|")
        for k in s["S3_5_affine_laws_per_step_type"]:
            b = f"S3_5_affine_laws_per_step_type§{k}"
            w(f"| {lab(k)} | {g(f, b + '§steps')} | {g(f, b + '§b_GF2_consistent_outputs')} | {g(f, b + '§x_GF37_consistent_outputs')} |")
        w("")
    if "S3_7_plot" in s:
        w(f"**3.7 מפת חזרות** בקואורדינטות ימים: `results/{s['S3_7_plot']['file']}`. זה כלי אבחון בלבד, ולא מכריעים לפיו.")
        w("")

# ---------------- stages 4-5
for DS in ("S11", "FULL"):
    f = f"{DS}_stage45.json"; s = Jf(f)
    if not s: continue
    w(f"## שלבים 4–5 ({DS}): סימני דטרמיניזם ופעולות על המצב המלא")
    w("")
    if s.get("S4_1_ordinal_patterns"):
        w("| סדרה | אורך דפוס | חלונות | דפוסים אפשריים | חסרים | חסרים שמחויבים | רווח גולמי |")
        w("|---|---|---|---|---|---|---|")
        for sn, ks in s["S4_1_ordinal_patterns"].items():
            for k in ks:
                b = f"S4_1_ordinal_patterns§{sn}§{k}"
                w(f"| {lab(sn)} | {lab(k)} | {g(f, b + '§windows')} | {g(f, b + '§patterns')} | {g(f, b + '§missing')} | {g(f, b + '§forced_missing')} | {g(f, b + '§raw_gain_3dp')} |")
        w("")
    if s.get("S4_2_forbidden_words"):
        best = max(((pn, k, v) for pn, ks in s["S4_2_forbidden_words"].items() for k, v in ks.items()), key=lambda t: t[2]["raw_gain"])
        b = f"S4_2_forbidden_words§{best[0]}§{best[1]}"
        w(f"**4.2 מילים אסורות:** הרווח הגבוה ביותר הוא {g(f, b + '§raw_gain_3dp')}, בהיטל {lab(best[0])} באורך {lab(best[1])}.")
        w("")
    if s.get("S5_1_group_actions"):
        w("| סוג צעד | צעדים | a | b | תמונות מדויקות | רווח גולמי |")
        w("|---|---|---|---|---|---|")
        for k in s["S5_1_group_actions"]:
            b = f"S5_1_group_actions§{k}"
            w(f"| {lab(k)} | {g(f, b + '§steps')} | {g(f, b + '§a')} | {g(f, b + '§b')} | {g(f, b + '§exact_images')} | {g(f, b + '§raw_gain_3dp')} |")
        w("")
    if s.get("S5_2_cellular_automata"):
        best = max(s["S5_2_cellular_automata"].items(), key=lambda kv: kv[1]["raw_gain"])[0]
        w(f"**5.2 אוטומט תאי:** הרווח הגבוה ביותר מבין כל הגרסאות הוא {g(f, 'S5_2_cellular_automata§' + best + '§raw_gain_3dp')}, בגרסה {lab(best)}.")
        w("")

# ---------------- stages 6-7
for DS in ("S11", "FULL"):
    f = f"{DS}_stage67.json"; s = Jf(f)
    if not s: continue
    w(f"## שלבים 6–7 ({DS}): שיטות סריג ומבנה קומבינטורי")
    w("")
    if "S6_1_exact_implications" in s:
        w(f"- **6.1 ניתוח מושגים פורמלי:** {g(f, 'S6_1_time_attributes')} תכונות זמן ו־{g(f, 'S6_1_record_attributes')} תכונות רשומה. נמצאו {g(f, 'S6_1_exact_implications')} השלכות מדויקות. הרווח הגולמי הגבוה ביותר של השלכה הוא {g(f, 'S6_1_max_raw_gain_3dp')}.")
        if s["S6_1_top_implications"]:
            w(f"  ההשלכה המובילה: {g(f, 'S6_1_top_implications§0§premise')} ← {g(f, 'S6_1_top_implications§0§conclusion')}, על {g(f, 'S6_1_top_implications§0§support')} רשומות.")
    if s.get("S6_2_windows"):
        w(f"- **6.2 כיוון הזמן מול הסדר בסריג:** מנייה מדויקת על {g(f, 'S6_2_windows')} חלונות בגודל {g(f, 'S6_2_window_size')}. הקצה הקיצוני ביותר הוא {g(f, 'S6_2_min_log2_share_any_tail')} ביטים, ומספר הקצוות שנבדקו (log2) הוא {g(f, 'S6_2_log2_number_of_tails')}.")
    if "S7_1_same_week" in s:
        w(f"- **7.1 בתוך שבוע:** {g(f, 'S7_1_same_week§all_same_week_pairs§pairs')} זוגות באותו שבוע. רווח גולמי מול כל הזוגות: {g(f, 'S7_1_same_week§all_same_week_pairs§raw_gain_3dp')}.")
        w(f"- **7.2 תכנון פתיר ואריזה:** {g(f, 'S7_2_weeks_pairwise_disjoint')} מתוך {g(f, 'S7_2_weeks_with_two_or_more_records')} שבועות הם זרים בזוגות. החלק של זוגות זרים בכל הנתונים הוא {g(f, 'S7_2_share_of_all_pairs_disjoint_6dp')}. הזוג הראשון שחוזר מופיע ברישא באורך {g(f, 'S7_2_first_prefix_with_repeated_pair')}, כשחסם Johnson לאריזה הוא {g(f, 'S7_2_johnson_bound_pair_packing')}.")
    if "S7_3_shadows_coverings" in s:
        w("")
        w("| t | חסם Schönheim | הרישא הראשונה שמכסה הכול | צל אחרי מאה רשומות | מינימום Kruskal–Katona | מקסימום |")
        w("|---|---|---|---|---|---|")
        for t in s["S7_3_shadows_coverings"]:
            b = f"S7_3_shadows_coverings§{t}"
            w(f"| {lab(t)} | {g(f, b + '§schonheim_lower_bound')} | {g(f, b + '§first_prefix_covering_all')} | {g(f, b + '§prefix_curve§m100§shadow')} | {g(f, b + '§prefix_curve§m100§kruskal_katona_minimum')} | {g(f, b + '§prefix_curve§m100§maximum')} |")
    w("")

# ---------------- decisions
w("## הכרעות")
w("")
for DS in ("S11", "FULL"):
    if f"{DS}_decisions" not in A: continue
    rows = A[f"{DS}_decisions"]
    ni = len(A[f"{DS}_tests_with_information"]); nu = len(A[f"{DS}_tests_undecided"])
    w(f"### {DS}")
    w("")
    w(f"- בדיקות שהוכרעו כ\"מידע\": {g(AG, f'{DS}_tests_with_information')}." if ni == 0 else f"- בדיקות שהוכרעו כ\"מידע\":")
    for i in range(ni):
        b = f"{DS}_tests_with_information§{i}"
        w(f"  - שלב {g(AG, b + '§stage')}, {g(AG, b + '§test')}, {g(AG, b + '§where')}: רווח גולמי {g(AG, b + '§raw_gain_3dp')}.")
    if nu:
        w(f"- בדיקות שלא הוכרעו (יש להן רק חסם עליון על הרווח): {g(AG, f'{DS}_undecided_count')}, כולן מהמחלקה {g(AG, f'{DS}_undecided_test_names')}. החסם העליון הגבוה ביותר הוא {g(AG, f'{DS}_undecided_max_upper_bound_3dp')}. החסם הזה לא מוכיח שיש מידע. הוא רק לא מצליח לשלול אוטומט.")
    w("")
    w("הרווחים הגולמיים הגבוהים ביותר מבין הבדיקות המוכרעות:")
    w("")
    w("| שלב | בדיקה | איפה | רווח גולמי | הכרעה |")
    w("|---|---|---|---|---|")
    for i, r in enumerate(A[f"{DS}_largest_raw_gains"][:10]):
        b = f"{DS}_largest_raw_gains§{i}"
        w(f"| {g(AG, b + '§stage')} | {g(AG, b + '§test')} | {g(AG, b + '§where')} | {g(AG, b + '§raw_gain_3dp')} | {HE_DEC[r['decision']]} |")
    w("")
    if A.get(f"{DS}_exact_tests"):
        w("בדיקות מדויקות (אלגברה ומנייה):")
        w("")
        for k, v in A[f"{DS}_exact_tests"].items():
            if isinstance(v, dict): w(f"- {lab(k)}: " + ", ".join(f"{kk} {g(AG, f'{DS}_exact_tests§{k}§{kk}')}" for kk in v))
            else: w(f"- {lab(k)}: {g(AG, f'{DS}_exact_tests§{k}')}")
        w("")

# ---------------- validation
if "V_summary" in A:
    w("## שלב 8: אימות")
    w("")
    w("לכל משפחת בדיקות נשתל בנתוני S11 כלל ידוע, על אותם ימים, בחלק מוגדר של הימים. הסקריפט של השלב רץ ללא שינוי על הנתונים השתולים. **זיהוי** פירושו: רווח מעל מחיר הבחירה, **וגם** הכלל שנמצא הוא הכלל שנשתל.")
    w("")
    w("| כלל שנשתל | האחוזים שבהם זוהה | האחוז הקטן ביותר שזוהה |")
    w("|---|---|---|")
    for k in A["V_summary"]:
        w(f"| {lab(k)} | {g(AG, f'V_summary§{k}§detected_at_percent')} | {g(AG, f'V_summary§{k}§smallest_percent_detected')} |")
    w("")
    w(f"כללים שלא זוהו באף אחוז: {g(AG, 'V_jobs_never_detected')}.")
    w("")

w("## שלב 9: אישוש")
w("")
w(f"כללים שעברו את סף ההכרעה ודורשים אישוש: {g(AG, 'C9_rules_to_confirm')}. {g(AG, 'C9_note')}.")
w("")
w("## מסקנות שנגזרות מהפלטים")
w("")
anyinfo = any(A.get(f"{DS}_tests_with_information") for DS in ("S11", "FULL"))
w("1. **עמודת הזמן עצמה מובנית.** זה מידע בתוך T, לא על הערכים. בשבוע יש משבצות קבועות, ויש משטרים: נוספה משבצת, ובכל הקובץ המרחב עצמו מתחלף. (שלב 1)")
if not anyinfo:
    w("2. **בכל המחלקות ובכל השעונים שנבדקו, הזמן לא נושא מידע על הערכים.** אף כלל לא קיצר את התיאור מעבר למחיר הבחירה. אף חוק אלגברי לא נמצא עקבי. אף מנייה מדויקת לא הייתה קיצונית מעבר למספר הקצוות. (שלבים 2–7)")
else:
    w("2. **נמצאו בדיקות שבהן הזמן נושא מידע.** הן מפורטות בסעיף ההכרעות, והן עברו לשלב האישוש. (שלבים 2–7)")
w("3. **המסקנה תקפה רק למחלקות שבהן האימות זיהה את הכלל השתול.** בכל מחלקה, תוקף ה\"אין מידע\" מוגבל לאחוז הימים הקטן ביותר שזוהה בטבלת האימות. כלל חלש מזה יכול להתקיים ולא להתגלות.")
w("4. **בכל הקובץ, לשינויי המרחב לאורך הזמן יש מידע טריוויאלי:** המרחב עצמו משתנה. זה מידע על התקופה, ולא חוק שמחשב רשומה.")
w("")
w("## לא נבדק")
w("")
w("- **זיהוי מדויק של אוטומט מינימלי:** בעיה קשה מבחינה חישובית (NP). חושב רק חסם, ובשעון הימים החסם לא הכריע.")
w("- **מכונת Mealy עם ארבעה מצבים או יותר,** וגם עם שלושה מצבים כשהקלט הוא הפער. על כל הקובץ נבדקו רק שני מצבים.")
w("- **פעולות סריג עם פרמטר כללי** (meet או join עם רשומה קבועה כלשהי). נבדקו פעולות החבורה, μ וחוקים אפיניים.")
w("- **שלב 5 על כל הקובץ:** הוא מוגדר על מרחב של שלושים ושבעה מספרים, ולכן רץ על S11 בלבד.")
w("- **ניתוח מושגים פורמלי:** נבדקו הנחות של תכונה אחת או שתיים, ולא בסיס Duquenne–Guigues המלא.")
w("- לפי Kolmogorov ו־Chaitin, אין רשימה שלמה של בדיקות.")
w("")
import re
txt = "\n".join(L) + "\n"
parts = re.split(r"(⟦[^⟧]*⟧|`[^`]*`)", txt)
for i in range(0, len(parts), 2):
    parts[i] = re.sub(r"(?<![\d.])(\d\.\d{1,2}(?:–\d\.\d{1,2})?)(?=[ :*)])", r"`\1`", parts[i])        # protocol section labels
    parts[i] = re.sub(r"(GF\(\d+\)|AGL\(\d+,\d+\)|W\(\d+,\d+\))", r"`\1`", parts[i])
open(OUT, "w").write("".join(parts))
