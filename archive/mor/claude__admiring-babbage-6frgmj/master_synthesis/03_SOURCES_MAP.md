# מפת מקורות: כל המחקרים בריפו, לפי ענף, תיקייה ושכבה

- **בסיס המפה:** יומן הרישום `01_REGISTRY_ALL_FILES.tsv` (‏4,125 שורות, ‏20 ענפים, ‏42,391 משבצות קבצים, ‏437 תיקיות; ראו `outputs/registry_stats.txt`).
- **אוכלוסייה:** S11 בלבד (N = 1,749). כל מקור שעוסק בנתונים אחרים (S1–S10, ‏2,505, ‏4,558) מסומן **מחוץ לאוכלוסייה**. הוא נכנס רק לשכבה 5, כגבול ידע.
- **שכבות:** I מרחב טהור · II אילוצי שיכון · III אמפיריקה של S11 · IV מנגנון מעבר וצימוד לזמן · 5 חיצוני · 6 מנוע מעברים.
- **מעמד:** "בתוקף" = הגרסה האחרונה שאושרה · "ארכיון" = הוחלף או נפסל, ונשמר לשקיפות · "ביקורת" = מסמך שבודק מסמכים אחרים.

## 1. המקורות המרכזיים לשכבות I–IV (ענף `simplex-merge-identity-iilny6`)

| תיקייה או קובץ | תוכן | שכבה | מעמד |
|---|---|---|---|
| `geometric_study/1_hull_certificate.py` ו־`.json` | תעודת P₁₂₈: ‏79 קודקודים, ‏128 אי־שוויונות, ‏465 צלעות, ‏2,915 סימפלקסים, וקטור f | I | בתוקף |
| `geometric_study/2_verify_certificate.txt` | אימות עצמאי: lrs, ‏cddlib, ‏Normaliz, ספירה ממצה של S, ארהרט | I | בתוקף |
| `geometric_study/3_space_identity.txt` | ‏Q, ‏S, הסיבים, ‏Ψ חח"ע, סימטריות קואורדינטות, וקטור E (S11) | I, III | בתוקף |
| `geometric_study/4_time_layer_v6.py` ו־`.txt` | שכבת הזמן v6: סעיפים 3A–3C ו־4, טבלאות מדויקות, הכרעה 4.11 | III, IV | **בתוקף (ההכרעה האחרונה)** |
| `geometric_study/5_dynamics_checks.txt` | בדיקות אוטומט ודטרמיניזם (D0–D3) | IV | בתוקף |
| `archive_superseded/geometric_study_v5/` | שכבת הזמן v5 | IV | ארכיון |
| `archive_superseded/simplex_identity/IDENTITY_36D7_FORMAL.md` | הגדרות, משפטים 1–7, הוכחות | I, II | ארכיון (המקור התאורטי) |
| `archive_superseded/simplex_identity/verify_36D7_output.txt` | A1–E8, כולל משפט 7 על 1,528,626 זוגות | I, II, III | ארכיון, בתוקף מתמטית |
| `archive_superseded/simplex_identity/claims_check/verify_claims_output.txt` | אימות 30 טענות על v2 | IV | ארכיון |
| `archive_superseded/simplex_identity/time_layer_v2`…`v5` | שכבות הזמן v2–v5 | IV | ארכיון |
| `archive_superseded/simplex_identity/rejected/` | ‏time_layer_S11 שנפסל | IV | נפסל |
| `archive_superseded/simplex_identity/SUMMARY_REPORT.md` | מה רץ, מה לא רץ, ולאילו פלטים אין קוד | K (שחזור) | ביקורת |

## 2. מחקרי S11 נוספים לפי ענף

| ענף | תיקייה | תוכן | שכבה | מעמד |
|---|---|---|---|---|
| `mathematical-spaces-dynamics-22ca8g` | `investigation8_time_coupling/` | חקירה 8 v2: רישום מראש, ‏Σ_N, ‏72 סטטיסטים, ‏verdict A. ‏v3 גיאומטרי (ריצה ראשונה על 150) | IV | v2 הוחלף, v3 חלקי |
| `youthful-lamport-vkt3vv` | `investigation8_time_element/`, ‏`literature_review_time/` | איבר הזמן S1–S11, וסקירת ספרות | IV, 5 | חלקית מחוץ לאוכלוסייה |
| `festive-brown-05zgwx` | `s11_alphabet/` (A0–A9, ‏V1–V22) | מכפלה משופעת, חוק השעון, הפרכות של חוקי סיב | III, IV | חלקית על 2,505 (מחוץ לאוכלוסייה) |
| `upbeat-brown-osjnq5` | `system_identity/` | ‏X_t = (s, C, φ, h), ‏δs ∈ A₆, הפרכות | III, IV | בתוקף |
| `dazzling-edison-5c0ijv`, ‏`simplx`, ‏`upbeat-davinci-lmgylr` | `simplx/` | האופרטור f, ‏deg23 (פולינום מעל ℚ), ‏w′ = w + h (mod 7) | IV | בתוקף |
| `merge-combinatorial-topological-identities-9u7csw` | `s11_merge_identities/REPORT.md` | זהויות מיזוג C לתוך QWERTY | I, III | בתוקף |
| `determined-hamilton-qg6l05` | `research_mapping/` | מיפוי ענפים, ‏s11_identity, ‏topology, ‏verification (hull_convS rerun) | I, 5, K | ביקורת ומיפוי |
| `branch2-scientific-protocol-6m3gms` | `branch2_direction_report/`, ‏`s11_corrected/`, ‏`spec_v2/`, ‏`spec_v3/` | פרוטוקולים, דוח כיוון v3 (I0–I12) | IV (תכנון) | חלקם בוטלו |
| `blissful-gauss-a9wsla` | `branch_mapping_report/`, ‏`s11_work_spec/` | מיפוי ובחינת תקפות של 5 ענפים | K | ביקורת |
| `epic-gauss-vc5clg` | `prereg/` | רישום מראש של ניתוח הנתונים הקיימים, ורשימת שאלות מסווגת | K | תכנון |
| `R1-blind` | `R1/`, ‏`R2/`, ‏`agent2_examiner_package/`, ‏`breaks_dependence/` | סוכן עיוור, חישוב מחדש | III, K | ביקורת |
| כל הענפים מ־13.11 | `examiner_review/`, ‏`examiner_recomputation/`, ‏`investigation3/`, ‏`investigation6/`, ‏`investigation7/` | חקירות 1–7, מפת הידע, פרוטוקול הזמן v2 | III, IV | קודמות לגאומטריה (קידוד z) |
| `admiring-babbage`, ‏`hopeful-darwin`, ‏`brave-brown` | `discrete_combinatorial_system/`, ‏`analysis_scripts/` | המסגרת, ‏FINDINGS_TABLE, השערת המונה (נדחתה) | I, IV | מוקדם |
| ‏`admiring-babbage` (zip) | `MOR_complete_export_all_scripts_and_outputs.zip` | יצוא השיחה, הודעה אחר הודעה (כולל טבלת רכיבי האוטומט ב־0008) | 5 | תיעוד |

## 3. מה לא נמצא בריפו
- **`REPORT.pdf`:** לא קיים באף ענף ובאף zip. התוויות שלו (T1–T17, ‏R1–R2, ‏E1–E10, ‏L1–L4, ‏D1), ‏34 הזהויות, המטריצות B ו־G = BᵀB, משפט 5.1 וממצאים 01–18 **אינם בריפו**. במסמך המאסטר הם שוחזרו או חושבו מחדש היכן שאפשר, וכל השאר מסומן `[!] חסר מקור`.
- **`system_report`, ‏`investigation8_v4`, ‏`investigation8_v5`:** אין תיקיות בשמות האלה. המקבילות שנמצאו מופיעות בטבלה 1 (time_layer_v4, ‏v5, ‏v6) ובטבלה 2.
