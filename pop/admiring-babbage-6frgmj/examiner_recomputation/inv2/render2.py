#!/usr/bin/env python3
"""Render REPORT_investigation2.md from inv2 result files only.
Usage: python3 -I render2.py <results_dir> <out.md> [--mark]"""
import sys, os, json
R = sys.argv[1]; OUTP = sys.argv[2]; MARK = "--mark" in sys.argv
S = {}
for f in ["m0.json", "selftest.json", "modules.json"]:
    for k, v in json.load(open(os.path.join(R, f))).items():
        assert k not in S, k; S[k] = v
json.dump({k: {"value": v} for k, v in S.items()}, open(os.path.join(R, "sources2.json"), "w"), ensure_ascii=False, indent=1, default=str)
def get(key, path=None):
    v = S[key]
    if path is not None:
        for p in str(path).split("."):
            v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def show(v, sep=True):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}" if sep else str(v)
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t, False) for t in v) + "]"
    if isinstance(v, dict): return "{" + ", ".join(f"{k}: {show(t, False)}" for k, t in v.items()) + "}"
    return str(v)
def V(key, path=None, sep=True):
    s = show(get(key, path), sep)
    return f"⟦{key}|{'' if path is None else path}|{'1' if sep else '0'}|{s}⟧" if MARK else s
def KL(key, sub, shown=None):
    """a label that is a dictionary key inside a result (e.g. a prime power q); checker verifies it exists"""
    shown = sub if shown is None else shown
    assert sub in get(key), (key, sub)
    return f"⟦{key}|@{sub}|0|{shown}⟧" if MARK else shown
L = []
def w(s=""): L.append(s)

w("# חקירה 2: זיהוי פונקציית המעבר f וחישוב הצעד הבא")
w()
w("## מבוא: מטרה, מסגרת וכללים")
w()
w("- **נקודת המוצא:** בסעיף 21.3 בדוח המתוקן הוכח שקיימת העתקה `f: D → D` עם `f(z_t) = z_(t+1)` לכל צעד ב־S11. **המטרה כאן:** לבנות נוסחה מפורשת וקומפקטית ל־f, ולחשב את הרשומה הבאה, אם נוסחה כזו עוברת את קריטריון ההצלחה.")
w(f"- **חלוקה שנקבעה מראש:** בחלק הבנייה הרשומות `t = 0..873` ({V('M0.1_train_count')} רשומות). בחלק הבדיקה הרשומות `t = 874..1748` ({V('M0.1_test_count')} רשומות).")
w(f"  - זוגות מסדר `1`: {V('M0.1_order1_train_pairs')} לבנייה, {V('M0.1_order1_test_pairs')} לבדיקה.")
w(f"  - שלשות מסדר `2`: {V('M0.1_order2_train_triples')} לבנייה, {V('M0.1_order2_test_triples')} לבדיקה.")
w(f"  - הרשומה הבאה היא הרשומה ה־{V('M0.1_next_record_ordinal')} ברצף, כלומר האינדקס {V('M0.1_next_record_index')}.")
w("- **קריטריון הצלחה:** נוסחה עוברת רק אם היא נבנית מחלק הבנייה בלבד, ומשחזרת במדויק את **כל** צעדי חלק הבדיקה.")
w("- **אריתמטיקה:** שלמים, שברים מדויקים, ו־GF(2). אין שימוש בהתפלגות אחידה.")
w("- **היקף המסקנות:** כל מסקנה שלילית מוגבלת למשפחה שנבדקה.")
w()

w("## 1. נתונים ואימות האלגוריתמים (מודול 0)")
w()
w(f"- **[ספירה] (M0.1)** מספר הרשומות: {V('M0.1_n_records')}, בטווח האינדקסים {V('M0.1_t_range')}.")
w(f"- **[השוואה] (M0.2)** כל הערכים זהים לחקירה 1: {V('M0.2_crosscheck_with_investigation1')}. כולם תואמים: {V('M0.2_all_equal')}.")
w(f"- **הפירוק של |D| לגורמים, בחלוקה ניסיונית בקוד:** {V('N_factorization')}. חזקות הראשוני: {V('N_prime_powers')}. המכפלה שלהן שווה ל־|D|: {V('N_equals_product_of_prime_powers')}.")
w()
w("**אימות סינתטי.** כל אלגוריתם הורץ על רצף שבניתי מתשובה ידועה, ונבדק שהוא מגלה בדיוק את התשובה הזו (M0.3–M0.8):")
w()
w("| בדיקה | תוצאה |")
w("|---|---|")
for k in ["M0.3_order1_planted_(5,12345)_recovered_mod_every_prime_power_and_passes_test", "M0.3_order2_planted_(3,7,1001)_recovered_mod_every_prime_power_and_passes_test",
          "M0.3_rational_order1_planted_(4,-9)_recovered", "M0.3_rational_order2_planted_(2,3,5)_recovered", "M0.4_gf2_affine_planted_map_reproduces_all_test_bits",
          "M0.5_bm_length_recovered", "M0.5_bm_connection_equals_planted", "M0.5_bm_predicts_all_500_held_out_bits", "M0.6_exhaustive_planted_(5,-6,1,0)_found",
          "M0.6_lll_shortest_relation", "M0.6_lll_shortest_holds_on_all_triples", "M0.6_complete_mod_q_planted_relation_found_for_every_q",
          "M0.6_rank_over_Q_progression_below_4", "M0.6_rank_over_Q_cubes_equals_4", "M0.7_symbolic_depth2_planted_(S2+S5)mod32_found",
          "M0.7_symbolic_depth3_planted_max(S1-S3,G6)_found", "M0.7_expression_reevaluation_matches", "M0.7_planted_permutation_found",
          "M0.8_every_compressor_below_baseline_on_repetitive_input"]:
    w(f"| `{k}` | {V(k)} |")
w()

w("## 2. מודול 1: דחיסות ואנטרופיה (מדד מידע בלבד)")
w()
w("**השיטה:** משווים את גודל הקובץ הדחוס, בביטים, לרף של ייצוג קבוע. הרף של z ושל dz הוא `24` ביט לכתובת (סעיף 12 בדוח המתוקן). הרף של S הוא המינימום הקבוע של Δ, כי S נמצא בהתאמה חד־חד־ערכית עם Δ.")
w()
w("| רצף | רף (ביט) | zlib | bz2 | lzma | האם דחסן כלשהו ירד מתחת לרף |")
w("|---|---|---|---|---|---|")
for lab, base, cmp_, anyk in [("z", "M1.1_z_baseline_bits", "M1.1_z_compressed_bits", "M1.1_z_any_compressor_below_baseline"),
                              ("dz מודולו \\|D\\|", "M1.2_dz_baseline_bits", "M1.2_dz_compressed_bits", "M1.2_dz_any_compressor_below_baseline"),
                              ("S", "M1.3_S_baseline_bits", "M1.3_S_compressed_bits", "M1.3_S_any_compressor_below_baseline")]:
    w(f"| {lab} | {V(base)} | {V(cmp_, 'zlib_9')} | {V(cmp_, 'bz2_9')} | {V(cmp_, 'lzma_9e')} | {V(anyk)} |")
w()
w(f"- dz מודולו |D| משחזר את z בהינתן z_0: {V('M1.2_dz_mod_N_reconstructs_z_given_z0')}.")
w("- **הקביעה, לפי הנוסח שאושר:** לא נמצאה דחיסה של z, של dz או של S.")
w()
w("**אנטרופיה אמפירית [חישוב מדויק, `50` ספרות].** הנוסחה: `H = log2(n) − (1/n)·Σ c·log2(c)`, כאשר c הן הספירות שבטבלה.")
w()
w("| רצף | ספירות | H |")
w("|---|---|---|")
for j in range(7): w(f"| S{j} | מספר ערכים שונים: {V('M1.4_entropy', f'S{j}.values')} | {V('M1.4_entropy', f'S{j}.H')} |")
for k in range(24): w(f"| ביט {KL('M1.4_entropy', f'z_bit{k}', str(k))} של z | אחדות: {V('M1.4_entropy', f'z_bit{k}.ones')}, אפסים: {V('M1.4_entropy', f'z_bit{k}.zeros')} | {V('M1.4_entropy', f'z_bit{k}.H')} |")
w(f"| dz | ערכים שונים: {V('M1.4_entropy', 'dz.values')}, ריבוי מרבי: {V('M1.4_entropy', 'dz.max_multiplicity')} | {V('M1.4_entropy', 'dz.H')} |")
w()

w("## 3. מודול 2: יחסים לינאריים בשלשות עוקבות (מישורים מקבילים)")
w()
w(f"**המשפחה:** `a·z_t + b·z_(t+1) + c·z_(t+2) + d ≡ 0`. מספר השלשות בבנייה ובבדיקה: {V('M2_triples_train_test')}.")
w()
w("**יחסים מנוונים הוצאו.** יחס שבו a, ‏b ו־c כולם אפס מודולו m מתקיים לכל רצף שהוא, ולכן אינו מידע. בריצה הראשונה יחסים כאלה נספרו בטעות, והתיקון תועד ביומן.")
w()
w("**M2.1–M2.2: חיפוש מלא במקדמים עד `16`:**")
w()
w("| מודולוס | צירופים שנבדקו | יחסים שמתקיימים בבנייה | יחסים שעוברים את הבדיקה |")
w("|---|---|---|---|")
for lab in get("M2.1-2.2_exhaustive_triple_relations_bound16"):
    w(f"| {KL('M2.1-2.2_exhaustive_triple_relations_bound16', lab)} | {V('M2.1-2.2_exhaustive_triple_relations_bound16', f'{lab}.tried')} | {V('M2.1-2.2_exhaustive_triple_relations_bound16', f'{lab}.train_relations')} | {V('M2.1-2.2_exhaustive_triple_relations_bound16', f'{lab}.test_passing')} |")
w()
w("**M2.4: פתרון מלא בכל גודל מקדמים [הוכחה + ספירה מלאה].**")
w("- **המשפט:** יחס לא מנוון מודולו |D| קיים אם ורק אם קיים יחס לא מנוון מודולו חזקת ראשוני אחת לפחות של |D|.")
w("  - **כיוון אחד:** בוחרים את היחס מודולו אותה חזקת ראשוני, ואפס בכל השאר, ומחברים בשארית הסינית.")
w("  - **הכיוון השני:** יחס לא מנוון מודולו |D| נשאר לא מנוון מודולו גורם אחד לפחות.")
w("- **החיפוש:** לכל חזקת ראשוני q נבדקו כל הצירופים (a, b, c) מודולו q. ‏d נקבע מהשלשה הראשונה.")
w()
w("| q | צירופי (a,b,c) שנבדקו | יחסים בבנייה | יחסים שעוברים את הבדיקה |")
w("|---|---|---|---|")
for q in get("M2.4_complete_relations_mod_each_prime_power"):
    w(f"| {KL('M2.4_complete_relations_mod_each_prime_power', q)} | {V('M2.4_complete_relations_mod_each_prime_power', f'{q}.candidates_abc')} | {V('M2.4_complete_relations_mod_each_prime_power', f'{q}.train_relations')} | {V('M2.4_complete_relations_mod_each_prime_power', f'{q}.train_and_test_relations')} |")
w()
w(f"- **מסקנה:** יחס לא מנוון מודולו |D| בחלק הבנייה: {V('M2.4_nondegenerate_relation_mod_N_exists_on_train')}.")
w(f"- **על המספרים השלמים:** הדרגה המדויקת מעל Q של `[z_t, z_(t+1), z_(t+2), 1]` בחלק הבנייה היא {V('M2.4_rank_over_Q_of_train_triples_with_constant')}. דרגה `4` פירושה שאין שום יחס אפיני על השלמים. קיים יחס כזה: {V('M2.4_integer_relation_exists_on_train')}.")
w(f"- **M2.3, בדיקת LLL** על `8` שלשות הבנייה הראשונות: מספר היחסים הלא מנוונים בבסיס המצומצם הוא {V('M2.3_lll_relations_on_first_8_train_triples')}. זה מתיישב עם הפתרון המלא של M2.4.")
w()

w("## 4. מודול 3: רמת הביט")
w()
w(f"- **(M3.1)** הכתובת הגדולה ביותר היא {V('M3.1_max_z')}. כל הכתובות קטנות מ־`2^24`: {V('M3.1_all_below_2^24')}.")
w(f"- **(M3.2) העתקה אפינית מעל GF(2) לכל ביט פלט [אלימינציה מדויקת]:**")
w(f"  - הדרגה של מערכת הבנייה לכל ביט: {V('M3.2_gf2_affine_order1', 'ranks')}.")
w(f"  - ביטים שמערכת הבנייה שלהם עקבית: {V('M3.2_gf2_affine_order1', 'consistent_bits_train')}.")
w(f"  - ביטים שמערכת הבנייה והבדיקה יחד עקבית בהם: {V('M3.2_gf2_affine_order1', 'bits_consistent_train_and_test')}.")
w(f"- **(M3.3)** סיבובים והזזות, ועוד XOR של קבוע: {V('M3.3_shift_rotation_family_size')} העתקות. מתאימות לכל צעדי הבנייה: {V('M3.3_train_matches')}.")
w("  - **[הוכחה]** כל סיבוב וכל הזזה הם העתקות לינאריות מעל GF(2). לכן המשפחה הזו מוכלת במשפחה האפינית של M3.2, והתוצאות מתיישבות.")
w("- **(M3.4) Berlekamp–Massey לכל ביט.**")
w("  - **הערה על השיטה:** ‏BM מוצא **תמיד** LFSR שמשחזר את חלק הבנייה. לכן ההתאמה בבנייה מתקיימת מעצם הבנייה, והשאלה היא מה האורך L של ה־LFSR, ומה קורה בבדיקה.")
w()
w("| ביט | L בבנייה | תחזיות נכונות בבדיקה |")
w("|---|---|---|")
for i in range(24):
    w(f"| {V('M3.4_berlekamp_massey_per_bit', f'{i}.bit')} | {V('M3.4_berlekamp_massey_per_bit', f'{i}.L_train')} | {V('M3.4_berlekamp_massey_per_bit', f'{i}.test_correct')} מתוך {V('M3.4_berlekamp_massey_per_bit', f'{i}.test_total')} |")
w()
w(f"- ביטים שה־LFSR שלהם משחזר במלואו את חלק הבדיקה: {V('M3.4_bits_fully_predicted_on_test')}.")
w()

w("## 5. מודול 4: רקורסיות אפיניות מסדר 1 ו־2")
w()
w("**השיטה [הוכחה + ספירה מלאה]:** נוסחה מודולו m קיימת אם ורק אם היא קיימת מודולו כל חזקת ראשוני של m. זה נובע משארית סינית. לכן בכל חזקת ראשוני נבדקו **כל** המקדמים האפשריים.")
w()
for order in (1, 2):
    w(f"**סדר `{order}`:**")
    w()
    w("| רצף | q | מועמדים | פתרונות בבנייה | פתרונות שעוברים גם את הבדיקה |")
    w("|---|---|---|---|---|")
    for lab, key in [("z", f"M4.{order}_z_mod_prime_powers_of_N"), ("rank", f"M4.{order}_rank_mod_prime_powers_of_C"), ("Abc", f"M4.{order}_Abc_mod7")]:
        for q in get(key):
            w(f"| {lab} | {KL(key, q)} | {V(key, f'{q}.candidates')} | {V(key, f'{q}.train_solutions')} | {V(key, f'{q}.train_and_test_solutions')} |")
    w()
    w(f"- נוסחה עוברת: z מודולו |D|: {V(f'M4.{order}_z_formula_mod_N_exists_passing_test')}; ‏rank: {V(f'M4.{order}_rank_formula_mod_C_exists_passing_test')}; ‏Abc: {V(f'M4.{order}_Abc_formula_mod7_exists_passing_test')}.")
    w()
w("**על המספרים השלמים.** הנוסחה נפתרה במדויק מהזוגות או מהשלשות הראשונים, ואז נבדקה:")
w(f"- סדר `1`: המקדמים {V('M4.1_integers_rational_fit_from_first_pairs')}. מתקיימת ב־{V('M4.1_integers_fit_holds_on_train_pairs')} זוגות בנייה, וב־{V('M4.1_integers_fit_holds_on_test_pairs')} זוגות בדיקה.")
w(f"- סדר `2`: המקדמים {V('M4.2_integers_rational_fit_from_first_triples')}. מתקיימת ב־{V('M4.2_integers_fit_holds_on_train')} שלשות בנייה, וב־{V('M4.2_integers_fit_holds_on_test')} שלשות בדיקה.")
w("- **[הוכחה]** המספרים האלה הם בדיוק מספר המשוואות שמהן המקדמים נפתרו. כלומר, הנוסחה לא מתקיימת באף צעד מעבר לאלה שהגדירו אותה.")
w(f"- **(M4.3) GF(2) מסדר `2`:** הדרגות {V('M4.3_gf2_affine_order2', 'ranks')}. ביטים עקביים בבנייה: {V('M4.3_gf2_affine_order2', 'consistent_bits_train')}. ביטים עקביים בבנייה ובבדיקה יחד: {V('M4.3_gf2_affine_order2', 'bits_consistent_train_and_test')}.")
w()

w("## 6. מודול 5: רגרסיה סימבולית במרחב S ו־G")
w()
w(f"- **(M5.1) הדקדוק, שנקבע מראש:** {V('M5.1_grammar')}.")
w(f"- **(M5.4)** הקשר `G − S = (0,1,1,1,1,1,0)` מתקיים בכל רשומה: {V('M5.4_G_minus_S_constant')}. ‏G נכלל במפורש באופרנדים ובמטרות.")
w(f"- **(M5.2)** סך כל ההערכות של צמדי (ביטוי, עטיפה): {V('M5.2_total_expression_evaluations')}.")
w()
w("| רכיב יעד | הערכות | ביטויים שמתאימים לכל צעדי הבנייה | ביטויים שעוברים את הבדיקה |")
w("|---|---|---|---|")
for k in get("M5.2_symbolic_search"):
    w(f"| {k} | {V('M5.2_symbolic_search', f'{k}.evaluations')} | {V('M5.2_symbolic_search', f'{k}.train_matches')} | {V('M5.2_symbolic_search', f'{k}.test_passing_count')} |")
w()
w(f"- **(M5.3)** נבדקו {V('M5.3_permutations_scanned')} תמורות של S. מתאימות לכל צעדי הבנייה: {V('M5.3_permutations_matching_all_train')}.")
w(f"  - התמורות עם הכי הרבה התאמות בבנייה: {V('M5.3_best_permutations_by_train_matches')}.")
w(f"  - תמורה שתלויה ב־Abc: {V('M5.3_abc_conditioned_permutations')}.")
w()

w("## 7. מודול 6: טבלה מאוחדת והצעד הבא")
w()
w("| משפחה | מועמדים | בבנייה | בבדיקה |")
w("|---|---|---|---|")
for i in range(len(get("M6.1_table"))):
    w(f"| {V('M6.1_table', f'{i}.family')} | {V('M6.1_table', f'{i}.candidates')} | {V('M6.1_table', f'{i}.train')} | {V('M6.1_table', f'{i}.test')} |")
w()
w(f"- **(M6.2) האם נוסחה למצב המלא עברה את קריטריון ההצלחה:** {V('M6.2_a_full_state_formula_passed')}.")
w(f"- **לכן, לפי הפרוטוקול, הרשומה ה־{V('M0.1_next_record_ordinal')} לא חושבה.** אין נוסחה שעברה, ולכן אין צעד מוכח להציג.")
w()

w("## 8. מה התוצאות אומרות")
w()
w("- **מה שנשאר מוכח:** המרחב קשיח וממוספר באופן חד־ערכי, ולרצף יש ייצוג דטרמיניסטי מלא (סעיף 21 בדוח המתוקן).")
w("- **מה שנמצא כאן:** בתוך המשפחות שנבדקו בחקירה 2, אין נוסחה קומפקטית שעוברת את קריטריון ההצלחה. בכל המשפחות, פרט ל־BM, אין אפילו נוסחה שמתאימה לכל צעדי הבנייה. ‏BM מתאים לבנייה מעצם הבנייה, אבל אף LFSR שהוא מצא לא משחזר את חלק הבדיקה במלואו (סעיף 4).")
w("- **מה לא נבדק:**")
w("  - פולינומים מדרגה `2` ומעלה מודולו |D|.")
w("  - ביטויים בעומק גדול מ־`3`.")
w("  - פונקציות של התאריך.")
w("  - מחוללים לא לינאריים מעל GF(2).")
w("  - תלות בזיכרון של יותר משני צעדים.")
w("  - טענה על משפחות אלה דורשת חקירה נפרדת.")
w()

w("## 9. דרך החישוב לסוכן הבודק")
w()
w("כל הסקריפטים נמצאים ב־`examiner_recomputation/inv2/`. ההרצה, לפי הסדר:")
w("- `i2_data.py`: חילוץ הנתונים, ‏M0.1–M0.2.")
w("- `i2_selftest.py`: האימות הסינתטי, ‏M0.3–M0.8.")
w("- `i2_modules.py`: מודולים `1–5`, והטבלה המאוחדת.")
w("- `render2.py`: יצירת הדוח הזה.")
w("- `check2.py`: הבודק.")
w()
w("הסקריפט `make_inv2.sh` מריץ את כולם. כל מספר בדוח נמשך מ־`inv2/results/sources2.json`.")
open(OUTP, "w").write("\n".join(L) + "\n"); print("written", OUTP, len(L), "lines")
