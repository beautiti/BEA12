# שם המכונה לפי הספרות, על סמך הראיות בלבד (סוכן, סבב 9)

**כללי הכתיבה,** כפי שביקשת:
- אין הסקה מהיעדר ראיות, ואין דרישה שאין לה בסיס בראיות.
- היעדר מונח אינו נחשב היעדר ראיה.
- כל נתון מוצג כפי שהוא מופיע בקובץ.
- לכל שם מוצגות כל הראיות שתומכות בו.

**הגרסה הקודמת:** הנוסח של סבב 8 נמחק והוחלף בזה. בסבב 8 טעיתי בשלושה דברים:
1. **דחיתי את שם 2 כי המונחים חסרים.** זו הסקה מהיעדר מונחים.
2. **קבעתי סדר בין השמות** (שם / תכונה / תאוריה) בלי ראיה.
3. **כתבתי ש-"123 מילים אסורות בבסיס" אינו תואם.** זו הייתה טעות. משטרי Bas מוגדרים לפי (φ_n, h_n), כלומר לפי נקודת הבסיס ([N1:L509]; ‏[N4:L98]: ‏"REGIME PARTITION OF THE BASE B = Z/7 x H (a rule on (phi_t,h_t) only)").

המקורות [N1]–[N12] מופיעים בסוף המסמך.

---

## א. התשובה המפורשת

**כל אחד משלושת השמות שציינת, וגם שם רביעי שלא ציינת, נתמך בראיות ישירות על אותה מכונה.** אין ביניהם סתירה, כי כל שם מתאר רכיב אחר שלה:

| רכיב | שם בספרות |
|---|---|
| המכונה ומבנה הזמן | **מתמר Mealy דטרמיניסטי במכפלה מעוותת** (Deterministic Skew-Product Mealy Transducer) |
| מעברים כפויים ושפה חוקית | **מעברים מאולצים במובן של DES** (Supervisory Control, ‏Ramadge–Wonham) |
| שפת בניית המצב | **שפה סגורה לרישאות ואי-חוסמת** (Prefix-Closed Nonblocking) |
| שכבת הבסיס וההטלות (שם שלא ציינת) | **תת-הזזה מסוג סופי (SFT) / דינמיקה סמלית** |

**השם המלא שנובע מהראיות:** מתמר Mealy דטרמיניסטי במכפלה מעוותת. הבסיס שלו (שעון ℤ₇ × T עם קידוד המשטרים Bas) הוא SFT, והשפה של מצביו אי-חוסמת וסגורה לרישאות, עם מעברים מאולצים.

---

## ב. הראיות לכל שם

### 1. ‏Deterministic Skew-Product Mealy Transducer

**המונח, כפי שהוא כתוב במאגר:**
- [N7:L94]: "מעבר לא אוטונומי (מכפלה מעוותת, skew product) | φ(next) = F(φ(prev), c)".
- [N7:L156]: "המערכת הטבעית היא מכפלה מעוותת: בסיס = השעון, סיב = המרחב".
- [N7:L157]: "מכונה סופית עם קלט זמן (Mealy)".
- [N6:L764]: "מכפלה מוטה Θ(b, x) = (θ(b), T_b(x)) | — | שקולה למתמר Mealy".
- [N6:L395]: ‏"גרף הבסיס (φ, h) (`identity.py`, `A7_skew_product.py`)".

**המבנה, מחושב על הנתונים** [N5]:
- [N5:L7]: "phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)".
- [N5:L11–12]: ‏"|B| = 70 … |F| = 16273488".
- [N5:L13]: "base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_{r}((s,C)_t)".
- [N5:L14]: ‏"base points with one next step: 14 of 22".

**ההגדרה הפורמלית של Mealy** [N8:L4]: "Machine M = (Q, I, O, q0, δ, λ) … δ: Q×I → Q, λ: Q×I → O (single-valued, total)".

**λ חד-ערכית** [N9] (‏mealy_test.out):
- "M21n+1 | PASS | lambda = C_n+1 is single-valued on S3".
- "lambda = Delta x is single-valued".
- "lambda = Delta C is single-valued".

**δ פונקציה עם קלט לוח שנה** [N9]:
- "Sigma: a = (phi, h, month, day) | conflicts 0 | |Sigma| 1731 | delta IS a function".
- "Q = (s, H_n): conflicts | got 0".

**דטרמיניזם:**
- [N10:L3]: "J2. directed transition graph on joint states: vertices 1748 ; edges 1747 ; max out-degree 1 ; max in-degree 1 ; simple directed path: True".
- [N11]: ‏"contexts with more than one successor (splits): 0" על 4547 הקשרים, כשהמונה השנתי נכלל במצב.

**קלט הזמן מקטין סתירות** [N12]: ב-S11 יש 15 זוגות סותרים בלי קלט, ו-6 עם קלט לוח שנה. ב-S7, ‏S8 ו-S9 המספרים יורדים מ-3, 1 ו-3 ל-0.

### 2. ‏Supervisory Control Theory: מעברים מאולצים ושפה חוקית
**"גניבת משבצת", ‏9/9** [N3] (‏W2_weighted.txt, תבניות שבוע Tue..Mon):
- שורה 80: "1000101: [0, 6, 0, …]", כלומר 6 מעברים לתבנית 0000100.
- שורה 76: "0100101: [0, 3, 0, …]", כלומר 3 מעברים לתבנית 0000100.
- 9 מתוך 9 מעברים הולכים ליעד יחיד. הניסוח במאגר [N1:L841–842]: "חוק דטרמיניסטי חוצה-שבועות … עובר ב-100% מהמקרים (9/9) לשבוע '0000100'".

**קביעה חד-ערכית מנקודת הבסיס** [N5:L14]: ב-14 מתוך 22 נקודות בסיס הצעד הבא יחיד. בנוסף [N5:L33]: ‏"base points b_t that determine the next regime: 12 of 22".

**מעבר כפוי בתוך הבנייה** [N2:L31]: "it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}".

**השפה החוקית** [N2:L33–34]:
- "every row: x_k lies in its nested window [x_(k-1)+1, 31+k] determined by the prefix";
- "dataset nesting (Theorem A): Q_(r) < W_(r) for r=1..328".

**מעבר שנאסר על ידי חוק הבסיס** [N4:L245]: "minimal forbidden words (≤7) that are IMPOSSIBLE in the full base Z/7 x H under the base law: ['121']".

### 3. ‏Prefix-Closed Nonblocking Language
**הבדיקות** [N2]:
- [N2:L28]: ‏"[PASS] AX3-NESTED | nesting identity: completions(prefix..x_k) = sum over admissible x_(k+1) of completions(prefix..x_(k+1)), all k, all x_k".
- [N2:L29]: ‏"[PASS] AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion".
- [N2:L30]: "every row: nested chain |Delta| >= |Delta(x1)| >= ... >= |Delta(x1..x6)| = 1".
- [N2:L32]: "example chain row 1 (2, 7, 15, 25, 29, 37): [2324784, 324632, 27405, 1540, 66, 8, 1]".

**הנוסחה** [N12b:L68] ‏(M38): "AX3: מספר ההשלמות של רישא הוא C(37−x_k, 6−k) ("מקל ההוקי"). אין מבוי סתום | … | 328/328 | THM-D".

**במסמך המערכת:**
- [N1:L381]: "מבוי סתום או יציאה מהתחום | AX3-NESTED: "no dead ends". לכל רישא חוקית יש לפחות השלמה אחת, ומספר ההשלמות הוא binom(37−x_k, 6−k)".
- [N1:L1033]: אותו נוסח.
- [N2b:L74]: ‏PASS.md ‏"no dead ends".

**דוגמה מספרית:** בשרשרת של שורה 1, הערך 1 בסוף הוא C(37−37, 0) = 1. כל איברי השרשרת ≥ 1, כלומר אי-חסימה מתקיימת לאורך כל הרישאות של הרשומה.

### 4. שם שלא ציינת: SFT / דינמיקה סמלית (שכבת הבסיס והקידודים שלה)
**h, זוגות אסורים (זיכרון 1)** [N3:L50]: ‏"nonzero entries 26 of 100", כלומר 74 זוגות אסורים. ‏5→5 = 0 [N3:L43].
- ‏SFT ‏A_k = [M ≥ k], לפי [N3:L66–68]:

  | k | רדיוס ספקטרלי | אנטרופיה (nats) |
  |---|---|---|
  | 1 | 4.035151477 | 1.395043842 |
  | 10 | 2.879385242 | — |
  | 100 | 1.801937736 | — |

**Bas, שלשות אסורות (זיכרון 2)** [N5:L49]: ‏"forbidden 2-words: [] ; forbidden 3-words: 6 of 27 [('r1','r2','r1'), ('r1','r2','r3'), ('r1','r3','r1'), ('r2','r1','r2'), ('r3','r2','r1'), ('r3','r2','r3')]".
- [N5:L51]: ‏"topological entropy log2(lambda_max) = 1.584963 (lambda_max = 3.000000)".
- [N5:L52]: ‏"order-2 SFT … entropy log2 = 1.237141".

**123 מילים אסורות בבסיס** [N4:L190]: ‏"minimal forbidden words (length ≤ 7): 123 ['121', '313', '1131', …]", על מילת המשטר של הבסיס ([N4:L98–100]; ‏[N1:L509]).
- **ה-SFT מסדר 2 עד 6** [N4:L191–197]: הרדיוסים הספקטרליים הם 3.000000, ‏2.769292, ‏2.383673, ‏1.956432 ו-1.810190.
- **פונקציית זטא** [N4:L192]: ‏"ζ(z) = 1/det(I - zA) = -1/(3*z - 1)".

**C, הזזה מלאה על 7 סמלים** [N3]:
- [N3:L10]: ‏"nonzero entries 49 of 49". הספירה המינימלית היא 23 (שורות 4–9).
- [N3:L34]: ‏"1 | 7.0 | 1.945910149 | ['1', '-7', …]", כלומר det(I − zA) = 1 − 7z, ‏λ_max = 7 ו-h_top = ln 7.
- [N3:L13]: הערך העצמי השני הוא 0.060197.

**Golden Mean Shift בשלד השבועי הדומיננטי** [N3:L106]: ‏"100 | 1.618033989 | 0.481211825 | ['1', '-1', '-1', …]", כלומר det(I − zA) = 1 − z − z², ‏λ = φ ו-h_top = 0.4812.
- **שני המצבים:** ‏'1000100' (‏π = 0.691006) ו-'1010100'.
- **ספירות** [N3:L79, L84]: ‏'1000100' חוזר לעצמו 386 פעמים, ו-'1010100' חוזר לעצמו 2 פעמים.
- **ב-h, באותו סף k=100:** הרדיוס המחושב הוא 1.801937736 [N3:L68].

**גרף הבסיס כתת-הזזה** [N4:L223]: ‏"edge-shift entropy of the base graph … λ = 2.562017". ‏[N4:L227]: ‏GLMY ‏"dim H0, H1 = [1, 15]".

---

## ג. פריטים 7, 9 ו-16 מסבב 7: הראיות החיוביות
בסבב 7 קבעתי שאין קובץ לפריטים האלה, על סמך היעדר מילות מפתח. הראיות לכל אחד:

**פריט 7, מעגל לוגי:**
- **מעבר אפיני מעל GF(2)** על וקטור ביטים עם קידוד one-hot [M4b:L164], ‏`04_maps.py`.
- **התוצאות** [M4:L72–83]: ב-S2 ‏"SOLVABLE". ב-S11 ‏"dim_in=45 … NO SOLUTION".
- **קידוד בוליאני של המכונה בקובצי CNF:** ‏"p cnf 51454 578839". ההוכחה ב-DRAT היא 873,833 שורות, והשורה האחרונה היא `0` (‏`binaries_deep.tsv`).

**פריט 9, שקילות תרגומים:** ‏[K4:L90] ‏(report.py): "כל מכפלה מוטה Θ על ℤ₇ × D היא מערכת אוטונומית במרחב המורחב, ולהפך. לכן הנתונים לא יכולים להבחין ביניהם".

**פריט 16, תקלות סינכרוניות (איפוס):**
- **סתירות איפוס בין בלוקים** [N12]: ב-S11, ‏6 זוגות עם קלט לוח שנה ו-15 בלי קלט.
- **איפוס בכל בלוק** [M5:L3]: ‏"incompatible pairs among the 25 block starts = 21 -> NO machine of ANY size with this input resets at every block".
- **אירוע A1b** [N11]: ‏"transition id 8152 -> id 8201 : … Jan-1 event (A1b counter reset)=True".

---

## ד. מקורות

| # | מאגר | קומיט | נתיב | בלוב |
|---|---|---|---|---|
| N1 | Mor99 | [33479fe9](https://github.com/beautiti/Mor99/blob/33479fe9ade53177f6d7ff272fe97531ba0ac9b2/angel33/formal_map/SYSTEM_MAP_FORMAL.md) | angel33/formal_map/SYSTEM_MAP_FORMAL.md (= Kiki2/agent/laws_review/src/SMF.md) | b59a0595 |
| N2 | Mor | [dc73a8c3](https://github.com/beautiti/Mor/blob/dc73a8c33c3a0d23569839210b56f020abf66026/analysis_scripts/expected_logs/math_axioms.txt) | analysis_scripts/expected_logs/math_axioms.txt | 6c3fedfe |
| N2b | Mor | [72abc26d](https://github.com/beautiti/Mor/blob/72abc26d9cb9801a0aeac13b9dbaeb19285e7f39/analysis_scripts/PASS.md) | analysis_scripts/PASS.md | 2dfbb023 |
| N3 | Mor | [2da89f43](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor/dazzling-edison-5c0ijv/simplx/weighted/outputs/W2_weighted.txt) | branch_docs/Mor/dazzling-edison-5c0ijv/simplx/weighted/outputs/W2_weighted.txt | d8decd7b |
| N4 | Mor | [2da89f43](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor/upbeat-brown-osjnq5/system_identity/package/outputs/10_identity.txt) | branch_docs/Mor/upbeat-brown-osjnq5/system_identity/package/outputs/10_identity.txt (same content as identity_log.txt) | eafa3064 |
| N5 | Mor | [2da89f43](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt) | branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt | 4fb7ef97 |
| N6 | Mor | [60bcacd3](https://github.com/beautiti/Mor/blob/60bcacd365e300cf4b02a374beec00700d587b51/robot/06_LAWS_DEFINITIONS_S.md) | robot/06_LAWS_DEFINITIONS_S.md | bf260c55 |
| N7 | Mor | [61ac2c46](https://github.com/beautiti/Mor/blob/61ac2c468f2a13eb46614c688690e3b86d71bca6/examiner_review/WORK_PROTOCOL_TIME.md) | examiner_review/WORK_PROTOCOL_TIME.md | c1c1f083 |
| N8 | Mor | [da020144](https://github.com/beautiti/Mor/blob/da02014415dd3b9acdcf787dd14f2e66f76bf9d2/kim3/sat.py) | kim3/sat.py (Kim3) | 865e3cb3 |
| N9 | Mor | [25608034](https://github.com/beautiti/Mor/blob/2560803413eb60d08824cd2ab149891322b2b033/kim2_code/mealy_test.out) | kim2_code/mealy_test.out | a101f038 |
| N10 | Mor | [2da89f43](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor/simplx/simplx/joint/outputs/joint_check.txt) | branch_docs/Mor/simplx/simplx/joint/outputs/joint_check.txt | d820f928 |
| N11 | Mor | [ef0764d5](https://github.com/beautiti/Mor/blob/ef0764d5cd31c5a7f21800b59c4952ec5f070eaf/Kiki2/agent/tree/out/r5_checks_out.txt) | Kiki2/agent/tree/out/r5_checks_out.txt | cc0c03ed |
| N12 | Mor99 | [6dd42208](https://github.com/beautiti/Mor99/blob/6dd42208479af08fb154633ad3910c49a68e15e3/angel33/limit/computations/07_reset_conflict.out) | angel33/limit/computations/07_reset_conflict.out | 2cd6b28b |
| N12b | Mor | [b3d11645](https://github.com/beautiti/Mor/blob/b3d116457f76f748fb016c85cb176394dd25b90a/discrete_combinatorial_system/FINDINGS_TABLE.md) | discrete_combinatorial_system/FINDINGS_TABLE.md | 1c0cdc1d |
| M4, M4b, M5, K4 | | | ראו AGENT_MEALY17.md ו-AGENT_SKEW_MEALY.md | |
