# השם הספרותי של המכונה, לפי הראיות בלבד (Claude, תשובה מחדש)

החישוב מחדש נעשה על הנתון הגולמי `Kiki2/restore/k13_free_canon_REGENERATED/inputs/06_records_full.csv` (1,749 רשומות), בסקריפט ‏`Kiki2/laws_review/main/recompute/sft_check.py`. הפלט נשמר ב-`sft_check.txt`.

## התשובה

**שלושת השמות שציינת נתמכים כולם בראיות, והם מתארים את אותה מכונה. השם שלא ציינת במפורש והראיות תומכות בו הוא SFT, תת-הזזה מסוג סופי.**

> **Deterministic Skew-Product Mealy Transducer over a Shift of Finite Type, operating as a Discrete-Event System with forced events (Supervisory Control Theory, Ramadge–Wonham), whose language is Prefix-Closed and Nonblocking.**
>
> מתמר Mealy דטרמיניסטי במכפלה מעוותת מעל תת-הזזה מסוג סופי. הוא פועל כמערכת אירועים בדידה עם אירועים כפויים (תורת הבקרה המפקחת), ושפתו סגורה לרישא ואינה חוסמת.

---

## 1. ‏Deterministic Skew-Product Mealy Transducer

| רכיב | ראיה | מקור |
|---|---|---|
| המונח אצל הבעלים | "מעבר לא אוטונומי (מכפלה מעוותת, skew product)"; "בסיס = השעון, סיב = המרחב"; "מכונה סופית עם קלט זמן (Mealy)" | Mor ‏`examiner_review/WORK_PROTOCOL_TIME.md`, שורות 94, ‏156 ו-157 |
| חוק הבסיס | ‏`phi_t = phi_{t-1} + h_t (mod 7): True (on all 1748 steps)` | ‏`A7_skew_product_output.txt` |
| מבנה בסיס וסיב | ‏`base map b_t -> b_{t+1} = (phi_t + h_{t+1} mod 7, h_{t+1}); fibre map (s,C)_{t+1} = F_r((s,C)_t)`, עם ‏`|B| = 70`, ‏`|F| = 16,273,488`, ‏`|X| = 1,139,144,160` | ‏`A7_skew_product_output.txt`, שורות 10–13 |
| גרף הבסיס | ‏"גרף הבסיס (φ, h) (`identity.py`, ‏`A7_skew_product.py`)" | ‏`06_LAWS.md:395` |
| המכונה כשישייה | ‏`Machine M = (Q, I, O, q0, δ, λ) ... δ: Q×I → Q, λ: Q×I → O` | ‏`kim3/sat.py`, שורה 4 |
| ‏λ תלויה במצב ובקלט באותו צעד | ‏`lambda: Q x Sigma -> Gamma` / ‏`lambda = C_n+1 is single-valued on S3` | ‏`kim2_code/mealy_test.out`, שורות 14–17 |
| המידע במעברים חוסך מצבים | זוגות בלוקים עם אותה קידומת קלט ופלט שונה: ב-S11 ‏15 בלי קלט ו-6 עם קלט לוח; ב-S7, ‏S8 ו-S9: ‏3, ‏1 ו-3 בלי קלט, ו-0 עם קלט | Mor99 ‏`angel33/limit/computations/07_reset_conflict.out` |
| דטרמיניזם | ‏`directed transition graph on joint states: vertices 1748 ; edges 1747 ; max out-degree 1 ; simple directed path: True`. כשהמונה במצב: 0 פיצולים | ‏`joint_check.txt` (J2); ‏`r5_checks_out.txt` |

## 2. תורת הבקרה המפקחת (Ramadge–Wonham): אירועים כפויים

ההגדרה שנתת: אירוע כפוי הוא מעבר יחיד ודטרמיניסטי, ללא דרגת חופש לבחירה אחרת.

| אירוע כפוי | ראיה | מקור |
|---|---|---|
| **גניבת משבצת, 9/9** | ‏`week ending with Monday 1000101 -> {'0000100': 6}` ו-`week ending with Monday 0100101 -> {'0000100': 3}` | **שוחזר מהגולמי:** ‏`sft_check.txt`; ‏`W2_weighted.txt` שורות 76 ו-80; ‏SMF:841 |
| **A7, ‏14/22** | ‏`base points with one next step: 14 of 22` | ‏`A7_skew_product_output.txt`, שורה 14 |
| **השלמה כפויה (AX3)** | ‏`it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {104: 5, 127: 4, 151: 4, 177: 5, 216: 5}` | ‏`analysis_scripts/expected_logs/math_axioms.txt`, שורה 31 |
| **מילה שחוק הבסיס כופה** | ‏`minimal forbidden words (≤7) that are IMPOSSIBLE ... under the base law: ['121']` | ‏`identity_log.txt`, שורות 245–246 |

**ההבהרה שביקשת:**
- גניבת משבצת (9/9) והקביעה החד-ערכית ב-14 נקודות בסיס הן מעברים מאולצים. כל מעבר אחר מהמצבים האלה אינו בשפה החוקית.
- כך גם ההשלמה הכפויה כאשר ‏x_t = 31+t.

## 3. שפה סגורה לרישא ואינה חוסמת

| ראיה | מקור |
|---|---|
| ‏`[PASS] AX3-NESTED | no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion` | ‏`math_axioms.txt`, שורה 29 |
| ‏`[PASS] AX3-NESTED | nesting identity: completions(prefix..x_k) = sum over admissible x_(k+1) of completions(prefix..x_(k+1))` | ‏`math_axioms.txt`, שורה 28 |
| ‏`example chain row 1 (2, 7, 15, 25, 29, 37): [2324784, 324632, 27405, 1540, 66, 8, 1]` | ‏`math_axioms.txt`, שורה 32 |
| ‏AX3-NESTED: ‏"no dead ends". לכל רישא חוקית יש לפחות השלמה אחת, ומספר ההשלמות הוא ‏binom(37−x_k, 6−k) | ‏`SYSTEM_MAP_FORMAL.md`, שורות 381 ו-1033; ‏`PASS.md`, שורה 74 |

**ההבהרה שביקשת:**
- ‏‏binom(37−x_k, 6−k) ≥ 1 לכל רישא חוקית. לכן כל רישא ב-L(G) ניתנת להשלמה למילה ב-L_m(G).
- זה בדיוק ‏**\overline{L_m(G)} = L(G)**, כלומר Nonblocking: אין מבוי סתום.
- זהות הקינון מראה את הסגירות לרישא. מספר ההשלמות של רישא שווה לסכום ההשלמות של כל ההמשכים החוקיים שלה, עד 1 במילה השלמה.

## 4. השם שלא ציינת במפורש: SFT, תת-הזזה מסוג סופי

| שכבה | ‏𝓕 (מילים אסורות) | זיכרון | ‏λ_max ו-h_top | מקור |
|---|---|---|---|---|
| **C** | ‏𝓕 = ∅: כל 49 הזוגות מופיעים, כל אחד לפחות 23 פעמים | 0 | ‏λ_max = 7, ‏h_top = **ln 7 = 1.9459**; ‏det(I−zA) = 1−7z. הערך העצמי השני של מטריצת ההסתברויות: 0.0602 | **שוחזר:** ‏`sft_check.txt`; ‏`W2_weighted.txt` שורות 10 ו-34–35 |
| **h** | 74 זוגות אסורים מתוך 100 (נצפו 26), כולל 5→5 = 0 | 1 | — | **שוחזר:** ‏`sft_check.txt`; ‏`W2_weighted.txt` שורה 50 |
| **Bas** (מוגדר לפי (φ_n,h_n), ‏SMF:509) | 6 שלשות אסורות מתוך 27: ‏`('r1','r2','r1'), ('r1','r2','r3'), ('r1','r3','r1'), ('r2','r1','r2'), ('r3','r2','r1'), ('r3','r2','r3')` | 2 | ‏det(I−zA) = 1−3z; האנטרופיה יורדת מ-1.584963 ל-1.237141 ביט | ‏`A7_skew_product_output.txt`, שורות 49–52 |
| **הבסיס** | **123 מילים אסורות מינימליות** (אורך ≤ 7): ‏`'121', '313', '1131', '1222', …` | ≤ 6 | — | ‏`identity_log.txt`, שורה 190 |
| **השלד הדומיננטי** | שני מצבים, '1000100' ↔ '1010100' | 1 | ‏det(I−zA) = 1−z−z², ‏λ_max = **1.618034 = φ**, ‏h_top = 0.4812 נאטס | **שוחזר:** ‏`sft_check.txt`; ‏`W2_weighted.txt` שורה 106 |

**מכפלה מעוותת בדינמיקה סימבולית:** ‏`06_LAWS.md:395` מציין את ‏`A7_skew_product.py` ואת גרף הבסיס (φ, h). השכבה של הבסיס, שהיא SFT, מניעה את השכבה של הסיב.

---

## סיכום
הראיות מתארות מכונה אחת:
- **מתמר Mealy דטרמיניסטי במכפלה מעוותת** (1);
- הבסיס שלו הוא **SFT**: ‏C היא full 7-shift (ln 7), ב-h יש 74 זוגות אסורים, ב-Bas יש 6 שלשות אסורות, בבסיס יש 123 מילים אסורות, והשלד הוא golden mean (‏φ = 1.618034);
- הוא פועל עם **אירועים כפויים** במובן של תורת הבקרה המפקחת (2): גניבת משבצת 9/9, ‏A7 ‏14/22, השלמה כפויה בחמש שורות, ו-'121';
- השפה שלו **סגורה לרישא ואינה חוסמת** (3): ‏AX3-NESTED, ‏binom(37−x_k, 6−k) ≥ 1, ‏\overline{L_m(G)} = L(G).
