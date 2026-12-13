# cocycle — סדרת B במלואה (maps3)

34 קבצים, הועתקו בית-בבית משני המאגרים. **לא שונה דבר.** הנתיבים המקוריים נשמרו תחת `cocycle/`.

## מקור כל קובץ

| כאן | מקור |
|---|---|
| `cocycle/maps3/out/items/B*.json` (15) | `Mor99` ענף `copies` : `titi2/angel33/limit/maps3/out/items/` |
| `cocycle/maps3/out/B/*.json` (12) | `Mor99` ענף `copies` : `titi2/angel33/limit/maps3/out/B/` |
| `cocycle/maps3/REPORT_maps3.md`, `ANSWERS_CHECKLIST.md`, `ACK.md`, `LOG.md` | `Mor99` ענף `copies` : `titi2/angel33/limit/maps3/` |
| `cocycle/maps3/code/b_maps.py` | `Mor99` ענף `titi2` : `angel33/limit/maps3/code/b_maps.py` |
| `cocycle/maps4/code/b_maps.py` | `Mor99` ענף `titi2` : `angel33/limit/maps4/code/b_maps.py` |
| `cocycle/BRIEF_maps3.md` | `Mor99` ענף `copies` : `titi2/angel33/BRIEF_maps3.md` |

## אימות SHA-256 מול ANSWERS_CHECKLIST.md

`check_complete.py` שה-CHECKLIST מצהיר שהוא מאמת **אינו קיים באף ענף**. האימות נעשה כאן ידנית:
**כל 15 הפריטים B7–B21 — SHA-256 תואם למוצהר.** אף קובץ לא הוחלף.

## המספור — אין פער

רשימה אחת של 21 מפות מ-`BRIEF_maps3.md`. פריטים 1–6 = `A1`–`A6`; פריטים 7–21 = `B7`–`B21`.
`B1`–`B6` אינם קיימים ואינם חסרים — הם A1–A6. סך הכל 41 פריטים: A1–A6, B7–B21, Q1–Q20.

## B7 — תנאי הקוקייקל

`b_maps.py` שורה 77 `# ---- B7 time monoid action`, התוצאה ב-`r['B7']` שורה 89:

```
'law tau_(a+b)=tau_a o tau_b': 'proved: (phi+a)+b = phi+(a+b) mod 7'
'composition_law_testable_triples_on_content': testable
```

הגדרת השלישיות, שורה 84:
`# composition law testable triples: n with (h_n=a, h_n+1=b) and some n' with h_n'=a+b and s_n' = s_n`

תוצאות מ-`out/B/B_S*.json`:

| משטר | tau_h(phi)=phi+h mod 7 | חוק ההרכבה בזמן | שלישיות ניתנות לבדיקה בסיב | תוכן |
|---|---|---|---|---|
| S1 | 169/169 | proved | 0 | undecidable: injective key |
| S2 | 2/2 | proved | 0 | undecidable: injective key |
| S3 | 520/520 | proved | 0 | D=1, נגד-דוגמה: key `(7, (3,2,10,0,8,2,0,7))`, pair1 `[8151,8152]`, pair2 `[8152,8201]` |
| S4 | 229/229 | proved | 0 | undecidable: injective key |
| S5 | 229/229 | proved | 0 | undecidable: injective key |
| S6 | 146/146 | proved | 0 | undecidable: injective key |
| S7 | 353/353 | proved | 0 | undecidable: injective key |
| S8 | 383/383 | proved | 0 | undecidable: injective key |
| S9 | 548/548 | proved | 0 | undecidable: injective key |
| S10 | 220/220 | proved | 0 | undecidable: injective key |
| S11 | 1748/1748 | proved | 0 | undecidable: injective key |

כלומר: תנאי הקוקייקל מוכח על הבסיס בכל 11 המשטרים, ועל הסיב אינו ניתן לבדיקה מהנתונים —
אפס שלישיות בכל 1,748 הצעדים, מהסיבה הרשומה `injective key`: כל זוג `(h_n, s_n)` מופיע פעם אחת בדיוק.
זו הסיבה ש-`F_7 = F_4 o F_3` (פריט 3.4) חזר `not applicable`.

## B16 — בין משטרים

פריט חוצה-משטרים, ולכן אין לו קובץ לכל משטר. `out/items/B16.json` + `out/B/B16_boundaries.json`,
ו-`REPORT_maps3.md` §3 שורות 450-473. מעמד: מוכח.

## מעמד 15 הפריטים לפי ANSWERS_CHECKLIST.md

B7 זמן מוכח / תוכן לא-ניתן-להכרעה · B8 מופרך · B9 מופרך · B10 מוכח · B11 מופרך · B12 מופרך ·
B13 מוכח · B14 לא · B15 מופרך · B16 מוכח · B17 מוכח · B18 מופרך · B19 מוכח · B20 מופרך ·
B21 זמן מוכח / תוכן מוכח-חלקית

## מה עדיין חסר

`code/a_maps.py` ו-`code/b_maps.py` אינם בענף `copies` תחת `maps3/code/` — שם יש רק
`report_maps3_template.txt`. הקוד קיים רק בענף `titi2`. `check_complete.py` אינו קיים בשום מקום.
