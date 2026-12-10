# ענף 2: כל הבדיקות, אחת אחת

## למה הדוחות הקודמים הציגו מעט בדיקות

**178 קבצים אינם 178 בדיקות.** הבדיקות יושבות ב־44 סקריפטים. כל סקריפט מריץ עשרות או מאות בדיקות, והפלטים שלו הם קבצים נוספים. שאר הקבצים הם נתונים, פלטים, כפילויות ומסמכים. הדוחות הקודמים פסקו על **משפחות** של בדיקות ועל הממצאים הבולטים, ולא על כל בדיקה בנפרד. **זה היה פער אמיתי, והקובץ הזה סוגר אותו.**

**השיטה:**
- כל בדיקה חולצה אוטומטית מהפלט שהסקריפט הפיק בפועל: שורות PASS ו־FAIL, ‏✓ ו־✗, שדות JSON, שורות פלט של T01–T19, ערכי p, ותאי csv.
- הפלטים שימשו אחרי הרצה חוזרת: הלוגים של table7 הופקו מחדש, ושאר הפלטים זהים בבתים.
- הפסיקה לכל בדיקה ניתנת לפי כללים שגזרתי מקריאת השורות, לכל מקור בנפרד. הקוד: `evidence_reruns/branch2_build_ledger.py`.
- הרשימה המלאה, שורה לכל בדיקה: `02_brave-brown_CHECK_LEDGER.csv`, וגם בנספח למטה.

**סה״כ: 2,287 בדיקות ברשימה.** שתי שורות ב־relations מייצגות סריקות של 399 מבחנים כל אחת. לכן מספר המבחנים הבודדים בפועל הוא **3,083**.

## השורה התחתונה

| | בדיקות | חלק |
|---|---|---|
| ✅ תקף (מרחב, נתונים, תיאור, חשבון, הפרכה נכונה) | 851 | 37% |
| ➖ בקרת עקביות (מימוש מול מימוש, קובץ מול קובץ) | 128 | 6% |
| 🟥 טאוטולוגיה, ארטיפקט של מיון, או מדד שתלוי בקידוד z | 534 | 23% |
| ⛔ פסול (הסתברותי, דגימה, סדר הפוך, משטרים מאוחדים, מוקלד, באג, שקרי) | 774 | 34% |

**מתוך ה־✅:** רק **126** בדיקות הן עובדה על הנתונים שאינה נובעת מההגדרות. 274 הן עובדות על המרחב, שאינן אומרות דבר על הנתונים. 331 הן תיאור בלי הכרעה, ו־59 הן הפרכות נכונות של טענות שהוגשו.

## מקרא

| קטגוריה | פסיקה | בדיקות | הסבר |
|---|---|---|---|
| V-SPACE | מרחב ✅ | 274 | עובדה על המרחב Δ/D, במנייה מלאה או משפט. תקף, אבל אינו ממצא על הנתונים |
| V-DATA | נתונים ✅ | 126 | עובדה על הנתונים שאינה נובעת מההגדרות. תקף |
| DESC | תיאור ✅ | 331 | תיאור (ספירה, מינימום, ממוצע). תקף כתיאור, בלי הכרעה |
| ARITH | חשבון ✅ | 61 | חשבון. תקף וטריוויאלי |
| CATCH | הפרכה נכונה ✅ | 59 | הפרכה נכונה של טענה שהוגשה (✗ שנמצא בצדק) |
| IMPL | עקביות ➖ | 128 | התאמה בין מימושים או זהות קבצים. בקרת עקביות, לא ממצא |
| TAUT | טאוטולוגיה 🟥 | 349 | טאוטולוגיה: נובע מהגדרת המרחב, מהמיון או מהשייכות ל־D. מוצג כממצא |
| SORT | מיון 🟥 | 34 | מתאם, PCA או דעיכה על Q..y ממוינים: מודד את אילוץ המיון (K5) |
| ENC | קידוד z 🟥 | 151 | מדד על z או rank, תלוי קידוד. מתאמי z ו־dz הם פונקציות של r₁ ו־r₂ (B11) |
| REV | סדר הפוך ⛔ | 26 | רץ על table7 בסדר זמן הפוך (K4) |
| STAT | הסתברותי ⛔ | 476 | הכרעה במבחן הסתברותי: p, χ², ‏F, ‏KS, ‏LR, ‏BIC, ‏Poisson, ‏Ljung–Box, ייחוס אחיד (K1, K2) |
| SAMPLE | דגימה ⛔ | 9 | דגימה במקום מנייה מלאה (K1) |
| POOL | משטרים מאוחדים ⛔ | 245 | חושב על 4,558 שורות כסדרה אחת, על פני משטרים שונים |
| HARD | מוקלד ⛔ | 2 | ערך מוקלד או צפי קבוע, לא חישוב |
| BUG | באג ⛔ | 2 | הבדיקה ריקה מתוכן או שגויה בקוד |
| FALSE | שקרי ⛔ | 14 | הטענה שקרית: נבדקה ונמצאה לא נכונה, או שהיא מופרכת על S11 |

## לפי מקור

| מקור | סה״כ | V-SPACE | V-DATA | DESC | ARITH | CATCH | IMPL | TAUT | SORT | ENC | REV | STAT | SAMPLE | POOL | HARD | BUG | FALSE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `math_structure.py` | 88 | 31 | 4 |  | 6 |  |  | 47 |  |  |  |  |  |  |  |  |  |
| `math_axioms.py` | 74 | 12 | 4 | 1 |  |  |  | 57 |  |  |  |  |  |  |  |  |  |
| `structure_log.py` | 84 | 2 | 9 | 6 | 2 |  | 6 | 53 | 3 |  |  |  |  |  |  |  | 3 |
| `recheck_table.py` | 45 |  |  |  |  |  | 45 |  |  |  |  |  |  |  |  |  |  |
| `verify_answers.py` | 47 | 5 | 1 | 1 |  | 1 | 2 | 5 |  | 31 | 1 |  |  |  |  |  |  |
| `verify_codec.py` | 70 |  |  |  | 22 |  | 43 |  |  |  |  |  | 4 |  | 1 |  |  |
| `constraints.py` | 60 |  | 2 |  | 5 |  |  | 48 |  |  |  |  |  |  | 1 |  | 4 |
| `filter_enum.py` | 21 | 8 | 5 |  |  |  |  |  |  |  | 8 |  |  |  |  |  |  |
| `answer4q.py` | 16 |  |  |  |  |  |  | 8 |  | 1 | 7 |  |  |  |  |  |  |
| `facts4q.py` | 13 |  |  |  |  |  |  | 3 |  | 4 | 6 |  |  |  |  |  |  |
| `why_329.py` | 9 |  |  |  |  |  |  | 3 |  | 2 | 4 |  |  |  |  |  |  |
| `chi_D.py` | 1 |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| `verify_structure.py` | 107 | 22 | 4 | 62 |  |  | 6 | 7 | 6 |  |  |  |  |  |  |  |  |
| `structure_tests.py` | 152 | 39 | 2 | 16 |  |  | 5 | 65 | 25 |  |  |  |  |  |  |  |  |
| `math_compute/compute_all.py` | 99 | 40 |  | 20 | 1 | 12 |  | 7 |  | 17 |  |  | 2 |  |  |  |  |
| `math_corrected/recompute_and_correct.py` | 33 | 6 |  |  | 2 | 23 |  |  |  |  |  |  | 2 |  |  |  |  |
| `signature/verify_signature.py` | 22 | 11 | 4 |  |  | 5 |  | 2 |  |  |  |  |  |  |  |  |  |
| `verify_claims/verify_formulas.py` | 15 | 5 | 8 |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  |
| `verify_claims/verify_s11_claims.py` | 35 |  |  | 23 |  | 2 |  | 3 |  | 5 |  | 2 |  |  |  |  |  |
| `blind_audit T01–T19` | 323 | 93 | 44 | 53 | 23 | 14 |  | 40 |  | 54 |  |  | 1 |  |  | 1 |  |
| `relations/relations_space.py` | 179 |  | 11 |  |  |  |  |  |  |  |  | 168 |  |  |  |  |  |
| `lattice_path/lattice_path.py` | 70 |  | 10 |  |  |  |  |  |  | 10 |  | 50 |  |  |  |  |  |
| `abc_clock/abc_periodicity.py` | 22 |  |  |  |  |  |  |  |  |  |  | 20 |  | 2 |  |  |  |
| `stage1_time/stage1_time_analysis.py` | 166 |  |  | 68 |  |  |  |  |  |  |  | 98 |  |  |  |  |  |
| `structural_breaks/structural_breaks.py` | 65 |  |  |  |  |  |  |  |  |  |  | 65 |  |  |  |  |  |
| `generator/analyze_generator.py` | 205 |  | 17 | 81 |  |  |  |  |  | 27 |  | 73 |  | 7 |  |  |  |
| `stage2_formal/stage2_colex_formal.py` | 22 |  |  |  |  |  | 21 |  |  |  |  |  |  |  |  | 1 |  |
| `full_4558/*lag*.csv` | 160 |  |  |  |  |  |  |  |  |  |  |  |  | 160 |  |  |  |
| `full_4558/*pearson*.csv` | 21 |  |  |  |  |  |  |  |  |  |  |  |  | 21 |  |  |  |
| `full_4558/*spearman*.csv` | 21 |  |  |  |  |  |  |  |  |  |  |  |  | 21 |  |  |  |
| `full_4558/time_trend*.csv` | 8 |  |  |  |  |  |  |  |  |  |  |  |  | 8 |  |  |  |
| `full_4558/*transition_rules_by_column.csv` | 7 |  |  |  |  |  |  |  |  |  |  |  |  | 7 |  |  |  |
| `full_4558/final_overall_transition_rules.csv` | 2 |  |  |  |  |  |  |  |  |  |  |  |  | 2 |  |  |  |
| `full_4558/overall_transition_rules_summary.csv` | 4 |  |  |  |  |  |  | 1 |  |  |  |  |  | 1 |  |  | 2 |
| `full_4558/*descriptive*.csv` | 7 |  |  |  |  |  |  |  |  |  |  |  |  | 7 |  |  |  |
| `full_4558/transition_regression_parameters.csv` | 3 |  |  |  |  |  |  |  |  |  |  |  |  | 3 |  |  |  |
| `full_4558/pasted_*.md` | 11 |  |  |  |  |  |  |  |  |  |  |  |  | 6 |  |  | 5 |
| **סה״כ** | **2,287** | **274** | **126** | **331** | **61** | **59** | **128** | **349** | **34** | **151** | **26** | **476** | **9** | **245** | **2** | **2** | **14** |

## מה עולה מהספירה

1. **‏table7 (W328): ‏787 בדיקות, וכמעט אין בהן ממצא על הנתונים.**
   - math_structure: מתוך 51 בדיקות "DATA", ‏47 נובעות מהעובדה שהשורות ממוינות ובתוך D.
   - math_axioms: ‏57 מתוך 74 הן טאוטולוגיות.
   - recheck_table: כל 45 הבדיקות הן חישוב חוזר של אותה טבלה.
   - structure_tests: ‏65 טאוטולוגיות על תת־קבוצות, ו־31 מדדים של המיון.
2. **"החוקים הנצפים" E2, ‏E4, ‏E6 ו־E7 נבדקו על W328 בלבד, ומופרים ב־S11** (6 שורות, T05). הם מסומנים PASS ב־structure_log וב־constraints, ולכן הם ברשימה כ־FALSE.
3. **‏ENC (151):** כל ה"המשכים" של שורה 329 עד 342 הם z+1. מתאמי z ו־dz הם פונקציות של r₁ ו־r₂.
4. **‏STAT (476, ובפועל 1,272 עם הסריקות):** ‏relations, ‏lattice_path, ‏abc_clock, ‏stage1_time, ‏structural_breaks, ו־generator. כל ההכרעות בהם הן ערכי p.
5. **‏POOL (245):** כל full_4558, ואלה מוצגים כ"חוקי מעבר".
6. **‏CATCH (59):** כאן נמצא הערך האמיתי של הענף. בדיקות שתפסו שגיאות: נפח, סטיית תקן, ‏C(13,6) מול C(14,6), ‏rank דואלי, מוביוס, אנטרופיות, ‏39−x, ‏Φ_Total על S11, ‏SIEVE.
7. **ממצאים אמיתיים על הנתונים (V-DATA, ‏126):** בעיקר ספירות של E1–E7 על S11 (T05), שייכות ל־D, אין כפילויות, שבירת סימטריית S₇, גבולות משטרים לפי הופעה ראשונה ואחרונה (generator), כללי ההפרדה לכל מקטע, השורה הלא ממוינת 1983-04-19 (T12), ו־M4 (ספירת תמורות).

## נספח: כל הבדיקות

### `math_structure.py` (88)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1 | 0-ENUM | \|Delta\| enumerated = 2,324,784 = C(37,6) = 2,324,784 | PASS | D | מרחב ✅ |
| 2 | 0-ENUM | gap map Delta->G: all images satisfy g0,g6>=0, g1..g5>=1, sum=36; injective (2,324,784 distinct images) | PASS | D | מרחב ✅ |
| 3 | 0-ENUM | \|G\| by stars-and-bars = C(31+6,6) = 2,324,784 = \|Delta\| => gap map is a bijection | PASS | D | מרחב ✅ |
| 4 | 0-ENUM | \|{b in {0,1}^37 : sum b = 6}\| = C(37,6) => incidence map is a bijection | PASS | D | מרחב ✅ |
| 5 | 0-ENUM | mirror x->38-x maps Delta into Delta (involution => bijection) | PASS | D | מרחב ✅ |
| 6 | 0-ENUM | D1.1: support of Q over Delta = [1,32] = [1,32]; N(v)=C(v-1,0)C(37-v,5) for all v | PASS | D | מרחב ✅ |
| 7 | 0-ENUM | D1.2: support of W over Delta = [2,33] = [2,33]; N(v)=C(v-1,1)C(37-v,4) for all v | PASS | D | מרחב ✅ |
| 8 | 0-ENUM | D1.3: support of E over Delta = [3,34] = [3,34]; N(v)=C(v-1,2)C(37-v,3) for all v | PASS | D | מרחב ✅ |
| 9 | 0-ENUM | D1.4: support of R over Delta = [4,35] = [4,35]; N(v)=C(v-1,3)C(37-v,2) for all v | PASS | D | מרחב ✅ |
| 10 | 0-ENUM | D1.5: support of T over Delta = [5,36] = [5,36]; N(v)=C(v-1,4)C(37-v,1) for all v | PASS | D | מרחב ✅ |
| 11 | 0-ENUM | D1.6: support of Y over Delta = [6,37] = [6,37]; N(v)=C(v-1,5)C(37-v,0) for all v | PASS | D | מרחב ✅ |
| 12 | 0-ENUM | D3.QW: over Delta W-Q in [1,32] = [1,32]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 13 | 0-ENUM | D3.QE: over Delta E-Q in [2,33] = [2,33]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 14 | 0-ENUM | D3.QR: over Delta R-Q in [3,34] = [3,34]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 15 | 0-ENUM | D3.QT: over Delta T-Q in [4,35] = [4,35]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 16 | 0-ENUM | D3.QY: over Delta Y-Q in [5,36] = [5,36]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 17 | 0-ENUM | D3.WE: over Delta E-W in [1,32] = [1,32]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 18 | 0-ENUM | D3.WR: over Delta R-W in [2,33] = [2,33]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 19 | 0-ENUM | D3.WT: over Delta T-W in [3,34] = [3,34]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 20 | 0-ENUM | D3.WY: over Delta Y-W in [4,35] = [4,35]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 21 | 0-ENUM | D3.ER: over Delta R-E in [1,32] = [1,32]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 22 | 0-ENUM | D3.ET: over Delta T-E in [2,33] = [2,33]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 23 | 0-ENUM | D3.EY: over Delta Y-E in [3,34] = [3,34]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 24 | 0-ENUM | D3.RT: over Delta T-R in [1,32] = [1,32]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 25 | 0-ENUM | D3.RY: over Delta Y-R in [2,33] = [2,33]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 26 | 0-ENUM | D3.TY: over Delta Y-T in [1,32] = [1,32]; support cells = 528 = 32*33/2 | PASS | D | מרחב ✅ |
| 27 | 0-ENUM | D11: row sum over Delta ranges [21,207] = [21,207]; symmetric N(s)=N(228-s) | PASS | D | מרחב ✅ |
| 28 | 0-ENUM | D10: #points of D with c in A, enumerated = 2,638,944 = 7*C(36,5) = 2,638,944; with 7 distinct = 13,634,544 | PASS | D | מרחב ✅ |
| 29 | 0-ENUM | D5: #points of D with c > Y, enumerated = 1 (only A={1..6}, c=7) | PASS | D | מרחב ✅ |
| 30 | 0-ENUM | D7: pos(c) <= c for all 16,273,488 points of D (enumerated) | PASS | D | מרחב ✅ |
| 31 | 0-ENUM | D6: c equals at most one element of A for all 16,273,488 points of D (enumerated) | PASS | D | מרחב ✅ |
| 32 | 1-COUNT | P3 removes log2(37/7) = 2.402098 bits | PASS | D | חשבון ✅ |
| 33 | 1-COUNT | D4 (distinct) removes log2(37^6/P(37,6)) = 0.616202 bits | PASS | D | חשבון ✅ |
| 34 | 1-COUNT | P2 (order) removes log2(6!) = 9.491853 bits | PASS | D | חשבון ✅ |
| 35 | 1-COUNT | total removed = 12.510153 bits/row; \|D\| = 16,273,488; \|D\|/\|Omega0\| = 1/5,833.53 | PASS | D | חשבון ✅ |
| 36 | 1-COUNT | column x value table: allowed cells = 6*32 = 192, forbidden = 222-192 = 30 | PASS | D | חשבון ✅ |
| 37 | 1-COUNT | (X_k, c) cells allowed = 32*7 = 224 for each k | PASS | D | חשבון ✅ |
| 38 | 2-DATA | P1: 1 <= Q..Y <= 37 for all 328 rows | PASS | W328 | נתונים ✅ |
| 39 | 2-DATA | P2: Q<W<E<R<T<Y for all 328 rows | PASS | W328 | נתונים ✅ |
| 40 | 2-DATA | P3: 1 <= ABC <= 7 for all 328 rows | PASS | W328 | נתונים ✅ |
| 41 | 2-DATA | data subset of D | PASS | W328 | נתונים ✅ |
| 42 | 2-DATA | D1.1: 1 <= Q <= 32 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 43 | 2-DATA | D1.2: 2 <= W <= 33 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 44 | 2-DATA | D1.3: 3 <= E <= 34 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 45 | 2-DATA | D1.4: 4 <= R <= 35 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 46 | 2-DATA | D1.5: 5 <= T <= 36 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 47 | 2-DATA | D1.6: 6 <= Y <= 37 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 48 | 2-DATA | D2: gap identity = 36 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 49 | 2-DATA | D3.QW: 1 <= W-Q <= 32 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 50 | 2-DATA | D3.QE: 2 <= E-Q <= 33 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 51 | 2-DATA | D3.QR: 3 <= R-Q <= 34 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 52 | 2-DATA | D3.QT: 4 <= T-Q <= 35 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 53 | 2-DATA | D3.QY: 5 <= Y-Q <= 36 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 54 | 2-DATA | D3.WE: 1 <= E-W <= 32 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 55 | 2-DATA | D3.WR: 2 <= R-W <= 33 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 56 | 2-DATA | D3.WT: 3 <= T-W <= 34 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 57 | 2-DATA | D3.WY: 4 <= Y-W <= 35 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 58 | 2-DATA | D3.ER: 1 <= R-E <= 32 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 59 | 2-DATA | D3.ET: 2 <= T-E <= 33 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 60 | 2-DATA | D3.EY: 3 <= Y-E <= 34 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 61 | 2-DATA | D3.RT: 1 <= T-R <= 32 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 62 | 2-DATA | D3.RY: 2 <= Y-R <= 33 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 63 | 2-DATA | D3.TY: 1 <= Y-T <= 32 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 64 | 2-DATA | D4: \|A\| = 6 distinct for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 65 | 2-DATA | D5: ABC <= Y for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 66 | 2-DATA | D6: \|{k: X_k = ABC}\| <= 1 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 67 | 2-DATA | D7: pos(ABC) <= ABC for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 68 | 2-DATA | D8: Q>7 => ABC<Q for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 69 | 2-DATA | D9: min(Q,ABC) <= 7 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 70 | 2-DATA | D10: #distinct(Q..Y,ABC) in {6,7} for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 71 | 2-DATA | D11: 21 <= Q+..+Y <= 207 for all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 72 | 2-DATA | mirror: 38-x of every row is in Delta | PASS | W328 | טאוטולוגיה 🟥 |
| 73 | 2-DATA | gap map: every row maps into G and back (round trip) | PASS | W328 | טאוטולוגיה 🟥 |
| 74 | 2-DATA | G1.1 Theorem A: Q_(r) < W_(r), r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 75 | 2-DATA | G2.1: #(Q<=t) >= #(W<=t), t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 76 | 2-DATA | G3.1: mean(W)-mean(Q) = 5.3232 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 77 | 2-DATA | G1.2 Theorem A: W_(r) < E_(r), r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 78 | 2-DATA | G2.2: #(W<=t) >= #(E<=t), t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 79 | 2-DATA | G3.2: mean(E)-mean(W) = 5.7165 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 80 | 2-DATA | G1.3 Theorem A: E_(r) < R_(r), r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 81 | 2-DATA | G2.3: #(E<=t) >= #(R<=t), t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 82 | 2-DATA | G3.3: mean(R)-mean(E) = 5.1159 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 83 | 2-DATA | G1.4 Theorem A: R_(r) < T_(r), r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 84 | 2-DATA | G2.4: #(R<=t) >= #(T<=t), t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 85 | 2-DATA | G3.4: mean(T)-mean(R) = 5.2287 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 86 | 2-DATA | G1.5 Theorem A: T_(r) < Y_(r), r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 87 | 2-DATA | G2.5: #(T<=t) >= #(Y<=t), t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 88 | 2-DATA | G3.5: mean(Y)-mean(T) = 5.4604 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |

### `math_axioms.py` (74)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 89 | G-SHAPE | Delta = lattice points of 6-simplex {g in Z^7: g>=0, sum g = 31} (affine image); 7 vertices = [(32, 33, 34, 35, 36, 37), (1, 33, 34, 35, 36, 37), (1, 2, 34, 35, 36, 37),  | PASS | D | מרחב ✅ |
| 90 | G-SHAPE | enumerated \|Delta\| = 2,324,784 = C(37,6) | PASS | D | מרחב ✅ |
| 91 | G-SHAPE | slack map Delta -> {g>=0, sum=31} is bijective (round trip on all points) | PASS | D | מרחב ✅ |
| 92 | G-SHAPE | bounded: Delta inside box [1,32]x[2,33]x...x[6,37]; every coordinate window has width 32 | PASS | D | מרחב ✅ |
| 93 | G-SHAPE | full structure D = Delta x {1..7}: 7 parallel layers, \|D\| = 16,273,488 | PASS | D | מרחב ✅ |
| 94 | AX1-ORDER | P1: 1 <= x_k <= 37, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 95 | AX1-ORDER | P2: x1<x2<...<x6 (strict order), all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 96 | AX1-ORDER | distinctness inside the point: \|{x1..x6}\| = 6, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 97 | AX1-ORDER | P3: 1 <= ABC <= 7, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 98 | AX1-ORDER | transitivity: x_i < x_j for all 15 pairs i<j, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 99 | AX1-ORDER | distinctness between points: 328 distinct points of D (observed, not implied by axioms) | PASS | W328 | נתונים ✅ |
| 100 | AX1-ORDER | every subset: Theorem A (rank chain) holds on all 53,628 two-row subsets | PASS | W328 | טאוטולוגיה 🟥 |
| 101 | AX1-ORDER | every subset: Theorem A holds on all 328 (n-1)-row subsets | PASS | W328 | טאוטולוגיה 🟥 |
| 102 | AX2-LOCAL | local window: x_(k-1)+1 <= x_k <= x_(k+1)-1 (x_0=0, x_7=38), all k, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 103 | AX2-LOCAL | local => global: 7 adjacent inequalities imply x_j - x_i >= j-i and k <= x_k <= 31+k (telescoping; exhaustive over Delta in G-SHAPE) | PASS | D | מרחב ✅ |
| 104 | AX2-LOCAL | local degrees of freedom (unit moves staying in Delta) per row: min 4, max 12 (max possible 12) | PASS | W328 | תיאור ✅ |
| 105 | AX2-LOCAL | every unit move from a data row that respects the local window stays in Delta (all rows, all k, both directions) | PASS | W328 | טאוטולוגיה 🟥 |
| 106 | AX3-NESTED | nesting identity: completions(prefix..x_k) = sum over admissible x_(k+1) of completions(prefix..x_(k+1)), all k, all x_k | PASS | D | מרחב ✅ |
| 107 | AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion | PASS | D | מרחב ✅ |
| 108 | AX3-NESTED | every row: nested chain \|Delta\| >= \|Delta(x1)\| >= ... >= \|Delta(x1..x6)\| = 1 (non-increasing, ends in exactly one point) | PASS | W328 | טאוטולוגיה 🟥 |
| 109 | AX3-NESTED | chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4 | PASS | W328 | טאוטולוגיה 🟥 |
| 110 | AX3-NESTED | every row: x_k lies in its nested window [x_(k-1)+1, 31+k] determined by the prefix | PASS | W328 | טאוטולוגיה 🟥 |
| 111 | AX3-NESTED | dataset nesting (Theorem A): Q_(r) < W_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 112 | AX3-NESTED | dataset nesting (Theorem A): W_(r) < E_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 113 | AX3-NESTED | dataset nesting (Theorem A): E_(r) < R_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 114 | AX3-NESTED | dataset nesting (Theorem A): R_(r) < T_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 115 | AX3-NESTED | dataset nesting (Theorem A): T_(r) < Y_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 116 | AX4-CONSERVE | conservation: (x1-1)+sum(x_(k+1)-x_k)+(37-x6) = 36, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 117 | AX4-CONSERVE | conservation: sum of slacks g' = 31, all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 118 | AX4-CONSERVE | conservation: \|A\| + \|complement\| = 6 + 31 = 37 and sum A + sum complement = 703, all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 119 | AX4-CONSERVE | negation mu(x)=38-x: mu(mu(A)) = A on all of Delta (involution) | PASS | D | מרחב ✅ |
| 120 | AX4-CONSERVE | negation maps every data row into Delta and reverses its gap vector | PASS | W328 | טאוטולוגיה 🟥 |
| 121 | AX4-CONSERVE | negation reflects the sum: sum(mu(A)) = 228 - sum(A), all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 122 | L1-ALGEBRA | H-representation Hx <= b (7 rows) holds for all 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 123 | L1-ALGEBRA | slack of row j of Hx<=b equals g'_j; slacks sum to 31 (one equality), all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 124 | L1-ALGEBRA | c-constraints: -c <= -1, c <= 7, all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 125 | L1-ALGEBRA | exactly 7 vertices; each is a lattice point of Delta; no data row is a vertex | PASS | D | מרחב ✅ |
| 126 | L2-WINDOWS | position window Q in [1,32] (width 32); observed [1,23] | PASS | W328 | טאוטולוגיה 🟥 |
| 127 | L2-WINDOWS | position window W in [2,33] (width 32); observed [2,28] | PASS | W328 | טאוטולוגיה 🟥 |
| 128 | L2-WINDOWS | position window E in [3,34] (width 32); observed [3,33] | PASS | W328 | טאוטולוגיה 🟥 |
| 129 | L2-WINDOWS | position window R in [4,35] (width 32); observed [6,35] | PASS | W328 | טאוטולוגיה 🟥 |
| 130 | L2-WINDOWS | position window T in [5,36] (width 32); observed [7,36] | PASS | W328 | טאוטולוגיה 🟥 |
| 131 | L2-WINDOWS | position window Y in [6,37] (width 32); observed [11,37] | PASS | W328 | טאוטולוגיה 🟥 |
| 132 | L2-WINDOWS | pair window W-Q in [1,32]; observed [1,21] | PASS | W328 | טאוטולוגיה 🟥 |
| 133 | L2-WINDOWS | pair window E-Q in [2,33]; observed [2,30] | PASS | W328 | טאוטולוגיה 🟥 |
| 134 | L2-WINDOWS | pair window R-Q in [3,34]; observed [3,32] | PASS | W328 | טאוטולוגיה 🟥 |
| 135 | L2-WINDOWS | pair window T-Q in [4,35]; observed [6,35] | PASS | W328 | טאוטולוגיה 🟥 |
| 136 | L2-WINDOWS | pair window Y-Q in [5,36]; observed [7,36] | PASS | W328 | טאוטולוגיה 🟥 |
| 137 | L2-WINDOWS | pair window E-W in [1,32]; observed [1,22] | PASS | W328 | טאוטולוגיה 🟥 |
| 138 | L2-WINDOWS | pair window R-W in [2,33]; observed [2,29] | PASS | W328 | טאוטולוגיה 🟥 |
| 139 | L2-WINDOWS | pair window T-W in [3,34]; observed [3,32] | PASS | W328 | טאוטולוגיה 🟥 |
| 140 | L2-WINDOWS | pair window Y-W in [4,35]; observed [5,35] | PASS | W328 | טאוטולוגיה 🟥 |
| 141 | L2-WINDOWS | pair window R-E in [1,32]; observed [1,23] | PASS | W328 | טאוטולוגיה 🟥 |
| 142 | L2-WINDOWS | pair window T-E in [2,33]; observed [2,28] | PASS | W328 | טאוטולוגיה 🟥 |
| 143 | L2-WINDOWS | pair window Y-E in [3,34]; observed [3,31] | PASS | W328 | טאוטולוגיה 🟥 |
| 144 | L2-WINDOWS | pair window T-R in [1,32]; observed [1,25] | PASS | W328 | טאוטולוגיה 🟥 |
| 145 | L2-WINDOWS | pair window Y-R in [2,33]; observed [2,29] | PASS | W328 | טאוטולוגיה 🟥 |
| 146 | L2-WINDOWS | pair window Y-T in [1,32]; observed [1,21] | PASS | W328 | טאוטולוגיה 🟥 |
| 147 | L2-WINDOWS | sum window [21,207]; observed [41,182] | PASS | W328 | טאוטולוגיה 🟥 |
| 148 | L2-WINDOWS | range window Y-Q in [5,36]; observed [7,36] | PASS | W328 | טאוטולוגיה 🟥 |
| 149 | L2-WINDOWS | ABC window [1,7]; S1=min(Q,ABC) in [1,7], all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 150 | L3-BREAK | shape symmetry: all 5040 permutations of the 7 slacks map every data row into Delta (S7 preserves g>=0, sum=31) | PASS | W328 | טאוטולוגיה 🟥 |
| 151 | L3-BREAK | data breaks S7: permutations with sigma(data)=data: 1 (identity only) | PASS | W328 | נתונים ✅ |
| 152 | L3-BREAK | ABC breaks every non-identity symmetry of the shape: relation [c in A] preserved by 0 of 5039 non-identity sigma | PASS | W328 | נתונים ✅ |
| 153 | L3-BREAK | logical break of c<=Y: the implication fails at exactly one point of D: ((1,2,3,4,5,6),7) | PASS | D | מרחב ✅ |
| 154 | L3-BREAK | the break point is absent from the data | PASS | W328 | נתונים ✅ |
| 155 | L3-BREAK | asymmetric law pos(ABC) <= ABC holds on all rows; its mirror image pos(ABC) >= 8-ABC fails on some row | PASS | W328 | טאוטולוגיה 🟥 |
| 156 | L4-UNIQUE | combinatorial number system: rank(A)=sum C(x_k-1,k) is a bijection Delta -> [0,2,324,783] (enumerated: 2,324,784 distinct, max 2,324,783) | PASS | D | מרחב ✅ |
| 157 | L4-UNIQUE | every data row has a unique rank; 328 distinct ranks for 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 158 | L4-UNIQUE | unique decomposition into slacks: from_slack(slack(A)) = A, all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 159 | L4-UNIQUE | unique decomposition into incidence vector: positions of ones = A, all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 160 | L4-UNIQUE | unique decomposition of a point of D: (A,c) <-> (rank(A), c) <-> 7*rank(A)+(c-1) in [0, \|D\|-1], all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 161 | L4-UNIQUE | merged row S plus pos(ABC) determine (A,c) uniquely, all rows | PASS | W328 | טאוטולוגיה 🟥 |
| 162 | L4-UNIQUE | D = disjoint union of 7 layers Delta x {c}; data rows per layer sum to 328 | PASS | W328 | טאוטולוגיה 🟥 |

### `structure_log.py` (84)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 163 | 1-STRUCTURE | n = 328 rows | PASS | W328 | תיאור ✅ |
| 164 | 1-STRUCTURE | every row has 7 integer fields | PASS | W328 | עקביות ➖ |
| 165 | 1-STRUCTURE | second CSV identical value-by-value after column reorder | PASS | W328 | עקביות ➖ |
| 166 | 1-STRUCTURE | every row lies in D = Delta x {1..7} | PASS | W328 | נתונים ✅ |
| 167 | 1-STRUCTURE | \|Delta\| = C(37,6) = 2,324,784 | PASS | W328 | מרחב ✅ |
| 168 | 1-STRUCTURE | \|D\| = 7*C(37,6) = 16,273,488 | PASS | W328 | מרחב ✅ |
| 169 | 1-STRUCTURE | all 328 points distinct (7 columns) | PASS | W328 | נתונים ✅ |
| 170 | 1-STRUCTURE | all 328 six-sets distinct | PASS | W328 | נתונים ✅ |
| 171 | 1-STRUCTURE | block A has exactly 6 distinct values per row | PASS | W328 | טאוטולוגיה 🟥 |
| 172 | 1-STRUCTURE | number of distinct values per row in {6,7}: 6->57 rows, 7->271 rows | PASS | W328 | תיאור ✅ |
| 173 | 1-STRUCTURE | all 37 values 1..37 occur in block A | PASS | W328 | תיאור ✅ |
| 174 | 1-STRUCTURE | all 7 values 1..7 occur in ABC | PASS | W328 | תיאור ✅ |
| 175 | 1-STRUCTURE | C1.xlsx Data sheet identical (from facts.json) | PASS | W328 | עקביות ➖ |
| 176 | 1-STRUCTURE | order_statistics_7.xlsx sheet identical (from facts.json) | PASS | W328 | עקביות ➖ |
| 177 | 1-STRUCTURE | two implementations agreed in verify_structure.py | PASS | W328 | עקביות ➖ |
| 178 | 1-STRUCTURE | Excel formula checks in C1.xlsx = 173/173 | PASS | W328 | עקביות ➖ |
| 179 | 2-CONSTRAINTS | P1: 1 <= Q..Y <= 37 in 328/328 rows | PASS | W328 | נתונים ✅ |
| 180 | 2-CONSTRAINTS | P2: Q<W<E<R<T<Y in 328/328 rows | PASS | W328 | נתונים ✅ |
| 181 | 2-CONSTRAINTS | P3: 1 <= ABC <= 7 in 328/328 rows | PASS | W328 | נתונים ✅ |
| 182 | 2-CONSTRAINTS | D1.1: 1 <= Q <= 32; observed 1..23 | PASS | W328 | טאוטולוגיה 🟥 |
| 183 | 2-CONSTRAINTS | D1.2: 2 <= W <= 33; observed 2..28 | PASS | W328 | טאוטולוגיה 🟥 |
| 184 | 2-CONSTRAINTS | D1.3: 3 <= E <= 34; observed 3..33 | PASS | W328 | טאוטולוגיה 🟥 |
| 185 | 2-CONSTRAINTS | D1.4: 4 <= R <= 35; observed 6..35 | PASS | W328 | טאוטולוגיה 🟥 |
| 186 | 2-CONSTRAINTS | D1.5: 5 <= T <= 36; observed 7..36 | PASS | W328 | טאוטולוגיה 🟥 |
| 187 | 2-CONSTRAINTS | D1.6: 6 <= Y <= 37; observed 11..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 188 | 2-CONSTRAINTS | D2: (Q-1)+sum inner gaps+(37-Y) = 36 in 328/328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 189 | 2-CONSTRAINTS | D3.QW: W-Q >= 1; min 1, max 21, tight rows 53 | PASS | W328 | טאוטולוגיה 🟥 |
| 190 | 2-CONSTRAINTS | D3.QE: E-Q >= 2; min 2, max 30, tight rows 7 | PASS | W328 | טאוטולוגיה 🟥 |
| 191 | 2-CONSTRAINTS | D3.QR: R-Q >= 3; min 3, max 32, tight rows 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 192 | 2-CONSTRAINTS | D3.QT: T-Q >= 4; min 6, max 35, tight rows 0 | PASS | W328 | טאוטולוגיה 🟥 |
| 193 | 2-CONSTRAINTS | D3.QY: Y-Q >= 5; min 7, max 36, tight rows 0 | PASS | W328 | טאוטולוגיה 🟥 |
| 194 | 2-CONSTRAINTS | D3.WE: E-W >= 1; min 1, max 22, tight rows 44 | PASS | W328 | טאוטולוגיה 🟥 |
| 195 | 2-CONSTRAINTS | D3.WR: R-W >= 2; min 2, max 29, tight rows 4 | PASS | W328 | טאוטולוגיה 🟥 |
| 196 | 2-CONSTRAINTS | D3.WT: T-W >= 3; min 3, max 32, tight rows 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 197 | 2-CONSTRAINTS | D3.WY: Y-W >= 4; min 5, max 35, tight rows 0 | PASS | W328 | טאוטולוגיה 🟥 |
| 198 | 2-CONSTRAINTS | D3.ER: R-E >= 1; min 1, max 23, tight rows 65 | PASS | W328 | טאוטולוגיה 🟥 |
| 199 | 2-CONSTRAINTS | D3.ET: T-E >= 2; min 2, max 28, tight rows 10 | PASS | W328 | טאוטולוגיה 🟥 |
| 200 | 2-CONSTRAINTS | D3.EY: Y-E >= 3; min 3, max 31, tight rows 2 | PASS | W328 | טאוטולוגיה 🟥 |
| 201 | 2-CONSTRAINTS | D3.RT: T-R >= 1; min 1, max 25, tight rows 65 | PASS | W328 | טאוטולוגיה 🟥 |
| 202 | 2-CONSTRAINTS | D3.RY: Y-R >= 2; min 2, max 29, tight rows 10 | PASS | W328 | טאוטולוגיה 🟥 |
| 203 | 2-CONSTRAINTS | D3.TY: Y-T >= 1; min 1, max 21, tight rows 55 | PASS | W328 | טאוטולוגיה 🟥 |
| 204 | 2-CONSTRAINTS | D4: 6 distinct values in block A, 328/328 | PASS | W328 | טאוטולוגיה 🟥 |
| 205 | 2-CONSTRAINTS | D5: ABC <= Y in 328/328; min(Y-ABC) = 6 | PASS | W328 | טאוטולוגיה 🟥 |
| 206 | 2-CONSTRAINTS | D6: ABC equals at most one of Q..Y; ties in 57 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 207 | 2-CONSTRAINTS | D7: pos(ABC) <= ABC in 328/328; equality in 53 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 208 | 2-CONSTRAINTS | D8: Q>7 => ABC<Q; active in 92 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 209 | 2-CONSTRAINTS | D9: S1 = min(Q,ABC) <= 7 in 328/328 | PASS | W328 | טאוטולוגיה 🟥 |
| 210 | 2-CONSTRAINTS | D11: 21 <= row sum <= 207; observed 41..182 | PASS | W328 | טאוטולוגיה 🟥 |
| 211 | 2-CONSTRAINTS | G1.1 (Theorem A): Q_(r) < W_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 212 | 2-CONSTRAINTS | G2.1: #(Q<=t) >= #(W<=t) for t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 213 | 2-CONSTRAINTS | G3.1: mean(W)-mean(Q) = 5.3232 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 214 | 2-CONSTRAINTS | G1.2 (Theorem A): W_(r) < E_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 215 | 2-CONSTRAINTS | G2.2: #(W<=t) >= #(E<=t) for t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 216 | 2-CONSTRAINTS | G3.2: mean(E)-mean(W) = 5.7165 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 217 | 2-CONSTRAINTS | G1.3 (Theorem A): E_(r) < R_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 218 | 2-CONSTRAINTS | G2.3: #(E<=t) >= #(R<=t) for t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 219 | 2-CONSTRAINTS | G3.3: mean(R)-mean(E) = 5.1159 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 220 | 2-CONSTRAINTS | G1.4 (Theorem A): R_(r) < T_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 221 | 2-CONSTRAINTS | G2.4: #(R<=t) >= #(T<=t) for t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 222 | 2-CONSTRAINTS | G3.4: mean(T)-mean(R) = 5.2287 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 223 | 2-CONSTRAINTS | G1.5 (Theorem A): T_(r) < Y_(r) for r=1..328 | PASS | W328 | טאוטולוגיה 🟥 |
| 224 | 2-CONSTRAINTS | G2.5: #(T<=t) >= #(Y<=t) for t=1..37 | PASS | W328 | טאוטולוגיה 🟥 |
| 225 | 2-CONSTRAINTS | G3.5: mean(Y)-mean(T) = 5.4604 >= 1 | PASS | W328 | טאוטולוגיה 🟥 |
| 226 | 2-CONSTRAINTS | bits removed per row by P1-P3 = 12.510 | PASS | W328 | חשבון ✅ |
| 227 | 2-CONSTRAINTS | log2(6!) = 9.492 bits removed by ordering | PASS | W328 | חשבון ✅ |
| 228 | 2-CONSTRAINTS | entropy Q = 3.7756 bits < bound 5.000 | PASS | W328 | טאוטולוגיה 🟥 |
| 229 | 2-CONSTRAINTS | entropy W = 4.4421 bits < bound 5.000 | PASS | W328 | טאוטולוגיה 🟥 |
| 230 | 2-CONSTRAINTS | entropy E = 4.6081 bits < bound 5.000 | PASS | W328 | טאוטולוגיה 🟥 |
| 231 | 2-CONSTRAINTS | entropy R = 4.5167 bits < bound 5.000 | PASS | W328 | טאוטולוגיה 🟥 |
| 232 | 2-CONSTRAINTS | entropy T = 4.3421 bits < bound 5.000 | PASS | W328 | טאוטולוגיה 🟥 |
| 233 | 2-CONSTRAINTS | entropy Y = 3.6690 bits < bound 5.000 | PASS | W328 | טאוטולוגיה 🟥 |
| 234 | 2-CONSTRAINTS | entropy ABC = 2.7899 bits < bound 2.807 | PASS | W328 | טאוטולוגיה 🟥 |
| 235 | 2-CONSTRAINTS | P1-P3 and G1 hold in every one of 342 deletion subsets | PASS | W328 | טאוטולוגיה 🟥 |
| 236 | 3-RULES | A3: 15/15 Pearson correlations within Q..Y positive | PASS | W328 | מיון 🟥 |
| 237 | 3-RULES | A3: correlations decrease with column distance (each row of matrix) | PASS | W328 | מיון 🟥 |
| 238 | 3-RULES | A3 survives 342 deletions (from tests.json): decay LOO 328/328, blocks 10/10 | PASS | W328 | מיון 🟥 |
| 239 | 3-RULES | A4: max \|r(ABC, Q..Y)\| = 0.0535 | PASS | W328 | תיאור ✅ |
| 240 | 3-RULES | A4 NOT structure: sign flips under deletion in 4/6 ABC pairs | PASS | W328 | תיאור ✅ |
| 241 | 3-RULES | E1 (observed, not derivable): no duplicate rows | PASS | W328 | נתונים ✅ |
| 242 | 3-RULES | E2 (observed, not derivable): ABC never equals R, T or Y [מופר ב־S11: T05] | PASS | W328 | שקרי ⛔ |
| 243 | 3-RULES | E3 (observed, not derivable): pos(ABC) <= 4 | PASS | W328 | נתונים ✅ |
| 244 | 3-RULES | E4 (observed, not derivable): Q <= 23 [מופר ב־S11: T05] | PASS | W328 | שקרי ⛔ |
| 245 | 3-RULES | E5 (observed, not derivable): Y >= 11 | PASS | W328 | נתונים ✅ |
| 246 | 3-RULES | E7 (observed, not derivable): row sum within 41..182 [מופר ב־S11: T05] | PASS | W328 | שקרי ⛔ |

### `recheck_table.py` (45)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 247 | D1.1 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 67, [4, 7, 10, 16, 17, 20], 342, 342) recomputed=(328, 0, 67, [4, 7, 10, 16, 17, 20], 342, 342) | PASS | W328 | עקביות ➖ |
| 248 | D1.2 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 10, [16, 63, 89, 91, 128, 176], 342, 342) recomputed=(328, 0, 10, [16, 63, 89, 91, 128, 176], 342, 342) | PASS | W328 | עקביות ➖ |
| 249 | D1.3 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 1, [291], 342, 338) recomputed=(328, 0, 1, [291], 342, 338) | PASS | W328 | עקביות ➖ |
| 250 | D1.4 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 2, [127, 151], 342, 340) recomputed=(328, 0, 2, [127, 151], 342, 340) | PASS | W328 | עקביות ➖ |
| 251 | D1.5 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 5, [104, 127, 151, 177, 216], 342, 342) recomputed=(328, 0, 5, [104, 127, 151, 177, 216], 342, 342) | PASS | W328 | עקביות ➖ |
| 252 | D1.6 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 50, [1, 7, 11, 32, 33, 34], 342, 342) recomputed=(328, 0, 50, [1, 7, 11, 32, 33, 34], 342, 342) | PASS | W328 | עקביות ➖ |
| 253 | D2 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 328, [1, 2, 3, 4, 5, 6], 342, 342) recomputed=(328, 0, 328, [1, 2, 3, 4, 5, 6], 342, 342) | PASS | W328 | עקביות ➖ |
| 254 | D3.QW | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 53, [3, 6, 16, 19, 29, 30], 342, 342) recomputed=(328, 0, 53, [3, 6, 16, 19, 29, 30], 342, 342) | PASS | W328 | עקביות ➖ |
| 255 | D3.QE | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 7, [19, 29, 62, 137, 167, 240], 342, 342) recomputed=(328, 0, 7, [19, 29, 62, 137, 167, 240], 342, 342) | PASS | W328 | עקביות ➖ |
| 256 | D3.QR | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 1, [62], 342, 338) recomputed=(328, 0, 1, [62], 342, 338) | PASS | W328 | עקביות ➖ |
| 257 | D3.QT | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 0, [], 342, 0) recomputed=(328, 0, 0, [], 342, 0) | PASS | W328 | עקביות ➖ |
| 258 | D3.QY | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 0, [], 342, 0) recomputed=(328, 0, 0, [], 342, 0) | PASS | W328 | עקביות ➖ |
| 259 | D3.WE | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 44, [11, 19, 27, 29, 34, 40], 342, 342) recomputed=(328, 0, 44, [11, 19, 27, 29, 34, 40], 342, 342) | PASS | W328 | עקביות ➖ |
| 260 | D3.WR | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 4, [62, 79, 255, 284], 342, 342) recomputed=(328, 0, 4, [62, 79, 255, 284], 342, 342) | PASS | W328 | עקביות ➖ |
| 261 | D3.WT | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 1, [255], 342, 338) recomputed=(328, 0, 1, [255], 342, 338) | PASS | W328 | עקביות ➖ |
| 262 | D3.WY | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 0, [], 342, 0) recomputed=(328, 0, 0, [], 342, 0) | PASS | W328 | עקביות ➖ |
| 263 | D3.ER | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 65, [2, 3, 15, 18, 35, 52], 342, 342) recomputed=(328, 0, 65, [2, 3, 15, 18, 35, 52], 342, 342) | PASS | W328 | עקביות ➖ |
| 264 | D3.ET | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 10, [61, 66, 136, 142, 237, 255], 342, 342) recomputed=(328, 0, 10, [61, 66, 136, 142, 237, 255], 342, 342) | PASS | W328 | עקביות ➖ |
| 265 | D3.EY | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 2, [66, 290], 342, 341) recomputed=(328, 0, 2, [66, 290], 342, 341) | PASS | W328 | עקביות ➖ |
| 266 | D3.RT | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 65, [9, 10, 12, 20, 28, 29], 342, 342) recomputed=(328, 0, 65, [9, 10, 12, 20, 28, 29], 342, 342) | PASS | W328 | עקביות ➖ |
| 267 | D3.RY | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 10, [31, 66, 82, 118, 127, 134], 342, 342) recomputed=(328, 0, 10, [31, 66, 82, 118, 127, 134], 342, 342) | PASS | W328 | עקביות ➖ |
| 268 | D3.TY | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 55, [2, 3, 13, 17, 21, 26], 342, 342) recomputed=(328, 0, 55, [2, 3, 13, 17, 21, 26], 342, 342) | PASS | W328 | עקביות ➖ |
| 269 | D4 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 328, [1, 2, 3, 4, 5, 6], 342, 342) recomputed=(328, 0, 328, [1, 2, 3, 4, 5, 6], 342, 342) | PASS | W328 | עקביות ➖ |
| 270 | D5 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 1, [72], 342, 338) recomputed=(328, 0, 1, [72], 342, 338) | PASS | W328 | עקביות ➖ |
| 271 | D6 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 57, [1, 5, 6, 14, 17, 20], 342, 342) recomputed=(328, 0, 57, [1, 5, 6, 14, 17, 20], 342, 342) | PASS | W328 | עקביות ➖ |
| 272 | D7 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 53, [4, 12, 16, 19, 22, 33], 342, 342) recomputed=(328, 0, 53, [4, 12, 16, 19, 22, 33], 342, 342) | PASS | W328 | עקביות ➖ |
| 273 | D8 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 92, [2, 9, 11, 26, 28, 29], 342, 342) recomputed=(328, 0, 92, [2, 9, 11, 26, 28, 29], 342, 342) | PASS | W328 | עקביות ➖ |
| 274 | D9 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 11, [38, 75, 78, 137, 157, 191], 342, 342) recomputed=(328, 0, 11, [38, 75, 78, 137, 157, 191], 342, 342) | PASS | W328 | עקביות ➖ |
| 275 | D10 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 57, [1, 5, 6, 14, 17, 20], 342, 342) recomputed=(328, 0, 57, [1, 5, 6, 14, 17, 20], 342, 342) | PASS | W328 | עקביות ➖ |
| 276 | D11 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 0, 0, [], 342, 0) recomputed=(328, 0, 0, [], 342, 0) | PASS | W328 | עקביות ➖ |
| 277 | G1.1 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 1, [1, 2, 3, 4, 5, 6], 342) recomputed=(328, 1, [1, 2, 3, 4, 5, 6], 342) | PASS | W328 | עקביות ➖ |
| 278 | G2.1 | חישוב חוזר של שורת טבלת האילוצים: claim=(37, 0, [28, 29, 30, 31, 32, 33, 34, 35, 36, 37], 342) recomputed=(37, 0, [28, 29, 30, 31, 32, 33, 34, 35, 36, 37], 342) | PASS | W328 | עקביות ➖ |
| 279 | G3.1 | חישוב חוזר של שורת טבלת האילוצים: claim=(5.3232, 342) recomputed=(5.3232, 342) | PASS | W328 | עקביות ➖ |
| 280 | G1.2 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 1, [1], 342) recomputed=(328, 1, [1], 342) | PASS | W328 | עקביות ➖ |
| 281 | G2.2 | חישוב חוזר של שורת טבלת האילוצים: claim=(37, 0, [1, 33, 34, 35, 36, 37], 342) recomputed=(37, 0, [1, 33, 34, 35, 36, 37], 342) | PASS | W328 | עקביות ➖ |
| 282 | G3.2 | חישוב חוזר של שורת טבלת האילוצים: claim=(5.7165, 342) recomputed=(5.7165, 342) | PASS | W328 | עקביות ➖ |
| 283 | G1.3 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 2, [2, 328], 342) recomputed=(328, 2, [2, 328], 342) | PASS | W328 | עקביות ➖ |
| 284 | G2.3 | חישוב חוזר של שורת טבלת האילוצים: claim=(37, 0, [1, 2, 35, 36, 37], 342) recomputed=(37, 0, [1, 2, 35, 36, 37], 342) | PASS | W328 | עקביות ➖ |
| 285 | G3.3 | חישוב חוזר של שורת טבלת האילוצים: claim=(5.1159, 342) recomputed=(5.1159, 342) | PASS | W328 | עקביות ➖ |
| 286 | G1.4 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 1, [1, 5, 327, 328], 342) recomputed=(328, 1, [1, 5, 327, 328], 342) | PASS | W328 | עקביות ➖ |
| 287 | G2.4 | חישוב חוזר של שורת טבלת האילוצים: claim=(37, 0, [1, 2, 3, 4, 5, 36, 37], 342) recomputed=(37, 0, [1, 2, 3, 4, 5, 36, 37], 342) | PASS | W328 | עקביות ➖ |
| 288 | G3.4 | חישוב חוזר של שורת טבלת האילוצים: claim=(5.2287, 342) recomputed=(5.2287, 342) | PASS | W328 | עקביות ➖ |
| 289 | G1.5 | חישוב חוזר של שורת טבלת האילוצים: claim=(328, 1, [324, 325, 326, 327, 328], 342) recomputed=(328, 1, [324, 325, 326, 327, 328], 342) | PASS | W328 | עקביות ➖ |
| 290 | G2.5 | חישוב חוזר של שורת טבלת האילוצים: claim=(37, 0, [1, 2, 3, 4, 5, 6, 37], 342) recomputed=(37, 0, [1, 2, 3, 4, 5, 6, 37], 342) | PASS | W328 | עקביות ➖ |
| 291 | G3.5 | חישוב חוזר של שורת טבלת האילוצים: claim=(5.4604, 342) recomputed=(5.4604, 342) | PASS | W328 | עקביות ➖ |

### `verify_answers.py` (47)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 292 | 0-ENGINE | \|Delta\| enumerated = 2,324,784 = C(37,6) | PASS | W328 | מרחב ✅ |
| 293 | 0-ENGINE | implementation A == implementation B for all 328 data rows | PASS | W328 | עקביות ➖ |
| 294 | 0-ENGINE | A and B agree on every 6-set of Delta (rank formula == brute-force position) | PASS | W328 | עקביות ➖ |
| 295 | 1-CHI_D | chi_D accepts 328 of 328 data rows | PASS | W328 | נתונים ✅ |
| 296 | 1-CHI_D | chi_D accepts 16,273,488 points of the space = 7*C(37,6) | PASS | W328 | מרחב ✅ |
| 297 | 1-CHI_D | chi_D rejects (5,9,9,21,22,28,1) | PASS | W328 | מרחב ✅ |
| 298 | 2-CONTINUE | row 328 = (5, 9, 12, 21, 22, 28, 1), z_A = 2,249,807, z_B = 2,249,807, claimed 2,249,807 | PASS | W328 | קידוד z 🟥 |
| 299 | 2-CONTINUE | row 329: z=2,249,808 -> A:(5, 9, 12, 21, 22, 28, 2) B:(5, 9, 12, 21, 22, 28, 2) claimed (5, 9, 12, 21, 22, 28, 2); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 300 | 2-CONTINUE | row 330: z=2,249,809 -> A:(5, 9, 12, 21, 22, 28, 3) B:(5, 9, 12, 21, 22, 28, 3) claimed (5, 9, 12, 21, 22, 28, 3); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 301 | 2-CONTINUE | row 331: z=2,249,810 -> A:(5, 9, 12, 21, 22, 28, 4) B:(5, 9, 12, 21, 22, 28, 4) claimed (5, 9, 12, 21, 22, 28, 4); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 302 | 2-CONTINUE | row 332: z=2,249,811 -> A:(5, 9, 12, 21, 22, 28, 5) B:(5, 9, 12, 21, 22, 28, 5) claimed (5, 9, 12, 21, 22, 28, 5); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 303 | 2-CONTINUE | row 333: z=2,249,812 -> A:(5, 9, 12, 21, 22, 28, 6) B:(5, 9, 12, 21, 22, 28, 6) claimed (5, 9, 12, 21, 22, 28, 6); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 304 | 2-CONTINUE | row 334: z=2,249,813 -> A:(5, 9, 12, 21, 22, 28, 7) B:(5, 9, 12, 21, 22, 28, 7) claimed (5, 9, 12, 21, 22, 28, 7); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 305 | 2-CONTINUE | row 335: z=2,249,814 -> A:(6, 9, 12, 21, 22, 28, 1) B:(6, 9, 12, 21, 22, 28, 1) claimed (6, 9, 12, 21, 22, 28, 1); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 306 | 2-CONTINUE | row 336: z=2,249,815 -> A:(6, 9, 12, 21, 22, 28, 2) B:(6, 9, 12, 21, 22, 28, 2) claimed (6, 9, 12, 21, 22, 28, 2); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 307 | 2-CONTINUE | row 337: z=2,249,816 -> A:(6, 9, 12, 21, 22, 28, 3) B:(6, 9, 12, 21, 22, 28, 3) claimed (6, 9, 12, 21, 22, 28, 3); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 308 | 2-CONTINUE | row 338: z=2,249,817 -> A:(6, 9, 12, 21, 22, 28, 4) B:(6, 9, 12, 21, 22, 28, 4) claimed (6, 9, 12, 21, 22, 28, 4); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 309 | 2-CONTINUE | row 339: z=2,249,818 -> A:(6, 9, 12, 21, 22, 28, 5) B:(6, 9, 12, 21, 22, 28, 5) claimed (6, 9, 12, 21, 22, 28, 5); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 310 | 2-CONTINUE | row 340: z=2,249,819 -> A:(6, 9, 12, 21, 22, 28, 6) B:(6, 9, 12, 21, 22, 28, 6) claimed (6, 9, 12, 21, 22, 28, 6); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 311 | 2-CONTINUE | row 341: z=2,249,820 -> A:(6, 9, 12, 21, 22, 28, 7) B:(6, 9, 12, 21, 22, 28, 7) claimed (6, 9, 12, 21, 22, 28, 7); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 312 | 2-CONTINUE | row 342: z=2,249,821 -> A:(7, 9, 12, 21, 22, 28, 1) B:(7, 9, 12, 21, 22, 28, 1) claimed (7, 9, 12, 21, 22, 28, 1); chi_D=1 | PASS | W328 | קידוד z 🟥 |
| 313 | 3-LOOP | loop "z += 1; decode(z)" from z(328) reproduces the table of answer 2 (14 rows) | PASS | W328 | קידוד z 🟥 |
| 314 | 6-SORT | within-row sort Q<W<E<R<T<Y holds in 328 of 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 315 | 6-SORT | continuing in increasing z order from row 328 gives the table of answer 2 | PASS | W328 | קידוד z 🟥 |
| 316 | 4-SIEVE | c in A holds in 57 of 328 rows (claimed 57) | PASS | W328 | תיאור ✅ |
| 317 | 4-SIEVE | D6 (c equals at most one of Q..Y) holds in 328 of 328 rows | PASS | W328 | טאוטולוגיה 🟥 |
| 318 | 4-SIEVE | sum(slack(A)) over all rows = [31] (claimed always 31) | PASS | W328 | טאוטולוגיה 🟥 |
| 319 | 4-SIEVE | sum(slack(A)) == 31 for every 6-set of Delta | PASS | W328 | טאוטולוגיה 🟥 |
| 320 | 4-SIEVE | sum(gaps(A)) == 36 for every 6-set of Delta | PASS | W328 | טאוטולוגיה 🟥 |
| 321 | 4-SIEVE | z increases in 156 of 327 transitions (claimed 156) | PASS | W328 | סדר הפוך ⛔ |
| 322 | 4-SIEVE | counter with sieve (c in A, c<=Y, sum gaps=36): passing #329 = (1, 2, 5, 7, 8, 9, 1) (claimed (1,2,3,4,7,10,1)) | FAIL | W328 | הפרכה נכונה ✅ |
| 323 | 4-SIEVE | counter with sum(slack)==36: no point passes (0 of 16,273,488) | PASS | W328 | מרחב ✅ |
| 324 | 5-COUNTER | passing #329: z=329 -> (2, 4, 5, 6, 7, 9, 1) (claimed (2, 4, 5, 6, 7, 9, 1), z=329) | PASS | W328 | קידוד z 🟥 |
| 325 | 5-COUNTER | passing #330: z=330 -> (2, 4, 5, 6, 7, 9, 2) (claimed (2, 4, 5, 6, 7, 9, 2), z=330) | PASS | W328 | קידוד z 🟥 |
| 326 | 5-COUNTER | passing #331: z=331 -> (2, 4, 5, 6, 7, 9, 3) (claimed (2, 4, 5, 6, 7, 9, 3), z=331) | PASS | W328 | קידוד z 🟥 |
| 327 | 5-COUNTER | passing #332: z=332 -> (2, 4, 5, 6, 7, 9, 4) (claimed (2, 4, 5, 6, 7, 9, 4), z=332) | PASS | W328 | קידוד z 🟥 |
| 328 | 5-COUNTER | passing #333: z=333 -> (2, 4, 5, 6, 7, 9, 5) (claimed (2, 4, 5, 6, 7, 9, 5), z=333) | PASS | W328 | קידוד z 🟥 |
| 329 | 5-COUNTER | passing #334: z=334 -> (2, 4, 5, 6, 7, 9, 6) (claimed (2, 4, 5, 6, 7, 9, 6), z=334) | PASS | W328 | קידוד z 🟥 |
| 330 | 5-COUNTER | passing #335: z=335 -> (2, 4, 5, 6, 7, 9, 7) (claimed (2, 4, 5, 6, 7, 9, 7), z=335) | PASS | W328 | קידוד z 🟥 |
| 331 | 5-COUNTER | passing #336: z=336 -> (3, 4, 5, 6, 7, 9, 1) (claimed (3, 4, 5, 6, 7, 9, 1), z=336) | PASS | W328 | קידוד z 🟥 |
| 332 | 5-COUNTER | passing #337: z=337 -> (3, 4, 5, 6, 7, 9, 2) (claimed (3, 4, 5, 6, 7, 9, 2), z=337) | PASS | W328 | קידוד z 🟥 |
| 333 | 5-COUNTER | passing #338: z=338 -> (3, 4, 5, 6, 7, 9, 3) (claimed (3, 4, 5, 6, 7, 9, 3), z=338) | PASS | W328 | קידוד z 🟥 |
| 334 | 5-COUNTER | passing #339: z=339 -> (3, 4, 5, 6, 7, 9, 4) (claimed (3, 4, 5, 6, 7, 9, 4), z=339) | PASS | W328 | קידוד z 🟥 |
| 335 | 5-COUNTER | passing #340: z=340 -> (3, 4, 5, 6, 7, 9, 5) (claimed (3, 4, 5, 6, 7, 9, 5), z=340) | PASS | W328 | קידוד z 🟥 |
| 336 | 5-COUNTER | passing #341: z=341 -> (3, 4, 5, 6, 7, 9, 6) (claimed (3, 4, 5, 6, 7, 9, 6), z=341) | PASS | W328 | קידוד z 🟥 |
| 337 | 5-COUNTER | passing #342: z=342 -> (3, 4, 5, 6, 7, 9, 7) (claimed (3, 4, 5, 6, 7, 9, 7), z=342) | PASS | W328 | קידוד z 🟥 |
| 338 | 5-COUNTER | the gate rejects exactly 1 point(s) of the space: [(1, 2, 3, 4, 5, 6, 7)] | PASS | W328 | מרחב ✅ |

### `verify_codec.py` (70)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 339 | [1] | מספר שורות | PASS | W328 | עקביות ➖ |
| 340 | [2] | כל שורה: 6 ערכים עולים בהחלט | PASS | W328 | עקביות ➖ |
| 341 | [3] | אלפבית אורדינלי = בדיוק 1..37 רציף | PASS | W328 | עקביות ➖ |
| 342 | [4] | אלפבית ABC = בדיוק 1..7 | PASS | W328 | עקביות ➖ |
| 343 | [5] | מספר האובייקטים האפשריים לשורה C(37,6)*7 | PASS | W328 | עקביות ➖ |
| 344 | [10] | colex: כל הדירוגים בטווח 0..C(37,6)-1 | PASS | W328 | עקביות ➖ |
| 345 | [11] | colex: 328 דירוגים נבדלים (חד-חד-ערכי) | PASS | W328 | עקביות ➖ |
| 346 | [12] | colex: unrank(rank(S)) == S לכל 328 השורות | PASS | W328 | עקביות ➖ |
| 347 | [13] | colex: rank(unrank(r)) == r על 234 נקודות במרחב כולו | PASS | W328 | דגימה ⛔ |
| 348 | [20] | lex: כל הדירוגים בטווח 0..C(37,6)-1 | PASS | W328 | עקביות ➖ |
| 349 | [21] | lex: 328 דירוגים נבדלים (חד-חד-ערכי) | PASS | W328 | עקביות ➖ |
| 350 | [22] | lex: unrank(rank(S)) == S לכל 328 השורות | PASS | W328 | עקביות ➖ |
| 351 | [23] | lex: rank(unrank(r)) == r על 234 נקודות במרחב כולו | PASS | W328 | דגימה ⛔ |
| 352 | [30] | colex: הפענוח מחזיר 328 שורות | PASS | W328 | עקביות ➖ |
| 353 | [31] | colex: **שחזור מדויק של כל 328 השורות** | PASS | W328 | עקביות ➖ |
| 354 | [32] | colex: שורות שלא שוחזרו | PASS | W328 | עקביות ➖ |
| 355 | [30] | lex: הפענוח מחזיר 328 שורות | PASS | W328 | עקביות ➖ |
| 356 | [31] | lex: **שחזור מדויק של כל 328 השורות** | PASS | W328 | עקביות ➖ |
| 357 | [32] | lex: שורות שלא שוחזרו | PASS | W328 | עקביות ➖ |
| 358 | [33] | שתי השיטות נותנות קובץ באותו גודל | PASS | W328 | עקביות ➖ |
| 359 | [40] | תכולת מידע, חלק אורדינלי (ביט) = 328*log2(C(37,6)) | PASS | W328 | חשבון ✅ |
| 360 | [41] | תכולת מידע, ABC (ביט) = 328*log2(7) | PASS | W328 | חשבון ✅ |
| 361 | [42] | תכולת מידע, סך הכול (ביט) | PASS | W328 | חשבון ✅ |
| 362 | [43] | תכולת מידע בבתים | PASS | W328 | חשבון ✅ |
| 363 | [44] | מטען הקובץ בפועל (בתים) = עיגול כלפי מעלה | PASS | W328 | חשבון ✅ |
| 364 | [45] | הקובץ כולו, כולל כותרת 2 בתים | PASS | W328 | חשבון ✅ |
| 365 | [46] | בזבוז מול תכולת המידע (בתים) | PASS | W328 | חשבון ✅ |
| 366 | [50] | הקובץ הקנוני, בית לכל ערך (7 x 328) | PASS | W328 | חשבון ✅ |
| 367 | [51] | אותו גודל גלמי בכל סדר שורות | PASS | W328 | חשבון ✅ |
| 368 | [52] | מדחסים על הסדר הנתון: gzip / bz2 / xz | PASS | W328 | עקביות ➖ |
| 369 | [53] | **הקודק קטן מכל מדחס כללי, בכל סדר** | PASS | W328 | עקביות ➖ |
| 370 | [54] | **גודל הקודק אינו תלוי בסדר השורות** | PASS | W328 | עקביות ➖ |
| 371 | [55] | והוא משחזר גם את הסדר הממוין במדויק | PASS | W328 | עקביות ➖ |
| 372 | [56] | קידוד מילולי (מתעלם מהמיון), בתים | PASS | W328 | חשבון ✅ |
| 373 | [57] | מה שהמיון חוסך מול מילולי (בתים) | PASS | W328 | חשבון ✅ |
| 374 | [1] | מספר שורות | PASS | W328 | עקביות ➖ |
| 375 | [2] | כל שורה: 6 ערכים עולים בהחלט | PASS | W328 | עקביות ➖ |
| 376 | [3] | אלפבית אורדינלי = בדיוק 1..37 רציף | PASS | W328 | עקביות ➖ |
| 377 | [4] | אלפבית ABC = בדיוק 1..7 | PASS | W328 | עקביות ➖ |
| 378 | [5] | מספר האובייקטים האפשריים לשורה C(37,6)*7 | PASS | W328 | עקביות ➖ |
| 379 | [10] | colex: כל הדירוגים בטווח 0..C(37,6)-1 | PASS | W328 | עקביות ➖ |
| 380 | [11] | colex: 328 דירוגים נבדלים (חד-חד-ערכי) | PASS | W328 | עקביות ➖ |
| 381 | [12] | colex: unrank(rank(S)) == S לכל 328 השורות | PASS | W328 | עקביות ➖ |
| 382 | [13] | colex: rank(unrank(r)) == r על 234 נקודות במרחב כולו | PASS | W328 | דגימה ⛔ |
| 383 | [20] | lex: כל הדירוגים בטווח 0..C(37,6)-1 | PASS | W328 | עקביות ➖ |
| 384 | [21] | lex: 328 דירוגים נבדלים (חד-חד-ערכי) | PASS | W328 | עקביות ➖ |
| 385 | [22] | lex: unrank(rank(S)) == S לכל 328 השורות | PASS | W328 | עקביות ➖ |
| 386 | [23] | lex: rank(unrank(r)) == r על 234 נקודות במרחב כולו | PASS | W328 | דגימה ⛔ |
| 387 | [30] | colex: הפענוח מחזיר 328 שורות | PASS | W328 | עקביות ➖ |
| 388 | [31] | colex: **שחזור מדויק של כל 328 השורות** | PASS | W328 | עקביות ➖ |
| 389 | [32] | colex: שורות שלא שוחזרו | PASS | W328 | עקביות ➖ |
| 390 | [30] | lex: הפענוח מחזיר 328 שורות | PASS | W328 | עקביות ➖ |
| 391 | [31] | lex: **שחזור מדויק של כל 328 השורות** | PASS | W328 | עקביות ➖ |
| 392 | [32] | lex: שורות שלא שוחזרו | PASS | W328 | עקביות ➖ |
| 393 | [33] | שתי השיטות נותנות קובץ באותו גודל | PASS | W328 | עקביות ➖ |
| 394 | [40] | תכולת מידע, חלק אורדינלי (ביט) = 328*log2(C(37,6)) | PASS | W328 | חשבון ✅ |
| 395 | [41] | תכולת מידע, ABC (ביט) = 328*log2(7) | PASS | W328 | חשבון ✅ |
| 396 | [42] | תכולת מידע, סך הכול (ביט) | PASS | W328 | חשבון ✅ |
| 397 | [43] | תכולת מידע בבתים | PASS | W328 | חשבון ✅ |
| 398 | [44] | מטען הקובץ בפועל (בתים) = עיגול כלפי מעלה | PASS | W328 | חשבון ✅ |
| 399 | [45] | הקובץ כולו, כולל כותרת 2 בתים | PASS | W328 | חשבון ✅ |
| 400 | [46] | בזבוז מול תכולת המידע (בתים) | PASS | W328 | חשבון ✅ |
| 401 | [50] | הקובץ הקנוני, בית לכל ערך (7 x 328) | PASS | W328 | חשבון ✅ |
| 402 | [51] | אותו גודל גלמי בכל סדר שורות | PASS | W328 | חשבון ✅ |
| 403 | [52] | מדחסים על הסדר הנתון: gzip / bz2 / xz [הצפי קבוע מהסדר הממוין] | FAIL | W328 | מוקלד ⛔ |
| 404 | [53] | **הקודק קטן מכל מדחס כללי, בכל סדר** | PASS | W328 | עקביות ➖ |
| 405 | [54] | **גודל הקודק אינו תלוי בסדר השורות** | PASS | W328 | עקביות ➖ |
| 406 | [55] | והוא משחזר גם את הסדר הממוין במדויק | PASS | W328 | עקביות ➖ |
| 407 | [56] | קידוד מילולי (מתעלם מהמיון), בתים | PASS | W328 | חשבון ✅ |
| 408 | [57] | מה שהמיון חוסך מול מילולי (בתים) | PASS | W328 | חשבון ✅ |

### `constraints.py` (60)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 409 | P1 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 107 [1, 4, 7, 10, 11, 16] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 410 | P2 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 205 [2, 3, 6, 9, 10, 11] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 411 | P3 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 81 [1, 12, 19, 22, 24, 27] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 412 | D1.1 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 67 [4, 7, 10, 16, 17, 20] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 413 | D1.2 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 10 [16, 63, 89, 91, 128, 176] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 414 | D1.3 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 1 [291] 342/342 338/342 | holds | W328 | טאוטולוגיה 🟥 |
| 415 | D1.4 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 2 [127, 151] 342/342 340/342 | holds | W328 | טאוטולוגיה 🟥 |
| 416 | D1.5 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 5 [104, 127, 151, 177, 216] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 417 | D1.6 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 50 [1, 7, 11, 32, 33, 34] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 418 | D2 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 328 [1, 2, 3, 4, 5, 6] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 419 | D3.QW | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 53 [3, 6, 16, 19, 29, 30] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 420 | D3.QE | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 7 [19, 29, 62, 137, 167, 240] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 421 | D3.QR | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 1 [62] 342/342 338/342 | holds | W328 | טאוטולוגיה 🟥 |
| 422 | D3.QT | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 0 [] 342/342 0/342 | holds | W328 | טאוטולוגיה 🟥 |
| 423 | D3.QY | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 0 [] 342/342 0/342 | holds | W328 | טאוטולוגיה 🟥 |
| 424 | D3.WE | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 44 [11, 19, 27, 29, 34, 40] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 425 | D3.WR | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 4 [62, 79, 255, 284] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 426 | D3.WT | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 1 [255] 342/342 338/342 | holds | W328 | טאוטולוגיה 🟥 |
| 427 | D3.WY | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 0 [] 342/342 0/342 | holds | W328 | טאוטולוגיה 🟥 |
| 428 | D3.ER | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 65 [2, 3, 15, 18, 35, 52] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 429 | D3.ET | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 10 [61, 66, 136, 142, 237, 255] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 430 | D3.EY | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 2 [66, 290] 342/342 341/342 | holds | W328 | טאוטולוגיה 🟥 |
| 431 | D3.RT | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 65 [9, 10, 12, 20, 28, 29] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 432 | D3.RY | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 10 [31, 66, 82, 118, 127, 134] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 433 | D3.TY | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 55 [2, 3, 13, 17, 21, 26] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 434 | D4 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 328 [1, 2, 3, 4, 5, 6] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 435 | D5 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 1 [72] 342/342 338/342 | holds | W328 | טאוטולוגיה 🟥 |
| 436 | D6 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 57 [1, 5, 6, 14, 17, 20] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 437 | D7 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 53 [4, 12, 16, 19, 22, 33] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 438 | D8 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 92 [2, 9, 11, 26, 28, 29] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 439 | D9 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 11 [38, 75, 78, 137, 157, 191] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 440 | D10 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 57 [1, 5, 6, 14, 17, 20] 342/342 342/342 | holds | W328 | טאוטולוגיה 🟥 |
| 441 | D11 | אילוץ נגזר על 328 שורות, ו"שרד" 342 תת־קבוצות: 328 0 0 [] 342/342 0/342 | holds | W328 | טאוטולוגיה 🟥 |
| 442 | G1.1 | שרשרת דרגות Q–W | holds | W328 | טאוטולוגיה 🟥 |
| 443 | G1.2 | שרשרת דרגות W–E | holds | W328 | טאוטולוגיה 🟥 |
| 444 | G1.3 | שרשרת דרגות E–R | holds | W328 | טאוטולוגיה 🟥 |
| 445 | G1.4 | שרשרת דרגות R–T | holds | W328 | טאוטולוגיה 🟥 |
| 446 | G1.5 | שרשרת דרגות T–Y | holds | W328 | טאוטולוגיה 🟥 |
| 447 | G2.1 | שרשרת התפלגויות Q–W | holds | W328 | טאוטולוגיה 🟥 |
| 448 | G2.2 | שרשרת התפלגויות W–E | holds | W328 | טאוטולוגיה 🟥 |
| 449 | G2.3 | שרשרת התפלגויות E–R | holds | W328 | טאוטולוגיה 🟥 |
| 450 | G2.4 | שרשרת התפלגויות R–T | holds | W328 | טאוטולוגיה 🟥 |
| 451 | G2.5 | שרשרת התפלגויות T–Y | holds | W328 | טאוטולוגיה 🟥 |
| 452 | G3.1 | פער ממוצעים Q–W | holds | W328 | טאוטולוגיה 🟥 |
| 453 | G3.2 | פער ממוצעים W–E | holds | W328 | טאוטולוגיה 🟥 |
| 454 | G3.3 | פער ממוצעים E–R | holds | W328 | טאוטולוגיה 🟥 |
| 455 | G3.4 | פער ממוצעים R–T | holds | W328 | טאוטולוגיה 🟥 |
| 456 | G3.5 | פער ממוצעים T–Y | holds | W328 | טאוטולוגיה 🟥 |
| 457 | E1 | אין שורות כפולות [holds ו־survive מוקלדים ביד] | holds | W328 | מוקלד ⛔ |
| 458 | E2 | ABC אינו שווה ל־R, T או Y [מופר ב־S11: T05] | holds | W328 | שקרי ⛔ |
| 459 | E3 | מקום ABC ≤ 4 | holds | W328 | נתונים ✅ |
| 460 | E4 | Q ≤ 23 [מופר ב־S11: T05] | holds | W328 | שקרי ⛔ |
| 461 | E5 | Y ≥ 11 | holds | W328 | נתונים ✅ |
| 462 | E6 | רצף עוקבים ≤ 4 [מופר ב־S11: T05] | holds | W328 | שקרי ⛔ |
| 463 | E7 | סכום שורה 41..182 [מופר ב־S11: T05] | holds | W328 | שקרי ⛔ |
| 464 | bits | ללא אילוץ: 7 שדות בטווח 1..37 | computed | D | חשבון ✅ |
| 465 | bits | + P3: ABC בטווח 1..7 | computed | D | חשבון ✅ |
| 466 | bits | + D4: ששת הערכים שונים | computed | D | חשבון ✅ |
| 467 | bits | + P2: סדר חזק (מבטל 6! סידורים) | computed | D | חשבון ✅ |
| 468 | bits | + D1, D2, D3, D5–D11 (נגזרים, אינם מצמצמים עוד) | computed | D | חשבון ✅ |

### `filter_enum.py` (21)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 469 | order | all 328 data rows pass F0: True \| pass F1: True |  | W328 | נתונים ✅ |
| 470 | F0 | [F0] points passing the filter: 16,273,488 |  | W328 | מרחב ✅ |
| 471 | F0 | [F0] passing point #1..#3 : [(1, 2, 3, 4, 5, 6, 1), (1, 2, 3, 4, 5, 6, 2), (1, 2, 3, 4, 5, 6, 3)] |  | W328 | מרחב ✅ |
| 472 | F0 | [F0] passing point #329 : (1, 2, 3, 4, 6, 21, 7) |  | W328 | מרחב ✅ |
| 473 | F0 | [F0] data row i == passing point #i : 0 of 328 |  | W328 | מרחב ✅ |
| 474 | F0 | [F0] position of data rows 1,2,3 in the passing sequence: 3,860,885, 16,055,618, 5,164,924 |  | W328 | נתונים ✅ |
| 475 | F0 | [F0] position of data rows 327,328 : 3,310,009, 9,148,910 |  | W328 | נתונים ✅ |
| 476 | F0 | [F0] transitions where position increases: 166 of 327 (a filtered enumeration requires 327 of 327) |  | W328 | סדר הפוך ⛔ |
| 477 | F1 | [F1] points passing the filter: 16,178,162 |  | W328 | מרחב ✅ |
| 478 | F1 | [F1] passing point #1..#3 : [(1, 2, 3, 6, 7, 22, 1), (1, 2, 3, 6, 7, 22, 2), (1, 2, 3, 6, 7, 22, 3)] |  | W328 | מרחב ✅ |
| 479 | F1 | [F1] passing point #329 : (1, 2, 3, 6, 10, 33, 4) |  | W328 | מרחב ✅ |
| 480 | F1 | [F1] data row i == passing point #i : 0 of 328 |  | W328 | מרחב ✅ |
| 481 | F1 | [F1] position of data rows 1,2,3 in the passing sequence: 3,822,038, 15,993,059, 5,122,766 |  | W328 | נתונים ✅ |
| 482 | F1 | [F1] position of data rows 327,328 : 3,271,190, 9,102,983 |  | W328 | נתונים ✅ |
| 483 | F1 | [F1] transitions where position increases: 166 of 327 (a filtered enumeration requires 327 of 327) |  | W328 | סדר הפוך ⛔ |
| 484 | order | order lex (Q..Y,ABC) : increasing transitions 166 of 327 |  | W328 | סדר הפוך ⛔ |
| 485 | order | order lex (ABC,Q..Y) : increasing transitions 166 of 327 |  | W328 | סדר הפוך ⛔ |
| 486 | order | order colex (Y..Q,ABC) : increasing transitions 156 of 327 |  | W328 | סדר הפוך ⛔ |
| 487 | order | order z = 7*rank+ABC-1 : increasing transitions 156 of 327 |  | W328 | סדר הפוך ⛔ |
| 488 | order | order reverse lex : increasing transitions 161 of 327 |  | W328 | סדר הפוך ⛔ |
| 489 | order | order sum, then lex : increasing transitions 159 of 327 |  | W328 | סדר הפוך ⛔ |

### `answer4q.py` (16)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 490 | Q1 | Q1 f reproduces transitions: 327 of 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 491 | Q2 | Q2 distinct dz: 327 of 327 \| min -15374400 max 14650725 \| up 156 down 171 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 492 | Q2 | Q2 periods p in 1..163 with dz_i==dz_(i+p): [] |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 493 | Q3 | Q3 sum gaps=36 \| rows 328 / 328 \| transitions 327 / 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 494 | Q3 | Q3 sum slack=31 \| rows 328 / 328 \| transitions 327 / 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 495 | Q3 | Q3 sum A + sum A^c = 703 \| rows 328 / 328 \| transitions 327 / 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 496 | Q3 | Q3 sum A + sum mu(A) = 228 \| rows 328 / 328 \| transitions 327 / 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 497 | Q3 | Q3 z mod 7 = ABC-1 \| rows 328 / 328 \| transitions 327 / 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 498 | Q3 | Q3 nested chain ends in 1 for all rows: True \| row 328: [2324784, 201376, 20475, 2300, 120, 15, 1] |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 499 | Q4 | Q4 row index i increasing: 327 of 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 500 | Q4 | Q4 order by z : non-decreasing in 156 of 327 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 501 | Q4 | Q4 order by Q : non-decreasing in 186 of 327 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 502 | Q4 | Q4 order by Y : non-decreasing in 178 of 327 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 503 | Q4 | Q4 order by ABC : non-decreasing in 190 of 327 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 504 | Q4 | Q4 order by sum : non-decreasing in 161 of 327 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 505 | Q4 | Q4 order by lex : non-decreasing in 166 of 327 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |

### `facts4q.py` (13)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 506 | F1 | F1 distinct z among 328 rows: 328 |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 507 | F1 | F1 f injective (distinct images): True \| fixed points f(z)=z: 0 |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 508 | F1 | F1 z range: min 3102 max 16268107 \| mean 8163313 \| N/2 8136744 |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 509 | F1 | F1 corr(z_i,z_(i+1)) = 0.0264 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 510 | F2 | F2 sum dz = -12149745 = z328-z1 = -12149745 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 511 | F2 | F2 mean dz -37155.2 \| median -351164 \| mean \|dz\| 5146092 |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 512 | F2 | F2 corr(dz_i,dz_(i+1)) = -0.4728 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 513 | F2 | F2 corr(z_i,dz_i) = -0.6978 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 514 | F2 | F2 z_i below N/2: 157 transitions, up 118 \| z_i above N/2: 170 transitions, down 132 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 515 | F2 | F2 sign runs: 214 \| sign changes: 213 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 516 | F2 | F2 dz mod 7 == dABC mod 7 in 327 of 327 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 517 | F3 | F3 row 328 rank in z order: 48 of 328 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 518 | F4 | F4 row index strictly increasing: 327 of 327 \| within-row Q<W<E<R<T<Y: 328 of 328 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |

### `why_329.py` (9)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 519 | 1 | 1 f: z_328 = 2249807 in domain of f: False \| domain size 327 |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 520 | 2 | 2 invariants: points of D passing all of them = 16273488 (they hold for every 6-set: sum gaps 36, slack 31, 703, 228, z mod 7) |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 521 | 3 | 3 dz: applying each of the 327 observed dz to z_328 -> distinct valid targets: 205 |  | W328 (table7, הפוך) | קידוד z 🟥 |
| 522 | 4 | 4 forward test (rule from rows 1..i, predict row i+1): |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 523 | f | f lookup available at z_i (z_i seen before): 0 of 326 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 524 | repeat | repeat previous dz: 0 of 326 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 525 | mean | mean dz so far: 0 of 325 |  | W328 (table7, הפוך) | סדר הפוך ⛔ |
| 526 | linear | linear dz = a + b*z_i (uses r=-0.698): 0 of 324 \| median \|error\| = 3962228 |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |
| 527 | 5 | 5 order: next row index = 329 (known); row index carries no coordinate values |  | W328 (table7, הפוך) | טאוטולוגיה 🟥 |

### `chi_D.py` (1)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 528 | chi_D | מותרות: 328 מתוך 328 | 328/328 | W328 | נתונים ✅ |

### `verify_structure.py` (107)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 529 | n | n = 328 |  | W328 | תיאור ✅ |
| 530 | p | p = 7 |  | W328 | תיאור ✅ |
| 531 | csv2_identical | csv2_identical = True |  | W328 | עקביות ➖ |
| 532 | C1_Data_identical | C1_Data_identical = True |  | W328 | עקביות ➖ |
| 533 | order_stats_xlsx_identical | order_stats_xlsx_identical = True |  | W328 | עקביות ➖ |
| 534 | missing | missing = 0 |  | W328 | נתונים ✅ |
| 535 | distinct_rows | distinct_rows = 328 |  | W328 | נתונים ✅ |
| 536 | distinct_6sets | distinct_6sets = 328 |  | W328 | נתונים ✅ |
| 537 | in_D | in_D = 328 |  | W328 | נתונים ✅ |
| 538 | size_D | size_D = 16273488 |  | W328 | מרחב ✅ |
| 539 | size_D6 | size_D6 = 2324784 |  | W328 | מרחב ✅ |
| 540 | marginals.Q.min | marginals.Q.min = 1 |  | W328 | תיאור ✅ |
| 541 | marginals.Q.max | marginals.Q.max = 23 |  | W328 | תיאור ✅ |
| 542 | marginals.Q.distinct | marginals.Q.distinct = 23 |  | W328 | תיאור ✅ |
| 543 | marginals.Q.sum | marginals.Q.sum = 1886 |  | W328 | תיאור ✅ |
| 544 | marginals.Q.mean | marginals.Q.mean = 5.75 |  | W328 | תיאור ✅ |
| 545 | marginals.Q.median | marginals.Q.median = 4.0 |  | W328 | תיאור ✅ |
| 546 | marginals.Q.allowed | marginals.Q.allowed = [1, 32] |  | W328 | מרחב ✅ |
| 547 | marginals.Q.allowed_size | marginals.Q.allowed_size = 32 |  | W328 | מרחב ✅ |
| 548 | marginals.W.min | marginals.W.min = 2 |  | W328 | תיאור ✅ |
| 549 | marginals.W.max | marginals.W.max = 28 |  | W328 | תיאור ✅ |
| 550 | marginals.W.distinct | marginals.W.distinct = 26 |  | W328 | תיאור ✅ |
| 551 | marginals.W.sum | marginals.W.sum = 3632 |  | W328 | תיאור ✅ |
| 552 | marginals.W.mean | marginals.W.mean = 11.0732 |  | W328 | תיאור ✅ |
| 553 | marginals.W.median | marginals.W.median = 10.0 |  | W328 | תיאור ✅ |
| 554 | marginals.W.allowed | marginals.W.allowed = [2, 33] |  | W328 | מרחב ✅ |
| 555 | marginals.W.allowed_size | marginals.W.allowed_size = 32 |  | W328 | מרחב ✅ |
| 556 | marginals.E.min | marginals.E.min = 3 |  | W328 | תיאור ✅ |
| 557 | marginals.E.max | marginals.E.max = 33 |  | W328 | תיאור ✅ |
| 558 | marginals.E.distinct | marginals.E.distinct = 30 |  | W328 | תיאור ✅ |
| 559 | marginals.E.sum | marginals.E.sum = 5507 |  | W328 | תיאור ✅ |
| 560 | marginals.E.mean | marginals.E.mean = 16.7896 |  | W328 | תיאור ✅ |
| 561 | marginals.E.median | marginals.E.median = 17.0 |  | W328 | תיאור ✅ |
| 562 | marginals.E.allowed | marginals.E.allowed = [3, 34] |  | W328 | מרחב ✅ |
| 563 | marginals.E.allowed_size | marginals.E.allowed_size = 32 |  | W328 | מרחב ✅ |
| 564 | marginals.R.min | marginals.R.min = 6 |  | W328 | תיאור ✅ |
| 565 | marginals.R.max | marginals.R.max = 35 |  | W328 | תיאור ✅ |
| 566 | marginals.R.distinct | marginals.R.distinct = 29 |  | W328 | תיאור ✅ |
| 567 | marginals.R.sum | marginals.R.sum = 7185 |  | W328 | תיאור ✅ |
| 568 | marginals.R.mean | marginals.R.mean = 21.9055 |  | W328 | תיאור ✅ |
| 569 | marginals.R.median | marginals.R.median = 22.0 |  | W328 | תיאור ✅ |
| 570 | marginals.R.allowed | marginals.R.allowed = [4, 35] |  | W328 | מרחב ✅ |
| 571 | marginals.R.allowed_size | marginals.R.allowed_size = 32 |  | W328 | מרחב ✅ |
| 572 | marginals.T.min | marginals.T.min = 7 |  | W328 | תיאור ✅ |
| 573 | marginals.T.max | marginals.T.max = 36 |  | W328 | תיאור ✅ |
| 574 | marginals.T.distinct | marginals.T.distinct = 29 |  | W328 | תיאור ✅ |
| 575 | marginals.T.sum | marginals.T.sum = 8900 |  | W328 | תיאור ✅ |
| 576 | marginals.T.mean | marginals.T.mean = 27.1341 |  | W328 | תיאור ✅ |
| 577 | marginals.T.median | marginals.T.median = 28.0 |  | W328 | תיאור ✅ |
| 578 | marginals.T.allowed | marginals.T.allowed = [5, 36] |  | W328 | מרחב ✅ |
| 579 | marginals.T.allowed_size | marginals.T.allowed_size = 32 |  | W328 | מרחב ✅ |
| 580 | marginals.Y.min | marginals.Y.min = 11 |  | W328 | תיאור ✅ |
| 581 | marginals.Y.max | marginals.Y.max = 37 |  | W328 | תיאור ✅ |
| 582 | marginals.Y.distinct | marginals.Y.distinct = 21 |  | W328 | תיאור ✅ |
| 583 | marginals.Y.sum | marginals.Y.sum = 10691 |  | W328 | תיאור ✅ |
| 584 | marginals.Y.mean | marginals.Y.mean = 32.5945 |  | W328 | תיאור ✅ |
| 585 | marginals.Y.median | marginals.Y.median = 34.0 |  | W328 | תיאור ✅ |
| 586 | marginals.Y.allowed | marginals.Y.allowed = [6, 37] |  | W328 | מרחב ✅ |
| 587 | marginals.Y.allowed_size | marginals.Y.allowed_size = 32 |  | W328 | מרחב ✅ |
| 588 | marginals.ABC.min | marginals.ABC.min = 1 |  | W328 | תיאור ✅ |
| 589 | marginals.ABC.max | marginals.ABC.max = 7 |  | W328 | תיאור ✅ |
| 590 | marginals.ABC.distinct | marginals.ABC.distinct = 7 |  | W328 | תיאור ✅ |
| 591 | marginals.ABC.sum | marginals.ABC.sum = 1342 |  | W328 | תיאור ✅ |
| 592 | marginals.ABC.mean | marginals.ABC.mean = 4.0915 |  | W328 | תיאור ✅ |
| 593 | marginals.ABC.median | marginals.ABC.median = 4.0 |  | W328 | תיאור ✅ |
| 594 | marginals.ABC.allowed | marginals.ABC.allowed = [1, 7] |  | W328 | מרחב ✅ |
| 595 | marginals.ABC.allowed_size | marginals.ABC.allowed_size = 7 |  | W328 | מרחב ✅ |
| 596 | cdf_chain | cdf_chain = [{'pair': 'Q>W', 'all_t_ge': True, 'strict_count': 27, 't_equal': [28, 29, 30, 31, 32, 33, 34, 35, 36]}, {'pair': 'W>E', 'all_t_ge': True, 'strict_count': 31, |  | W328 | טאוטולוגיה 🟥 |
| 597 | rank_chain_strict | rank_chain_strict = True |  | W328 | טאוטולוגיה 🟥 |
| 598 | rank_chain_strict_B | rank_chain_strict_B = True |  | W328 | עקביות ➖ |
| 599 | mean_gap_identity | mean_gap_identity = 36.0 |  | W328 | טאוטולוגיה 🟥 |
| 600 | colval_cells_total | colval_cells_total = 222 |  | W328 | מרחב ✅ |
| 601 | colval_struct_zero | colval_struct_zero = 30 |  | W328 | מרחב ✅ |
| 602 | colval_struct_zero_nonzero | colval_struct_zero_nonzero = 0 |  | W328 | מרחב ✅ |
| 603 | colval_allowed | colval_allowed = 192 |  | W328 | מרחב ✅ |
| 604 | colval_allowed_occupied | colval_allowed_occupied = 158 |  | W328 | מרחב ✅ |
| 605 | colval_allowed_empty | colval_allowed_empty = [[4, 4], [5, 4], [5, 5], [6, 5], [6, 6], [7, 4], [7, 6], [8, 5], [8, 6], [9, 6], [10, 6], [12, 6], [14, 6], [15, 6], [16, 6], [19, 6], [20, 6], [24 |  | W328 | מרחב ✅ |
| 606 | value_total_sum | value_total_sum = 1968 |  | W328 | טאוטולוגיה 🟥 |
| 607 | abc_counts | abc_counts = [38, 53, 39, 45, 60, 50, 43] |  | W328 | תיאור ✅ |
| 608 | pairs | pairs = [{'pair': 'Q-W', 'min_diff_allowed': 1, 'max_diff_allowed': 32, 'obs_min_diff': 1, 'obs_max_diff': 21, 'rows_at_min': 53, 'cells_allowed': 528, 'cells_occupied':  |  | W328 | תיאור ✅ |
| 609 | abc_vs_cols | abc_vs_cols = [{'col': 'Q', 'abc_gt': 134, 'abc_eq': 34, 'abc_lt': 160, 'cells_occupied': 102, 'cells_allowed': 224}, {'col': 'W', 'abc_gt': 31, 'abc_eq': 18, 'abc_lt': 2 |  | W328 | תיאור ✅ |
| 610 | abc_in_set | abc_in_set = 57 |  | W328 | תיאור ✅ |
| 611 | QY_corr_positive | QY_corr_positive = 15 |  | W328 | מיון 🟥 |
| 612 | QY_spear_positive | QY_spear_positive = 15 |  | W328 | מיון 🟥 |
| 613 | QY_pearson_decay | QY_pearson_decay = True |  | W328 | מיון 🟥 |
| 614 | QY_spearman_decay | QY_spearman_decay = True |  | W328 | מיון 🟥 |
| 615 | abc_pearson_range | abc_pearson_range = [-0.053, 0.044] |  | W328 | תיאור ✅ |
| 616 | eig7 | eig7 = [3.628, 1.196, 1.002, 0.511, 0.293, 0.204, 0.166] |  | W328 | מיון 🟥 |
| 617 | eig6 | eig6 = [3.628, 1.19, 0.515, 0.294, 0.205, 0.169] |  | W328 | מיון 🟥 |
| 618 | rank_M | rank_M = 7 |  | W328 | תיאור ✅ |
| 619 | rank_M_centered | rank_M_centered = 7 |  | W328 | תיאור ✅ |
| 620 | abc_pos.1 | abc_pos.1 = 194 |  | W328 | תיאור ✅ |
| 621 | abc_pos.2 | abc_pos.2 = 103 |  | W328 | תיאור ✅ |
| 622 | abc_pos.3 | abc_pos.3 = 30 |  | W328 | תיאור ✅ |
| 623 | abc_pos.4 | abc_pos.4 = 1 |  | W328 | תיאור ✅ |
| 624 | abc_pos_le_abc | abc_pos_le_abc = True |  | W328 | טאוטולוגיה 🟥 |
| 625 | n_distinct_per_row.6 | n_distinct_per_row.6 = 57 |  | W328 | טאוטולוגיה 🟥 |
| 626 | n_distinct_per_row.7 | n_distinct_per_row.7 = 271 |  | W328 | טאוטולוגיה 🟥 |
| 627 | overlap.0 | overlap.0 = 16804 |  | W328 | תיאור ✅ |
| 628 | overlap.1 | overlap.1 = 23575 |  | W328 | תיאור ✅ |
| 629 | overlap.2 | overlap.2 = 10935 |  | W328 | תיאור ✅ |
| 630 | overlap.3 | overlap.3 = 2162 |  | W328 | תיאור ✅ |
| 631 | overlap.4 | overlap.4 = 150 |  | W328 | תיאור ✅ |
| 632 | overlap.5 | overlap.5 = 2 |  | W328 | תיאור ✅ |
| 633 | n_pairs | n_pairs = 53628 |  | W328 | תיאור ✅ |
| 634 | all_agree | all_agree = True |  | W328 | עקביות ➖ |
| 635 | n_checks | n_checks = 67 |  | W328 | עקביות ➖ |

### `structure_tests.py` (152)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 636 | full.chain | full.chain = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 637 | full.n | full.n = 328 |  | W328 + 342 תת־קבוצות | נתונים ✅ |
| 638 | full.pos_domain | full.pos_domain = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 639 | full.gap36 | full.gap36 = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 640 | full.abc_dom | full.abc_dom = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 641 | full.abc_gt_Y | full.abc_gt_Y = 0 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 642 | full.abc_multi_tie | full.abc_multi_tie = 0 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 643 | full.cdf_chain | full.cdf_chain = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 644 | full.mean_chain | full.mean_chain = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 645 | full.min_mean_gap | full.min_mean_gap = 5.115853658536587 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 646 | full.qy_pos | full.qy_pos = 15 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 647 | full.decay | full.decay = True |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 648 | full.adj_min | full.adj_min = 0.6922718673530536 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 649 | full.adj_max | full.adj_max = 0.7686856694821088 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 650 | full.far | full.far = 0.17367304788721077 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 651 | full.abc_absmax | full.abc_absmax = 0.053482116031423325 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 652 | full.dup | full.dup = 0 |  | W328 + 342 תת־קבוצות | נתונים ✅ |
| 653 | loo.chain | loo.chain = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 654 | loo.n | loo.n = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 655 | loo.pos_domain | loo.pos_domain = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 656 | loo.gap36 | loo.gap36 = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 657 | loo.abc_dom | loo.abc_dom = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 658 | loo.abc_gt_Y | loo.abc_gt_Y = [0, 0] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 659 | loo.abc_multi_tie | loo.abc_multi_tie = [0, 0] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 660 | loo.cdf_chain | loo.cdf_chain = 328/328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 661 | loo.mean_chain | loo.mean_chain = 328/328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 662 | loo.min_mean_gap | loo.min_mean_gap = [5.0612, 5.1284] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 663 | loo.qy_pos | loo.qy_pos = [15, 15] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 664 | loo.decay | loo.decay = 328/328 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 665 | loo.adj_min | loo.adj_min = [0.6809, 0.7033] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 666 | loo.adj_max | loo.adj_max = [0.7647, 0.7803] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 667 | loo.far | loo.far = [0.1665, 0.188] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 668 | loo.abc_absmax | loo.abc_absmax = [0.0467, 0.0647] |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 669 | loo.dup | loo.dup = [0, 0] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 670 | blocks.chain | blocks.chain = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 671 | blocks.n | blocks.n = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 672 | blocks.pos_domain | blocks.pos_domain = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 673 | blocks.gap36 | blocks.gap36 = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 674 | blocks.abc_dom | blocks.abc_dom = True |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 675 | blocks.abc_gt_Y | blocks.abc_gt_Y = [0, 0] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 676 | blocks.abc_multi_tie | blocks.abc_multi_tie = [0, 0] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 677 | blocks.cdf_chain | blocks.cdf_chain = 10/10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 678 | blocks.mean_chain | blocks.mean_chain = 10/10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 679 | blocks.min_mean_gap | blocks.min_mean_gap = [5.0, 5.1559] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 680 | blocks.qy_pos | blocks.qy_pos = [15, 15] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 681 | blocks.decay | blocks.decay = 10/10 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 682 | blocks.adj_min | blocks.adj_min = [0.6765, 0.7209] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 683 | blocks.adj_max | blocks.adj_max = [0.7589, 0.7807] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 684 | blocks.far | blocks.far = [0.1596, 0.2068] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 685 | blocks.abc_absmax | blocks.abc_absmax = [0.0511, 0.0996] |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 686 | blocks.dup | blocks.dup = [0, 0] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 687 | hard_loo.chain | hard_loo.chain = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 688 | hard_loo.pos | hard_loo.pos = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 689 | hard_loo.gap | hard_loo.gap = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 690 | hard_loo.abc | hard_loo.abc = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 691 | hard_loo.gtY | hard_loo.gtY = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 692 | hard_loo.tie | hard_loo.tie = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 693 | hard_loo.dup | hard_loo.dup = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 694 | hard_loo.total | hard_loo.total = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 695 | hard_blocks.chain | hard_blocks.chain = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 696 | hard_blocks.pos | hard_blocks.pos = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 697 | hard_blocks.gap | hard_blocks.gap = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 698 | hard_blocks.abc | hard_blocks.abc = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 699 | hard_blocks.gtY | hard_blocks.gtY = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 700 | hard_blocks.tie | hard_blocks.tie = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 701 | hard_blocks.dup | hard_blocks.dup = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 702 | hard_blocks.total | hard_blocks.total = 10 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 703 | hard_halves.chain | hard_halves.chain = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 704 | hard_halves.pos | hard_halves.pos = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 705 | hard_halves.gap | hard_halves.gap = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 706 | hard_halves.abc | hard_halves.abc = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 707 | hard_halves.gtY | hard_halves.gtY = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 708 | hard_halves.tie | hard_halves.tie = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 709 | hard_halves.dup | hard_halves.dup = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 710 | hard_halves.total | hard_halves.total = 4 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 711 | rep.csv_permuted_identical | rep.csv_permuted_identical = True |  | W328 + 342 תת־קבוצות | עקביות ➖ |
| 712 | rep.excel_checks_true | rep.excel_checks_true = 173/173 |  | W328 + 342 תת־קבוצות | עקביות ➖ |
| 713 | rep.S_matches_file | rep.S_matches_file = True |  | W328 + 342 תת־קבוצות | עקביות ➖ |
| 714 | rep.S_nondecreasing | rep.S_nondecreasing = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 715 | rep.S7_eq_Y | rep.S7_eq_Y = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 716 | rep.pearson.pos | rep.pearson.pos = 15 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 717 | rep.pearson.decay | rep.pearson.decay = True |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 718 | rep.pearson.abc_absmax | rep.pearson.abc_absmax = 0.0535 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 719 | rep.pearson.adj | rep.pearson.adj = [0.721, 0.732, 0.769, 0.718, 0.692] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 720 | rep.spearman.pos | rep.spearman.pos = 15 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 721 | rep.spearman.decay | rep.spearman.decay = True |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 722 | rep.spearman.abc_absmax | rep.spearman.abc_absmax = 0.0699 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 723 | rep.spearman.adj | rep.spearman.adj = [0.695, 0.721, 0.762, 0.694, 0.606] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 724 | rep.kendall.pos | rep.kendall.pos = 15 |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 725 | rep.kendall.decay | rep.kendall.decay = True |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 726 | rep.kendall.abc_absmax | rep.kendall.abc_absmax = 0.0489 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 727 | rep.kendall.adj | rep.kendall.adj = [0.556, 0.578, 0.612, 0.556, 0.482] |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 728 | rep.mirror_chain | rep.mirror_chain = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 729 | rep.mirror_pos_domain | rep.mirror_pos_domain = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 730 | rep.mirror_corr_equal_reversed | rep.mirror_corr_equal_reversed = True |  | W328 + 342 תת־קבוצות | מיון 🟥 |
| 731 | rep.gaps_sum36 | rep.gaps_sum36 = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 732 | rep.gaps_inner_ge1 | rep.gaps_inner_ge1 = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 733 | rep.gaps_outer_ge0 | rep.gaps_outer_ge0 = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 734 | rep.gaps_means | rep.gaps_means = [4.75, 5.323, 5.716, 5.116, 5.229, 5.46, 4.405] |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 735 | rep.incidence_rowsum6 | rep.incidence_rowsum6 = 328 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 736 | rep.incidence_colsum_total | rep.incidence_colsum_total = 1968 |  | W328 + 342 תת־קבוצות | טאוטולוגיה 🟥 |
| 737 | rep.incidence_roundtrip | rep.incidence_roundtrip = True |  | W328 + 342 תת־קבוצות | עקביות ➖ |
| 738 | rep.gaps_roundtrip | rep.gaps_roundtrip = True |  | W328 + 342 תת־קבוצות | עקביות ➖ |
| 739 | kol.bits_raw_row | kol.bits_raw_row = 34.06407511583131 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 740 | kol.bits_constrained_row | kol.bits_constrained_row = 23.956020170352954 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 741 | kol.bits_saved_row | kol.bits_saved_row = 10.108054945478354 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 742 | kol.bits_saved_total | kol.bits_saved_total = 3315.4420221169003 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 743 | kol.space_raw | kol.space_raw = 17960084863 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 744 | kol.space_constrained | kol.space_constrained = 16273488 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 745 | kol.fraction_space_allowed | kol.fraction_space_allowed = 0.0009060919324231815 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 746 | kol.log2_6fact | kol.log2_6fact = 9.491853096329674 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 747 | kol.H_marg.Q | kol.H_marg.Q = 3.7756 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 748 | kol.H_marg.W | kol.H_marg.W = 4.4421 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 749 | kol.H_marg.E | kol.H_marg.E = 4.6081 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 750 | kol.H_marg.R | kol.H_marg.R = 4.5167 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 751 | kol.H_marg.T | kol.H_marg.T = 4.3421 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 752 | kol.H_marg.Y | kol.H_marg.Y = 3.669 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 753 | kol.H_marg.ABC | kol.H_marg.ABC = 2.7899 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 754 | kol.H_bound.Q | kol.H_bound.Q = 5.0 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 755 | kol.H_bound.W | kol.H_bound.W = 5.0 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 756 | kol.H_bound.E | kol.H_bound.E = 5.0 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 757 | kol.H_bound.R | kol.H_bound.R = 5.0 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 758 | kol.H_bound.T | kol.H_bound.T = 5.0 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 759 | kol.H_bound.Y | kol.H_bound.Y = 5.0 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 760 | kol.H_bound.ABC | kol.H_bound.ABC = 2.807354922057604 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 761 | kol.H_any_column_bound_unsorted | kol.H_any_column_bound_unsorted = 5.20945336562895 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 762 | kol.H_gaps | kol.H_gaps = [3.7756, 3.6379, 3.7431, 3.5902, 3.5979, 3.6603, 3.669] |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 763 | kol.completions_given_Q.1 | kol.completions_given_Q.1 = 376992 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 764 | kol.completions_given_Q.2 | kol.completions_given_Q.2 = 324632 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 765 | kol.completions_given_Q.3 | kol.completions_given_Q.3 = 278256 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 766 | kol.completions_given_Q.4 | kol.completions_given_Q.4 = 237336 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 767 | kol.completions_given_Q.5 | kol.completions_given_Q.5 = 201376 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 768 | kol.completions_given_Q.6 | kol.completions_given_Q.6 = 169911 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 769 | kol.completions_given_Q.7 | kol.completions_given_Q.7 = 142506 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 770 | kol.completions_given_Q.8 | kol.completions_given_Q.8 = 118755 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 771 | kol.completions_given_Q.9 | kol.completions_given_Q.9 = 98280 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 772 | kol.completions_given_Q.10 | kol.completions_given_Q.10 = 80730 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 773 | kol.completions_given_Q.11 | kol.completions_given_Q.11 = 65780 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 774 | kol.completions_given_Q.12 | kol.completions_given_Q.12 = 53130 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 775 | kol.completions_given_Q.13 | kol.completions_given_Q.13 = 42504 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 776 | kol.completions_given_Q.14 | kol.completions_given_Q.14 = 33649 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 777 | kol.completions_given_Q.15 | kol.completions_given_Q.15 = 26334 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 778 | kol.completions_given_Q.16 | kol.completions_given_Q.16 = 20349 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 779 | kol.completions_given_Q.17 | kol.completions_given_Q.17 = 15504 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 780 | kol.completions_given_Q.18 | kol.completions_given_Q.18 = 11628 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 781 | kol.completions_given_Q.19 | kol.completions_given_Q.19 = 8568 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 782 | kol.completions_given_Q.20 | kol.completions_given_Q.20 = 6188 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 783 | kol.completions_given_Q.21 | kol.completions_given_Q.21 = 4368 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 784 | kol.completions_given_Q.22 | kol.completions_given_Q.22 = 3003 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 785 | kol.completions_given_Q.23 | kol.completions_given_Q.23 = 2002 |  | W328 + 342 תת־קבוצות | מרחב ✅ |
| 786 | kol.bits_given_Q_mean | kol.bits_given_Q_mean = 17.309852248804777 |  | W328 + 342 תת־קבוצות | תיאור ✅ |
| 787 | kol.bits_A_unconditional | kol.bits_A_unconditional = 21.148665248295348 |  | W328 + 342 תת־קבוצות | מרחב ✅ |

### `math_compute/compute_all.py` (99)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 788 | §01 |  | ✓ | S11/D | מרחב ✅ |
| 789 | §01 |  | ✓ | S11/D | מרחב ✅ |
| 790 | §01 | 31^6 | ✓ | S11/D | מרחב ✅ |
| 791 | §01 | Vol(Δ) = 31^6 / 6! | ✗ | S11/D | הפרכה נכונה ✅ |
| 792 | §01 | N_A לפי מקטע | ✓ | S11/D | מרחב ✅ |
| 793 | §01 | שורות: סה״כ / S11 / חלון 328 | ✓ | S11/D | מרחב ✅ |
| 794 | §02 | E3: pos(Abc) ≤ 4 ⇔ R ≥ Abc (נבדק על כל שישייה 997 × 7 ערכי Abc) | ✓ | S11/D | דגימה ⛔ |
| 795 | §02 | E6: אין 5 עוקבים ⇔ (T−Q > 4) ∧ (y−W > 4) (כל שישייה 50) | ✓ | S11/D | דגימה ⛔ |
| 796 | §03 | Pass_E4 (Q ≤ 23) על D | ✓ | S11/D | מרחב ✅ |
| 797 | §03 | Pass_E5 (y ≥ 11) על D | ✓ | S11/D | מרחב ✅ |
| 798 | §03 | Pass_E6 (אין 5 עוקבים) על D | ✓ | S11/D | מרחב ✅ |
| 799 | §03 | Pass_E7 (41 ≤ Σ ≤ 182) על D | ✓ | S11/D | מרחב ✅ |
| 800 | §03 | Pass_E2 (Abc ∉ {R,T,y}) על D | ✓ | S11/D | מרחב ✅ |
| 801 | §03 | Pass_E3 (R ≥ Abc) על D | ✓ | S11/D | מרחב ✅ |
| 802 | §03 |  | ✓ | S11/D | מרחב ✅ |
| 803 | §03 |  | ✓ | S11/D | מרחב ✅ |
| 804 | §03 | 1749 / | ✓ | S11/D | מרחב ✅ |
| 805 | §03 | 1749 / | ✓ | S11/D | מרחב ✅ |
| 806 | §04 | Rank(A_gap) | ✓ | S11/D | טאוטולוגיה 🟥 |
| 807 | §04 | 1ᵀ·A_gap | ✓ | S11/D | טאוטולוגיה 🟥 |
| 808 | §04 | G = A_gap·x + b_gap תואם (Q−1, W−Q, …, 37−y) | ✓ | S11/D | טאוטולוגיה 🟥 |
| 809 | §04 | S = A_gap·x + b_slack תואם את וקטור ה־slack | ✓ | S11/D | טאוטולוגיה 🟥 |
| 810 | §04 | 1ᵀG = 1ᵀb_gap = 36 (S11) | ✓ | S11/D | טאוטולוגיה 🟥 |
| 811 | §04 | 1ᵀS = 1ᵀb_slack = 31 (S11) | ✓ | S11/D | טאוטולוגיה 🟥 |
| 812 | §04 | [0,1,1,1,1,1,0]·G = y − Q | ✓ | S11/D | טאוטולוגיה 🟥 |
| 813 | §05 | E_supp = מנייה מלאה של Δ (כל 222 התאים) | ✓ | S11/D | מרחב ✅ |
| 814 | §05 | סכומי שורות | ✓ | S11/D | מרחב ✅ |
| 815 | §05 | סכומי עמודות | ✓ | S11/D | מרחב ✅ |
| 816 | §05 | שורה 0 (Q): 37 תאים מול הנוסחה | ✓ | S11/D | מרחב ✅ |
| 817 | §05 | שורה 1 (W): 37 תאים מול הנוסחה | ✓ | S11/D | מרחב ✅ |
| 818 | §05 | שורה 2 (E): 37 תאים מול הנוסחה | ✓ | S11/D | מרחב ✅ |
| 819 | §05 | שורה 3 (R): 37 תאים מול הנוסחה | ✓ | S11/D | מרחב ✅ |
| 820 | §05 | שורה 4 (T): 37 תאים מול הנוסחה | ✓ | S11/D | מרחב ✅ |
| 821 | §05 | שורה 5 (y): 37 תאים מול הנוסחה | ✓ | S11/D | מרחב ✅ |
| 822 | §06 | מינימום / מקסימום תיאורטי | ✓ | S11/D | תיאור ✅ |
| 823 | §06 | טווח סכום תיאורטי | ✓ | S11/D | תיאור ✅ |
| 824 | §06 | S11 מינימום / מקסימום רכיבי | ✓ | S11/D | תיאור ✅ |
| 825 | §06 | S11 סכום: טווח, ממוצע, סטיית תקן | ✗ | S11/D | הפרכה נכונה ✅ |
| 826 | §06 | שישיות שמפרות E4 (Q > 23) | ✗ | S11/D | הפרכה נכונה ✅ |
| 827 | §06 | שישיות שמפרות E5 (y < 11) | ✓ | S11/D | תיאור ✅ |
| 828 | §06 | S11: שורות עם Q = 24 | ✓ | S11/D | תיאור ✅ |
| 829 | §06 | S11: שורות עם Abc ∈ {R,T,y} | ✓ | S11/D | תיאור ✅ |
| 830 | §07 | H1 (0..873), n=874 | ✓ | S11/D | קידוד z 🟥 |
| 831 | §07 | H2 (874..1748), n=875 | ✓ | S11/D | קידוד z 🟥 |
| 832 | §07 | זוגי, n=875 | ✓ | S11/D | קידוד z 🟥 |
| 833 | §07 | אי־זוגי, n=874 | ✓ | S11/D | קידוד z 🟥 |
| 834 | §07 | T1, n=583 | ✓ | S11/D | קידוד z 🟥 |
| 835 | §07 | T2, n=583 | ✓ | S11/D | קידוד z 🟥 |
| 836 | §07 | T3, n=583 | ✓ | S11/D | קידוד z 🟥 |
| 837 | §08 | ממוצעים אמפיריים | ✓ | S11/D | תיאור ✅ |
| 838 | §08 | ממוצעים תיאורטיים k·38/7 | ✓ | S11/D | תיאור ✅ |
| 839 | §08 | סטיות תקן | ✓ | S11/D | תיאור ✅ |
| 840 | §08 | ממוצעי מרווחים G | ✓ | S11/D | תיאור ✅ |
| 841 | §08 | תאים מסדר 2 (Q,W): תפוסים / 666, תדירות מקסימלית | ✓ | S11/D | תיאור ✅ |
| 842 | §08 | תאים מסדר 3 (Q,W,E): תפוסים / 7,770, תדירות מקסימלית | ✓ | S11/D | תיאור ✅ |
| 843 | §09 | שגיאה מקסימלית z / rank / Abc | ✓ | S11/D | מרחב ✅ |
| 844 | §09 | z ייחודיים ב־S11 | ✓ | S11/D | מרחב ✅ |
| 845 | §10 | 1ᵀ·ΔG = 0 בכל צעד | ✓ | S11/D | קידוד z 🟥 |
| 846 | §10 | Δz: ממוצע / סטיית תקן / מינ׳ / מקס׳ | ✓ | S11/D | קידוד z 🟥 |
| 847 | §10 | ‖Δx‖₁: ממוצע / מינ׳ / מקס׳ | ✓ | S11/D | קידוד z 🟥 |
| 848 | §10 | ‖Δx‖∞: ממוצע / מינ׳ / מקס׳ | ✓ | S11/D | קידוד z 🟥 |
| 849 | §10 | corr(z_t, Δz_t), S11 / חלון 328 בסדר כרונולוגי | ✗ | S11/D | הפרכה נכונה ✅ |
| 850 | §10 | corr(Δz_t, Δz_(t+1)), S11 | ✗ | S11/D | הפרכה נכונה ✅ |
| 851 | §10 | חלון 328 בסדר table7_sorted (מהחדש לישן): corr(z_t, Δz_t) / corr(Δz_t, Δz_(t+1)) | ✓ | S11/D | קידוד z 🟥 |
| 852 | §10 | חלון 328 בסדר כרונולוגי: corr(Δz_t, Δz_(t+1)) | — | S11/D | קידוד z 🟥 |
| 853 | §10 | corr(z_t − mean, Δ²z_t), S11 / חלון 328 (Δ²z_t = z_(t+1) − 2z_t + z_(t−1)) | ✓ | S11/D | קידוד z 🟥 |
| 854 | §10 | Δz ממוצע באינדקס זוגי / אי־זוגי, S11 | ✓ | S11/D | קידוד z 🟥 |
| 855 | §10 | Δz ממוצע באינדקס זוגי / אי־זוגי, חלון 328 | ✓ | S11/D | קידוד z 🟥 |
| 856 | §10 | אנרגיה בתדרים f > 0.25 (חצי עליון עד נייקוויסט), Δz: S11 / 328 | ✗ | S11/D | הפרכה נכונה ✅ |
| 857 | §10 | אותו מדד על z: S11 / 328 | — | S11/D | קידוד z 🟥 |
| 858 | §11 | μ_x אינוולוציה וסגור ב־Δ (מנייה מלאה) | ✓ | S11/D | מרחב ✅ |
| 859 | §11 | G(μ_x(x)) = J_rev·G(x) (מנייה מלאה) | ✓ | S11/D | מרחב ✅ |
| 860 | §11 | rank(μ_x(x)) = 2,324,783 − rank(x) (מנייה מלאה) | ✗ | S11/D | הפרכה נכונה ✅ |
| 861 | §11 | μ_K(Abc) = 8 − Abc אינוולוציה על 1..7 | ✓ | S11/D | מרחב ✅ |
| 862 | §11 | S11: μ_x(x) בתוך Δ עם ΣG = 36 ו־ΣS = 31 | ✓ | S11/D | מרחב ✅ |
| 863 | §11 | Aut(Δ × K) ≅ Z₂ × Z₂ | — | S11/D | מרחב ✅ |
| 864 | §12 | H_Simplex = log2(2,324,784) | ✗ | S11/D | הפרכה נכונה ✅ |
| 865 | §12 | H_Control = log2(7) | ✓ | S11/D | חשבון ✅ |
| 866 | §12 | H_Total = log2(16,273,488) | ✗ | S11/D | הפרכה נכונה ✅ |
| 867 | §12 | 6·log2(37) + log2(7) | ✗ | S11/D | הפרכה נכונה ✅ |
| 868 | §12 | רווח הדחיסה | ✗ | S11/D | הפרכה נכונה ✅ |
| 869 | §13 | Rank(X_coord) | ✓ | S11/D | תיאור ✅ |
| 870 | §13 | Det(X_coord[0:7, 0:7]) (שבע השורות הראשונות של S11 בסדר כרונולוגי) | ✓ | S11/D | תיאור ✅ |
| 871 | §13 | Rank(M_inc) | ✓ | S11/D | תיאור ✅ |
| 872 | §13 | M_inc·1 = 6 בכל שורה | ✓ | S11/D | תיאור ✅ |
| 873 | §13 | 5 הערכים הסינגולריים הגדולים | ✓ | S11/D | תיאור ✅ |
| 874 | §13 | הערך הסינגולרי הקטן | ✓ | S11/D | תיאור ✅ |
| 875 | §13 | Rank(M_full) | ✓ | S11/D | תיאור ✅ |
| 876 | §13 | M_inc·1₃₇ − 6·M_abc·1₇ = 0 | ✓ | S11/D | תיאור ✅ |
| 877 | §14 | גובה הסריג: Σ(top − bottom) | ✓ | S11/D | מרחב ✅ |
| 878 | §14 | rank(bottom) / rank(top) | ✓ | S11/D | מרחב ✅ |
| 879 | §14 | meet ו־join סגורים ב־Δ (כל הזוגות של S11) | ✓ | S11/D | מרחב ✅ |
| 880 | §14 | נוסחת מוביוס μ(x,y) = (−1)^Σ(y−x) כשכל הפרש ∈ {0,1} | ✗ | S11/D | הפרכה נכונה ✅ |
| 881 | §14 |  | ✓ | S11/D | מרחב ✅ |
| 882 | §15 | D2·x על S11: ממוצע / מינ׳ / מקס׳ | ✓ | S11/D | מרחב ✅ |
| 883 | §15 | z לבדו קובע את (x, Abc) | ✓ | S11/D | מרחב ✅ |
| 884 | §15 | 5 קואורדינטות + סכום השורה קובעים את x | ✓ | S11/D | מרחב ✅ |
| 885 | §15 | T_can(z) = (z+1) mod 16,273,488: מסלול סגור יחיד באורך | ✓ | S11/D | מרחב ✅ |
| 886 | §15 | ערכי z חוזרים ב־S11 | ✓ | S11/D | מרחב ✅ |

### `math_corrected/recompute_and_correct.py` (33)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 887 | self_check | Vol = 31^6/6! · שבר מדויק מול חילוק עשרוני | ✓ | D | חשבון ✅ |
| 888 | self_check | נדחו E4 = 7·C(14,6) · מנייה מול נוסחה | ✓ | D | מרחב ✅ |
| 889 | self_check | נדחו E5 = 7·C(10,6) · מנייה מול נוסחה | ✓ | D | מרחב ✅ |
| 890 | self_check | · D_eff | ✓ | D | מרחב ✅ |
| 891 | self_check | סטיית תקן של סכום השורה · numpy מול נוסחה ידנית | ✓ | D | מרחב ✅ |
| 892 | self_check | rank_colex(μ(x)) = 2,324,783 − rank_lex(x) · מנייה מלאה; הדירוג הלקסיקוגרפי לפי סדר itertools.combinations | ✓ | D | מרחב ✅ |
| 893 | self_check | rank_lex מחושב בנוסחה סגורה = מיקום ב־itertools (בדגימה כל 1,000) · נוסחה מול מיקום | ✓ | D | דגימה ⛔ |
| 894 | self_check | אנטרופיות · log2 מול ln/ln2, ו־H_total = H6 + H7 | ✓ | D | חשבון ✅ |
| 895 | self_check | נוסחת מוביוס מתוקנת מול חישוב רקורסיבי מדויק · 991 קטעים, 0 סטיות (בנוסחה המקורית: 79 סטיות) | ✓ | D | דגימה ⛔ |
| 896 | self_check | L(31) = C(37,6) · נוסחת ארהארט לסימפלקס | ✓ | D | מרחב ✅ |
| 897 | תיקון 01 | Vol(Δ) = 31^6 / 6! | תוקן | S11/D | הפרכה נכונה ✅ |
| 898 | תיקון 06 | סכום שורה ב־S11: ממוצע, סטיית תקן (מדגמית) | תוקן | S11/D | הפרכה נכונה ✅ |
| 899 | תיקון 06 | שישיות שמפרות E4 (Q > 23) | תוקן | S11/D | הפרכה נכונה ✅ |
| 900 | תיקון 06 | מפרים שנצפו ב־S11 | תוקן | S11/D | הפרכה נכונה ✅ |
| 901 | תיקון 07 | הגדרת חצאים וזוגי/אי־זוגי | תוקן | S11/D | הפרכה נכונה ✅ |
| 902 | תיקון 07 | z_std במבחני ההעברה | תוקן | S11/D | הפרכה נכונה ✅ |
| 903 | תיקון 10 | Corr(dz_t, dz_(t+1)), S11 | תוקן | S11/D | הפרכה נכונה ✅ |
| 904 | תיקון 10 | Corr(z_t, dz_t), חלון 328 | תוקן | S11/D | הפרכה נכונה ✅ |
| 905 | תיקון 10 | Nyquist_High_Freq_Energy | תוקן | S11/D | הפרכה נכונה ✅ |
| 906 | תיקון 11 | Dual_Rank | תוקן | S11/D | הפרכה נכונה ✅ |
| 907 | תיקון 11 | Aut(Δ × K) ≅ Z₂ × Z₂ | תוקן | S11/D | הפרכה נכונה ✅ |
| 908 | תיקון 12 | H_Simplex | תוקן | S11/D | הפרכה נכונה ✅ |
| 909 | תיקון 12 | H_Total | תוקן | S11/D | הפרכה נכונה ✅ |
| 910 | תיקון 12 | 6·log2(37) | תוקן | S11/D | הפרכה נכונה ✅ |
| 911 | תיקון 12 | Uncompressed | תוקן | S11/D | הפרכה נכונה ✅ |
| 912 | תיקון 12 | Lossless gain | תוקן | S11/D | הפרכה נכונה ✅ |
| 913 | תיקון 14 | Exact_Mobius_Function | תוקן | S11/D | הפרכה נכונה ✅ |
| 914 | תיקון טקסט | אופרטור המשלים | תוקן | S11/D | הפרכה נכונה ✅ |
| 915 | תיקון טקסט | Simplex_Volume | תוקן | S11/D | הפרכה נכונה ✅ |
| 916 | תיקון טקסט | "בהתאם לפולינומי ארהארט" | תוקן | S11/D | הפרכה נכונה ✅ |
| 917 | תיקון טקסט | E4 בטקסט מול סעיף 02 | תוקן | S11/D | הפרכה נכונה ✅ |
| 918 | תיקון טקסט | "1,749 שורות … תוך שמירה מלאה על כל אילוצי המעטפת" | תוקן | S11/D | הפרכה נכונה ✅ |
| 919 | תיקון טקסט | E1 כחלק מ־Φ_Total(x, Abc) | תוקן | S11/D | הפרכה נכונה ✅ |

### `signature/verify_signature.py` (22)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 920 | תחום | תחום · | ✓ | D/S11 | מרחב ✅ |
| 921 | תחום | תחום · | ✓ | D/S11 | מרחב ✅ |
| 922 | rank | rank · טווח rank על כל Δ | ✓ | D/S11 | מרחב ✅ |
| 923 | rank | rank · rank חד־חד־ערכי ועל ל־[0, 2,324,783] | ✓ | D/S11 | מרחב ✅ |
| 924 | z | z · טווח z על כל D | ✓ | D/S11 | מרחב ✅ |
| 925 | z | z · z חד־חד־ערכי ועל: z ממוין = 0, 1, …, 16,273,487 | ✓ | D/S11 | מרחב ✅ |
| 926 | הפיכות | הפיכות · ABC = (z mod 7) + 1 על כל D | ✓ | D/S11 | מרחב ✅ |
| 927 | הפיכות | הפיכות · rank = ⌊z / 7⌋ על כל D | ✓ | D/S11 | מרחב ✅ |
| 928 | הפיכות | הפיכות · x משוחזר מ־⌊z/7⌋ זהה ל־x המקורי על כל D | ✓ | D/S11 | מרחב ✅ |
| 929 | Φ_Total | Φ_Total · ΣG = 36 בכל נקודה של Δ | ✓ | D/S11 | טאוטולוגיה 🟥 |
| 930 | Φ_Total | Φ_Total · ΣS = 31 בכל נקודה של Δ | ✓ | D/S11 | טאוטולוגיה 🟥 |
| 931 | Φ_Total | Φ_Total · מספר המצבים שעוברים E2–E7 על D | ✓ | D/S11 | מרחב ✅ |
| 932 | Φ_Total | Φ_Total · E1 (ייחודיות שורה) | — | D/S11 | מרחב ✅ |
| 933 | S11 | S11 · z של כל שורה בטווח ותואם לקובץ שלב 2 | ✓ | D/S11 | נתונים ✅ |
| 934 | S11 | S11 · E1: אין שורות כפולות | ✓ | D/S11 | נתונים ✅ |
| 935 | S11 | S11 · E2 ABC ∉ {R,T,y} | ✗ | D/S11 | הפרכה נכונה ✅ |
| 936 | S11 | S11 · E3 R ≥ ABC | ✓ | D/S11 | נתונים ✅ |
| 937 | S11 | S11 · E4 Q ≤ 23 | ✗ | D/S11 | הפרכה נכונה ✅ |
| 938 | S11 | S11 · E5 y ≥ 11 | ✓ | D/S11 | נתונים ✅ |
| 939 | S11 | S11 · E6 אין 5 עוקבים | ✗ | D/S11 | הפרכה נכונה ✅ |
| 940 | S11 | S11 · E7 41 ≤ Σ ≤ 182 | ✗ | D/S11 | הפרכה נכונה ✅ |
| 941 | S11 | S11 · Φ_Total (E1–E7) מתקיים בכל שורות S11 | ✗ | D/S11 | הפרכה נכונה ✅ |

### `verify_claims/verify_formulas.py` (15)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 942 | Total_Phase_Space = comb(37,6)*7 = 16,273,488 | Total_Phase_Space = comb(37,6)*7 = 16,273,488 · 16273488 | ✓ | D/S11 | מרחב ✅ |
| 943 | Simplex_Volume = 31^6/6! = 108,211.77 | Simplex_Volume = 31^6/6! = 108,211.77 · 1,232,644.00 | ✗ | D/S11 | הפרכה נכונה ✅ |
| 944 | Shannon_Entropy_Bits = log2(16,273,488) = 23.956 | Shannon_Entropy_Bits = log2(16,273,488) = 23.956 · 23.956 | ✓ | D/S11 | מרחב ✅ |
| 945 | Gap_Sum_Identity = 36 | Gap_Sum_Identity = 36 · כל 2,324,784 השישיות: True | ✓ | D/S11 | נתונים ✅ |
| 946 | Slack_Sum_Identity = 31 | Slack_Sum_Identity = 31 · כל המרחב: True | ✓ | D/S11 | נתונים ✅ |
| 947 | Internal_Gaps_Sum = y − Q | Internal_Gaps_Sum = y − Q · כל המרחב: True | ✓ | D/S11 | נתונים ✅ |
| 948 | Colex_Rank: התאמה חד־חד־ערכית ועל ל־0..C(37,6)−1 | Colex_Rank: התאמה חד־חד־ערכית ועל ל־0..C(37,6)−1 · True | ✓ | D/S11 | מרחב ✅ |
| 949 | Global_Address_z = 7·rank + (ABC − 1) | Global_Address_z = 7·rank + (ABC − 1) · זהה לקובץ השלב הקודם: 1749/1749 | ✓ | D/S11 | נתונים ✅ |
| 950 | Recover_ABC = (z % 7) + 1 | Recover_ABC = (z % 7) + 1 · 1749/1749 | ✓ | D/S11 | נתונים ✅ |
| 951 | Unrank_Index = z // 7 (= rank) | Unrank_Index = z // 7 (= rank) · 1749/1749 | ✓ | D/S11 | נתונים ✅ |
| 952 | Complement_Operator mu(x) = 38 − x: אינוולוציה וסגור במרחב | Complement_Operator mu(x) = 38 − x: אינוולוציה וסגור במרחב · כל המרחב: אינוולוציה True, נשאר ב־1..37 True | ✓ | D/S11 | נתונים ✅ |
| 953 | Support_Polynomial N_k(v) = comb(v−1,k)·comb(37−v,5−k), k = 0..5 (מקום k+1) | Support_Polynomial N_k(v) = comb(v−1,k)·comb(37−v,5−k), k = 0..5 (מקום k+1) · מול מנייה מלאה: True | ✓ | D/S11 | מרחב ✅ |
| 954 | Boolean_Filter | Boolean_Filter · S11: 1749/1749 | ✓ | D/S11 | נתונים ✅ |
| 955 | סריג: meet ו־join רכיביים של שתי שורות נשארים ממוינים ובתוך 1..37 | סריג: meet ו־join רכיביים של שתי שורות נשארים ממוינים ובתוך 1..37 · 1,528,626 זוגות: meet True, join True | ✓ | D/S11 | מרחב ✅ |
| 956 | דטרמיננטה 41,688 של תת־מטריצה 7×7 | דטרמיננטה 41,688 של תת־מטריצה 7×7 · לא צוין מאילו 7 שורות נבנתה, ולכן אי אפשר לשחזר | ✗ | D/S11 | הפרכה נכונה ✅ |

### `verify_claims/verify_s11_claims.py` (35)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 957 | S11 | מספר שורות S11 = 1749 | ✓ | S11 | תיאור ✅ |
| 958 | S11 | N_viable = 16273488 | ✓ | S11 | תיאור ✅ |
| 959 | S11 | נפח הסימפלקס 31^6/6! = 1,232,644.00 | ✗ | S11 | הפרכה נכונה ✅ |
| 960 | S11 | אנטרופיה log2 N = 23.956 | ✓ | S11 | תיאור ✅ |
| 961 | S11 | log2 C(37,6) + log2 7 = 21.149 + 2.807 | ✓ | S11 | תיאור ✅ |
| 962 | S11 | כיסוי n/N = 0.010748% | ✓ | S11 | תיאור ✅ |
| 963 | S11 | סכום מרווחים = 36 בכל השורות = {36} | ✓ | S11 | טאוטולוגיה 🟥 |
| 964 | S11 | סכום slack = 31 בכל השורות = {31} | ✓ | S11 | טאוטולוגיה 🟥 |
| 965 | S11 | טווח Q = 1–24 | ✓ | S11 | תיאור ✅ |
| 966 | S11 | טווח y = 11–37 | ✓ | S11 | תיאור ✅ |
| 967 | S11 | טווח סכום הששייה = 39–187 | ✓ | S11 | תיאור ✅ |
| 968 | S11 | ממוצע / סטיית תקן Q = 5.48 / 4.36 | ✓ | S11 | תיאור ✅ |
| 969 | S11 | ממוצע / סטיית תקן W = 10.92 / 5.59 | ✓ | S11 | תיאור ✅ |
| 970 | S11 | ממוצע / סטיית תקן E = 16.31 / 6.18 | ✓ | S11 | תיאור ✅ |
| 971 | S11 | ממוצע / סטיית תקן R = 21.66 / 6.00 | ✓ | S11 | תיאור ✅ |
| 972 | S11 | ממוצע / סטיית תקן T = 27.15 / 5.46 | ✓ | S11 | תיאור ✅ |
| 973 | S11 | ממוצע / סטיית תקן y = 32.62 / 4.19 | ✓ | S11 | תיאור ✅ |
| 974 | S11 | ממוצעי מרווחים g1..g7 = 4.48, 5.44, 5.38, 5.35, 5.50, 5.47, 4.38 | ✓ | S11 | תיאור ✅ |
| 975 | S11 | ממוצע rank: חצי ראשון / שני = 1,148,831.9 / 1,184,299.7 | ✓ | S11 | קידוד z 🟥 |
| 976 | S11 | ממוצע rank: זוגי / אי־זוגי = 1,172,609.9 / 1,160,508.4 | ✓ | S11 | קידוד z 🟥 |
| 977 | S11 | Δz: ממוצע / סטיית תקן = 5,139.65 / 6,499,365.24 | ✓ | S11 | קידוד z 🟥 |
| 978 | S11 | Δz: מינימום / מקסימום = -16,189,066 / 15,706,594 | ✓ | S11 | קידוד z 🟥 |
| 979 | S11 | corr(z_t, Δz) = -0.6942 | ✓ | S11 | קידוד z 🟥 |
| 980 | S11 | הצפוי מתמטית ל־corr(z_t, z_(t+1) − z_t) כש־z_t בלתי תלויים ובעלי אותה שונות = -0.7071 | ✓ | S11 | הסתברותי ⛔ |
| 981 | S11 | z ייחודיים = 1749 | ✓ | S11 | תיאור ✅ |
| 982 | S11 | מספר צפוי של כפילויות z בין 1,749 נקודות מתוך 16,273,488 (יום הולדת) = 0.094 | ✓ | S11 | הסתברותי ⛔ |
| 983 | S11 | z = 7·rank + (Abc−1) בכל השורות = 0 | ✓ | S11 | טאוטולוגיה 🟥 |
| 984 | S11 | דרגת המטריצה [Q..y, ABC] = 7 | ✓ | S11 | תיאור ✅ |
| 985 | S11 | מינימום רכיבי = [1, 2, 3, 4, 7, 11] | ✓ | S11 | תיאור ✅ |
| 986 | S11 | מקסימום רכיבי = [24, 32, 34, 35, 36, 37] | ✓ | S11 | תיאור ✅ |
| 987 | S11 | משלים לדוגמה עם μ = 39 − x = [8, 13, 18, 20, 22, 37] | ✓ | S11 | תיאור ✅ |
| 988 | S11 | משלים לדוגמה עם μ = 38 − x (ההגדרה הנכונה ל־N_A = 37: μ(x) = N_A + 1 − x) = [7, 12, 17, 19, 21, 36] | ✓ | S11 | תיאור ✅ |
| 989 | S11 | μ = 39 − x נשאר בתוך 1..37 בכל השורות = 1441/1749 | ✗ | S11 | הפרכה נכונה ✅ |
| 990 | S11 | μ = 38 − x נשאר בתוך 1..37 בכל השורות = 1749/1749 | ✓ | S11 | תיאור ✅ |
| 991 | S11 | E: Abc ∈ {R, T, y} ב־S11 = 2 | ✓ | S11 | תיאור ✅ |

### `blind_audit T01–T19` (323)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 992 | T01 | N_A = 37 K = 7 |  | S11/D | מרחב ✅ |
| 993 | T01 | \|Delta\| by full enumeration (itertools.combinations) = 2324784 |  | S11/D | מרחב ✅ |
| 994 | T01 | \|Delta\| by nested-loop enumeration = 2324784 |  | S11/D | מרחב ✅ |
| 995 | T01 | C(37,6) = 2324784 |  | S11/D | מרחב ✅ |
| 996 | T01 | \|Delta\| enumeration == C(37,6): True |  | S11/D | מרחב ✅ |
| 997 | T01 | \|K\| = \|{1..7}\| = 7 |  | S11/D | מרחב ✅ |
| 998 | T01 | \|D\| enumeration-based (sum over Abc of enumerated \|Delta\|) = 16273488 |  | S11/D | טאוטולוגיה 🟥 |
| 999 | T01 | \|D\| = 7*C(37,6) = 16273488 |  | S11/D | מרחב ✅ |
| 1000 | T01 | equal: True |  | S11/D | מרחב ✅ |
| 1001 | T02 | 31^6 = 887503681 |  | S11/D | חשבון ✅ |
| 1002 | T02 | 6! = 720 |  | S11/D | חשבון ✅ |
| 1003 | T02 | exact fraction (reduced) = 887503681/720 |  | S11/D | חשבון ✅ |
| 1004 | T02 | decimal (12 places) = 1232644.001388888889 |  | S11/D | חשבון ✅ |
| 1005 | T03 | total data rows in file = 4558 |  | 4558 | תיאור ✅ |
| 1006 | T03 | rows with no segment = 0 |  | 4558 | תיאור ✅ |
| 1007 | T03 | S1: rows = 170 (range 1968-09-03..1971-11-30; observed first 1968-09-03 last 1971-11-30) |  | 4558 | תיאור ✅ |
| 1008 | T03 | S2: rows = 3 (range 1971-12-07..1971-12-21; observed first 1971-12-07 last 1971-12-21) |  | 4558 | תיאור ✅ |
| 1009 | T03 | S3: rows = 521 (range 1972-01-04..1982-01-12; observed first 1972-01-04 last 1982-01-12) |  | 4558 | תיאור ✅ |
| 1010 | T03 | S4: rows = 230 (range 1982-01-19..1986-06-10; observed first 1982-01-19 last 1986-06-10) |  | 4558 | תיאור ✅ |
| 1011 | T03 | S5: rows = 230 (range 1986-06-17..1990-11-06; observed first 1986-06-17 last 1990-11-06) |  | 4558 | תיאור ✅ |
| 1012 | T03 | S6: rows = 147 (range 1990-11-13..1993-09-07; observed first 1990-11-13 last 1993-09-07) |  | 4558 | תיאור ✅ |
| 1013 | T03 | S7: rows = 354 (range 1993-09-14..2000-07-04; observed first 1993-09-14 last 2000-07-04) |  | 4558 | תיאור ✅ |
| 1014 | T03 | S8: rows = 384 (range 2000-07-08..2004-03-09; observed first 2000-07-08 last 2004-03-09) |  | 4558 | תיאור ✅ |
| 1015 | T03 | S9: rows = 549 (range 2004-03-12..2009-02-24; observed first 2004-03-12 last 2009-02-24) |  | 4558 | תיאור ✅ |
| 1016 | T03 | S10: rows = 221 (range 2009-02-28..2011-03-01; observed first 2009-02-28 last 2011-03-01) |  | 4558 | תיאור ✅ |
| 1017 | T03 | S11: rows = 1749 (range 2011-03-05..2026-11-07; observed first 2011-03-05 last 2026-11-07) |  | 4558 | תיאור ✅ |
| 1018 | T03 | sum over segments = 4558 |  | 4558 | תיאור ✅ |
| 1019 | T03 | W328 (id 3649..3976): rows = 328 |  | 4558 | תיאור ✅ |
| 1020 | T03 | W328 first date = 2024-01-02 last date = 2026-10-17 |  | 4558 | תיאור ✅ |
| 1021 | T03 | W328 id min/max present = 3649 3976 |  | 4558 | תיאור ✅ |
| 1022 | T03 | W328 segments: ['S11'] |  | 4558 | תיאור ✅ |
| 1023 | T04 | S1: n=170 N_A(given)=39 obs max(Q..y)=39 obs min(Q..y)=1 obs max Abc=39 obs min Abc=1 K(given)=39 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1024 | T04 | S2: n=3 N_A(given)=36 obs max(Q..y)=36 obs min(Q..y)=2 obs max Abc=8 obs min Abc=1 K(given)=8 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with any  |  | 4558 | נתונים ✅ |
| 1025 | T04 | S3: n=521 N_A(given)=39 obs max(Q..y)=39 obs min(Q..y)=1 obs max Abc=39 obs min Abc=1 K(given)=39 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1026 | T04 | S4: n=230 N_A(given)=40 obs max(Q..y)=40 obs min(Q..y)=1 obs max Abc=40 obs min Abc=1 K(given)=40 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1027 | T04 | S5: n=230 N_A(given)=42 obs max(Q..y)=42 obs min(Q..y)=1 obs max Abc=42 obs min Abc=1 K(given)=42 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1028 | T04 | S6: n=147 N_A(given)=45 obs max(Q..y)=45 obs min(Q..y)=1 obs max Abc=45 obs min Abc=1 K(given)=45 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1029 | T04 | S7: n=354 N_A(given)=49 obs max(Q..y)=49 obs min(Q..y)=1 obs max Abc=49 obs min Abc=1 K(given)=49 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1030 | T04 | S8: n=384 N_A(given)=45 obs max(Q..y)=45 obs min(Q..y)=1 obs max Abc=45 obs min Abc=1 K(given)=45 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1031 | T04 | S9: n=549 N_A(given)=34 obs max(Q..y)=34 obs min(Q..y)=1 obs max Abc=10 obs min Abc=1 K(given)=10 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1032 | T04 | S10: n=221 N_A(given)=37 obs max(Q..y)=37 obs min(Q..y)=1 obs max Abc=8 obs min Abc=1 K(given)=8 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with a |  | 4558 | נתונים ✅ |
| 1033 | T04 | S11: n=1749 N_A(given)=37 obs max(Q..y)=37 obs min(Q..y)=1 obs max Abc=7 obs min Abc=1 K(given)=7 rows with any value>N_A or Abc>K = 0 [value>N_A: 0, Abc>K: 0] rows with  |  | 4558 | נתונים ✅ |
| 1034 | T05 | Phi_Axiomatic pass = 1749 fail = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1035 | T05 | E1: distinct (x,Abc) keys = 1749 ; duplicate groups (keys occurring >1) = 0 ; rows that are repeats (2nd+ occurrence) = 0 ; rows in any duplicate group = 0 |  | S11/D | נתונים ✅ |
| 1036 | T05 | E1 pass (first occurrence kept) = 1749 ; E1 pass (rows not in any duplicate group) = 1749 |  | S11/D | נתונים ✅ |
| 1037 | T05 | E2 pass = 1747 fail = 2 |  | S11/D | נתונים ✅ |
| 1038 | T05 | E3 pos-form (tie: Abc before equal values) pass = 1749 fail = 0 |  | S11/D | נתונים ✅ |
| 1039 | T05 | E3 pos-form (tie: Abc after equal values) pass = 1747 fail = 2 |  | S11/D | נתונים ✅ |
| 1040 | T05 | E3 R>=Abc form pass = 1749 fail = 0 |  | S11/D | נתונים ✅ |
| 1041 | T05 | E3 disagreements pos(before) vs R>=Abc = 0 ; pos(after) vs R>=Abc = 2 |  | S11/D | נתונים ✅ |
| 1042 | T05 | E4 pass = 1748 fail = 1 |  | S11/D | נתונים ✅ |
| 1043 | T05 | E5 pass = 1749 fail = 0 |  | S11/D | נתונים ✅ |
| 1044 | T05 | E6 pass = 1748 fail = 1 |  | S11/D | נתונים ✅ |
| 1045 | T05 | E7 pass = 1746 fail = 3 |  | S11/D | נתונים ✅ |
| 1046 | T05 | Conjunction Phi & E1(first-occurrence) & E2 & E3(R>=Abc) & E4..E7 pass = 1743 |  | S11/D | נתונים ✅ |
| 1047 | T05 | Conjunction Phi & E1(no-dup-group) & E2 & E3(R>=Abc) & E4..E7 pass = 1743 |  | S11/D | נתונים ✅ |
| 1048 | T05 | Conjunction Phi & E1(first-occurrence) & E2 & E3(pos-before) & E4..E7 pass = 1743 |  | S11/D | נתונים ✅ |
| 1049 | T05 | Conjunction Phi & E1(no-dup-group) & E2 & E3(pos-before) & E4..E7 pass = 1743 |  | S11/D | נתונים ✅ |
| 1050 | T05 | Conjunction Phi & E1(first-occurrence) & E2 & E3(pos-after) & E4..E7 pass = 1743 |  | S11/D | נתונים ✅ |
| 1051 | T05 | Conjunction Phi & E1(no-dup-group) & E2 & E3(pos-after) & E4..E7 pass = 1743 |  | S11/D | נתונים ✅ |
| 1052 | T05 | S11 rows with Q <= 24 = 1749 |  | S11/D | נתונים ✅ |
| 1053 | T05 | idx 51 date 2011-08-30 id 2285 x=[1, 2, 3, 5, 22, 28] Abc=5 failed: E2,E3pos-after |  | S11/D | נתונים ✅ |
| 1054 | T05 | idx 278 date 2013-09-15 id 2512 x=[1, 3, 4, 6, 12, 13] Abc=4 failed: E7 |  | S11/D | נתונים ✅ |
| 1055 | T05 | idx 440 date 2015-04-04 id 2674 x=[7, 32, 33, 34, 35, 36] Abc=2 failed: E6 |  | S11/D | נתונים ✅ |
| 1056 | T05 | idx 473 date 2015-07-28 id 2707 x=[24, 27, 30, 34, 35, 37] Abc=5 failed: E4,E7 |  | S11/D | נתונים ✅ |
| 1057 | T05 | idx 1103 date 2021-04-12 id 3337 x=[2, 5, 6, 7, 15, 30] Abc=7 failed: E2,E3pos-after |  | S11/D | נתונים ✅ |
| 1058 | T05 | idx 1288 date 2022-11-01 id 3522 x=[2, 3, 4, 5, 11, 15] Abc=3 failed: E7 |  | S11/D | נתונים ✅ |
| 1059 | T05 | number of rows failing at least one filter/variant = 6 |  | S11/D | נתונים ✅ |
| 1060 | T06 | \|Delta\| = 2324784 \|D\| = 16273488 |  | S11/D | מרחב ✅ |
| 1061 | T06 | E2 (over D): pass=16256982 reject=16506 pass%=99.898571 reject%=0.101429 (over 16273488) |  | S11/D | מרחב ✅ |
| 1062 | T06 | E3 pos-before (over D): pass=16263286 reject=10202 pass%=99.937309 reject%=0.062691 (over 16273488) |  | S11/D | מרחב ✅ |
| 1063 | T06 | E3 pos-after (over D): pass=16247424 reject=26064 pass%=99.839838 reject%=0.160162 (over 16273488) |  | S11/D | מרחב ✅ |
| 1064 | T06 | E3 R>=Abc (over D): pass=16263286 reject=10202 pass%=99.937309 reject%=0.062691 (over 16273488) |  | S11/D | מרחב ✅ |
| 1065 | T06 | E4 (over Delta): pass=2321781 reject=3003 pass%=99.870827 reject%=0.129173 (over 2324784) |  | S11/D | מרחב ✅ |
| 1066 | T06 | E4 (over D, x7): pass=16252467 reject=21021 pass%=99.870827 reject%=0.129173 (over 16273488) |  | S11/D | מרחב ✅ |
| 1067 | T06 | E5 (over Delta): pass=2324574 reject=210 pass%=99.990967 reject%=0.009033 (over 2324784) |  | S11/D | מרחב ✅ |
| 1068 | T06 | E5 (over D, x7): pass=16272018 reject=1470 pass%=99.990967 reject%=0.009033 (over 16273488) |  | S11/D | מרחב ✅ |
| 1069 | T06 | E6 (over Delta): pass=2323760 reject=1024 pass%=99.955953 reject%=0.044047 (over 2324784) |  | S11/D | מרחב ✅ |
| 1070 | T06 | E6 (over D, x7): pass=16266320 reject=7168 pass%=99.955953 reject%=0.044047 (over 16273488) |  | S11/D | מרחב ✅ |
| 1071 | T06 | E7 (over Delta): pass=2320332 reject=4452 pass%=99.808498 reject%=0.191502 (over 2324784) |  | S11/D | מרחב ✅ |
| 1072 | T06 | E7 (over D, x7): pass=16242324 reject=31164 pass%=99.808498 reject%=0.191502 (over 16273488) |  | S11/D | מרחב ✅ |
| 1073 | T06 | \|Delta_eff\| (E4&E5&E6&E7) = 2318040 |  | S11/D | מרחב ✅ |
| 1074 | T06 | \|D_eff\| (E2..E7, E3 as R>=Abc) = 16202683 |  | S11/D | מרחב ✅ |
| 1075 | T06 | \|D_eff\| (E2..E7, E3 as pos-before) = 16202683 |  | S11/D | מרחב ✅ |
| 1076 | T06 | \|D_eff\| (E2..E7, E3 as pos-after) = 16202683 |  | S11/D | מרחב ✅ |
| 1077 | T06 | n_S11 = 1749 |  | S11/D | חשבון ✅ |
| 1078 | T06 | n_S11/\|D\| = 0.0001074754 = 0.0107475423 % |  | S11/D | חשבון ✅ |
| 1079 | T06 | n_S11/\|D_eff\| (E3 as R>=Abc) = 0.0001079451 = 0.0107945085 % |  | S11/D | חשבון ✅ |
| 1080 | T06 | n_S11/\|D_eff\| (E3 as pos-before) = 0.0001079451 = 0.0107945085 % |  | S11/D | חשבון ✅ |
| 1081 | T06 | n_S11/\|D_eff\| (E3 as pos-after) = 0.0001079451 = 0.0107945085 % |  | S11/D | חשבון ✅ |
| 1082 | T06 | E3 pos-form vs R>=Abc disagreements over D: tie-before = 0 tie-after = 15862 |  | S11/D | מרחב ✅ |
| 1083 | T06 | sum(G)==36 failures over Delta = 0 |  | S11/D | מרחב ✅ |
| 1084 | T06 | sum(S)==31 failures over Delta = 0 |  | S11/D | מרחב ✅ |
| 1085 | T07 | rank(A_gap) = 6 |  | S11/D | טאוטולוגיה 🟥 |
| 1086 | T07 | 1_7^T A_gap = [0, 0, 0, 0, 0, 0] |  | S11/D | טאוטולוגיה 🟥 |
| 1087 | T07 | rows with sum(G)==36 = 1749 of 1749 |  | S11/D | טאוטולוגיה 🟥 |
| 1088 | T07 | rows with sum(S)==31 = 1749 of 1749 |  | S11/D | טאוטולוגיה 🟥 |
| 1089 | T07 | rows with [0,1,1,1,1,1,0].G == y-Q = 1749 of 1749 |  | S11/D | טאוטולוגיה 🟥 |
| 1090 | T07 | rows with any negative G = 0 ; any negative S = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1091 | T08 | E_supp (formula), rows k=0..5, columns v=1..37: |  | S11/D | מרחב ✅ |
| 1092 | T08 | k=0: [376992, 324632, 278256, 237336, 201376, 169911, 142506, 118755, 98280, 80730, 65780, 53130, 42504, 33649, 26334, 20349, 15504, 11628, 8568, 6188, 4368, 3003, 2002,  |  | S11/D | מרחב ✅ |
| 1093 | T08 | k=1: [0, 52360, 92752, 122760, 143840, 157325, 164430, 166257, 163800, 157950, 149500, 139150, 127512, 115115, 102410, 89775, 77520, 65892, 55080, 45220, 36400, 28665, 22 |  | S11/D | מרחב ✅ |
| 1094 | T08 | k=2: [0, 0, 5984, 16368, 29760, 44950, 60900, 76734, 91728, 105300, 117000, 126500, 133584, 138138, 140140, 139650, 136800, 131784, 124848, 116280, 106400, 95550, 84084,  |  | S11/D | מרחב ✅ |
| 1095 | T08 | k=3: [0, 0, 0, 528, 1984, 4650, 8700, 14210, 21168, 29484, 39000, 49500, 60720, 72358, 84084, 95550, 106400, 116280, 124848, 131784, 136800, 139650, 140140, 138138, 13358 |  | S11/D | מרחב ✅ |
| 1096 | T08 | k=4: [0, 0, 0, 0, 32, 155, 450, 1015, 1960, 3402, 5460, 8250, 11880, 16445, 22022, 28665, 36400, 45220, 55080, 65892, 77520, 89775, 102410, 115115, 127512, 139150, 149500 |  | S11/D | מרחב ✅ |
| 1097 | T08 | k=5: [0, 0, 0, 0, 0, 1, 6, 21, 56, 126, 252, 462, 792, 1287, 2002, 3003, 4368, 6188, 8568, 11628, 15504, 20349, 26334, 33649, 42504, 53130, 65780, 80730, 98280, 118755, 1 |  | S11/D | מרחב ✅ |
| 1098 | T08 | E_supp (enumeration): |  | S11/D | מרחב ✅ |
| 1099 | T08 | k=0: [376992, 324632, 278256, 237336, 201376, 169911, 142506, 118755, 98280, 80730, 65780, 53130, 42504, 33649, 26334, 20349, 15504, 11628, 8568, 6188, 4368, 3003, 2002,  |  | S11/D | מרחב ✅ |
| 1100 | T08 | k=1: [0, 52360, 92752, 122760, 143840, 157325, 164430, 166257, 163800, 157950, 149500, 139150, 127512, 115115, 102410, 89775, 77520, 65892, 55080, 45220, 36400, 28665, 22 |  | S11/D | מרחב ✅ |
| 1101 | T08 | k=2: [0, 0, 5984, 16368, 29760, 44950, 60900, 76734, 91728, 105300, 117000, 126500, 133584, 138138, 140140, 139650, 136800, 131784, 124848, 116280, 106400, 95550, 84084,  |  | S11/D | מרחב ✅ |
| 1102 | T08 | k=3: [0, 0, 0, 528, 1984, 4650, 8700, 14210, 21168, 29484, 39000, 49500, 60720, 72358, 84084, 95550, 106400, 116280, 124848, 131784, 136800, 139650, 140140, 138138, 13358 |  | S11/D | מרחב ✅ |
| 1103 | T08 | k=4: [0, 0, 0, 0, 32, 155, 450, 1015, 1960, 3402, 5460, 8250, 11880, 16445, 22022, 28665, 36400, 45220, 55080, 65892, 77520, 89775, 102410, 115115, 127512, 139150, 149500 |  | S11/D | מרחב ✅ |
| 1104 | T08 | k=5: [0, 0, 0, 0, 0, 1, 6, 21, 56, 126, 252, 462, 792, 1287, 2002, 3003, 4368, 6188, 8568, 11628, 15504, 20349, 26334, 33649, 42504, 53130, 65780, 80730, 98280, 118755, 1 |  | S11/D | מרחב ✅ |
| 1105 | T08 | differing cells = 0 |  | S11/D | מרחב ✅ |
| 1106 | T08 | row sums (formula) = [2324784, 2324784, 2324784, 2324784, 2324784, 2324784] |  | S11/D | מרחב ✅ |
| 1107 | T08 | row sums (enum) = [2324784, 2324784, 2324784, 2324784, 2324784, 2324784] |  | S11/D | מרחב ✅ |
| 1108 | T08 | column sums (formula) = [376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 3 |  | S11/D | מרחב ✅ |
| 1109 | T08 | column sums (enum) = [376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 3769 |  | S11/D | מרחב ✅ |
| 1110 | T08 | C(36,5) = 376992 |  | S11/D | מרחב ✅ |
| 1111 | T08 | C(37,6) = 2324784 |  | S11/D | מרחב ✅ |
| 1112 | T08 | Ehrhart L(31) = C(37,6) formula = 2324784 ; DP lattice count = 2324784 |  | S11/D | מרחב ✅ |
| 1113 | T08 | \|Delta\| (enumeration) = 2324784 ; L(31)==\|Delta\|: True |  | S11/D | מרחב ✅ |
| 1114 | T09 | Delta Q: min=1 max=32 |  | S11/D | מרחב ✅ |
| 1115 | T09 | Delta W: min=2 max=33 |  | S11/D | מרחב ✅ |
| 1116 | T09 | Delta E: min=3 max=34 |  | S11/D | מרחב ✅ |
| 1117 | T09 | Delta R: min=4 max=35 |  | S11/D | מרחב ✅ |
| 1118 | T09 | Delta T: min=5 max=36 |  | S11/D | מרחב ✅ |
| 1119 | T09 | Delta y: min=6 max=37 |  | S11/D | מרחב ✅ |
| 1120 | T09 | Delta row sum: min = 21 max = 207 |  | S11/D | מרחב ✅ |
| 1121 | T09 | S11 n = 1749 |  | S11/D | תיאור ✅ |
| 1122 | T09 | S11 Q: min=1 max=24 |  | S11/D | תיאור ✅ |
| 1123 | T09 | S11 W: min=2 max=32 |  | S11/D | תיאור ✅ |
| 1124 | T09 | S11 E: min=3 max=34 |  | S11/D | תיאור ✅ |
| 1125 | T09 | S11 R: min=4 max=35 |  | S11/D | תיאור ✅ |
| 1126 | T09 | S11 T: min=7 max=36 |  | S11/D | תיאור ✅ |
| 1127 | T09 | S11 y: min=11 max=37 |  | S11/D | תיאור ✅ |
| 1128 | T09 | S11 Abc: min=1 max=7 |  | S11/D | תיאור ✅ |
| 1129 | T09 | S11 row sum: min = 39 max = 187 mean = 114.141223556318 std(ddof=0) = 24.468344770655 std(ddof=1) = 24.475342724401 |  | S11/D | תיאור ✅ |
| 1130 | T09 | Delta tuples with Q > 23 (enumeration) = 3003 ; C(13,6) = 1716 match: False ; C(14,6) = 3003 match: True |  | S11/D | מרחב ✅ |
| 1131 | T09 | Delta tuples with y < 11 (enumeration) = 210 ; C(10,6) = 210 match: True |  | S11/D | מרחב ✅ |
| 1132 | T09 | States (x7): Q>23 -> 21021 ; 7*C(13,6) = 12012 ; 7*C(14,6) = 21021 |  | S11/D | מרחב ✅ |
| 1133 | T09 | States (x7): y<11 -> 1470 ; 7*C(10,6) = 1470 |  | S11/D | מרחב ✅ |
| 1134 | T10 | (note: 'last 875' / 'last 874' are taken as the remaining rows after the first part) |  | S11/D | קידוד z 🟥 |
| 1135 | T10 | halves A: first 874: n=874 sumG set=[36] sumS set=[31] mean z=8044098.235697940923 std z ddof0=4759553.417079324834 ddof1=4762278.612502777949 mean rowsum=113.75629290617 |  | S11/D | קידוד z 🟥 |
| 1136 | T10 | halves A: last 875: n=875 sumG set=[36] sumS set=[31] mean z=8287547.906285714358 std z ddof0=4594867.877114547417 ddof1=4597495.768594525754 mean rowsum=114.525714285714 |  | S11/D | קידוד z 🟥 |
| 1137 | T10 | halves B: first 875: n=875 sumG set=[36] sumS set=[31] mean z=8041826.051428571343 std z ddof0=4757307.168397800066 ddof1=4760027.961967892013 mean rowsum=113.77942857142 |  | S11/D | קידוד z 🟥 |
| 1138 | T10 | halves B: last 874: n=874 sumG set=[36] sumS set=[31] mean z=8290101.236842105165 std z ddof0=4596875.328136564232 ddof1=4599507.378354021348 mean rowsum=114.503432494279 |  | S11/D | קידוד z 🟥 |
| 1139 | T10 | parity 0-based: even: n=875 sumG set=[36] sumS set=[31] mean z=8123561.506285713986 std z ddof0=4681640.179664761759 ddof1=4684317.697858862579 mean rowsum=114.5462857142 |  | S11/D | קידוד z 🟥 |
| 1140 | T10 | parity 0-based: odd: n=874 sumG set=[36] sumS set=[31] mean z=8208272.263157894835 std z ddof0=4676916.140426466241 ddof1=4679594.019913232885 mean rowsum=113.73569794050 |  | S11/D | קידוד z 🟥 |
| 1141 | T10 | parity 1-based: even: n=874 sumG set=[36] sumS set=[31] mean z=8208272.263157894835 std z ddof0=4676916.140426466241 ddof1=4679594.019913232885 mean rowsum=113.7356979405 |  | S11/D | קידוד z 🟥 |
| 1142 | T10 | parity 1-based: odd: n=875 sumG set=[36] sumS set=[31] mean z=8123561.506285713986 std z ddof0=4681640.179664761759 ddof1=4684317.697858862579 mean rowsum=114.54628571428 |  | S11/D | קידוד z 🟥 |
| 1143 | T10 | thirds: 0..582: n=583 sumG set=[36] sumS set=[31] mean z=8184734.620926243253 std z ddof0=4738212.279720503837 ddof1=4742281.161775352433 mean rowsum=114.224699828473 mea |  | S11/D | קידוד z 🟥 |
| 1144 | T10 | thirds: 583..1165: n=583 sumG set=[36] sumS set=[31] mean z=8004477.511149228550 std z ddof0=4755364.259452467784 ddof1=4759447.870560895652 mean rowsum=113.636363636364  |  | S11/D | קידוד z 🟥 |
| 1145 | T10 | thirds: 1166..n-1: n=583 sumG set=[36] sumS set=[31] mean z=8308465.871355060488 std z ddof0=4536682.383098027669 ddof1=4540578.203810016625 mean rowsum=114.562607204117  |  | S11/D | קידוד z 🟥 |
| 1146 | T11 | Q: mean=5.480274442539 std ddof0=4.361624417959 ddof1=4.362871843815 min=1 max=24 theoretical mean 1*38/7=5.428571428571 unobserved in [min,max]=[] |  | S11/D | תיאור ✅ |
| 1147 | T11 | W: mean=10.923384791309 std ddof0=5.590450362502 ddof1=5.592049232937 min=2 max=32 theoretical mean 2*38/7=10.857142857143 unobserved in [min,max]=[29, 30, 31] |  | S11/D | תיאור ✅ |
| 1148 | T11 | E: mean=16.307604345340 std ddof0=6.178241984635 ddof1=6.180008963645 min=3 max=34 theoretical mean 3*38/7=16.285714285714 unobserved in [min,max]=[] |  | S11/D | תיאור ✅ |
| 1149 | T11 | R: mean=21.655231560892 std ddof0=6.001005472795 ddof1=6.002721762112 min=4 max=35 theoretical mean 4*38/7=21.714285714286 unobserved in [min,max]=[] |  | S11/D | תיאור ✅ |
| 1150 | T11 | T: mean=27.150943396226 std ddof0=5.458411343856 ddof1=5.459972451094 min=7 max=36 theoretical mean 5*38/7=27.142857142857 unobserved in [min,max]=[8] |  | S11/D | תיאור ✅ |
| 1151 | T11 | y: mean=32.623785020011 std ddof0=4.193330388872 ddof1=4.194529682587 min=11 max=37 theoretical mean 6*38/7=32.571428571429 unobserved in [min,max]=[12, 14] |  | S11/D | תיאור ✅ |
| 1152 | T11 | g1: mean=4.480274442539 min=0 max=23 |  | S11/D | תיאור ✅ |
| 1153 | T11 | g2: mean=5.443110348771 min=1 max=27 |  | S11/D | תיאור ✅ |
| 1154 | T11 | g3: mean=5.384219554031 min=1 max=30 |  | S11/D | תיאור ✅ |
| 1155 | T11 | g4: mean=5.347627215552 min=1 max=25 |  | S11/D | תיאור ✅ |
| 1156 | T11 | g5: mean=5.495711835334 min=1 max=27 |  | S11/D | תיאור ✅ |
| 1157 | T11 | g6: mean=5.472841623785 min=1 max=22 |  | S11/D | תיאור ✅ |
| 1158 | T11 | g7: mean=4.376214979989 min=0 max=26 |  | S11/D | תיאור ✅ |
| 1159 | T11 | distinct (Q,W) pairs = 262 of C(37,2) = 666 ; max pair frequency = 55 ; pairs at max: [(1, 3)] |  | S11/D | תיאור ✅ |
| 1160 | T11 | distinct (Q,W,E) triples = 1102 of C(37,3) = 7770 ; max triple frequency = 10 ; triples at max: [(1, 3, 4)] |  | S11/D | תיאור ✅ |
| 1161 | T12 | rows = 4558 |  | 4558 | מרחב ✅ |
| 1162 | T12 | rows not strictly increasing as given = 1 |  | 4558 | נתונים ✅ |
| 1163 | T12 | max \|z(decode(z)) - z\| = 0 |  | 4558 | מרחב ✅ |
| 1164 | T12 | max \|rank error\| = 0 |  | 4558 | מרחב ✅ |
| 1165 | T12 | max \|Abc error\| = 0 |  | 4558 | מרחב ✅ |
| 1166 | T12 | max \|x error\| vs row as given = 10 |  | 4558 | נתונים ✅ |
| 1167 | T12 | max \|x error\| vs row sorted = 10 |  | 4558 | נתונים ✅ |
| 1168 | T12 | rows with any error = 1 |  | 4558 | נתונים ✅ |
| 1169 | T12 | example: ('S4', '1983-04-19', [6, 12, 13, 31, 34, 33], 14, 40, 46848533, [1, 17, 23, 24, 26, 34], 14) |  | 4558 | נתונים ✅ |
| 1170 | T12 | S11: n = 1749 distinct z = 1749 |  | 4558 | מרחב ✅ |
| 1171 | T12 | full D of S11: \|D\| = 16273488 ; decode->encode mismatches = 0 ; decoded x outside Delta = 0 ; decoded Abc outside 1..7 = 0 |  | 4558 | מרחב ✅ |
| 1172 | T13 | steps = 1748 |  | S11/D | קידוד z 🟥 |
| 1173 | T13 | mean dz = 5139.652173913043 |  | S11/D | קידוד z 🟥 |
| 1174 | T13 | std dz ddof0 = 6497505.892450124957 ddof1 = 6499365.244582175277 |  | S11/D | קידוד z 🟥 |
| 1175 | T13 | min dz = -16189066 max dz = 15706594 |  | S11/D | קידוד z 🟥 |
| 1176 | T13 | \|\|dx\|\|_1 mean = 35.431350114416 min = 4 max = 115 |  | S11/D | קידוד z 🟥 |
| 1177 | T13 | \|\|dx\|\|_inf mean = 11.181350114416 min = 2 max = 27 |  | S11/D | קידוד z 🟥 |
| 1178 | T13 | steps with 1^T(G_{t+1}-G_t) != 0 = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1179 | T13 | Corr(z_t, dz_t) = -0.694169703054 |  | S11/D | קידוד z 🟥 |
| 1180 | T13 | Corr(dz_t, dz_t+1) = -0.484153282554 |  | S11/D | קידוד z 🟥 |
| 1181 | T13 | Corr(z_t - mean(z), d2z_t) = -0.806080037095 |  | S11/D | קידוד z 🟥 |
| 1182 | T13 | mean dz at even step index = 90922.844393592677 odd = -80643.540045766596 |  | S11/D | קידוד z 🟥 |
| 1183 | T13 | HF share (i) DC excluded, f>0.25 = 0.794173051354 |  | S11/D | קידוד z 🟥 |
| 1184 | T13 | HF share (ii) DC excluded, f>=0.25 = 0.794690023640 |  | S11/D | קידוד z 🟥 |
| 1185 | T13 | HF share (iii) no mean removal, DC included, f>0.25 = 0.794172057682 |  | S11/D | קידוד z 🟥 |
| 1186 | T13 | number of rfft bins = 875 ; bins exactly at f=0.25: 1 |  | S11/D | קידוד z 🟥 |
| 1187 | T13 | steps = 327 |  | S11/D | קידוד z 🟥 |
| 1188 | T13 | mean dz = 37155.183486238529 |  | S11/D | קידוד z 🟥 |
| 1189 | T13 | std dz ddof0 = 6400017.671804803424 ddof1 = 6409826.133761831559 |  | S11/D | קידוד z 🟥 |
| 1190 | T13 | min dz = -14650725 max dz = 15374400 |  | S11/D | קידוד z 🟥 |
| 1191 | T13 | \|\|dx\|\|_1 mean = 36.678899082569 min = 4 max = 108 |  | S11/D | קידוד z 🟥 |
| 1192 | T13 | \|\|dx\|\|_inf mean = 11.577981651376 min = 2 max = 26 |  | S11/D | קידוד z 🟥 |
| 1193 | T13 | steps with 1^T(G_{t+1}-G_t) != 0 = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1194 | T13 | Corr(z_t, dz_t) = -0.697611698032 |  | S11/D | קידוד z 🟥 |
| 1195 | T13 | Corr(dz_t, dz_t+1) = -0.472777870570 |  | S11/D | קידוד z 🟥 |
| 1196 | T13 | Corr(z_t - mean(z), d2z_t) = -0.813289425740 |  | S11/D | קידוד z 🟥 |
| 1197 | T13 | mean dz at even step index = -388495.902439024416 odd = 465417.625766871148 |  | S11/D | קידוד z 🟥 |
| 1198 | T13 | HF share (i) DC excluded, f>0.25 = 0.764080104680 |  | S11/D | קידוד z 🟥 |
| 1199 | T13 | HF share (ii) DC excluded, f>=0.25 = 0.764080104680 |  | S11/D | קידוד z 🟥 |
| 1200 | T13 | HF share (iii) no mean removal, DC included, f>0.25 = 0.764028603629 |  | S11/D | קידוד z 🟥 |
| 1201 | T13 | number of rfft bins = 164 ; bins exactly at f=0.25: 0 |  | S11/D | קידוד z 🟥 |
| 1202 | T13 | steps = 327 |  | S11/D | קידוד z 🟥 |
| 1203 | T13 | mean dz = -37155.183486238529 |  | S11/D | קידוד z 🟥 |
| 1204 | T13 | std dz ddof0 = 6400017.671804804355 ddof1 = 6409826.133761832491 |  | S11/D | קידוד z 🟥 |
| 1205 | T13 | min dz = -15374400 max dz = 14650725 |  | S11/D | קידוד z 🟥 |
| 1206 | T13 | \|\|dx\|\|_1 mean = 36.678899082569 min = 4 max = 108 |  | S11/D | קידוד z 🟥 |
| 1207 | T13 | \|\|dx\|\|_inf mean = 11.577981651376 min = 2 max = 26 |  | S11/D | קידוד z 🟥 |
| 1208 | T13 | steps with 1^T(G_{t+1}-G_t) != 0 = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1209 | T13 | Corr(z_t, dz_t) = -0.697821986321 |  | S11/D | קידוד z 🟥 |
| 1210 | T13 | Corr(dz_t, dz_t+1) = -0.472777870570 |  | S11/D | קידוד z 🟥 |
| 1211 | T13 | Corr(z_t - mean(z), d2z_t) = -0.813289425740 |  | S11/D | קידוד z 🟥 |
| 1212 | T13 | mean dz at even step index = 388495.902439024416 odd = -465417.625766871148 |  | S11/D | קידוד z 🟥 |
| 1213 | T13 | HF share (i) DC excluded, f>0.25 = 0.764080104680 |  | S11/D | קידוד z 🟥 |
| 1214 | T13 | HF share (ii) DC excluded, f>=0.25 = 0.764080104680 |  | S11/D | קידוד z 🟥 |
| 1215 | T13 | HF share (iii) no mean removal, DC included, f>0.25 = 0.764028603629 |  | S11/D | קידוד z 🟥 |
| 1216 | T13 | number of rfft bins = 164 ; bins exactly at f=0.25: 0 |  | S11/D | קידוד z 🟥 |
| 1217 | T14 | mu_x maps into Delta: failures = 0 |  | S11/D | מרחב ✅ |
| 1218 | T14 | mu_x involution: failures = 0 |  | S11/D | מרחב ✅ |
| 1219 | T14 | G(mu_x x) == J7 G(x): failures = 0 |  | S11/D | מרחב ✅ |
| 1220 | T14 | S(mu_x x) == J7 S(x): failures = 0 |  | S11/D | מרחב ✅ |
| 1221 | T14 | mu_K involution on {1..7}: failures = 0 ; maps into {1..7}: failures = 0 |  | S11/D | מרחב ✅ |
| 1222 | T14 | mu_x and mu_K commute on D: failures = 0 |  | S11/D | באג ⛔ |
| 1223 | T14 | group generated by mu_x, mu_K (closure over products, elements distinct as maps on D): order = 4 |  | S11/D | מרחב ✅ |
| 1224 | T14 | multiplication table: |  | S11/D | מרחב ✅ |
| 1225 | T14 | id mu_x mu_K mu_x*mu_K |  | S11/D | מרחב ✅ |
| 1226 | T14 | id id mu_x mu_K mu_x*mu_K |  | S11/D | מרחב ✅ |
| 1227 | T14 | mu_x mu_x id mu_x*mu_K mu_K |  | S11/D | מרחב ✅ |
| 1228 | T14 | mu_K mu_K mu_x*mu_K id mu_x |  | S11/D | מרחב ✅ |
| 1229 | T14 | mu_x*mu_K mu_x*mu_K mu_K mu_x id |  | S11/D | מרחב ✅ |
| 1230 | T14 | composition check failures = 0 |  | S11/D | מרחב ✅ |
| 1231 | T14 | element orders: {'id': 1, 'mu_x': 2, 'mu_K': 2, 'mu_x*mu_K': 2} |  | S11/D | מרחב ✅ |
| 1232 | T14 | isomorphism type: Z2 x Z2 (Klein four-group) |  | S11/D | מרחב ✅ |
| 1233 | T14 | dual-rank claim rank(mu_x(x)) == 2324783 - rank(x): holds for 4 of 2324784 ; fails for 2324780 |  | S11/D | הפרכה נכונה ✅ |
| 1234 | T14 | S11 n = 1749 ; rows with mu_x image in Delta & sumG=36 & sumS=31 = 1749 |  | S11/D | טאוטולוגיה 🟥 |
| 1235 | T14 | S11 rows with 39-x in [1,37] for all coordinates = 1441 |  | S11/D | הפרכה נכונה ✅ |
| 1236 | T14 | 38 - x on [2, 17, 19, 21, 26, 31] -> [7, 12, 17, 19, 21, 36] |  | S11/D | מרחב ✅ |
| 1237 | T14 | 39 - x on [2, 17, 19, 21, 26, 31] -> [8, 13, 18, 20, 22, 37] |  | S11/D | הפרכה נכונה ✅ |
| 1238 | T15 | C(37,6) = 2324784 ; \|D\| = 16273488 |  | S11/D | חשבון ✅ |
| 1239 | T15 | log2 C(37,6) = 21.14866524829534673521 |  | S11/D | חשבון ✅ |
| 1240 | T15 | log2 7 = 2.80735492205760410744 |  | S11/D | חשבון ✅ |
| 1241 | T15 | log2 \|D\| = 23.95602017035295084265 |  | S11/D | חשבון ✅ |
| 1242 | T15 | 6*log2 37 = 31.25672019377369869115 |  | S11/D | חשבון ✅ |
| 1243 | T15 | 6*log2 37 + log2 7 = 34.06407511583130279859 |  | S11/D | חשבון ✅ |
| 1244 | T15 | difference (6log2 37 + log2 7) - log2\|D\| = 10.10805494547835195594 |  | S11/D | חשבון ✅ |
| 1245 | T15 | difference 6log2 37 - log2 C(37,6) = 10.10805494547835195594 |  | S11/D | חשבון ✅ |
| 1246 | T15 | ratio log2\|D\| / (6log2 37 + log2 7) = 0.70326348473848255661 |  | S11/D | חשבון ✅ |
| 1247 | T15 | ratio (6log2 37 + log2 7) / log2\|D\| = 1.42194216207864493188 |  | S11/D | חשבון ✅ |
| 1248 | T15 | ratio log2 C(37,6) / (6 log2 37) = 0.67661178515166589931 |  | S11/D | חשבון ✅ |
| 1249 | T15 | ratio 6 log2 37 / log2 C(37,6) = 1.47795238265890539099 |  | S11/D | חשבון ✅ |
| 1250 | T15 | check: log2\|D\| - (log2 C(37,6) + log2 7) = 0E-20 |  | S11/D | חשבון ✅ |
| 1251 | T15 | log2(6!) (reference value) = 9.49185309632967471078 |  | S11/D | חשבון ✅ |
| 1252 | T16 | X_coord shape (1749, 7) rank (numpy) = 7 rank (exact) = 7 |  | S11/D | תיאור ✅ |
| 1253 | T16 | det first 7 rows exact (Bareiss) = 41688 |  | S11/D | תיאור ✅ |
| 1254 | T16 | det first 7 rows float = 41687.999999999345 |  | S11/D | תיאור ✅ |
| 1255 | T16 | M_inc rank (numpy) = 37 ; rank (exact) = 37 |  | S11/D | תיאור ✅ |
| 1256 | T16 | M_inc row sums set = [6] |  | S11/D | תיאור ✅ |
| 1257 | T16 | M_inc singular values (all 37): |  | S11/D | תיאור ✅ |
| 1258 | T16 | top 5 = [41.3189020581927, 17.6659180090333, 17.5315695478909, 17.403774589877, 17.078658607763] |  | S11/D | תיאור ✅ |
| 1259 | T16 | min = 13.6006186449817 |  | S11/D | תיאור ✅ |
| 1260 | T16 | M_abc shape (1749, 7) rank = 7 ; column sums = [242, 248, 257, 236, 262, 265, 239] |  | S11/D | תיאור ✅ |
| 1261 | T16 | M_full shape (1749, 44) rank (numpy) = 43 ; rank (exact) = 43 |  | S11/D | תיאור ✅ |
| 1262 | T16 | M_inc 1_37 - 6 M_abc 1_7 == 0 for all rows: True ; nonzero entries = 0 |  | S11/D | תיאור ✅ |
| 1263 | T17 | (a) S11 all pairs (i<=j incl. i=j): pairs=1530375, meet not in Delta=0, join not in Delta=0 |  | S11/D | טאוטולוגיה 🟥 |
| 1264 | T17 | (b) 10^6 random pairs (seed 12345): meet not in Delta=0, join not in Delta=0 |  | S11/D | דגימה ⛔ |
| 1265 | T17 | r(x)=sum(x_k-k): min = 0 max = 186 |  | S11/D | מרחב ✅ |
| 1266 | T17 | bottom = [1, 2, 3, 4, 5, 6] colex rank = 0 ; top = [32, 33, 34, 35, 36, 37] colex rank = 2324783 |  | S11/D | מרחב ✅ |
| 1267 | T17 | elements attaining min r: 1 ; max r: 1 |  | S11/D | מרחב ✅ |
| 1268 | T17 | bases: [(1, 2, 3, 4, 5, 6), (5, 6, 7, 8, 9, 10), (3, 4, 10, 11, 20, 21), (1, 4, 7, 10, 13, 16), (2, 17, 19, 21, 26, 31), (10, 11, 12, 20, 25, 30), (30, 31, 32, 33, 34, 35 |  | S11/D | מרחב ✅ |
| 1269 | T17 | Mobius intervals tested = 1866 ; disagreements with claimed formula = 50 |  | S11/D | הפרכה נכונה ✅ |
| 1270 | T17 | x=(1, 2, 3, 4, 5, 6) y=(1, 2, 3, 4, 6, 7) mu(recursion)=0 mu(claim)=1 |  | S11/D | הפרכה נכונה ✅ |
| 1271 | T17 | x=(1, 2, 3, 4, 5, 6) y=(1, 2, 3, 5, 6, 7) mu(recursion)=0 mu(claim)=-1 |  | S11/D | הפרכה נכונה ✅ |
| 1272 | T17 | x=(1, 2, 3, 4, 5, 6) y=(1, 2, 4, 5, 6, 7) mu(recursion)=0 mu(claim)=1 |  | S11/D | הפרכה נכונה ✅ |
| 1273 | T17 | x=(1, 2, 3, 4, 5, 6) y=(1, 3, 4, 5, 6, 7) mu(recursion)=0 mu(claim)=-1 |  | S11/D | הפרכה נכונה ✅ |
| 1274 | T17 | x=(1, 2, 3, 4, 5, 6) y=(2, 3, 4, 5, 6, 7) mu(recursion)=0 mu(claim)=1 |  | S11/D | הפרכה נכונה ✅ |
| 1275 | T17 | x=(5, 6, 7, 8, 9, 10) y=(5, 6, 7, 8, 10, 11) mu(recursion)=0 mu(claim)=1 |  | S11/D | הפרכה נכונה ✅ |
| 1276 | T17 | x=(5, 6, 7, 8, 9, 10) y=(5, 6, 7, 9, 10, 11) mu(recursion)=0 mu(claim)=-1 |  | S11/D | הפרכה נכונה ✅ |
| 1277 | T17 | x=(5, 6, 7, 8, 9, 10) y=(5, 6, 8, 9, 10, 11) mu(recursion)=0 mu(claim)=1 |  | S11/D | הפרכה נכונה ✅ |
| 1278 | T17 | x=(5, 6, 7, 8, 9, 10) y=(5, 7, 8, 9, 10, 11) mu(recursion)=0 mu(claim)=-1 |  | S11/D | הפרכה נכונה ✅ |
| 1279 | T17 | x=(5, 6, 7, 8, 9, 10) y=(6, 7, 8, 9, 10, 11) mu(recursion)=0 mu(claim)=1 |  | S11/D | הפרכה נכונה ✅ |
| 1280 | T17 | interval size \|[x,y]\| vs prod(y_k-x_k+1): |  | S11/D | מרחב ✅ |
| 1281 | T17 | group x_{k+1} > y_k for all k: agree = 1170 disagree = 0 |  | S11/D | מרחב ✅ |
| 1282 | T17 | group condition fails: agree = 0 disagree = 696 |  | S11/D | מרחב ✅ |
| 1283 | T18 | distinct x in S11 = 1749 ; distinct rank among them = 1749 |  | S11/D | נתונים ✅ |
| 1284 | T18 | rank injective on Delta: distinct ranks = 2324784 of 2324784 ; ranks == 0..\|Delta\|-1: True |  | S11/D | מרחב ✅ |
| 1285 | T18 | distinct (x,Abc) in S11 = 1749 ; distinct z among them = 1749 |  | S11/D | נתונים ✅ |
| 1286 | T18 | z injective on D: distinct z = 16273488 of 16273488 ; z covers 0..\|D\|-1: True |  | S11/D | מרחב ✅ |
| 1287 | T18 | omit Q: distinct (5 coords + sum) keys = 2324784 of 2324784; recovered coordinate errors = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1288 | T18 | omit W: distinct (5 coords + sum) keys = 2324784 of 2324784; recovered coordinate errors = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1289 | T18 | omit E: distinct (5 coords + sum) keys = 2324784 of 2324784; recovered coordinate errors = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1290 | T18 | omit R: distinct (5 coords + sum) keys = 2324784 of 2324784; recovered coordinate errors = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1291 | T18 | omit T: distinct (5 coords + sum) keys = 2324784 of 2324784; recovered coordinate errors = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1292 | T18 | omit y: distinct (5 coords + sum) keys = 2324784 of 2324784; recovered coordinate errors = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1293 | T18 | T(z)=(z+1) mod \|D\|: number of cycles = 1 ; cycle lengths {length: count} = {16273488: 1} ; gcd(1,\|D\|) = 1 |  | S11/D | טאוטולוגיה 🟥 |
| 1294 | T18 | repeated z values in S11: 0 values; 0 extra occurrences |  | S11/D | נתונים ✅ |
| 1295 | T19 | coord Q +1: remain=1476 leave=273 remain&sumG==36=1476 remain&exactly-two-adjacent-gaps(+1/-1)=1476 |  | S11/D | טאוטולוגיה 🟥 |
| 1296 | T19 | coord Q -1: remain=1441 leave=308 remain&sumG==36=1441 remain&exactly-two-adjacent-gaps(+1/-1)=1441 |  | S11/D | טאוטולוגיה 🟥 |
| 1297 | T19 | coord W +1: remain=1478 leave=271 remain&sumG==36=1478 remain&exactly-two-adjacent-gaps(+1/-1)=1478 |  | S11/D | טאוטולוגיה 🟥 |
| 1298 | T19 | coord W -1: remain=1476 leave=273 remain&sumG==36=1476 remain&exactly-two-adjacent-gaps(+1/-1)=1476 |  | S11/D | טאוטולוגיה 🟥 |
| 1299 | T19 | coord E +1: remain=1465 leave=284 remain&sumG==36=1465 remain&exactly-two-adjacent-gaps(+1/-1)=1465 |  | S11/D | טאוטולוגיה 🟥 |
| 1300 | T19 | coord E -1: remain=1478 leave=271 remain&sumG==36=1478 remain&exactly-two-adjacent-gaps(+1/-1)=1478 |  | S11/D | טאוטולוגיה 🟥 |
| 1301 | T19 | coord R +1: remain=1458 leave=291 remain&sumG==36=1458 remain&exactly-two-adjacent-gaps(+1/-1)=1458 |  | S11/D | טאוטולוגיה 🟥 |
| 1302 | T19 | coord R -1: remain=1465 leave=284 remain&sumG==36=1465 remain&exactly-two-adjacent-gaps(+1/-1)=1465 |  | S11/D | טאוטולוגיה 🟥 |
| 1303 | T19 | coord T +1: remain=1475 leave=274 remain&sumG==36=1475 remain&exactly-two-adjacent-gaps(+1/-1)=1475 |  | S11/D | טאוטולוגיה 🟥 |
| 1304 | T19 | coord T -1: remain=1458 leave=291 remain&sumG==36=1458 remain&exactly-two-adjacent-gaps(+1/-1)=1458 |  | S11/D | טאוטולוגיה 🟥 |
| 1305 | T19 | coord y +1: remain=1460 leave=289 remain&sumG==36=1460 remain&exactly-two-adjacent-gaps(+1/-1)=1460 |  | S11/D | טאוטולוגיה 🟥 |
| 1306 | T19 | coord y -1: remain=1475 leave=274 remain&sumG==36=1475 remain&exactly-two-adjacent-gaps(+1/-1)=1475 |  | S11/D | טאוטולוגיה 🟥 |
| 1307 | T19 | total perturbed vectors = 20988 ; remain in Delta = 17605 ; leave = 3383 |  | S11/D | טאוטולוגיה 🟥 |
| 1308 | T19 | of remaining: sum(G)==36 holds = 17605 ; exactly two adjacent gaps change by +1/-1 = 17605 ; fails = 0 |  | S11/D | טאוטולוגיה 🟥 |
| 1309 | T19 | specific case: original [2, 17, 19, 21, 26, 31] -> E set to 17: [2, 17, 17, 21, 26, 31] |  | S11/D | טאוטולוגיה 🟥 |
| 1310 | T19 | in Delta: False |  | S11/D | טאוטולוגיה 🟥 |
| 1311 | T19 | G = [1, 15, 0, 4, 5, 5, 6] sum(G) = 36 |  | S11/D | טאוטולוגיה 🟥 |
| 1312 | T19 | S = [1, 14, -1, 3, 4, 4, 6] sum(S) = 31 min(S) = -1 |  | S11/D | טאוטולוגיה 🟥 |
| 1313 | T19 | original G = [1, 15, 2, 2, 5, 5, 6] original S = [1, 14, 1, 1, 4, 4, 6] |  | S11/D | טאוטולוגיה 🟥 |
| 1314 | T19 | rank(perturbed) by formula = 652431 ; rank(original) = 652687 |  | S11/D | טאוטולוגיה 🟥 |

### `relations/relations_space.py` (179)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1315 | rule | S1: 1968-09-03 … 1971-11-30 \| K = 39 \| Abc בטווח 1..39 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1316 | rule | S2: 1971-12-07 … 1971-12-21 \| K = 8 \| Abc בטווח 1..8 \| Abc ∉ Q..y בכל השורות: False |  | לפי מקטע | נתונים ✅ |
| 1317 | rule | S3: 1972-01-04 … 1982-01-12 \| K = 39 \| Abc בטווח 1..39 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1318 | rule | S4: 1982-01-19 … 1986-06-10 \| K = 40 \| Abc בטווח 1..40 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1319 | rule | S5: 1986-06-17 … 1990-11-06 \| K = 42 \| Abc בטווח 1..42 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1320 | rule | S6: 1990-11-13 … 1993-09-07 \| K = 45 \| Abc בטווח 1..45 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1321 | rule | S7: 1993-09-14 … 2000-07-04 \| K = 49 \| Abc בטווח 1..49 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1322 | rule | S8: 2000-07-08 … 2004-03-09 \| K = 45 \| Abc בטווח 1..45 \| Abc ∉ Q..y בכל השורות: True |  | לפי מקטע | נתונים ✅ |
| 1323 | rule | S9: 2004-03-12 … 2009-02-24 \| K = 10 \| Abc בטווח 1..10 \| Abc ∉ Q..y בכל השורות: False |  | לפי מקטע | נתונים ✅ |
| 1324 | rule | S10: 2009-02-28 … 2011-03-01 \| K = 8 \| Abc בטווח 1..8 \| Abc ∉ Q..y בכל השורות: False |  | לפי מקטע | נתונים ✅ |
| 1325 | rule | S11: 2011-03-05 … 2026-11-07 \| K = 7 \| Abc בטווח 1..7 \| Abc ∉ Q..y בכל השורות: False |  | לפי מקטע | נתונים ✅ |
| 1326 | S1 (n=170) | S1 (n=170): חודש: F=1.29, p=0.235, η²=0.0824 \| יום בחודש: r=+0.003, p=0.964 \| מגמת זמן: r=-0.070, p=0.363 | p=0.235 | לפי מקטע | הסתברותי ⛔ |
| 1327 | S1 (n=170) | S1 (n=170): חודש: F=1.29, p=0.235, η²=0.0824 \| יום בחודש: r=+0.003, p=0.964 \| מגמת זמן: r=-0.070, p=0.363 | p=0.964 | לפי מקטע | הסתברותי ⛔ |
| 1328 | S1 (n=170) | S1 (n=170): חודש: F=1.29, p=0.235, η²=0.0824 \| יום בחודש: r=+0.003, p=0.964 \| מגמת זמן: r=-0.070, p=0.363 | p=0.363 | לפי מקטע | הסתברותי ⛔ |
| 1329 | S3 (n=521) | S3 (n=521): חודש: F=2.14, p=0.017, η²=0.0441 \| יום בחודש: r=-0.009, p=0.839 \| מגמת זמן: r=+0.035, p=0.428 | p=0.017 | לפי מקטע | הסתברותי ⛔ |
| 1330 | S3 (n=521) | S3 (n=521): חודש: F=2.14, p=0.017, η²=0.0441 \| יום בחודש: r=-0.009, p=0.839 \| מגמת זמן: r=+0.035, p=0.428 | p=0.839 | לפי מקטע | הסתברותי ⛔ |
| 1331 | S3 (n=521) | S3 (n=521): חודש: F=2.14, p=0.017, η²=0.0441 \| יום בחודש: r=-0.009, p=0.839 \| מגמת זמן: r=+0.035, p=0.428 | p=0.428 | לפי מקטע | הסתברותי ⛔ |
| 1332 | S4 (n=230) | S4 (n=230): יום בשבוע: F=0.06, p=0.938, η²=0.0006 \| חודש: F=1.35, p=0.196, η²=0.0640 \| יום בחודש: r=+0.004, p=0.951 \| מג | p=0.938 | לפי מקטע | הסתברותי ⛔ |
| 1333 | S4 (n=230) | S4 (n=230): יום בשבוע: F=0.06, p=0.938, η²=0.0006 \| חודש: F=1.35, p=0.196, η²=0.0640 \| יום בחודש: r=+0.004, p=0.951 \| מג | p=0.196 | לפי מקטע | הסתברותי ⛔ |
| 1334 | S4 (n=230) | S4 (n=230): יום בשבוע: F=0.06, p=0.938, η²=0.0006 \| חודש: F=1.35, p=0.196, η²=0.0640 \| יום בחודש: r=+0.004, p=0.951 \| מג | p=0.951 | לפי מקטע | הסתברותי ⛔ |
| 1335 | S4 (n=230) | S4 (n=230): יום בשבוע: F=0.06, p=0.938, η²=0.0006 \| חודש: F=1.35, p=0.196, η²=0.0640 \| יום בחודש: r=+0.004, p=0.951 \| מג | p=0.132 | לפי מקטע | הסתברותי ⛔ |
| 1336 | S5 (n=230) | S5 (n=230): יום בשבוע: F=0.44, p=0.727, η²=0.0058 \| חודש: F=0.37, p=0.966, η²=0.0184 \| יום בחודש: r=+0.108, p=0.103 \| מג | p=0.727 | לפי מקטע | הסתברותי ⛔ |
| 1337 | S5 (n=230) | S5 (n=230): יום בשבוע: F=0.44, p=0.727, η²=0.0058 \| חודש: F=0.37, p=0.966, η²=0.0184 \| יום בחודש: r=+0.108, p=0.103 \| מג | p=0.966 | לפי מקטע | הסתברותי ⛔ |
| 1338 | S5 (n=230) | S5 (n=230): יום בשבוע: F=0.44, p=0.727, η²=0.0058 \| חודש: F=0.37, p=0.966, η²=0.0184 \| יום בחודש: r=+0.108, p=0.103 \| מג | p=0.103 | לפי מקטע | הסתברותי ⛔ |
| 1339 | S5 (n=230) | S5 (n=230): יום בשבוע: F=0.44, p=0.727, η²=0.0058 \| חודש: F=0.37, p=0.966, η²=0.0184 \| יום בחודש: r=+0.108, p=0.103 \| מג | p=0.761 | לפי מקטע | הסתברותי ⛔ |
| 1340 | S6 (n=147) | S6 (n=147): יום בשבוע: F=0.50, p=0.608, η²=0.0069 \| חודש: F=1.18, p=0.309, η²=0.0874 \| יום בחודש: r=+0.034, p=0.685 \| מג | p=0.608 | לפי מקטע | הסתברותי ⛔ |
| 1341 | S6 (n=147) | S6 (n=147): יום בשבוע: F=0.50, p=0.608, η²=0.0069 \| חודש: F=1.18, p=0.309, η²=0.0874 \| יום בחודש: r=+0.034, p=0.685 \| מג | p=0.309 | לפי מקטע | הסתברותי ⛔ |
| 1342 | S6 (n=147) | S6 (n=147): יום בשבוע: F=0.50, p=0.608, η²=0.0069 \| חודש: F=1.18, p=0.309, η²=0.0874 \| יום בחודש: r=+0.034, p=0.685 \| מג | p=0.685 | לפי מקטע | הסתברותי ⛔ |
| 1343 | S6 (n=147) | S6 (n=147): יום בשבוע: F=0.50, p=0.608, η²=0.0069 \| חודש: F=1.18, p=0.309, η²=0.0874 \| יום בחודש: r=+0.034, p=0.685 \| מג | p=0.459 | לפי מקטע | הסתברותי ⛔ |
| 1344 | S7 (n=354) | S7 (n=354): יום בשבוע: F=0.56, p=0.570, η²=0.0032 \| חודש: F=0.62, p=0.814, η²=0.0195 \| יום בחודש: r=+0.047, p=0.379 \| מג | p=0.570 | לפי מקטע | הסתברותי ⛔ |
| 1345 | S7 (n=354) | S7 (n=354): יום בשבוע: F=0.56, p=0.570, η²=0.0032 \| חודש: F=0.62, p=0.814, η²=0.0195 \| יום בחודש: r=+0.047, p=0.379 \| מג | p=0.814 | לפי מקטע | הסתברותי ⛔ |
| 1346 | S7 (n=354) | S7 (n=354): יום בשבוע: F=0.56, p=0.570, η²=0.0032 \| חודש: F=0.62, p=0.814, η²=0.0195 \| יום בחודש: r=+0.047, p=0.379 \| מג | p=0.379 | לפי מקטע | הסתברותי ⛔ |
| 1347 | S7 (n=354) | S7 (n=354): יום בשבוע: F=0.56, p=0.570, η²=0.0032 \| חודש: F=0.62, p=0.814, η²=0.0195 \| יום בחודש: r=+0.047, p=0.379 \| מג | p=0.299 | לפי מקטע | הסתברותי ⛔ |
| 1348 | S8 (n=384) | S8 (n=384): יום בשבוע: F=0.56, p=0.695, η²=0.0058 \| חודש: F=1.14, p=0.328, η²=0.0326 \| יום בחודש: r=+0.059, p=0.251 \| מג | p=0.695 | לפי מקטע | הסתברותי ⛔ |
| 1349 | S8 (n=384) | S8 (n=384): יום בשבוע: F=0.56, p=0.695, η²=0.0058 \| חודש: F=1.14, p=0.328, η²=0.0326 \| יום בחודש: r=+0.059, p=0.251 \| מג | p=0.328 | לפי מקטע | הסתברותי ⛔ |
| 1350 | S8 (n=384) | S8 (n=384): יום בשבוע: F=0.56, p=0.695, η²=0.0058 \| חודש: F=1.14, p=0.328, η²=0.0326 \| יום בחודש: r=+0.059, p=0.251 \| מג | p=0.251 | לפי מקטע | הסתברותי ⛔ |
| 1351 | S8 (n=384) | S8 (n=384): יום בשבוע: F=0.56, p=0.695, η²=0.0058 \| חודש: F=1.14, p=0.328, η²=0.0326 \| יום בחודש: r=+0.059, p=0.251 \| מג | p=0.220 | לפי מקטע | הסתברותי ⛔ |
| 1352 | S9 (n=549) | S9 (n=549): יום בשבוע: F=0.68, p=0.641, η²=0.0062 \| חודש: F=0.68, p=0.759, η²=0.0137 \| יום בחודש: r=-0.088, p=0.040 \| מג | p=0.641 | לפי מקטע | הסתברותי ⛔ |
| 1353 | S9 (n=549) | S9 (n=549): יום בשבוע: F=0.68, p=0.641, η²=0.0062 \| חודש: F=0.68, p=0.759, η²=0.0137 \| יום בחודש: r=-0.088, p=0.040 \| מג | p=0.759 | לפי מקטע | הסתברותי ⛔ |
| 1354 | S9 (n=549) | S9 (n=549): יום בשבוע: F=0.68, p=0.641, η²=0.0062 \| חודש: F=0.68, p=0.759, η²=0.0137 \| יום בחודש: r=-0.088, p=0.040 \| מג | p=0.040 | לפי מקטע | הסתברותי ⛔ |
| 1355 | S9 (n=549) | S9 (n=549): יום בשבוע: F=0.68, p=0.641, η²=0.0062 \| חודש: F=0.68, p=0.759, η²=0.0137 \| יום בחודש: r=-0.088, p=0.040 \| מג | p=0.718 | לפי מקטע | הסתברותי ⛔ |
| 1356 | S10 (n=221) | S10 (n=221): יום בשבוע: F=1.23, p=0.299, η²=0.0223 \| חודש: F=0.87, p=0.573, η²=0.0437 \| יום בחודש: r=+0.080, p=0.237 \| מ | p=0.299 | לפי מקטע | הסתברותי ⛔ |
| 1357 | S10 (n=221) | S10 (n=221): יום בשבוע: F=1.23, p=0.299, η²=0.0223 \| חודש: F=0.87, p=0.573, η²=0.0437 \| יום בחודש: r=+0.080, p=0.237 \| מ | p=0.573 | לפי מקטע | הסתברותי ⛔ |
| 1358 | S10 (n=221) | S10 (n=221): יום בשבוע: F=1.23, p=0.299, η²=0.0223 \| חודש: F=0.87, p=0.573, η²=0.0437 \| יום בחודש: r=+0.080, p=0.237 \| מ | p=0.237 | לפי מקטע | הסתברותי ⛔ |
| 1359 | S10 (n=221) | S10 (n=221): יום בשבוע: F=1.23, p=0.299, η²=0.0223 \| חודש: F=0.87, p=0.573, η²=0.0437 \| יום בחודש: r=+0.080, p=0.237 \| מ | p=0.235 | לפי מקטע | הסתברותי ⛔ |
| 1360 | S11 (n=1749) | S11 (n=1749): יום בשבוע: F=0.56, p=0.732, η²=0.0016 \| חודש: F=0.43, p=0.945, η²=0.0027 \| יום בחודש: r=+0.019, p=0.428 \| | p=0.732 | לפי מקטע | הסתברותי ⛔ |
| 1361 | S11 (n=1749) | S11 (n=1749): יום בשבוע: F=0.56, p=0.732, η²=0.0016 \| חודש: F=0.43, p=0.945, η²=0.0027 \| יום בחודש: r=+0.019, p=0.428 \| | p=0.945 | לפי מקטע | הסתברותי ⛔ |
| 1362 | S11 (n=1749) | S11 (n=1749): יום בשבוע: F=0.56, p=0.732, η²=0.0016 \| חודש: F=0.43, p=0.945, η²=0.0027 \| יום בחודש: r=+0.019, p=0.428 \| | p=0.428 | לפי מקטע | הסתברותי ⛔ |
| 1363 | S11 (n=1749) | S11 (n=1749): יום בשבוע: F=0.56, p=0.732, η²=0.0016 \| חודש: F=0.43, p=0.945, η²=0.0027 \| יום בחודש: r=+0.019, p=0.428 \| | p=0.365 | לפי מקטע | הסתברותי ⛔ |
| 1364 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים ביותר: m=52: p=0.0106 · m=91: p=0.0119 · m=72: p=0.0146 · m=39: p=0.0167 · m=13: p=0.01 | p=0.0106 | לפי מקטע | הסתברותי ⛔ |
| 1365 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים ביותר: m=52: p=0.0106 · m=91: p=0.0119 · m=72: p=0.0146 · m=39: p=0.0167 · m=13: p=0.01 | p=0.0119 | לפי מקטע | הסתברותי ⛔ |
| 1366 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים ביותר: m=52: p=0.0106 · m=91: p=0.0119 · m=72: p=0.0146 · m=39: p=0.0167 · m=13: p=0.01 | p=0.0146 | לפי מקטע | הסתברותי ⛔ |
| 1367 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים ביותר: m=52: p=0.0106 · m=91: p=0.0119 · m=72: p=0.0146 · m=39: p=0.0167 · m=13: p=0.01 | p=0.0167 | לפי מקטע | הסתברותי ⛔ |
| 1368 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים ביותר: m=52: p=0.0106 · m=91: p=0.0119 · m=72: p=0.0146 · m=39: p=0.0167 · m=13: p=0.01 | p=0.0196 | לפי מקטע | הסתברותי ⛔ |
| 1369 | S1 | S1: ממוצע 12.698 מול צפוי 12.991 \| z=-0.43, p=0.668 | p=0.668 | לפי מקטע | הסתברותי ⛔ |
| 1370 | S3 | S3: ממוצע 13.402 מול צפוי 12.991 \| z=+1.00, p=0.316 | p=0.316 | לפי מקטע | הסתברותי ⛔ |
| 1371 | S4 | S4: ממוצע 12.437 מול צפוי 13.325 \| z=-1.49, p=0.137 | p=0.137 | לפי מקטע | הסתברותי ⛔ |
| 1372 | S5 | S5: ממוצע 14.210 מול צפוי 13.992 \| z=+0.34, p=0.731 | p=0.731 | לפי מקטע | הסתברותי ⛔ |
| 1373 | S6 | S6: ממוצע 15.185 מול צפוי 14.993 \| z=+0.21, p=0.834 | p=0.834 | לפי מקטע | הסתברותי ⛔ |
| 1374 | S7 | S7: ממוצע 17.541 מול צפוי 16.327 \| z=+1.99, p=0.047 | p=0.047 | לפי מקטע | הסתברותי ⛔ |
| 1375 | S8 | S8: ממוצע 15.593 מול צפוי 14.993 \| z=+1.08, p=0.281 | p=0.281 | לפי מקטע | הסתברותי ⛔ |
| 1376 | S9 | S9: ממוצע 3.334 מול צפוי 3.300 \| z=+0.34, p=0.734 | p=0.734 | לפי מקטע | הסתברותי ⛔ |
| 1377 | S10 | S10: ממוצע 2.582 מול צפוי 2.625 \| z=-0.33, p=0.740 | p=0.740 | לפי מקטע | הסתברותי ⛔ |
| 1378 | S11 | S11: ממוצע 2.202 מול צפוי 2.286 \| z=-2.17, p=0.030 | p=0.030 | לפי מקטע | הסתברותי ⛔ |
| 1379 | S1 | S1: יום בשבוע: אין מספיק שורות בכל קבוצה \| חודש: η²=0.0214 (p=0.982, צפוי במקרה ≈ 0.0651) \| יום בחודש: η²=0.1738 (p=0.51 | p=0.982 | לפי מקטע | הסתברותי ⛔ |
| 1380 | S1 | S1: יום בשבוע: אין מספיק שורות בכל קבוצה \| חודש: η²=0.0214 (p=0.982, צפוי במקרה ≈ 0.0651) \| יום בחודש: η²=0.1738 (p=0.51 | p=0.511 | לפי מקטע | הסתברותי ⛔ |
| 1381 | S3 | S3: יום בשבוע: אין מספיק שורות בכל קבוצה \| חודש: η²=0.0281 (p=0.201, צפוי במקרה ≈ 0.0212) \| יום בחודש: η²=0.0664 (p=0.25 | p=0.201 | לפי מקטע | הסתברותי ⛔ |
| 1382 | S3 | S3: יום בשבוע: אין מספיק שורות בכל קבוצה \| חודש: η²=0.0281 (p=0.201, צפוי במקרה ≈ 0.0212) \| יום בחודש: η²=0.0664 (p=0.25 | p=0.256 | לפי מקטע | הסתברותי ⛔ |
| 1383 | S3 | S3: יום בשבוע: אין מספיק שורות בכל קבוצה \| חודש: η²=0.0281 (p=0.201, צפוי במקרה ≈ 0.0212) \| יום בחודש: η²=0.0664 (p=0.25 | p=0.168 | לפי מקטע | הסתברותי ⛔ |
| 1384 | S4 | S4: יום בשבוע: η²=0.0028 (p=0.732, צפוי במקרה ≈ 0.0088) \| חודש: η²=0.0191 (p=0.960, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.732 | לפי מקטע | הסתברותי ⛔ |
| 1385 | S4 | S4: יום בשבוע: η²=0.0028 (p=0.732, צפוי במקרה ≈ 0.0088) \| חודש: η²=0.0191 (p=0.960, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.960 | לפי מקטע | הסתברותי ⛔ |
| 1386 | S4 | S4: יום בשבוע: η²=0.0028 (p=0.732, צפוי במקרה ≈ 0.0088) \| חודש: η²=0.0191 (p=0.960, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.420 | לפי מקטע | הסתברותי ⛔ |
| 1387 | S4 | S4: יום בשבוע: η²=0.0028 (p=0.732, צפוי במקרה ≈ 0.0088) \| חודש: η²=0.0191 (p=0.960, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.975 | לפי מקטע | הסתברותי ⛔ |
| 1388 | S5 | S5: יום בשבוע: η²=0.0108 (p=0.482, צפוי במקרה ≈ 0.0131) \| חודש: η²=0.0561 (p=0.303, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.482 | לפי מקטע | הסתברותי ⛔ |
| 1389 | S5 | S5: יום בשבוע: η²=0.0108 (p=0.482, צפוי במקרה ≈ 0.0131) \| חודש: η²=0.0561 (p=0.303, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.303 | לפי מקטע | הסתברותי ⛔ |
| 1390 | S5 | S5: יום בשבוע: η²=0.0108 (p=0.482, צפוי במקרה ≈ 0.0131) \| חודש: η²=0.0561 (p=0.303, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.770 | לפי מקטע | הסתברותי ⛔ |
| 1391 | S5 | S5: יום בשבוע: η²=0.0108 (p=0.482, צפוי במקרה ≈ 0.0131) \| חודש: η²=0.0561 (p=0.303, צפוי במקרה ≈ 0.0480) \| יום בחודש: η² | p=0.040 | לפי מקטע | הסתברותי ⛔ |
| 1392 | S6 | S6: יום בשבוע: η²=0.0125 (p=0.408, צפוי במקרה ≈ 0.0138) \| חודש: η²=0.0708 (p=0.510, צפוי במקרה ≈ 0.0753) \| יום בחודש: η² | p=0.408 | לפי מקטע | הסתברותי ⛔ |
| 1393 | S6 | S6: יום בשבוע: η²=0.0125 (p=0.408, צפוי במקרה ≈ 0.0138) \| חודש: η²=0.0708 (p=0.510, צפוי במקרה ≈ 0.0753) \| יום בחודש: η² | p=0.510 | לפי מקטע | הסתברותי ⛔ |
| 1394 | S6 | S6: יום בשבוע: η²=0.0125 (p=0.408, צפוי במקרה ≈ 0.0138) \| חודש: η²=0.0708 (p=0.510, צפוי במקרה ≈ 0.0753) \| יום בחודש: η² | p=0.179 | לפי מקטע | הסתברותי ⛔ |
| 1395 | S6 | S6: יום בשבוע: η²=0.0125 (p=0.408, צפוי במקרה ≈ 0.0138) \| חודש: η²=0.0708 (p=0.510, צפוי במקרה ≈ 0.0753) \| יום בחודש: η² | p=0.608 | לפי מקטע | הסתברותי ⛔ |
| 1396 | S7 | S7: יום בשבוע: η²=0.0004 (p=0.937, צפוי במקרה ≈ 0.0057) \| חודש: η²=0.0277 (p=0.556, צפוי במקרה ≈ 0.0312) \| יום בחודש: η² | p=0.937 | לפי מקטע | הסתברותי ⛔ |
| 1397 | S7 | S7: יום בשבוע: η²=0.0004 (p=0.937, צפוי במקרה ≈ 0.0057) \| חודש: η²=0.0277 (p=0.556, צפוי במקרה ≈ 0.0312) \| יום בחודש: η² | p=0.556 | לפי מקטע | הסתברותי ⛔ |
| 1398 | S7 | S7: יום בשבוע: η²=0.0004 (p=0.937, צפוי במקרה ≈ 0.0057) \| חודש: η²=0.0277 (p=0.556, צפוי במקרה ≈ 0.0312) \| יום בחודש: η² | p=0.268 | לפי מקטע | הסתברותי ⛔ |
| 1399 | S7 | S7: יום בשבוע: η²=0.0004 (p=0.937, צפוי במקרה ≈ 0.0057) \| חודש: η²=0.0277 (p=0.556, צפוי במקרה ≈ 0.0312) \| יום בחודש: η² | p=0.829 | לפי מקטע | הסתברותי ⛔ |
| 1400 | S8 | S8: יום בשבוע: η²=0.0246 (p=0.051, צפוי במקרה ≈ 0.0105) \| חודש: η²=0.0360 (p=0.244, צפוי במקרה ≈ 0.0287) \| יום בחודש: η² | p=0.051 | לפי מקטע | הסתברותי ⛔ |
| 1401 | S8 | S8: יום בשבוע: η²=0.0246 (p=0.051, צפוי במקרה ≈ 0.0105) \| חודש: η²=0.0360 (p=0.244, צפוי במקרה ≈ 0.0287) \| יום בחודש: η² | p=0.244 | לפי מקטע | הסתברותי ⛔ |
| 1402 | S8 | S8: יום בשבוע: η²=0.0246 (p=0.051, צפוי במקרה ≈ 0.0105) \| חודש: η²=0.0360 (p=0.244, צפוי במקרה ≈ 0.0287) \| יום בחודש: η² | p=0.189 | לפי מקטע | הסתברותי ⛔ |
| 1403 | S8 | S8: יום בשבוע: η²=0.0246 (p=0.051, צפוי במקרה ≈ 0.0105) \| חודש: η²=0.0360 (p=0.244, צפוי במקרה ≈ 0.0287) \| יום בחודש: η² | p=0.355 | לפי מקטע | הסתברותי ⛔ |
| 1404 | S9 | S9: יום בשבוע: η²=0.0068 (p=0.594, צפוי במקרה ≈ 0.0091) \| חודש: η²=0.0235 (p=0.303, צפוי במקרה ≈ 0.0201) \| יום בחודש: η² | p=0.594 | לפי מקטע | הסתברותי ⛔ |
| 1405 | S9 | S9: יום בשבוע: η²=0.0068 (p=0.594, צפוי במקרה ≈ 0.0091) \| חודש: η²=0.0235 (p=0.303, צפוי במקרה ≈ 0.0201) \| יום בחודש: η² | p=0.303 | לפי מקטע | הסתברותי ⛔ |
| 1406 | S9 | S9: יום בשבוע: η²=0.0068 (p=0.594, צפוי במקרה ≈ 0.0091) \| חודש: η²=0.0235 (p=0.303, צפוי במקרה ≈ 0.0201) \| יום בחודש: η² | p=0.471 | לפי מקטע | הסתברותי ⛔ |
| 1407 | S9 | S9: יום בשבוע: η²=0.0068 (p=0.594, צפוי במקרה ≈ 0.0091) \| חודש: η²=0.0235 (p=0.303, צפוי במקרה ≈ 0.0201) \| יום בחודש: η² | p=0.306 | לפי מקטע | הסתברותי ⛔ |
| 1408 | S10 | S10: יום בשבוע: η²=0.0084 (p=0.766, צפוי במקרה ≈ 0.0182) \| חודש: η²=0.0454 (p=0.537, צפוי במקרה ≈ 0.0500) \| יום בחודש: η | p=0.766 | לפי מקטע | הסתברותי ⛔ |
| 1409 | S10 | S10: יום בשבוע: η²=0.0084 (p=0.766, צפוי במקרה ≈ 0.0182) \| חודש: η²=0.0454 (p=0.537, צפוי במקרה ≈ 0.0500) \| יום בחודש: η | p=0.537 | לפי מקטע | הסתברותי ⛔ |
| 1410 | S10 | S10: יום בשבוע: η²=0.0084 (p=0.766, צפוי במקרה ≈ 0.0182) \| חודש: η²=0.0454 (p=0.537, צפוי במקרה ≈ 0.0500) \| יום בחודש: η | p=0.197 | לפי מקטע | הסתברותי ⛔ |
| 1411 | S10 | S10: יום בשבוע: η²=0.0084 (p=0.766, צפוי במקרה ≈ 0.0182) \| חודש: η²=0.0454 (p=0.537, צפוי במקרה ≈ 0.0500) \| יום בחודש: η | p=0.638 | לפי מקטע | הסתברותי ⛔ |
| 1412 | S11 | S11: יום בשבוע: η²=0.0038 (p=0.252, צפוי במקרה ≈ 0.0029) \| חודש: η²=0.0084 (p=0.195, צפוי במקרה ≈ 0.0063) \| יום בחודש: η | p=0.252 | לפי מקטע | הסתברותי ⛔ |
| 1413 | S11 | S11: יום בשבוע: η²=0.0038 (p=0.252, צפוי במקרה ≈ 0.0029) \| חודש: η²=0.0084 (p=0.195, צפוי במקרה ≈ 0.0063) \| יום בחודש: η | p=0.195 | לפי מקטע | הסתברותי ⛔ |
| 1414 | S11 | S11: יום בשבוע: η²=0.0038 (p=0.252, צפוי במקרה ≈ 0.0029) \| חודש: η²=0.0084 (p=0.195, צפוי במקרה ≈ 0.0063) \| יום בחודש: η | p=0.413 | לפי מקטע | הסתברותי ⛔ |
| 1415 | S11 | S11: יום בשבוע: η²=0.0038 (p=0.252, צפוי במקרה ≈ 0.0029) \| חודש: η²=0.0084 (p=0.195, צפוי במקרה ≈ 0.0063) \| יום בחודש: η | p=0.406 | לפי מקטע | הסתברותי ⛔ |
| 1416 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים: m=40: p=0.0004 · m=120: p=0.0037 · m=140: p=0.0039 · m=280: p=0.0044 · m=360: p=0.0138 | p=0.0004 | לפי מקטע | הסתברותי ⛔ |
| 1417 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים: m=40: p=0.0004 · m=120: p=0.0037 · m=140: p=0.0039 · m=280: p=0.0044 · m=360: p=0.0138 | p=0.0037 | לפי מקטע | הסתברותי ⛔ |
| 1418 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים: m=40: p=0.0004 · m=120: p=0.0037 · m=140: p=0.0039 · m=280: p=0.0044 · m=360: p=0.0138 | p=0.0039 | לפי מקטע | הסתברותי ⛔ |
| 1419 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים: m=40: p=0.0004 · m=120: p=0.0037 · m=140: p=0.0039 · m=280: p=0.0044 · m=360: p=0.0138 | p=0.0044 | לפי מקטע | הסתברותי ⛔ |
| 1420 | נבדקו 399 מחזורים. 5 | נבדקו 399 מחזורים. 5 ה־p הנמוכים: m=40: p=0.0004 · m=120: p=0.0037 · m=140: p=0.0039 · m=280: p=0.0044 · m=360: p=0.0138 | p=0.0138 | לפי מקטע | הסתברותי ⛔ |
| 1421 | S1 | S1: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 17.62 \| פיגור 1: חפיפה 0.947 (z=+0.37, p=0.71), מרחק 17.68 \| פיגור 2: חפיפה 0 | p=0.71 | לפי מקטע | הסתברותי ⛔ |
| 1422 | S1 | S1: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 17.62 \| פיגור 1: חפיפה 0.947 (z=+0.37, p=0.71), מרחק 17.68 \| פיגור 2: חפיפה 0 | p=0.45 | לפי מקטע | הסתברותי ⛔ |
| 1423 | S1 | S1: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 17.62 \| פיגור 1: חפיפה 0.947 (z=+0.37, p=0.71), מרחק 17.68 \| פיגור 2: חפיפה 0 | p=0.94 | לפי מקטע | הסתברותי ⛔ |
| 1424 | S1 | S1: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 17.62 \| פיגור 1: חפיפה 0.947 (z=+0.37, p=0.71), מרחק 17.68 \| פיגור 2: חפיפה 0 | p=0.96 | לפי מקטע | הסתברותי ⛔ |
| 1425 | S3 | S3: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 18.33 \| פיגור 1: חפיפה 0.983 (z=+1.65, p=0.10), מרחק 17.70 \| פיגור 2: חפיפה 0 | p=0.10 | לפי מקטע | הסתברותי ⛔ |
| 1426 | S3 | S3: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 18.33 \| פיגור 1: חפיפה 0.983 (z=+1.65, p=0.10), מרחק 17.70 \| פיגור 2: חפיפה 0 | p=0.71 | לפי מקטע | הסתברותי ⛔ |
| 1427 | S3 | S3: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 18.33 \| פיגור 1: חפיפה 0.983 (z=+1.65, p=0.10), מרחק 17.70 \| פיגור 2: חפיפה 0 | p=0.42 | לפי מקטע | הסתברותי ⛔ |
| 1428 | S3 | S3: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 18.33 \| פיגור 1: חפיפה 0.983 (z=+1.65, p=0.10), מרחק 17.70 \| פיגור 2: חפיפה 0 | p=0.44 | לפי מקטע | הסתברותי ⛔ |
| 1429 | S3 | S3: צפוי חפיפה 0.923, מרחק ממוצע כל הזוגות 18.33 \| פיגור 1: חפיפה 0.983 (z=+1.65, p=0.10), מרחק 17.70 \| פיגור 2: חפיפה 0 | p=0.42 | לפי מקטע | הסתברותי ⛔ |
| 1430 | S4 | S4: צפוי חפיפה 0.900, מרחק ממוצע כל הזוגות 17.95 \| פיגור 1: חפיפה 0.865 (z=-0.66, p=0.51), מרחק 18.43 \| פיגור 2: חפיפה 0 | p=0.51 | לפי מקטע | הסתברותי ⛔ |
| 1431 | S4 | S4: צפוי חפיפה 0.900, מרחק ממוצע כל הזוגות 17.95 \| פיגור 1: חפיפה 0.865 (z=-0.66, p=0.51), מרחק 18.43 \| פיגור 2: חפיפה 0 | p=0.70 | לפי מקטע | הסתברותי ⛔ |
| 1432 | S4 | S4: צפוי חפיפה 0.900, מרחק ממוצע כל הזוגות 17.95 \| פיגור 1: חפיפה 0.865 (z=-0.66, p=0.51), מרחק 18.43 \| פיגור 2: חפיפה 0 | p=0.36 | לפי מקטע | הסתברותי ⛔ |
| 1433 | S4 | S4: צפוי חפיפה 0.900, מרחק ממוצע כל הזוגות 17.95 \| פיגור 1: חפיפה 0.865 (z=-0.66, p=0.51), מרחק 18.43 \| פיגור 2: חפיפה 0 | p=0.43 | לפי מקטע | הסתברותי ⛔ |
| 1434 | S4 | S4: צפוי חפיפה 0.900, מרחק ממוצע כל הזוגות 17.95 \| פיגור 1: חפיפה 0.865 (z=-0.66, p=0.51), מרחק 18.43 \| פיגור 2: חפיפה 0 | p=0.12 | לפי מקטע | הסתברותי ⛔ |
| 1435 | S5 | S5: צפוי חפיפה 0.857, מרחק ממוצע כל הזוגות 20.22 \| פיגור 1: חפיפה 0.795 (z=-1.18, p=0.24), מרחק 20.23 \| פיגור 2: חפיפה 0 | p=0.24 | לפי מקטע | הסתברותי ⛔ |
| 1436 | S5 | S5: צפוי חפיפה 0.857, מרחק ממוצע כל הזוגות 20.22 \| פיגור 1: חפיפה 0.795 (z=-1.18, p=0.24), מרחק 20.23 \| פיגור 2: חפיפה 0 | p=0.02 | לפי מקטע | הסתברותי ⛔ |
| 1437 | S5 | S5: צפוי חפיפה 0.857, מרחק ממוצע כל הזוגות 20.22 \| פיגור 1: חפיפה 0.795 (z=-1.18, p=0.24), מרחק 20.23 \| פיגור 2: חפיפה 0 | p=0.34 | לפי מקטע | הסתברותי ⛔ |
| 1438 | S5 | S5: צפוי חפיפה 0.857, מרחק ממוצע כל הזוגות 20.22 \| פיגור 1: חפיפה 0.795 (z=-1.18, p=0.24), מרחק 20.23 \| פיגור 2: חפיפה 0 | p=0.63 | לפי מקטע | הסתברותי ⛔ |
| 1439 | S5 | S5: צפוי חפיפה 0.857, מרחק ממוצע כל הזוגות 20.22 \| פיגור 1: חפיפה 0.795 (z=-1.18, p=0.24), מרחק 20.23 \| פיגור 2: חפיפה 0 | p=1.00 | לפי מקטע | הסתברותי ⛔ |
| 1440 | S6 | S6: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.27 \| פיגור 1: חפיפה 0.733 (z=-1.03, p=0.30), מרחק 19.99 \| פיגור 2: חפיפה 0 | p=0.30 | לפי מקטע | הסתברותי ⛔ |
| 1441 | S6 | S6: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.27 \| פיגור 1: חפיפה 0.733 (z=-1.03, p=0.30), מרחק 19.99 \| פיגור 2: חפיפה 0 | p=0.24 | לפי מקטע | הסתברותי ⛔ |
| 1442 | S6 | S6: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.27 \| פיגור 1: חפיפה 0.733 (z=-1.03, p=0.30), מרחק 19.99 \| פיגור 2: חפיפה 0 | p=0.21 | לפי מקטע | הסתברותי ⛔ |
| 1443 | S6 | S6: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.27 \| פיגור 1: חפיפה 0.733 (z=-1.03, p=0.30), מרחק 19.99 \| פיגור 2: חפיפה 0 | p=0.11 | לפי מקטע | הסתברותי ⛔ |
| 1444 | S6 | S6: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.27 \| פיגור 1: חפיפה 0.733 (z=-1.03, p=0.30), מרחק 19.99 \| פיגור 2: חפיפה 0 | p=0.57 | לפי מקטע | הסתברותי ⛔ |
| 1445 | S7 | S7: צפוי חפיפה 0.735, מרחק ממוצע כל הזוגות 22.17 \| פיגור 1: חפיפה 0.773 (z=+0.96, p=0.34), מרחק 22.29 \| פיגור 2: חפיפה 0 | p=0.34 | לפי מקטע | הסתברותי ⛔ |
| 1446 | S7 | S7: צפוי חפיפה 0.735, מרחק ממוצע כל הזוגות 22.17 \| פיגור 1: חפיפה 0.773 (z=+0.96, p=0.34), מרחק 22.29 \| פיגור 2: חפיפה 0 | p=0.31 | לפי מקטע | הסתברותי ⛔ |
| 1447 | S7 | S7: צפוי חפיפה 0.735, מרחק ממוצע כל הזוגות 22.17 \| פיגור 1: חפיפה 0.773 (z=+0.96, p=0.34), מרחק 22.29 \| פיגור 2: חפיפה 0 | p=0.18 | לפי מקטע | הסתברותי ⛔ |
| 1448 | S7 | S7: צפוי חפיפה 0.735, מרחק ממוצע כל הזוגות 22.17 \| פיגור 1: חפיפה 0.773 (z=+0.96, p=0.34), מרחק 22.29 \| פיגור 2: חפיפה 0 | p=0.77 | לפי מקטע | הסתברותי ⛔ |
| 1449 | S7 | S7: צפוי חפיפה 0.735, מרחק ממוצע כל הזוגות 22.17 \| פיגור 1: חפיפה 0.773 (z=+0.96, p=0.34), מרחק 22.29 \| פיגור 2: חפיפה 0 | p=0.60 | לפי מקטע | הסתברותי ⛔ |
| 1450 | S8 | S8: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.35 \| פיגור 1: חפיפה 0.809 (z=+0.23, p=0.81), מרחק 20.40 \| פיגור 2: חפיפה 0 | p=0.81 | לפי מקטע | הסתברותי ⛔ |
| 1451 | S8 | S8: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.35 \| פיגור 1: חפיפה 0.809 (z=+0.23, p=0.81), מרחק 20.40 \| פיגור 2: חפיפה 0 | p=0.41 | לפי מקטע | הסתברותי ⛔ |
| 1452 | S8 | S8: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.35 \| פיגור 1: חפיפה 0.809 (z=+0.23, p=0.81), מרחק 20.40 \| פיגור 2: חפיפה 0 | p=0.89 | לפי מקטע | הסתברותי ⛔ |
| 1453 | S8 | S8: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.35 \| פיגור 1: חפיפה 0.809 (z=+0.23, p=0.81), מרחק 20.40 \| פיגור 2: חפיפה 0 | p=0.77 | לפי מקטע | הסתברותי ⛔ |
| 1454 | S8 | S8: צפוי חפיפה 0.800, מרחק ממוצע כל הזוגות 20.35 \| פיגור 1: חפיפה 0.809 (z=+0.23, p=0.81), מרחק 20.40 \| פיגור 2: חפיפה 0 | p=0.86 | לפי מקטע | הסתברותי ⛔ |
| 1455 | S9 | S9: צפוי חפיפה 1.059, מרחק ממוצע כל הזוגות 15.06 \| פיגור 1: חפיפה 1.091 (z=+0.88, p=0.38), מרחק 15.03 \| פיגור 2: חפיפה 1 | p=0.38 | לפי מקטע | הסתברותי ⛔ |
| 1456 | S9 | S9: צפוי חפיפה 1.059, מרחק ממוצע כל הזוגות 15.06 \| פיגור 1: חפיפה 1.091 (z=+0.88, p=0.38), מרחק 15.03 \| פיגור 2: חפיפה 1 | p=0.97 | לפי מקטע | הסתברותי ⛔ |
| 1457 | S9 | S9: צפוי חפיפה 1.059, מרחק ממוצע כל הזוגות 15.06 \| פיגור 1: חפיפה 1.091 (z=+0.88, p=0.38), מרחק 15.03 \| פיגור 2: חפיפה 1 | p=0.25 | לפי מקטע | הסתברותי ⛔ |
| 1458 | S9 | S9: צפוי חפיפה 1.059, מרחק ממוצע כל הזוגות 15.06 \| פיגור 1: חפיפה 1.091 (z=+0.88, p=0.38), מרחק 15.03 \| פיגור 2: חפיפה 1 | p=0.35 | לפי מקטע | הסתברותי ⛔ |
| 1459 | S9 | S9: צפוי חפיפה 1.059, מרחק ממוצע כל הזוגות 15.06 \| פיגור 1: חפיפה 1.091 (z=+0.88, p=0.38), מרחק 15.03 \| פיגור 2: חפיפה 1 | p=0.36 | לפי מקטע | הסתברותי ⛔ |
| 1460 | S10 | S10: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.92 \| פיגור 1: חפיפה 1.082 (z=+1.93, p=0.05), מרחק 16.24 \| פיגור 2: חפיפה | p=0.05 | לפי מקטע | הסתברותי ⛔ |
| 1461 | S10 | S10: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.92 \| פיגור 1: חפיפה 1.082 (z=+1.93, p=0.05), מרחק 16.24 \| פיגור 2: חפיפה | p=0.80 | לפי מקטע | הסתברותי ⛔ |
| 1462 | S10 | S10: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.92 \| פיגור 1: חפיפה 1.082 (z=+1.93, p=0.05), מרחק 16.24 \| פיגור 2: חפיפה | p=0.30 | לפי מקטע | הסתברותי ⛔ |
| 1463 | S10 | S10: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.92 \| פיגור 1: חפיפה 1.082 (z=+1.93, p=0.05), מרחק 16.24 \| פיגור 2: חפיפה | p=0.82 | לפי מקטע | הסתברותי ⛔ |
| 1464 | S10 | S10: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.92 \| פיגור 1: חפיפה 1.082 (z=+1.93, p=0.05), מרחק 16.24 \| פיגור 2: חפיפה | p=0.53 | לפי מקטע | הסתברותי ⛔ |
| 1465 | S11 | S11: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.98 \| פיגור 1: חפיפה 0.993 (z=+0.98, p=0.33), מרחק 16.98 \| פיגור 2: חפיפה | p=0.33 | לפי מקטע | הסתברותי ⛔ |
| 1466 | S11 | S11: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.98 \| פיגור 1: חפיפה 0.993 (z=+0.98, p=0.33), מרחק 16.98 \| פיגור 2: חפיפה | p=0.51 | לפי מקטע | הסתברותי ⛔ |
| 1467 | S11 | S11: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.98 \| פיגור 1: חפיפה 0.993 (z=+0.98, p=0.33), מרחק 16.98 \| פיגור 2: חפיפה | p=0.77 | לפי מקטע | הסתברותי ⛔ |
| 1468 | S11 | S11: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.98 \| פיגור 1: חפיפה 0.993 (z=+0.98, p=0.33), מרחק 16.98 \| פיגור 2: חפיפה | p=0.69 | לפי מקטע | הסתברותי ⛔ |
| 1469 | S11 | S11: צפוי חפיפה 0.973, מרחק ממוצע כל הזוגות 16.98 \| פיגור 1: חפיפה 0.993 (z=+0.98, p=0.33), מרחק 16.98 \| פיגור 2: חפיפה | p=0.78 | לפי מקטע | הסתברותי ⛔ |
| 1470 | /Δrank/ לפי מרווח (2 | \|Δrank\| לפי מרווח (2/3/4/5 ימים): F=2.21, p=0.086, η²=0.0038 | p=0.086 | לפי מקטע | הסתברותי ⛔ |
| 1471 | חפיפה לפי מרווח | חפיפה לפי מרווח: F=0.49, p=0.687 | p=0.687 | לפי מקטע | הסתברותי ⛔ |
| 1472 | S1 | S1: n=169 \| D=0.0499 \| p=0.785 | p=0.785 | לפי מקטע | הסתברותי ⛔ |
| 1473 | S3 | S3: n=520 \| D=0.0454 \| p=0.229 | p=0.229 | לפי מקטע | הסתברותי ⛔ |
| 1474 | S4 | S4: n=229 \| D=0.0488 \| p=0.635 | p=0.635 | לפי מקטע | הסתברותי ⛔ |
| 1475 | S5 | S5: n=229 \| D=0.0397 \| p=0.857 | p=0.857 | לפי מקטע | הסתברותי ⛔ |
| 1476 | S6 | S6: n=146 \| D=0.0576 \| p=0.705 | p=0.705 | לפי מקטע | הסתברותי ⛔ |
| 1477 | S7 | S7: n=353 \| D=0.0473 \| p=0.401 | p=0.401 | לפי מקטע | הסתברותי ⛔ |
| 1478 | S8 | S8: n=383 \| D=0.0254 \| p=0.964 | p=0.964 | לפי מקטע | הסתברותי ⛔ |
| 1479 | S9 | S9: n=548 \| D=0.0259 \| p=0.853 | p=0.853 | לפי מקטע | הסתברותי ⛔ |
| 1480 | S10 | S10: n=220 \| D=0.0368 \| p=0.922 | p=0.922 | לפי מקטע | הסתברותי ⛔ |
| 1481 | S11 | S11: n=1748 \| D=0.0183 \| p=0.599 | p=0.599 | לפי מקטע | הסתברותי ⛔ |
| 1482 | S1 | S1: [17, 19, 11, 20, 19, 14, 22, 18, 13, 17] \| χ²=6.12, p=0.728 | p=0.728 | לפי מקטע | הסתברותי ⛔ |
| 1483 | S3 | S3: [58, 58, 44, 51, 48, 58, 51, 51, 51, 51] \| χ²=3.70, p=0.930 | p=0.930 | לפי מקטע | הסתברותי ⛔ |
| 1484 | S4 | S4: [22, 15, 27, 27, 18, 23, 20, 24, 23, 31] \| χ²=8.52, p=0.483 | p=0.483 | לפי מקטע | הסתברותי ⛔ |
| 1485 | S5 | S5: [24, 21, 23, 22, 28, 21, 26, 23, 22, 20] \| χ²=2.35, p=0.985 | p=0.985 | לפי מקטע | הסתברותי ⛔ |
| 1486 | S6 | S6: [17, 15, 14, 15, 14, 12, 18, 16, 14, 12] \| χ²=2.32, p=0.985 | p=0.985 | לפי מקטע | הסתברותי ⛔ |
| 1487 | S7 | S7: [46, 38, 34, 35, 28, 30, 29, 39, 34, 41] \| χ²=8.26, p=0.508 | p=0.508 | לפי מקטע | הסתברותי ⛔ |
| 1488 | S8 | S8: [39, 32, 48, 30, 51, 34, 37, 46, 33, 34] \| χ²=12.77, p=0.173 | p=0.173 | לפי מקטע | הסתברותי ⛔ |
| 1489 | S9 | S9: [65, 47, 51, 58, 64, 48, 63, 48, 46, 59] \| χ²=9.63, p=0.381 | p=0.381 | לפי מקטע | הסתברותי ⛔ |
| 1490 | S10 | S10: [23, 18, 31, 20, 22, 24, 25, 19, 23, 16] \| χ²=7.28, p=0.608 | p=0.608 | לפי מקטע | הסתברותי ⛔ |
| 1491 | S11 | S11: [164, 196, 169, 146, 198, 176, 182, 161, 179, 178] \| χ²=12.80, p=0.172 | p=0.172 | לפי מקטע | הסתברותי ⛔ |
| 1492 | scan Abc mod m | סריקת m = 2..400 (399 מבחני χ²), Abc מול d mod m, S11 | 399 p | S11 | הסתברותי ⛔ |
| 1493 | scan rank mod m | סריקת m = 2..400 (399 מבחני ANOVA), rank מול d mod m, S11 | 399 p | S11 | הסתברותי ⛔ |

### `lattice_path/lattice_path.py` (70)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1494 | S1 M1 | M1 מרחק שריג L1: עוקבים 36.4793 \| כל הזוגות 36.7382 \| z=-0.19, p=0.846 |  | S1 | הסתברותי ⛔ |
| 1495 | S1 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.5917 \| כל הזוגות 5.6330 \| z=-0.89, p=0.375 |  | S1 | הסתברותי ⛔ |
| 1496 | S1 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.10 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S1 | הסתברותי ⛔ |
| 1497 | S1 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 169 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S1 | נתונים ✅ |
| 1498 | S1 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=13.9, df=15, p=0.530 \| x2: χ²=14.8, df=16, p=0.539 \| x3: χ²=25.0, df=15, p=0.051 \| x4: χ²=20.0, df=16, |  | S1 | הסתברותי ⛔ |
| 1499 | S1 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=10.00 (p=0.125) \| מול ייחוס כל הזוגות: χ²=5.96, df=7, p=0.545 |  | S1 | הסתברותי ⛔ |
| 1500 | S1 M7 | M7 Δz השכיח ביותר: 13,425,237 מופיע 1 פעמים מתוך 169 (ערכי Δz שונים: 169) |  | S1 | קידוד z 🟥 |
| 1501 | S3 M1 | M1 מרחק שריג L1: עוקבים 36.6154 \| כל הזוגות 38.3000 \| z=-2.07, p=0.038 |  | S3 | הסתברותי ⛔ |
| 1502 | S3 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.5904 \| כל הזוגות 5.6428 \| z=-1.99, p=0.046 |  | S3 | הסתברותי ⛔ |
| 1503 | S3 M3 | M3 g_(t+1) תמורה של g_t: 2 צעדים מול 0.34 צפויים לפי כל הזוגות \| P(X ≥ 2) לפי Poisson = 0.047 |  | S3 | הסתברותי ⛔ |
| 1504 | S3 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 520 צעדים, 2 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 1 |  | S3 | נתונים ✅ |
| 1505 | S3 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=22.1, df=24, p=0.573 \| x2: χ²=33.5, df=30, p=0.302 \| x3: χ²=34.8, df=32, p=0.336 \| x4: χ²=27.6, df=33, |  | S3 | הסתברותי ⛔ |
| 1506 | S3 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=25.11 (p=0.000) \| מול ייחוס כל הזוגות: χ²=12.53, df=7, p=0.085 |  | S3 | הסתברותי ⛔ |
| 1507 | S3 M7 | M7 Δz השכיח ביותר: -30,382,463 מופיע 1 פעמים מתוך 520 (ערכי Δz שונים: 520) |  | S3 | קידוד z 🟥 |
| 1508 | S4 M1 | M1 מרחק שריג L1: עוקבים 38.4410 \| כל הזוגות 37.3403 \| z=+0.91, p=0.361 |  | S4 | הסתברותי ⛔ |
| 1509 | S4 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.6201 \| כל הזוגות 5.6286 \| z=-0.21, p=0.832 |  | S4 | הסתברותי ⛔ |
| 1510 | S4 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.13 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S4 | הסתברותי ⛔ |
| 1511 | S4 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 229 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S4 | נתונים ✅ |
| 1512 | S4 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=10.5, df=15, p=0.790 \| x2: χ²=19.8, df=19, p=0.409 \| x3: χ²=11.5, df=22, p=0.967 \| x4: χ²=22.9, df=23, |  | S4 | הסתברותי ⛔ |
| 1513 | S4 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=24.94 (p=0.000) \| מול ייחוס כל הזוגות: χ²=5.61, df=7, p=0.585 |  | S4 | הסתברותי ⛔ |
| 1514 | S4 M7 | M7 Δz השכיח ביותר: -46,138,593 מופיע 1 פעמים מתוך 229 (ערכי Δz שונים: 229) |  | S4 | קידוד z 🟥 |
| 1515 | S5 M1 | M1 מרחק שריג L1: עוקבים 42.0218 \| כל הזוגות 42.2157 \| z=-0.14, p=0.891 |  | S5 | הסתברותי ⛔ |
| 1516 | S5 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.6550 \| כל הזוגות 5.6715 \| z=-0.43, p=0.665 |  | S5 | הסתברותי ⛔ |
| 1517 | S5 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.08 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S5 | הסתברותי ⛔ |
| 1518 | S5 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 229 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S5 | נתונים ✅ |
| 1519 | S5 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=7.3, df=16, p=0.966 \| x2: χ²=16.8, df=22, p=0.776 \| x3: χ²=23.7, df=22, p=0.366 \| x4: χ²=17.7, df=22,  |  | S5 | הסתברותי ⛔ |
| 1520 | S5 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=10.03 (p=0.123) \| מול ייחוס כל הזוגות: χ²=3.92, df=7, p=0.789 |  | S5 | הסתברותי ⛔ |
| 1521 | S5 M7 | M7 Δz השכיח ביותר: -2,551,350 מופיע 1 פעמים מתוך 229 (ערכי Δz שונים: 229) |  | S5 | קידוד z 🟥 |
| 1522 | S6 M1 | M1 מרחק שריג L1: עוקבים 41.5753 \| כל הזוגות 42.3203 \| z=-0.45, p=0.653 |  | S6 | הסתברותי ⛔ |
| 1523 | S6 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.6986 \| כל הזוגות 5.6886 \| z=+0.22, p=0.828 |  | S6 | הסתברותי ⛔ |
| 1524 | S6 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.03 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S6 | הסתברותי ⛔ |
| 1525 | S6 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 146 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S6 | נתונים ✅ |
| 1526 | S6 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=19.5, df=10, p=0.034 \| x2: χ²=9.5, df=11, p=0.578 \| x3: χ²=1.2, df=5, p=0.949 \| x4: χ²=14.1, df=12, p= |  | S6 | הסתברותי ⛔ |
| 1527 | S6 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=12.56 (p=0.051) \| מול ייחוס כל הזוגות: χ²=6.10, df=7, p=0.529 |  | S6 | הסתברותי ⛔ |
| 1528 | S6 M7 | M7 Δz השכיח ביותר: -35,873,737 מופיע 1 פעמים מתוך 146 (ערכי Δz שונים: 146) |  | S6 | קידוד z 🟥 |
| 1529 | S7 M1 | M1 מרחק שריג L1: עוקבים 46.3399 \| כל הזוגות 46.2108 \| z=+0.11, p=0.912 |  | S7 | הסתברותי ⛔ |
| 1530 | S7 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.7054 \| כל הזוגות 5.7054 \| z=-0.00, p=0.999 |  | S7 | הסתברותי ⛔ |
| 1531 | S7 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.06 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S7 | הסתברותי ⛔ |
| 1532 | S7 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 353 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S7 | נתונים ✅ |
| 1533 | S7 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=22.7, df=22, p=0.422 \| x2: χ²=25.3, df=28, p=0.611 \| x3: χ²=25.7, df=31, p=0.738 \| x4: χ²=24.5, df=32, |  | S7 | הסתברותי ⛔ |
| 1534 | S7 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=28.08 (p=0.000) \| מול ייחוס כל הזוגות: χ²=2.48, df=7, p=0.929 |  | S7 | הסתברותי ⛔ |
| 1535 | S7 M7 | M7 Δz השכיח ביותר: 329,797,267 מופיע 1 פעמים מתוך 353 (ערכי Δz שונים: 353) |  | S7 | קידוד z 🟥 |
| 1536 | S8 M1 | M1 מרחק שריג L1: עוקבים 42.4726 \| כל הזוגות 42.4983 \| z=-0.02, p=0.981 |  | S8 | הסתברותי ⛔ |
| 1537 | S8 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.7154 \| כל הזוגות 5.6804 \| z=+1.21, p=0.227 |  | S8 | הסתברותי ⛔ |
| 1538 | S8 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.12 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S8 | הסתברותי ⛔ |
| 1539 | S8 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 383 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S8 | נתונים ✅ |
| 1540 | S8 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=16.1, df=23, p=0.852 \| x2: χ²=42.0, df=29, p=0.056 \| x3: χ²=39.6, df=31, p=0.137 \| x4: χ²=40.0, df=32, |  | S8 | הסתברותי ⛔ |
| 1541 | S8 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=34.63 (p=0.000) \| מול ייחוס כל הזוגות: χ²=3.51, df=7, p=0.834 |  | S8 | הסתברותי ⛔ |
| 1542 | S8 M7 | M7 Δz השכיח ביותר: 105,715,181 מופיע 1 פעמים מתוך 383 (ערכי Δz שונים: 383) |  | S8 | קידוד z 🟥 |
| 1543 | S9 M1 | M1 מרחק שריג L1: עוקבים 31.2865 \| כל הזוגות 31.4088 \| z=-0.19, p=0.852 |  | S9 | הסתברותי ⛔ |
| 1544 | S9 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.5328 \| כל הזוגות 5.5709 \| z=-1.36, p=0.174 |  | S9 | הסתברותי ⛔ |
| 1545 | S9 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.70 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S9 | הסתברותי ⛔ |
| 1546 | S9 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 548 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S9 | נתונים ✅ |
| 1547 | S9 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=19.4, df=20, p=0.494 \| x2: χ²=16.5, df=27, p=0.944 \| x3: χ²=38.5, df=29, p=0.112 \| x4: χ²=35.0, df=28, |  | S9 | הסתברותי ⛔ |
| 1548 | S9 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=12.57 (p=0.006) \| מול ייחוס כל הזוגות: χ²=0.78, df=4, p=0.942 |  | S9 | הסתברותי ⛔ |
| 1549 | S9 M7 | M7 Δz השכיח ביותר: 3,917,351 מופיע 1 פעמים מתוך 548 (ערכי Δz שונים: 548) |  | S9 | קידוד z 🟥 |
| 1550 | S10 M1 | M1 מרחק שריג L1: עוקבים 33.7682 \| כל הזוגות 35.4007 \| z=-1.41, p=0.159 |  | S10 | הסתברותי ⛔ |
| 1551 | S10 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.5591 \| כל הזוגות 5.6237 \| z=-1.55, p=0.122 |  | S10 | הסתברותי ⛔ |
| 1552 | S10 M3 | M3 g_(t+1) תמורה של g_t: 0 צעדים מול 0.24 צפויים לפי כל הזוגות \| P(X ≥ 0) לפי Poisson = 1.000 |  | S10 | הסתברותי ⛔ |
| 1553 | S10 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 220 צעדים, 0 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 0 |  | S10 | נתונים ✅ |
| 1554 | S10 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=9.8, df=15, p=0.835 \| x2: χ²=20.6, df=19, p=0.359 \| x3: χ²=23.7, df=22, p=0.361 \| x4: χ²=25.6, df=21,  |  | S10 | הסתברותי ⛔ |
| 1555 | S10 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=7.44 (p=0.024) \| מול ייחוס כל הזוגות: χ²=2.71, df=3, p=0.438 |  | S10 | הסתברותי ⛔ |
| 1556 | S10 M7 | M7 Δz השכיח ביותר: -1,650,918 מופיע 1 פעמים מתוך 220 (ערכי Δz שונים: 220) |  | S10 | קידוד z 🟥 |
| 1557 | S11 M1 | M1 מרחק שריג L1: עוקבים 35.4314 \| כל הזוגות 35.4083 \| z=+0.06, p=0.955 |  | S11 | הסתברותי ⛔ |
| 1558 | S11 M2 | M2 קואורדינטות שהשתנו: עוקבים 5.6001 \| כל הזוגות 5.6145 \| z=-0.96, p=0.335 |  | S11 | הסתברותי ⛔ |
| 1559 | S11 M3 | M3 g_(t+1) תמורה של g_t: 3 צעדים מול 1.37 צפויים לפי כל הזוגות \| P(X ≥ 3) לפי Poisson = 0.160 |  | S11 | הסתברותי ⛔ |
| 1560 | S11 M4 | M4 תמורה קבועה σ ∈ S7: מתוך 1748 צעדים, 3 הם תמורה כלשהי; התמורה הטובה ביותר מסבירה 1 |  | S11 | נתונים ✅ |
| 1561 | S11 M5 | M5 הזזה בכל קואורדינטה (התפלגות Δx_i, עוקבים מול כל הזוגות): x1: χ²=31.0, df=33, p=0.568 \| x2: χ²=37.2, df=38, p=0.508 \| x3: χ²=38.7, df=41, p=0.572 \| x4: χ²=23.2, df=41, |  | S11 | הסתברותי ⛔ |
| 1562 | S11 M6 | M6 pos(Abc)_t × כיוון הצעד: מבחן אי־תלות נאיבי χ²=7.58 (p=0.056) \| מול ייחוס כל הזוגות: χ²=0.76, df=4, p=0.944 |  | S11 | הסתברותי ⛔ |
| 1563 | S11 M7 | M7 Δz השכיח ביותר: -2,490,351 מופיע 1 פעמים מתוך 1748 (ערכי Δz שונים: 1748) |  | S11 | קידוד z 🟥 |

### `abc_clock/abc_periodicity.py` (22)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1564 | S1 | S1: n=170 \| g=0.0596 \| התדר החזק ביותר f=0.4471 (מחזור 2.24 שורות) \| p=0.425 \| משקל התדר 1/7 בספקטרום: 0.0013 (ממוצע לתדר: 0.0119) |  | S1 | הסתברותי ⛔ |
| 1565 | S3 | S3: n=521 \| g=0.0234 \| התדר החזק ביותר f=0.2898 (מחזור 3.45 שורות) \| p=0.445 \| משקל התדר 1/7 בספקטרום: 0.0020 (ממוצע לתדר: 0.0038) |  | S3 | הסתברותי ⛔ |
| 1566 | S4 | S4: n=230 \| g=0.0778 \| התדר החזק ביותר f=0.1130 (מחזור 8.85 שורות) \| p=0.012 \| משקל התדר 1/7 בספקטרום: 0.0055 (ממוצע לתדר: 0.0088) |  | S4 | הסתברותי ⛔ |
| 1567 | S5 | S5: n=230 \| g=0.0445 \| התדר החזק ביותר f=0.2739 (מחזור 3.65 שורות) \| p=0.514 \| משקל התדר 1/7 בספקטרום: 0.0149 (ממוצע לתדר: 0.0088) |  | S5 | הסתברותי ⛔ |
| 1568 | S6 | S6: n=147 \| g=0.0739 \| התדר החזק ביותר f=0.4626 (מחזור 2.16 שורות) \| p=0.264 \| משקל התדר 1/7 בספקטרום: 0.0002 (ממוצע לתדר: 0.0137) |  | S6 | הסתברותי ⛔ |
| 1569 | S7 | S7: n=354 \| g=0.0340 \| התדר החזק ביותר f=0.3757 (מחזור 2.66 שורות) \| p=0.348 \| משקל התדר 1/7 בספקטרום: 0.0008 (ממוצע לתדר: 0.0057) |  | S7 | הסתברותי ⛔ |
| 1570 | S8 | S8: n=384 \| g=0.0285 \| התדר החזק ביותר f=0.2656 (מחזור 3.76 שורות) \| p=0.570 \| משקל התדר 1/7 בספקטרום: 0.0018 (ממוצע לתדר: 0.0052) |  | S8 | הסתברותי ⛔ |
| 1571 | S9 | S9: n=549 \| g=0.0305 \| התדר החזק ביותר f=0.3424 (מחזור 2.92 שורות) \| p=0.057 \| משקל התדר 1/7 בספקטרום: 0.0045 (ממוצע לתדר: 0.0036) |  | S9 | הסתברותי ⛔ |
| 1572 | S10 | S10: n=221 \| g=0.0400 \| התדר החזק ביותר f=0.2579 (מחזור 3.88 שורות) \| p=0.773 \| משקל התדר 1/7 בספקטרום: 0.0111 (ממוצע לתדר: 0.0091) |  | S10 | הסתברותי ⛔ |
| 1573 | S11 | S11: n=1749 \| g=0.0088 \| התדר החזק ביותר f=0.1973 (מחזור 5.07 שורות) \| p=0.325 \| משקל התדר 1/7 בספקטרום: 0.0024 (ממוצע לתדר: 0.0011) |  | S11 | הסתברותי ⛔ |
| 1574 | g=0.3505 / ה | g=0.3505 \| התדר החזק ביותר f=0.00022 (מחזור 4558.0 שורות) \| p=0 |  | g=0. | משטרים מאוחדים ⛔ |
| 1575 | התדר f = 1/7 | התדר f = 1/7: עוצמה 1.356e+16 \| דירוג בין 2278 התדרים: 222 \| משקל בספקטרום 0.00042 (ממוצע לתדר 0.00044) |  | התדר | משטרים מאוחדים ⛔ |
| 1576 | S1 (K=39) | S1 (K=39): הצעד השכיח 20 ב־6.5% מהמעברים (אחיד: 2.6%) \| χ²=50.0, df=38, p=0.092 |  | S1 ( | הסתברותי ⛔ |
| 1577 | S3 (K=39) | S3 (K=39): הצעד השכיח 17 ב־4.6% מהמעברים (אחיד: 2.6%) \| χ²=38.4, df=38, p=0.449 |  | S3 ( | הסתברותי ⛔ |
| 1578 | S4 (K=40) | S4 (K=40): הצעד השכיח 29 ב־6.1% מהמעברים (אחיד: 2.5%) \| χ²=48.9, df=39, p=0.133 |  | S4 ( | הסתברותי ⛔ |
| 1579 | S5 (K=42) | S5 (K=42): הצעד השכיח 8 ב־5.2% מהמעברים (אחיד: 2.4%) \| χ²=37.9, df=41, p=0.611 |  | S5 ( | הסתברותי ⛔ |
| 1580 | S6 (K=45) | S6 (K=45): הצעד השכיח 16 ב־5.5% מהמעברים (אחיד: 2.2%) \| χ²=39.5, df=44, p=0.663 |  | S6 ( | הסתברותי ⛔ |
| 1581 | S7 (K=49) | S7 (K=49): הצעד השכיח 31 ב־4.2% מהמעברים (אחיד: 2.0%) \| χ²=52.2, df=48, p=0.315 |  | S7 ( | הסתברותי ⛔ |
| 1582 | S8 (K=45) | S8 (K=45): הצעד השכיח 18 ב־3.9% מהמעברים (אחיד: 2.2%) \| χ²=45.5, df=44, p=0.409 |  | S8 ( | הסתברותי ⛔ |
| 1583 | S9 (K=10) | S9 (K=10): הצעד השכיח 6 ב־11.7% מהמעברים (אחיד: 10.0%) \| χ²=4.2, df=9, p=0.901 |  | S9 ( | הסתברותי ⛔ |
| 1584 | S10 (K=8) | S10 (K=8): הצעד השכיח 4 ב־14.5% מהמעברים (אחיד: 12.5%) \| χ²=4.5, df=7, p=0.720 |  | S10  | הסתברותי ⛔ |
| 1585 | S11 (K=7) | S11 (K=7): הצעד השכיח 1 ב־16.1% מהמעברים (אחיד: 14.3%) \| χ²=9.0, df=6, p=0.174 |  | S11  | הסתברותי ⛔ |

### `stage1_time/stage1_time_analysis.py` (166)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1586 | year | 1968: 18 שורות \| שלישי:18 |  | שנה | תיאור ✅ |
| 1587 | year | 1969: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1588 | year | 1970: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1589 | year | 1971: 51 שורות \| שלישי:51 |  | שנה | תיאור ✅ |
| 1590 | year | 1972: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1591 | year | 1973: 50 שורות \| שלישי:50 |  | שנה | תיאור ✅ |
| 1592 | year | 1974: 53 שורות \| שלישי:53 |  | שנה | תיאור ✅ |
| 1593 | year | 1975: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1594 | year | 1976: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1595 | year | 1977: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1596 | year | 1978: 51 שורות \| שלישי:51 |  | שנה | תיאור ✅ |
| 1597 | year | 1979: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1598 | year | 1980: 53 שורות \| שלישי:53 |  | שנה | תיאור ✅ |
| 1599 | year | 1981: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1600 | year | 1982: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1601 | year | 1983: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1602 | year | 1984: 52 שורות \| שלישי:52 |  | שנה | תיאור ✅ |
| 1603 | year | 1985: 53 שורות \| שלישי:47, רביעי:1, חמישי:4, שישי:1 |  | שנה | תיאור ✅ |
| 1604 | year | 1986: 52 שורות \| שני:2, שלישי:47, רביעי:1, חמישי:2 |  | שנה | תיאור ✅ |
| 1605 | year | 1987: 52 שורות \| שני:2, שלישי:47, רביעי:2, חמישי:1 |  | שנה | תיאור ✅ |
| 1606 | year | 1988: 52 שורות \| שלישי:47, רביעי:1, חמישי:4 |  | שנה | תיאור ✅ |
| 1607 | year | 1989: 52 שורות \| שלישי:49, רביעי:2, חמישי:1 |  | שנה | תיאור ✅ |
| 1608 | year | 1990: 52 שורות \| שלישי:51, חמישי:1 |  | שנה | תיאור ✅ |
| 1609 | year | 1991: 52 שורות \| שני:1, שלישי:50, רביעי:1 |  | שנה | תיאור ✅ |
| 1610 | year | 1992: 52 שורות \| שלישי:46, רביעי:3, חמישי:3 |  | שנה | תיאור ✅ |
| 1611 | year | 1993: 52 שורות \| שלישי:48, רביעי:2, חמישי:2 |  | שנה | תיאור ✅ |
| 1612 | year | 1994: 52 שורות \| שלישי:48, חמישי:4 |  | שנה | תיאור ✅ |
| 1613 | year | 1995: 51 שורות \| שלישי:47, חמישי:4 |  | שנה | תיאור ✅ |
| 1614 | year | 1996: 53 שורות \| שלישי:48, חמישי:5 |  | שנה | תיאור ✅ |
| 1615 | year | 1997: 52 שורות \| שלישי:45, רביעי:1, חמישי:6 |  | שנה | תיאור ✅ |
| 1616 | year | 1998: 51 שורות \| שני:1, שלישי:45, רביעי:3, חמישי:2 |  | שנה | תיאור ✅ |
| 1617 | year | 1999: 52 שורות \| שלישי:50, רביעי:2 |  | שנה | תיאור ✅ |
| 1618 | year | 2000: 78 שורות \| שלישי:49, רביעי:1, חמישי:2, שבת:25, ראשון:1 |  | שנה | תיאור ✅ |
| 1619 | year | 2001: 104 שורות \| שלישי:51, רביעי:1, שישי:2, שבת:50 |  | שנה | תיאור ✅ |
| 1620 | year | 2002: 105 שורות \| שלישי:51, רביעי:2, שבת:51, ראשון:1 |  | שנה | תיאור ✅ |
| 1621 | year | 2003: 104 שורות \| שלישי:50, רביעי:2, חמישי:1, שבת:50, ראשון:1 |  | שנה | תיאור ✅ |
| 1622 | year | 2004: 105 שורות \| שלישי:49, רביעי:3, שישי:11, שבת:41, ראשון:1 |  | שנה | תיאור ✅ |
| 1623 | year | 2005: 106 שורות \| שלישי:51, רביעי:1, חמישי:3, שישי:2, שבת:49 |  | שנה | תיאור ✅ |
| 1624 | year | 2006: 115 שורות \| שלישי:50, רביעי:2, חמישי:12, שבת:50, ראשון:1 |  | שנה | תיאור ✅ |
| 1625 | year | 2007: 117 שורות \| שני:1, שלישי:49, רביעי:3, חמישי:13, שבת:49, ראשון:2 |  | שנה | תיאור ✅ |
| 1626 | year | 2008: 108 שורות \| שלישי:49, רביעי:3, חמישי:4, שישי:2, שבת:50 |  | שנה | תיאור ✅ |
| 1627 | year | 2009: 113 שורות \| שלישי:50, רביעי:2, חמישי:9, שבת:51, ראשון:1 |  | שנה | תיאור ✅ |
| 1628 | year | 2010: 108 שורות \| שלישי:50, רביעי:2, חמישי:4, שבת:50, ראשון:2 |  | שנה | תיאור ✅ |
| 1629 | year | 2011: 105 שורות \| שלישי:48, רביעי:4, שבת:49, ראשון:4 |  | שנה | תיאור ✅ |
| 1630 | year | 2012: 118 שורות \| שני:1, שלישי:49, חמישי:16, שישי:1, שבת:48, ראשון:3 |  | שנה | תיאור ✅ |
| 1631 | year | 2013: 105 שורות \| שלישי:50, רביעי:3, שבת:50, ראשון:2 |  | שנה | תיאור ✅ |
| 1632 | year | 2014: 104 שורות \| שלישי:49, רביעי:3, שבת:50, ראשון:2 |  | שנה | תיאור ✅ |
| 1633 | year | 2015: 104 שורות \| שני:1, שלישי:50, רביעי:1, שבת:49, ראשון:3 |  | שנה | תיאור ✅ |
| 1634 | year | 2016: 105 שורות \| שני:1, שלישי:50, רביעי:1, שבת:50, ראשון:3 |  | שנה | תיאור ✅ |
| 1635 | year | 2017: 116 שורות \| שלישי:49, רביעי:3, חמישי:12, שבת:50, ראשון:2 |  | שנה | תיאור ✅ |
| 1636 | year | 2018: 118 שורות \| שני:2, שלישי:49, רביעי:1, חמישי:14, שבת:49, ראשון:3 |  | שנה | תיאור ✅ |
| 1637 | year | 2019: 119 שורות \| שני:1, שלישי:50, רביעי:1, חמישי:15, שבת:49, ראשון:3 |  | שנה | תיאור ✅ |
| 1638 | year | 2020: 97 שורות \| שלישי:42, חמישי:13, שבת:42 |  | שנה | תיאור ✅ |
| 1639 | year | 2021: 118 שורות \| שני:1, שלישי:48, רביעי:2, חמישי:16, שבת:49, ראשון:2 |  | שנה | תיאור ✅ |
| 1640 | year | 2022: 118 שורות \| שני:1, שלישי:49, חמישי:16, שבת:50, ראשון:2 |  | שנה | תיאור ✅ |
| 1641 | year | 2023: 106 שורות \| שלישי:48, חמישי:16, שבת:41, ראשון:1 |  | שנה | תיאור ✅ |
| 1642 | year | 2024: 119 שורות \| שלישי:51, רביעי:1, חמישי:15, שבת:50, ראשון:2 |  | שנה | תיאור ✅ |
| 1643 | year | 2025: 116 שורות \| שני:1, שלישי:47, חמישי:17, שבת:48, ראשון:3 |  | שנה | תיאור ✅ |
| 1644 | year | 2026: 99 שורות \| שלישי:40, רביעי:1, חמישי:14, שבת:42, ראשון:2 |  | שנה | תיאור ✅ |
| 1645 | R1 | מרווחי ימים: R1: 7 ימים:690, 14 ימים:2, 21 ימים:1 |  | R1 | תיאור ✅ |
| 1646 | R2 | מרווחי ימים: R2: 3 ימים:1, 4 ימים:1, 5 ימים:1, 6 ימים:2, 7 ימים:220, 8 ימים:2, 9 ימים:1, 14 ימים:1 |  | R2 | תיאור ✅ |
| 1647 | R3 | מרווחי ימים: R3: 2 ימים:1, 5 ימים:5, 6 ימים:6, 7 ימים:204, 8 ימים:8, 9 ימים:4, 12 ימים:1 |  | R3 | תיאור ✅ |
| 1648 | R4 | מרווחי ימים: R4: 5 ימים:3, 6 ימים:6, 7 ימים:128, 8 ימים:4, 9 ימים:4, 14 ימים:1 |  | R4 | תיאור ✅ |
| 1649 | R5 | מרווחי ימים: R5: 5 ימים:14, 6 ימים:7, 7 ימים:309, 8 ימים:6, 9 ימים:15, 13 ימים:1, 14 ימים:1 |  | R5 | תיאור ✅ |
| 1650 | R6 | מרווחי ימים: R6: 2 ימים:5, 3 ימים:188, 4 ימים:186, 5 ימים:3, 7 ימים:1 |  | R6 | תיאור ✅ |
| 1651 | R7 | מרווחי ימים: R7: 2 ימים:71, 3 ימים:247, 4 ימים:216, 5 ימים:6, 7 ימים:2 |  | R7 | תיאור ✅ |
| 1652 | R8 | מרווחי ימים: R8: 2 ימים:25, 3 ימים:105, 4 ימים:93, 5 ימים:3 |  | R8 | תיאור ✅ |
| 1653 | R9 | מרווחי ימים: R9: 2 ימים:346, 3 ימים:737, 4 ימים:594, 5 ימים:64, 7 ימים:2, 9 ימים:1, 11 ימים:1, 21 ימים:1, 33 ימים:1, 39 ימים:1 |  | R9 | תיאור ✅ |
| 1654 | R1 | R1 \| חודש → ממוצע Abc \| F=2.51 (11,682) \| p=0.004 ← מובהק |  | R1 | הסתברותי ⛔ |
| 1655 | R1 | R1 \| חודש → ממוצע סכום Q..y \| F=1.26 (11,682) \| p=0.241 |  | R1 | הסתברותי ⛔ |
| 1656 | R1 | R1 \| מגמת זמן ↔ Abc \| r=+0.007 \| p=0.861 |  | R1 | הסתברותי ⛔ |
| 1657 | R1 | R1 \| מגמת זמן ↔ סכום Q..y \| r=-0.012 \| p=0.748 |  | R1 | הסתברותי ⛔ |
| 1658 | R1 | R1 \| יום בחודש ↔ Abc \| r=-0.005 \| p=0.892 |  | R1 | הסתברותי ⛔ |
| 1659 | R1 | R1 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 15 מול 14.2 צפוי |  | R1 | הסתברותי ⛔ |
| 1660 | R1 | R1 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 84/693 מול 99.0 צפוי |  | R1 | הסתברותי ⛔ |
| 1661 | R2 | R2 \| חודש → ממוצע Abc \| F=1.35 (11,218) \| p=0.196 |  | R2 | הסתברותי ⛔ |
| 1662 | R2 | R2 \| חודש → ממוצע סכום Q..y \| F=0.83 (11,218) \| p=0.606 |  | R2 | הסתברותי ⛔ |
| 1663 | R2 | R2 \| מגמת זמן ↔ Abc \| r=-0.100 \| p=0.132 |  | R2 | הסתברותי ⛔ |
| 1664 | R2 | R2 \| מגמת זמן ↔ סכום Q..y \| r=-0.100 \| p=0.130 |  | R2 | הסתברותי ⛔ |
| 1665 | R2 | R2 \| יום בחודש ↔ Abc \| r=+0.004 \| p=0.951 |  | R2 | הסתברותי ⛔ |
| 1666 | R2 | R2 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 7 מול 4.7 צפוי |  | R2 | הסתברותי ⛔ |
| 1667 | R2 | R2 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 30/229 מול 32.7 צפוי |  | R2 | הסתברותי ⛔ |
| 1668 | R3 | R3 \| חודש → ממוצע Abc \| F=0.37 (11,218) \| p=0.966 |  | R3 | הסתברותי ⛔ |
| 1669 | R3 | R3 \| חודש → ממוצע סכום Q..y \| F=0.88 (11,218) \| p=0.563 |  | R3 | הסתברותי ⛔ |
| 1670 | R3 | R3 \| מגמת זמן ↔ Abc \| r=+0.020 \| p=0.761 |  | R3 | הסתברותי ⛔ |
| 1671 | R3 | R3 \| מגמת זמן ↔ סכום Q..y \| r=+0.012 \| p=0.856 |  | R3 | הסתברותי ⛔ |
| 1672 | R3 | R3 \| יום בחודש ↔ Abc \| r=+0.108 \| p=0.103 |  | R3 | הסתברותי ⛔ |
| 1673 | R3 | R3 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 8 מול 4.7 צפוי |  | R3 | הסתברותי ⛔ |
| 1674 | R3 | R3 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 32/229 מול 32.7 צפוי |  | R3 | הסתברותי ⛔ |
| 1675 | R4 | R4 \| חודש → ממוצע Abc \| F=1.18 (11,135) \| p=0.309 |  | R4 | הסתברותי ⛔ |
| 1676 | R4 | R4 \| חודש → ממוצע סכום Q..y \| F=0.86 (11,135) \| p=0.577 |  | R4 | הסתברותי ⛔ |
| 1677 | R4 | R4 \| מגמת זמן ↔ Abc \| r=+0.062 \| p=0.459 |  | R4 | הסתברותי ⛔ |
| 1678 | R4 | R4 \| מגמת זמן ↔ סכום Q..y \| r=-0.090 \| p=0.281 |  | R4 | הסתברותי ⛔ |
| 1679 | R4 | R4 \| יום בחודש ↔ Abc \| r=+0.034 \| p=0.685 |  | R4 | הסתברותי ⛔ |
| 1680 | R4 | R4 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 4 מול 3.0 צפוי |  | R4 | הסתברותי ⛔ |
| 1681 | R4 | R4 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 19/146 מול 20.9 צפוי |  | R4 | הסתברותי ⛔ |
| 1682 | R5 | R5 \| יום בשבוע → ממוצע Abc \| F=0.12 (1,344) \| p=0.733 |  | R5 | הסתברותי ⛔ |
| 1683 | R5 | R5 \| יום בשבוע → ממוצע Q \| F=1.26 (1,344) \| p=0.263 |  | R5 | הסתברותי ⛔ |
| 1684 | R5 | R5 \| יום בשבוע → ממוצע W \| F=2.26 (1,344) \| p=0.134 |  | R5 | הסתברותי ⛔ |
| 1685 | R5 | R5 \| יום בשבוע → ממוצע E \| F=3.16 (1,344) \| p=0.076 |  | R5 | הסתברותי ⛔ |
| 1686 | R5 | R5 \| יום בשבוע → ממוצע R \| F=0.12 (1,344) \| p=0.727 |  | R5 | הסתברותי ⛔ |
| 1687 | R5 | R5 \| יום בשבוע → ממוצע T \| F=0.23 (1,344) \| p=0.630 |  | R5 | הסתברותי ⛔ |
| 1688 | R5 | R5 \| יום בשבוע → ממוצע y \| F=0.04 (1,344) \| p=0.848 |  | R5 | הסתברותי ⛔ |
| 1689 | R5 | R5 \| חודש → ממוצע Abc \| F=0.62 (11,342) \| p=0.814 |  | R5 | הסתברותי ⛔ |
| 1690 | R5 | R5 \| חודש → ממוצע סכום Q..y \| F=1.40 (11,342) \| p=0.173 |  | R5 | הסתברותי ⛔ |
| 1691 | R5 | R5 \| מגמת זמן ↔ Abc \| r=-0.055 \| p=0.299 |  | R5 | הסתברותי ⛔ |
| 1692 | R5 | R5 \| מגמת זמן ↔ סכום Q..y \| r=-0.005 \| p=0.925 |  | R5 | הסתברותי ⛔ |
| 1693 | R5 | R5 \| יום בחודש ↔ Abc \| r=+0.047 \| p=0.379 |  | R5 | הסתברותי ⛔ |
| 1694 | R5 | R5 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 6 מול 7.2 צפוי |  | R5 | הסתברותי ⛔ |
| 1695 | R5 | R5 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 52/353 מול 50.4 צפוי |  | R5 | הסתברותי ⛔ |
| 1696 | R6 | R6 \| יום בשבוע → ממוצע Abc \| F=0.72 (1,362) \| p=0.396 |  | R6 | הסתברותי ⛔ |
| 1697 | R6 | R6 \| יום בשבוע → ממוצע Q \| F=2.95 (1,362) \| p=0.087 |  | R6 | הסתברותי ⛔ |
| 1698 | R6 | R6 \| יום בשבוע → ממוצע W \| F=1.74 (1,362) \| p=0.188 |  | R6 | הסתברותי ⛔ |
| 1699 | R6 | R6 \| יום בשבוע → ממוצע E \| F=4.12 (1,362) \| p=0.043 ← מובהק |  | R6 | הסתברותי ⛔ |
| 1700 | R6 | R6 \| יום בשבוע → ממוצע R \| F=3.61 (1,362) \| p=0.058 |  | R6 | הסתברותי ⛔ |
| 1701 | R6 | R6 \| יום בשבוע → ממוצע T \| F=1.18 (1,362) \| p=0.278 |  | R6 | הסתברותי ⛔ |
| 1702 | R6 | R6 \| יום בשבוע → ממוצע y \| F=0.42 (1,362) \| p=0.518 |  | R6 | הסתברותי ⛔ |
| 1703 | R6 | R6 \| חודש → ממוצע Abc \| F=1.14 (11,372) \| p=0.328 |  | R6 | הסתברותי ⛔ |
| 1704 | R6 | R6 \| חודש → ממוצע סכום Q..y \| F=1.65 (11,372) \| p=0.082 |  | R6 | הסתברותי ⛔ |
| 1705 | R6 | R6 \| מגמת זמן ↔ Abc \| r=+0.063 \| p=0.220 |  | R6 | הסתברותי ⛔ |
| 1706 | R6 | R6 \| מגמת זמן ↔ סכום Q..y \| r=+0.024 \| p=0.639 |  | R6 | הסתברותי ⛔ |
| 1707 | R6 | R6 \| יום בחודש ↔ Abc \| r=+0.059 \| p=0.251 |  | R6 | הסתברותי ⛔ |
| 1708 | R6 | R6 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 12 מול 7.8 צפוי |  | R6 | הסתברותי ⛔ |
| 1709 | R6 | R6 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 43/383 מול 54.7 צפוי |  | R6 | הסתברותי ⛔ |
| 1710 | R7 | R7 \| יום בשבוע × Abc \| χ²=20.4, df=18 \| p=0.310 |  | R7 | הסתברותי ⛔ |
| 1711 | R7 | R7 \| יום בשבוע → ממוצע Q \| F=1.04 (2,517) \| p=0.353 |  | R7 | הסתברותי ⛔ |
| 1712 | R7 | R7 \| יום בשבוע → ממוצע W \| F=0.60 (2,517) \| p=0.552 |  | R7 | הסתברותי ⛔ |
| 1713 | R7 | R7 \| יום בשבוע → ממוצע E \| F=0.19 (2,517) \| p=0.824 |  | R7 | הסתברותי ⛔ |
| 1714 | R7 | R7 \| יום בשבוע → ממוצע R \| F=0.14 (2,517) \| p=0.872 |  | R7 | הסתברותי ⛔ |
| 1715 | R7 | R7 \| יום בשבוע → ממוצע T \| F=1.22 (2,517) \| p=0.295 |  | R7 | הסתברותי ⛔ |
| 1716 | R7 | R7 \| יום בשבוע → ממוצע y \| F=1.33 (2,517) \| p=0.267 |  | R7 | הסתברותי ⛔ |
| 1717 | R7 | R7 \| חודש → ממוצע Abc \| F=0.65 (11,531) \| p=0.785 |  | R7 | הסתברותי ⛔ |
| 1718 | R7 | R7 \| חודש → ממוצע סכום Q..y \| F=1.65 (11,531) \| p=0.083 |  | R7 | הסתברותי ⛔ |
| 1719 | R7 | R7 \| מגמת זמן ↔ Abc \| r=-0.021 \| p=0.618 |  | R7 | הסתברותי ⛔ |
| 1720 | R7 | R7 \| מגמת זמן ↔ סכום Q..y \| r=-0.006 \| p=0.886 |  | R7 | הסתברותי ⛔ |
| 1721 | R7 | R7 \| יום בחודש ↔ Abc \| r=-0.087 \| p=0.043 ← מובהק |  | R7 | הסתברותי ⛔ |
| 1722 | R7 | R7 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 62 מול 54.3 צפוי |  | R7 | הסתברותי ⛔ |
| 1723 | R7 | R7 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 83/542 מול 77.4 צפוי |  | R7 | הסתברותי ⛔ |
| 1724 | R8 | R8 \| יום בשבוע × Abc \| χ²=8.7, df=7 \| p=0.279 |  | R8 | הסתברותי ⛔ |
| 1725 | R8 | R8 \| יום בשבוע → ממוצע Q \| F=0.01 (1,207) \| p=0.929 |  | R8 | הסתברותי ⛔ |
| 1726 | R8 | R8 \| יום בשבוע → ממוצע W \| F=0.11 (1,207) \| p=0.740 |  | R8 | הסתברותי ⛔ |
| 1727 | R8 | R8 \| יום בשבוע → ממוצע E \| F=0.21 (1,207) \| p=0.651 |  | R8 | הסתברותי ⛔ |
| 1728 | R8 | R8 \| יום בשבוע → ממוצע R \| F=0.06 (1,207) \| p=0.812 |  | R8 | הסתברותי ⛔ |
| 1729 | R8 | R8 \| יום בשבוע → ממוצע T \| F=0.04 (1,207) \| p=0.847 |  | R8 | הסתברותי ⛔ |
| 1730 | R8 | R8 \| יום בשבוע → ממוצע y \| F=1.36 (1,207) \| p=0.244 |  | R8 | הסתברותי ⛔ |
| 1731 | R8 | R8 \| חודש → ממוצע Abc \| F=0.88 (11,215) \| p=0.565 |  | R8 | הסתברותי ⛔ |
| 1732 | R8 | R8 \| חודש → ממוצע סכום Q..y \| F=1.26 (11,215) \| p=0.248 |  | R8 | הסתברותי ⛔ |
| 1733 | R8 | R8 \| מגמת זמן ↔ Abc \| r=+0.032 \| p=0.634 |  | R8 | הסתברותי ⛔ |
| 1734 | R8 | R8 \| מגמת זמן ↔ סכום Q..y \| r=+0.055 \| p=0.409 |  | R8 | הסתברותי ⛔ |
| 1735 | R8 | R8 \| יום בחודש ↔ Abc \| r=+0.074 \| p=0.264 |  | R8 | הסתברותי ⛔ |
| 1736 | R8 | R8 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 31 מול 28.4 צפוי |  | R8 | הסתברותי ⛔ |
| 1737 | R8 | R8 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 31/226 מול 32.3 צפוי |  | R8 | הסתברותי ⛔ |
| 1738 | R9 | R9 \| יום בשבוע × Abc \| χ²=31.7, df=24 \| p=0.136 |  | R9 | הסתברותי ⛔ |
| 1739 | R9 | R9 \| יום בשבוע → ממוצע Q \| F=1.67 (4,1734) \| p=0.155 |  | R9 | הסתברותי ⛔ |
| 1740 | R9 | R9 \| יום בשבוע → ממוצע W \| F=1.32 (4,1734) \| p=0.260 |  | R9 | הסתברותי ⛔ |
| 1741 | R9 | R9 \| יום בשבוע → ממוצע E \| F=0.76 (4,1734) \| p=0.554 |  | R9 | הסתברותי ⛔ |
| 1742 | R9 | R9 \| יום בשבוע → ממוצע R \| F=1.46 (4,1734) \| p=0.212 |  | R9 | הסתברותי ⛔ |
| 1743 | R9 | R9 \| יום בשבוע → ממוצע T \| F=0.76 (4,1734) \| p=0.553 |  | R9 | הסתברותי ⛔ |
| 1744 | R9 | R9 \| יום בשבוע → ממוצע y \| F=1.11 (4,1734) \| p=0.352 |  | R9 | הסתברותי ⛔ |
| 1745 | R9 | R9 \| חודש → ממוצע Abc \| F=0.43 (11,1737) \| p=0.945 |  | R9 | הסתברותי ⛔ |
| 1746 | R9 | R9 \| חודש → ממוצע סכום Q..y \| F=1.51 (11,1737) \| p=0.122 |  | R9 | הסתברותי ⛔ |
| 1747 | R9 | R9 \| מגמת זמן ↔ Abc \| r=+0.022 \| p=0.365 |  | R9 | הסתברותי ⛔ |
| 1748 | R9 | R9 \| מגמת זמן ↔ סכום Q..y \| r=+0.008 \| p=0.745 |  | R9 | הסתברותי ⛔ |
| 1749 | R9 | R9 \| יום בחודש ↔ Abc \| r=+0.019 \| p=0.428 |  | R9 | הסתברותי ⛔ |
| 1750 | R9 | R9 \| Abc = מספר היום בשבוע (א׳=1…ש׳=7) \| 269 מול 249.9 צפוי |  | R9 | הסתברותי ⛔ |
| 1751 | R9 | R9 \| ΔAbc mod 7 = מרווח ימים mod 7 \| 249/1748 מול 249.7 צפוי |  | R9 | הסתברותי ⛔ |

### `structural_breaks/structural_breaks.py` (65)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1752 | break | n = 4558 \| עונש BIC לכל מקטע: β = 25.27 |  | 4558 | הסתברותי ⛔ |
| 1753 | break | שבר לפני שורה 170 \| 1971-11-30 → 1971-12-07 \| LR = 69.4 \| p ≈ 8.52e-16 |  | 4558 | הסתברותי ⛔ |
| 1754 | break | שבר לפני שורה 173 \| 1971-12-21 → 1972-01-04 \| LR = 186.7 \| p ≈ 2.92e-41 |  | 4558 | הסתברותי ⛔ |
| 1755 | break | שבר לפני שורה 694 \| 1982-01-12 → 1982-01-19 \| LR = 200.5 \| p ≈ 2.97e-44 |  | 4558 | הסתברותי ⛔ |
| 1756 | break | שבר לפני שורה 924 \| 1986-06-10 → 1986-06-17 \| LR = 170.0 \| p ≈ 1.23e-37 |  | 4558 | הסתברותי ⛔ |
| 1757 | break | שבר לפני שורה 1154 \| 1990-11-06 → 1990-11-13 \| LR = 239.2 \| p ≈ 1.14e-52 |  | 4558 | הסתברותי ⛔ |
| 1758 | break | שבר לפני שורה 1301 \| 1993-09-07 → 1993-09-14 \| LR = 187.6 \| p ≈ 1.82e-41 |  | 4558 | הסתברותי ⛔ |
| 1759 | break | שבר לפני שורה 1655 \| 2000-07-04 → 2000-07-08 \| LR = 490.1 \| p ≈ 3.80e-107 |  | 4558 | הסתברותי ⛔ |
| 1760 | break | שבר לפני שורה 2039 \| 2004-03-09 → 2004-03-12 \| LR = 3,739.0 \| p ≈ 0.00e+00 |  | 4558 | הסתברותי ⛔ |
| 1761 | break | שבר לפני שורה 2588 \| 2009-02-24 → 2009-02-28 \| LR = 699.6 \| p ≈ 1.23e-152 |  | 4558 | הסתברותי ⛔ |
| 1762 | break | שבר לפני שורה 2809 \| 2011-03-01 → 2011-03-05 \| LR = 467.1 \| p ≈ 3.73e-102 |  | 4558 | הסתברותי ⛔ |
| 1763 | break | שבר לפני שורה 908 \| 1986-02-18 → 1986-02-25 \| LR = 36.6 \| p ≈ 1.13e-08 \| ממוצע 5.67 → 6.39 |  | 4558 | הסתברותי ⛔ |
| 1764 | break | שבר לפני שורה 2082 \| 2004-08-07 → 2004-08-10 \| LR = 151.1 \| p ≈ 1.52e-33 \| ממוצע 6.39 → 4.64 |  | 4558 | הסתברותי ⛔ |
| 1765 | break | שבר לפני שורה 2585 \| 2009-02-14 → 2009-02-17 \| LR = 53.4 \| p ≈ 2.51e-12 \| ממוצע 4.64 → 5.52 |  | 4558 | הסתברותי ⛔ |
| 1766 | break | שבר לפני שורה 1016 \| 1988-03-15 → 1988-03-22 \| LR = 42.8 \| p ≈ 5.05e-10 \| ממוצע 11.50 → 12.99 |  | 4558 | הסתברותי ⛔ |
| 1767 | break | שבר לפני שורה 2039 \| 2004-03-09 → 2004-03-12 \| LR = 158.9 \| p ≈ 3.16e-35 \| ממוצע 12.99 → 9.72 |  | 4558 | הסתברותי ⛔ |
| 1768 | break | שבר לפני שורה 2600 \| 2009-04-02 → 2009-04-04 \| LR = 30.7 \| p ≈ 2.12e-07 \| ממוצע 9.72 → 10.93 |  | 4558 | הסתברותי ⛔ |
| 1769 | break | שבר לפני שורה 1143 \| 1990-08-21 → 1990-08-28 \| LR = 85.8 \| p ≈ 2.32e-19 \| ממוצע 17.24 → 19.80 |  | 4558 | הסתברותי ⛔ |
| 1770 | break | שבר לפני שורה 2039 \| 2004-03-09 → 2004-03-12 \| LR = 246.2 \| p ≈ 3.48e-54 \| ממוצע 19.80 → 14.84 |  | 4558 | הסתברותי ⛔ |
| 1771 | break | שבר לפני שורה 2609 \| 2009-05-02 → 2009-05-05 \| LR = 40.4 \| p ≈ 1.72e-09 \| ממוצע 14.84 → 16.30 |  | 4558 | הסתברותי ⛔ |
| 1772 | break | שבר לפני שורה 1102 \| 1989-11-07 → 1989-11-14 \| LR = 159.6 \| p ≈ 2.20e-35 \| ממוצע 22.91 → 26.75 |  | 4558 | הסתברותי ⛔ |
| 1773 | break | שבר לפני שורה 2039 \| 2004-03-09 → 2004-03-12 \| LR = 385.7 \| p ≈ 1.81e-84 \| ממוצע 26.75 → 20.13 |  | 4558 | הסתברותי ⛔ |
| 1774 | break | שבר לפני שורה 2599 \| 2009-03-31 → 2009-04-02 \| LR = 43.6 \| p ≈ 3.34e-10 \| ממוצע 20.13 → 21.64 |  | 4558 | הסתברותי ⛔ |
| 1775 | break | שבר לפני שורה 977 \| 1987-06-16 → 1987-06-23 \| LR = 55.7 \| p ≈ 8.00e-13 \| ממוצע 28.67 → 31.36 |  | 4558 | הסתברותי ⛔ |
| 1776 | break | שבר לפני שורה 1302 \| 1993-09-14 → 1993-09-21 \| LR = 60.3 \| p ≈ 8.07e-14 \| ממוצע 31.36 → 35.61 |  | 4558 | הסתברותי ⛔ |
| 1777 | break | שבר לפני שורה 1665 \| 2000-08-08 → 2000-08-12 \| LR = 42.8 \| p ≈ 5.09e-10 \| ממוצע 35.61 → 32.29 |  | 4558 | הסתברותי ⛔ |
| 1778 | break | שבר לפני שורה 2039 \| 2004-03-09 → 2004-03-12 \| LR = 343.4 \| p ≈ 2.73e-75 \| ממוצע 32.29 → 25.12 |  | 4558 | הסתברותי ⛔ |
| 1779 | break | שבר לפני שורה 2597 \| 2009-03-24 → 2009-03-28 \| LR = 69.6 \| p ≈ 7.87e-16 \| ממוצע 25.12 → 27.13 |  | 4558 | הסתברותי ⛔ |
| 1780 | break | שבר לפני שורה 995 \| 1987-10-20 → 1987-10-27 \| LR = 134.5 \| p ≈ 6.32e-30 \| ממוצע 34.66 → 38.07 |  | 4558 | הסתברותי ⛔ |
| 1781 | break | שבר לפני שורה 1302 \| 1993-09-14 → 1993-09-21 \| LR = 91.3 \| p ≈ 1.47e-20 \| ממוצע 38.07 → 42.46 |  | 4558 | הסתברותי ⛔ |
| 1782 | break | שבר לפני שורה 1655 \| 2000-07-04 → 2000-07-08 \| LR = 58.5 \| p ≈ 1.97e-13 \| ממוצע 42.46 → 39.31 |  | 4558 | הסתברותי ⛔ |
| 1783 | break | שבר לפני שורה 2039 \| 2004-03-09 → 2004-03-12 \| LR = 206.6 \| p ≈ 1.34e-45 \| ממוצע 39.31 → 28.56 |  | 4558 | הסתברותי ⛔ |
| 1784 | break | שבר לפני שורה 2118 \| 2004-12-11 → 2004-12-14 \| LR = 26.0 \| p ≈ 2.32e-06 \| ממוצע 28.56 → 30.06 |  | 4558 | הסתברותי ⛔ |
| 1785 | break | שבר לפני שורה 2586 \| 2009-02-17 → 2009-02-21 \| LR = 151.1 \| p ≈ 1.56e-33 \| ממוצע 30.06 → 32.61 |  | 4558 | הסתברותי ⛔ |
| 1786 | break | שבר לפני שורה 1187 \| 1991-07-02 → 1991-07-09 \| LR = 88.1 \| p ≈ 7.39e-20 \| ממוצע 20.26 → 24.52 |  | 4558 | הסתברותי ⛔ |
| 1787 | break | שבר לפני שורה 2038 \| 2004-03-05 → 2004-03-09 \| LR = 1,853.3 \| p ≈ 0.00e+00 \| ממוצע 24.52 → 5.67 |  | 4558 | הסתברותי ⛔ |
| 1788 | break | שבר לפני שורה 2589 \| 2009-02-28 → 2009-03-03 \| LR = 326.1 \| p ≈ 1.53e-71 \| ממוצע 5.67 → 4.04 |  | 4558 | הסתברותי ⛔ |
| 1789 | break | שבר סביב 1971-07-06 → 1971-07-13 \| LR = 123.4 \| p ≈ 1.56e-27 \| ממוצע מרווח 7.00 → 7.23 ימים |  | 4558 | הסתברותי ⛔ |
| 1790 | break | שבר סביב 1972-02-08 → 1972-02-15 \| LR = 90.9 \| p ≈ 1.82e-20 \| ממוצע מרווח 7.23 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1791 | break | שבר סביב 1973-07-10 → 1973-07-17 \| LR = 193.5 \| p ≈ 9.62e-43 \| ממוצע מרווח 7.00 → 7.47 ימים |  | 4558 | הסתברותי ⛔ |
| 1792 | break | שבר סביב 1974-02-19 → 1974-02-26 \| LR = 836.7 \| p ≈ 2.09e-182 \| ממוצע מרווח 7.47 → 7.01 ימים |  | 4558 | הסתברותי ⛔ |
| 1793 | break | שבר סביב 1985-07-30 → 1985-08-02 \| LR = 623.3 \| p ≈ 4.55e-136 \| ממוצע מרווח 7.01 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1794 | break | שבר סביב 1986-10-21 → 1986-10-28 \| LR = 185.4 \| p ≈ 5.49e-41 \| ממוצע מרווח 7.00 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1795 | break | שבר סביב 1990-04-24 → 1990-05-03 \| LR = 103.0 \| p ≈ 4.28e-23 \| ממוצע מרווח 7.00 → 7.18 ימים |  | 4558 | הסתברותי ⛔ |
| 1796 | break | שבר סביב 1991-01-22 → 1991-01-29 \| LR = 90.8 \| p ≈ 1.91e-20 \| ממוצע מרווח 7.18 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1797 | break | שבר סביב 1992-04-28 → 1992-05-07 \| LR = 35.9 \| p ≈ 1.61e-08 \| ממוצע מרווח 7.00 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1798 | break | שבר סביב 1995-09-19 → 1995-09-28 \| LR = 58.1 \| p ≈ 2.40e-13 \| ממוצע מרווח 7.00 → 7.23 ימים |  | 4558 | הסתברותי ⛔ |
| 1799 | break | שבר סביב 1996-04-30 → 1996-05-07 \| LR = 60.3 \| p ≈ 7.88e-14 \| ממוצע מרווח 7.23 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1800 | break | שבר סביב 1997-04-15 → 1997-04-24 \| LR = 47.3 \| p ≈ 5.48e-11 \| ממוצע מרווח 7.00 → 7.09 ימים |  | 4558 | הסתברותי ⛔ |
| 1801 | break | שבר סביב 1998-11-10 → 1998-11-17 \| LR = 72.0 \| p ≈ 2.30e-16 \| ממוצע מרווח 7.09 → 7.00 ימים |  | 4558 | הסתברותי ⛔ |
| 1802 | break | שבר סביב 2000-07-04 → 2000-07-08 \| LR = 1,140.2 \| p ≈ 2.58e-248 \| ממוצע מרווח 7.00 → 3.50 ימים |  | 4558 | הסתברותי ⛔ |
| 1803 | break | שבר סביב 2005-09-17 → 2005-09-20 \| LR = 98.6 \| p ≈ 3.91e-22 \| ממוצע מרווח 3.50 → 3.24 ימים |  | 4558 | הסתברותי ⛔ |
| 1804 | break | שבר סביב 2010-09-21 → 2010-09-25 \| LR = 38.4 \| p ≈ 4.56e-09 \| ממוצע מרווח 3.24 → 3.50 ימים |  | 4558 | הסתברותי ⛔ |
| 1805 | break | שבר סביב 2011-09-27 → 2011-10-02 \| LR = 49.5 \| p ≈ 1.75e-11 \| ממוצע מרווח 3.50 → 3.16 ימים |  | 4558 | הסתברותי ⛔ |
| 1806 | break | שבר סביב 2012-12-22 → 2012-12-25 \| LR = 65.9 \| p ≈ 4.86e-15 \| ממוצע מרווח 3.16 → 3.50 ימים |  | 4558 | הסתברותי ⛔ |
| 1807 | break | שבר סביב 2017-03-18 → 2017-03-21 \| LR = 106.5 \| p ≈ 7.44e-24 \| ממוצע מרווח 3.50 → 3.08 ימים |  | 4558 | הסתברותי ⛔ |
| 1808 | break | שבר סביב 2020-03-17 → 2020-04-25 \| LR = 687.7 \| p ≈ 4.68e-150 \| ממוצע מרווח 3.08 → 4.34 ימים |  | 4558 | הסתברותי ⛔ |
| 1809 | break | שבר סביב 2020-10-20 → 2020-10-24 \| LR = 638.9 \| p ≈ 1.81e-139 \| ממוצע מרווח 4.34 → 3.13 ימים |  | 4558 | הסתברותי ⛔ |
| 1810 | break | שבר סביב 2023-08-19 → 2023-08-22 \| LR = 225.7 \| p ≈ 9.63e-50 \| ממוצע מרווח 3.13 → 3.97 ימים |  | 4558 | הסתברותי ⛔ |
| 1811 | break | שבר סביב 2023-12-16 → 2023-12-19 \| LR = 178.0 \| p ≈ 2.26e-39 \| ממוצע מרווח 3.97 → 3.11 ימים |  | 4558 | הסתברותי ⛔ |
| 1812 | break | שבר סביב 2025-06-10 → 2025-06-12 \| LR = 27.0 \| p ≈ 1.34e-06 \| ממוצע מרווח 3.11 → 3.14 ימים |  | 4558 | הסתברותי ⛔ |
| 1813 | break | שבר לפני שורה 886 \| 1985-09-10 → 1985-09-19 \| LR = 107.1 \| p ≈ 8.09e-21 |  | 4558 | הסתברותי ⛔ |
| 1814 | break | שבר לפני שורה 1655 \| 2000-07-04 → 2000-07-08 \| LR = 604.5 \| p ≈ 2.44e-127 |  | 4558 | הסתברותי ⛔ |
| 1815 | break | שבר לפני שורה 2200 \| 2005-09-27 → 2005-09-29 \| LR = 68.0 \| p ≈ 1.07e-12 |  | 4558 | הסתברותי ⛔ |
| 1816 | break | שבר לפני שורה 3482 \| 2017-06-13 → 2017-06-15 \| LR = 67.7 \| p ≈ 1.23e-12 |  | 4558 | הסתברותי ⛔ |

### `generator/analyze_generator.py` (205)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 1817 | axioms.strict_order_rows | strict_order_rows = 4557 |  | 4558 | נתונים ✅ |
| 1818 | axioms.strict_order_violations | strict_order_violations = [{'date': '1983-04-19', 'id': 8316, 'xlsx_row': 3800, 'A': [6, 12, 13, 31, 34, 33]}] |  | 4558 | נתונים ✅ |
| 1819 | axioms.distinct6_rows | distinct6_rows = 4558 |  | 4558 | נתונים ✅ |
| 1820 | axioms.range_A_violations | range_A_violations = [] |  | 4558 | נתונים ✅ |
| 1821 | axioms.range_c_violations | range_c_violations = [] |  | 4558 | נתונים ✅ |
| 1822 | axioms.sep_violations | sep_violations = [{'date': '1971-12-21', 'id': 7151, 'A': [6, 18, 21, 24, 28, 36], 'c': 6}] |  | 4558 | נתונים ✅ |
| 1823 | axioms.dup_rows_global | dup_rows_global = 1 |  | 4558 | נתונים ✅ |
| 1824 | axioms.dup_sets_global | dup_sets_global = 5 |  | 4558 | נתונים ✅ |
| 1825 | R1 boundary | R1: 1968-09-03…1982-01-12 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R1 | נתונים ✅ |
| 1826 | R1 chi2_A | R1: chi2_A = 21.63 |  | R1 | הסתברותי ⛔ |
| 1827 | R1 chi2_c | R1: chi2_c = 50.03 |  | R1 | הסתברותי ⛔ |
| 1828 | R1 ljungbox20_rank | R1: ljungbox20_rank = [23.23, 0.2774906955136226] |  | R1 | הסתברותי ⛔ |
| 1829 | R1 ljungbox20_c | R1: ljungbox20_c = [17.33, 0.6314339853171098] |  | R1 | הסתברותי ⛔ |
| 1830 | R1 overlap_z | R1: overlap_z = 1.8130181240583851 |  | R1 | הסתברותי ⛔ |
| 1831 | R1 c_in_A_expected | R1: c_in_A_expected = 0 (צפי לפי בחירה אחידה) |  | R1 | הסתברותי ⛔ |
| 1832 | R1 expected_mean_rank | R1: expected_mean_rank = 1631311.0 (צפי לפי בחירה אחידה) |  | R1 | הסתברותי ⛔ |
| 1833 | R1 overlap_expected | R1: overlap_expected = 0.9230769230769231 (צפי לפי בחירה אחידה) |  | R1 | הסתברותי ⛔ |
| 1834 | R1 acf1_rank | R1: acf1_rank = 0.08890678086776253 |  | R1 | קידוד z 🟥 |
| 1835 | R1 acf1_z | R1: acf1_z = 0.08890675675856141 |  | R1 | קידוד z 🟥 |
| 1836 | R1 acf1_drank | R1: acf1_drank = -0.4475747493906205 |  | R1 | קידוד z 🟥 |
| 1837 | R1 acf1_c | R1: acf1_c = -0.04046558752916775 |  | R1 | תיאור ✅ |
| 1838 | R1 acf1_cols | R1: acf1_cols = [0.01609499124108423, 0.048215683790102826, 0.057905865711136935, 0.033516911918021634, 0.06334862346534272, 0.10034831353076461] |  | R1 | תיאור ✅ |
| 1839 | R1 mean_rank | R1: mean_rank = 1618225.0922190202 |  | R1 | תיאור ✅ |
| 1840 | R1 c_in_A | R1: c_in_A = 1 |  | R1 | תיאור ✅ |
| 1841 | R1 dup_states | R1: dup_states = 1 |  | R1 | תיאור ✅ |
| 1842 | R1 min_A | R1: min_A = 1 |  | R1 | תיאור ✅ |
| 1843 | R1 max_A | R1: max_A = 39 |  | R1 | תיאור ✅ |
| 1844 | R1 min_c | R1: min_c = 1 |  | R1 | תיאור ✅ |
| 1845 | R1 max_c | R1: max_c = 39 |  | R1 | תיאור ✅ |
| 1846 | R2 boundary | R2: 1982-01-19…1986-06-10 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R2 | נתונים ✅ |
| 1847 | R2 chi2_A | R2: chi2_A = 27.48 |  | R2 | הסתברותי ⛔ |
| 1848 | R2 chi2_c | R2: chi2_c = 37.48 |  | R2 | הסתברותי ⛔ |
| 1849 | R2 ljungbox20_rank | R2: ljungbox20_rank = [18.29, 0.5682402596479128] |  | R2 | הסתברותי ⛔ |
| 1850 | R2 ljungbox20_c | R2: ljungbox20_c = [27.13, 0.13151391020089548] |  | R2 | הסתברותי ⛔ |
| 1851 | R2 overlap_z | R2: overlap_z = -0.6554346623703212 |  | R2 | הסתברותי ⛔ |
| 1852 | R2 c_in_A_expected | R2: c_in_A_expected = 0 (צפי לפי בחירה אחידה) |  | R2 | הסתברותי ⛔ |
| 1853 | R2 expected_mean_rank | R2: expected_mean_rank = 1919189.5 (צפי לפי בחירה אחידה) |  | R2 | הסתברותי ⛔ |
| 1854 | R2 overlap_expected | R2: overlap_expected = 0.9 (צפי לפי בחירה אחידה) |  | R2 | הסתברותי ⛔ |
| 1855 | R2 acf1_rank | R2: acf1_rank = -0.12755470694969584 |  | R2 | קידוד z 🟥 |
| 1856 | R2 acf1_z | R2: acf1_z = -0.12755464417917795 |  | R2 | קידוד z 🟥 |
| 1857 | R2 acf1_drank | R2: acf1_drank = -0.5462989433783751 |  | R2 | קידוד z 🟥 |
| 1858 | R2 acf1_c | R2: acf1_c = 0.061315324038482714 |  | R2 | תיאור ✅ |
| 1859 | R2 acf1_cols | R2: acf1_cols = [0.016641177707156108, 0.03126586201011594, -0.0957082178768099, -0.11547993207047816, -0.05204407219064714, -0.12493359670646013] |  | R2 | תיאור ✅ |
| 1860 | R2 mean_rank | R2: mean_rank = 2011562.6347826086 |  | R2 | תיאור ✅ |
| 1861 | R2 c_in_A | R2: c_in_A = 0 |  | R2 | תיאור ✅ |
| 1862 | R2 dup_states | R2: dup_states = 0 |  | R2 | תיאור ✅ |
| 1863 | R2 min_A | R2: min_A = 1 |  | R2 | תיאור ✅ |
| 1864 | R2 max_A | R2: max_A = 40 |  | R2 | תיאור ✅ |
| 1865 | R2 min_c | R2: min_c = 1 |  | R2 | תיאור ✅ |
| 1866 | R2 max_c | R2: max_c = 40 |  | R2 | תיאור ✅ |
| 1867 | R3 boundary | R3: 1986-06-17…1990-11-06 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R3 | נתונים ✅ |
| 1868 | R3 chi2_A | R3: chi2_A = 25.54 |  | R3 | הסתברותי ⛔ |
| 1869 | R3 chi2_c | R3: chi2_c = 43.18 |  | R3 | הסתברותי ⛔ |
| 1870 | R3 ljungbox20_rank | R3: ljungbox20_rank = [8.77, 0.9853959890386736] |  | R3 | הסתברותי ⛔ |
| 1871 | R3 ljungbox20_c | R3: ljungbox20_c = [18.37, 0.5630340703727996] |  | R3 | הסתברותי ⛔ |
| 1872 | R3 overlap_z | R3: overlap_z = -1.175362110311233 |  | R3 | הסתברותי ⛔ |
| 1873 | R3 c_in_A_expected | R3: c_in_A_expected = 0 (צפי לפי בחירה אחידה) |  | R3 | הסתברותי ⛔ |
| 1874 | R3 expected_mean_rank | R3: expected_mean_rank = 2622892.5 (צפי לפי בחירה אחידה) |  | R3 | הסתברותי ⛔ |
| 1875 | R3 overlap_expected | R3: overlap_expected = 0.8571428571428571 (צפי לפי בחירה אחידה) |  | R3 | הסתברותי ⛔ |
| 1876 | R3 acf1_rank | R3: acf1_rank = 8.930280912140988e-05 |  | R3 | קידוד z 🟥 |
| 1877 | R3 acf1_z | R3: acf1_z = 8.930293852244369e-05 |  | R3 | קידוד z 🟥 |
| 1878 | R3 acf1_drank | R3: acf1_drank = -0.5212141863823667 |  | R3 | קידוד z 🟥 |
| 1879 | R3 acf1_c | R3: acf1_c = -0.024779176704089207 |  | R3 | תיאור ✅ |
| 1880 | R3 acf1_cols | R3: acf1_cols = [-0.03671194075759769, -0.02540895043109805, 0.03675668611895452, 0.034684372380941686, -0.016332893129664516, -0.07837171710705311] |  | R3 | תיאור ✅ |
| 1881 | R3 mean_rank | R3: mean_rank = 2592269.3913043477 |  | R3 | תיאור ✅ |
| 1882 | R3 c_in_A | R3: c_in_A = 0 |  | R3 | תיאור ✅ |
| 1883 | R3 dup_states | R3: dup_states = 0 |  | R3 | תיאור ✅ |
| 1884 | R3 min_A | R3: min_A = 1 |  | R3 | תיאור ✅ |
| 1885 | R3 max_A | R3: max_A = 42 |  | R3 | תיאור ✅ |
| 1886 | R3 min_c | R3: min_c = 1 |  | R3 | תיאור ✅ |
| 1887 | R3 max_c | R3: max_c = 42 |  | R3 | תיאור ✅ |
| 1888 | R4 boundary | R4: 1990-11-13…1993-09-07 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R4 | נתונים ✅ |
| 1889 | R4 chi2_A | R4: chi2_A = 34.12 |  | R4 | הסתברותי ⛔ |
| 1890 | R4 chi2_c | R4: chi2_c = 52.9 |  | R4 | הסתברותי ⛔ |
| 1891 | R4 ljungbox20_rank | R4: ljungbox20_rank = [17.95, 0.590426546814895] |  | R4 | הסתברותי ⛔ |
| 1892 | R4 ljungbox20_c | R4: ljungbox20_c = [24.5, 0.22133415560167732] |  | R4 | הסתברותי ⛔ |
| 1893 | R4 overlap_z | R4: overlap_z = -1.0346004010181034 |  | R4 | הסתברותי ⛔ |
| 1894 | R4 c_in_A_expected | R4: c_in_A_expected = 0 (צפי לפי בחירה אחידה) |  | R4 | הסתברותי ⛔ |
| 1895 | R4 expected_mean_rank | R4: expected_mean_rank = 4072529.5 (צפי לפי בחירה אחידה) |  | R4 | הסתברותי ⛔ |
| 1896 | R4 overlap_expected | R4: overlap_expected = 0.8 (צפי לפי בחירה אחידה) |  | R4 | הסתברותי ⛔ |
| 1897 | R4 acf1_rank | R4: acf1_rank = 0.04525178800608863 |  | R4 | קידוד z 🟥 |
| 1898 | R4 acf1_z | R4: acf1_z = 0.04525176209191219 |  | R4 | קידוד z 🟥 |
| 1899 | R4 acf1_drank | R4: acf1_drank = -0.4601364708844227 |  | R4 | קידוד z 🟥 |
| 1900 | R4 acf1_c | R4: acf1_c = 0.02676973284381061 |  | R4 | תיאור ✅ |
| 1901 | R4 acf1_cols | R4: acf1_cols = [0.08981036798255015, -0.03624613342112401, 0.07434373883377372, -0.01039532387424153, 0.04971499308506627, 0.04714412062303974] |  | R4 | תיאור ✅ |
| 1902 | R4 mean_rank | R4: mean_rank = 3948796.4693877553 |  | R4 | תיאור ✅ |
| 1903 | R4 c_in_A | R4: c_in_A = 0 |  | R4 | תיאור ✅ |
| 1904 | R4 dup_states | R4: dup_states = 0 |  | R4 | תיאור ✅ |
| 1905 | R4 min_A | R4: min_A = 1 |  | R4 | תיאור ✅ |
| 1906 | R4 max_A | R4: max_A = 45 |  | R4 | תיאור ✅ |
| 1907 | R4 min_c | R4: min_c = 1 |  | R4 | תיאור ✅ |
| 1908 | R4 max_c | R4: max_c = 45 |  | R4 | תיאור ✅ |
| 1909 | R5 boundary | R5: 1993-09-14…2000-07-04 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R5 | נתונים ✅ |
| 1910 | R5 chi2_A | R5: chi2_A = 43.95 |  | R5 | הסתברותי ⛔ |
| 1911 | R5 chi2_c | R5: chi2_c = 28.03 |  | R5 | הסתברותי ⛔ |
| 1912 | R5 ljungbox20_rank | R5: ljungbox20_rank = [7.57, 0.9943499163500839] |  | R5 | הסתברותי ⛔ |
| 1913 | R5 ljungbox20_c | R5: ljungbox20_c = [29.42, 0.07989300972078955] |  | R5 | הסתברותי ⛔ |
| 1914 | R5 overlap_z | R5: overlap_z = 0.9561800490798791 |  | R5 | הסתברותי ⛔ |
| 1915 | R5 c_in_A_expected | R5: c_in_A_expected = 0 (צפי לפי בחירה אחידה) |  | R5 | הסתברותי ⛔ |
| 1916 | R5 expected_mean_rank | R5: expected_mean_rank = 6991907.5 (צפי לפי בחירה אחידה) |  | R5 | הסתברותי ⛔ |
| 1917 | R5 overlap_expected | R5: overlap_expected = 0.7346938775510204 (צפי לפי בחירה אחידה) |  | R5 | הסתברותי ⛔ |
| 1918 | R5 acf1_rank | R5: acf1_rank = -0.018485744714723727 |  | R5 | קידוד z 🟥 |
| 1919 | R5 acf1_z | R5: acf1_z = -0.01848574572765935 |  | R5 | קידוד z 🟥 |
| 1920 | R5 acf1_drank | R5: acf1_drank = -0.5014042719224084 |  | R5 | קידוד z 🟥 |
| 1921 | R5 acf1_c | R5: acf1_c = -0.11316706591155833 |  | R5 | תיאור ✅ |
| 1922 | R5 acf1_cols | R5: acf1_cols = [-0.09350506988180016, -0.08225012437754614, -0.002763743457912759, 0.015709942163689625, 0.06177985183942595, 0.0013527917088361427] |  | R5 | תיאור ✅ |
| 1923 | R5 mean_rank | R5: mean_rank = 6872430.282485875 |  | R5 | תיאור ✅ |
| 1924 | R5 c_in_A | R5: c_in_A = 0 |  | R5 | תיאור ✅ |
| 1925 | R5 dup_states | R5: dup_states = 0 |  | R5 | תיאור ✅ |
| 1926 | R5 min_A | R5: min_A = 1 |  | R5 | תיאור ✅ |
| 1927 | R5 max_A | R5: max_A = 49 |  | R5 | תיאור ✅ |
| 1928 | R5 min_c | R5: min_c = 1 |  | R5 | תיאור ✅ |
| 1929 | R5 max_c | R5: max_c = 49 |  | R5 | תיאור ✅ |
| 1930 | R6 boundary | R6: 2000-07-08…2004-03-09 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R6 | נתונים ✅ |
| 1931 | R6 chi2_A | R6: chi2_A = 39.52 |  | R6 | הסתברותי ⛔ |
| 1932 | R6 chi2_c | R6: chi2_c = 36.7 |  | R6 | הסתברותי ⛔ |
| 1933 | R6 ljungbox20_rank | R6: ljungbox20_rank = [18.36, 0.563665291235246] |  | R6 | הסתברותי ⛔ |
| 1934 | R6 ljungbox20_c | R6: ljungbox20_c = [15.08, 0.7720362098136255] |  | R6 | הסתברותי ⛔ |
| 1935 | R6 overlap_z | R6: overlap_z = 0.23465299860803693 |  | R6 | הסתברותי ⛔ |
| 1936 | R6 c_in_A_expected | R6: c_in_A_expected = 0 (צפי לפי בחירה אחידה) |  | R6 | הסתברותי ⛔ |
| 1937 | R6 expected_mean_rank | R6: expected_mean_rank = 4072529.5 (צפי לפי בחירה אחידה) |  | R6 | הסתברותי ⛔ |
| 1938 | R6 overlap_expected | R6: overlap_expected = 0.8 (צפי לפי בחירה אחידה) |  | R6 | הסתברותי ⛔ |
| 1939 | R6 acf1_rank | R6: acf1_rank = -0.032950768784558014 |  | R6 | קידוד z 🟥 |
| 1940 | R6 acf1_z | R6: acf1_z = -0.03295076411336937 |  | R6 | קידוד z 🟥 |
| 1941 | R6 acf1_drank | R6: acf1_drank = -0.4899970982141012 |  | R6 | קידוד z 🟥 |
| 1942 | R6 acf1_c | R6: acf1_c = -0.0845118534821 |  | R6 | תיאור ✅ |
| 1943 | R6 acf1_cols | R6: acf1_cols = [-0.00840921230547281, 0.06699012601528774, 0.02028439585866647, 0.05051657330523873, -0.04078453011303868, -0.016485516186340306] |  | R6 | תיאור ✅ |
| 1944 | R6 mean_rank | R6: mean_rank = 4016410.3776041665 |  | R6 | תיאור ✅ |
| 1945 | R6 c_in_A | R6: c_in_A = 0 |  | R6 | תיאור ✅ |
| 1946 | R6 dup_states | R6: dup_states = 0 |  | R6 | תיאור ✅ |
| 1947 | R6 min_A | R6: min_A = 1 |  | R6 | תיאור ✅ |
| 1948 | R6 max_A | R6: max_A = 45 |  | R6 | תיאור ✅ |
| 1949 | R6 min_c | R6: min_c = 1 |  | R6 | תיאור ✅ |
| 1950 | R6 max_c | R6: max_c = 45 |  | R6 | תיאור ✅ |
| 1951 | R7 boundary | R7: 2004-03-12…2009-02-05 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R7 | נתונים ✅ |
| 1952 | R7 chi2_A | R7: chi2_A = 17.54 |  | R7 | הסתברותי ⛔ |
| 1953 | R7 chi2_c | R7: chi2_c = 5.93 |  | R7 | הסתברותי ⛔ |
| 1954 | R7 ljungbox20_rank | R7: ljungbox20_rank = [8.58, 0.9872578118228892] |  | R7 | הסתברותי ⛔ |
| 1955 | R7 ljungbox20_c | R7: ljungbox20_c = [19.94, 0.4615305332905846] |  | R7 | הסתברותי ⛔ |
| 1956 | R7 overlap_z | R7: overlap_z = 0.9047503444220735 |  | R7 | הסתברותי ⛔ |
| 1957 | R7 c_in_A_expected | R7: c_in_A_expected = 95.8 (צפי לפי בחירה אחידה) |  | R7 | הסתברותי ⛔ |
| 1958 | R7 expected_mean_rank | R7: expected_mean_rank = 672451.5 (צפי לפי בחירה אחידה) |  | R7 | הסתברותי ⛔ |
| 1959 | R7 overlap_expected | R7: overlap_expected = 1.0588235294117647 (צפי לפי בחירה אחידה) |  | R7 | הסתברותי ⛔ |
| 1960 | R7 acf1_rank | R7: acf1_rank = -0.008639746623932043 |  | R7 | קידוד z 🟥 |
| 1961 | R7 acf1_z | R7: acf1_z = -0.008639719719295356 |  | R7 | קידוד z 🟥 |
| 1962 | R7 acf1_drank | R7: acf1_drank = -0.5123060010675355 |  | R7 | קידוד z 🟥 |
| 1963 | R7 acf1_c | R7: acf1_c = -0.05739806227103892 |  | R7 | תיאור ✅ |
| 1964 | R7 acf1_cols | R7: acf1_cols = [-0.015837697343833432, 0.013466427785751554, -0.019483857998602215, 0.03842037944305695, 0.06300167575243738, -0.0036897545888927865] |  | R7 | תיאור ✅ |
| 1965 | R7 mean_rank | R7: mean_rank = 663282.4346224677 |  | R7 | תיאור ✅ |
| 1966 | R7 c_in_A | R7: c_in_A = 95 |  | R7 | תיאור ✅ |
| 1967 | R7 dup_states | R7: dup_states = 0 |  | R7 | תיאור ✅ |
| 1968 | R7 min_A | R7: min_A = 1 |  | R7 | תיאור ✅ |
| 1969 | R7 max_A | R7: max_A = 34 |  | R7 | תיאור ✅ |
| 1970 | R7 min_c | R7: min_c = 1 |  | R7 | תיאור ✅ |
| 1971 | R7 max_c | R7: max_c = 10 |  | R7 | תיאור ✅ |
| 1972 | R8 boundary | R8: 2009-02-07…2011-03-01 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R8 | נתונים ✅ |
| 1973 | R8 chi2_A | R8: chi2_A = 24.39 |  | R8 | הסתברותי ⛔ |
| 1974 | R8 chi2_c | R8: chi2_c = 4.08 |  | R8 | הסתברותי ⛔ |
| 1975 | R8 ljungbox20_rank | R8: ljungbox20_rank = [25.7, 0.17610559251353664] |  | R8 | הסתברותי ⛔ |
| 1976 | R8 ljungbox20_c | R8: ljungbox20_c = [28.92, 0.08936762901066811] |  | R8 | הסתברותי ⛔ |
| 1977 | R8 overlap_z | R8: overlap_z = 1.6758499102924969 |  | R8 | הסתברותי ⛔ |
| 1978 | R8 c_in_A_expected | R8: c_in_A_expected = 36.8 (צפי לפי בחירה אחידה) |  | R8 | הסתברותי ⛔ |
| 1979 | R8 expected_mean_rank | R8: expected_mean_rank = 1162391.5 (צפי לפי בחירה אחידה) |  | R8 | הסתברותי ⛔ |
| 1980 | R8 overlap_expected | R8: overlap_expected = 0.972972972972973 (צפי לפי בחירה אחידה) |  | R8 | הסתברותי ⛔ |
| 1981 | R8 acf1_rank | R8: acf1_rank = -0.012655554203816066 |  | R8 | קידוד z 🟥 |
| 1982 | R8 acf1_z | R8: acf1_z = -0.012655506490415587 |  | R8 | קידוד z 🟥 |
| 1983 | R8 acf1_drank | R8: acf1_drank = -0.5112934659721827 |  | R8 | קידוד z 🟥 |
| 1984 | R8 acf1_c | R8: acf1_c = 0.022072066997502537 |  | R8 | תיאור ✅ |
| 1985 | R8 acf1_cols | R8: acf1_cols = [0.12056054863742421, 0.07060367786959117, 0.05571187265825116, 0.06170768609669241, 0.08918063365674558, -0.03694845279309063] |  | R8 | תיאור ✅ |
| 1986 | R8 mean_rank | R8: mean_rank = 1116345.8634361234 |  | R8 | תיאור ✅ |
| 1987 | R8 c_in_A | R8: c_in_A = 54 |  | R8 | תיאור ✅ |
| 1988 | R8 dup_states | R8: dup_states = 0 |  | R8 | תיאור ✅ |
| 1989 | R8 min_A | R8: min_A = 1 |  | R8 | תיאור ✅ |
| 1990 | R8 max_A | R8: max_A = 37 |  | R8 | תיאור ✅ |
| 1991 | R8 min_c | R8: min_c = 1 |  | R8 | תיאור ✅ |
| 1992 | R8 max_c | R8: max_c = 8 |  | R8 | תיאור ✅ |
| 1993 | R9 boundary | R9: 2011-03-05…2026-11-07 לפי הופעה ראשונה/אחרונה של ערך קצה |  | R9 | נתונים ✅ |
| 1994 | R9 chi2_A | R9: chi2_A = 29.06 |  | R9 | הסתברותי ⛔ |
| 1995 | R9 chi2_c | R9: chi2_c = 3.21 |  | R9 | הסתברותי ⛔ |
| 1996 | R9 ljungbox20_rank | R9: ljungbox20_rank = [19.33, 0.5001767622342543] |  | R9 | הסתברותי ⛔ |
| 1997 | R9 ljungbox20_c | R9: ljungbox20_c = [19.09, 0.516274643054316] |  | R9 | הסתברותי ⛔ |
| 1998 | R9 overlap_z | R9: overlap_z = 0.9775617651430113 |  | R9 | הסתברותי ⛔ |
| 1999 | R9 c_in_A_expected | R9: c_in_A_expected = 283.6 (צפי לפי בחירה אחידה) |  | R9 | הסתברותי ⛔ |
| 2000 | R9 expected_mean_rank | R9: expected_mean_rank = 1162391.5 (צפי לפי בחירה אחידה) |  | R9 | הסתברותי ⛔ |
| 2001 | R9 overlap_expected | R9: overlap_expected = 0.972972972972973 (צפי לפי בחירה אחידה) |  | R9 | הסתברותי ⛔ |
| 2002 | R9 acf1_rank | R9: acf1_rank = 0.036019046531076876 |  | R9 | קידוד z 🟥 |
| 2003 | R9 acf1_z | R9: acf1_z = 0.03601905014554707 |  | R9 | קידוד z 🟥 |
| 2004 | R9 acf1_drank | R9: acf1_drank = -0.48409251174054796 |  | R9 | קידוד z 🟥 |
| 2005 | R9 acf1_c | R9: acf1_c = 0.055004432297487416 |  | R9 | תיאור ✅ |
| 2006 | R9 acf1_cols | R9: acf1_cols = [-0.028087486384815872, -0.00435328020059757, 0.0007044330211872909, 0.0021415039441310658, 0.0029012536046032246, 0.03820366710265918] |  | R9 | תיאור ✅ |
| 2007 | R9 mean_rank | R9: mean_rank = 1166555.6643796456 |  | R9 | תיאור ✅ |
| 2008 | R9 c_in_A | R9: c_in_A = 294 |  | R9 | תיאור ✅ |
| 2009 | R9 dup_states | R9: dup_states = 0 |  | R9 | תיאור ✅ |
| 2010 | R9 min_A | R9: min_A = 1 |  | R9 | תיאור ✅ |
| 2011 | R9 max_A | R9: max_A = 37 |  | R9 | תיאור ✅ |
| 2012 | R9 min_c | R9: min_c = 1 |  | R9 | תיאור ✅ |
| 2013 | R9 max_c | R9: max_c = 7 |  | R9 | תיאור ✅ |
| 2014 | pooled.acf1_rank | pooled acf1_rank = 0.5222227545689475 |  | 4558 | משטרים מאוחדים ⛔ |
| 2015 | pooled.acf1_c | pooled acf1_c = 0.5067941396104911 |  | 4558 | משטרים מאוחדים ⛔ |
| 2016 | pooled.acf1_y | pooled acf1_y = 0.36849479687823783 |  | 4558 | משטרים מאוחדים ⛔ |
| 2017 | pooled.acf1_Q | pooled acf1_Q = 1.1497013098587243e-05 |  | 4558 | משטרים מאוחדים ⛔ |
| 2018 | pooled.acf1_drank | pooled acf1_drank = -0.49602941270205597 |  | 4558 | משטרים מאוחדים ⛔ |
| 2019 | pooled.corr_time_c | pooled corr_time_c = -0.59911044541518 |  | 4558 | משטרים מאוחדים ⛔ |
| 2020 | pooled.corr_time_rank | pooled corr_time_rank = -0.2745029543817512 |  | 4558 | משטרים מאוחדים ⛔ |
| 2021 | 4ג | המסקנה "האופרטור: A ~ אחיד, P = 1/N_viable" |  | 4558 | הסתברותי ⛔ |

### `stage2_formal/stage2_colex_formal.py` (22)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2022 | S1 decode | S1: אילוצים בפענוח 170/170 | 170/170 | S1 | עקביות ➖ |
| 2023 | S1 equals | S1: "זהה לקלט" 170/170 (מול הקלט הממוין) | 170/170 | S1 | עקביות ➖ |
| 2024 | S2 decode | S2: אילוצים בפענוח 3/3 | 3/3 | S2 | עקביות ➖ |
| 2025 | S2 equals | S2: "זהה לקלט" 3/3 (מול הקלט הממוין) | 3/3 | S2 | עקביות ➖ |
| 2026 | S3 decode | S3: אילוצים בפענוח 521/521 | 521/521 | S3 | עקביות ➖ |
| 2027 | S3 equals | S3: "זהה לקלט" 521/521 (מול הקלט הממוין) | 521/521 | S3 | עקביות ➖ |
| 2028 | S4 decode | S4: אילוצים בפענוח 230/230 | 230/230 | S4 | עקביות ➖ |
| 2029 | S4 equals | S4: "זהה לקלט" 230/230 (מול הקלט הממוין) | 230/230 | S4 | באג ⛔ |
| 2030 | S5 decode | S5: אילוצים בפענוח 230/230 | 230/230 | S5 | עקביות ➖ |
| 2031 | S5 equals | S5: "זהה לקלט" 230/230 (מול הקלט הממוין) | 230/230 | S5 | עקביות ➖ |
| 2032 | S6 decode | S6: אילוצים בפענוח 147/147 | 147/147 | S6 | עקביות ➖ |
| 2033 | S6 equals | S6: "זהה לקלט" 147/147 (מול הקלט הממוין) | 147/147 | S6 | עקביות ➖ |
| 2034 | S7 decode | S7: אילוצים בפענוח 354/354 | 354/354 | S7 | עקביות ➖ |
| 2035 | S7 equals | S7: "זהה לקלט" 354/354 (מול הקלט הממוין) | 354/354 | S7 | עקביות ➖ |
| 2036 | S8 decode | S8: אילוצים בפענוח 384/384 | 384/384 | S8 | עקביות ➖ |
| 2037 | S8 equals | S8: "זהה לקלט" 384/384 (מול הקלט הממוין) | 384/384 | S8 | עקביות ➖ |
| 2038 | S9 decode | S9: אילוצים בפענוח 549/549 | 549/549 | S9 | עקביות ➖ |
| 2039 | S9 equals | S9: "זהה לקלט" 549/549 (מול הקלט הממוין) | 549/549 | S9 | עקביות ➖ |
| 2040 | S10 decode | S10: אילוצים בפענוח 221/221 | 221/221 | S10 | עקביות ➖ |
| 2041 | S10 equals | S10: "זהה לקלט" 221/221 (מול הקלט הממוין) | 221/221 | S10 | עקביות ➖ |
| 2042 | S11 decode | S11: אילוצים בפענוח 1749/1749 | 1749/1749 | S11 | עקביות ➖ |
| 2043 | S11 equals | S11: "זהה לקלט" 1749/1749 (מול הקלט הממוין) | 1749/1749 | S11 | עקביות ➖ |

### `full_4558/*lag*.csv` (160)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2044 | Lag_1 Q | autocorr Lag_1 Q = -0.0053 |  | 4558 | משטרים מאוחדים ⛔ |
| 2045 | Lag_1 W | autocorr Lag_1 W = 0.0276 |  | 4558 | משטרים מאוחדים ⛔ |
| 2046 | Lag_1 E | autocorr Lag_1 E = 0.0584 |  | 4558 | משטרים מאוחדים ⛔ |
| 2047 | Lag_1 R | autocorr Lag_1 R = 0.1223 |  | 4558 | משטרים מאוחדים ⛔ |
| 2048 | Lag_1 T | autocorr Lag_1 T = 0.2042 |  | 4558 | משטרים מאוחדים ⛔ |
| 2049 | Lag_1 y | autocorr Lag_1 y = 0.3649 |  | 4558 | משטרים מאוחדים ⛔ |
| 2050 | Lag_1 Abc | autocorr Lag_1 Abc = 0.5027 |  | 4558 | משטרים מאוחדים ⛔ |
| 2051 | Lag_1 z | autocorr Lag_1 z = 0.5291 |  | 4558 | משטרים מאוחדים ⛔ |
| 2052 | Lag_2 Q | autocorr Lag_2 Q = -0.0141 |  | 4558 | משטרים מאוחדים ⛔ |
| 2053 | Lag_2 W | autocorr Lag_2 W = 0.0030 |  | 4558 | משטרים מאוחדים ⛔ |
| 2054 | Lag_2 E | autocorr Lag_2 E = 0.0438 |  | 4558 | משטרים מאוחדים ⛔ |
| 2055 | Lag_2 R | autocorr Lag_2 R = 0.0885 |  | 4558 | משטרים מאוחדים ⛔ |
| 2056 | Lag_2 T | autocorr Lag_2 T = 0.1686 |  | 4558 | משטרים מאוחדים ⛔ |
| 2057 | Lag_2 y | autocorr Lag_2 y = 0.3363 |  | 4558 | משטרים מאוחדים ⛔ |
| 2058 | Lag_2 Abc | autocorr Lag_2 Abc = 0.5226 |  | 4558 | משטרים מאוחדים ⛔ |
| 2059 | Lag_2 z | autocorr Lag_2 z = 0.5035 |  | 4558 | משטרים מאוחדים ⛔ |
| 2060 | Lag_3 Q | autocorr Lag_3 Q = -0.0140 |  | 4558 | משטרים מאוחדים ⛔ |
| 2061 | Lag_3 W | autocorr Lag_3 W = 0.0016 |  | 4558 | משטרים מאוחדים ⛔ |
| 2062 | Lag_3 E | autocorr Lag_3 E = 0.0402 |  | 4558 | משטרים מאוחדים ⛔ |
| 2063 | Lag_3 R | autocorr Lag_3 R = 0.0945 |  | 4558 | משטרים מאוחדים ⛔ |
| 2064 | Lag_3 T | autocorr Lag_3 T = 0.1767 |  | 4558 | משטרים מאוחדים ⛔ |
| 2065 | Lag_3 y | autocorr Lag_3 y = 0.3443 |  | 4558 | משטרים מאוחדים ⛔ |
| 2066 | Lag_3 Abc | autocorr Lag_3 Abc = 0.5184 |  | 4558 | משטרים מאוחדים ⛔ |
| 2067 | Lag_3 z | autocorr Lag_3 z = 0.5181 |  | 4558 | משטרים מאוחדים ⛔ |
| 2068 | Lag_4 Q | autocorr Lag_4 Q = -0.0053 |  | 4558 | משטרים מאוחדים ⛔ |
| 2069 | Lag_4 W | autocorr Lag_4 W = 0.0141 |  | 4558 | משטרים מאוחדים ⛔ |
| 2070 | Lag_4 E | autocorr Lag_4 E = 0.0523 |  | 4558 | משטרים מאוחדים ⛔ |
| 2071 | Lag_4 R | autocorr Lag_4 R = 0.1200 |  | 4558 | משטרים מאוחדים ⛔ |
| 2072 | Lag_4 T | autocorr Lag_4 T = 0.1868 |  | 4558 | משטרים מאוחדים ⛔ |
| 2073 | Lag_4 y | autocorr Lag_4 y = 0.3461 |  | 4558 | משטרים מאוחדים ⛔ |
| 2074 | Lag_4 Abc | autocorr Lag_4 Abc = 0.5156 |  | 4558 | משטרים מאוחדים ⛔ |
| 2075 | Lag_4 z | autocorr Lag_4 z = 0.5136 |  | 4558 | משטרים מאוחדים ⛔ |
| 2076 | Lag_5 Q | autocorr Lag_5 Q = 0.0398 |  | 4558 | משטרים מאוחדים ⛔ |
| 2077 | Lag_5 W | autocorr Lag_5 W = 0.0352 |  | 4558 | משטרים מאוחדים ⛔ |
| 2078 | Lag_5 E | autocorr Lag_5 E = 0.0659 |  | 4558 | משטרים מאוחדים ⛔ |
| 2079 | Lag_5 R | autocorr Lag_5 R = 0.1061 |  | 4558 | משטרים מאוחדים ⛔ |
| 2080 | Lag_5 T | autocorr Lag_5 T = 0.1854 |  | 4558 | משטרים מאוחדים ⛔ |
| 2081 | Lag_5 y | autocorr Lag_5 y = 0.3582 |  | 4558 | משטרים מאוחדים ⛔ |
| 2082 | Lag_5 Abc | autocorr Lag_5 Abc = 0.5250 |  | 4558 | משטרים מאוחדים ⛔ |
| 2083 | Lag_5 z | autocorr Lag_5 z = 0.5375 |  | 4558 | משטרים מאוחדים ⛔ |
| 2084 | Lag_6 Q | autocorr Lag_6 Q = 0.0210 |  | 4558 | משטרים מאוחדים ⛔ |
| 2085 | Lag_6 W | autocorr Lag_6 W = 0.0283 |  | 4558 | משטרים מאוחדים ⛔ |
| 2086 | Lag_6 E | autocorr Lag_6 E = 0.0450 |  | 4558 | משטרים מאוחדים ⛔ |
| 2087 | Lag_6 R | autocorr Lag_6 R = 0.0964 |  | 4558 | משטרים מאוחדים ⛔ |
| 2088 | Lag_6 T | autocorr Lag_6 T = 0.1902 |  | 4558 | משטרים מאוחדים ⛔ |
| 2089 | Lag_6 y | autocorr Lag_6 y = 0.3434 |  | 4558 | משטרים מאוחדים ⛔ |
| 2090 | Lag_6 Abc | autocorr Lag_6 Abc = 0.5198 |  | 4558 | משטרים מאוחדים ⛔ |
| 2091 | Lag_6 z | autocorr Lag_6 z = 0.5086 |  | 4558 | משטרים מאוחדים ⛔ |
| 2092 | Lag_7 Q | autocorr Lag_7 Q = 0.0123 |  | 4558 | משטרים מאוחדים ⛔ |
| 2093 | Lag_7 W | autocorr Lag_7 W = 0.0462 |  | 4558 | משטרים מאוחדים ⛔ |
| 2094 | Lag_7 E | autocorr Lag_7 E = 0.0742 |  | 4558 | משטרים מאוחדים ⛔ |
| 2095 | Lag_7 R | autocorr Lag_7 R = 0.1039 |  | 4558 | משטרים מאוחדים ⛔ |
| 2096 | Lag_7 T | autocorr Lag_7 T = 0.1948 |  | 4558 | משטרים מאוחדים ⛔ |
| 2097 | Lag_7 y | autocorr Lag_7 y = 0.3479 |  | 4558 | משטרים מאוחדים ⛔ |
| 2098 | Lag_7 Abc | autocorr Lag_7 Abc = 0.5187 |  | 4558 | משטרים מאוחדים ⛔ |
| 2099 | Lag_7 z | autocorr Lag_7 z = 0.5428 |  | 4558 | משטרים מאוחדים ⛔ |
| 2100 | Lag_8 Q | autocorr Lag_8 Q = 0.0400 |  | 4558 | משטרים מאוחדים ⛔ |
| 2101 | Lag_8 W | autocorr Lag_8 W = 0.0408 |  | 4558 | משטרים מאוחדים ⛔ |
| 2102 | Lag_8 E | autocorr Lag_8 E = 0.0654 |  | 4558 | משטרים מאוחדים ⛔ |
| 2103 | Lag_8 R | autocorr Lag_8 R = 0.1051 |  | 4558 | משטרים מאוחדים ⛔ |
| 2104 | Lag_8 T | autocorr Lag_8 T = 0.1884 |  | 4558 | משטרים מאוחדים ⛔ |
| 2105 | Lag_8 y | autocorr Lag_8 y = 0.3597 |  | 4558 | משטרים מאוחדים ⛔ |
| 2106 | Lag_8 Abc | autocorr Lag_8 Abc = 0.5308 |  | 4558 | משטרים מאוחדים ⛔ |
| 2107 | Lag_8 z | autocorr Lag_8 z = 0.5277 |  | 4558 | משטרים מאוחדים ⛔ |
| 2108 | Lag_9 Q | autocorr Lag_9 Q = 0.0056 |  | 4558 | משטרים מאוחדים ⛔ |
| 2109 | Lag_9 W | autocorr Lag_9 W = 0.0314 |  | 4558 | משטרים מאוחדים ⛔ |
| 2110 | Lag_9 E | autocorr Lag_9 E = 0.0603 |  | 4558 | משטרים מאוחדים ⛔ |
| 2111 | Lag_9 R | autocorr Lag_9 R = 0.0875 |  | 4558 | משטרים מאוחדים ⛔ |
| 2112 | Lag_9 T | autocorr Lag_9 T = 0.1788 |  | 4558 | משטרים מאוחדים ⛔ |
| 2113 | Lag_9 y | autocorr Lag_9 y = 0.3372 |  | 4558 | משטרים מאוחדים ⛔ |
| 2114 | Lag_9 Abc | autocorr Lag_9 Abc = 0.5381 |  | 4558 | משטרים מאוחדים ⛔ |
| 2115 | Lag_9 z | autocorr Lag_9 z = 0.4848 |  | 4558 | משטרים מאוחדים ⛔ |
| 2116 | Lag_10 Q | autocorr Lag_10 Q = 0.0263 |  | 4558 | משטרים מאוחדים ⛔ |
| 2117 | Lag_10 W | autocorr Lag_10 W = 0.0254 |  | 4558 | משטרים מאוחדים ⛔ |
| 2118 | Lag_10 E | autocorr Lag_10 E = 0.0488 |  | 4558 | משטרים מאוחדים ⛔ |
| 2119 | Lag_10 R | autocorr Lag_10 R = 0.0824 |  | 4558 | משטרים מאוחדים ⛔ |
| 2120 | Lag_10 T | autocorr Lag_10 T = 0.1573 |  | 4558 | משטרים מאוחדים ⛔ |
| 2121 | Lag_10 y | autocorr Lag_10 y = 0.3384 |  | 4558 | משטרים מאוחדים ⛔ |
| 2122 | Lag_10 Abc | autocorr Lag_10 Abc = 0.5304 |  | 4558 | משטרים מאוחדים ⛔ |
| 2123 | Lag_10 z | autocorr Lag_10 z = 0.5155 |  | 4558 | משטרים מאוחדים ⛔ |
| 2124 | Lag_11 Q | autocorr Lag_11 Q = -0.0071 |  | 4558 | משטרים מאוחדים ⛔ |
| 2125 | Lag_11 W | autocorr Lag_11 W = 0.0399 |  | 4558 | משטרים מאוחדים ⛔ |
| 2126 | Lag_11 E | autocorr Lag_11 E = 0.0533 |  | 4558 | משטרים מאוחדים ⛔ |
| 2127 | Lag_11 R | autocorr Lag_11 R = 0.0983 |  | 4558 | משטרים מאוחדים ⛔ |
| 2128 | Lag_11 T | autocorr Lag_11 T = 0.1644 |  | 4558 | משטרים מאוחדים ⛔ |
| 2129 | Lag_11 y | autocorr Lag_11 y = 0.3399 |  | 4558 | משטרים מאוחדים ⛔ |
| 2130 | Lag_11 Abc | autocorr Lag_11 Abc = 0.5183 |  | 4558 | משטרים מאוחדים ⛔ |
| 2131 | Lag_11 z | autocorr Lag_11 z = 0.5304 |  | 4558 | משטרים מאוחדים ⛔ |
| 2132 | Lag_12 Q | autocorr Lag_12 Q = -0.0000 |  | 4558 | משטרים מאוחדים ⛔ |
| 2133 | Lag_12 W | autocorr Lag_12 W = 0.0266 |  | 4558 | משטרים מאוחדים ⛔ |
| 2134 | Lag_12 E | autocorr Lag_12 E = 0.0552 |  | 4558 | משטרים מאוחדים ⛔ |
| 2135 | Lag_12 R | autocorr Lag_12 R = 0.1071 |  | 4558 | משטרים מאוחדים ⛔ |
| 2136 | Lag_12 T | autocorr Lag_12 T = 0.1692 |  | 4558 | משטרים מאוחדים ⛔ |
| 2137 | Lag_12 y | autocorr Lag_12 y = 0.3482 |  | 4558 | משטרים מאוחדים ⛔ |
| 2138 | Lag_12 Abc | autocorr Lag_12 Abc = 0.5157 |  | 4558 | משטרים מאוחדים ⛔ |
| 2139 | Lag_12 z | autocorr Lag_12 z = 0.5372 |  | 4558 | משטרים מאוחדים ⛔ |
| 2140 | Lag_13 Q | autocorr Lag_13 Q = -0.0157 |  | 4558 | משטרים מאוחדים ⛔ |
| 2141 | Lag_13 W | autocorr Lag_13 W = 0.0026 |  | 4558 | משטרים מאוחדים ⛔ |
| 2142 | Lag_13 E | autocorr Lag_13 E = 0.0287 |  | 4558 | משטרים מאוחדים ⛔ |
| 2143 | Lag_13 R | autocorr Lag_13 R = 0.0751 |  | 4558 | משטרים מאוחדים ⛔ |
| 2144 | Lag_13 T | autocorr Lag_13 T = 0.1779 |  | 4558 | משטרים מאוחדים ⛔ |
| 2145 | Lag_13 y | autocorr Lag_13 y = 0.3656 |  | 4558 | משטרים מאוחדים ⛔ |
| 2146 | Lag_13 Abc | autocorr Lag_13 Abc = 0.5259 |  | 4558 | משטרים מאוחדים ⛔ |
| 2147 | Lag_13 z | autocorr Lag_13 z = 0.5349 |  | 4558 | משטרים מאוחדים ⛔ |
| 2148 | Lag_14 Q | autocorr Lag_14 Q = 0.0054 |  | 4558 | משטרים מאוחדים ⛔ |
| 2149 | Lag_14 W | autocorr Lag_14 W = 0.0098 |  | 4558 | משטרים מאוחדים ⛔ |
| 2150 | Lag_14 E | autocorr Lag_14 E = 0.0283 |  | 4558 | משטרים מאוחדים ⛔ |
| 2151 | Lag_14 R | autocorr Lag_14 R = 0.0598 |  | 4558 | משטרים מאוחדים ⛔ |
| 2152 | Lag_14 T | autocorr Lag_14 T = 0.1570 |  | 4558 | משטרים מאוחדים ⛔ |
| 2153 | Lag_14 y | autocorr Lag_14 y = 0.3211 |  | 4558 | משטרים מאוחדים ⛔ |
| 2154 | Lag_14 Abc | autocorr Lag_14 Abc = 0.5332 |  | 4558 | משטרים מאוחדים ⛔ |
| 2155 | Lag_14 z | autocorr Lag_14 z = 0.4910 |  | 4558 | משטרים מאוחדים ⛔ |
| 2156 | Lag_15 Q | autocorr Lag_15 Q = -0.0121 |  | 4558 | משטרים מאוחדים ⛔ |
| 2157 | Lag_15 W | autocorr Lag_15 W = 0.0331 |  | 4558 | משטרים מאוחדים ⛔ |
| 2158 | Lag_15 E | autocorr Lag_15 E = 0.0489 |  | 4558 | משטרים מאוחדים ⛔ |
| 2159 | Lag_15 R | autocorr Lag_15 R = 0.1073 |  | 4558 | משטרים מאוחדים ⛔ |
| 2160 | Lag_15 T | autocorr Lag_15 T = 0.1684 |  | 4558 | משטרים מאוחדים ⛔ |
| 2161 | Lag_15 y | autocorr Lag_15 y = 0.3396 |  | 4558 | משטרים מאוחדים ⛔ |
| 2162 | Lag_15 Abc | autocorr Lag_15 Abc = 0.5142 |  | 4558 | משטרים מאוחדים ⛔ |
| 2163 | Lag_15 z | autocorr Lag_15 z = 0.5027 |  | 4558 | משטרים מאוחדים ⛔ |
| 2164 | Lag_16 Q | autocorr Lag_16 Q = 0.0297 |  | 4558 | משטרים מאוחדים ⛔ |
| 2165 | Lag_16 W | autocorr Lag_16 W = 0.0273 |  | 4558 | משטרים מאוחדים ⛔ |
| 2166 | Lag_16 E | autocorr Lag_16 E = 0.0236 |  | 4558 | משטרים מאוחדים ⛔ |
| 2167 | Lag_16 R | autocorr Lag_16 R = 0.0817 |  | 4558 | משטרים מאוחדים ⛔ |
| 2168 | Lag_16 T | autocorr Lag_16 T = 0.1740 |  | 4558 | משטרים מאוחדים ⛔ |
| 2169 | Lag_16 y | autocorr Lag_16 y = 0.3293 |  | 4558 | משטרים מאוחדים ⛔ |
| 2170 | Lag_16 Abc | autocorr Lag_16 Abc = 0.5171 |  | 4558 | משטרים מאוחדים ⛔ |
| 2171 | Lag_16 z | autocorr Lag_16 z = 0.5221 |  | 4558 | משטרים מאוחדים ⛔ |
| 2172 | Lag_17 Q | autocorr Lag_17 Q = 0.0040 |  | 4558 | משטרים מאוחדים ⛔ |
| 2173 | Lag_17 W | autocorr Lag_17 W = 0.0448 |  | 4558 | משטרים מאוחדים ⛔ |
| 2174 | Lag_17 E | autocorr Lag_17 E = 0.0534 |  | 4558 | משטרים מאוחדים ⛔ |
| 2175 | Lag_17 R | autocorr Lag_17 R = 0.0914 |  | 4558 | משטרים מאוחדים ⛔ |
| 2176 | Lag_17 T | autocorr Lag_17 T = 0.1758 |  | 4558 | משטרים מאוחדים ⛔ |
| 2177 | Lag_17 y | autocorr Lag_17 y = 0.3388 |  | 4558 | משטרים מאוחדים ⛔ |
| 2178 | Lag_17 Abc | autocorr Lag_17 Abc = 0.5290 |  | 4558 | משטרים מאוחדים ⛔ |
| 2179 | Lag_17 z | autocorr Lag_17 z = 0.5157 |  | 4558 | משטרים מאוחדים ⛔ |
| 2180 | Lag_18 Q | autocorr Lag_18 Q = 0.0113 |  | 4558 | משטרים מאוחדים ⛔ |
| 2181 | Lag_18 W | autocorr Lag_18 W = 0.0212 |  | 4558 | משטרים מאוחדים ⛔ |
| 2182 | Lag_18 E | autocorr Lag_18 E = 0.0477 |  | 4558 | משטרים מאוחדים ⛔ |
| 2183 | Lag_18 R | autocorr Lag_18 R = 0.1006 |  | 4558 | משטרים מאוחדים ⛔ |
| 2184 | Lag_18 T | autocorr Lag_18 T = 0.1763 |  | 4558 | משטרים מאוחדים ⛔ |
| 2185 | Lag_18 y | autocorr Lag_18 y = 0.3285 |  | 4558 | משטרים מאוחדים ⛔ |
| 2186 | Lag_18 Abc | autocorr Lag_18 Abc = 0.5300 |  | 4558 | משטרים מאוחדים ⛔ |
| 2187 | Lag_18 z | autocorr Lag_18 z = 0.5077 |  | 4558 | משטרים מאוחדים ⛔ |
| 2188 | Lag_19 Q | autocorr Lag_19 Q = -0.0156 |  | 4558 | משטרים מאוחדים ⛔ |
| 2189 | Lag_19 W | autocorr Lag_19 W = -0.0035 |  | 4558 | משטרים מאוחדים ⛔ |
| 2190 | Lag_19 E | autocorr Lag_19 E = 0.0275 |  | 4558 | משטרים מאוחדים ⛔ |
| 2191 | Lag_19 R | autocorr Lag_19 R = 0.0931 |  | 4558 | משטרים מאוחדים ⛔ |
| 2192 | Lag_19 T | autocorr Lag_19 T = 0.1698 |  | 4558 | משטרים מאוחדים ⛔ |
| 2193 | Lag_19 y | autocorr Lag_19 y = 0.3271 |  | 4558 | משטרים מאוחדים ⛔ |
| 2194 | Lag_19 Abc | autocorr Lag_19 Abc = 0.5111 |  | 4558 | משטרים מאוחדים ⛔ |
| 2195 | Lag_19 z | autocorr Lag_19 z = 0.4977 |  | 4558 | משטרים מאוחדים ⛔ |
| 2196 | Lag_20 Q | autocorr Lag_20 Q = 0.0105 |  | 4558 | משטרים מאוחדים ⛔ |
| 2197 | Lag_20 W | autocorr Lag_20 W = 0.0006 |  | 4558 | משטרים מאוחדים ⛔ |
| 2198 | Lag_20 E | autocorr Lag_20 E = 0.0459 |  | 4558 | משטרים מאוחדים ⛔ |
| 2199 | Lag_20 R | autocorr Lag_20 R = 0.0804 |  | 4558 | משטרים מאוחדים ⛔ |
| 2200 | Lag_20 T | autocorr Lag_20 T = 0.1401 |  | 4558 | משטרים מאוחדים ⛔ |
| 2201 | Lag_20 y | autocorr Lag_20 y = 0.3270 |  | 4558 | משטרים מאוחדים ⛔ |
| 2202 | Lag_20 Abc | autocorr Lag_20 Abc = 0.5308 |  | 4558 | משטרים מאוחדים ⛔ |
| 2203 | Lag_20 z | autocorr Lag_20 z = 0.4889 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/*pearson*.csv` (21)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2204 | Q-W | Pearson Q,W = 0.6606 |  | 4558 | משטרים מאוחדים ⛔ |
| 2205 | Q-E | Pearson Q,E = 0.5017 |  | 4558 | משטרים מאוחדים ⛔ |
| 2206 | Q-R | Pearson Q,R = 0.3702 |  | 4558 | משטרים מאוחדים ⛔ |
| 2207 | Q-T | Pearson Q,T = 0.2708 |  | 4558 | משטרים מאוחדים ⛔ |
| 2208 | Q-y | Pearson Q,y = 0.2077 |  | 4558 | משטרים מאוחדים ⛔ |
| 2209 | Q-Abc | Pearson Q,Abc = 0.0416 |  | 4558 | משטרים מאוחדים ⛔ |
| 2210 | W-E | Pearson W,E = 0.7424 |  | 4558 | משטרים מאוחדים ⛔ |
| 2211 | W-R | Pearson W,R = 0.5603 |  | 4558 | משטרים מאוחדים ⛔ |
| 2212 | W-T | Pearson W,T = 0.4148 |  | 4558 | משטרים מאוחדים ⛔ |
| 2213 | W-y | Pearson W,y = 0.3112 |  | 4558 | משטרים מאוחדים ⛔ |
| 2214 | W-Abc | Pearson W,Abc = 0.0834 |  | 4558 | משטרים מאוחדים ⛔ |
| 2215 | E-R | Pearson E,R = 0.7601 |  | 4558 | משטרים מאוחדים ⛔ |
| 2216 | E-T | Pearson E,T = 0.5711 |  | 4558 | משטרים מאוחדים ⛔ |
| 2217 | E-y | Pearson E,y = 0.4167 |  | 4558 | משטרים מאוחדים ⛔ |
| 2218 | E-Abc | Pearson E,Abc = 0.1045 |  | 4558 | משטרים מאוחדים ⛔ |
| 2219 | R-T | Pearson R,T = 0.7460 |  | 4558 | משטרים מאוחדים ⛔ |
| 2220 | R-y | Pearson R,y = 0.5431 |  | 4558 | משטרים מאוחדים ⛔ |
| 2221 | R-Abc | Pearson R,Abc = 0.1751 |  | 4558 | משטרים מאוחדים ⛔ |
| 2222 | T-y | Pearson T,y = 0.7385 |  | 4558 | משטרים מאוחדים ⛔ |
| 2223 | T-Abc | Pearson T,Abc = 0.2416 |  | 4558 | משטרים מאוחדים ⛔ |
| 2224 | y-Abc | Pearson y,Abc = 0.3654 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/*spearman*.csv` (21)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2225 | Q-W | Spearman Q,W = 0.6196 |  | 4558 | משטרים מאוחדים ⛔ |
| 2226 | Q-E | Spearman Q,E = 0.4508 |  | 4558 | משטרים מאוחדים ⛔ |
| 2227 | Q-R | Spearman Q,R = 0.3235 |  | 4558 | משטרים מאוחדים ⛔ |
| 2228 | Q-T | Spearman Q,T = 0.2269 |  | 4558 | משטרים מאוחדים ⛔ |
| 2229 | Q-y | Spearman Q,y = 0.1701 |  | 4558 | משטרים מאוחדים ⛔ |
| 2230 | Q-Abc | Spearman Q,Abc = 0.0259 |  | 4558 | משטרים מאוחדים ⛔ |
| 2231 | W-E | Spearman W,E = 0.7231 |  | 4558 | משטרים מאוחדים ⛔ |
| 2232 | W-R | Spearman W,R = 0.5362 |  | 4558 | משטרים מאוחדים ⛔ |
| 2233 | W-T | Spearman W,T = 0.3829 |  | 4558 | משטרים מאוחדים ⛔ |
| 2234 | W-y | Spearman W,y = 0.2748 |  | 4558 | משטרים מאוחדים ⛔ |
| 2235 | W-Abc | Spearman W,Abc = 0.0543 |  | 4558 | משטרים מאוחדים ⛔ |
| 2236 | E-R | Spearman E,R = 0.7525 |  | 4558 | משטרים מאוחדים ⛔ |
| 2237 | E-T | Spearman E,T = 0.5489 |  | 4558 | משטרים מאוחדים ⛔ |
| 2238 | E-y | Spearman E,y = 0.3801 |  | 4558 | משטרים מאוחדים ⛔ |
| 2239 | E-Abc | Spearman E,Abc = 0.0843 |  | 4558 | משטרים מאוחדים ⛔ |
| 2240 | R-T | Spearman R,T = 0.7289 |  | 4558 | משטרים מאוחדים ⛔ |
| 2241 | R-y | Spearman R,y = 0.5014 |  | 4558 | משטרים מאוחדים ⛔ |
| 2242 | R-Abc | Spearman R,Abc = 0.1527 |  | 4558 | משטרים מאוחדים ⛔ |
| 2243 | T-y | Spearman T,y = 0.7082 |  | 4558 | משטרים מאוחדים ⛔ |
| 2244 | T-Abc | Spearman T,Abc = 0.2264 |  | 4558 | משטרים מאוחדים ⛔ |
| 2245 | y-Abc | Spearman y,Abc = 0.3518 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/time_trend*.csv` (8)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2246 | Q | מגמת זמן Q = -0.0391 |  | 4558 | משטרים מאוחדים ⛔ |
| 2247 | W | מגמת זמן W = -0.0724 |  | 4558 | משטרים מאוחדים ⛔ |
| 2248 | E | מגמת זמן E = -0.1021 |  | 4558 | משטרים מאוחדים ⛔ |
| 2249 | R | מגמת זמן R = -0.1434 |  | 4558 | משטרים מאוחדים ⛔ |
| 2250 | T | מגמת זמן T = -0.1903 |  | 4558 | משטרים מאוחדים ⛔ |
| 2251 | y | מגמת זמן y = -0.2680 |  | 4558 | משטרים מאוחדים ⛔ |
| 2252 | Abc | מגמת זמן Abc = -0.5990 |  | 4558 | משטרים מאוחדים ⛔ |
| 2253 | z_index | מגמת זמן z_index = -0.2745 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/*transition_rules_by_column.csv` (7)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2254 | Q | "חוק מעבר" Q: a = -0.0053, R² = 0.0000 |  | 4558 | משטרים מאוחדים ⛔ |
| 2255 | W | "חוק מעבר" W: a = 0.0276, R² = 0.0008 |  | 4558 | משטרים מאוחדים ⛔ |
| 2256 | E | "חוק מעבר" E: a = 0.0584, R² = 0.0034 |  | 4558 | משטרים מאוחדים ⛔ |
| 2257 | R | "חוק מעבר" R: a = 0.1223, R² = 0.0150 |  | 4558 | משטרים מאוחדים ⛔ |
| 2258 | T | "חוק מעבר" T: a = 0.2040, R² = 0.0417 |  | 4558 | משטרים מאוחדים ⛔ |
| 2259 | y | "חוק מעבר" y: a = 0.3649, R² = 0.1331 |  | 4558 | משטרים מאוחדים ⛔ |
| 2260 | Abc | "חוק מעבר" Abc: a = 0.5027, R² = 0.2527 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/final_overall_transition_rules.csv` (2)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2261 | State Index Linear Rule G_line | State Index Linear Rule G_linear(z): z_{t+1} = 0.5291 * z_t + 6792207.38 |  | 4558 | משטרים מאוחדים ⛔ |
| 2262 | Delta Momentum Rule G_momentum | Delta Momentum Rule G_momentum(dz): dz_t = -0.4728 * dz_{t-1} + -1180.64 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/overall_transition_rules_summary.csv` (4)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2263 | Slack Invariant | Slack Invariant: Sum of slack values g_i = 31 — Active & Verified | Active & Verified | 4558 | טאוטולוגיה 🟥 |
| 2264 | Modular Synchronization | Modular Synchronization: Delta Rank mod 7 == Delta Abc mod 7 — Active & Verified | Active & Verified | 4558 | שקרי ⛔ |
| 2265 | Mean Reversion Autocorrelation | Mean Reversion Autocorrelation: Rank(t+1) approx 0.522 * Rank(t) — Active & Verified | Active & Verified | 4558 | משטרים מאוחדים ⛔ |
| 2266 | Primary Resonance Frequency | Primary Resonance Frequency: Dominant spectral peak at f = 1/7 cycles/step — Active & Verified | Active & Verified | 4558 | שקרי ⛔ |

### `full_4558/*descriptive*.csv` (7)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2267 | Q | סטטיסטיקה תיאורית Q: mean 5.680 |  | 4558 | משטרים מאוחדים ⛔ |
| 2268 | W | סטטיסטיקה תיאורית W: mean 11.372 |  | 4558 | משטרים מאוחדים ⛔ |
| 2269 | E | סטטיסטיקה תיאורית E: mean 17.041 |  | 4558 | משטרים מאוחדים ⛔ |
| 2270 | R | סטטיסטיקה תיאורית R: mean 22.814 |  | 4558 | משטרים מאוחדים ⛔ |
| 2271 | T | סטטיסטיקה תיאורית T: mean 28.614 |  | 4558 | משטרים מאוחדים ⛔ |
| 2272 | y | סטטיסטיקה תיאורית y: mean 34.419 |  | 4558 | משטרים מאוחדים ⛔ |
| 2273 | Abc | סטטיסטיקה תיאורית Abc: mean 12.283 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/transition_regression_parameters.csv` (3)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2274 | z_index | z_index, 0.5291385459166497, 6792207.382943689, 0.5291363237930137, 0.27998524915718503 |  | 4558 | משטרים מאוחדים ⛔ |
| 2275 | Abc | Abc, 0.5026573691332746, 6.109662607814774, 0.5026508955787756, 0.2526579228261452 |  | 4558 | משטרים מאוחדים ⛔ |
| 2276 | y | y, 0.3649070076441673, 21.860107815662523, 0.3648951960715614, 0.13314850411610324 |  | 4558 | משטרים מאוחדים ⛔ |

### `full_4558/pasted_*.md` (11)

| # | מזהה | הבדיקה | תוצאה | היקף | פסיקה |
|---|---|---|---|---|---|
| 2277 | 63 | קובץ 63: 4 תאריכי דגימה (3 לא קיימים בנתונים), rank 2,140 מול 1,434,151 אמיתי |  | 4558 | שקרי ⛔ |
| 2278 | 63 | קובץ 63: טווח z 1,270–45,600 (בלתי אפשרי) |  | 4558 | שקרי ⛔ |
| 2279 | 63 | קובץ 63: "2,045 שורות עם K = 49" (בפועל שישה משטרים) |  | 4558 | שקרי ⛔ |
| 2280 | 63 | קובץ 63: Lyapunov −0.636, ‏FSM (בלי שיטה) |  | 4558 | שקרי ⛔ |
| 2281 | 60 | קובץ 60: טבלת ΔAbc mod 7 שסכומה 4,558 (יש רק 4,557 הפרשים) |  | 4558 | שקרי ⛔ |
| 2282 | C3 | Lyapunov = ln(שיפוע רגרסיה) |  | 4558 | משטרים מאוחדים ⛔ |
| 2283 | C3 | V(z) מרגרסיה |  | 4558 | משטרים מאוחדים ⛔ |
| 2284 | C3 | Pulse(t) עם פרמטרים בלי מקור |  | 4558 | משטרים מאוחדים ⛔ |
| 2285 | C3 | Shapiro–Wilk |  | 4558 | משטרים מאוחדים ⛔ |
| 2286 | C3 | "לא מרקובי" מ־R² של 28% מול 33.2% |  | 4558 | משטרים מאוחדים ⛔ |
| 2287 | FFT | complete_fft_spectrum_4558.csv: ספקטרום z המאוחד (לא משתחזר) |  | 4558 | משטרים מאוחדים ⛔ |

