# חקירה 8: צימוד הזמן t_n למצב (x_n, C_n) ב־S11

```
python3 -I tests.py    # unit tests + full enumeration of D (Phi/Psi/pi), about 30 s
python3 -I run.py      # all quantities, Sigma_N (999 seeded permutations) + 1,748 rotations, about 65 s
python3 -I report.py   # REPORT.md from outputs/results.json
sha256sum config.json lib.py tests.py run.py report.py outputs/* > MANIFEST.sha256
```

## הזנת P₁₂₈ ויחס הכיווץ
ב־`config.json`, תחת `P128`:
- `H_csv`: קובץ של 128 שורות `a_0,...,a_7,b`, שמשמעותן a·m ≤ b. ממנו מחושבים הפאות ההדוקות, ממד הפאה המינימלית, ו־|F₁₂₈| מול φ ו־h.
- `vertices_csv` (79 × 8), `edges_csv` (465 זוגות) ו־`state_to_vertex_rule` (כלל המיפוי ממצב לקודקוד): מהם מחושב מרחק הגרף בין מצבים עוקבים.
- `simplices_csv`: הטריאנגולציה של 2,915 סימפלקסים. הקובץ נטען, אבל הקוד עדיין לא משתמש בו.

את יחס הכיווץ מגדירים כך: `contraction_ratio` מקבל שם של נוסחה מתוך `lib.CONTRACTION_REGISTRY`.

שינוי בקונפיגורציה משנה את ה־SHA-256 שלה, וה־SHA החדש נרשם בדוח.
