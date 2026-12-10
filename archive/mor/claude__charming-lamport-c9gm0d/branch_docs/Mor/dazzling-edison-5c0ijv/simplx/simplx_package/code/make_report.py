"""Builds REPORT.md ONLY from the saved outputs: the question text (as asked) + the '>>' answer lines printed by each q* script.
No number is typed by hand here; every number in the report is copied from an output file produced by code."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = [
    ("c00_assumptions", "למה 232 תצפיות מוחרגות מ־D? והאם יש הנחה סמויה? (כל ההנחות, מפורשות)"),
    ("q00_boundaries", "גבולות 11 המשטרים לפי הקריטריונים של מערכות"),
    ("q01_table", "מרחב הבסיס בכל משטר (הטבלה שלך, תא אחר תא)"),
    ("q02_union", "1. האם חייבים לחסום איחוד בין משטרים, מאחר שבכל משטר יש מרחב מצבים אחר ו־F: D → D מוגדרת על מרחב אחד?"),
    ("q03_time", "2. האם משתנה הזמן היחיד הוא w ∈ {שלישי, שבת}, והאם הוא קואורדינטה של D?"),
    ("q04_A1", "3. א1: האם D = Δ × [7] × W הוא מרחב הבסיס של S11, ונקודה p = (s, C, w)?"),
    ("q05_A2", "3. א2: האם אלה הקואורדינטות? מה הקואורדינטות של C ושל w?"),
    ("q06_A3", "3. א3: האם כך נראית f? שני ענפים? האם g = f_ש״ב ∘ f_ש׳ הוא שבוע ומשמש להשוואה לשבועי/חודשי/רבעוני/שנתי?"),
    ("q07_otherdays", "האם ראשון, שני, רביעי, חמישי ושישי מוחרגים ממרחב נקודות השריג בסימפלקס?"),
    ("q08_lattice", "לפיכך, מה המבנה הסריגי בסימפלקס על D?"),
    ("q09_closure", "האם C מייצגת סגירות דינמית של מרחב הנקודות בשריג הסימפלקס?"),
    ("c01_poly_V1_static", "קשרים פולינומיים/אפיניים ממעלה 1–7 ב־8 האיברים (s₀..s₅, C, w): סטטיים, W = {שלישי, שבת}"),
    ("c01_poly_V1_dynamic", "קשרי שימור Φ(p_(t+1)) − Φ(p_t) = k ממעלה 1–7 ב־8 האיברים, W = {שלישי, שבת}"),
    ("c01_poly_V2_static", "קשרים סטטיים ממעלה 1–7, w = יום בשבוע 0..6 (כל 1749 התצפיות)"),
    ("c01_poly_V2_dynamic", "קשרי שימור ממעלה 1–7, w = יום בשבוע 0..6 (כל 1749 התצפיות)"),
    ("c06_excess_check", "בדיקת כל קשר מועמד מ־c01: הפרכה מחוץ למדגם עם מדד חשיפה"),
    ("c02_modular", "שימור משקל ממושקל Σ w_i s_i ≡ k (mod m), w אינו כפולה של 1: לכל מודולוס m"),
    ("c03_promotion", "הוכחה או הפרכה: f היא Promotion, Rowmotion, או שיקוף אפיני המחולל מחזורים באורך קבוע"),
    ("c04_homomesy", "הוכחה או הפרכה: ממוצע g על כל מסלול של f שווה בדיוק לממוצע הגלובלי על Δ"),
    ("c05_criteria", "ארבעת הקריטריונים הפורמליים: אי־טריוויאליות והפרכתיות; קבוצת רמה ואי־קביעות; MDL; אינווריאנטיות קואורדינטות"),
]
L = ["# simplx: תשובות לשאלות, אחת־אחת", "",
     "הקובץ נוצר אוטומטית על ידי `code/make_report.py` מתוך הפלטים ב־`outputs/`. כל שורת תשובה היא שורת '>>' שהודפסה "
     "על ידי הקוד שבסוגריים, וכל מספר בה חושב בקוד הזה. החישוב המלא שמאחורי כל תשובה נמצא בקובץ הפלט שלה. "
     "גיבובי sha256 של הנתונים, הקוד והפלטים: `MANIFEST.sha256`.", ""]
for name, q in Q:
    txt = open(os.path.join(ROOT, "outputs", name + ".txt"), encoding="utf-8").read().splitlines()
    ans = [l[3:] for l in txt if l.startswith(">> ")]
    L += [f"## {q}", f"קוד: `code/{name}.py` · פלט: `outputs/{name}.txt`", ""]
    L += [f"- {a}" for a in ans] + [""]
open(os.path.join(ROOT, "REPORT.md"), "w", encoding="utf-8").write("\n".join(L))
print("REPORT.md written:", sum(1 for l in L if l.startswith("- ")), "answer lines from", len(Q), "outputs")
