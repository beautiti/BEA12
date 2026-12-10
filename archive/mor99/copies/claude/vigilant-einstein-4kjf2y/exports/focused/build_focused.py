# build_focused.py - focused export: ONLY the items the owner listed (2026-11-22): investigation8_v6/REPORT.md (§5), investigation8_v5_audit/AUDIT.md (§ח),
# comparison_v6/COMPARISON.md, comparison_v6/LOG.md, and the v6 codes + outputs + config + superseded files, with the runs actually executed.
import os, hashlib, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); H = os.path.join(R, "exports/focused")
sha = lambda p: hashlib.sha256(open(os.path.join(R, p), "rb").read()).hexdigest()
v6 = [("common.py", None, "טעינה, כלי LP מדויקים (cdd-GMP), חלקי זמן, תתי-קטעים (ללא פלט)"),
      ("01_time.py", "01_time.json", "זהות הזמן, 22 מחלקות, 7 מעברים עם h ≥ 7"),
      ("02_supports.py", "02_supports.json", "תומכים, הדרות ופריטים בלעדיים, 9 תתי-קטעים"),
      ("03_separation_hulls.py", "03_separation_hulls.json", "63+31+3 חלוקות, הפרדה מדויקת עם סף לכל צד, הכלות"),
      ("04_cones.py", "04_cones.json", "קונוסים על 6 חלקי זמן"),
      ("05_theta.py", "05_theta.json", "הדרות Θ בהקשר (חלק, j_n)"),
      ("06_decision.py", "06_decision.json", "הכרעה מכנית: C"),
      ("07_pigeonhole.py", "07_pigeonhole.json", "כפייה מעוצמה: 307/307"),
      ("08_gate.py", "08_gate.json", "כלל השער: A"),
      ("09_fine_classes.py", "09_fine_classes.json", "22 מחלקות, סף לכל צד: 4 קונוסים ו-2 הפרדות"),
      ("10_functional.py", "10_functional.json", "האם המעבר הוא פונקציה במנות גסות: לא")]
L = ["# ייצוא ממוקד: ההרצות בפועל של v6, של ביקורת v5 (סעיף ח) ושל ההשוואה", "",
     "**מה נכלל:** רק הפריטים שביקשת:",
     "1. `investigation8_v6/REPORT.md`, ובו סעיף 5 (כלל השער).",
     "2. `investigation8_v5_audit/AUDIT.md`, ובו סעיף ח (קוד 11), עם ההרצה בפועל שעליה הסעיף נשען.",
     "3. `comparison_v6/COMPARISON.md` ו-`comparison_v6/LOG.md`.",
     "4. הקודים והפלטים של v6, כל קוד מול הפלט שלו, עם טביעת אצבע (SHA-256, 16 תווים ראשונים), בתוספת קובץ התצורה והקבצים המוחלפים.", "",
     "**הערה על המספר:** כשנכתב היומן של ההשוואה היו ב-v6 עשרה קודים (`common.py` ועוד 01–09). אחר כך נוסף `10_functional.py`, והוא כלול כאן. בסך הכול: 11 קבצי קוד.", "",
     "## 1. הקודים והפלטים של v6: כולם הורצו בפועל על הקבצים שסיפקת", "",
     "**הקלט לכל הקודים:** `investigation8_v4/out/01_states.csv` (sha `%s`), ‏`03_P128.json` (sha `%s`), ‏`05_state_geometry.json` (sha `%s`)." % (sha("investigation8_v4/out/01_states.csv")[:16], sha("investigation8_v4/out/03_P128.json")[:16], sha("investigation8_v4/out/05_state_geometry.json")[:16]),
     "**הרצה:** `cd investigation8_v6/code && for s in 0[1-9]_*.py 10_*.py; do python3 $s; done`.", "",
     "| # | קוד | sha הקוד | פלט | sha הפלט | מה מחושב |", "|---|---|---|---|---|---|"]
files = []
for i, (c, o, w) in enumerate(v6):
    cp = "investigation8_v6/code/" + c; files.append(cp)
    if o: op = "investigation8_v6/out/" + o; files.append(op)
    L.append("| %d | `%s` | `%s` | %s | %s | %s |" % (i, c, sha(cp)[:16], ("`%s`" % o) if o else "—", ("`%s`" % sha(op)[:16]) if o else "—", w))
L += ["", "| קובץ נלווה | sha | תפקיד |", "|---|---|---|",
      "| `investigation8_v6/config_v6.json` | `%s` | תצורת ההכרעה לפי ההחלטות שלך |" % sha("investigation8_v6/config_v6.json")[:16],
      "| `investigation8_v6/out/04_cones_22classes_descriptive.json` | `%s` | קונוסים על 22 מחלקות (תיאורי, מהגרסה הקודמת של 04) |" % sha("investigation8_v6/out/04_cones_22classes_descriptive.json")[:16],
      "| `investigation8_v6/code/superseded_05_theta_trans.py` | `%s` | **הוחלף.** העיצוב הקודם, עם חסמי מנייה |" % sha("investigation8_v6/code/superseded_05_theta_trans.py")[:16]]
for f in ["investigation8_v6/config_v6.json", "investigation8_v6/out/04_cones_22classes_descriptive.json", "investigation8_v6/code/superseded_05_theta_trans.py"]: files.append(f)
for f in sorted(os.listdir(os.path.join(R, "investigation8_v6/out"))):
    if f.startswith("superseded_"):
        p = "investigation8_v6/out/" + f; files.append(p); L.append("| `%s` | `%s` | **הוחלף.** פלט או תצורה לפי חסמי מנייה, לא בהכרעה |" % (p, sha(p)[:16]))
A = "investigation8_v5_audit/"
L += ["", "## 2. ביקורת v5, סעיף ח: ההרצה בפועל של הקוד שלך", "",
      "| הרצה | קוד (שלך) | sha | פלט ההרצה | sha | מול הפלט שסיפקת |", "|---|---|---|---|---|---|",
      "| קוד 11 | `%sagent_code/11_cells_fibers_rho.py` | `%s` | `%srerun/out/11_cells_fibers_rho.json` | `%s` | %s; ‏336/336 ערכים |" % (A, sha(A + "agent_code/11_cells_fibers_rho.py")[:16], A, sha(A + "rerun/out/11_cells_fibers_rho.json")[:16],
         "**זהה בייט אחר בייט**" if open(os.path.join(R, A + "rerun/out/11_cells_fibers_rho.json"), "rb").read() == open(os.path.join(R, A + "out/11_cells_fibers_rho.json"), "rb").read() else "זהה בערכים"),
      "| השוואה והכרעה | `%scode/compare_rerun.py` (שלי) | `%s` | `%sout/compare_rerun.json` | `%s` | ‏07–14: ‏2,332/2,332 ערכים זהים; 495 גדלים, 0 חריגות עקביות, כלומר A |" % (A, sha(A + "code/compare_rerun.py")[:16], A, sha(A + "out/compare_rerun.json")[:16]), ""]
files += [A + "agent_code/11_cells_fibers_rho.py", A + "rerun/out/11_cells_fibers_rho.json", A + "out/11_cells_fibers_rho.json", A + "code/compare_rerun.py", A + "out/compare_rerun.json", A + "batch4/01_states.csv", A + "batch4/04_time_classes.json"]
L += ["**הקבצים של אצווה 4 (פלטים, לא קודים):** `batch4/01_states.csv` (sha `%s`) זהה בייט אחר בייט לקלט של v4. ‏`batch4/04_time_classes.json` (sha `%s`) זהה לעותק שב-`out/`." % (sha(A + "batch4/01_states.csv")[:16], sha(A + "batch4/04_time_classes.json")[:16]), "",
      "## 3. ההשוואה (comparison_v6)", "",
      "**מה הורץ בפועל:** רק `investigation8_v6/code/09_fine_classes.py` (שורה 9 בטבלה 1), שמשחזר באופן בלתי-תלוי את 4 הקונוסים ו-2 ההפרדות של המחקר האחר.",
      "**מה לא הורץ:** הקוד `4_time_layer_v6.py` של המחקר האחר, כי הוא קורא את קובץ הנתונים הגולמי שלא נמסר. הוא נקרא במלואו. מה שנבדק בו:",
      "- הפלט שלו (sha `%s`) והתצורה (sha `%s`);" % (sha("comparison_v6/other/4_time_layer_v6.txt")[:16], sha("comparison_v6/other/config.json")[:16]),
      "- השוואה בייט אחר בייט: 6 מתוך 9 הקבצים זהים ל-`geometric_study`.", "",
      "## 4. הדוחות שבייצוא", "", "| דוח | sha |", "|---|---|"]
reps = ["investigation8_v6/REPORT.md", "investigation8_v5_audit/AUDIT.md", "comparison_v6/COMPARISON.md", "comparison_v6/LOG.md"]
for r in reps: L.append("| `%s` | `%s` |" % (r, sha(r)[:16]))
files += reps
open(os.path.join(H, "FOCUSED_RUNS.md"), "w").write("\n".join(L) + "\n")
open(os.path.join(H, "files.txt"), "w").write("\n".join(sorted(set(files))) + "\n")
print(len(set(files)))
