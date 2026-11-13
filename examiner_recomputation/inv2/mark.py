#!/usr/bin/env python3
"""mark checklist items: python3 -I mark.py <CHECKLIST.md> <status> <evidence> <id> [<id> ...]; then regenerate summary by script"""
import sys, re
from collections import Counter
p, status, evid, ids = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
t = open(p).read(); L = t.split("\n")
for i, l in enumerate(L):
    m = re.match(r"\| ((?:F\d+|M\d+|R\d+|Q)\.\d+) \|", l)
    if m and m.group(1) in ids:
        c = [x.strip() for x in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
        c[3] = status; c[4] = evid; L[i] = "| " + " | ".join(c) + " |"
t = "\n".join(L)
rows = [l for l in t.split("\n") if re.match(r"\| (F\d+|M\d+|R\d+|Q)\.\d+ \|", l)]
def st(l):
    c = [x.strip() for x in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    return next(s for s in ["✔", "◐", "✗", "⊘", "⇄", "?"] if s in c)
c = Counter(st(l) for l in rows)
d0 = t.index("## חלק ד")
t = t[:d0] + f"""## חלק ד: סיכום מספרי

הספירה נוצרת בסקריפט מתוך שורות הטבלאות.

| סטטוס | מספר פריטים |
|---|---|
| ✔ בוצע | {c.get('✔',0)} |
| ⇄ הוחלף, וההחלפה מצוינת בדוח | {c.get('⇄',0)} |
| ◐ חושב אבל לא עומד בכל התנאים | {c.get('◐',0)} |
| ✗ לא בוצע | {c.get('✗',0)} |
| ⊘ הושמט בגלל כלל מפורש | {c.get('⊘',0)} |
| ? מחכה להחלטה שלך | {c.get('?',0)} |

סך הכול: {len(rows)} פריטים. **פריטים פתוחים:** {c.get('◐',0)+c.get('✗',0)+c.get('?',0)}.
"""
open(p, "w").write(t); print(dict(c), len(rows))
