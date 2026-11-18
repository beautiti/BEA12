"""Builds REPORT.md ONLY from the saved outputs: the question text (as asked) + the '>>' answer lines printed by each q* script.
No number is typed by hand here; every number in the report is copied from an output file produced by code."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = [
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
