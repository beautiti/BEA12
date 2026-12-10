# build_runs_ledger.py - ledger of every run actually executed in this work on the owner's files, with SHA-256 of code and outputs,
# and of every supplied code that was NOT run (with the reason). Output: exports/RUNS_LEDGER.md
import hashlib, os, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sh(p):
    p = os.path.join(R, p); return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16] if os.path.exists(p) else "—"
def same(a, b):
    a, b = os.path.join(R, a), os.path.join(R, b)
    return os.path.exists(a) and os.path.exists(b) and open(a, "rb").read() == open(b, "rb").read()
A = "investigation8_v5_audit/"
agent = [("05_permutations.py", ["05_permutations.npz"], "Σ_N: ‏999 תמורות, seed 20261121, במלא ובבלוקים", "זהה בייט אחר בייט"),
         ("07_facets_boundary.py", ["07_facets_boundary.json"], "פאות ושפה מול Σ_N", "120/120 ערכים זהים"),
         ("08_hulls_barycenter.py", ["08_hulls_barycenter.json"], "קליפות, בריצנטרים ואינרציה מול Σ_N", "192/192 (32 דקות; ההרצה הראשונה נעצרה על מגבלת זמן)"),
         ("09_steps_lags.py", ["09_steps_lags.json"], "צעדים, פיגורים, D1 מול Σ_N", "1,493/1,493"),
         ("10_skeleton.py", ["10_skeleton.json"], "מרחקי שלד מול Σ_N", "101/101"),
         ("11_cells_fibers_rho.py", ["11_cells_fibers_rho.json"], "תאי j, סיבים, ρ מול Σ_N", "336/336"),
         ("12_transition_operator.py", ["12_transition_operator.json"], "אופרטור מעבר ומרקוביות מול Σ_N", "45/45"),
         ("13_theta_caseB.py", ["13_theta_caseB.json"], "Θ (מקרה B) מול Σ_N", "20/20"),
         ("14_feedback_caseC.py", ["14_feedback_caseC.json"], "משוב (מקרה C) מול Σ_N", "25/25")]
L = ["# יומן ההרצות בפועל (Runs Ledger)", "",
     "**מה יש כאן:** כל הרצה שביצעתי בפועל על הקבצים שסיפקת, וכל קוד שסופק ולא הורץ, יחד עם הסיבה.",
     "- **טביעות אצבע:** SHA-256, 16 התווים הראשונים.",
     "- **המניפסט המלא** (194 קבצים): `master_synthesis/out/03_MANIFEST.json`.", "",
     "## א. הרצות של **הקוד שלך** (קודי v5 של הסוכן), ועל אותם קלטים", "",
     "**איפה:** `investigation8_v5_audit/rerun/`.",
     "**איך:** ההרצה נעשתה עם `OUT=rerun/out`, על אותם קלטים (`01_states.csv`, `03_P128.json`, `06_state_geometry.json`), שזהים בייט אחר בייט לקלטים של v4.",
     "**ההשוואה:** בוצעה גודל אחר גודל ב-`code/compare_rerun.py`, והתוצאה ב-`out/compare_rerun.json`.", "",
     "| # | קוד | sha הקוד | פלט ההרצה | sha הפלט | מה מחושב | מול הפלט שסיפקת |", "|---|---|---|---|---|---|---|"]
for i, (c, outs, what, res) in enumerate(agent, 1):
    for o in outs:
        L.append("| A%d | `%sagent_code/%s` | `%s` | `%srerun/out/%s` | `%s` | %s | %s%s |" % (i, A, c, sh(A + "agent_code/" + c) if os.path.exists(os.path.join(R, A + "agent_code/" + c)) else sh(A + "rerun/code/" + c), A, o, sh(A + "rerun/out/" + o), what, res,
                                                                       " ✔ זהה לקובץ שלך" if same(A + "rerun/out/" + o, A + "out/" + o) else ""))
L += ["", "**סיכום א':** קודים 07–14 הורצו כולם. **2,332 מתוך 2,332 ערכים זהים לפלטים שסיפקת.** ההכרעה שמחושבת מתוך ההרצה: 495 גדלים, 0 חריגות עקביות, כלומר **A** לפי המפרט המקורי (`out/compare_rerun.json`, sha `%s`)." % sh(A + "out/compare_rerun.json"),
      "", "**לא הורץ מתוך v5:**",
      "- **`15_decision.py`:** הלוגיקה שלו מומשה מחדש ב-`compare_rerun.py`, והתוצאה זהה לקובץ ההכרעה. הקוד עצמו לא הורץ.",
      "- **`02`, `03`, `06`:** זהים בייט אחר בייט, או בתוכן, לקודי v4, ולכן לא הורצו.",
      "- **`01`, `04`:** הקודים לא נמסרו. התקבלו רק הפלטים, והם זהים בייט אחר בייט.", "",
      "## ב. הרצות של **קוד שכתבתי** על הקבצים שסיפקת", "",
      "| # | קוד | sha הקוד | פלטים (sha) | מה מחושב | תוצאה מרכזית |", "|---|---|---|---|---|---|"]
mine = [
 ("investigation8_v5_audit/code/verify_nonaffinity.py", ["investigation8_v5_audit/out/verify_nonaffinity.json"], "אימות מידע הצ'אט על אי-אפיניות (V12/V13)", "נכון בעיקרו. טעות אחת (y של C = 2) ודיוק אחד בדרגה"),
 ("investigation8_v5_audit/code/compare_rerun.py", ["investigation8_v5_audit/out/compare_rerun.json"], "השוואת ההרצה העצמאית לפלטים שלך, וחישוב ההכרעה מחדש", "2,332/2,332; ‏A"),
 ("system_report/code/01_space.py", ["system_report/out/01_space.json"], "מנייה ממצה של D, ‏S, שכבות, תאים, סיבים", "כל המשפטים מתקיימים"),
 ("system_report/code/02_polytope.py", ["system_report/out/02_polytope.json", "system_report/out/02_vertex_facet_incidence.csv"], "P₁₂₈: חלות, גרף, טריאנגולציה, משפחות פאות, עידון צבעים", "Aut = {id}"),
 ("system_report/code/03_S_strata.py", ["system_report/out/03_S_strata.json"], "ריבוד כל S לפי סריג הפאות", "954 פאות נושאות; פנים = h*₇"),
 ("system_report/code/04_data.py", ["system_report/out/04_data.json", "system_report/out/04_fibres.csv", "system_report/out/04_state_facet_incidence.csv"], "שיכון S11, סיבים, מרחקים, גרפי מעבר", "1,749 שונים; 77 פאות"),
 ("system_report/code/05_findings.py", ["system_report/out/05_findings.json", "system_report/out/05_incidence_B.csv", "system_report/out/05_relation_G.csv"], "מטריצות B ו-G, ורישום הממצאים", "ΣB = tr G"),
] + [("investigation8_v6/code/%s" % c, ["investigation8_v6/out/%s" % o for o in outs], w, r) for c, outs, w, r in [
 ("01_time.py", ["01_time.json"], "זהות הזמן, 22 מחלקות, 7 מעברים עם h ≥ 7", "✔"),
 ("02_supports.py", ["02_supports.json"], "תומכים, הדרות ופריטים בלעדיים, 9 תתי-קטעים", "326 עקביים, כולם הדרות"),
 ("03_separation_hulls.py", ["03_separation_hulls.json"], "63+31+3 חלוקות, הפרדה מדויקת עם סף לכל צד, הכלות", "0 הפרדות מעל הסף"),
 ("04_cones.py", ["04_cones.json"], "קונוסים על 6 חלקים", "אין קונוס אמיתי מעל הסף"),
 ("05_theta.py", ["05_theta.json"], "הדרות Θ בהקשר (חלק, j_n)", "80 עקביות"),
 ("06_decision.py", ["06_decision.json"], "הכרעה מכנית", "C"),
 ("07_pigeonhole.py", ["07_pigeonhole.json"], "כפייה מעוצמה", "307/307 כפויות"),
 ("08_gate.py", ["08_gate.json"], "כלל השער", "A"),
 ("09_fine_classes.py", ["09_fine_classes.json"], "22 מחלקות, סף לכל צד", "4 קונוסים ו-2 הפרדות"),
 ("10_functional.py", ["10_functional.json"], "האם המעבר הוא פונקציה במנות גסות", "לא, בשום מנה")]] + [
 ("master_synthesis/code/01_verify_S11_claims.py", ["master_synthesis/out/01_verify_S11_claims.json"], "אימות כל מספר שמופיע בהנחיה למסמך המאסטר", "3 אי-התאמות (Σv, ‏d_M, ‏1.85)"),
 ("master_synthesis/code/02_ledger.py", ["master_synthesis/out/02_ledger.json"], "ספר הזהויות", "45/45"),
 ("master_synthesis/code/03_manifest.py", ["master_synthesis/out/03_MANIFEST.json"], "מניפסט SHA-256", "194 קבצים")]
for i, (c, outs, w, r) in enumerate(mine, 1):
    L.append("| B%d | `%s` | `%s` | %s | %s | %s |" % (i, c, sh(c), "<br>".join("`%s` `%s`" % (o, sh(o)) for o in outs), w, r))
L += ["", "**קודים משותפים ומוחלפים ב-v6:**",
      "- `investigation8_v6/code/common.py` (sha `%s`): טעינה וכלי LP מדויקים, ללא פלט משלו." % sh("investigation8_v6/code/common.py"),
      "- `config_v6.json` (sha `%s`)." % sh("investigation8_v6/config_v6.json"),
      "- `superseded_05_theta_trans.py` ו-`out/superseded_*`: העיצוב הקודם, עם חסמי מנייה. הוחלף ואינו חלק מההכרעה.",
      "- **שחזור של system_report:** קודי 01–05 הורצו שוב ב-2026-11-22, ו-10/10 הפלטים יצאו זהים בייט אחר בייט.", "",
      "## ג. קבצים שסיפקת **ולא הורצו** (והסיבה)", "",
      "| קבצים | סיבה | מה נעשה במקום |", "|---|---|---|",
      "| `geometric_study/1_hull_certificate.py`, `2_verify_certificate.py`, `3_space_identity.py`, `4_time_layer.py` | כולם קוראים את `R1/data/jspreadsheet.xlsx`, שלא נמסר. ‏(2 משתמש בו רק לשורת ה-sha, אבל דורש גם lrs ו-Normaliz, שלא מותקנים כאן) | קריאה מלאה. בדיקת טביעות אצבע ושרשרת משמורת. **התעודה אומתה בעקיפין:** הקודקודים זהים, ו-system_report שחזר כל ספירה ממצה |",
      "| `comparison_v6/other/4_time_layer_v6.py` | אותו קובץ נתונים חסר | קריאה מלאה. **4 הקונוסים ו-2 ההפרדות שוחזרו באופן בלתי-תלוי** (B, ‏`09_fine_classes`) |",
      "| `simplex_identity/hull_convS.py`, `space_identity_E2505_fragment.py` | נתונים חסרים, וקטע של קוד בלבד | התעודה שוחזרה מהתעודה הקיימת, בלי הרצה (sha `6138ff19…`) |",
      "| `investigation8_v4/code/01–18` (קודי v4) | לא הורצו מחדש. הפלטים שלהם (01, 03, 05) שימשו כקלט לכל העבודה, ואומתו מול `18_MANIFEST.json` ומול v5 (זהים) | ניתוח קוד מול פלט ב-`investigation8_v4/SUMMARY.md` |",
      "| `investigation8_v5_audit/agent_code/15_decision.py`, ‏02, ‏03, ‏06 | ראו סעיף א' | — |", ""]
open(os.path.join(R, "exports/RUNS_LEDGER.md"), "w").write("\n".join(L) + "\n")
print("ok", len(L))
