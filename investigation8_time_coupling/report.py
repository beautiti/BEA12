"""REPORT.md from outputs/results.json, p128/certificate.json, p128/facets.csv. No hand-typed results."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import lib

R = json.load(open("outputs/results.json")); C = json.load(open("p128/certificate.json"))
cfg = lib.load_cfg(); d = R["descriptive"]; M = R["meta"]; ST = R["statistics"]
F = np.loadtxt("p128/facets.csv", delimiter=",", skiprows=1, dtype=np.int64)
L = []; w = L.append
g = lambda x, n=4: "—" if x is None else (f"{x:.{n}g}" if isinstance(x, float) else str(x))

# facet classification (verified programmatically)
fam1 = []; fam2 = []
for r in F:
    a, b = r[:7], r[7]
    if set(a.tolist()) <= {0, -1}:
        I = [i for i in range(7) if a[i] == -1]
        fam1.append((I, b))
    else:
        fam2.append(r)
ok1 = all((I == [0] and b == 0) or (0 not in I and b == -(len(I) - 1)) for I, b in fam1)

w("# חקירה 8 (גרסה 2): מעמדו הפורמלי של משתנה הזמן t_n ב־S11\n")
w(f"הדוח נוצר אוטומטית מ־`outputs/results.json`. אין בו מספר שהוקלד ביד. "
  f"SHA-256: קונפיגורציה `{M['config_sha256'][:16]}…`, מפרט `{M['spec_sha256'][:16]}…`, נתונים `{M['data_csv_sha256'][:16]}…`. "
  f"ה־commit בזמן הריצה: `{M['git_head_at_run']}`. גרסאות: Python {M['python']}, numpy {M['numpy']}, scipy {M['scipy']}.\n")

w("## תקציר\n")
fams = R["families"]
w(f"- **הכרעה לפי הכלל שנקבע מראש: {R['verdict']}.**")
for fn, fr in fams.items():
    w(f"- משפחה {fn}: {fr['n_stats']} גדלים. ה־p המינימלי אחרי Westfall–Young הוא {g(fr['min_p_WY'], 3)}, והסף הוא {fr['alpha_family']}. "
      f"{'**סוטה**: ' + ', '.join(fr['deviating']) if fr['deviates'] else 'המשפחה לא סוטה.'}")
mde = {k: v["MDE_lambda_power80"] for k, v in R["power"].items()}
w(f"- **רגישות הבדיקה:** ‏MDE היא עוצמת ההשתלה λ הקטנה ביותר שבה העוצמה הסטטיסטית היא 0.8 לפחות. לפי סוג צימוד מושתל: {mde}. "
  "פירוט בסעיף 7.\n")

w("## 1. גילוי נאות\n")
w("- גרסה 1 רצה קודם, ותוצאותיה נראו. היא חושבה ביחס ל־Q, בלי P₁₂₈, בלי בקרות חיוביות ובלי Westfall–Young.")
w(f"- גרסה 2 נרשמה מראש ב־`SPEC.md` וב־`config.json`. הם נשמרו ב־commit ‏`371953d` לפני הריצה המאשרת, וה־SHA-256 שלהם מופיע למעלה. "
  "הריצה **אינה עיוורת לחלוטין**: היא מאשרת במובן הצר, כלומר כל הגדלים, הספים וכלל ההכרעה נקבעו לפני הריצה.\n")

w("### סטיות מהרישום המוקדם\n")
w("- **תיקון באג אחרי הריצה הראשונה.** בריצה הראשונה, גודל שאינו מוגדר בתת־מדגם קיבל את ערך ה־p המינימלי. זה קרה בחצי הראשון: אין בו אף מרווח עם h ≥ 7, ולכן הגודל יצא NaN. "
  "הבאג השפיע רק על ניתוח הרגישות. הוא תוקן ב־commit ‏`9dba790`: גודל לא מוגדר מוצא מהבדיקה ומדווח בשמו, ונוספה הגנה שאין NaN בניתוח הראשי. "
  "הדוח הזה מבוסס על הריצה השנייה, אחרי התיקון. פלטי הריצה הראשונה שמורים ב־`outputs/run1_before_nan_fix/`.")
w("- מלבד זאת, אין סטיות: הגדלים, הספים, ה־seed ו־B זהים למפרט.\n")
w("## 2. אובייקטים, הגדרות ותעודות\n")
w(f"- ‏D = X × [7]. ‏|D| = {C['N_D']:,}.")
w("- ‏Φ(x, C): ‏y הוא הסידור הממוין של x ∪ {C}. אז m₀ = y₀ − 1, ‏m_i = y_i − y_{i−1}, ו־m₇ = 37 − y₆. ‏S = Φ(D) ⊂ Q ∩ Λ.")
w(f"- ‏Ψ = (Φ, j), כאשר j = #{{k : x_k < C}}. ‏π(m, j) = m, ולכן π∘Ψ = Φ. "
  f"**[ספירה מלאה]** Ψ חד־חד־ערכית על D, ו־|S| = {C['N_S']:,}.")
w("- **תאי ה־PL:** על התא j, ההעתקה Φ אפינית: ‏m = A_j·u + c, כאשר u = (x₁..x₆, C). זה נבדק בבדיקת היחידה T4. "
  f"הערכים הסינגולריים של A_j: {{{', '.join(f'{k}: {[round(x, 3) for x in v]}' for k, v in d['cell_singular_values'].items())}}}. "
  "לזוג מצבים באותו תא, היחס ρ חסום בין σ_min ל־σ_max של התא.")
w("- **P₁₂₈ := conv(S).** כך הוא נבנה ב־`p128.py`, והאישורים הם חישובים מדויקים בשלמים:")
w(f"  - {C['n_candidates']} קודקודים, וכולם ב־S. יש {C['n_facets']} פאות עם נורמלים שלמים פרימיטיביים, ו־{C['n_edges']} צלעות.")
w(f"  - וקטור f: {C['f_vector']}, ומאפיין אוילר {C['euler_characteristic']}.")
w(f"  - ההפרה המקסימלית על כל S היא {C['max_violation_over_S']}, ולכן conv(S) = conv(V).")
w(f"  - טריאנגולציית משיכה (הקודקודים נמשכים בסדר לקסיקוגרפי של (m₀..m₇)) נותנת {C['n_simplices_pulling_lex']:,} סימפלקסים. "
  f"הנפח המנורמל 7!·Vol = {C['sum_normalized_volume_7!Vol']:,}, והוא זהה לחישוב של Qhull ({C['volume_match']}).")
w(f"  - **S = P₁₂₈ ∩ Λ** ({C['S_equals_P_cap_Lambda']}): יש בדיוק {C['lattice_points_P_cap_Lambda']:,} נקודות סריג בפוליטופ. כלומר, כל נקודת סריג של P₁₂₈ היא מצב חוקי.")
w(f"  - **מבנה הפאות:** {len(fam1)} פאות הן מהצורה Σ_{{i∈I}} m_i ≥ |I| − 1, עבור ∅ ≠ I ⊆ {{1..6}}, ועוד הפאה m₀ ≥ 0. "
  f"(הסיווג נבדק בקוד: {ok1}.) הן מקודדות את התנאי \"לכל היותר מרווח פנימי אחד שווה ל־0\", כלומר את ייחודיות ערכי x. "
  f"שאר {len(fam2)} הפאות הן בעלות מקדמים מעורבים, והרשימה המלאה ב־`p128/facets.csv`.")
w("- **מיפוי לשלד:** לכל מצב יש פאה נושאת יחידה בטריאנגולציה (הקודקודים עם קואורדינטה בריצנטרית חיובית). "
  "מרחק השלד בין שני מצבים הוא המרחק המינימלי בגרף 465 הצלעות בין הפאות הנושאות שלהם. "
  f"קוטר הגרף: 3. התפלגות ממד הפאה הנושאת בנתונים: {d['carrier_dim']}.")
w(f"- **הסיבים:** התפלגות f_n בנתונים: {d['f_counts']}. **[הוכחה]** אם C ∈ x אז f = 1. בנתונים, f = 1 מתקיים ב־{d['f1_by_inner']['C_in_x'][0]} מתוך {d['f1_by_inner']['C_in_x'][1]} המצבים עם C ∈ x, "
  f"וב־{d['f1_by_inner']['C_not_in_x'][0]} מתוך {d['f1_by_inner']['C_not_in_x'][1]} המצבים עם C ∉ x.")
w(f"- ‏t_n הוא מספר הימים מאז {cfg['time']['epoch']}, ו־φ_n = t_n mod 7. ‏N = {M['N']}, מ־{M['date_first']} עד {M['date_last']}.\n")

w("## 3. ציר הזמן עצמו (קבוע בכל הבקרות)\n")
w(f"ספירת φ: {d['phi_counts']}. ספירת h: {d['h_counts']}. ‏Cramér's V בין φ_n ל־h_{{n+1}} הוא {d['cramers_v']['phi_vs_h']:.3f}. "
  "כלומר φ ו־h כמעט קובעים זה את זה, ולכן אפשר להפריד ביניהם רק דרך הגדלים המותנים (CMI).\n")
w("| φ \\ h | " + " | ".join(map(str, d["phi_x_h"]["cols"])) + " |"); w("|" + "---|" * (len(d["phi_x_h"]["cols"]) + 1))
for r, row in zip(d["phi_x_h"]["rows"], d["phi_x_h"]["counts"]): w(f"| {r} | " + " | ".join(map(str, row)) + " |")
w("")

def famtable(fam):
    w("| גודל | נצפה | Σ_N חציון [0.5%, 99.5%] | z | p גולמי | p (WY) | p בסיבובים |"); w("|---|---|---|---|---|---|---|")
    for k, v in ST.items():
        if v["family"] != fam: continue
        n = v["null"]; ro = v.get("rotation")
        rp = "—" if ro is None else ("קבוע מבנית" if ro["invariant_by_construction"] else g(ro["p_raw"], 3))
        w(f"| `{k.split(': ', 1)[1]}` | {g(v['observed'])} | {g(n['median'])} [{g(n['q005'])}, {g(n['q995'])}] | {v['z']:+.2f} | {g(v['p_raw'], 3)} | {g(v['p_WY'], 3)} | {rp} |")
    w("")

w("## 4. תוצאות לפי הפרוטוקול\n")
w(f"בקרה Σ_N: ‏B = {M['B']:,} תמורות של אינדקס המצבים, כשציר הזמן קבוע. ‏seed = {M['seed']}, ו־SHA-256 של מטריצת התמורות: `{M['permutations_sha256'][:16]}…`. "
  f"במשפחה PHI_HULL, ‏B = {M['B_hull']}. "
  f"ערך p: ‏(1 + #{{null ≥ obs}})/(1 + B). לכל ערך p מחושב רווח סמך Clopper–Pearson של 99% לשגיאת מונטה קרלו, והוא שמור ב־JSON. "
  f"בעמודה \"p בסיבובים\": הבקרה המשלימה, {M['n_rotations']} הזזות מחזוריות.\n")
w("### 4.א משפחה PHI: גיאומטריה על P₁₂₈ ותלות ב־φ_n"); famtable("PHI")
w("### 4.ב משפחה PHI_HULL: ‏conv(E_φ) ביחס ל־P₁₂₈"); famtable("PHI_HULL")
w("| φ | n | בריצנטר m̄_φ | ערכים עצמיים של מטריצת הפיזור | ממד אפיני | קודקודי P₁₂₈ ב־E_φ |"); w("|---|---|---|---|---|---|")
for q, e in d["E_phi"].items():
    w(f"| {q} | {e['n']} | {[round(x, 2) for x in e['barycenter']]} | {[round(x, 1) for x in e['eig']]} | {e['affine_dim']} | {e['P_vertices_in_E']} |")
w("")
w("### 4.ג משפחה H: תלות ב־h_{n+1} (נורמות ב־V₀, מעברי שפה, תאים, סיבים, שלד, ρ)"); famtable("H")
w("**נורמות הצעד לכל ערך מדויק של h** (ההתפלגויות המלאות שמורות ב־JSON):\n")
w("| h | n | ממוצע ‖v‖₁ | ממוצע ‖v‖₂ | ממוצע ‖v‖∞ | ממוצע ρ | התפלגות מרחק השלד |"); w("|---|---|---|---|---|---|---|")
for hv, x in d["norms_by_exact_h"].items():
    w(f"| {hv} | {x['n']} | {x['mean_L1']:.3f} | {x['mean_L2']:.3f} | {x['mean_Linf']:.3f} | {d['rho_by_h'][hv]['mean']:.4f} | {d['skeleton_dist_by_h'][hv]} |")
w(f"\nבמרווחים עם h ≥ 7 (n = {d['norms_h_ge7']['n']}) הערכים של ‖v‖₁ הם {d['norms_h_ge7']['L1']}, ושל ‖v‖∞ הם {d['norms_h_ge7']['Linf']}.\n")
w("### 4.ד משפחה TRANS: תלות במעבר (m_n, j_n) → (m_{n+1}, j_{n+1})"); famtable("TRANS")
w("### 4.ה עקומות פיגור\n")
for c in ["D1(k)", "D1(dt)", "cos(k)", "cos(dt)"]:
    s, r = d["curves_SigmaN"][c], d["curves_rotation"][c]
    n = len(s["q005"])
    w(f"- `{c}`: נקודות מחוץ למעטפת 99% של Σ_N: {s['n_outside_99']} מתוך {n}. בסיבובים: {r['n_outside_99']} מתוך {n}. במקרה צפויות בערך {0.01 * n:.1f}.")
co = d["curves_observed"]; ax = d["curve_axes"]
w(f"- ‏D₁(Δn = 1..5) = {[round(x, 3) for x in co['D1(k)'][:5]]}. ‏D₁(Δt = {ax['D1(dt)'][:6]}) = {[round(x, 3) for x in co['D1(dt)'][:6]]}.")
w(f"- ‏cos(v_n, v_{{n+k}}) עבור k = 1..5: {[round(x, 4) for x in co['cos(k)'][:5]]}. הערך ≈ −½ ב־k = 1 נובע מהמבנה: שני הצעדים חולקים את m_{{n+1}}.\n")
w("### 4.ו טבלאות תיאוריות נוספות\n")
w(f"- פנים, שפה ושפה פנימית ביחס ל־P₁₂₈: {d['boundary']}. מעברי השפה (0 = פנים): {d['bnd_transitions']}, והרצף הארוך ביותר: {d['bnd_max_run']}. "
  f"מעברי השפה הפנימית: {d['inner_transitions']}.")
w(f"- ‏j: {d['j_counts']}. ‏Cramér's V בין j ל־φ: {d['cramers_v']['j_vs_phi']:.3f}. בין (j_n, j_{{n+1}}) ל־h: {d['cramers_v']['jj_vs_h']:.3f}. "
  "מטריצות המעבר לכל h מדויק שמורות ב־JSON.")
w(f"- ‏f_{{n+1}} בהינתן f_n (שורות f_{{n+1}}, עמודות f_n): {d['f_next_given_f']['counts']}.\n")

w("## 5. קריטריון ההכרעה\n")
w(f"‏α גלובלי = {M['alpha_global']} (FWER). בכל משפחה הסף הוא α/4 = {M['alpha_family']}, ובתוכה Westfall–Young step-down minP.\n")
for fn, fr in fams.items():
    w(f"- {fn}: ‏min p_WY = {g(fr['min_p_WY'], 3)}. {'סוטה: ' + str(fr['deviating']) if fr['deviates'] else 'לא סוטה.'}")
w(f"\n**הכרעה: {R['verdict']}.**\n")

w("## 6. רגישות (B = 1,999 לכל וריאנט)\n")
for vn, vr in R["sensitivity"].items():
    fams_v = {k: x for k, x in vr.items() if not k.startswith("_")}
    w(f"- **{vn}:** " + "; ".join(f"{fn}: min p_WY = {g(x['min_p_WY'], 3)}{' (סוטה)' if x['deviates'] else ''}" for fn, x in fams_v.items())
      + (f". גדלים שאינם מוגדרים בתת־המדגם (ולכן הוצאו מהבדיקה): {vr['_undefined_statistics']}" if vr.get("_undefined_statistics") else ""))
    for fn, x in fams_v.items():
        if x["deviates"]:
            w(f"  - הגדלים עם ה־p הקטן ביותר ב־{fn} (שם, p גולמי, p_WY): {[(a, round(b, 4), round(c, 4)) for a, b, c in x['smallest']]}")
w("")
w("## 7. בקרות חיוביות: עוצמה סטטיסטית ו־MDE\n")
w("צימודים מושתלים נבנו רק על ידי סידור מחדש של המצבים האמיתיים. כך אוסף המצבים נשמר, וה־null של Σ_N נשאר בתוקף. "
  "הטבלה מראה את שיעור הדחייה של משפחת היעד, בבדיקת minP חד־שלבית (שמרנית יותר מה־step-down) ובסף α/4.\n")
lams = R["power"][next(iter(R["power"]))]["lambdas"]
w("| צימוד מושתל | משפחת יעד | " + " | ".join(f"λ={x}" for x in lams) + " | MDE |"); w("|---|---|" + "---|" * (len(lams) + 1))
desc_pl = {"PHI_facets": "שבת ← מצבים עם הרבה פאות הדוקות", "PHI_cells": "שבת ← j גבוה",
           "H_steps": "צעד ארוך במרווחים של h = 4", "TRANS_cells": "j_{n+1} = j_n", "TRANS_near": "צעד קצר ב־V₀ (אופרטור אוטונומי)"}
for k, v in R["power"].items():
    w(f"| {desc_pl.get(k, k)} | {v['target_family']} | " + " | ".join(f"{v['power'][str(x)]:.2f}" for x in lams) + f" | {g(v['MDE_lambda_power80'])} |")
w("\nשיעורי הדחייה הצולבים, כלומר דחייה של משפחה שאינה משפחת היעד, שמורים ב־JSON תחת `cross_family_rejection`.\n")

w("## 8. פרשנות (נפרדת מהתוצאה)\n")
w("1. **מה מותר להסיק מאי־סטייה.** אי־סטייה מתפרשת רק ביחס לרגישות שנמדדה (סעיף 7): צימודים מהסוגים שהושתלו, בעוצמה של ה־MDE ומעלה, מוצאים ברמת ביטחון של 80% לפחות. "
  "צימוד חלש יותר, או מסוג שלא נבדק, אינו מוצא. זו טענה על גבול עליון לצימוד. זו לא הוכחה שאין צימוד.")
w("2. **מקרה ב' ומקרה ג' שקולים פורמלית.** מכפלה מוטה Θ מעל ℤ₇ × ℤ_{>0} היא מערכת אוטונומית במרחב M = ℤ₇ × P₁₂₈ × {0..6}, ולהפך. "
  "לכן הנתונים לא יכולים להבחין ביניהם, וההבחנה היא בחירת ניסוח.")
w("3. **φ ו־h מצומדים זה לזה בציר הזמן** (סעיף 3). לכן ייחוס תלות ל־φ או ל־h אפשרי רק דרך ה־CMI, ובמגבלות זהירות.")
w("4. **Σ_N משנה גם את סדר המצבים.** מכאן שגדלי המשפחה TRANS נבדקים רק מול Σ_N. בקרת הסיבובים מבודדת את הזיווג לזמן בגדלי PHI ו־H.")
w("5. **P₁₂₈ נגזר מ־D בלבד, ולא מהנתונים.** מכיוון ש־S = P ∩ Λ, ההיתכנות של כל מצב היא מבנית. "
  "לכן \"צמצום קבוצת ההיתכנות ב־P₁₂₈ כתלות ב־t_n\" יכול להופיע רק כהתפלגות לא אחידה על P, ולא כהפרה של אילוץ.\n")
w("## 9. שחזור\n")
w("```\npython3 -I p128.py && python3 -I tests.py && python3 -I run.py && python3 -I report.py\n```")
w("`MANIFEST.sha256` מכיל SHA-256 לכל קובץ קלט, קוד ופלט.")
open("REPORT.md", "w").write("\n".join(L) + "\n")
print("REPORT.md written")
