# ייצוא ממוקד: ההרצות בפועל של v6, של ביקורת v5 (סעיף ח) ושל ההשוואה

**מה נכלל:** רק הפריטים שביקשת:
1. `investigation8_v6/REPORT.md`, ובו סעיף 5 (כלל השער).
2. `investigation8_v5_audit/AUDIT.md`, ובו סעיף ח (קוד 11), עם ההרצה בפועל שעליה הסעיף נשען.
3. `comparison_v6/COMPARISON.md` ו-`comparison_v6/LOG.md`.
4. הקודים והפלטים של v6, כל קוד מול הפלט שלו, עם טביעת אצבע (SHA-256, 16 תווים ראשונים), בתוספת קובץ התצורה והקבצים המוחלפים.

**הערה על המספר:** כשנכתב היומן של ההשוואה היו ב-v6 עשרה קודים (`common.py` ועוד 01–09). אחר כך נוסף `10_functional.py`, והוא כלול כאן. בסך הכול: 11 קבצי קוד.

## 1. הקודים והפלטים של v6: כולם הורצו בפועל על הקבצים שסיפקת

**הקלט לכל הקודים:** `investigation8_v4/out/01_states.csv` (sha `6cdd4f1179bb0552`), ‏`03_P128.json` (sha `f55c0a86d737f255`), ‏`05_state_geometry.json` (sha `a71e789a0625ea44`).
**הרצה:** `cd investigation8_v6/code && for s in 0[1-9]_*.py 10_*.py; do python3 $s; done`.

| # | קוד | sha הקוד | פלט | sha הפלט | מה מחושב |
|---|---|---|---|---|---|
| 0 | `common.py` | `30f2e2504d749862` | — | — | טעינה, כלי LP מדויקים (cdd-GMP), חלקי זמן, תתי-קטעים (ללא פלט) |
| 1 | `01_time.py` | `30370234868388e7` | `01_time.json` | `fabb2e2a91c1587a` | זהות הזמן, 22 מחלקות, 7 מעברים עם h ≥ 7 |
| 2 | `02_supports.py` | `83c079614f06b619` | `02_supports.json` | `62c1cbeaa3dd68fc` | תומכים, הדרות ופריטים בלעדיים, 9 תתי-קטעים |
| 3 | `03_separation_hulls.py` | `781edecc3cfc9946` | `03_separation_hulls.json` | `c50e64cd754247a1` | 63+31+3 חלוקות, הפרדה מדויקת עם סף לכל צד, הכלות |
| 4 | `04_cones.py` | `47f2e10feaecedcb` | `04_cones.json` | `e52564a80ad9dfa6` | קונוסים על 6 חלקי זמן |
| 5 | `05_theta.py` | `d4840dba089ca4ac` | `05_theta.json` | `2ffbccabf550e3c5` | הדרות Θ בהקשר (חלק, j_n) |
| 6 | `06_decision.py` | `7091f22bdcfa9f40` | `06_decision.json` | `b4e727a41f9c7bb9` | הכרעה מכנית: C |
| 7 | `07_pigeonhole.py` | `3af9a4c55d87d62c` | `07_pigeonhole.json` | `f5e3fbc272a64bf6` | כפייה מעוצמה: 307/307 |
| 8 | `08_gate.py` | `14dc987a3159037f` | `08_gate.json` | `65223bd380701c2e` | כלל השער: A |
| 9 | `09_fine_classes.py` | `3ca81e32e9a5cb67` | `09_fine_classes.json` | `be5d7a058cd96aaa` | 22 מחלקות, סף לכל צד: 4 קונוסים ו-2 הפרדות |
| 10 | `10_functional.py` | `9cd97c439c509a19` | `10_functional.json` | `dbaba1ace8b9b6e8` | האם המעבר הוא פונקציה במנות גסות: לא |

| קובץ נלווה | sha | תפקיד |
|---|---|---|
| `investigation8_v6/config_v6.json` | `e55daad742f09b03` | תצורת ההכרעה לפי ההחלטות שלך |
| `investigation8_v6/out/04_cones_22classes_descriptive.json` | `5aea57e04dcacc98` | קונוסים על 22 מחלקות (תיאורי, מהגרסה הקודמת של 04) |
| `investigation8_v6/code/superseded_05_theta_trans.py` | `cfb3383a75965a88` | **הוחלף.** העיצוב הקודם, עם חסמי מנייה |
| `investigation8_v6/out/superseded_02_supports_countingbounds.json` | `74310f6eb4f31885` | **הוחלף.** פלט או תצורה לפי חסמי מנייה, לא בהכרעה |
| `investigation8_v6/out/superseded_05_theta_trans_countingbounds.json` | `4345b6e48f566abb` | **הוחלף.** פלט או תצורה לפי חסמי מנייה, לא בהכרעה |
| `investigation8_v6/out/superseded_config_v6_countingbounds.json` | `5275a648e0ec4424` | **הוחלף.** פלט או תצורה לפי חסמי מנייה, לא בהכרעה |

## 2. ביקורת v5, סעיף ח: ההרצה בפועל של הקוד שלך

| הרצה | קוד (שלך) | sha | פלט ההרצה | sha | מול הפלט שסיפקת |
|---|---|---|---|---|---|
| קוד 11 | `investigation8_v5_audit/agent_code/11_cells_fibers_rho.py` | `a2f0c826defbf792` | `investigation8_v5_audit/rerun/out/11_cells_fibers_rho.json` | `67ca6a8adef04300` | **זהה בייט אחר בייט**; ‏336/336 ערכים |
| השוואה והכרעה | `investigation8_v5_audit/code/compare_rerun.py` (שלי) | `eae259e8942c062a` | `investigation8_v5_audit/out/compare_rerun.json` | `2dc8d7a746e82f26` | ‏07–14: ‏2,332/2,332 ערכים זהים; 495 גדלים, 0 חריגות עקביות, כלומר A |

**הקבצים של אצווה 4 (פלטים, לא קודים):** `batch4/01_states.csv` (sha `6cdd4f1179bb0552`) זהה בייט אחר בייט לקלט של v4. ‏`batch4/04_time_classes.json` (sha `0e5ee3134b23ded2`) זהה לעותק שב-`out/`.

## 3. ההשוואה (comparison_v6)

**מה הורץ בפועל:** רק `investigation8_v6/code/09_fine_classes.py` (שורה 9 בטבלה 1), שמשחזר באופן בלתי-תלוי את 4 הקונוסים ו-2 ההפרדות של המחקר האחר.
**מה לא הורץ:** הקוד `4_time_layer_v6.py` של המחקר האחר, כי הוא קורא את קובץ הנתונים הגולמי שלא נמסר. הוא נקרא במלואו. מה שנבדק בו:
- הפלט שלו (sha `372bcfd54a1fdfa5`) והתצורה (sha `c844ff9946146683`);
- השוואה בייט אחר בייט: 6 מתוך 9 הקבצים זהים ל-`geometric_study`.

## 4. הדוחות שבייצוא

| דוח | sha |
|---|---|
| `investigation8_v6/REPORT.md` | `8e3607d364695e9d` |
| `investigation8_v5_audit/AUDIT.md` | `bdc3edb57e854f65` |
| `comparison_v6/COMPARISON.md` | `f0c3026094d8277c` |
| `comparison_v6/LOG.md` | `27b455c3e59811e4` |
