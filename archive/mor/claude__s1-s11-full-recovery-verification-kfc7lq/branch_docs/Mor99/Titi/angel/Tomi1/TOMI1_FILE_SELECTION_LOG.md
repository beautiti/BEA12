# יומן הסריקה, הסינון והפסילה — Tomi1

## 1. היקף
- **ריפו Mor:** 26 ענפים מרוחקים. **ריפו Mor99:** 3 ענפים (claude/fervent-bell-fnpcy4 ו־pm8w4q באותו קומיט 5b384f1, ו־claude/three-agents-system-analysis-23x08h), ועוד Titi שנפתח בריצה הזו. סה"כ 29 ענפים שנחקרו, כל התאריכים (10.11–01.12.2026).
- **גישה:** קריאה בלבד (`git ls-tree`, `git show`, `git cat-file --batch`, `git log`). לא בוצע checkout, שינוי או commit בריפו Mor ו־Mor99.
- **מלאי:** `angel/inventory/` — ‏21,523 רשומות קובץ בכל הענפים, ‏2,769 blob ייחודיים.
- **הוצאו מראש** (פלטי סוכנים, לא רישומי המשתמשת): `three_agents_analysis_2026-11-22_to_2026-12-01/` ו־`tomi_agents_run2/` / `angel/`. נשארו **2,731 blob ייחודיים**.
- **קומיטים שלא נדחפו:** אינם נגישים בסשן — מגבלה.

## 2. שלב 1: סריקה מהירה של כל קובץ
- **שיטה:** לכל אחד מ־2,731 ה־blob: נתיב, ענף, גודל, ולקבצי טקסט (md, ‏txt, ‏py, ‏json, ‏tsv, ‏csv, ‏sh, ‏html, ‏log) — שתי השורות הלא־ריקות הראשונות. הטבלה המלאה: `computations/scan_unique_blobs.tsv`.
- **התפלגות סוגים:** ‏py 758, ‏txt 655, ‏json 469, ‏md 371, ‏tsv 95, ‏csv 76, ‏html 50, ‏sh 39, ‏pdf 32, ‏zip 31, ‏docx 19, אחרים.
- **קבצי zip (31):** נסרקו לפי רשימת הרשומות שבתוכם (`computations/scan_zip_entries.tsv`). מתוך `MOR_complete_export_all_scripts_and_outputs.zip` (1,077 רשומות) אותרו 74 הודעות המשתמשת (`user_messages/`), ו־7 מהן נקראו (ראו §4).
- **קבצי pdf, ‏docx, ‏xlsx, ‏png, ‏npz:** נסרקו לפי שם ונתיב בלבד. ה־pdf הם ייצוא של דוחות md שקיימים במאגר; ה־xlsx הוא קובץ הנתונים הגולמי, שה־csv זהה לו בכל 4,558 השורות ([U01] §1).

## 3. שלב 2: סינון ופסילה ראשוניים
| קבוצה | מספר משוער | סיבת הפסילה |
|---|---|---|
| תוצאות מכונה גולמיות (`*/results/*`, ‏`selftest*/`, ‏`validation/`, ‏`outputs/S11_subset150`, ‏`expected_logs`) | כ־1,400 | פלטי ריצה; התוכן שלהם מסוכם במסמכי הסינתזה המאומתים |
| סקריפטים (`*.py`, ‏`*.sh`) | 797 | קוד; נקרא רק כשהיה צורך לאמת מספר (לא היה צורך — הרצתי חישובים עצמאיים על הנתונים) |
| מסמכים בשפת הסטטיסטיקה וההסתברות | — | **לפי תוספת ההבהרה: לא נפתחו.** בהם: `analysis_scripts/full_4558/pasted_*` (מתאמים, רגרסיה, FFT, χ²), ‏`Full_Chronological_Lag_Autocorrelations_*`, ‏`research_mapping/reports/CLUSTERS.md` (HDBSCAN), ‏`investigation3/*` (ערבובים), ‏`exports/*` של v5 (Σ_N, תמורות), ‏`comparison_v6` |
| מסמכים שבוטלו או הוחלפו | — | `archive_superseded/`, ‏`spec_v2/`, ‏`spec_v3/`, ‏`branch2_protocol_review/` (מסומנים "בטל" בשורה הראשונה) |
| חומרי ביניים ועבודה | — | `domain_documentation_K7/work_in_progress/`, ‏`interim_report/`, ‏`registry/A1–A6` (זהים בבייט ל־agents_partial), ‏`domain_filter_documentation/` (סווג במאגר "תיעוד נגזר שנדחה") |
| יומני תהליך, צ'קליסטים, הנחיות לסוכנים | — | `*/LOG.md`, ‏`*/CHECKLIST.md`, ‏`*AGENT_INSTRUCTIONS.md`, ‏`BRIEF*.md`, ‏`*_confirm.md` — מתעדים תהליך, לא את המערכת |
| מיפויי ענפים | — | `branch_mapping_report/`, ‏`research_mapping/reports/branches/` — מיפוי של עבודה, לא של המערכת; התוכן המערכתי שלהם נאסף בסינתזות |

## 4. שלב 3: הקבצים שנקראו לעומק, ולמה דווקא הם
| # | קובץ (ריפו · ענף · קומיט) | היקף הקריאה | למה נבחר |
|---|---|---|---|
| 1 | `USER_BRIEF.md` (angel) | מלא | ההנחיה של המשתמשת, ההקשר הישיר |
| 2 | `unified_units/19_LAWS_TAXONOMY.md` · Mor · serene-meitner · 95715cf | מלא | המסמך המאוחר ביותר במאגר (01.12) שממיין את חוקי המערכת לפי סוג; מקור הניסוח של שלושת החוקים |
| 3 | `unified_units/18_SUMMARY_EPISTEMIC.md` · 811208d | מלא | המקור של טבלת ההעתקות שנשללו ושל ההמלצות 3א/3ב שבהנחיה — מילה במילה |
| 4 | `unified_units/01_POSITIVE_UNITS_v2.md` · c3aa0fd | §0–§13 וחלק ב (ב.1–ב.2); לא נספח א (205 שורות רישום, מכוסות בגוף) | הסינתזה החיובית המלאה ביותר: מאחדת את 00_MAP, ‏K7 (מאומת: 147 טענות, 0 שגיאות ערך), ‏MASTER משני הריפו, ‏step1749, ‏geometric_study, עם מזהי מקור לכל יחידה. קריאה שלו חוסכת קריאה כפולה של כ־30 מסמכי מקור. פריטים סטטיסטיים שבו (§7 מדדי Δz, §11 חקירה 3) לא תועדו |
| 5 | `unified_units/02_GAP_UNITS_v2.md` · c3aa0fd | §1–§3, §6–§9, ב.1 | מקור הפערים והסתירות שאיפסתי |
| 6 | `unified_units/08_T4_k13_EXACT_PROOF.md` · ba594f4 | מלא | כדי להכריע אם תעודת k = 13 תלויה במצב התחלה — הכרחי למשפט הצמצום |
| 7 | `SYSTEM_UNDERSTANDING.md` · Mor · statistical-order-file · 066769d | מלא | הבנת המערכת המאוחרת ביותר שנכתבה מהמקורות לפי סדר הקדימות של המשתמשת, כולל 11 העקרונות ו־6 נקודות מחלוקת |
| 8 | `SYSTEM_LAWS_READING.md` · 2bd2733 | מלא | קריאת המאגר דרך חוקי המערכת (ח1–ח8): שני הבלוקים, ℤ/7 על נשא אחד |
| 9 | `investigation8_time_element/REPORT.md` · Mor · youthful-lamport · cd9d540 | §1–§5 | **המסמך היחיד שעוסק בכל S1–S11:** טבלת המשטרים, סינון מול אינדקס, לוח הזמנים. פריטי "ביטים" לא תועדו |
| 10 | `system_model/coverage_ledger.tsv` · Mor · fix-dynamic-system-state · 6e02a9d | שורות U, ‏K, ‏S, ‏C, ‏B, ‏T, ‏X | פנקס ההגדרות של המשתמשת (חוזים 2026.1–2026.3, ‏C003 על הפערים) |
| 11 | `MOR_complete_export…zip` → user_messages 0002, 0004, 0006, 0019, 0029, 0032, 0033 · Mor · admiring-babbage | 500 התווים הראשונים של כל אחת | המילים של המשתמשת — המקור בעל הקדימות העליונה |
| 12 | `R1/data/stage2_colex_formal.csv` · Mor · R1-blind · 0df6227 | כל 4,558 השורות (בקוד) | קובץ הנתונים; sha256 תואם לציטוט במאגר; בסיס לכל החישובים שלי |
| 13 | `unified_units/06_transitions_full.csv` · be6f3f9 | עמודות date_n, ‏cls_n1 (בקוד) | תוויות הלוח העברי בגרסה B למעברי S11, כי ספריית לוח עברי אינה זמינה בסביבה |

## 5. קבצים מרכזיים שלא נקראו לעומק, ולמה
| קובץ | למה לא |
|---|---|
| `deterministic_system_map/00_MAP.md`, ‏`formal_system_mapping/00_MAPPING.md` (pm8w4q) | כל 621 השורות של 00_MAP נסרקו ושולבו ב־01_POSITIVE_UNITS_v2 עם הפניה לסעיף; קריאה כפולה לא מוסיפה |
| `domain_documentation_K7/01–05` | מאומתים ושולבו ב־01 v2 (מזהי M-B/M-O) |
| `master_synthesis/MASTER_SYNTHESIS.md` (שני הריפו), ‏`system_report/REPORT.md` (Mor99) | שולבו ב־01 v2 (§0–§12) |
| `system_model/SYSTEM_MODEL.md`, ‏`MY_SYSTEM_FOUNDATION…` | שולבו ב־01 v2 וב־SYSTEM_UNDERSTANDING |
| `s11_alphabet/*`, ‏`simplx/*`, ‏`system_identity/*`, ‏`geometric_study/*`, ‏`step1749_*` | המסקנות שלהם (VERDICTS, ‏FINAL_ANSWERS, תעודת P₁₂₈, ‏TOOL4) שולבו ב־01 v2 עם מזהי מקור |
| `id_component/*` (statistical-order-file) | נסקר בשורות הראשונות; התוכן על id mod q כוסה ב־18/19, ובחישוב שלי (A8) |
| `unified_units/10, 11, 12, 14, 15` (P1/P2/P3 מפורטים) | התוצאות שלהם מסוכמות ב־18 §1; את השלילות הרלוונטיות הרצתי מחדש על כל S1–S11 |
| `AGENT2_*`, ‏`R1/*`, ‏`examiner_*` | חבילות ביקורת וחישוב מחדש של חקירה 2; מכוסות ב־01 v2 §12 (שחזורים) |
| כל ה־md בתיקיות בשפת הסטטיסטיקה | לא נפתחו (תוספת ההבהרה) |

## 6. מסנני חיפוש ושאילתות שהופעלו
- סינון לפי סיומת ותיקייה על טבלת הסריקה (`awk` על `scan.tsv`).
- `grep -a -i -e hebrew -e cls` — איתור טבלת הלוח העברי.
- שאילתת קומיטים לכל ענף (`git log -1 --format='%ci %h'`) — לזיהוי המסמכים המאוחרים.
- `git log -1 -- <path>` — קומיט המקור של כל קובץ שמצוטט.
- `zipfile.namelist()` על כל 31 ה־zip; חיפוש `user_messages`.

## 7. ספירה
- **נסרקו:** 2,731 blob ייחודיים (כל הקבצים של שני הריפו בכל 29 הענפים, פרט לפלטי סוכנים), ועוד רשימות הרשומות של 31 קבצי zip.
- **נקראו לעומק:** 13 פריטים (10 מסמכים, 7 הודעות משתמשת כפריט אחד, ושני קובצי נתונים שנקראו בקוד).
