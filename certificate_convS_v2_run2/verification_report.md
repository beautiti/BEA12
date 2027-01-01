# דוח אימות: התעודה ל־conv(S) (גרסה 2)

- **התעודה:** `certificate.json`. ‏sha256: `47bceddd6fffb4343ab0ea9a518f82b97e2af36dfd735cd47ca4290be49e961f`
- **נוצר (UTC):** 2026-12-21T20:07:41Z
- **הכלל:** טענה מקבלת PASS רק אם **כל** הבדיקות שמקושרות אליה עברו, כל אחת בדוח של עצמה. שום PASS לא נגזר בעקיפין.
- **קישור טענה ↔ בדיקה:** `claim_map.py` (מוטמע גם בתעודה, בשדה `claim_to_check_map`). הסקריפט נכשל אם יש טענה בלי בדיקה, בדיקה מקושרת שחסרה, או מזהה בדיקה שאף טענה לא מקשרת. מזהים יתומים: **0**. בעיות: **0**.

## סיכום: 27/27 טענות PASS (כולל 0 ו־0ב), 9/9 קביעות נוספות PASS

| # | הטענה | תוצאה | מקורות ההוכחה | ערכי ביקורת |
|---|---|---|---|---|
| 0 | הגדרת S מוטמעת (Phi, ‏Corollary 2.1 עם k ∈ {1..6}, ‏Σ = 36); ‏|S| בנוסחה סגורה ובסכימה מפורשת לכל k = 1..6; ההטלה ל־(m0..m6) אונימודולרית; 128 השורות זקוקות למשוואה | **PASS** | מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I1, I2, I2b<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q01<br>lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): L2, L3<br>cddlib‑GMP (scdd_gmp, cdd.gmp): C5 | /S/ = 10898616; C(37,7)-C(30,7) = 8259672; 7*C(36,5) = 2638944; N_k (k=1..6) = [1731009, 733467, 157962, 15862, 637, 7]; m7=0 points = 1839292; k=7 variant (wrong) = 9059324; det of projection = 1 |
| 0b | שלמות הקלט: נתונים שלמים, אין כפילויות ב־V, ‏H, ‏E, ‏T; האינצידנציה ו־m* עקביים; כל שורה נבנית מחדש מתווית המשפחה שלה; ריצות המנועים מלאות (בלי חיתוך); כל ביט באינצידנציה של Normaliz חושב מחדש | **PASS** | מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q01, Q02, Q07, Q22<br>lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): L6<br>cddlib‑GMP (scdd_gmp, cdd.gmp): C7<br>Normaliz -B (GMP) + PyNormaliz: N3 | vertices = 79; rows = 128; edges = 465; simplices = 2915; families = {'F0': 1, 'FI': 63, 'FJ': 32, 'FK': 31, 'FSUM': 1} |
| 1 | 79 קודקודים | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): V1, L5<br>cddlib‑GMP (scdd_gmp, cdd.gmp): V1, C1<br>Normaliz -B (GMP) + PyNormaliz: N2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q05, Q12 | n_vertices = 79 |
| 2 | 465 צלעות | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): E1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): E1, E2<br>Normaliz -B (GMP) + PyNormaliz: E1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q13 | n_edges = 465; pairs tested = 3081 |
| 3 | 128 פאות עליונות | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): H1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): H1<br>Normaliz -B (GMP) + PyNormaliz: N1, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q06 | n_facets = 128 |
| 4 | f0 = 79 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f0 = 79; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 5 | f1 = 465 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f1 = 465; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 6 | f2 = 1,224 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f2 = 1224; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 7 | f3 = 1,775 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f3 = 1775; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 8 | f4 = 1,476 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f4 = 1476; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 9 | f5 = 665 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, F3, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f5 = 665; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 10 | f6 = 128 | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F1<br>Normaliz -B (GMP) + PyNormaliz: F1, F2, PY1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q14 | f6 = 128; f_vector = [79, 465, 1224, 1775, 1476, 665, 128] |
| 11 | 10,898,616 נקודות שריג | **PASS** | Normaliz -B (GMP) + PyNormaliz: P1, PY1<br>מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I4, I7a<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q17 | lattice_points = 10898616 |
| 12 | נפח מנורמל 33,693,524,850 (שריג ℤ⁷ בקואורדינטות m0..m6) | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): L1<br>Normaliz -B (GMP) + PyNormaliz: V1, PY1<br>שלם מדויק, לא GMP (Python int, Bareiss): T3<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q09 | normalized_volume = 33693524850; lrs Volume = 1123117495/168; 7! x 1123117495/168 = 33693524850 |
| 13 | V ⊆ S | **PASS** | מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q03<br>מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I2 | vertices checked = 79; violations = 0 |
| 14 | כל נקודה ב־V היא קודקוד | **PASS** | מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q05<br>cddlib‑GMP (scdd_gmp, cdd.gmp): C3<br>Normaliz -B (GMP) + PyNormaliz: N1 | rank of tight rows at each point = 7; redundant points (cdd canonicalize) = 0 |
| 15 | אין קודקוד חסר | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): V1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): V1<br>Normaliz -B (GMP) + PyNormaliz: N2<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q12 | engine H->V vertex count = 79 |
| 16 | כל זוג ברשימת הצלעות הוא צלע | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): E1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): E1, E2<br>Normaliz -B (GMP) + PyNormaliz: E1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q13 | pairs with rank 6 and no third vertex = 465 |
| 17 | אין צלע חסרה | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): E1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): E1, E2<br>Normaliz -B (GMP) + PyNormaliz: E1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q13 | pairs tested = 3081; edges found = 465 |
| 18 | S ⊆ P_H | **PASS** | מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I3<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q16 | points of S = 10898616; violations = 0 |
| 19 | אף אי־שוויון אינו מיותר | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): R1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): R1, C2<br>Normaliz -B (GMP) + PyNormaliz: R1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q06 | facets with 7 affinely independent vertices = 128; redundant rows (cdd canonicalize) = 0 |
| 20 | אין פאה עליונה חסרה | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): H1<br>cddlib‑GMP (scdd_gmp, cdd.gmp): H1<br>Normaliz -B (GMP) + PyNormaliz: N1<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q12 | engine V->H facet count = 128 |
| 21 | כל סימפלקס הוא בממד 7 | **PASS** | שלם מדויק, לא GMP (Python int, Bareiss): T1, T2<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q08 | simplices = 2915; min /det/ = 1; max /det/ = 5325022086 |
| 22 | אין חפיפה בין סימפלקסים | **PASS** | שלם מדויק, לא GMP (Python int, Bareiss): T4, T5, T6, T8, T9<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q10, Q11 | boundary ridges = 5240; interior ridges = 9040; covering degree = [1, 1, 1] |
| 23 | הסימפלקסים מכסים את הגוף | **PASS** | שלם מדויק, לא GMP (Python int, Bareiss): T3, T4, T6, T9<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q10, Q11, Q12 | sum /det/ = 33693524850; covering degree = [1, 1, 1] |
| 24 | כל הנתונים מתארים את conv(S): ‏conv(S) = P_H = conv(V) | **PASS** | מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q04, Q19<br>מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I5 | chain = 13 (V ⊆ S) + 18 (S ⊆ P_H) + 14, 15, 19, 20 (conv(V) = P_H) |
| 25 | conv(S) ∩ ℤ⁸ = S | **PASS** | מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I3, I4, I5<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q16, Q17<br>Normaliz -B (GMP) + PyNormaliz: P1 | half 1 violations = 0; /P_H ∩ Z^8/ = 10898616; /S/ = 10898616; points of 36Δ7 tested = 32224114 |
| X1 | נתוני ארהרט: 4,688,720 נקודות פנימיות = h*₇; ‏h* מ־Normaliz עם h*₀ = 1, סכום = נפח, h*₁ + 8 = |S|; ‏L(t); יחס נפח; מספר הסימפלקסים | **PASS** | Normaliz -B (GMP) + PyNormaliz: S1<br>מנייה שלמה מדויקת, לא GMP (numpy עם חסם) + Normaliz -B: I6, I7b, I9<br>מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q18, Q20, Q21 | interior = 4688720; vol_ratio = 5615587475/13060694016; n_simplices = 2915 |
| X2 | סימטריה: חבורת האוטומורפיזמים טריוויאלית (קומבינטורית, שלמה, רציונלית); רק הזהות שומרת על S | **PASS** | Normaliz -B (GMP) + PyNormaliz: A1, A2<br>שלם מדויק, לא GMP (Python): X4 | group order = 1; coordinate permutations preserving V = 1 |
| X3 | נתוני פאות: 930 קרני חרוט משיק, 665 רכסים שכל אחד מהם בשתי פאות עליונות, סריג פאות מלא של 5,812 פאות | **PASS** | cddlib‑GMP (scdd_gmp, cdd.gmp): C4<br>Normaliz -B (GMP) + PyNormaliz: F3<br>שלם מדויק, לא GMP (Python): X1, X2, X3 | rays = 930; ridges = 665; faces = 5812; covering relations = 29089 |
| X4 | סוג השילוש: pulling לקסיקוגרפי, רגולרי (משקולות הרמה מפורשות) | **PASS** | שלם מדויק, לא GMP (Python int, Bareiss): T7, T8 | weights = w_i = -100^(78-i); unimodular simplices = 16 |
| X5 | ‏P של משפט 4 אינו conv(S): ‏276 קודקודים, 199 מהם לא שלמים | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): L4<br>cddlib‑GMP (scdd_gmp, cdd.gmp): C6 | vertices = 276; non-integral = 199 |
| X6 | לא simple ולא simplicial | **PASS** | מאמת עצמאי: שלם מדויק, לא GMP (Python int/Fraction, numpy int64 עם חסם): Q15 | facets per vertex = 11..64; facets with > 7 vertices = 121; max vertices on a facet = 57 |
| X7 | יחס אוילר־פואנקרה (בדיקת שפיות בלבד, אינו הוכחה של שום טענה) | **PASS** | lrsgmp 7.3a (GMP; L5 = lrs 7.1 היברידי, השוואה בלבד): F2<br>cddlib‑GMP (scdd_gmp, cdd.gmp): F2 | sum (-1)^k f_k = 2 |
| X8 | מזהי המאמת הישן: 25 בקוד, 23 מודפסים; C0 ו־C3 מודפסים רק בכישלון; שורת ה־PASS של C4 משתמשת ב־True קבוע | **PASS** | שלם מדויק, לא GMP (Python): X5 | in source = 25; printed = 23 |
| X9 | ביקורות נגדיות: כל תעודה משובשת וכל קלט משובש למנוע נדחים | **PASS** | ביקורת נגדית: NC01, NC02, NC03, NC04, NC05, NC06, NC07, NC08, NC09, NC10, NC11, NC12, EN1, EN2, EN3 | corruptions = 15 |

**IDP** (תכונת הפירוק השלם; זו לא טענה של התעודה): pending (the IDP run, engines/run_idp.py, without time or memory limit, had not been run when this report was made; run_all.sh runs it next and then rebuilds every report)

## הראיות: כל בדיקה כפי שהודפסה בדוח שלה

### 0. הגדרת S מוטמעת (Phi, ‏Corollary 2.1 עם k ∈ {1..6}, ‏Σ = 36); ‏|S| בנוסחה סגורה ובסכימה מפורשת לכל k = 1..6; ההטלה ל־(m0..m6) אונימודולרית; 128 השורות זקוקות למשוואה: **PASS**
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I1 **PASS**: S = Phi(D): 16273488 pairs -> 10898616 distinct points
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I2 **PASS**: all 32224114 lattice points of 36*Delta_7 enumerated; the characterization (k = 1..6) selects 10898616 points, equal to Phi(D) point by point
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I2b **PASS**: explicit sum: |S| = (no zero among m1..m6: C(37,7) - C(30,7) = 8259672, counted 8259672) + sum_{k=1..6} N_k, N_k = sum_{v=1..7} C(v-1,k-1) C(37-v,6-k) = [1731009, 733467, 157962, 15862, 637, 7] (counted in the enumeration: [1731009, 733467, 157962, 15862, 637, 7]); sum N_k = 2638944 = 7*C(36,5); total 10898616
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q01 **PASS**: structure: 79 distinct integer vertices in 36*Delta_7, 128 distinct integer rows (a7 = 0 in all), equality m0+...+m7 = 36, 465 edges, 2915 simplices of 8 distinct vertices; projection matrix maps the direction lattice basis e_i - e_7 to a 7x7 matrix of det 1 (unimodular)
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) L2 **PASS**: 8-dimensional input with the equality m0+...+m7 = 36 as 'linearity': 79 vertices in R^8 = the certificate vertices, no rays
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) L3 **PASS**: 8-dimensional input WITHOUT the equality: lrs reports a linearity (a whole line) in direction ['0', '0', '0', '0', '0', '0', '0', '1']: the 128 rows alone do not bound m7
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C5 **PASS**: scdd_gmp 8-dimensional input with the equality as linearity: 79 vertices = the certificate vertices

### 0b. שלמות הקלט: נתונים שלמים, אין כפילויות ב־V, ‏H, ‏E, ‏T; האינצידנציה ו־m* עקביים; כל שורה נבנית מחדש מתווית המשפחה שלה; ריצות המנועים מלאות (בלי חיתוך); כל ביט באינצידנציה של Normaliz חושב מחדש: **PASS**
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q01 **PASS**: structure: 79 distinct integer vertices in 36*Delta_7, 128 distinct integer rows (a7 = 0 in all), equality m0+...+m7 = 36, 465 edges, 2915 simplices of 8 distinct vertices; projection matrix maps the direction lattice basis e_i - e_7 to a 7x7 matrix of det 1 (unimodular)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q02 **PASS**: every row is rebuilt exactly from its family label (inequality_family_rules); family sizes {'F0': 1, 'FI': 63, 'FJ': 32, 'FK': 31, 'FSUM': 1}
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q07 **PASS**: the vertex_facet_incidence field equals the recomputed incidence (128 rows)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q22 **PASS**: strict interior point m*: sum = 36 and a . m* < b for all 128 rows
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) L6 **PASS**: no truncation: no lrs input carries a truncation/limit option (maxcobases, maxdepth, maxoutput, maxincidence, truncate, mindepth, startingcobasis, estimates, printcobasis, restart); every lrs output has 'end' and a '*Totals:' line (complete reverse search). lrsgmp_H7_to_V.out: options after 'end' none, Totals line present; lrsgmp_V7_to_H.out: options after 'end' none, Totals line present; lrsgmp_V7_volume.out: options after 'end' ['volume'], Totals line present; lrsgmp_H8_with_equality.out: options after 'end' none, Totals line present; lrsgmp_H8_without_equality.out: options after 'end' none, Totals line present; lrsgmp_P_theorem4.out: options after 'end' none, Totals line present; lrs71hybrid_H7_to_V.out: options after 'end' none, Totals line present
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C7 **PASS**: complete runs: every scdd_gmp output (scddgmp_H7_to_V.ext, scddgmp_V7_to_H.ine, scddgmp_H8_with_equality.ext, scddgmp_P_theorem4.ext) has its begin..end block in 'rational' (GMP) format and the logs contain no error/overflow message
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) N3 **PASS**: Normaliz incidence file (128 x 79 bits, 'primal'): every bit recomputed exactly from a.v = b; mismatches: 0

### 1. 79 קודקודים: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) V1 **PASS**: H->V: engine found 79 vertices, 0 rays, 0 linearities; vertex set equal to the 79 certificate vertices
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) L5 **PASS**: cross-version: lrs 7.1 (hybrid arithmetic) finds the same 79 vertices
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) V1 **PASS**: H->V: engine found 79 vertices, 0 rays, 0 linearities; vertex set equal to the 79 certificate vertices
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C1 **PASS**: pycddlib cdd.gmp H->V: 79 generators = certificate vertices, no linearity
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) N2 **PASS**: input 128 inhom_inequalities -> Normaliz: 79 vertices = the 79 certificate vertices, 128 support hyperplanes = the 128 inequalities, no recession rays
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q05 **PASS**: claim 14: at every listed point the tight rows have rank 7, so each is a vertex of P_H (and of conv(V) ⊆ P_H)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q12 **PASS**: conv(V) = P_H: union of the simplices = P_H (Q10 + Q11) and conv(V) ⊆ P_H (Q04). Claim 15: vertices of P_H = vertices of conv(V) ⊆ V. Claim 20: every facet of P_H is induced by one of its 128 rows. Claim 23: the simplices cover P_H

### 2. 465 צלעות: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) E1 **PASS**: all 3,081 pairs tested on the engine incidence: 465 pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges (pairs with rank 6 but a third vertex on all common rows: 0)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) E1 **PASS**: all 3,081 pairs tested on the engine incidence: 465 pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges (pairs with rank 6 but a third vertex on all common rows: 0)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) E2 **PASS**: cddlib's own adjacency output (scddgmp_H7_to_V.ead): 465 adjacent vertex pairs = the 465 certificate edges
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) E1 **PASS**: all 3,081 pairs on the Normaliz incidence: 465 pairs with common tight rows of rank 6 and no third vertex = the 465 certificate edges
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q13 **PASS**: claims 16-17: all 3,081 pairs tested; the pairs whose common tight rows have rank 6 (smallest common face of dimension 1) are exactly the 465 listed edges

### 3. 128 פאות עליונות: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) H1 **PASS**: V->H: engine found 128 inequalities (128 distinct after normalization), 0 linearities; set equal to the 128 certificate inequalities
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) H1 **PASS**: V->H: engine found 128 inequalities (128 distinct after normalization), 0 linearities; set equal to the 128 certificate inequalities
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) N1 **PASS**: input 79 vertices -> Normaliz: 79 vertices, 0 recession rays, 128 support hyperplanes; hyperplane set (row h read as h[:7].x + h[7] >= 0) = the 128 certificate inequalities
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q06 **PASS**: claim 19: every row is tight on vertices spanning an affine 6-space -> each row defines a facet of conv(V); the 128 facets are pairwise different, so no row is redundant

### 4. f0 = 79: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 5. f1 = 465: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 6. f2 = 1,224: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 7. f3 = 1,775: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 8. f4 = 1,476: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 9. f5 = 665: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F3 **PASS**: ridges (faces of dimension 5): 665, each contained in exactly 2 facets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 10. f6 = 128: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F1 **PASS**: f_vector from the engine incidence (face closure, exact ranks), aligned [f0..f6] without the empty face and the polytope: [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F1 **PASS**: Normaliz f-vector from V: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1], from H: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]. Alignment read from the output: 9 entries, first 1 = empty face, second = 79 = number of vertices Normaliz printed, eighth = 128 = number of support hyperplanes it printed, last 1 = the polytope; hence [f0..f6] = entries 2..8 = [79, 465, 1224, 1775, 1476, 665, 128]
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F2 **PASS**: Normaliz face lattice (.fac): 5814 rows; per row the vertex set is the intersection of its facets and its dimension (exact rank) = 7 - codim printed by Normaliz; counts by dimension -1..7: [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]; the 5,812 nonempty proper faces = the closure of the 128 facet vertex sets
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q14 **PASS**: claims 4-10: f-vector from the closure of the facet vertex sets (exact affine ranks), [f0..f6] = [79, 465, 1224, 1775, 1476, 665, 128]; 5812 nonempty proper faces

### 11. 10,898,616 נקודות שריג: **PASS**
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) P1 **PASS**: NumberLatticePoints: from V 10898616, from H 10898616
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I4 **PASS**: half 2: |P_H ∩ Z^8| = 10898616 = |S|; P_H ∩ Z^8 ⊆ lattice points of 36*Delta_7 because the 8 rows -m_i <= 0 (i = 0..6) and m0+...+m6 <= 36 are in the list: True
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I7a **PASS**: Normaliz -B NumberLatticePoints: from V 10898616, from H 10898616 (= |S| = 10898616)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q17 **PASS**: claims 11, 25: |P_H ∩ Z^8| = 10898616 = claimed, and P_H ∩ Z^8 = S point by point (P_H ∩ Z^8 lies in 36*Delta_7: the rows m_i >= 0 and FSUM are present, Q02)

### 12. נפח מנורמל 33,693,524,850 (שריג ℤ⁷ בקואורדינטות m0..m6): **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) L1 **PASS**: lrsgmp volume option: Volume = 1123117495/168 (Lebesgue, coordinates m0..m6); 7! * Volume = 33693524850
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) V1 **PASS**: 'volume (lattice normalized)' printed by Normaliz: from V 33693524850, from H 33693524850 (lattice Z^7 in m0..m6)
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) PY1 **PASS**: PyNormaliz 2.24 Cone(polytope=V7): 79 extreme rays [x,1] = the 79 vertices; 128 support hyperplanes = the 128 inequalities; Volume 33693524850; NumberLatticePoints 10898616; FVector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] = normaliz CLI f-vector [1, 79, 465, 1224, 1775, 1476, 665, 128, 1]
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T3 **PASS**: level 1: sum of |det| = 33693524850 = normalized volume (this alone does not exclude overlap or holes)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q09 **PASS**: claim 12 (part): sum |det| = 33693524850 = claimed normalized volume

### 13. V ⊆ S: **PASS**
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q03 **PASS**: claim 13: every vertex satisfies Corollary 2.1 (m0 <= 6; at most one zero among m1..m6; prefix condition for k in 1..6): V ⊆ S
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I2 **PASS**: all 32224114 lattice points of 36*Delta_7 enumerated; the characterization (k = 1..6) selects 10898616 points, equal to Phi(D) point by point

### 14. כל נקודה ב־V היא קודקוד: **PASS**
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q05 **PASS**: claim 14: at every listed point the tight rows have rank 7, so each is a vertex of P_H (and of conv(V) ⊆ P_H)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C3 **PASS**: cdd.gmp matrix_canonicalize on the 79 points: 0 redundant points (every point is a vertex)
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) N1 **PASS**: input 79 vertices -> Normaliz: 79 vertices, 0 recession rays, 128 support hyperplanes; hyperplane set (row h read as h[:7].x + h[7] >= 0) = the 128 certificate inequalities

### 15. אין קודקוד חסר: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) V1 **PASS**: H->V: engine found 79 vertices, 0 rays, 0 linearities; vertex set equal to the 79 certificate vertices
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) V1 **PASS**: H->V: engine found 79 vertices, 0 rays, 0 linearities; vertex set equal to the 79 certificate vertices
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) N2 **PASS**: input 128 inhom_inequalities -> Normaliz: 79 vertices = the 79 certificate vertices, 128 support hyperplanes = the 128 inequalities, no recession rays
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q12 **PASS**: conv(V) = P_H: union of the simplices = P_H (Q10 + Q11) and conv(V) ⊆ P_H (Q04). Claim 15: vertices of P_H = vertices of conv(V) ⊆ V. Claim 20: every facet of P_H is induced by one of its 128 rows. Claim 23: the simplices cover P_H

### 16. כל זוג ברשימת הצלעות הוא צלע: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) E1 **PASS**: all 3,081 pairs tested on the engine incidence: 465 pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges (pairs with rank 6 but a third vertex on all common rows: 0)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) E1 **PASS**: all 3,081 pairs tested on the engine incidence: 465 pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges (pairs with rank 6 but a third vertex on all common rows: 0)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) E2 **PASS**: cddlib's own adjacency output (scddgmp_H7_to_V.ead): 465 adjacent vertex pairs = the 465 certificate edges
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) E1 **PASS**: all 3,081 pairs on the Normaliz incidence: 465 pairs with common tight rows of rank 6 and no third vertex = the 465 certificate edges
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q13 **PASS**: claims 16-17: all 3,081 pairs tested; the pairs whose common tight rows have rank 6 (smallest common face of dimension 1) are exactly the 465 listed edges

### 17. אין צלע חסרה: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) E1 **PASS**: all 3,081 pairs tested on the engine incidence: 465 pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges (pairs with rank 6 but a third vertex on all common rows: 0)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) E1 **PASS**: all 3,081 pairs tested on the engine incidence: 465 pairs have common tight rows of rank 6 and no third vertex; = the 465 certificate edges (pairs with rank 6 but a third vertex on all common rows: 0)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) E2 **PASS**: cddlib's own adjacency output (scddgmp_H7_to_V.ead): 465 adjacent vertex pairs = the 465 certificate edges
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) E1 **PASS**: all 3,081 pairs on the Normaliz incidence: 465 pairs with common tight rows of rank 6 and no third vertex = the 465 certificate edges
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q13 **PASS**: claims 16-17: all 3,081 pairs tested; the pairs whose common tight rows have rank 6 (smallest common face of dimension 1) are exactly the 465 listed edges

### 18. S ⊆ P_H: **PASS**
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I3 **PASS**: half 1: S ⊆ P_H ∩ Z^8: points of S violating some inequality: 0 (of 10898616)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q16 **PASS**: claim 18: all 32224114 lattice points of 36*Delta_7 enumerated (|row|*36 <= 4932 < 2^62, no overflow); |S| = 10898616 = C(37,7)-C(30,7)+7C(36,5); every point of S satisfies all rows: S ⊆ P_H

### 19. אף אי־שוויון אינו מיותר: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) R1 **PASS**: non-redundancy: each of the 128 engine facets carries 7 affinely independent engine vertices (listed in verify_lrsgmp.json); facet vertex sets pairwise distinct
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) R1 **PASS**: non-redundancy: each of the 128 engine facets carries 7 affinely independent engine vertices (listed in verify_cddgmp.json); facet vertex sets pairwise distinct
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C2 **PASS**: cdd.gmp matrix_canonicalize on the 128 rows: 0 redundant rows, 0 implicit linearities, 128 rows remain
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) R1 **PASS**: non-redundancy: each of the 128 Normaliz facets carries 7 affinely independent Normaliz vertices (listed in verify_normaliz.json)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q06 **PASS**: claim 19: every row is tight on vertices spanning an affine 6-space -> each row defines a facet of conv(V); the 128 facets are pairwise different, so no row is redundant

### 20. אין פאה עליונה חסרה: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) H1 **PASS**: V->H: engine found 128 inequalities (128 distinct after normalization), 0 linearities; set equal to the 128 certificate inequalities
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) H1 **PASS**: V->H: engine found 128 inequalities (128 distinct after normalization), 0 linearities; set equal to the 128 certificate inequalities
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) N1 **PASS**: input 79 vertices -> Normaliz: 79 vertices, 0 recession rays, 128 support hyperplanes; hyperplane set (row h read as h[:7].x + h[7] >= 0) = the 128 certificate inequalities
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q12 **PASS**: conv(V) = P_H: union of the simplices = P_H (Q10 + Q11) and conv(V) ⊆ P_H (Q04). Claim 15: vertices of P_H = vertices of conv(V) ⊆ V. Claim 20: every facet of P_H is induced by one of its 128 rows. Claim 23: the simplices cover P_H

### 21. כל סימפלקס הוא בממד 7: **PASS**
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T1 **PASS**: 2915 distinct simplices, 8 distinct vertex indices each, all among the 79 vertices (containment in conv(V))
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T2 **PASS**: level 1: all 2915 integer determinants are nonzero (no degenerate simplex); min |det| 1, max |det| 5325022086
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q08 **PASS**: claim 21: all 2915 simplices have a nonzero 7x7 determinant (7-dimensional)

### 22. אין חפיפה בין סימפלקסים: **PASS**
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T4 **PASS**: level 2 ridge pairing: 23,320 occurrences = 5240 boundary ridges (1 simplex, each inside a facet) + 2 x 9040 interior ridges (2 simplices, opposite sides, not inside a facet)
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T5 **PASS**: level 2: dual graph connected (2915 of 2915 simplices reached through interior ridges)
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T6 **PASS**: level 2: covering degree at 3 generic interior points = [1, 1, 1] (each inside exactly one simplex, on no ridge)
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T8 **PASS**: regularity certificate: integer lifting weights w_i = -N^(78-i) with N = 100; for every simplex the lifted affine function equals w on its 8 vertices and is strictly below w on the other 71
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T9 **PASS**: conclusion: the 2915 simplices are distinct lower facets of the lifted point set (no overlap) whose volumes add up to the normalized volume of conv(V) (no hole): a triangulation of conv(V)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q10 **PASS**: claims 22-23 (part): 23320 ridge occurrences = 5240 boundary ridges (each inside a facet of P_H) + 2 x 9040 interior ridges (the two simplices on opposite sides)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q11 **PASS**: claims 22-23 (part): 3 generic points of the interior of P_H (on no ridge) each lie in exactly one simplex: covering degree [1, 1, 1]

### 23. הסימפלקסים מכסים את הגוף: **PASS**
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T3 **PASS**: level 1: sum of |det| = 33693524850 = normalized volume (this alone does not exclude overlap or holes)
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T4 **PASS**: level 2 ridge pairing: 23,320 occurrences = 5240 boundary ridges (1 simplex, each inside a facet) + 2 x 9040 interior ridges (2 simplices, opposite sides, not inside a facet)
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T6 **PASS**: level 2: covering degree at 3 generic interior points = [1, 1, 1] (each inside exactly one simplex, on no ridge)
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T9 **PASS**: conclusion: the 2915 simplices are distinct lower facets of the lifted point set (no overlap) whose volumes add up to the normalized volume of conv(V) (no hole): a triangulation of conv(V)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q10 **PASS**: claims 22-23 (part): 23320 ridge occurrences = 5240 boundary ridges (each inside a facet of P_H) + 2 x 9040 interior ridges (the two simplices on opposite sides)
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q11 **PASS**: claims 22-23 (part): 3 generic points of the interior of P_H (on no ridge) each lie in exactly one simplex: covering degree [1, 1, 1]
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q12 **PASS**: conv(V) = P_H: union of the simplices = P_H (Q10 + Q11) and conv(V) ⊆ P_H (Q04). Claim 15: vertices of P_H = vertices of conv(V) ⊆ V. Claim 20: every facet of P_H is induced by one of its 128 rows. Claim 23: the simplices cover P_H

### 24. כל הנתונים מתארים את conv(S): ‏conv(S) = P_H = conv(V): **PASS**
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q04 **PASS**: every vertex satisfies all 128 rows: V ⊆ P_H, hence conv(V) ⊆ P_H
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q19 **PASS**: claim 24: V ⊆ S (Q03), S ⊆ P_H (Q16), P_H = conv(V) (Q12) give conv(V) ⊆ conv(S) ⊆ P_H = conv(V): conv(S) = P_H = conv(V); the vertices, rows, edges, f-vector, volume and triangulation all describe conv(S)
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I5 **PASS**: I3 + I4 (finite sets, S ⊆ X and |X| = |S|) give P_H ∩ Z^8 = S; also checked point by point: identical membership on all 32224114 points

### 25. conv(S) ∩ ℤ⁸ = S: **PASS**
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I3 **PASS**: half 1: S ⊆ P_H ∩ Z^8: points of S violating some inequality: 0 (of 10898616)
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I4 **PASS**: half 2: |P_H ∩ Z^8| = 10898616 = |S|; P_H ∩ Z^8 ⊆ lattice points of 36*Delta_7 because the 8 rows -m_i <= 0 (i = 0..6) and m0+...+m6 <= 36 are in the list: True
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I5 **PASS**: I3 + I4 (finite sets, S ⊆ X and |X| = |S|) give P_H ∩ Z^8 = S; also checked point by point: identical membership on all 32224114 points
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q16 **PASS**: claim 18: all 32224114 lattice points of 36*Delta_7 enumerated (|row|*36 <= 4932 < 2^62, no overflow); |S| = 10898616 = C(37,7)-C(30,7)+7C(36,5); every point of S satisfies all rows: S ⊆ P_H
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q17 **PASS**: claims 11, 25: |P_H ∩ Z^8| = 10898616 = claimed, and P_H ∩ Z^8 = S point by point (P_H ∩ Z^8 lies in 36*Delta_7: the rows m_i >= 0 and FSUM are present, Q02)
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) P1 **PASS**: NumberLatticePoints: from V 10898616, from H 10898616

### X1. נתוני ארהרט: 4,688,720 נקודות פנימיות = h*₇; ‏h* מ־Normaliz עם h*₀ = 1, סכום = נפח, h*₁ + 8 = |S|; ‏L(t); יחס נפח; מספר הסימפלקסים: **PASS**
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) S1 **PASS**: Ehrhart series: denominator {1: 8} (= (1-t)^8); h* = [1, 10898608, 991805948, 8681559833, 16064609220, 7275006200, 664956320, 4688720]; sum = 33693524850; h*_1 + 8 = 10898616; h*_7 = 4688720; Ehrhart polynomial printed by Normaliz = sum h*_i C(t+7-i,7) (checked at t = -8..8): True; L(0) = 1, L(1) = 10898616, L(-1) = -4688720; 7! * leading coefficient = 33693524850
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I6 **PASS**: interior lattice points (all 128 inequalities strict): 4688720
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I7b **PASS**: Normaliz EhrhartSeries: denominator {1: 8}; h* = [1, 10898608, 991805948, 8681559833, 16064609220, 7275006200, 664956320, 4688720]: integers >= 0; h*_0 = 1; sum = 33693524850 (normalized volume); 8 + h*_1 = 10898616 (= |S|); h*_7 = 4688720 = interior count of I6 (exact enumeration)
- `integrality_report.txt` (exact integer, not GMP: numpy int8/int16/int32/int64 enumeration with stated bounds; I7 = Normaliz -B (GMP)) I9 **PASS**: volume ratio to 36*Delta_7 (normalized volume 36^7 = 78364164096): 5615587475/13060694016
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q18 **PASS**: interior lattice points (all rows strict): 4688720 = claimed
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q20 **PASS**: claimed h* = [1, 10898608, 991805948, 8681559833, 16064609220, 7275006200, 664956320, 4688720]: h*_0 = 1, sum = normalized volume, h*_1 + 8 = lattice points, h*_7 = interior points; claimed L(t) = sum h*_i C(t+7-i,7); L(1) = 10898616, -L(-1) = 4688720
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q21 **PASS**: claimed vol ratio 5615587475/13060694016 = normalized volume / 36^7 reduced; n_simplices = 2915

### X2. סימטריה: חבורת האוטומורפיזמים טריוויאלית (קומבינטורית, שלמה, רציונלית); רק הזהות שומרת על S: **PASS**
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) A1 **PASS**: Normaliz automorphism group orders: {'combinatorial': 1, 'Integral': 1, 'Rational': 1}
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) A2 **PASS**: colour refinement on the vertex-facet incidence: 79 vertex classes of 79, 128 facet classes of 128 -> every combinatorial automorphism is the identity
- `extras/extras_report.txt` (exact integer, not GMP: Python int / Fraction on cdd.gmp and Normaliz -B outputs) X4 **PASS**: symmetry: Normaliz orders {'combinatorial': 1, 'Integral': 1, 'Rational': 1}; of the 40,320 coordinate permutations of (m0..m7) only the identity preserves the vertex set

### X3. נתוני פאות: 930 קרני חרוט משיק, 665 רכסים שכל אחד מהם בשתי פאות עליונות, סריג פאות מלא של 5,812 פאות: **PASS**
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C4 **PASS**: cdd.gmp tangent cones {d : a.d <= 0 for the tight rows} at the 79 vertices: pointed, 930 extreme rays in total (= 2 x 465)
- `engines/verify_normaliz.txt` (GMP: Normaliz 3.10.2 -B (BigInt/GMP) + PyNormaliz 2.24 (Cone<mpz_class>)) F3 **PASS**: ridges (faces of dimension 5): 665, each contained in exactly 2 facets
- `extras/extras_report.txt` (exact integer, not GMP: Python int / Fraction on cdd.gmp and Normaliz -B outputs) X1 **PASS**: tangent cones: 930 extreme rays in total; at every vertex they match the edges at that vertex one-to-one (ray = positive multiple of w - v)
- `extras/extras_report.txt` (exact integer, not GMP: Python int / Fraction on cdd.gmp and Normaliz -B outputs) X2 **PASS**: ridges: 665, each in exactly 2 facets (labels listed)
- `extras/extras_report.txt` (exact integer, not GMP: Python int / Fraction on cdd.gmp and Normaliz -B outputs) X3 **PASS**: face lattice: 5812 faces, f = [79, 465, 1224, 1775, 1476, 665, 128], each with its exact vertex set and facet set; = closure of the certificate facets; 29089 covering relations

### X4. סוג השילוש: pulling לקסיקוגרפי, רגולרי (משקולות הרמה מפורשות): **PASS**
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T7 **PASS**: the list equals the lexicographic pulling triangulation (pull vertex 0 first, then recursively the lowest index of each face): 2915 simplices computed, identical set: True
- `triangulation_witnesses.txt` (exact integer, not GMP: Python int (Bareiss determinants)) T8 **PASS**: regularity certificate: integer lifting weights w_i = -N^(78-i) with N = 100; for every simplex the lifted affine function equals w on its 8 vertices and is strictly below w on the other 71

### X5. ‏P של משפט 4 אינו conv(S): ‏276 קודקודים, 199 מהם לא שלמים: **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) L4 **PASS**: Theorem 4 system P (IDENTITY_36D7_FORMAL.md line 134): 276 vertices, 199 non-integral -> P is not integral, P != conv(S)
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) C6 **PASS**: Theorem 4 system P: 276 vertices, 199 non-integral (same as lrsgmp)

### X6. לא simple ולא simplicial: **PASS**
- `verify_independent.txt` (exact integer, not GMP: Python int / Fraction, numpy int64 enumeration with proven bound < 2^62; reads certificate.json only) Q15 **PASS**: not simple: every vertex lies on 11..64 facets (> 7); not simplicial: 121 facets have more than 7 vertices (max 57)

### X7. יחס אוילר־פואנקרה (בדיקת שפיות בלבד, אינו הוכחה של שום טענה): **PASS**
- `engines/verify_lrsgmp.txt` (GMP: lrsgmp 7.3a (GMP only); L5 = lrs 7.1 hybrid (cross-version only)) F2 **PASS**: Euler-Poincare sanity check (necessary, not a proof): sum (-1)^k f_k = 2
- `engines/verify_cddgmp.txt` (GMP: cddlib 0.94m (scdd_gmp GMP rational; pycddlib 3.0.2 cdd.gmp exact Fraction)) F2 **PASS**: Euler-Poincare sanity check (necessary, not a proof): sum (-1)^k f_k = 2

### X8. מזהי המאמת הישן: 25 בקוד, 23 מודפסים; C0 ו־C3 מודפסים רק בכישלון; שורת ה־PASS של C4 משתמשת ב־True קבוע: **PASS**
- `extras/extras_report.txt` (exact integer, not GMP: Python int / Fraction on cdd.gmp and Normaliz -B outputs) X5 **PASS**: old verifier: 25 identifiers in the source, 23 printed as PASS; not printed: ['C0', 'C3'] (printed only on failure); PASS line with constant True: ['C4']

### X9. ביקורות נגדיות: כל תעודה משובשת וכל קלט משובש למנוע נדחים: **PASS**
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC01 **PASS**: vertex 0 replaced by (1,1,1,1,1,1,1,29), a point of S that is not a vertex -> verify_independent exit 1, failed checks ['Q05', 'Q07', 'Q09', 'Q10', 'Q12', 'Q13', 'Q14', 'Q15', 'Q19', 'Q20', 'Q21']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC02 **PASS**: last inequality deleted (with its label and incidence row) -> verify_independent exit 1, failed checks ['Q01', 'Q02', 'Q05', 'Q06', 'Q10', 'Q12', 'Q13', 'Q14', 'Q15', 'Q18', 'Q19', 'Q20']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC03 **PASS**: redundant inequality m0 <= 7 added -> verify_independent exit 1, failed checks ['Q01', 'Q02', 'Q06', 'Q14']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC04 **PASS**: right-hand side of inequality 5 increased by 1 -> verify_independent exit 1, failed checks ['Q02', 'Q06', 'Q07', 'Q10', 'Q12', 'Q14', 'Q15', 'Q19']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC05 **PASS**: one edge removed -> verify_independent exit 1, failed checks ['Q01', 'Q13']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC06 **PASS**: edge [0, 78] replaced by a non-edge -> verify_independent exit 1, failed checks ['Q13']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC07 **PASS**: one simplex removed from the triangulation -> verify_independent exit 1, failed checks ['Q01', 'Q09', 'Q10', 'Q12', 'Q19', 'Q20', 'Q21']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC08 **PASS**: claimed lattice_points + 1 -> verify_independent exit 1, failed checks ['Q17']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC09 **PASS**: claimed h*: h*_7 - 1 and h*_6 + 1 (sum unchanged) -> verify_independent exit 1, failed checks ['Q20']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC10 **PASS**: characterization k_range [1, 7] instead of [1, 6] -> verify_independent exit 1, failed checks ['Q03', 'Q19']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC11 **PASS**: claimed f_vector f3 + 1 -> verify_independent exit 1, failed checks ['Q14']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) NC12 **PASS**: claimed normalized_volume + 1 -> verify_independent exit 1, failed checks ['Q09']
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) EN1 **PASS**: lrsgmp on the 127 rows without row 0 (m0 >= 0): 22 vertices, 45 rays -> comparison with the 79 certificate vertices fails as it must
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) EN2 **PASS**: scdd_gmp on the 78 vertices without vertex 0: 129 inequalities -> comparison with the 128 certificate inequalities fails as it must
- `negative_controls.txt` (corrupted inputs through verify_independent, lrsgmp, scdd_gmp, Normaliz -B) EN3 **PASS**: Normaliz -B with vertex 0 replaced by (1,1,1,1,1,1,1): 129 hyperplanes, volume 33498489714 -> both comparisons fail as they must

## טבלת עובדות: אמת או שקר, עם מקור לכל קביעה

הראיות נקראות מחדש בכל בנייה של הדוח: מ־git (קומיט a88efff) ומהדוחות שבתיקייה.

| הקביעה | דין | המקור או החישוב |
|---|---|---|
| ברשימה: "edges נקטע אחרי [4,76], ויש העתק שני של האובייקט" | **שקר (לגבי הקובץ ב־a88efff)** | sha256 של הקובץ 6138ff19a4cb80291fac9398f105ed1ca8a610616e2118522b652cca7c1e2f7d; הוא נקרא כ־JSON בלי שגיאה; המחרוזת "claimed" מופיעה בו 1 פעמים; אחרי [4,76] (מקום 44) בא [5, 31]; מספר הסימפלקסים 2915 |
| ברשימה: "m₇ = 36 − Σ₀⁶mᵢ, וזה לא נכון" | **שקר** | מ־Σm = 36 (שדה equalities) נובע m₇ = 36 − Σ₀⁶mᵢ. במסמך, שורה 324: «- **ההטלה (m₀, …, m₇) ↦ (m₀, …, m₆):** איזומורפיזם של שריגים Λ → ℤ⁷. ההופכית היא m₇ = 36 − Σ.» |
| בלי המשוואה, 128 השורות לא חוסמות את m₇ ב־ℝ⁸ | **אמת** | lrsgmp L3: 8-dimensional input WITHOUT the equality: lrs reports a linearity (a whole line) in direction ['0', '0', '0', '0', '0', '0', '0', '1']: the 128 rows alone do not bound m7 |
| ב־claimed של התעודה הישנה אין n_simplices | **אמת** | המפתחות ב־claimed הישן: ['f_vector', 'lattice_points', 'n_edges', 'n_facets', 'n_vertices', 'normalized_volume'] |
| התעודה הישנה (JSON) לא כוללת את יחס אוילר | **אמת** | המחרוזת euler מופיעה בקובץ 0 פעמים |
| 4,688,720 נקודות שריג פנימיות | **אמת** | integrality I6: interior lattice points (all 128 inequalities strict): 4688720 ; independent Q18: interior lattice points (all rows strict): 4688720 = claimed |
| יחס הנפח 5,615,587,475 / 13,060,694,016 | **אמת** | integrality I9: volume ratio to 36*Delta_7 (normalized volume 36^7 = 78364164096): 5615587475/13060694016 |
| conv(S) אינו simplicial, וגם אינו simple | **אמת (שני מושגים שונים, ושניהם נבדקו)** | independent Q15: not simple: every vertex lies on 11..64 facets (> 7); not simplicial: 121 facets have more than 7 vertices (max 57) |
| השילוש אינו אונימודולרי | **אמת** | triangulation T2: level 1: all 2915 integer determinants are nonzero (no degenerate simplex); min /det/ 1, max /det/ 5325022086; מספר הסימפלקסים עם ‎/det/ = 1: 16 |
| קיים שילוש אונימודולרי כלשהו של conv(S) | **לא הוכרע כאן** | לא נבדק. זו לא טענה של התעודה |
| השילוש הוא pulling | **אמת: pulling לקסיקוגרפי, וגם רגולרי** | T7: the list equals the lexicographic pulling triangulation (pull vertex 0 first, then recursively the lowest index of each face): 2915 simplices computed, identical set: True ; T8: regularity certificate: integer lifting weights w_i = -N^(78-i) with N = 100; for every simplex the lifted affine function equals w on its 8 vertices and is strictly below w on the other 71 |
| הסימטריה היחידה ששומרת על S היא הזהות | **אמת** | normaliz A1: Normaliz automorphism group orders: {'combinatorial': 1, 'Integral': 1, 'Rational': 1} ; A2: colour refinement on the vertex-facet incidence: 79 vertex classes of 79, 128 facet classes of 128 -> every combinatorial automorphism is the identity ; extras X4: symmetry: Normaliz orders {'combinatorial': 1, 'Integral': 1, 'Rational': 1}; of the 40,320 coordinate permutations of (m0..m7) only the identity preserves the vertex set |
| P של משפט 4 ≠ conv(S) | **אמת** | שורה 134 במסמך: «P = { m ≥ 0, Σm = 36, m₀ ≤ 6, m_a + m_b ≥ 1 (1 ≤ a < b ≤ 6), (m₀ + … + m_{k−1}) − 30·m_k ≤ 6 (k = 1..6) }» ; lrsgmp L4: Theorem 4 system P (IDENTITY_36D7_FORMAL.md line 134): 276 vertices, 199 non-integral -> P is not integral, P != conv(S) |
| 23 מול 22 מזהי בדיקה | **הוסבר** | extras X5: old verifier: 25 identifiers in the source, 23 printed as PASS; not printed: ['C0', 'C3'] (printed only on failure); PASS line with constant True: ['C4'] |
| 37 = טווח הערכים של x; ‏m₇ = 37 − y₇ | **אמת** | שורה 39: «/ x / (x₁, …, x₆) ∈ ℤ⁶, עם 1 ≤ x₁ < … < x₆ ≤ 37 /» ; שורה 43: «/ m / m₀ = y₁−1 ; m_k = y_{k+1}−y_k (k = 1..6) ; m₇ = 37−y₇ /» |
| 36 = Σm (אורך הצלע של 36Δ₇) | **אמת** | שורה 72: «- **הסכום:** הסכום טלסקופי: (y₁ − 1) + Σ(y_{k+1} − y_k) + (37 − y₇) = 36.» |
| 36 ב־C(36,5) = ‏37 הערכים בלי v (= C) | **אמת. הניסוח "37 בלי v" הוא שלי, והוא נבדק בספירה** | שורה 108: «- מקרה (ב): 7 בחירות של v, כפול C(36,5) בחירות של שאר האיברים.» ; ספירה ישירה: 7·C(36,5) = 2,638,944 = Σ N_k (integrality I2b) |

## איך כל סעיף במפרט נסגר

ההפניות בטבלה ניתנות לבדיקה: כל אחת מצביעה על בדיקה בדוח או על שדה בתעודה.

| הסעיף במפרט | איפה ואיך נסגר |
|---|---|
| עיגון עצמאי של הגדרת S | שדה `state_set_definition` בתעודה: D, ‏y, ‏Phi, ‏S, שלושת התנאים, ‏`k_range [1, 6]`, הנוסחה ל־|S| והפירוק שלה, ‏`size_by_k`. integrality I1, ‏I2, ‏I2b |
| נעילת k ∈ {1..6} | `k_range: [1, 6]`. ‏`m7_equal_0`: ‏1,839,292. ‏`if_condition_iii_were_applied_to_k_equal_7`: ‏9,059,324. ביקורת נגדית NC10 (k_range [1,7] נדחה) |
| Σm = 36 כשדה מתמטי | `equalities: [{a: [1]*8, b: 36}]`. ב־lrs וב־cdd היא מוזנת כ־`linearity` (L2, ‏C5). בלעדיה מתקבל ישר (L3) |
| טענות 6–9: בדיקה ישירה | independent Q14 בודקת את f₂..f₅ = 1224, 1775, 1476, 665 ישירות. אוילר מסומן כבדיקת שפיות בלבד (X7) |
| 23 מול 22 | extras X5 וקובץ `extras/old_verifier_id_mapping.json` |
| שתי רמות בשילוש | רמה 1 (T2, ‏T3): דטרמיננטות וסכום. בדוח נכתב במפורש שרמה 1 לבדה אינה מוכיחה. רמה 2 (T4–T9, ‏Q10–Q12): זיווג רכסים, דרגת כיסוי, רגולריות |
| הפרדה בין V ∪ H לטענה 25 | integrality I3 (חצי 1), ‏I4 (חצי 2), ‏I5 (שוויון קבוצות). ‏Q16, ‏Q17 |
| אריתמטיקה מדויקת בלבד | lrsgmp (GMP בלבד, נבנה מקוד מקור), ‏scdd_gmp ו־cdd.gmp, ‏Normaliz עם ‎-B. ‏lrs 7.1 ההיברידי משמש להשוואת גרסאות בלבד (L5) |
| ממד 8 מול 7 ועיוות נפח | הטלה אונימודולרית (Q01, ‏`canonical_projection`). נפח מנורמל בשריג ℤ⁷ (V1, ‏L1) |
| היפוך סימן ומיקום b | `conventions.engine_translation`. ‏`metadata.sign_checks`: כל שורה מתורגמת נבדקה על קודקוד ועל m* |
| הזזת ממד ב־FVector של Normaliz | normaliz F1: היישור נקרא מהפלט עצמו (embedding dimension = 8, affine dimension = 7) |
| Volume מול EuclideanVolume | נקרא רק `volume (lattice normalized)` (normaliz V1) |
| ניוון ב־lrs וחיתוך | lrsgmp L6: בלי אופציות חיתוך, ובכל פלט יש `end` ושורת `*Totals` |
| LatticePoints וזיכרון | שימוש ב־NumberLatticePoints וב־EhrhartSeries בלבד (P1, ‏S1) |
| IsIntegrallyClosed מול טענה 25 | IsIntegrallyClosed לא שימש: לפי המדריך של Normaliz 3.10.2, סעיף 5.2.15, הוא עוסק במונואיד שנוצר מהקלט. ‏IDP נבדק דרך HilbertBasis על קלט polytope. טענה 25 מוכרעת רק ב־I3–I5 |
| דגלי CLI מול ‎--help | `engines/outputs/normaliz_help.txt` נשמר. ל־lrsgmp ול־scdd_gmp אין ‎--help: כל אחד מהם מנסה לפתוח קובץ בשם "--help" ומדפיס שגיאה. האופציות שלהם נכתבות בתוך קובץ הקלט (linearity, ‏volume) |
| שדות סעיף 4 | spec_version, ‏canonical_projection, ‏state_set_definition, ‏strict_interior_point, ‏vertex_facet_incidence, ‏triangulation_lifting_weights (79 משקולות), ‏ehrhart_h_star_vector, ‏engine_attestations, ‏claim_to_check_map |

## המפרט שלך, מילה במילה

הטקסט המלא, בלי שינוי, נמצא בקובץ `USER_SPEC_verbatim.md` (sha256 `8686bf9049a64ad5650f58a74def460d702ac9d47fecaaae014ccf39d970748a`). הוא מועתק כאן במלואו:


הקובץ הזה מעתיק, בלי שום שינוי, את שתי ההודעות שבהן הגדרת את הדרישות לתעודה v2. המקור: תמליל השיחה (session_01UxBFa1o4RTMdmWoLYvJswb). לכל הודעה רשומים מזהה ההודעה, חותמת הזמן ו־sha256 של הטקסט.
ההודעה הראשונה הגיעה בתשובה לדחיית התוכנית. הודעה של המערכת קדמה לה, והיא הוסרה. חוץ מזה לא נמחק ולא שונה דבר.

## הודעה 1: המפרט המלא (סעיפים 1–4)

- מזהה הודעה: `2a6d7017-b12b-4d19-83f0-919f29b4d11b`
- חותמת זמן (UTC): 2026-12-21T15:20:15.505Z
- sha256 של הטקסט (UTF-8): `06f8e2f7923e82529e63ef9d2d933944084495edead879d4d3ad3e052f9c261d`
- אורך: 17648 תווים

````text
אבל הרגע תיקנתי ואמרתי 37, 36 זה ללא c .. אפילו אתה אמרת את זה בעצמך ומצאת את אי הדיוק הזה- 

שוב - אל תצמצם אפילו לא לרגע את המידע הבא ואני רוצה שהוא יופיע בבקשה; 

 * עיגון עצמאי של הגדרת S (במקום הפניה ל־archive_superseded/): להעביר לתוך גוף התעודה החדשה את שלושת תנאי Corollary 2.1, את המיפוי המפורש מ־(x, C) ל־m_0,\dots,m_7 (y_1 \le \dots \le y_7), ואת השקילות האלגברית לסכום הקומבינטורי \vert{}S\vert{} = \binom{37}{7} - \binom{30}{7} + 7\binom{36}{5} = 10,898,616.
 * נעילת תחום האינדקס k בתנאי 3: לציין מפורשות k \in \{1, \dots, 6\} בלבד (כך ש־m_7 = 0 מותר, כלומר y_7 = 37 כלול). הכללה שגויה של k=7 מורידה את \vert{}S\vert{} ב־1,839,292 נקודות (ל־9,059,324).
 * העברת \sum_{i=0}^7 m_i = 36 משדה טקסט לשדה מתמטי: להגדיר זאת כשדה equalities / linearity פורמלי, ולא רק במשפט התיאורי "object".
 * סגירת טענות 6–9 (f_vector ביניים): להוסיף למאמת העצמאי בדיקה ישירה של 1224, 1775, 1476, 665. נוסחת אוילר־פואנקרה (79 - 465 + 1224 - 1775 + 1476 - 665 + 128 = 2) היא תנאי שפיות הכרחי בלבד, לא הוכחה.
 * בירור אי־ההתאמה 23 מול 22 מזהי בדיקות: להשוות מול verify_certificate_output.txt מהן בדיקות A2 ו־C3 שנשמטו מהטבלה, ולוודא שכל טענה ממופה למזהה קיים ושלכל מזהה יש פירוש פורמלי.
 * הבחנה בין שתי רמות בטענת השילוש (21–23): התאמה של סכום דטרמיננטות לנפח המנורמל אינה מוכיחה אי־חפיפה ואינה מוכיחה כיסוי מלא (חפיפה וחור יכולים לקזז זה את זה). יש להוכיח זאת בנפרד (ראי סעיף 3).
 * הפרדה בין שלמות V \cup H לבין טענה 25 (אין חורים שלמים): הוכחה ש־V \subseteq \mathbb{Z}^8 אינה מוכיחה שאין נקודה שלמה זרה בתוך \text{conv}(S). לטענה 25 נדרש שילוב של שני חצאים סופיים: S \subseteq P_H \cap \mathbb{Z}^8 וגם \vert{}P_H \cap \mathbb{Z}^8\vert{} = \vert{}S\vert{}.
2. מלכודות טכניות ב־lrs, cddlib ו־Normaliz שחובה לאמת
| סוג המלכודת | איפה זה נופל | בדיקה ותיקון מחייבים |
|---|---|---|
| אריתמטיקה לא־מדויקת / גלישה | cddlib ב־double, או int64 ב־lrs/Normaliz מול נפח של 3.37 \times 10^{10} ודטרמיננטות ביניים | להריץ אך ורק בגרסאות GMP מדויקות: libcddgmp / cdd.gmp, lrsgmp, וב־Normaliz במצב BigInt/GMP (לא 64-bit). לתעד גרסת מנוע ודגל GMP בתעודה. |
| אי־יחידות ב־\mathbb{R}^8 ועיוות נפח | הישארות בממד המשוכן 8 ללא linearity, או שימוש בנפח אוקלידי במקום נפח סריג מנורמל (גורם \sqrt{8}) | להטיל בצורה יונימודולרית ל־\mathbb{R}^7 ע"י m_7 = 36 - \sum_{i=0}^6 m_i. כל אי־שוויון \sum_{i=0}^7 a_i m_i \le b הופך ל־\sum_{j=0}^6 (a_j - a_7) m_j \le b - 36a_7. לבצע קאנוניזציה בחלוקה ב־\gcd של המקדמים (כיוון שלכל פאה יש קודקוד שלם, \tilde{b}/g חייב להישאר שלם!). |
| היפוך סימן ומיקום b | הפורמט בתעודה הוא a \cdot m \le b, אבל כל מנוע מצפה לסידור אחר | ב־cddlib ו־lrs: [b, -a_0, ..., -a_d] (כלומר b + (-a)\cdot m \ge 0). ב־Normaliz (inhom_inequalities): [-a_0, ..., -a_d, b] (כלומר (-a)\cdot m + b \ge 0). לבדוק אוטומטית על קודקוד שרירותי של S אחרי כל המרה! |
| הזזת ממד ב־FVector של Normaliz | Normaliz הומוגניזציה הופכת את הפוליטופ 7-ממדי לקונוס 8-ממדי | לוודא בלוג ש־rank = 8 (כלומר ממד הפוליטופ הוא 7). בווקטור ה־FVector של הקונוס יופיע [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] (הזזה של +1 עם הקודקוד הריק והקונוס השלם). |
| נפח Volume מול EuclideanVolume | בלבול בפלט של Normaliz | לאמת מול השדה Volume (lattice normalized) ולא EuclideanVolume. בשבע קואורדינטות (m_0,\dots,m_6) הנפח המנורמל שווה בדיוק ל־33,693,524,850 (7! \cdot \text{Vol}_7). |
| ניוון גבוה ב־lrs | שימוש ב־maxcobases חלקי או בריצה קטועה | לוודא ש־lrs מסתיים ללא חיתוך תקרת cobases/זמן, ולייצר V ו־H מלאים להשוואה בינארית (אחרי מיון לקסיקוגרפי וקאנוניזציה). להצליב f_vector עם Normaliz ולא לסמוך על חישוב בסיסים ב־lrs. |
| זיכרון בייצוא LatticePoints | 10.9 מיליון נקודות ב־Normaliz עלולות להכביד מאוד ב־I/O | להעדיף ספירה אלגברית דרך EhrhartSeries / NumberLatticePoints, שמספקת הוכחה ללא סריקת כל 32.2 מיליון הנקודות של 36\Delta_7. |
| הבדלת IsIntegrallyClosed מטענה 25 | בלבול בין IDP (סכום מינקובסקי של נקודות שריג) לבין אי־קיום חורים שלמים | אל תניחי תכונת IDP בלי לבדוק; טענה 25 מוכרעת אך ורק ע"י S \subseteq P_H \cap \mathbb{Z}^8 וגם \vert{}P_H \cap \mathbb{Z}^8\vert{} = \vert{}S\vert{}. |
(מומלץ לאמת את איות דגלי ה־CLI המדויקים מול --help של הגרסאות המותקנות אצלך.)
3. מפת ההוכחה המלאה: מה לאמת ואיזו תעודה לשמור לכל טענה
> עמוד השדרה הלוגי (ללא מעגליות): כדי להוכיח ש־\text{conv}(S) = P_H = \text{conv}(V) נדרשות 3 חוליות בלבד: (א) V \subseteq S, (ב) S \subseteq P_H, (ג) \text{conv}(V) = P_H. מתוך קמירות P_H נובע P_H = \text{conv}(V) \subseteq \text{conv}(S) \subseteq P_H.
> 
| טענות | דרך האימות המחייבת והצלבת המנועים | תעודה (Witness) עצמאית שנשמרת בקובץ |
|---|---|---|
| 0 (הגדרה ויונימודולריות) | הטמעת Corollary 2.1 (k \in \{1,\dots,6\}) + sum=36 + הוכחת התאמת (x,C) \mapsto m | ביטוי סגור + סכימה מפורשת לכל k=1..6 ל־\vert{}S\vert{} = 10,898,616 |
| 0ב (שלמות קלט והיעדר כפילויות) | בדיקת dtype שלם מדויק, אי־כפילות ב־V, E, H, T, והטלה קאנונית \mathbb{R}^7 | SHA-256 לתעודה, לכל קובץ קלט/פלט של שלושת המנועים, ול־S הממוין |
‏| 13 (V \subseteq S) | בדיקת 3 תנאי Corollary 2.1 + שלמות + אי־שליליות + סכום 36 לכל 79 הקודקודים | טבלת אימות ישירה (79 שורות, אפס חריגות) |
‏| 18 (S \subseteq P_H) | שני מסלולים: (1) סריקה ממצה של כל 10,898,616 נקודות S מול 128 האי־שוויונות (עם ספירת ביקורת מדויקת!); (2) מומלץ להוסיף הוכחה אלגברית־לוגית לכל אי־שוויון מתנאי Corollary 2.1 | חתימת ריצה ומיפוי בין כל a_i \cdot m \le b_i לחוק שמונע הפרה על S |
‏| 1, 3, 14, 15, 19, 20 (\text{conv}(V) = P_H, 79 ו־128) | 3 מנועים צולבים: lrs (H\toV ו־V\toH), cddlib (H\toV, V\toH ו־canonicalize), Normaliz (ExtremeRays ו־SupportHyperplanes). בנוסף, אימות ישיר ללא מנועים: בדיקת A v_r \le b (10,112 זוגות), דרגה 7 לכל קודקוד, דרגה אפינית 6 לכל פאה (מעל \mathbb{Q} בהטלה ל־\mathbb{R}^7), והוכחת חסימות (0 \le m_i \le 36) | מטריצת האינצידנציה I \in \{0,1\}^{128 \times 79} + נקודה פנימית מוחלטת m^* \in \mathbb{Q}^8 (\sum m^*_i = 36 ו־a_i \cdot m^* < b_i לכולם) |
| 2, 5, 16, 17 (465 צלעות) | על מטריצת האינצידנציה I עבור כל \binom{79}{2} = 3,081 זוגות (u,v): מציאת החיתוך F(u) \cap F(v), וידוא דרגה 6 של שורותיו, ווידוא שאין קודקוד שלישי w \notin \{u,v\} המקיים את כולם. הצלבה מול פלט Edges / סריג הפאות | רשימת 465 הזוגות הממוינת + דרגת החיתוך לכל זוג |
‏| 4–10 (f_vector מלא: 79, 465, 1224, 1775, 1476, 665, 128) | שני חישובים עצמאיים: (1) Normaliz (FVector / FaceLattice, עם תיקון הזזת הממד מהקונוס); (2) סגירת חיתוכי קבוצות פאות (coatom intersections) ישירות מ־I ב־Python בדיוק אלגברי | פלט FVector המלא של Normaliz + סיכום השוואת 7 האיברים + בדיקת אוילר־פואנקרה (= 2) |
| 21, 22, 23 (שילוש 2,915 סימפלקסים) | 21: \vert{}\det(\sigma_i)\vert{} \in \mathbb{Z}_{>0} בהטלה ל־\mathbb{R}^7. 22 ו־23 (הדרך החזקה ביותר): להשתמש בשילוש רגולרי (lifting) עם משקולות w \in \mathbb{Q}^{79}, או לחלופין (אם משאירים את השילוש הקיים) לבצע בדיקת התאמת ridges (2,915 \times 8 = 23,320 פאות ממד 6: כל פנימית מופיעה פעמיים עם אוריינטציה הפוכה, כל שפתית מופיעה פעם אחת ושוכנת על קיר אחד מ־128) + קשירות דואל + בדיקת אי־חפיפה מלאה | וקטור משקולות הרמה w \in \mathbb{Q}^{79} (המאמת בודק רק שוויון c_i \cdot v + d_i = w_r על 8 קודקודי \sigma_i ואי־שוויון חריף על 71 האחרים!) + ספירת ridges |
| 12 (נפח מנורמל 33,693,524,850) | 3 מקורות עצמאיים: (1) lrs (volume \times 7!); (2) Normaliz (Volume — lattice normalized); (3) סכום מדויק \sum_{i=1}^{2915} \vert{}\det(\sigma_i)\vert{} ב־\mathbb{Z} | התאמה מלאה של כל שלושת המספרים בביט האחרון |
| 11, 25 (10,898,616 נקודות שלמות, ללא חורים) | Normaliz דרך EhrhartSeries: הפקת וקטור h^* = (h^*_0,\dots,h^*_7). אימות 4 זהויות שלמות בו־זמנית: (א) h^*_j \in \mathbb{Z}_{\ge 0}, (ב) h^*_0 = 1, (ג) h^*(1) = \sum h^*_j = 33,693,524,850 (קושר ישירות לטענה 12!), (ד) L_P(1) = 8 + h^*_1 = 10,898,616. בנוסף (חובה): אימות ש־h^*_7 שווה בדיוק לספירת הנקודות של S שמקיימות a_i \cdot m < b_i בחריפות לכל 128 האי־שוויונות (הדדיות Ehrhart–Macdonald!). בשילוב טענה 18 (S \subseteq P_H \cap \mathbb{Z}^8) ו־\vert{}S\vert{} = \vert{}P_H \cap \mathbb{Z}^8\vert{} נובע P_H \cap \mathbb{Z}^8 = S | וקטור h^* בן 8 שלמים + השוואת h^*_7 לספירת הנקודות הפנימיות ב־S |
| 24 (כלל הנתונים = conv(S)) | סגירה לוגית של השרשרת 13 + 18 + (14,15,19,20) | מטריצת כיסוי סופית בלי מזהים יתומים (טענה \leftrightarrow מזהה בדיקה) |
4. שדות שחובה להוסיף לתעודה החדשה (certificate_v2.json)
כדי שמאמת קטן ב־Python (ללא lrs, cddlib או Normaliz) יוכל לאמת לבד את כל 25 הטענות מהתעודה בלבד, כדאי להוסיף לשדות הקיימים את המבנים הבאים:
‏ * spec_version ו־canonical_projection: נוסחת ההטלה m_7 = 36 - \sum_{i=0}^6 m_i, קונבנציית הסימן (a_dot_m_le_b), ואלגוריתם הקאנוניזציה (\gcd).
‏ * state_set_definition: שלושת תנאי Corollary 2.1 מילולית וסימבולית (כולל k_range: [1, 6]), השוויון sum = 36, המיפוי מ־(x, C), והנוסחה האנליטית ל־\vert{}S\vert{}.
‏ * strict_interior_point: נקודה רציונלית m^* \in \mathbb{Q}^8 עם p/q מדויקים.
‏ * vertex_facet_incidence: 128 רשימות של אינדקסי קודקודים (או מפת ביטים 128 \times 79).
‏ * triangulation_lifting_weights: 79 משקולות רציונליות מדויקות (אם מחליפים/מאמתים שילוש רגולרי) + דוח זיווג ridges.
‏ * ehrhart_h_star_vector: 8 שלמים מ־Normaliz (h*_0..h*_7) + ספירת הנקודות הפנימיות של S להשוואה מול h*_7.
‏ * engine_attestations: גרסה, דגל GMP, פקודה מדויקת, וקוד SHA-256 לקובצי הקלט והפלט של lrs, cddlib ו־Normaliz.
‏ * claim_to_check_map: מילון שממפה כל אחת מ־25 הטענות (פלוס 0 ו־0ב) למזהי הבדיקות ב־verify ובכל אחד משלושת המנועים — עם איסור על טענה או מזהה לא מקושרים.
שימי לב ליתרון הגדול של ehrhart_h_star_vector, מטריצת האינצידנציה, ומשקולות ההרמה: שלושת המנועים הכבדים רצים פעם אחת כדי לגלות ולבנות את התעודות, והמאמת העצמאי מאמת הכול מחדש באריתמטיקה אלמנטרית מדויקת בלי להאמין לאף מנוע.
שלושת המנועים שבחרת משלימים זה את זה בצורה מדויקת: cddlib (Double Description) להמרה קאנונית ותעודות LP, lrs (Reverse Search) להמרה בלתי־תלויה, נפח מדויק ושילוש, ו־Normaliz לספירת שריג, סדרת Ehrhart ו־f_vector. כדי שההרצה החדשה תפיק מסמך עצמאי שבו כל טענה מ־0 עד 25 מקבלת הוכחה מתמטית ותעודה הניתנת לאימות חוזר, צריך לסגור תחילה את הפערים שבמבנה התעודה, להימנע מכשלי הגדרה בשלושת המנועים, ולחלק את 25 הטענות בין אימות צולב לתעודות־עדות (witnesses) קצרות.
1. טעויות ופערים שחובה לתקן לפני ההרצה מחדש
 * עיגון עצמאי של הגדרת S (במקום הפניה ל־archive_superseded/): להעביר לתוך גוף התעודה החדשה את שלושת תנאי Corollary 2.1, את המיפוי המפורש מ־(x, C) ל־m_0,\dots,m_7 (y_1 \le \dots \le y_7), ואת השקילות האלגברית לסכום הקומבינטורי \vert{}S\vert{} = \binom{37}{7} - \binom{30}{7} + 7\binom{36}{5} = 10,898,616.
 * נעילת תחום האינדקס k בתנאי 3: לציין מפורשות k \in \{1, \dots, 6\} בלבד (כך ש־m_7 = 0 מותר, כלומר y_7 = 37 כלול). הכללה שגויה של k=7 מורידה את \vert{}S\vert{} ב־1,839,292 נקודות (ל־9,059,324).
 * העברת \sum_{i=0}^7 m_i = 36 משדה טקסט לשדה מתמטי: להגדיר זאת כשדה equalities / linearity פורמלי, ולא רק במשפט התיאורי "object".
 * סגירת טענות 6–9 (f_vector ביניים): להוסיף למאמת העצמאי בדיקה ישירה של 1224, 1775, 1476, 665. נוסחת אוילר־פואנקרה (79 - 465 + 1224 - 1775 + 1476 - 665 + 128 = 2) היא תנאי שפיות הכרחי בלבד, לא הוכחה.
 * בירור אי־ההתאמה 23 מול 22 מזהי בדיקות: להשוות מול verify_certificate_output.txt מהן בדיקות A2 ו־C3 שנשמטו מהטבלה, ולוודא שכל טענה ממופה למזהה קיים ושלכל מזהה יש פירוש פורמלי.
 * הבחנה בין שתי רמות בטענת השילוש (21–23): התאמה של סכום דטרמיננטות לנפח המנורמל אינה מוכיחה אי־חפיפה ואינה מוכיחה כיסוי מלא (חפיפה וחור יכולים לקזז זה את זה). יש להוכיח זאת בנפרד (ראי סעיף 3).
 * הפרדה בין שלמות V \cup H לבין טענה 25 (אין חורים שלמים): הוכחה ש־V \subseteq \mathbb{Z}^8 אינה מוכיחה שאין נקודה שלמה זרה בתוך \text{conv}(S). לטענה 25 נדרש שילוב של שני חצאים סופיים: S \subseteq P_H \cap \mathbb{Z}^8 וגם \vert{}P_H \cap \mathbb{Z}^8\vert{} = \vert{}S\vert{}.
2. מלכודות טכניות ב־lrs, cddlib ו־Normaliz שחובה לאמת
| סוג המלכודת | איפה זה נופל | בדיקה ותיקון מחייבים |
|---|---|---|
| אריתמטיקה לא־מדויקת / גלישה | cddlib ב־double, או int64 ב־lrs/Normaliz מול נפח של 3.37 \times 10^{10} ודטרמיננטות ביניים | להריץ אך ורק בגרסאות GMP מדויקות: libcddgmp / cdd.gmp, lrsgmp, וב־Normaliz במצב BigInt/GMP (לא 64-bit). לתעד גרסת מנוע ודגל GMP בתעודה. |
| אי־יחידות ב־\mathbb{R}^8 ועיוות נפח | הישארות בממד המשוכן 8 ללא linearity, או שימוש בנפח אוקלידי במקום נפח סריג מנורמל (גורם \sqrt{8}) | להטיל בצורה יונימודולרית ל־\mathbb{R}^7 ע"י m_7 = 36 - \sum_{i=0}^6 m_i. כל אי־שוויון \sum_{i=0}^7 a_i m_i \le b הופך ל־\sum_{j=0}^6 (a_j - a_7) m_j \le b - 36a_7. לבצע קאנוניזציה בחלוקה ב־\gcd של המקדמים (כיוון שלכל פאה יש קודקוד שלם, \tilde{b}/g חייב להישאר שלם!). |
| היפוך סימן ומיקום b | הפורמט בתעודה הוא a \cdot m \le b, אבל כל מנוע מצפה לסידור אחר | ב־cddlib ו־lrs: [b, -a_0, ..., -a_d] (כלומר b + (-a)\cdot m \ge 0). ב־Normaliz (inhom_inequalities): [-a_0, ..., -a_d, b] (כלומר (-a)\cdot m + b \ge 0). לבדוק אוטומטית על קודקוד שרירותי של S אחרי כל המרה! |
| הזזת ממד ב־FVector של Normaliz | Normaliz הומוגניזציה הופכת את הפוליטופ 7-ממדי לקונוס 8-ממדי | לוודא בלוג ש־rank = 8 (כלומר ממד הפוליטופ הוא 7). בווקטור ה־FVector של הקונוס יופיע [1, 79, 465, 1224, 1775, 1476, 665, 128, 1] (הזזה של +1 עם הקודקוד הריק והקונוס השלם). |
| נפח Volume מול EuclideanVolume | בלבול בפלט של Normaliz | לאמת מול השדה Volume (lattice normalized) ולא EuclideanVolume. בשבע קואורדינטות (m_0,\dots,m_6) הנפח המנורמל שווה בדיוק ל־33,693,524,850 (7! \cdot \text{Vol}_7). |
| ניוון גבוה ב־lrs | שימוש ב־maxcobases חלקי או בריצה קטועה | לוודא ש־lrs מסתיים ללא חיתוך תקרת cobases/זמן, ולייצר V ו־H מלאים להשוואה בינארית (אחרי מיון לקסיקוגרפי וקאנוניזציה). להצליב f_vector עם Normaliz ולא לסמוך על חישוב בסיסים ב־lrs. |
| זיכרון בייצוא LatticePoints | 10.9 מיליון נקודות ב־Normaliz עלולות להכביד מאוד ב־I/O | להעדיף ספירה אלגברית דרך EhrhartSeries / NumberLatticePoints, שמספקת הוכחה ללא סריקת כל 32.2 מיליון הנקודות של 36\Delta_7. |
| הבדלת IsIntegrallyClosed מטענה 25 | בלבול בין IDP (סכום מינקובסקי של נקודות שריג) לבין אי־קיום חורים שלמים | אל תניחי תכונת IDP בלי לבדוק; טענה 25 מוכרעת אך ורק ע"י S \subseteq P_H \cap \mathbb{Z}^8 וגם \vert{}P_H \cap \mathbb{Z}^8\vert{} = \vert{}S\vert{}. |
(מומלץ לאמת את איות דגלי ה־CLI המדויקים מול --help של הגרסאות המותקנות אצלך.)
3. מפת ההוכחה המלאה: מה לאמת ואיזו תעודה לשמור לכל טענה
> עמוד השדרה הלוגי (ללא מעגליות): כדי להוכיח ש־\text{conv}(S) = P_H = \text{conv}(V) נדרשות 3 חוליות בלבד: (א) V \subseteq S, (ב) S \subseteq P_H, (ג) \text{conv}(V) = P_H. מתוך קמירות P_H נובע P_H = \text{conv}(V) \subseteq \text{conv}(S) \subseteq P_H.
> 
| טענות | דרך האימות המחייבת והצלבת המנועים | תעודה (Witness) עצמאית שנשמרת בקובץ |
|---|---|---|
| 0 (הגדרה ויונימודולריות) | הטמעת Corollary 2.1 (k \in \{1,\dots,6\}) + sum=36 + הוכחת התאמת (x,C) \mapsto m | ביטוי סגור + סכימה מפורשת לכל k=1..6 ל־\vert{}S\vert{} = 10,898,616 |
| 0ב (שלמות קלט והיעדר כפילויות) | בדיקת dtype שלם מדויק, אי־כפילות ב־V, E, H, T, והטלה קאנונית \mathbb{R}^7 | SHA-256 לתעודה, לכל קובץ קלט/פלט של שלושת המנועים, ול־S הממוין |
| 13 (V \subseteq S) | בדיקת 3 תנאי Corollary 2.1 + שלמות + אי־שליליות + סכום 36 לכל 79 הקודקודים | טבלת אימות ישירה (79 שורות, אפס חריגות) |
| 18 (S \subseteq P_H) | שני מסלולים: (1) סריקה ממצה של כל 10,898,616 נקודות S מול 128 האי־שוויונות (עם ספירת ביקורת מדויקת!); (2) מומלץ להוסיף הוכחה אלגברית־לוגית לכל אי־שוויון מתנאי Corollary 2.1 | חתימת ריצה ומיפוי בין כל a_i \cdot m \le b_i לחוק שמונע הפרה על S |
| 1, 3, 14, 15, 19, 20 (\text{conv}(V) = P_H, 79 ו־128) | 3 מנועים צולבים: lrs (H\toV ו־V\toH), cddlib (H\toV, V\toH ו־canonicalize), Normaliz (ExtremeRays ו־SupportHyperplanes). בנוסף, אימות ישיר ללא מנועים: בדיקת A v_r \le b (10,112 זוגות), דרגה 7 לכל קודקוד, דרגה אפינית 6 לכל פאה (מעל \mathbb{Q} בהטלה ל־\mathbb{R}^7), והוכחת חסימות (0 \le m_i \le 36) | מטריצת האינצידנציה I \in \{0,1\}^{128 \times 79} + נקודה פנימית מוחלטת m^* \in \mathbb{Q}^8 (\sum m^*_i = 36 ו־a_i \cdot m^* < b_i לכולם) |
| 2, 5, 16, 17 (465 צלעות) | על מטריצת האינצידנציה I עבור כל \binom{79}{2} = 3,081 זוגות (u,v): מציאת החיתוך F(u) \cap F(v), וידוא דרגה 6 של שורותיו, ווידוא שאין קודקוד שלישי w \notin \{u,v\} המקיים את כולם. הצלבה מול פלט Edges / סריג הפאות | רשימת 465 הזוגות הממוינת + דרגת החיתוך לכל זוג |
| 4–10 (f_vector מלא: 79, 465, 1224, 1775, 1476, 665, 128) | שני חישובים עצמאיים: (1) Normaliz (FVector / FaceLattice, עם תיקון הזזת הממד מהקונוס); (2) סגירת חיתוכי קבוצות פאות (coatom intersections) ישירות מ־I ב־Python בדיוק אלגברי | פלט FVector המלא של Normaliz + סיכום השוואת 7 האיברים + בדיקת אוילר־פואנקרה (= 2) |
| 21, 22, 23 (שילוש 2,915 סימפלקסים) | 21: \vert{}\det(\sigma_i)\vert{} \in \mathbb{Z}_{>0} בהטלה ל־\mathbb{R}^7. 22 ו־23 (הדרך החזקה ביותר): להשתמש בשילוש רגולרי (lifting) עם משקולות w \in \mathbb{Q}^{79}, או לחלופין (אם משאירים את השילוש הקיים) לבצע בדיקת התאמת ridges (2,915 \times 8 = 23,320 פאות ממד 6: כל פנימית מופיעה פעמיים עם אוריינטציה הפוכה, כל שפתית מופיעה פעם אחת ושוכנת על קיר אחד מ־128) + קשירות דואל + בדיקת אי־חפיפה מלאה | וקטור משקולות הרמה w \in \mathbb{Q}^{79} (המאמת בודק רק שוויון c_i \cdot v + d_i = w_r על 8 קודקודי \sigma_i ואי־שוויון חריף על 71 האחרים!) + ספירת ridges |
| 12 (נפח מנורמל 33,693,524,850) | 3 מקורות עצמאיים: (1) lrs (volume \times 7!); (2) Normaliz (Volume — lattice normalized); (3) סכום מדויק \sum_{i=1}^{2915} \vert{}\det(\sigma_i)\vert{} ב־\mathbb{Z} | התאמה מלאה של כל שלושת המספרים בביט האחרון |
| 11, 25 (10,898,616 נקודות שלמות, ללא חורים) | Normaliz דרך EhrhartSeries: הפקת וקטור h^* = (h^*_0,\dots,h^*_7). אימות 4 זהויות שלמות בו־זמנית: (א) h^*_j \in \mathbb{Z}_{\ge 0}, (ב) h^*_0 = 1, (ג) h^*(1) = \sum h^*_j = 33,693,524,850 (קושר ישירות לטענה 12!), (ד) L_P(1) = 8 + h^*_1 = 10,898,616. בנוסף (חובה): אימות ש־h^*_7 שווה בדיוק לספירת הנקודות של S שמקיימות a_i \cdot m < b_i בחריפות לכל 128 האי־שוויונות (הדדיות Ehrhart–Macdonald!). בשילוב טענה 18 (S \subseteq P_H \cap \mathbb{Z}^8) ו־\vert{}S\vert{} = \vert{}P_H \cap \mathbb{Z}^8\vert{} נובע P_H \cap \mathbb{Z}^8 = S | וקטור h^* בן 8 שלמים + השוואת h^*_7 לספירת הנקודות הפנימיות ב־S |
| 24 (כלל הנתונים = conv(S)) | סגירה לוגית של השרשרת 13 + 18 + (14,15,19,20) | מטריצת כיסוי סופית בלי מזהים יתומים (טענה \leftrightarrow מזהה בדיקה) |
````

## הודעה 2: התוצרים הנדרשים

- מזהה הודעה: `6742a275-a72d-8445-b590-02006763757c`
- חותמת זמן (UTC): 2026-12-21T16:36:39.728Z
- sha256 של הטקסט (UTF-8): `4f3475dfb74d1b6e41e963615f3a3496d1193ffa48635c6c9d8b2f4d3685933e`
- אורך: 10165 תווים

````text
מחזירה אותנו להקשר - 
דני ב https://github.com/beautiti/Mor/blob/a88efff56746487f6b884d4498f04fe832eb379b/branch_docs/Mor/simplex-merge-identity-iilny6/archive_superseded/simplex_identity/certificates/convS_certificate.json 

מצאנו שיש בה יותר מידי קצוות פתוחים , המשכתי לחפור בה עוד קצת ומצאתי בה לא מעט טעויות 

כגון : 
חוסר בסדר הארגומנטים/דגלים שהורצו, תאריך/חותמת זמן, ו-Hash של קובץ הקלט ושל הפלט

הוספת משוואת העל-מישור במפורש (ולא כטקסט ב-object):
כל הווקטורים ב-inequalities_a_dot_m_le_b מאפסים את הקואורדינטה השמינית (a[7] = 0). ללא אילוץ השוויון מפורש m_0 + m_1 + \dots + m_7 = 36, המערכת ב-\mathbb{R}^8 אינה חסומה כלל (מנסרה אינסופית בכיוון m_7). יש להוסיף שדה equalities מפורש או להגדיר מראש הטלה אונימודולרית \pi: (m_0,\dots,m_7) \mapsto (m_0,\dots,m_6) ל-\mathbb{R}^7 עם m_7 = 36 - \sum_{i=0}^{6} m_i.
• אכיפת אריתמטיקה מדויקת (GMP) בלבד:
ביטול מוחלט של float בכל שלב — חישוב נפח (33693524850), דטרמיננטות של סימפלקסים, בדיקות שייכות לפאות ודרוג קואורדינטות.
• הפרדה קשיחה בין verify ל-hull:
לא להסתפק בלקיחת פלט של hull כנתון; יש להריץ verify בלתי-תלוי שמוודא התאמה מלאה בין ייצוג ה-V (vertices) לייצוג ה-H (inequalities + equalities).

אימות אוילר–פואנקרה ל-f_vector- לא מופיע בתעודות מפורשות 

עיגון מוסכמות סימן וממדים:
• להגדיר במפורש בראש הקובץ את מוסכמת אי-השוויון (a \cdot m \le b לעומת b - a \cdot m \ge 0 ב-cddlib/Normaliz).
• להגדיר במפורש את ממד ה-f_vector (כאן: 7 איברים [f_0..f_6] עבור פוליטופ 7-ממדי ללא הפאה הריקה והגוף השלם).
• תיקון ההפרדה בין 36 ל-37:
לוודא שבכל תיאור וסקריפט 36 מוגדר כאורך הצלע של הסימפלקס 36\Delta_7 (ומגבלת הסכום m_0+\dots+m_7 = 36 ב-\mathbb{R}^8 עם מימד פנימי 7), ולא כגודל קבוצה או אינדקס של 37\Delta_7.

שדה ambient_dim ו-intrinsic_dim ו-projection_matrix חסרים:
אין במבנה ה-JSON הצהרה ממוכנת שהמרחב האופף הוא \mathbb{R}^8, הממד הפנימי הוא 7, ושמטריצת ההטלה היא אונימודולרית (דטרמיננטה \pm 1 — תנאי הכרחי כדי שספירת נקודות הסריג והנפח המנורמל יישמרו תחת ההטלה)

היעדר שדה n_simplices ב-claimed ושחזור תעודת הטריאנגולציה:
ב-claimed מופיעים n_vertices, n_edges, n_facets, אך לא מספר הסימפלקסים ב-triangulation_simplices. מעבר לכך, אין בתעודה עדות לאימות הטריאנגולציה עצמה:
• אין רשימת נפחים מנורמלים (דטרמיננטות שלמות) לכל סימפלקס ווידוא שסכומם שווה בדיוק ל-33693524850 (למשל שאין סימפלקס מנוון או חפיפה).
• אין בדיקה שכל סימפלקס אכן מוכל ב-conv(S) ושכל זוג סימפלקסים נחתך בפאה משותפת (או ריקה).
4. היעדר תעודת שלמות ("אין חורים שלמים"):
הטענה lattice_points: 10898616 סופרת נקודות סריג בתוך conv(S), אך לא מוכיחה ש-S = conv(S) ∩ Z^8 (כלומר שאין נקודת סריג בתוך הקמור החסום שאינה חוקית לפי מערכת האילוצים המקורית / Corollary 2.1).
שוויונים עודפים / לא-פאטות: אין הוכחה שכל אחד מ-128 האי-שוויונים מגדיר פאה מממד 6 (כלומר מכיל לפחות 7 קודקודים בלתי-תלויים אפינית), ולא אילוץ עודף.
• בדיקת edges: הקשתות ב-JSON מיוצגות כזוגות אינדקסים [u, v] של קודקודים, אך אין בתעודה עדות לכך שכל זוג [u, v] אכן נמצא בדיוק על חיתוך של 6 פאות בלתי-תלויות אפינית (ולא סתם אלכסון פנימי).


התוצרים; 

קובץ תעודה ראשי נקי ותקין תחבירית (certificate.json + קובץ SHA-256)
קובץ JSON תקין (ללא קטיעות או הדבקות פנימיות) עם הסדות הבאים:
• metadata: גרסאות מדויקות של lrs, cddlib ו-Normaliz, פקודות ודגלים שהורצו, חותמת זמן, ו-SHA-256 של קבצי הקלט והפלט שיכלול את התיקונים המופיעים הנ״ל. 
•פלטי הצלבה בלתי-תלויים בין hull ל-verify 

שלושה פלטים נפרדים (אחד לכל מנוע) של הרצת אימות (verify) על המיפוי ההדדי בין ייצוג ה-V לייצוג ה-H — לא רק הרצת hull:
• זהות V \leftrightarrow H: התאמה של 100% בין 79 הקודקודים לבין 128 הפאות (אחרי נירמול משותף של מוסכמת הסימן).
• דוח אי-עודפות (Non-redundancy witness): הוכחה שלכל אחד מ-128 האי-שוויונים יש לפחות 7 קודקודים בלתי-תלויים אפינית על השוויון (a \cdot m = b), כלומר מדובר ב-facet אמיתי מממד 6 ולא באילוץ עודף.
• דוח שיוך קשתות (edges): אימות שכל אחד מ-465 הזוגות [u, v] יושב בדיוק על חיתוך של 6 פאות בלתי-תלויות אפינית (דרגת התאמה 6 ולא אלכסון פנימי).
• השוואת f_vector: התאמה מוחלטת ל-[79, 465, 1224, 1775, 1476, 665, 128] לאחר יישור היסט הממד (בדיקה שכל מנוע מיושר ללא הפאה הריקה והגוף השלם).
•תעודת טריאנגולציה מאומתת (triangulation_witnesses)
פלט ייעודי שמוכיח שהטריאנגולציה חוקית ומלאה (ללא סימפלקסים מנוונים או חופפים):
1.רשימת דטרמיננטות שלמות (GMP)
2. בדיקת הכלה וחיתוך
3.בדיקות סכום
•תעודת שלמות / היעדר "חורים שלמים" (integrality_report)
דוח מפורש שמבחין בין ספירת נקודות סריג לבין הוכחת זהות הקבוצות:
* ספירת נקודות סריג ב-Normaliz / GMP

טבלת פסק דין מסכמת (verification_report.json / .md)
סטטוס בינארי (PASS / FAIL) לכל אחת מ-25 הטענות והתנאים בנפרד, ללא השלמה או הסקה עקיפה — עם ציון מקור ההוכחה (GMP / lrs / cddlib / Normaliz) וערכי ביקורת מספריים מדויקים לכל שורה (למשל vol_ratio_vs_36Delta7, סך סימפלקסים, ומצב בדיקת החורים).
אלו התוצרים שאני מעוניינת - אנא תאשר את התוצרים

<pasted_content id="61cc">
document:
כל 128 אי־השוויונות כתובים כביכול ב־\mathbb{R}^8, אבל הקואורדינטה השמינית (m_7) תמיד עם מקדם 0. בפועל זו הצגה ב־\mathbb{R}^7 
כלומר - m_7 = 36 - \sum_{i=0}^6 m_i - וזה לא נכון. 

באמצע המערך edges (אחרי [4,76]) מתחיל העתק חדש של כל האובייקט {"claimed":..., והשורה האחרונה נקטעת באמצע סימפלקס ([0,6,42,58,60,63,64,6) כך שהוא לא תקין מבחינה תחבירית ואינו ניתן לפרסור.

היעדר מיפוי או אינדקסים לפאות: האי־שוויונות מופיעים כרשימה שטוחה ללא תיוג של איזו פאה שייכת לאיזו משפחה וללא תנאי אורתוגונליות/חוסר־יתירות (מינימליות של מערכת ה־H-rep).

עמודת m_7 היא תמיד 0: בכל 128 האי־שוויונות תחת inequalities_a_dot_m_le_b, המקדם השמיני שווה ל־0. לכן, ללא אילוץ הסכום m_0 + \dots + m_7 = 36 כשדה מפורש, מערכת האי־שוויונות ב־\mathbb{R}^8 מגדירה גוף בלתי חסום (גליל לאורך ציר m_7), ולא את הפוליטופ הקומפקטי \operatorname{conv}(S).

היעדר הגדרה פורמלית של השריג: הקובץ לא מצהיר במבנה הנתונים על השריג שעליו מחושבים lattice_points ו־normalized_volume (כלומר \mathbb{Z}^7 (m_0,\dots,m_6), או 7!\cdot\operatorname{vol}).

טענה פתוחה: 
הטריאנגולציה אינה מזוהה כסוג ספציפי: מוצגת רשימה של 2,915 סימפלקסים, אבל לא מצוין שזוהי טריאנגולציית pulling מדויקת, ולא מצוינת העובדה שהשאלה האם ל־\operatorname{conv}(S) יש טריאנגולציה אונימודולרית עדיין פתוחה.

אי־שוויון מול P הרציף: התעודה לא מציינת ש־P \neq \operatorname{conv}(S) — הפוליטופ P אינו שלם (integral), למרות ש־P \cap \mathbb{Z}^8 = S.
תכונות מבנה וסימטריה: לא מצוין ש־\operatorname{conv}(S) אינו פוליטופ פשוט (simplicial) כי יש פאות עם יותר מ־7 קודקודים, ושהסימטריה היחידה השומרת על S היא הזהות (בניגוד ל־Q = 36\Delta_7 שלו חבורת סימטריה S_8).
נתוני Ehrhart ויחס נפח: התעודה לא כוללת את וקטור h^*, את פולינום Ehrhart L(t), את מספר הנקודות הפנימיות (4,688,720), או את היחס לנפח 36\Delta_7 (5,615,587,475 / 13,060,694,016 \approx 0.429961) — כולם מחושבים ומאומתים בנפרד בדוחות ה־verify.

רשימת טעויות נוספות; 

• הגדרה פורמלית של אילוץ האפיניות (הממד) ושל השריג: התעודה מציגה וקטורים בני 8 קואורדינטות ואי־שוויונות שהעמודה השמינית בהם (m7) היא אפס, אך המשוואה m_0 + \dots + m_7 = 36 מופיעה רק כטקסט חופשי בשדה "object", ואין הגדרה מפורשת של השריג שעליו נספרות lattice_points ומוגדר normalized_volume.
• ההגדרה המתמטית של S: השדה "object" מפנה ל־(Corollary 2.1) בלבד, בלי לכלול את תנאי החברות המפורשים של S בתוך התעודה.
• מבנה סריג הפאות (face lattice) וסיווג הפאות: מוצגים f_vector והרשימות של קודקודים, צלעות ואי־שוויונות, אך לא מופיעים היחסים המלאים בין כל ממדי הפאות (אי־אפשר לדעת מהתעודה לבדה אילו קודקודים יושבים על אילו פאות בממדי ביניים, או האם הפוליטופ פשוט / simplicial).
• אימות עצמאי של איברי הביניים ב־f_vector: מלבד n_vertices, n_edges ו־n_facets, ארבעת הערכים הנוספים (1224, 1775, 1476, 665) מופיעים כהצהרה בלבד ב־claimed, בלי רשימות תואמות בתוך התעודה.
• תכונות הטריאנגולציה: מופיעה רשימת אינדקסים של הסימפלקסים (triangulation_simplices), אך לא מצוין באיזה סוג טריאנגולציה מדובר, האם היא אונימודולרית, או מהי הוכחת הריצוף (דרגת כיסוי / מניפולד).
• פולינום Ehrhart, וקטור h^*, ומספר נקודות פנים: אף אחד מהם לא מופיע ב־claimed או בשדות האחרים.
• חבורת הסימטריה (automorphisms): לא מצוין מהן הסימטריות (אם בכלל) ששומרות על הפוליטופ או על S.
• תכונות חרוטי הטנגנס והצלעות (ridges): לא מפורטות הקרניים הקיצוניות בכל קודקוד או מספר הרכסים המשותפים בין הסימפלקסים.
• קשר למרחב המארח 36\Delta_7: התעודה לא כוללת את יחס הנפח או יחס מספר הנקודות השלמות ביחס לסימפלקס המארח.
• בדיקת תכונת שלמות (integrality) או תכונות מטריות/טופולוגיות: אין ציון אם הפוליטופ שלם, אילו מטריקות חלות עליו,

תיקונים שיש לבצע:
להטמיע את הגדרת S: להכניס ישירות את שלושת תנאי Corollary 2.1, את המיפוי מ־(x,C) ל־m, ואת נוסחת \vert{}S\vert{} — במקום הפניה ל־archive_superseded/.

נעילת תחום האינדקס k בתנאי 3: לציין מפורשות k \in \{1, \dots, 6\} בלבד (כך ש־m_7 = 0 מותר, כלומר y_7 = 37 כלול). הכללה שגויה של k=7 מורידה את \vert{}S\vert{} ב־1,839,292 נקודות (ל־9,059,324).

סגירת טענות 6–9 (f_vector ביניים): להוסיף למאמת העצמאי בדיקה ישירה של 1224, 1775, 1476, 665. 

בירור אי־ההתאמה 23 מול 22 מזהי בדיקות: להשוות מול verify_certificate_output.txt מהן בדיקות A2 ו־C3 שנשמטו מהטבלה, ולוודא שכל טענה ממופה למזהה קיים ושלכל מזהה יש פירוש פורמלי.

מבנה סריג הפאות (face lattice) וסיווג הפאות: אין בתעודה את יחסי ההכלה המלאים בין כל ממדי הפאות, כך שאי־אפשר לדעת ממנה לבדה אילו קודקודים יושבים על פאות מממדי ביניים או האם הפוליטופ פשוט / simplicial.

תכונות הטריאנגולציה והוכחת הריצוף: מופיעה רשימת הסימפלקסים בלבד, בלי לציין את סוג הטריאנגולציה, האם היא אונימודולרית, או את הנתונים שמוכיחים שהיא ריצוף תקין 

חבורת הסימטריה (automorphisms): לא מצוין מהן הסימטריות (אם ישנן) ששומרות על הפוליטופ או על S

קרני חרוטי הטנגנס והרכסים: חסרות 930 הקרניים הקיצוניות בכל 79 חרוטי הטנגנס ומידע על מספר הרכסים המשותפים בין הסימפלקסים.


הבחנה בין שתי רמות בטענת השילוש (21–23) 

**הערה** 
•הפורמט בתעודה הוא a \cdot m \le b, אבל כל מנוע מצפה לסידור אחר? יש לברר מה המנוע מצפה לקהל 
•הזזת ממד ב־FVector של Normaliz? 
•נפח Volume מול EuclideanVolum? 
•אל תניחי תכונת IDP בלי לבדוק
•אל תניח תנאים בלי לבדוק 


התעודה לא כוללת את התוצאות של עצמה: אין בה שדות של גיבוב (hash), מזהה גרסה של הספרייה שחישבה את ה־convex hull (למשל cdd/lrs/qhull/Normaliz), או אישור שהחישוב בוצע באריתמטיקה רציונלית מדויקת (ולא בנקודה צפה). בלי זה, אי אפשר לדעת מהתעודה לבדה שה־normalized_volume ושאר הנתונים לא ספגו שגיאות עיגול.

בהרצה המחודש חובה ; 
‎להריץ אך ורק בגרסאות GMP מדויקות: libcddgmp / cdd.gmp, lrsgmp, וב־Normaliz במצב BigInt/GMP (לא 64-bit). לתעד גרסת מנוע ודגל GMP בתעודה.

*מומלץ לאמת את איות דגלי ה־CLI המדויקים מול --help של הגרסאות המותקנות אצלך
</pasted_content id="61cc">

````

