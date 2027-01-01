# מסמך אמת: החוקים והמספרים שאומתו

**נבנה:** 2026-12-06T19:47:41Z מתוך 29 הקבצים של `mapping/duplicates/` ב-commit 27199f9, והמאגרים Mor ו-mor99. כל שורה כאן מועתקת מ-`TRUTH.json`, שנבנה בידי `scripts/build_phase2.py`. המסמך הזה לא מוסיף עובדה משלו.

**נכנסו 2,372, יצאו 2,372.** מתוכם נכללו 109: MEA 24, NUM 85. כל השאר מופיעים ב-`TRUTH.json` כ'לא נכלל', עם סיבה.

**מה נכנס למסמך:** רק חוק או מספר שעבר אחד מאלה. (1) חוק [נקבע] או [הגדרה]: שורת המקור הפורמלית נקראה מחדש מהמאגר, והתג מופיע בה. אם כתבתי בדיקת נתונים לחוק, היא לא הפריכה אותו. (2) חוק [מחושב] או מספר: חושב מחדש בקוד על הנתונים, או בספירה מלאה, או בנוסחה סגורה. (3) מספר של הביקורת (totals.json): חושב מחדש מהקבצים הגולמיים, ואם הוא מוצג ב-DUPLICATES.md §1, הערך שם זהה. חוק שנבדק מול הנתונים ונכשל לא נכנס. הוא מופיע בסעיף 5.

**הנתונים:** xlsx: 4558 רשומות; הקובץ הנגזר jspreadsheet_mapped.csv תואם ל-xlsx ב-4558/4558 רשומות (id, תאריך, Q..y, Abc). העמודות N_A, K, regime, z, colex_rank לקוחות מהקובץ הנגזר (חלוקה ל-R1..R9).

**ציטוטים:** 4,278 הציטוטים של השכבה המאומתת נקראו מחדש במאגרים לפי ref:path:line. 4,184 תאמו מילה במילה, אחרי הנרמול של המבקר עצמו (02_extract.py). 88 לא תאמו, ו-6 קבצים לא נמצאו. הפירוט ב-`raw/phase2_quote_verification.tsv`.

**הרצה חוזרת:** הרצה חוזרת של 02_extract.py של המבקר על הקורפוס (7,793 קבצים): strings_scanned.tsv זהה כקבוצת שורות (סדר השורות שונה בגלל ריבוי תהליכים); 71,905 מול 71,905 שורות; sha256 של השורות הממוינות b644bcda894490d5 מול b644bcda894490d5.

## 1. חוקים שאומתו (13)

| # | מזהה | החוק (בשם המשמעות במקור) | בסיס | מקור | מה נבדק | תגים |
|---|---|---|---|---|---|---|
| 1 | `MEA-9f9850ad` | חוק האיפוס A1 (≡AP1), כולל A1a/A1b | [נקבע] | `mor99:cd6db52faf:angel33/formal_map/SYSTEM_MAP_FORMAL.md:192` | מקור פורמלי, ללא סקריפט | [נקבע] |
| 2 | `MEA-f901c924` | חוק A1: שרשרת ההתפלגויות המצטברות / שליטה סטוכסטית (רשימת חוקים H1–H7, A1–A3) | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (cdf_chain) | F_(x_k)(v) ≥ F_(x_(k+1))(v) לכל v = 1..49 ולכל k = 1..5: מתקיים | [מחושב] MATCH |
| 3 | `MEA-41c01ba6` | חוק A2: שרשרת הממוצעים Q̄ < W̄ < … < Ȳ | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (mean_chain) | Q̄ < W̄ < E̅ < R̄ < T̄ < Ȳ: 5.68, 11.37, 17.04, 22.81, 28.61, 34.42. x_1 < … < x_6 ב-4557/4558 רשומות; חריגה: id 8316 (1983-04-19): [6, 12, 13, 31, 34, 33] | [מחושב] MATCH |
| 4 | `MEA-465c8e58` | חוק הדינמיקה D1 (≡DN1): s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω | [נקבע] | `mor99:cd6db52faf:angel33/formal_map/SYSTEM_MAP_FORMAL.md:207` | מקור פורמלי, ללא סקריפט | [נקבע] |
| 5 | `MEA-382899b3` | חוק D1 בטבלת חוקי הבעלים: "התקדמות הזמן" [הגדרה] | [הגדרה] | `Mor:Titi:branch_docs/Mor99/titi2/angel33/exports/angel33_package.zip :: angel33/laws_separation/LAWS_SEPARATION.md:63` | מקור פורמלי, ללא סקריפט | [הגדרה] |
| 6 | `MEA-cc968b07` | חוק D2 בטבלת חוקי הבעלים: משוואת המעבר של היום בשבוע | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (weekday_equation) | φ_n = מספר הימים mod 7 (ראשון = 0), h_n = t_(n+1) − t_n: φ_(n+1) ≡ φ_n + h_n (mod 7) ב-4557/4557 מעברים. זו זהות של חשבון ימים, ולכן ANALYTIC IDENTITY. אותה תוצאה בכל מוסכמת יום-אפס ובכל סימון אינדקס של h, כל עוד h הוא הפער בין שתי הרשומות. | [מחושב] ANALYTIC IDENTITY |
| 7 | `MEA-ffa057ed` | חוק D4 בטבלת חוקי הבעלים: סדר קפדני h_n ≥ 2 | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (strict_order_h_ge_2) | min h_n = 2; h_n ≥ 2 ב-4557/4557 מעברים | [מחושב] MATCH |
| 8 | `MEA-9b5721f4` | חוק M3: רכיב C, 1 ≤ C ≤ K | [נקבע] | `mor99:cd6db52faf:angel33/formal_map/SYSTEM_MAP_FORMAL.md:135` | 1 ≤ C ≤ K ב-4558/4558 רשומות (K מהקובץ הנגזר) | [נקבע] [מחושב] MATCH |
| 9 | `MEA-439575cb` | חוק M4 ברשימה "מזהה": z mod 7 = C−1, ΔC ≡ Δz | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (z_mod7) | z = colex_rank·K + (C − 1) ב-4558/4558 רשומות (הגדרת הקידוד). לכן z mod 7 = C − 1 ב-1749/1749 רשומות עם K = 7, ו-ΔC ≡ Δz (mod 7) ב-1748/1748 מעברים שם; בכל הקובץ רק 1966/4558. זהות של הקידוד כש-K = 7 (ANALYTIC IDENTITY), לא חוק דינמי. | [מחושב] ANALYTIC IDENTITY |
| 10 | `MEA-576a59fe` | חוק זמן Z1 (≡ZT1): משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (weekday_equation) | φ_n = מספר הימים mod 7 (ראשון = 0), h_n = t_(n+1) − t_n: φ_(n+1) ≡ φ_n + h_n (mod 7) ב-4557/4557 מעברים. זו זהות של חשבון ימים, ולכן ANALYTIC IDENTITY. אותה תוצאה בכל מוסכמת יום-אפס ובכל סימון אינדקס של h, כל עוד h הוא הפער בין שתי הרשומות. | [מחושב] ANALYTIC IDENTITY |
| 11 | `MEA-6846675d` | חוק זמן Z2 (≡ZT2): משבצות נומינליות | [נקבע] | `mor99:cd6db52faf:angel33/formal_map/SYSTEM_MAP_FORMAL.md:49` | מקור פורמלי, ללא סקריפט | [נקבע] |
| 12 | `MEA-54c6216b` | חוק Z2 ברשימה "מזהה": φ_{n+1} = (φ_n + h_{n+1}) mod 7 | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (weekday_equation) | φ_n = מספר הימים mod 7 (ראשון = 0), h_n = t_(n+1) − t_n: φ_(n+1) ≡ φ_n + h_n (mod 7) ב-4557/4557 מעברים. זו זהות של חשבון ימים, ולכן ANALYTIC IDENTITY. אותה תוצאה בכל מוסכמת יום-אפס ובכל סימון אינדקס של h, כל עוד h הוא הפער בין שתי הרשומות. | [מחושב] ANALYTIC IDENTITY |
| 13 | `MEA-0d27d610` | z mod 7 = C − 1 (חוק M4 ברשימה "מזהה") | [מחושב] | `scripts/build_phase2.py` → `raw/phase2_tests.json` (z_mod7) | z = colex_rank·K + (C − 1) ב-4558/4558 רשומות (הגדרת הקידוד). לכן z mod 7 = C − 1 ב-1749/1749 רשומות עם K = 7, ו-ΔC ≡ Δz (mod 7) ב-1748/1748 מעברים שם; בכל הקובץ רק 1966/4558. זהות של הקידוד כש-K = 7 (ANALYTIC IDENTITY), לא חוק דינמי. | [מחושב] ANALYTIC IDENTITY |

## 2. מספרים מתמטיים ונתונים שאומתו (11)

| # | מזהה | הטענה במקור | מה חושב | תגים |
|---|---|---|---|---|
| 1 | `MEA-6b399903` | עובדה A2: Σs = 31 | s_0 = x_1 − 1, s_k = x_(k+1) − x_k − 1, s_6 = 37 − x_6: Σs = 31 ב-1976/1976 רשומות עם N_A = 37 (זהות: 37 − 6 = 31) | [מחושב] ANALYTIC IDENTITY |
| 2 | `MEA-f7cc11ac` | אישור A3: ∣Q ∩ ℤ^8∣ = C(43,7) | מספר הווקטורים m ∈ ℤ^8, m ≥ 0, Σm = 36 (כוכבים ומחיצות) = C(43,7) = 32,224,114 | [מחושב] MATCH |
| 3 | `MEA-b52d42c0` | סתירה E4: C(13,6) מול C(14,6) | מנייה: שישיות עם Q > 23 = 3,003 = C(14,6); C(13,6) = 1,716 נשלל | [מחושב] MATCH |
| 4 | `MEA-82f7a916` | קבוצת בדיקות L1: מנייה של 32,224,114 נקודות | מספר הווקטורים m ∈ ℤ^8, m ≥ 0, Σm = 36 (כוכבים ומחיצות) = C(43,7) = 32,224,114 | [מחושב] MATCH |
| 5 | `MEA-40f01bff` | משטר S11 (המקטע האחרון, 1,749 רשומות, מ-2011-03-03) | רשומות מ-2011-03-03 והלאה: 1749 (ובקובץ הנגזר, regime = R9: 1749). 2011-03-03 הוא גבול המקטע, לא תאריך של רשומה: הרשומה הקודמת ב-2011-03-01, הראשונה במקטע ב-2011-03-05, האחרונה ב-2026-11-07 | [מחושב] MATCH |
| 6 | `MEA-caac583b` | חלון W328: 328 שורות (מזהים 3649–3976), 2024-01-02..2026-10-17, בתוך S11 | מזהים 3649–3976: 328 רשומות, 2024-01-02..2026-10-17, כולן בתוך S11 | [מחושב] MATCH |
| 7 | `MEA-17919f27` | D = 𝒟 = Δ × [7]: כל הזוגות (x,C), ∣D∣ = 16,273,488 | ∣Δ∣ · 7 = 16,273,488 | [מחושב] MATCH |
| 8 | `MEA-31e3485d` | Γ = Γ^pairs: קבוצת 1,748 זוגות המעבר שנצפו {(X_n, X_{n+1})} | זוגות עוקבים בתוך 1749 רשומות S11: 1748 | [מחושב] MATCH |
| 9 | `MEA-9cae10b5` | Δ = קבוצת השישיות הממוינות מתוך [37] (∣Δ∣ = 2,324,784), סימפלקס | מנייה מלאה של השישיות העולות מתוך [37]: 2,324,784; C(37,6) = 2,324,784 | [מחושב] MATCH |
| 10 | `MEA-d8f871a5` | Σ = סכום (Σx, Σs = 31) | s_0 = x_1 − 1, s_k = x_(k+1) − x_k − 1, s_6 = 37 − x_6: Σs = 31 ב-1976/1976 רשומות עם N_A = 37 (זהות: 37 − 6 = 31) | [מחושב] ANALYTIC IDENTITY |
| 11 | `MEA-31160cba` | 𝒟 = {(x,C)} = 𝒳 × [7], ∣𝒟∣ = 16,273,488 | ∣Δ∣ · 7 = 16,273,488 | [מחושב] MATCH |

## 3. מספרי הביקורת הקודמת ששוחזרו (85)

כולם חושבו מחדש מהקבצים הגולמיים. המקור החישובי של כל אחד: `raw/phase2_numbers.tsv`.

| # | מספר | שחזור |
|---|---|---|
| 1 | `strings_scanned_total = 71905` | חושב מחדש מהקבצים הגולמיים = 71905; מופיע זהה ב-DUPLICATES.md §1; הרצה חוזרת של 02_extract.py של המבקר על הקורפוס (7,793 קבצים): strings_scanned.tsv זהה כקבוצת שורות (סדר השורות שונה בגלל ריבוי תהליכים); 71,905 מול 71,905 שורות; sha256 של השורות הממוינות b644bcda894490d5 מול b644bcda894490d5 |
| 2 | `labels_scanned = 70019` | חושב מחדש מהקבצים הגולמיים = 70019; מופיע זהה ב-DUPLICATES.md §1; הרצה חוזרת של 02_extract.py של המבקר על הקורפוס (7,793 קבצים): strings_scanned.tsv זהה כקבוצת שורות (סדר השורות שונה בגלל ריבוי תהליכים); 71,905 מול 71,905 שורות; sha256 של השורות הממוינות b644bcda894490d5 מול b644bcda894490d5 |
| 3 | `tokens_scanned = 1886` | חושב מחדש מהקבצים הגולמיים = 1886; מופיע זהה ב-DUPLICATES.md §1; הרצה חוזרת של 02_extract.py של המבקר על הקורפוס (7,793 קבצים): strings_scanned.tsv זהה כקבוצת שורות (סדר השורות שונה בגלל ריבוי תהליכים); 71,905 מול 71,905 שורות; sha256 של השורות הממוינות b644bcda894490d5 מול b644bcda894490d5 |
| 4 | `strings_with_definitional_occurrence = 5884` | חושב מחדש מהקבצים הגולמיים = 5884; מופיע זהה ב-DUPLICATES.md §1 |
| 5 | `curated_strings = 98` | חושב מחדש מהקבצים הגולמיים = 98; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 6 | `curated_labels_by_multiplicity[2] = 3` | חושב מחדש מהקבצים הגולמיים = 3; מופיע זהה ב-DUPLICATES.md §1 |
| 7 | `curated_labels_by_multiplicity[3] = 5` | חושב מחדש מהקבצים הגולמיים = 5; מופיע זהה ב-DUPLICATES.md §1 |
| 8 | `curated_labels_by_multiplicity[4] = 9` | חושב מחדש מהקבצים הגולמיים = 9; מופיע זהה ב-DUPLICATES.md §1 |
| 9 | `curated_labels_by_multiplicity[5] = 2` | חושב מחדש מהקבצים הגולמיים = 2; מופיע זהה ב-DUPLICATES.md §1 |
| 10 | `curated_labels_by_multiplicity[6] = 5` | חושב מחדש מהקבצים הגולמיים = 5; מופיע זהה ב-DUPLICATES.md §1 |
| 11 | `curated_labels_by_multiplicity[7] = 2` | חושב מחדש מהקבצים הגולמיים = 2; מופיע זהה ב-DUPLICATES.md §1 |
| 12 | `curated_labels_by_multiplicity[8] = 4` | חושב מחדש מהקבצים הגולמיים = 4; מופיע זהה ב-DUPLICATES.md §1 |
| 13 | `curated_labels_by_multiplicity[9] = 3` | חושב מחדש מהקבצים הגולמיים = 3; מופיע זהה ב-DUPLICATES.md §1 |
| 14 | `curated_labels_by_multiplicity[10] = 2` | חושב מחדש מהקבצים הגולמיים = 2; מופיע זהה ב-DUPLICATES.md §1 |
| 15 | `curated_labels_by_multiplicity[11] = 1` | חושב מחדש מהקבצים הגולמיים = 1; מופיע זהה ב-DUPLICATES.md §1 |
| 16 | `curated_labels_by_multiplicity[13] = 1` | חושב מחדש מהקבצים הגולמיים = 1; מופיע זהה ב-DUPLICATES.md §1 |
| 17 | `curated_tokens_by_multiplicity[2] = 13` | חושב מחדש מהקבצים הגולמיים = 13; מופיע זהה ב-DUPLICATES.md §1 |
| 18 | `curated_tokens_by_multiplicity[3] = 4` | חושב מחדש מהקבצים הגולמיים = 4; מופיע זהה ב-DUPLICATES.md §1 |
| 19 | `curated_tokens_by_multiplicity[4] = 10` | חושב מחדש מהקבצים הגולמיים = 10; מופיע זהה ב-DUPLICATES.md §1 |
| 20 | `curated_tokens_by_multiplicity[5] = 7` | חושב מחדש מהקבצים הגולמיים = 7; מופיע זהה ב-DUPLICATES.md §1 |
| 21 | `curated_tokens_by_multiplicity[6] = 2` | חושב מחדש מהקבצים הגולמיים = 2; מופיע זהה ב-DUPLICATES.md §1 |
| 22 | `curated_tokens_by_multiplicity[7] = 3` | חושב מחדש מהקבצים הגולמיים = 3; מופיע זהה ב-DUPLICATES.md §1 |
| 23 | `curated_tokens_by_multiplicity[8] = 1` | חושב מחדש מהקבצים הגולמיים = 1; מופיע זהה ב-DUPLICATES.md §1 |
| 24 | `auto_labels_by_multiplicity_uncurated[2] = 522` | חושב מחדש מהקבצים הגולמיים = 522; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 25 | `auto_labels_by_multiplicity_uncurated[3] = 136` | חושב מחדש מהקבצים הגולמיים = 136; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 26 | `auto_labels_by_multiplicity_uncurated[4] = 79` | חושב מחדש מהקבצים הגולמיים = 79; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 27 | `auto_labels_by_multiplicity_uncurated[5] = 32` | חושב מחדש מהקבצים הגולמיים = 32; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 28 | `auto_labels_by_multiplicity_uncurated[6] = 26` | חושב מחדש מהקבצים הגולמיים = 26; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 29 | `auto_labels_by_multiplicity_uncurated[7] = 26` | חושב מחדש מהקבצים הגולמיים = 26; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 30 | `auto_labels_by_multiplicity_uncurated[8] = 18` | חושב מחדש מהקבצים הגולמיים = 18; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 31 | `auto_labels_by_multiplicity_uncurated[9] = 13` | חושב מחדש מהקבצים הגולמיים = 13; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 32 | `auto_labels_by_multiplicity_uncurated[10] = 13` | חושב מחדש מהקבצים הגולמיים = 13; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 33 | `auto_labels_by_multiplicity_uncurated[11] = 14` | חושב מחדש מהקבצים הגולמיים = 14; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 34 | `auto_labels_by_multiplicity_uncurated[12] = 10` | חושב מחדש מהקבצים הגולמיים = 10; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 35 | `auto_labels_by_multiplicity_uncurated[13] = 7` | חושב מחדש מהקבצים הגולמיים = 7; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 36 | `auto_labels_by_multiplicity_uncurated[14] = 8` | חושב מחדש מהקבצים הגולמיים = 8; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 37 | `auto_labels_by_multiplicity_uncurated[15] = 5` | חושב מחדש מהקבצים הגולמיים = 5; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 38 | `auto_labels_by_multiplicity_uncurated[16] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 39 | `auto_labels_by_multiplicity_uncurated[17] = 6` | חושב מחדש מהקבצים הגולמיים = 6; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 40 | `auto_labels_by_multiplicity_uncurated[21] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 41 | `auto_labels_by_multiplicity_uncurated[22] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 42 | `auto_labels_by_multiplicity_uncurated[24] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 43 | `auto_labels_by_multiplicity_uncurated[25] = 3` | חושב מחדש מהקבצים הגולמיים = 3; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 44 | `auto_labels_by_multiplicity_uncurated[26] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 45 | `auto_labels_by_multiplicity_uncurated[32] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 46 | `auto_labels_by_multiplicity_uncurated[33] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 47 | `auto_labels_by_multiplicity_uncurated[35] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 48 | `auto_labels_by_multiplicity_uncurated[38] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 49 | `auto_labels_by_multiplicity_uncurated[40] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 50 | `auto_labels_by_multiplicity_uncurated[44] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 51 | `auto_labels_by_multiplicity_uncurated[47] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 52 | `auto_labels_by_multiplicity_uncurated[48] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 53 | `auto_labels_by_multiplicity_uncurated[49] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 54 | `auto_labels_by_multiplicity_uncurated[50] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 55 | `auto_labels_by_multiplicity_uncurated[53] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 56 | `auto_labels_by_multiplicity_uncurated[54] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 57 | `auto_labels_by_multiplicity_uncurated[57] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 58 | `auto_labels_by_multiplicity_uncurated[59] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 59 | `auto_labels_by_multiplicity_uncurated[63] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 60 | `auto_labels_by_multiplicity_uncurated[65] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 61 | `auto_labels_by_multiplicity_uncurated[67] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 62 | `auto_labels_by_multiplicity_uncurated[78] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 63 | `auto_labels_by_multiplicity_uncurated[87] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 64 | `auto_labels_by_multiplicity_uncurated[96] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 65 | `auto_labels_by_multiplicity_uncurated[107] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 66 | `auto_labels_by_multiplicity_uncurated[110] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 67 | `auto_labels_with_ge2_uncurated = 950` | חושב מחדש מהקבצים הגולמיים = 950; מופיע זהה ב-DUPLICATES.md §1 |
| 68 | `auto_tokens_by_multiplicity_uncurated[2] = 37` | חושב מחדש מהקבצים הגולמיים = 37; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 69 | `auto_tokens_by_multiplicity_uncurated[3] = 10` | חושב מחדש מהקבצים הגולמיים = 10; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 70 | `auto_tokens_by_multiplicity_uncurated[4] = 6` | חושב מחדש מהקבצים הגולמיים = 6; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 71 | `auto_tokens_by_multiplicity_uncurated[5] = 9` | חושב מחדש מהקבצים הגולמיים = 9; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 72 | `auto_tokens_by_multiplicity_uncurated[6] = 5` | חושב מחדש מהקבצים הגולמיים = 5; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 73 | `auto_tokens_by_multiplicity_uncurated[7] = 7` | חושב מחדש מהקבצים הגולמיים = 7; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 74 | `auto_tokens_by_multiplicity_uncurated[8] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 75 | `auto_tokens_by_multiplicity_uncurated[9] = 3` | חושב מחדש מהקבצים הגולמיים = 3; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 76 | `auto_tokens_by_multiplicity_uncurated[11] = 3` | חושב מחדש מהקבצים הגולמיים = 3; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 77 | `auto_tokens_by_multiplicity_uncurated[12] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 78 | `auto_tokens_by_multiplicity_uncurated[13] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 79 | `auto_tokens_by_multiplicity_uncurated[14] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 80 | `auto_tokens_by_multiplicity_uncurated[15] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 81 | `auto_tokens_by_multiplicity_uncurated[17] = 2` | חושב מחדש מהקבצים הגולמיים = 2; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 82 | `auto_tokens_by_multiplicity_uncurated[22] = 1` | חושב מחדש מהקבצים הגולמיים = 1; לא מוצג ב-DUPLICATES.md §1 (רק ב-totals.json) |
| 83 | `auto_tokens_with_ge2_uncurated = 92` | חושב מחדש מהקבצים הגולמיים = 92; מופיע זהה ב-DUPLICATES.md §1 |
| 84 | `alias_groups_explicit = 94` | חושב מחדש מהקבצים הגולמיים = 94; מופיע זהה ב-DUPLICATES.md §1 |
| 85 | `alias_groups_curated_cross_label = 18` | חושב מחדש מהקבצים הגולמיים = 18; מופיע זהה ב-DUPLICATES.md §1 |

## 4. התנגשויות תווית והבדלים (לא סתירות)

את ההבדלים סיווגתי לפי חמשת התגים. סתירה אמיתית קיימת רק כשחמשת התגים זהים והערך שונה. בין הפריטים שנכללו לא נמצאה אף סתירה כזו.

- `MEA-9f9850ad` חוק האיפוס A1 (≡AP1), כולל A1a/A1b: [אובייקט]. אותו מזהה A1 מסמן גם A1.cdfchain: רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה
- `MEA-f901c924` חוק A1: שרשרת ההתפלגויות המצטברות / שליטה סטוכסטית (רשימת חוקים H1–H7, A1–A3): [אובייקט]. אותו מזהה A1 מסמן גם A1.reset: רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה
- `MEA-465c8e58` חוק הדינמיקה D1 (≡DN1): s_{n+1} = Γ(H_n, t_{n+1}) ∈ Ω: [אובייקט]. אותו מזהה D1 מסמן גם D1.time_law: רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה
- `MEA-382899b3` חוק D1 בטבלת חוקי הבעלים: "התקדמות הזמן" [הגדרה]: [אובייקט]. אותו מזהה D1 מסמן גם D1.dyn: רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה
- `MEA-cc968b07` חוק D2 בטבלת חוקי הבעלים: משוואת המעבר של היום בשבוע: [מוסכמה]. אותו אובייקט (aliases.tsv X1); ההבדל h_n מול h_(n+1) הוא סימון אינדקס של אותו פער, והבדיקה מתקיימת 4,557/4,557
- `MEA-576a59fe` חוק זמן Z1 (≡ZT1): משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n: [מוסכמה]. אותו אובייקט (aliases.tsv X1); ההבדל h_n מול h_(n+1) הוא סימון אינדקס של אותו פער, והבדיקה מתקיימת 4,557/4,557
- `MEA-6846675d` חוק זמן Z2 (≡ZT2): משבצות נומינליות: [אובייקט]. אותו מזהה Z2 מסמן גם Z2.phi: רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה
- `MEA-54c6216b` חוק Z2 ברשימה "מזהה": φ_{n+1} = (φ_n + h_{n+1}) mod 7: [אובייקט] [מוסכמה]. אותו מזהה Z2 מסמן גם Z2.slots: רשימות שונות במסמכים שונים, ולכן אובייקטים שונים (METHOD.md §4.5); התנגשות תווית, לא סתירה; אותו אובייקט (aliases.tsv X1); ההבדל h_n מול h_(n+1) הוא סימון אינדקס של אותו פער, והבדיקה מתקיימת 4,557/4,557

## 5. אי-דיוקים שזוהו

**חוקים שנבדקו מול הנתונים ונכשלו, ולכן לא נכללו:**

- `MEA-af9d7776` חוק M1: שרשרת וטווח החוק k ≤ x_k ≤ N_A−6+k: סתירה מול הנתונים: החוק נקרא 'שרשרת וטווח'. טווח k ≤ x_k ≤ N_A − 6 + k: 4558/4558 רשומות (N_A מהקובץ הנגזר). שרשרת x_1 < … < x_6: 4557/4558; חריגה: id 8316 (1983-04-19): [6, 12, 13, 31, 34, 33]
- `MEA-c6f47a01` חוק M4: C קובע את x בתוך הרשומה (C∉x / C ≤ x_4): סתירה מול הנתונים: C ∉ x נכשל ב-444/4558 רשומות, מהן 294/1749 עם K = 7. הנוסח C ≤ x_4 מתקיים ב-1749/1749 רשומות K = 7.

**חוקים שנכללו, אבל הם זהות של הקידוד או של חשבון הימים (ANALYTIC IDENTITY):** הטענה נכונה, אבל לא מוסיפה מידע על המערכת.

- `MEA-cc968b07` חוק D2 בטבלת חוקי הבעלים: משוואת המעבר של היום בשבוע
- `MEA-439575cb` חוק M4 ברשימה "מזהה": z mod 7 = C−1, ΔC ≡ Δz
- `MEA-576a59fe` חוק זמן Z1 (≡ZT1): משוואת היום בשבוע φ_{n+1} ≡ φ_n + h_n
- `MEA-54c6216b` חוק Z2 ברשימה "מזהה": φ_{n+1} = (φ_n + h_{n+1}) mod 7
- `MEA-0d27d610` z mod 7 = C − 1 (חוק M4 ברשימה "מזהה")

## 6. חוקים ואילוצים שלא נכללו, כי לא אומתו (9)

- `MEA-6cde1428` אילוץ נגזר D1 (D1.1–D1.6: תחום לפי מקום k ≤ x_k ≤ 31+k; D1–D11): אין תג [נקבע]/[הגדרה] בשורות המקור; אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-8b351d9f` G1: הדרה מלווה באילוץ גאומטרי: אין תג [נקבע]/[הגדרה] בשורות המקור (נמצא [מחושב]); אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-0da3de79` חוק G1 בטבלת חוקי הבעלים: שרשרת וטווח (חוק מספר 2): אין תג [נקבע]/[הגדרה] בשורות המקור (נמצא [מחושב]); אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-9acdc55a` חוק צעד L1: v_n = m_{n+1} − m_n ∈ A_7 (Σv=0): אין תג [נקבע]/[הגדרה] בשורות המקור; אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-8486b941` חוק M3 ברשימה "מזהה": המסגרת L1–L4 חלה, הסינון Θ: אין תג [נקבע]/[הגדרה] בשורות המקור; אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-83ee7063` חוק שימור S1 (≡SH1) בתוך {S1–S5} של 𝓢: אין תג [נקבע]/[הגדרה] בשורות המקור; אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-8a870152` חוק S1 = הביג׳קציה Ψ(x,C)=(Φ,j) (רשימת חוקים "מזהה"): אין תג [נקבע]/[הגדרה] בשורות המקור; אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-f3279d1b` חוק שימור S5 (≡SH5): r, N_A, K, Ω_r נשמרים בתוך משטר: אין תג [נקבע]/[הגדרה] בשורות המקור; אין בדיקה חישובית שכתבתי לחוק הזה
- `MEA-ca9787a0` חוק Z1 ברשימה "מזהה": d_{n+1} = θ_cal(d_n), שלישי/שבת: אין תג [נקבע]/[הגדרה] בשורות המקור (נמצא [מחושב]); אין בדיקה חישובית שכתבתי לחוק הזה

## 7. לא נמצא

- **הגדרות התוויות** חוק, אילוץ, אסימון ודטרמיניסטיות: ביקשת ציטוט מילולי מהקורפוס המתמטי. **לא נמצא.** ניסיון שליפה ב-2026-12-06 נחסם ברשת הסשן: en.wikipedia.org, encyclopediaofmath.org, mathworld.wolfram.com, ncatlab.org (proxy 403 / DNS). בקורפוס של המאגר אין ציטוט מילולי של הגדרה מספר/מאמר עבור המונח.
- **פריטים מהמלאי שלא נמצאו ב-29 הקבצים (20):** P157, P158, P159, P186, P187, P189, G5.2, G5.4, T2-18, T2-41, [אובייקט], [קידוד], [נורמה], [אוכלוסייה], [מוסכמה], מספר הסיביות של המפתח הנסתר מעל 519, סקאלת z בקובץ 63 מול colex, התנגשות הסימון Γ בין B017 ל-SMF §9, ספים E2..E7 בעלי 6 חריגות, token_occurrence_index.tsv (קובץ שהאלגוריתם מבקש).
- **דטרמיניסטיות:** אף שם משמעות לא נפתח במילה הזאת, גם אחרי כלל ההתאמה שאחרי נקודתיים. מספר הפריטים בתווית הזאת הוא 0.

## לא התבקש

- x_1 < … < x_6 ב-4557/4558 רשומות ב-xlsx; חריגה: id 8316 (1983-04-19): [6, 12, 13, 31, 34, 33]
- רשומות מ-2011-03-03 והלאה: 1749 (ובקובץ הנגזר, regime = R9: 1749). 2011-03-03 הוא גבול המקטע, לא תאריך של רשומה: הרשומה הקודמת ב-2011-03-01, הראשונה במקטע ב-2011-03-05, האחרונה ב-2026-11-07

## מגבלות

- העמודות N_A, K ו-regime לקוחות מ-`jspreadsheet_mapped.csv`, שמחולק ל-R1..R9. מסמכי החוקים כתובים לפי S1..S11 (זו ההתנגשות "9 מול 11 משטרים"). לכן בדיקות של M1, M3 ו-M4 שתלויות במשטר תקפות רק לפי החלוקה של הקובץ הנגזר.
- חוק [נקבע] או [הגדרה] נכלל בלי בדיקת נתונים כשלא כתבתי לו בדיקה. מה שאומת הוא שהמאגר מנסח אותו כך, עם התג. אין בכך אימות שהוא מתקיים בנתונים.
- הבסיס של כל חוק נקבע לפי התג שמופיע בשורות המקור המאומתות, ובשורת הכותרת של אותו חוק באותם קבצים. חוק בלי תג ובלי בדיקה שלי לא נכלל.
- בדיקת הסתירות מכסה שלושה דברים: בדיקות נתונים, קבוצות "אותו אובייקט" מ-aliases.tsv, והתנגשויות של אותו מזהה. היא לא סורקת את כל הקורפוס לניסוחים סותרים אחרים.

## פלט הבודק

```
LABELS.json: PASS
INVENTORY.tsv: PASS
REGISTRY.tsv: PASS
TRUTH.json: PASS
INVENTORY: 2372 required ids in schema, 2372 present → N in = N out
TRUTH: 2372 in, 2372 out → N in = N out
--- selftest: each mutation must be rejected ---
new label "משפט": REJECTED (ok)
one required id dropped: REJECTED (ok)
unknown id added: REJECTED (ok)
included law without law_basis: REJECTED (ok)
[מחושב] law without computational_source: REJECTED (ok)
[נקבע] law without formal_source: REJECTED (ok)
```
