"""17: REPORT_v4.md generated only from the outputs 01-16 of the same run. Output: 17_REPORT_v4.md"""
import json, os, csv
OUT = os.environ["OUT"]
L = lambda n: json.load(open(os.path.join(OUT, n)))
D2, P3, TC, S6, U7, H8, S9, ST10, LG, SK, C13, I14, SN, DE = (L(x) for x in (
    "02_space_D.json", "03_P128.json", "04_time_classes.json", "06_support.json", "07_universal_faces.json", "08_hulls.json", "09_separation.json",
    "10_steps.json", "11_lags.json", "12_skeleton.json", "13_cells_fibers_rho.json", "14_invariance.json", "15_sigmaN.json", "16_decision.json"))
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); cert = P3["certificate"]
out = []; w = out.append
w("# חקירה 8, גרסה 4: מחקר גיאומטרי, אלגברי וקומבינטורי טהור\n")
w(f"‏S11, ‏N = {len(R)}, מ־{R[0]['date']} עד {R[-1]['date']}. כל המספרים בדוח נלקחים מפלטים 01–16 של אותה ריצה. "
  "אין בדוח שום גודל הסתברותי, ו־Σ_N נמצא מחוץ להכרעה.\n")
w("## הכרעה\n"); w(f"**מקרה {'א׳' if DE['verdict'] == 'A' else 'לא א׳'}**. מספר האילוצים שתלויים בזמן: {DE['n_time_constraints']}. מספר אילוצי TRANS: {len(DE['trans_constraints'])}.")
if DE["components"]: w("\nרכיבים: " + "; ".join(DE["components"]))
w("\nמקור לכל אילוץ, לפי קובץ הפלט שבו הוא נמצא:")
src = {}
for c in DE["time_constraints"] + DE["trans_constraints"]: src[c["source"]] = src.get(c["source"], 0) + 1
for k, v in src.items(): w(f"- {k}: {v}")
w(f"\nמחלקות שלא עומדות בתנאי הגודל, ולכן לא נכנסות להכרעה: φ: {DE['classes_below_size_condition']['phi_classes']}; מעבר: {DE['classes_below_size_condition']['transition_classes']}")
w(f"\n**מקרה ג':** {DE['case_C_note']}\n")
w("## 1. אובייקטים ותעודות\n")
w(f"- ‏|D| = {D2['N_D']:,}. ‏Ψ חד־חד־ערכית, ו־Ψ⁻¹∘Ψ = id. ‏C ∈ x ⟺ קיים מרווח פנימי m_k = 0, על כל D. ‏|S| = {D2['N_S']:,}. התפלגות f על S: {D2['fiber_size_distribution_over_S']}.")
w(f"- ‏P₁₂₈ = conv(Φ(D)): {cert['n_vertices']} קודקודים, {cert['n_facets']} פאות ו־{cert['n_edges']} צלעות. וקטור f: {cert['f_vector']}, ומאפיין אוילר {cert['euler']}. "
  f"טריאנגולציית המשיכה (pulling) בסדר לקסיקוגרפי: {cert['n_simplices_pulling_lex']:,} סימפלקסים. ‏7!·Vol = {cert['volume_7fact']:,}. "
  f"‏S = P ∩ Λ: {cert['S_equals_P_cap_Lambda']}. הפאות של 36Δ₇ הן פאות של P₁₂₈: {cert['Q_facets_are_P_facets']}.")
w("- **הנחת הסריג:** הגיאומטריה של P₁₂₈ מניחה את מבנה הסריג של הערכים, כי Φ בנויה מההפרשים y_i − y_{i−1}. "
  f"‏j, ‏f ו־C ∈ x הם של סדר בלבד. אומת שהם לא משתנים תחת g(v) = v², כש־K ממופה ל־49: {I14['j_f_inner_invariant_under_g']}. "
  f"ספירת הגדלים בפלט 14: {I14['counts']}.")
w(f"- **אינווריאנטים של הקבוצה שהוצאו מההכרעה:** {DE['set_invariant_quantities_excluded']}\n")
w("## 2. זמן\n")
w(f"- ‏h ≡ φ_{{n+1}} − φ_n (mod 7) אומת: {TC['identity_h_mod7_verified']}. מספר המעברים עם h ≥ 7: {TC['n_h_ge7']}: {[(x['phi_n'], x['phi_n1'], x['h']) for x in TC['h_ge7']]}.")
w("- ספירת המחלקות לפי (φ_n → φ_{n+1} | ⌊h/7⌋): " + ", ".join(f"{k}: {v}" for k, v in sorted(TC['phi_x_phi_table'].items(), key=lambda x: -x[1])))
w(f"- הבלוקים (אינדקס ראשון, אינדקס אחרון, גודל): {TC['blocks']}")
w("\n| מחלקת φ | n | ממד אפיני | עומדת בתנאי? | עומדת בתנאי בבלוקים 1–4 |"); w("|---|---|---|---|---|")
for k, c in TC["phi_classes"].items(): w(f"| {k} | {c['n']} | {c['affdim']} | {c['meets_condition']} | {[b['meets_condition'] for b in c['blocks']]} |")
w("\n| מחלקת מעבר | n | ממד אפיני | עומדת בתנאי? | עומדת בתנאי בבלוקים 1–4 |"); w("|---|---|---|---|---|")
for k, c in TC["transition_classes"].items(): w(f"| {k} | {c['n']} | {c['affdim']} | {c['meets_condition']} | {[b['meets_condition'] for b in c['blocks']]} |")
w("\n## 3.א פאות, קליפות והפרדות\n")
for ct, lab in (("phi_classes", "φ"), ("transition_classes", "מעבר")):
    w(f"**מחלקות {lab}: פאה אוניברסלית (פלט 07)**\n")
    w("| מחלקה | n | T_∩ | ממד הפאה | נספרת? | נקודות של מחלקות אחרות מחוץ לפאה |"); w("|---|---|---|---|---|---|")
    for k, v in U7[ct].items(): w(f"| {k} | {v['n']} | {v['T_cap']} | {v['face_dim']} | {v['counted']} | {v['n_other_points_outside_face']} |")
    w(f"\n**מחלקות {lab}: קליפות (פלט 08)**\n")
    w("| מחלקה | n | קודקודי הקליפה | vol / vol(P) | קודקודי P ב־E | האוסדורף L1 |"); w("|---|---|---|---|---|---|")
    for k, v in H8[ct]["hulls"].items(): w(f"| {k} | {v['n']} | {v['n_hull_vertices']} | {v['vol_fraction'][0]}/{v['vol_fraction'][1]} ≈ {v['vol_fraction'][0] / v['vol_fraction'][1]:.4f} | {v['P_vertices_in_E']} | {v['hausdorff_L1_VP_E']} |")
    pr = H8[ct]["pairs"]
    w(f"\nזוגות: ‏{len(pr)}. הכלות בכל הנתונים: {sum(p['included_a_in_b'] for p in pr.values())}, מהן עקביות: {sum(p['inclusion_consistent'] for p in pr.values())}. "
      f"חיתוך לא ריק: {sum(p['intersect'] for p in pr.values())}, מהם עקביים: {sum(p['intersection_consistent'] for p in pr.values())}.")
    w(f"\n**הפרדה בעל־מישור עם מקדמים שלמים (פלט 09):** {S9[ct]['n_separable']} זוגות ניתנים להפרדה, מתוך {S9[ct]['n_pairs']}.")
    if S9[ct]["n_separable"]: w("זוגות שניתנים להפרדה: " + ", ".join(k for k, v in S9[ct]["pairs"].items() if v["separable"]))
    ex = S6[ct]["exclusive_items"]
    w(f"\n**פריטים שתפוסים רק במחלקה אחת (פלט 06):**")
    w(f"- פריטים שתפוסים במחלקה אחת בלבד, בכל כמות: {S6[ct]['n_items_single_class_any_count']}.")
    w(f"- מהם עומדים בתנאי (לפחות 8 נקודות, ומחלקה שעומדת בתנאי הגודל): {len(ex)}.")
    w(f"- מהם עקביים בבלוקים: {S6[ct]['n_exclusive_consistent']}.")
    for e in ex: w(f"  - {e['item_type']} {e['item']}: מחלקה {e['cls']}, ‏{e['count']} נקודות, מצב: {e['status']}, נבדק ב־{e['blocks_checked']} בלוקים")
    w("")
sf = S9["simplex_facts"]
w(f"**עובדות הסימפלקס שעליהן נשען תנאי הגודל (פלט 09):** 8 נקודות בלתי תלויות אפינית מתוך S: כל {sf['n_bipartitions_8']} החלוקות ניתנות להפרדה ({sf['all_8_bipartitions_separable']}). 9 נקודות: חלוקות רדון (שהקליפות שלהן נחתכות): {sf['radon_partitions_9']}.\n")
w("## 3.ב צעדים ב־V₀, קונוסים, פיגורים ושלד\n")
w("| h | n | ממוצע ‖v‖₁ | ממוצע ‖v‖₂² | ממוצע ‖v‖∞ | ‖v‖₁: התפלגות מדויקת |"); w("|---|---|---|---|---|---|")
for hv, x in ST10["by_exact_h"].items(): w(f"| {hv} | {x['n']} | {x['mean_L1']} | {x['mean_L2sq']} | {x['mean_Linf']} | {x['L1']} |")
for nm, c in ST10["comparison_h3_h4_hge7"].items():
    w(f"- {nm}: ממוצע(h = 4) − ממוצע(h = 3) = {c['mean_h4_minus_h3']}. ממוצע(h ≥ 7) − ממוצע(h ∈ {{3, 4}}) = {c['mean_hge7_minus_h34']}. הערכים ב־h ≥ 7: {c['values_h_ge7']}.")
w(f"- ערכי נורמה שמופיעים רק במחלקת מעבר אחת ועומדים בתנאי: {len(ST10['exclusive_norm_values'])}. מהם עקביים: {sum(e['status'] == 'consistent' for e in ST10['exclusive_norm_values'])}.")
w("- **קונוסים:** " + "; ".join(f"{k}: {'כל V₀' if c.get('cone_is_whole_V0') else ('קונוס חלקי' if c.get('counted') else 'לא נספר')}" for k, c in ST10["cones"].items()))
w("- **‏D₁ ו־cos לפי Δn = k:** " + "; ".join(f"k = {k}: D₁ = {x['D1']}, cos = {x['mean_cos']:.4f}" for k, x in list(LG["by_k"].items())[:8]))
w("- **‏D₁ לפי Δt** (עשרת הערכים הראשונים): " + "; ".join(f"{dt}: {x['D1']} (זוגות: {x['n_pairs']})" for dt, x in list(LG["by_dt"].items())[:10]))
w(f"- **שלד** (קוטר הגרף: {SK['graph_diameter']}):")
w(f"  - ‏d_P, בין פאות מינימליות: {SK['dP_all']}.")
w(f"  - ‏d_T, בין פאות נושאות בטריאנגולציה: {SK['dT_all']}.")
w(f"  - מספר מעברי הפאות השונים: {SK['n_distinct_face_transitions']}.")
w("  - לפי h: " + "; ".join(f"h = {k}: d_P {v['dP']}" for k, v in SK["by_exact_h"].items()))
w("\n## 3.ג תאים, ρ וסיבים\n")
w(f"- התפלגות j: {C13['j_counts']}. התפלגות j לפי φ: {C13['j_by_phi']}.")
w(f"- מטריצת המעברים של j בכל הנתונים: {[r[:4] for r in C13['j_transitions_all'][:4]]}.")
w("- מטריצות המעבר לפי h: " + "; ".join(f"h = {k}: {[r[:4] for r in v[:4]]}" for k, v in C13["j_transitions_by_exact_h"].items()))
w(f"- ‏ρ = {C13['rho_formula']}. ‏[min, ממוצע, max] לפי h: {C13['rho_by_exact_h']}. במעבר בתוך אותו תא, ρ חסום בין הערכים הסינגולריים: {C13['intra_cell_rho_within_singular_bounds']}.")
w(f"- התפלגות f: {C13['f_counts']}.")
w(f"  - אם C ∈ x אז f = 1: {C13['f1_C_in_x'][0]} מתוך {C13['f1_C_in_x'][1]}. זה משפט, ולכן מנוון.")
w(f"  - אם C ∉ x: ‏f = 1 ב־{C13['f1_C_not_in_x'][0]} מתוך {C13['f1_C_not_in_x'][1]}.")
w(f"- **TRANS, מעברי j שלא מופיעים** (שורה עם לפחות 8 צעדים, וערך יעד שתופסים לפחות 8 מצבים): {C13['TRANS_absent_j_transitions']}.\n")
w("## 4. ‏Σ_N: תיאורי בלבד, מחוץ להכרעה\n")
w(f"‏B = {SN['B']}, ‏seed = {SN['seed']}. השוואת הערך הנצפה לתחום [min, max] של Σ_N, במחלקות הגדולות:")
for k, v in SN["classes"].items():
    if k in ("phi 2", "phi 5", "phi 0", "tr 2->5|0", "tr 5->2|0"): w(f"- {k}: " + "; ".join(f"{n}: {x['observed']} [{x['min']}, {x['max']}]" for n, x in v.items()))
w("\n## 5. שחזור\nכל קוד בתיקייה `code/` יצר פלט אחד בדיוק. הקבצים מוצמדים זה לזה ב־`18_MANIFEST.json`.")
open(os.path.join(OUT, "17_REPORT_v4.md"), "w").write("\n".join(out) + "\n"); print("17 done")
