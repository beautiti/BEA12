#!/usr/bin/env python3
"""Render TOPOLOGY_REPORT.md from results.json (+ an exact pi_1 check per population).
pi_1 check: presentation of pi_1 of the 2-skeleton with a star spanning tree at a base vertex v
(needs every edge v-j); a triangle with exactly one non-trivial generator kills it (Tietze move).
If no generator survives, pi_1 = 1 (proof). If some survive, nothing is concluded."""
import io, itertools, json, os, subprocess
import numpy as np, pandas as pd

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
T = os.path.join(ROOT, "research_mapping", "topology")
R = json.load(open(os.path.join(T, "results.json")))
P = R["populations"]
d = pd.read_csv(io.BytesIO(subprocess.check_output(["git", "-C", ROOT, "show", R["source"]])))
X = np.sort(d[["Q", "W", "E", "R", "T", "y"]].values, 1)


def pi1_trivial(mask):
    sets = [tuple(map(int, r)) for r in X[mask]]
    V = sorted({v for S in sets for v in S})
    E = {e for S in sets for e in itertools.combinations(S, 2)}
    Tr = {t for S in sets for t in itertools.combinations(S, 3)}
    best = None
    for v in V:
        if not all(tuple(sorted((v, j))) in E for j in V if j != v):
            continue
        triv = {e for e in E if v in e}
        ch = True
        while ch:
            ch = False
            for t in Tr:
                unk = [e for e in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])) if e not in triv]
                if len(unk) == 1:
                    triv.add(unk[0]); ch = True
        left = len(E - triv)
        best = (v, left) if best is None or left < best[1] else best
        if left == 0:
            break
    return best


STATUS = {  # what the repository contained BEFORE this work (from the branch mapping)
    "S11": "נחקר ברפו: הומולוגיית מסלולים מכוונת (GLMY) של גרף הבסיס וגרף המשטרים (`upbeat-brown`, ‏`simplx`), ומבנה (s, C) ו-36Δ₇ (`festive-brown`, ‏`simplx`). **קומפלקס הרשומות, הומולוגיה פשוטה ודיאגרמות התמדה לא חושבו ברפו. הם מחושבים כאן לראשונה.**",
    "SEG": "נחקר ברפו **תיאורית בלבד**: פרמטרים, יחס המיזוג (`segments_checks`), גבולות מקטע (`blissful-gauss`) ואיבר הזמן (חקירה 8). **לא נחקר טופולוגית ברפו. הכול כאן מחושב לראשונה.**",
    "A": "נחקר ברפו כמכלול לגבי ציר הזמן (חקירה 8: מכפלה משופעת). **לא נחקר טופולוגית ברפו. הכול כאן מחושב לראשונה.**",
}


def fmt(x):
    return f"{x:,}" if isinstance(x, int) else (f"{x:.4g}" if isinstance(x, float) else str(x))


def section(key, title, status):
    v = P[key]
    rc, h, ps, ho = v["record_complex"], v["homology"], v["persistence"], v["higher_order"]
    mask = (d.segment == key).values if key.startswith("S") else np.ones(len(d), bool)
    p1 = pi1_trivial(mask)
    b = h["betti_by_prime"]["46337"]
    nz = [k for k in range(1, 6) if b[k] > 0]
    pi1_ok = p1 is not None and p1[1] == 0
    if pi1_ok and len(nz) == 1 and nz[0] >= 2 and h["same_betti_all_primes"]:
        htype = (f"**K ≃ ∨_{b[nz[0]]} S^{nz[0]}** (חיבור-טריז של {b[nz[0]]:,} ספירות ממד {nz[0]}), בתנאי שההומולוגיה השלמה חופשית. "
                 "מספרי בטי זהים מעל F_p לכל 46 הראשוניים p < 200 ומעל F₄₆₃₃₇ (`verification/adhoc_checks.json`), ולכן אין פיתול בראשוניים האלה. פיתול בראשוני גדול יותר לא נשלל")
    elif pi1_ok:
        htype = f"פשוט-קשר (π₁ = 1, הוכח), אבל ההומולוגיה מפוזרת על ממדים {nz}. **סוג ההומוטופיה לא נקבע מהאינווריאנטים האלה**"
    else:
        htype = "π₁ לא הוכרע בשיטה הזו. **סוג ההומוטופיה לא נקבע**"
    fib = v["fibres"]
    o = [f"### {title}\n", f"**מעמד ברפו לפני העבודה הזו:** {status}\n"]
    o.append("**1. המערכת הדיסקרטית-קומבינטורית.**")
    o.append(f"- רשומות: {v['rows']:,}, מתאריך {v['date_range'][0]} עד {v['date_range'][1]}. מצבים שונים: {v['distinct_states']:,}. קבוצות-6 שונות: {v['distinct_6sets']:,}.")
    o.append(f"- מרחבי המצבים: " + "; ".join(f"{s}: ‏N={f['N']}, K={f['K']}" for s, f in fib.items())
             + f". ‏|D| = {v['state_space_size']:,}, והכיסוי הוא {v['coverage_states']:.3g}.")
    if "merged_identity_K_eq_N" in v:
        m = v["merged_identity_K_eq_N"]
        o.append(f"- במקטעים שבהם K = N ({', '.join(m['segments'])}): ‏c ∈ A ב-{m['rows_with_c_in_A']} מתוך {m['rows']} רשומות. לכן המצבים שנצפו יושבים בתת-המרחב של קבוצות-7 עם איבר מסומן.")
    o.append("\n**2. זהות הסימפלקס הבודד.**")
    o.append(f"- כל מצב s = (Q−1, W−Q−1, …, N−y) יושב ב-(N−6)Δ₆ של המקטע שלו: {v['states_in_simplex_fibre']:,} מתוך {v['rows']:,}. ")
    o.append("- נקודות שריג בכל סיב: " + "; ".join(f"{s}: {n:,}" for s, n in v["lattice_points_per_fibre"].items()) + ".")
    o.append("- הזהות הגאומטרית: אי-תלות אפינית, קואורדינטות בריצנטריות s/t, והומאומורפיזם ל-D⁶. הפירוט ב-`s11_identity/IDENTITY_AND_CHARTS.md`, המלצה 4. כל רשומה היא גם 5-סימפלקס מופשט {Q,…,y} בקומפלקס הרשומות K.")
    o.append("\n**3. שלמות קומבינטורית של קומפלקס הרשומות K.**\n")
    o.append("| קריטריון | ערך |\n|---|---|")
    o.append(f"| סגירות לפאות (סימפלקס מופשט) | ✔ בבנייה (K הוא הסגור כלפי מטה של הרשומות) |")
    o.append(f"| טהור (כל הפאות העליונות בממד 5) | ✔. מספר הפאות העליונות: {rc['facets']:,} |")
    o.append(f"| f-וקטור (f₀…f₅) | {', '.join(fmt(x) for x in rc['f_vector'])} |")
    o.append(f"| שלמות שלד: הממד הגבוה ביותר k שבו כל (k+1)-תת-קבוצה קיימת | {rc['skeleton_complete_up_to_dim']} |")
    o.append(f"| כיסוי של תת-קבוצות בגודל k=1..6 | {', '.join(f'{x:.3g}' for x in rc['coverage_k_faces'])} |")
    o.append(f"| קשירות חזקה (גרף פאות-עליונות דרך פאות ממד 4) | {rc['strongly_connected_components']:,} רכיבים, {'✔' if rc['strongly_connected_components'] == 1 else '✘'} |")
    o.append(f"| פסאודו-יריעה (כל פאת ממד 4 לכל היותר 2 פאות עליונות, וקשירות חזקה) | פאות ממד 4 ביותר מ-2: {rc['ridges_in_ge3_facets']}. פאות שפה (בפאה עליונה אחת): {rc['ridges_in_1_facet']:,}. {'✔' if rc['ridges_in_ge3_facets'] == 0 and rc['strongly_connected_components'] == 1 else '✘'} |")
    o.append(f"| כיסוי של מרחב המצבים | {v['coverage_states']:.3g} |")
    o.append("\n**4. שקילות טופולוגית: אינווריאנטים.**")
    o.append(f"- מספרי בטי β₀…β₅ מעל F₂: {h['betti_by_prime']['2']}. זהים מעל כל השדות שנבדקו: {'כן' if h['same_betti_all_primes'] else '**לא, יש פיתול**'}.")
    o.append(f"- מאפיין אוילר: χ = {h['euler_characteristic']:,}. חושב פעמיים, מה-f-וקטור וממספרי בטי, עם אותה תוצאה.")
    o.append(f"- π₁: {'**טריוויאלי, הוכח**' if pi1_ok else 'לא הוכרע'} (בסיס {p1[0] if p1 else '—'}, נשארו {p1[1] if p1 else '—'} יוצרים אחרי סילוק טיצה).")
    o.append(f"- סוג הומוטופיה: {htype}.")
    o.append("\n**5. דיאגרמות התמדה.**")
    if "H0" in ps:
        o.append(f"- **(F1) סינון Vietoris–Rips** על {ps['points']:,} נקודות, במטריקה ‖x−x′‖₁. זו מטריקת הגרף של L(6, N−6). הסקאלה המרבית: r ≤ {ps['cap_for_H2']:g} ({ps.get('cap_applied', '')}).\n")
        o.append("| ממד | מספר מחלקות | חיות בסקאלה המרבית | התמדה מרבית | טווח לידה | טווח מוות |\n|---|---|---|---|---|---|")
        for k in ("H0", "H1", "H2"):
            q = ps[k]
            if q.get("n"):
                o.append(f"| {k} | {q['n']:,} | {q['n_infinite']} | {q['max_persistence']:g} | {q.get('birth_range')} | {q.get('death_range')} |")
        o.append(f"\nבדיקה צולבת של H₁ בין שתי ספריות: ‏ripser {ps['H1_cross_check_ripser_vs_gudhi'][0]:,}, ‏gudhi {ps['H1_cross_check_ripser_vs_gudhi'][1]:,}. הדיאגרמה: `diagrams/{key}_rips.png`")
    else:
        o.append(f"- (F1) {ps.get('note', '')}")
    tf = ps["time_filtration"]
    o.append("- **(F2) סינון לפי זמן הרשומות:** סימפלקס נכנס בעת הרשומה הראשונה שמכילה אותו. אלה מחלקות לפי ממד, בפורמט (מספר, אינסופיות, התמדה מרבית ברשומות): "
             + "; ".join(f"{k}: ({q.get('n')}, {q.get('n_infinite')}, {q.get('max_persistence')})" for k, q in tf.items() if q.get("n")) + ".")
    o.append("- **פירוש:** תיאור מדויק בלבד. במסגרת שאין בה מודל הסתברותי אין קריטריון מקובל להפרדה בין מחלקה ארוכה ל\"רעש\". ב-TDA סטטיסטי עושים זאת ברווחי סמך (Fasy et al., 2014), והם מחוץ למסגרת.")
    o.append("\n**6. קשרים מסדר גבוה (היפרגרף הרשומות).**")
    o.append(f"- היפרגרף אחיד מסדר 6: {ho['hyperedges']:,} היפר-צלעות, מהן {ho['distinct_hyperedges']:,} שונות.")
    o.append(f"- **הגרף הזוגי (2-section):** {ho['two_section_edges']:,} צלעות. שלם: {'כן' if ho['two_section_complete'] else 'לא'}. "
             + ("**כל זוג מספרים הופיע יחד, ולכן הגרף הזוגי חסר-מידע לגמרי, וכל המבנה נמצא בסדר גבוה יותר.**" if ho['two_section_complete'] else ""))
    o.append(f"- **סגירות סימפליציאלית** (Benson et al., 2018): ‏{ho['triangles_inside_a_record']:,} מתוך {ho['triangles_in_2_section']:,} המשולשים של הגרף הזוגי מופיעים בתוך רשומה, כלומר {ho['simplicial_closure_ratio']:.4f}.")
    o.append(f"- **כיסוי של תת-קבוצות בגודל k** (k = 1..6): {ho['k_subset_coverage']}. מספר הרשומות המרבי שחולקות תת-קבוצה כזו: {ho['k_subset_max_records']}.")
    o.append(f"- **מופעים של (מספר, Abc):** {ho['number_Abc_incidences_observed']:,} מתוך {ho['number_Abc_incidences_possible']:,}. ‏c ∈ A ב-{ho['c_in_A_rows']} רשומות.\n")
    return "\n".join(o)


DEF = open(os.path.join(T, "DEFINITIONS.md")).read()
out = ["# תיאור טופולוגי-קומבינטורי לכל אוכלוסייה בנפרד\n",
       f"מקור: `{R['source']}`, ‏sha256 `{R['sha256'][:16]}…`. קוד: `topology_per_population.py` ו-`render_report.py`. דטרמיניסטי בלבד.\n",
       "**מבנה:** פרק 0 הוא מתמטיקה בלבד: הגדרות שאינן תלויות בנתונים. פרקים א', ב' ו-ג' מחושבים כל אחד על האוכלוסייה שלו בלבד. אין ערבוב בין אוכלוסיות, ואין השוואות ביניהן.\n",
       DEF,
       "\n## ג. S11\n", section("S11", "S11", STATUS["S11"]),
       "\n## ב. S1–S10, כל מקטע בנפרד\n"]
for i in range(1, 11):
    s = f"S{i}"
    st = STATUS["SEG"] + (" **S2: 3 רשומות בלבד. החישובים פורמליים, אבל חסרי משמעות טופולוגית, ומסומנים כך.**" if s == "S2" else "")
    out.append(section(s, s, st))
if "A_full_4558" in P:
    out.append("\n## א. קובץ הרשומות המלא (4,558 רשומות, S1–S11)\n")
    out.append("**הגדרה מחייבת:** האוכלוסייה הזו היא **איחוד זר של סיבים** מעל שרשרת הזמן, כלומר מערכת מתחלפת (Liberzon, 2003). היא לא סימפלקס אחד. קומפלקס הרשומות מזהה את המספר v בכל המקטעים כאותו קודקוד, וזו הנחת מידול מוצהרת. המטריקה ‖x−x′‖₁ מוגדרת אחידות, כי התיבות L(6, N−6) מקוננות.\n")
    out.append(section("A_full_4558", "A", STATUS["A"]))
else:
    out.append("\n## א. קובץ הרשומות המלא\n\n**החישוב עדיין לא הושלם.**\n")
open(os.path.join(T, "TOPOLOGY_REPORT.md"), "w").write("\n".join(out) + "\n")
print("written")
