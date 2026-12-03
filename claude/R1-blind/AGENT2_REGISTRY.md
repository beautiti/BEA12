# יומן רישום: חבילות הסוכן השני

**קבצים שהתקבלו:** `examiner_package.zip` (74 קבצים) ו־`R1.tar.gz` (431 קבצים). סה״כ 505.

## 1. סיכום האימות

| בדיקה | תוצאה |
|---|---|
| שלמות ה־zip מול MANIFEST | 73/73 תקינים |
| שלמות ה־tar מול MANIFEST | 427/427 תקינים |
| ה־tar מול R1 שבענף | זהה בית מול בית (אותה טביעה 15cd7847…3b74). זו החבילה ששלחתי, לא עבודה חדשה |
| הרצה חוזרת של כל הצינור הסופי בעותק נפרד | יציאה 0. בדיקה צולבת 132/0, בודק דוח 0 שגיאות, כיסוי 112/112 |
| השוואת 21 קובצי התוצאות והדוח לפלט המקורי | 22/22 זהים בית מול בית |
| הרצה חוזרת של audit_checks.py | תוכן זהה (הבדל בסדר הדפסת אזהרת openpyxl בלבד) |
| T01–T19 בהרצה החוזרת מול פלטי הסוכן הראשון | 19/19 זהים |
| בדיקה עצמאית שלי, בקוד נפרד, לערכים מרכזיים | 15/15 תואמים (פירוט בסעיף 4) |

## 2. צ׳קליסט: examiner_package.zip

| ☑ | קובץ | מה יש בו |
|---|---|---|
| ☑ | `INDEX.md` | אינדקס החבילה: מבנה התיקיות final_pipeline ו־earlier_runs, והצהרה שהקבצים לא נערכו. |
| ☑ | `MANIFEST.sha256` | טביעות sha256 ל־73 קבצים. בדיקה: 73/73 תקינים. |
| ☑ | `earlier_runs/audit_checks.py` | בדיקות עצמאיות (קורא נתונים משלו): הערכים השנויים במחלוקת, מוביוס, דירוג דואלי, זהויות ACF. |
| ☑ | `earlier_runs/audit_checks_output.txt` | פלט audit_checks: נפח 1,232,644.0014, ‏C(14,6)=3,003, ‏std 24.47, ‏log2, מוביוס 50/0 סטיות, דואל 4 מול 2,324,784, ‏ρ₁=0.036. הורץ מחדש: תוכן זהה. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T01.txt` | הרצה חוזרת של סקריפט T01 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T02.txt` | הרצה חוזרת של סקריפט T02 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T03.txt` | הרצה חוזרת של סקריפט T03 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T04.txt` | הרצה חוזרת של סקריפט T04 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T05.txt` | הרצה חוזרת של סקריפט T05 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T06.txt` | הרצה חוזרת של סקריפט T06 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T07.txt` | הרצה חוזרת של סקריפט T07 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T08.txt` | הרצה חוזרת של סקריפט T08 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T09.txt` | הרצה חוזרת של סקריפט T09 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T10.txt` | הרצה חוזרת של סקריפט T10 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T11.txt` | הרצה חוזרת של סקריפט T11 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T12.txt` | הרצה חוזרת של סקריפט T12 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T13.txt` | הרצה חוזרת של סקריפט T13 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T14.txt` | הרצה חוזרת של סקריפט T14 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T15.txt` | הרצה חוזרת של סקריפט T15 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T16.txt` | הרצה חוזרת של סקריפט T16 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T17.txt` | הרצה חוזרת של סקריפט T17 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T18.txt` | הרצה חוזרת של סקריפט T18 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/blind_agent_scripts_rerun_outputs/T19.txt` | הרצה חוזרת של סקריפט T19 של הסוכן העיוור הראשון. זהה בית מול בית לפלט המקורי. |
| ☑ | `earlier_runs/first_pipeline_scripts/c1_space.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/c2_sample.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/c3_structure.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/c4_info.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/c5_derived.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/check_report.py` | גרסה ראשונה, שונה מהסופית ב־19 שורות (הוחלפה). |
| ☑ | `earlier_runs/first_pipeline_scripts/crosscheck.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/make_all.sh` | גרסה ראשונה, שונה מהסופית ב־69 שורות (הוחלפה). |
| ☑ | `earlier_runs/first_pipeline_scripts/render.py` | גרסה ראשונה, שונה מהסופית ב־153 שורות (הוחלפה). |
| ☑ | `earlier_runs/first_pipeline_scripts/stage0_core.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/first_pipeline_scripts/xcommon.py` | גרסה ראשונה: זהה בית מול בית לגרסה הסופית. |
| ☑ | `earlier_runs/stage0_core_output.txt` | הרצה ראשונה של שלב 0 (פורמט תאריך, הגדרת S11, ליבת Δ). זהה בית מול בית לגרסה הסופית. |
| ☑ | `final_pipeline/CHECKLIST.md` | צ׳קליסט של 112 דרישות (T01–T19 וכל טענה בממצאים), לפי משפחות F0–F13, עם סטטוס לכל פריט. |
| ☑ | `final_pipeline/README.md` | תיאור הצינור: קלטים, תפקיד כל סקריפט, פלטים, הוראת הרצה. |
| ☑ | `final_pipeline/REPORT_corrected_research.md` | הדוח הסופי (958 שורות, סעיפים 00–21): כל ערך עם תגית סוג ומקור, אימות טענה אחר טענה, טעויות ותיקונים, תמונה מאוחדת. |
| ☑ | `final_pipeline/inputs/structural_breaks_REPORT.md` | עותק של הדוח שלי על תלות השברים בהנחה האחידה (קלט לסעיף 17, עם ביקורת R1–R4 עליו). |
| ☑ | `final_pipeline/results/S11_G_S_per_row.csv` | וקטורי G ו־S לכל אחת מ־1,749 שורות S11. |
| ☑ | `final_pipeline/results/c1.json` | ערכי סעיפים 01–06: מרחב, מסננים, ספירות על D, אופרטור מרווחים, מטריצת ספירות, חסמים. |
| ☑ | `final_pipeline/results/c1_output.txt` | פלט מודפס של c1_space.py. |
| ☑ | `final_pipeline/results/c2.json` | ערכי סעיפים 07, 08, 10, 13: העברה, שוליים, מעברים (50 ספרות), מטריצות וערכים סינגולריים מאושרים. |
| ☑ | `final_pipeline/results/c2_output.txt` | פלט מודפס של c2_sample.py. |
| ☑ | `final_pipeline/results/c3.json` | ערכי סעיפים 09, 11, 14, 15, 16: ביג׳קציה, סימטריה ו־Aut, סריג ומוביוס, קשיחות, הפרעות. |
| ☑ | `final_pipeline/results/c3_output.txt` | פלט מודפס של c3_structure.py. |
| ☑ | `final_pipeline/results/c4.json` | אורכי קוד (log2) ב־50 ספרות. |
| ☑ | `final_pipeline/results/c4_output.txt` | פלט מודפס של c4_info.py. |
| ☑ | `final_pipeline/results/c5.json` | ספירות בנוסחה סגורה (E2, ‏E3, ‏E6, ‏E7) שמאמתות את הספירות המלאות. |
| ☑ | `final_pipeline/results/c5_output.txt` | פלט מודפס של c5_derived.py. |
| ☑ | `final_pipeline/results/c6.json` | פריטי סבב שני: סוגי תאים, קפיצות מזהים, הוכחת תאריכים, קידוד כל הקובץ, טבלת כפל, מינימום לפי מקטע. |
| ☑ | `final_pipeline/results/c6_output.txt` | פלט מודפס של c6_completion.py. |
| ☑ | `final_pipeline/results/c7.json` | פסיקה לכל טענה בממצאים: 227 מספריות (211 תואם, 14 לא תואם, 2 במוסכמה חלופית), 35 מילוליות. |
| ☑ | `final_pipeline/results/c7_output.txt` | פלט מודפס של c7_claims.py, עם רשימת 14 הטענות שלא תואמות. |
| ☑ | `final_pipeline/results/crosscheck.json` | השוואה צולבת מול T01–T19: ‏132 בדיקות, 0 אי־התאמות. |
| ☑ | `final_pipeline/results/cx.json` | סיכום ההשוואה הצולבת כערכי מקור. |
| ☑ | `final_pipeline/results/report_marked.md` | הדוח עם סימוני מקור לכל ערך, כפי שהבודק האוטומטי קורא אותו. |
| ☑ | `final_pipeline/results/sources.json` | מקור לכל ערך בדוח: 767 ערכים, עם סוג (EMP/ENUM/PROOF/DEF) ושיטה. |
| ☑ | `final_pipeline/results/stage0_core.json` | ערכי שלב 0: פורמט תאריך, S11 בלי מודל, ‏|Δ|, סימפלקס, נפח, חסמים. |
| ☑ | `final_pipeline/results/stage0_core_output.txt` | פלט מודפס של stage0_core.py. |
| ☑ | `final_pipeline/scripts/c1_space.py` | סעיפים 01–06. |
| ☑ | `final_pipeline/scripts/c2_sample.py` | סעיפים 07, 08, 10, 13, כולל ספקטרום מדויק וערכים סינגולריים בבידוד שורשים. |
| ☑ | `final_pipeline/scripts/c3_structure.py` | סעיפים 09, 11, 14, 15, 16, כולל הוכחת Aut טריוויאלית בעידון צבעים. |
| ☑ | `final_pipeline/scripts/c4_info.py` | סעיף 12: אורכי קוד. |
| ☑ | `final_pipeline/scripts/c5_derived.py` | ספירות בנוסחאות סגורות. |
| ☑ | `final_pipeline/scripts/c6_completion.py` | פריטי השלמה בסבב השני. |
| ☑ | `final_pipeline/scripts/c7_claims.py` | פסיקה אוטומטית לכל טענה בממצאים מול הערכים שחושבו. |
| ☑ | `final_pipeline/scripts/check_coverage.py` | בודק כיסוי: כל פריט בצ׳קליסט ממופה לראיה בדוח. |
| ☑ | `final_pipeline/scripts/check_report.py` | בודק דוח: ערכים, ציטוטים מילוליים, אין מספר בלי מקור, 37 אילוצי עקביות. |
| ☑ | `final_pipeline/scripts/crosscheck.py` | מיזוג תוצאות ל־sources.json והשוואה מול T01–T19. |
| ☑ | `final_pipeline/scripts/make_all.sh` | מריץ את כל הצינור לפי הסדר, ועוצר על כל סתירה. |
| ☑ | `final_pipeline/scripts/render.py` | מפיק את הדוח מ־sources.json בלבד. |
| ☑ | `final_pipeline/scripts/stage0_core.py` | שלב 0: הוכחת פורמט התאריך, הגדרת S11, ליבת Δ. |
| ☑ | `final_pipeline/scripts/xcommon.py` | פונקציות משותפות: קורא נתונים, הגדרת S11 בלי מודל, חשבון מדויק (שברים, Decimal 130 ספרות), rank, ‏G, ‏S. |

## 3. צ׳קליסט: R1.tar.gz

כל הקבצים זהים בית מול בית לתיקייה `R1/` בענף, ותקינים מול MANIFEST.

| ☑ | קובץ | מה יש בו |
|---|---|---|
| ☑ | `R1/AGENT_INSTRUCTIONS.md` | ההנחיות ורשימת 213 הבדיקות שאישרת |
| ☑ | `R1/data/jspreadsheet.xlsx` | הקובץ הגולמי, 4,558 שורות |
| ☑ | `R1/data/stage2_colex_formal.csv` | קובץ המבניות: מקטע, ‏N_A, ‏K, ‏rank ו־z לכל שורה |
| ☑ | `R1/run_all.sh` | פקודה לכל בדיקה |
| ☑ | `R1/MANIFEST.sha256` | טביעות |
| ☑ | `R1/tests/01.1.py` + `R1/outputs/01.1.txt` | להגדיר את Simplex_Space_Delta (S11).. פלט: Delta = strictly increasing 6-subsets of {1..37} |
| ☑ | `R1/tests/01.10.py` + `R1/outputs/01.10.txt` | לחשב את Dataset_Row_Counts: S11_Segment.. פלט: S11 rows = 1749 ; dates 2011-03-05 .. 2026-11-07 ; ids 2234 .. 3982 |
| ☑ | `R1/tests/01.11.py` + `R1/outputs/01.11.txt` | לחשב את Dataset_Row_Counts: Active_328_Window.. פלט: rows = 328 ; dates 2024-01-02 .. 2026-10-17 |
| ☑ | `R1/tests/01.2.py` + `R1/outputs/01.2.txt` | לחשב את ¦Delta¦.. פלט: ¦Delta¦ = 2324784 |
| ☑ | `R1/tests/01.3.py` + `R1/outputs/01.3.txt` | להגדיר את Control_Layer_K (S11).. פלט: K_set = {1..7} |
| ☑ | `R1/tests/01.4.py` + `R1/outputs/01.4.txt` | לחשב את ¦K¦.. פלט: ¦K¦ = 7 ; distinct Abc observed in S11 = 7 |
| ☑ | `R1/tests/01.5.py` + `R1/outputs/01.5.txt` | להגדיר את Global_Phase_Space_D (S11).. פלט: D = Delta(37,6) x {1..7} |
| ☑ | `R1/tests/01.6.py` + `R1/outputs/01.6.txt` | לחשב את ¦D¦.. פלט: ¦D¦ = 16273488 |
| ☑ | `R1/tests/01.7.py` + `R1/outputs/01.7.txt` | לחשב את Continuous_Simplex_Volume_Vol(Delta).. פלט: Vol(Delta) = 37^6/720 = 3563508.901389 |
| ☑ | `R1/tests/01.8.py` + `R1/outputs/01.8.txt` | לחשב את Segment_Parameter_Vector_N_A עבור S1 עד S11.. פלט: N_A vector (S1..S11) = [39, 36, 39, 40, 42, 45, 49, 45, 34, 37, 37] |
| ☑ | `R1/tests/01.9.py` + `R1/outputs/01.9.txt` | לחשב את Dataset_Row_Counts: Total_1968_2026.. פלט: Total rows 1968-2026 = 4558 |
| ☑ | `R1/tests/02.1.py` + `R1/outputs/02.1.txt` | לנסח את Phi_Axiomatic(x, Abc; N_A, K): תנאי הסדר, תנאי הגבולות, תחום הבקרה, ותנאים על וקטורי המרווחים והסלאק.. פלט: Phi_Axiomatic passes on 1749 / 1749 |
| ☑ | `R1/tests/02.2.py` + `R1/outputs/02.2.txt` | לנסח את E1: ייחודיות (x, Abc), ולספור כפילויות ב־S11.. פלט: E1 duplicates in S11 = 0 |
| ☑ | `R1/tests/02.3.py` + `R1/outputs/02.3.txt` | לזהות ולנסח את E2: יחס בין Abc לבין הקואורדינטות המאוחרות.. פלט: S11 rows satisfying E2: 1749 of 1749 |
| ☑ | `R1/tests/02.4.py` + `R1/outputs/02.4.txt` | לזהות ולנסח את E3: מיקום Abc בווקטור הממוין של שבעת הערכים, ולמצוא תנאי שקול לו.. פלט: E3: #{x_k < Abc} <= 3  <=>  Abc <= R |
| ☑ | `R1/tests/02.5.py` + `R1/outputs/02.5.txt` | לזהות ולנסח את E4: חסם על Q.. פלט: E4: Q <= 24 |
| ☑ | `R1/tests/02.6.py` + `R1/outputs/02.6.txt` | לזהות ולנסח את E5: חסם על y.. פלט: E5: y >= 11 |
| ☑ | `R1/tests/02.7.py` + `R1/outputs/02.7.txt` | לזהות ולנסח את E6: אורך מקסימלי של רצף מספרים עוקבים.. פלט: E6: maxrun(x) <= 5 |
| ☑ | `R1/tests/02.8.py` + `R1/outputs/02.8.txt` | לזהות ולנסח את E7: חסמי סכום השורה.. פלט: E7: 39 <= Q+W+E+R+T+y <= 187 |
| ☑ | `R1/tests/02.9.py` + `R1/outputs/02.9.txt` | לנסח את Phi_Total.. פלט: Phi_Total = 1 on 1749 rows |
| ☑ | `R1/tests/03.1.py` + `R1/outputs/03.1.txt` | לחשב את Total_Unfiltered_Simplex_Tuples ¦Delta¦ (ספירה ואחוז).. פלט: ¦Delta¦ (no filter): passed = 2324784 of 2324784 ; share = 100.000000% ; rejected = 0 |
| ☑ | `R1/tests/03.10.py` + `R1/outputs/03.10.txt` | לחשב את Effective_Legal_Phase_Space ¦D_eff(E2..E7)¦: ספירה, אחוז, נדחים.. פלט: Effective_Legal_Phase_Space ¦D_eff(E2..E7)¦: passed = 16242723 of 16273488 ; share = 99.810950% ; rejected = 30765 |
| ☑ | `R1/tests/03.11.py` + `R1/outputs/03.11.txt` | לחשב את Empirical_S11_Sample_Ratio (n_S11 / ¦D¦), כשבר וכאחוז.. פלט: ratio = 1749/16273488 = 53/493136 = 1.0747542260e-04 = 0.01074754% |
| ☑ | `R1/tests/03.12.py` + `R1/outputs/03.12.txt` | לחשב את Empirical_S11_Effective_Ratio (n_S11 / ¦D_eff¦), כשבר וכאחוז.. פלט: ratio = 1749/16242723 = 583/5414241 = 1.0767898954e-04 = 0.01076790% |
| ☑ | `R1/tests/03.2.py` + `R1/outputs/03.2.txt` | לחשב את Total_Unfiltered_Phase_States ¦D¦ (ספירה ואחוז).. פלט: ¦D¦ (no filter): passed = 16273488 of 16273488 ; share = 100.000000% ; rejected = 0 |
| ☑ | `R1/tests/03.3.py` + `R1/outputs/03.3.txt` | לחשב את Pass_E4 על D: עוברים, אחוז, נדחים.. פלט: Pass_E4 on D: passed = 16261476 of 16273488 ; share = 99.926187% ; rejected = 12012 |
| ☑ | `R1/tests/03.4.py` + `R1/outputs/03.4.txt` | לחשב את Pass_E5 על D: עוברים, אחוז, נדחים.. פלט: Pass_E5 on D: passed = 16272018 of 16273488 ; share = 99.990967% ; rejected = 1470 |
| ☑ | `R1/tests/03.5.py` + `R1/outputs/03.5.txt` | לחשב את Pass_E6 על D: עוברים, אחוז, נדחים.. פלט: Pass_E6 on D: passed = 16273264 of 16273488 ; share = 99.998624% ; rejected = 224 |
| ☑ | `R1/tests/03.6.py` + `R1/outputs/03.6.txt` | לחשב את Pass_E7 על D: עוברים, אחוז, נדחים.. פלט: Pass_E7 on D: passed = 16259292 of 16273488 ; share = 99.912766% ; rejected = 14196 |
| ☑ | `R1/tests/03.7.py` + `R1/outputs/03.7.txt` | לחשב את Pass_E2 על D: עוברים, אחוז, נדחים.. פלט: Pass_E2 on D: passed = 16272844 of 16273488 ; share = 99.996043% ; rejected = 644 |
| ☑ | `R1/tests/03.8.py` + `R1/outputs/03.8.txt` | לחשב את Pass_E3 על D: עוברים, אחוז, נדחים.. פלט: Pass_E3 on D: passed = 16263286 of 16273488 ; share = 99.937309% ; rejected = 10202 |
| ☑ | `R1/tests/03.9.py` + `R1/outputs/03.9.txt` | לחשב את Valid_Simplex_Tuples ¦Delta_eff(E4..E7)¦: ספירה, אחוז, נדחים.. פלט: as states (x K): 16251977 of 16273488 |
| ☑ | `R1/tests/04.1.py` + `R1/outputs/04.1.txt` | לבנות את Linear_Gap_Operator_Matrix A_gap.. פלט: max ¦A_gap x + b_gap - G¦ = 0 |
| ☑ | `R1/tests/04.10.py` + `R1/outputs/04.10.txt` | למצוא את Internal_Span_Identity ולאמת אותה.. פלט: exceptions (gap form): 0 ; exceptions (slack form): 0 ; rows: 1749 |
| ☑ | `R1/tests/04.2.py` + `R1/outputs/04.2.txt` | לחשב את Rank(A_gap).. פלט: Rank(A_gap) = 6 (shape 7x6) |
| ☑ | `R1/tests/04.3.py` + `R1/outputs/04.3.txt` | לחשב את Nullspace_Left_Vector.. פלט: Nullspace_Left_Vector = 1_7 = (1,1,1,1,1,1,1) |
| ☑ | `R1/tests/04.4.py` + `R1/outputs/04.4.txt` | לבנות את Affine_Offset_Vectors: b_gap.. פלט: b_gap = [ 0  0  0  0  0  0 38]   (N_A+1 = 38 in the last entry) |
| ☑ | `R1/tests/04.5.py` + `R1/outputs/04.5.txt` | לבנות את Affine_Offset_Vectors: b_slack.. פלט: b_slack = [-1 -1 -1 -1 -1 -1 37] |
| ☑ | `R1/tests/04.6.py` + `R1/outputs/04.6.txt` | להגדיר את הטרנספורמציה G.. פלט: example first S11 row x = [ 2 17 19 21 26 31] -> G = [ 2 15  2  2  5  5  7] |
| ☑ | `R1/tests/04.7.py` + `R1/outputs/04.7.txt` | להגדיר את הטרנספורמציה S.. פלט: example first S11 row x = [ 2 17 19 21 26 31] -> S = [ 1 14  1  1  4  4  6] |
| ☑ | `R1/tests/04.8.py` + `R1/outputs/04.8.txt` | לחשב את הזהות הטלסקופית 1_7^T @ G ולאמת אותה על כל שורות S11 (מספר חריגים).. פלט: S11 rows: 1749 ; values of 1^T G: [38] ; exceptions: 0 |
| ☑ | `R1/tests/04.9.py` + `R1/outputs/04.9.txt` | לחשב את הזהות הטלסקופית 1_7^T @ S ולאמת אותה על כל שורות S11 (מספר חריגים).. פלט: S11 rows: 1749 ; values of 1^T S: [31] ; exceptions: 0 |
| ☑ | `R1/tests/05.1.py` + `R1/outputs/05.1.txt` | לגזור את נוסחת E_supp[k, v-1].. פלט: formula == enumeration: True |
| ☑ | `R1/tests/05.2.py` + `R1/outputs/05.2.txt` | לחשב את Row_Sums(E_supp).. פלט: Row sums = [2324784, 2324784, 2324784, 2324784, 2324784, 2324784] ; C(N_A,6) = 2324784 |
| ☑ | `R1/tests/05.3.py` + `R1/outputs/05.3.txt` | לחשב את Col_Sums(E_supp), ולזהות את הביטוי הקומבינטורי שלהם.. פלט: Col sums = [376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 376992, 3769 |
| ☑ | `R1/tests/05.4.py` + `R1/outputs/05.4.txt` | לחשב את Exact_Matrix_E_supp במלואה.. פלט: k=1: [376992, 324632, 278256, 237336, 201376, 169911, 142506, 118755, 98280, 80730, 65780, 53130, 42504, 33649, 26334, 20349, 15504, 11628, 8568, 6188, 4368, 30 |
| ☑ | `R1/tests/06.1.py` + `R1/outputs/06.1.txt` | לחשב את Theoretical_Coordinate_Bounds_Vector_Min.. פלט: min x_k = k :  [1, 2, 3, 4, 5, 6] |
| ☑ | `R1/tests/06.2.py` + `R1/outputs/06.2.txt` | לחשב את Theoretical_Coordinate_Bounds_Vector_Max.. פלט: max x_k = N_A - 6 + k :  [32, 33, 34, 35, 36, 37] |
| ☑ | `R1/tests/06.3.py` + `R1/outputs/06.3.txt` | לחשב את Theoretical_Row_Sum_Bounds.. פלט: min sum = 1+..+6 = 21 ; max sum = (N_A-5)+..+N_A = 207 |
| ☑ | `R1/tests/06.4.py` + `R1/outputs/06.4.txt` | לחשב את Empirical_S11_Coordinate_Min.. פלט: Empirical S11 coordinate min (Q..y): [1, 2, 3, 4, 7, 11] ; Abc min: 1 |
| ☑ | `R1/tests/06.5.py` + `R1/outputs/06.5.txt` | לחשב את Empirical_S11_Coordinate_Max.. פלט: Empirical S11 coordinate max (Q..y): [24, 32, 34, 35, 36, 37] ; Abc max: 7 |
| ☑ | `R1/tests/06.6.py` + `R1/outputs/06.6.txt` | לחשב את Empirical_S11_Row_Sum_Bounds, ממוצע וסטיית תקן.. פלט: row sum: min 39  max 187  mean 114.141224  std(ddof=0) 24.468345  std(ddof=1) 24.475343 |
| ☑ | `R1/tests/06.7.py` + `R1/outputs/06.7.txt` | Counterfactual: לחשב את States_in_Delta_violating_E4 (ששיות ומצבים), עם נוסחה סגורה.. פלט: states = 1716 * K(7) = 12012 |
| ☑ | `R1/tests/06.8.py` + `R1/outputs/06.8.txt` | Counterfactual: לחשב את States_in_Delta_violating_E5 (ששיות ומצבים), עם נוסחה סגורה.. פלט: states = 210 * K(7) = 1470 |
| ☑ | `R1/tests/06.9.py` + `R1/outputs/06.9.txt` | לחשב את Observed_Counterexamples_in_S11 לכל מסנן אמפירי (מספר שורות וערך קיצון).. פלט: E3 position > 3: rows 0 ; extreme max position = 3 |
| ☑ | `R1/tests/07.1.py` + `R1/outputs/07.1.txt` | Halves_Split H1: sum(G), sum(S), z_mean, z_std, sum_mean.. פלט: rank_mean = 1148831.861714 |
| ☑ | `R1/tests/07.2.py` + `R1/outputs/07.2.txt` | Halves_Split H2: אותם מדדים.. פלט: rank_mean = 1184299.745995 |
| ☑ | `R1/tests/07.3.py` + `R1/outputs/07.3.txt` | Parity_Split Even_Idx: אותם מדדים.. פלט: rank_mean = 1160508.354286 |
| ☑ | `R1/tests/07.4.py` + `R1/outputs/07.4.txt` | Parity_Split Odd_Idx: אותם מדדים.. פלט: rank_mean = 1172609.893593 |
| ☑ | `R1/tests/07.5.py` + `R1/outputs/07.5.txt` | Thirds_Split T1: אותם מדדים.. פלט: rank_mean = 1169247.380789 |
| ☑ | `R1/tests/07.6.py` + `R1/outputs/07.6.txt` | Thirds_Split T2: אותם מדדים.. פלט: rank_mean = 1143496.349914 |
| ☑ | `R1/tests/07.7.py` + `R1/outputs/07.7.txt` | Thirds_Split T3: אותם מדדים.. פלט: rank_mean = 1186923.262436 |
| ☑ | `R1/tests/08.1.py` + `R1/outputs/08.1.txt` | לחשב את Mean_Vector_Empirical.. פלט: mean(Q..y) = [5.480274, 10.923385, 16.307604, 21.655232, 27.150943, 32.623785] ; mean(Abc) = 4.017153 |
| ☑ | `R1/tests/08.2.py` + `R1/outputs/08.2.txt` | לגזור את Mean_Vector_Theoretical.. פלט: enumeration mean of Delta: [5.428571, 10.857143, 16.285714, 21.714286, 27.142857, 32.571429] |
| ☑ | `R1/tests/08.3.py` + `R1/outputs/08.3.txt` | לחשב את Std_Vector_Empirical.. פלט: std ddof=0 (Q..y) = [4.361624, 5.59045, 6.178242, 6.001005, 5.458411, 4.19333] ; Abc 1.986156 |
| ☑ | `R1/tests/08.4.py` + `R1/outputs/08.4.txt` | לחשב את Interval_Mean_Vector_G.. פלט: mean(g1..g7) = [5.480274, 5.44311, 5.38422, 5.347627, 5.495712, 5.472842, 5.376215] ; theoretical (N_A+1)/7 = 5.428571 |
| ☑ | `R1/tests/08.5.py` + `R1/outputs/08.5.txt` | לחשב את Order_2_Cells (Q, W): תאים תפוסים מתוך האפשרי, אחוז, תדירות התא המקסימלית.. פלט: occupied = 262 ; possible = 528 ; share = 49.621212% ; max cell frequency = 55 at (1, 3) |
| ☑ | `R1/tests/08.6.py` + `R1/outputs/08.6.txt` | לחשב את Order_3_Cells (Q, W, E): תאים תפוסים מתוך האפשרי, אחוז, תדירות התא המקסימלית.. פלט: occupied = 1102 ; possible = 5984 ; share = 18.415775% ; max cell frequency = 10 at (1, 3, 4) |
| ☑ | `R1/tests/09.1.py` + `R1/outputs/09.1.txt` | לבנות את Forward_Colex_Map: rank(x).. פלט: S11: agreement with csv rank column on 1749 of 1749 rows |
| ☑ | `R1/tests/09.2.py` + `R1/outputs/09.2.txt` | לבנות את Forward_Colex_Map: z(x, Abc).. פלט: S11: agreement with csv z column on 1749 of 1749 rows |
| ☑ | `R1/tests/09.3.py` + `R1/outputs/09.3.txt` | לבנות את Inverse_Unranking_Map: rank מתוך z.. פלט: S11: errors 0 (max abs) |
| ☑ | `R1/tests/09.4.py` + `R1/outputs/09.4.txt` | לבנות את Inverse_Unranking_Map: Abc מתוך z.. פלט: S11: max abs error 0 |
| ☑ | `R1/tests/09.5.py` + `R1/outputs/09.5.txt` | לבנות את Inverse_Unranking_Map: x_k מתוך השארית.. פלט: S11 rows: max abs coordinate error of unrank(rank) = 0 |
| ☑ | `R1/tests/09.6.py` + `R1/outputs/09.6.txt` | לחשב את Max_Error_z על כל השורות בקובץ.. פלט: Max_Error_z (recomputed z vs csv z) = 0 |
| ☑ | `R1/tests/09.7.py` + `R1/outputs/09.7.txt` | לחשב את Max_Error_rank על כל השורות בקובץ.. פלט: Max_Error_rank (recomputed rank vs csv rank) = 0 ; decode z div K vs rank = 0 |
| ☑ | `R1/tests/09.8.py` + `R1/outputs/09.8.txt` | לחשב את Max_Error_Abc על כל השורות בקובץ.. פלט: Max_Error_Abc ((z mod K)+1 vs raw Abc) = 0 |
| ☑ | `R1/tests/09.9.py` + `R1/outputs/09.9.txt` | לחשב את Unique_z_S11 (התנגשויות).. פלט: S11 rows = 1749 ; unique z = 1749 ; collisions = 0 |
| ☑ | `R1/tests/10.1.py` + `R1/outputs/10.1.txt` | להגדיר את Discrete_Step_Operator: dz_t.. פלט: first 10 dz: [-2490351, -1830362, 1992929, 3174123, 942659, -3512898, 87491, 526450, 6646092, -5529181] |
| ☑ | `R1/tests/10.10.py` + `R1/outputs/10.10.txt` | לחשב את L_inf_Step_Norm: ממוצע, מינימום, מקסימום.. פלט: mean = 11.181350 ; min = 2 ; max = 27 |
| ☑ | `R1/tests/10.11.py` + `R1/outputs/10.11.txt` | לחשב את Corr(z_t, dz_t) ב־S11.. פלט: Corr = -0.694170 |
| ☑ | `R1/tests/10.12.py` + `R1/outputs/10.12.txt` | לחשב את Corr(z_t, dz_t) בחלון 328.. פלט: Corr = -0.697612 |
| ☑ | `R1/tests/10.13.py` + `R1/outputs/10.13.txt` | לחשב את Corr(dz_t, dz_{t+1}).. פלט: window 328: Corr = -0.472778 |
| ☑ | `R1/tests/10.14.py` + `R1/outputs/10.14.txt` | לחשב את Harmonic_Accel_Corr(z_t - mean(z), d2z_t) ב־S11.. פלט: pairs = 1747 ; Corr = -0.806080 |
| ☑ | `R1/tests/10.15.py` + `R1/outputs/10.15.txt` | לחשב את Harmonic_Accel_Corr בחלון 328.. פלט: pairs = 326 ; Corr = -0.813289 |
| ☑ | `R1/tests/10.16.py` + `R1/outputs/10.16.txt` | לחשב את Parity_Asymmetry_S11: Mean(dz_even) ו־Mean(dz_odd).. פלט: S11: Mean(dz_even) = 90922.844394 (n=874) ; Mean(dz_odd) = -80643.540046 (n=874) ; difference = 171566.384439 |
| ☑ | `R1/tests/10.17.py` + `R1/outputs/10.17.txt` | לחשב את Parity_Asymmetry_328: Mean(dz_even) ו־Mean(dz_odd).. פלט: Window: Mean(dz_even) = -388495.902439 (n=164) ; Mean(dz_odd) = 465417.625767 (n=163) ; difference = -853913.528206 |
| ☑ | `R1/tests/10.18.py` + `R1/outputs/10.18.txt` | לחשב את Nyquist_High_Freq_Energy ב־S11.. פלט: dz (S11): {'n': 1748, 'share_upper_half': 0.7946900236401679, 'nyq_bin_freq': 0.5, 'nyq_bin_share': 0.0003485502071669836, 'total_energy': 6.450923894642352e+19 |
| ☑ | `R1/tests/10.19.py` + `R1/outputs/10.19.txt` | לחשב את Nyquist_High_Freq_Energy בחלון 328.. פלט: dz (window 328): {'n': 327, 'share_upper_half': 0.7640801046800008, 'nyq_bin_freq': 0.4984709480122324, 'nyq_bin_share': 0.026792311166138234, 'total_energy': 2 |
| ☑ | `R1/tests/10.2.py` + `R1/outputs/10.2.txt` | להגדיר את Discrete_Step_Operator: dx_t.. פלט: first 5 dx: [[0, -10, -11, -12, -13, -3], [1, 0, 6, 8, 5, -8], [1, 4, 4, 2, 4, 8], [4, -1, -1, 0, 2, 4], [-4, -5, -10, -11, -9, 1]] |
| ☑ | `R1/tests/10.3.py` + `R1/outputs/10.3.txt` | להגדיר את dG_t ולמצוא את שמורת המעבר האלגברית.. פלט: also 1^T dS_t values: [0] |
| ☑ | `R1/tests/10.4.py` + `R1/outputs/10.4.txt` | לחשב את מספר הצעדים ב־S11.. פלט: steps in S11 = n - 1 = 1748 |
| ☑ | `R1/tests/10.5.py` + `R1/outputs/10.5.txt` | לחשב את Mean(dz).. פלט: Mean(dz) = 5139.652174  ( = (z_last - z_first)/(n-1) = (13552926 - 4568814)/1748 ) |
| ☑ | `R1/tests/10.6.py` + `R1/outputs/10.6.txt` | לחשב את Std(dz).. פלט: Std(dz) ddof=0 = 6497505.892450 ; ddof=1 = 6499365.244582 |
| ☑ | `R1/tests/10.7.py` + `R1/outputs/10.7.txt` | לחשב את Min(dz).. פלט: Min(dz) = -16189066 at step t=580 (ids 2814->2815) |
| ☑ | `R1/tests/10.8.py` + `R1/outputs/10.8.txt` | לחשב את Max(dz).. פלט: Max(dz) = 15706594 at step t=352 (ids 2586->2587) |
| ☑ | `R1/tests/10.9.py` + `R1/outputs/10.9.txt` | לחשב את L1_Step_Norm: ממוצע, מינימום, מקסימום.. פלט: mean = 35.431350 ; min = 4 ; max = 115 |
| ☑ | `R1/tests/11.1.py` + `R1/outputs/11.1.txt` | למצוא את Automorphism_Group: Aut(Delta x K) ואת יוצריה.. פלט: Aut(Delta x K) = S_7 x Z_2, order 10080 ; generators: s_1..s_6 (adjacent gap transpositions) and mu_K |
| ☑ | `R1/tests/11.2.py` + `R1/outputs/11.2.txt` | לבנות את Linear_Reversal_Permutation_Matrix J_rev.. פלט: J_rev^2 = I: True ; det(J_rev) = -1 |
| ☑ | `R1/tests/11.3.py` + `R1/outputs/11.3.txt` | לבנות את Dual_Simplex_Operator mu_x (כללי וב־S11).. פלט: S11: all images valid: True ; involution on S11: True |
| ☑ | `R1/tests/11.4.py` + `R1/outputs/11.4.txt` | למצוא את Dual_Gap_Vector.. פלט: Dual_Gap_Vector: G(mu_x(x)) = J_7 G(x) (gap vector reversed) |
| ☑ | `R1/tests/11.5.py` + `R1/outputs/11.5.txt` | למצוא את Dual_Slack_Vector.. פלט: Dual_Slack_Vector: S(mu_x(x)) = J_7 S(x) |
| ☑ | `R1/tests/11.6.py` + `R1/outputs/11.6.txt` | למצוא את Dual_Rank.. פלט: S11: mean rank 1166555.664 ; mean dual rank 1164462.863 |
| ☑ | `R1/tests/11.7.py` + `R1/outputs/11.7.txt` | לבנות את Dual_Control_Operator mu_K.. פלט: table: {1: 7, 2: 6, 3: 5, 4: 4, 5: 3, 6: 2, 7: 1} |
| ☑ | `R1/tests/11.8.py` + `R1/outputs/11.8.txt` | לחשב את Duality_Verification_S11.. פלט:   dual states passing Phi_Total (E2..E7): 1743 |
| ☑ | `R1/tests/12.1.py` + `R1/outputs/12.1.txt` | לחשב את H_Simplex.. פלט: H_Simplex = log2(2324784) = 21.148665 bits ; ceil = 22 |
| ☑ | `R1/tests/12.2.py` + `R1/outputs/12.2.txt` | לחשב את H_Control.. פלט: additional: empirical entropy of Abc in S11 = 2.806032 bits |
| ☑ | `R1/tests/12.3.py` + `R1/outputs/12.3.txt` | לחשב את H_Total_Shannon_Kolmogorov_Bound.. פלט: H_Total = log2(16273488) = 23.956020 bits ; ceil = 24 ; H_Simplex + H_Control = 23.956020 |
| ☑ | `R1/tests/12.4.py` + `R1/outputs/12.4.txt` | לחשב את Uncompressed_Fixed_Width_Bits ואת רכיביו.. פלט: Uncompressed_Fixed_Width_Bits = 39 |
| ☑ | `R1/tests/12.5.py` + `R1/outputs/12.5.txt` | לחשב את Lossless_Compression_Gain ואת היחס (Ratio).. פלט: with exact H_Total: gain = 15.043980 bits ; ratio = 1.627983 |
| ☑ | `R1/tests/13.1.py` + `R1/outputs/13.1.txt` | לחשב את Rank(X_coord).. פלט: Rank(X_coord) = 7 |
| ☑ | `R1/tests/13.2.py` + `R1/outputs/13.2.txt` | לחשב את Det(X_coord[0:7, 0:7]) ולבדוק אי־סינגולריות.. פלט: Det (exact integer, Bareiss) = 41688 ; float det = 41688.000000 ; non-singular: True |
| ☑ | `R1/tests/13.3.py` + `R1/outputs/13.3.txt` | לחשב את Rank(M_inc).. פלט: Rank(M_inc) = 37 |
| ☑ | `R1/tests/13.4.py` + `R1/outputs/13.4.txt` | לחשב את Row_Norm: M_inc @ 1_37.. פלט: M_inc @ 1_37 : unique values [6] ; rows 1749 |
| ☑ | `R1/tests/13.5.py` + `R1/outputs/13.5.txt` | לחשב את Top-5_Singular_Values(M_inc).. פלט: Top-5 singular values: [41.318902, 17.665918, 17.53157, 17.403775, 17.078659] |
| ☑ | `R1/tests/13.6.py` + `R1/outputs/13.6.txt` | לחשב את Min_Singular_Value(M_inc), ולבדוק את מטריצת Gram.. פלט: Gram row sums = 6*freq: True ; trace = 10494 ; positive definite: True |
| ☑ | `R1/tests/13.7.py` + `R1/outputs/13.7.txt` | לחשב את Rank(M_full).. פלט: Rank(M_full) = 43 of 44 columns |
| ☑ | `R1/tests/13.8.py` + `R1/outputs/13.8.txt` | למצוא את התלויות הלינאריות ב־M_full.. פלט: additional: M_inc @ 1 = 6*1 ; OH @ 1 = 1 |
| ☑ | `R1/tests/14.1.py` + `R1/outputs/14.1.txt` | לקבוע את Poset_Structure: סוג הסריג.. פלט: Poset_Structure: finite distributive lattice L(6,31) (Young lattice of partitions in a 6 x 31 box), graded |
| ☑ | `R1/tests/14.2.py` + `R1/outputs/14.2.txt` | לחשב את גובה הסריג (rank height).. פלט: rank height = rho(top) - rho(bottom) = 6*(N_A-6) = 186 ; number of rank levels = 187 |
| ☑ | `R1/tests/14.3.py` + `R1/outputs/14.3.txt` | להגדיר את Meet ולבדוק סגירות.. פלט: meet of all S11 rows = [1, 2, 3, 4, 7, 11] valid: True |
| ☑ | `R1/tests/14.4.py` + `R1/outputs/14.4.txt` | להגדיר את Join ולבדוק סגירות.. פלט: join of all S11 rows = [24, 32, 34, 35, 36, 37] valid: True |
| ☑ | `R1/tests/14.5.py` + `R1/outputs/14.5.txt` | למצוא את Bottom_Element ואת הדירוג שלו.. פלט: Bottom = [1, 2, 3, 4, 5, 6] ; colex rank = 0 ; rho = 0 ; z range for bottom: [0, 6] |
| ☑ | `R1/tests/14.6.py` + `R1/outputs/14.6.txt` | למצוא את Top_Element ואת הדירוג שלו.. פלט: Top = [32, 33, 34, 35, 36, 37] ; colex rank = 2324783 (= C(N_A,6)-1 = 2324783 ) ; rho = 186 |
| ☑ | `R1/tests/14.7.py` + `R1/outputs/14.7.txt` | לגזור את Exact_Mobius_Function_on_Simplex_Lattice.. פלט:   Delta(37,6): intervals [x, x+2] for every 100th S11 row: 8307 (x,y) pairs checked, mismatches 0 |
| ☑ | `R1/tests/14.8.py` + `R1/outputs/14.8.txt` | לגזור את Interval_Counting_via_Mobius_Inversion.. פלט:   S11 row 4 x=[8, 10, 17, 19, 24, 32] : ¦[bottom,x]¦ = 299216 ; ¦[x,top]¦ = 355502 |
| ☑ | `R1/tests/15.1.py` + `R1/outputs/15.1.txt` | לבנות את Second_Difference_Operator_Matrix D2.. פלט: check D2 x == diff of internal gaps on S11: True |
| ☑ | `R1/tests/15.2.py` + `R1/outputs/15.2.txt` | לחשב את D2_Row_Stats(S11): ממוצע, מינימום, מקסימום.. פלט: row 1: mean -0.058891 min -26 max 29 |
| ☑ | `R1/tests/15.3.py` + `R1/outputs/15.3.txt` | לחשב את Minimum scalar constraints to lock (x, Abc).. פלט: scalar constraints (via z): 1 ; independent linear constraints: 7 |
| ☑ | `R1/tests/15.4.py` + `R1/outputs/15.4.txt` | לחשב את Minimum scalar constraints to lock x.. פלט: scalar constraints (via rank): 1 ; independent linear constraints: dim aff(Delta) = 6 |
| ☑ | `R1/tests/15.5.py` + `R1/outputs/15.5.txt` | לחשב את Minimum coordinate constraints to lock x.. פלט: Minimum coordinate constraints to lock every x: 6 |
| ☑ | `R1/tests/15.6.py` + `R1/outputs/15.6.txt` | למצוא את מבנה המסלולים של Canonical Shift Operator T_can: מספר המסלולים ואורכם.. פלט: additional: address shift z -> z+1 mod ¦D¦ has 1 orbit of length 16273488 |
| ☑ | `R1/tests/15.7.py` + `R1/outputs/15.7.txt` | לחשב את Empirical S11 Sequence: מצבי z חוזרים ותת־מסלולים סגורים.. פלט: also repeated x (ignoring Abc): 0 ; repeated rank values: 0 |
| ☑ | `R1/tests/A.1.py` + `R1/outputs/A.1.txt` | להגדיר את מרחב הפאזה הדו־שכבתי D: התחום של הששייה x והתחום של ABC.. פלט: D = {x : 1<=x1<...<x6<=37} x {1..7} |
| ☑ | `R1/tests/A.2.py` + `R1/outputs/A.2.txt` | לחשב את גודל מרחב הסימפלקס.. פלט: ¦Delta¦ = 2324784 |
| ☑ | `R1/tests/A.3.py` + `R1/outputs/A.3.txt` | לבנות את רכיב הדירוג הקולקסיקוגרפי rank(x) ולמצוא את הטווח שלו.. פלט: range(rank) = [0, C(N_A,6)-1] = [0, 2324783] |
| ☑ | `R1/tests/A.4.py` + `R1/outputs/A.4.txt` | לבנות את פונקציית החתימה z שממפה כל מצב (x, ABC) למספר שלם יחיד, ולמצוא את הטווח שלה.. פלט: range(z) = [0, 16273487] |
| ☑ | `R1/tests/A.5.py` + `R1/outputs/A.5.txt` | לבדוק שהחתימה z היא חד־חד־ערכית ועל (ביג׳קציה) מ־D לטווח שלה.. פלט: injective: True  surjective: True  bijection: True |
| ☑ | `R1/tests/A.6.py` + `R1/outputs/A.6.txt` | רכיב הצימוד המודולרי (Phase Locking): לבדוק שחזור של ABC מהשארית, ושל rank(x) ושל x מהמנה השלמה.. פלט: Phase locking reconstruction errors (S11): Abc 0 , rank 0 , x 0 |
| ☑ | `R1/tests/A.7.py` + `R1/outputs/A.7.txt` | להגדיר את החתימה הפעילה המלאה כזוג (z, Phi_Total(x, ABC)).. פלט: sigma = (z, Phi_Total) ; z in [0,16273487], Phi_Total in {0,1} |
| ☑ | `R1/tests/A.8.py` + `R1/outputs/A.8.txt` | לבדוק את זהויות השימור הטלסקופיות כחלק מתנאי התקפות.. פלט: sum(G)=38 and sum(S)=31 hold for all 2324784 tuples of Delta and all 1749 S11 rows |
| ☑ | `R1/tests/A.9.py` + `R1/outputs/A.9.txt` | לחשב את גודל מרחב החתימות החוקי אחרי כל תנאי הסינון.. פלט: ¦legal signature space¦ = 16242723 |
| ☑ | `R1/tests/B1.1.py` + `R1/outputs/B1.1.txt` | פונקציית הסינון: תנאי מבנה הסימפלקס.. פלט: S11: order holds 1749 ; bounds hold 1749 ; control holds 1749 ; all structure conditions 1749 ; of 1749 |
| ☑ | `R1/tests/B1.10.py` + `R1/outputs/B1.10.txt` | חסמי סכום הששייה ב־S11 (← 06.6).. פלט: sum(x) S11: min 39 max 187 mean 114.141224 std(ddof=0) 24.468345 std(ddof=1) 24.475343 |
| ☑ | `R1/tests/B1.11.py` + `R1/outputs/B1.11.txt` | הוכחת אי־גרירות: האם חוקי המעטפת נגררים מייצוג הסימפלקס (← 06.7, 06.8).. פלט: E4 implied by Delta: False ; E5 implied by Delta: False |
| ☑ | `R1/tests/B1.12.py` + `R1/outputs/B1.12.txt` | מציאת מפרים בקובץ המלא (← 06.9).. פלט: full file (4558 rows): E4 viol 12 ; E5 viol 0 ; E6 viol 0 ; E7 viol 67 ; E2 viol 0 ; E3 viol 895 |
| ☑ | `R1/tests/B1.2.py` + `R1/outputs/B1.2.txt` | פונקציית הסינון: תנאי סינון אמפיריים (מעטפת על Q, מעטפת על y, חפיפה בין ABC למשתנים המאוחרים).. פלט: overlap counts Abc==coordinate: {'Q': 189, 'W': 84, 'E': 19, 'R': 2, 'T': 0, 'y': 0} |
| ☑ | `R1/tests/B1.3.py` + `R1/outputs/B1.3.txt` | N_viable: סך המצבים האפשריים (← 01.6).. פלט: N_viable = ¦D¦ = C(37,6) * 7 = 16273488 |
| ☑ | `R1/tests/B1.4.py` + `R1/outputs/B1.4.txt` | מספר השורות העוקבות החוקיות ב־S11, ומספר השורות בכלל ההיסטוריה (← 01.9, 01.10).. פלט: rows in the whole history: xlsx 4558 ; csv 4558 |
| ☑ | `R1/tests/B1.5.py` + `R1/outputs/B1.5.txt` | זהות הכתובת הביג׳קטיבית: אימות על כל השורות בקובץ (← 09.6–09.8).. פלט: max error z = 0 ; rank = 0 ; Abc = 0 ; x after decode = 0 |
| ☑ | `R1/tests/B1.6.py` + `R1/outputs/B1.6.txt` | זהות השחזור ההפוך (← 09.3–09.5).. פלט: S11 rows 1749 ; rows failing reconstruction: 0 |
| ☑ | `R1/tests/B1.7.py` + `R1/outputs/B1.7.txt` | זהות המרווחים הטלסקופית ב־S11 (← 04.8).. פלט: sum(G) = N_A+1 = 38  ; S11 exceptions: 0 of 1749 |
| ☑ | `R1/tests/B1.8.py` + `R1/outputs/B1.8.txt` | זהות הסלאק (← 04.9).. פלט: sum(S) = N_A-6 = 31  ; S11 exceptions: 0 of 1749 |
| ☑ | `R1/tests/B1.9.py` + `R1/outputs/B1.9.txt` | חסמי מיקום אמפיריים של Q ושל y (← 06.4, 06.5).. פלט: Q: min 1 max 24 ; y: min 11 max 37 |
| ☑ | `R1/tests/B2.1.py` + `R1/outputs/B2.1.txt` | פיצול לחצאים לפי הטקסט: זהות סכום המרווחים וממוצע rank בכל חצי.. פלט: H2: rows 874 ; gap-sum identity holds on 874 rows (values [38]) ; mean rank = 1184299.745995 |
| ☑ | `R1/tests/B2.2.py` + `R1/outputs/B2.2.txt` | זוגי מול אי־זוגי לפי הטקסט: זהות המרווחים וממוצע rank בכל חלק.. פלט: Odd_Idx: rows 874 ; gap-sum identity holds on 874 rows (values [38]) ; mean rank = 1172609.893593 |
| ☑ | `R1/tests/B2.3.py` + `R1/outputs/B2.3.txt` | סדירות שולית לכל עמודה (Q, W, E, R, T, y): ממוצע, סטיית תקן, טווח.. פלט: Q: mean 5.480274 std(ddof=0) 4.361624 std(ddof=1) 4.362872 range [1, 24] |
| ☑ | `R1/tests/B2.4.py` + `R1/outputs/B2.4.txt` | צפיפות תאים ורזולוציה: מגמת ההתפלגות השולית מ־Q עד y, הקשר לפולינומי ארהארט, וקיום חורים (Holes) במרחב הכתובות.. פלט: addresses not occupied by the S11 sample: 16271739 |
| ☑ | `R1/tests/B2.5.py` + `R1/outputs/B2.5.txt` | אימות נוסחת הקידוד z על כל שורות S11 (הפרש מקסימלי).. פלט: max ¦z computed (K*rank+Abc-1) - z column¦ over S11 = 0 ; rows 1749 |
| ☑ | `R1/tests/B2.6.py` + `R1/outputs/B2.6.txt` | פעולה הפוכה על שורות S11: שחזור והתנגשויות.. פלט: S11 rows 1749 ; reconstruction failures 0 ; collisions (rows - distinct z): 0 |
| ☑ | `R1/tests/B2.7.py` + `R1/outputs/B2.7.txt` | תכונות סטטיות: אי־תלות של זהויות המרווחים והסלאק בסדר השורות.. פלט: order-dependent contrast: mean dz chronological 5139.652174 vs permuted -6458.557208 ; std dz 6497505.892450 vs 6556739.115847 |
| ☑ | `R1/tests/B2.8.py` + `R1/outputs/B2.8.txt` | תכונות תלויות סדר: ממוצע וסטיית תקן של dz (← 10.5, 10.6).. פלט: Mean(dz) = 5139.652174 ; Std(dz) ddof=0 = 6497505.892450 ; ddof=1 = 6499365.244582 |
| ☑ | `R1/tests/B2.9.py` + `R1/outputs/B2.9.txt` | מתאם בין מיקום השורה לגודל הקפיצה הבאה (← 10.11).. פלט: additional: Corr(z_t, ¦dz_t¦) = 0.026558 ; Corr(t, ¦dz_t¦) = -0.020799 |
| ☑ | `R1/tests/B3.1.py` + `R1/outputs/B3.1.txt` | שימור סכום המרווחים בכל מעבר בין נקודות עוקבות.. פלט: transitions 1748 ; 1^T dG_t != 0 in 0 transitions |
| ☑ | `R1/tests/B3.2.py` + `R1/outputs/B3.2.txt` | שימור אינווריאנט הסלאק בכל מעבר.. פלט: transitions 1748 ; 1^T dS_t != 0 in 0 transitions |
| ☑ | `R1/tests/B3.3.py` + `R1/outputs/B3.3.txt` | גודל המרחב הקומבינטורי המלא (← 01.6).. פלט: ¦D¦ = C(37,6)*7 = 16273488 |
| ☑ | `R1/tests/B3.4.py` + `R1/outputs/B3.4.txt` | כיסוי המדגם באחוזים, ושמירה על אילוצי המעטפת בשורות S11.. פלט: coverage = 1749/16273488 = 0.01074754% |
| ☑ | `R1/tests/B3.5.py` + `R1/outputs/B3.5.txt` | שרשרת הכלה קשיחה (Strict Inclusion Chain) בשורות S11, והיררכיית תת־המרחבים.. פלט: strictly decreasing chain: True |
| ☑ | `R1/tests/B3.6.py` + `R1/outputs/B3.6.txt` | אבני בניין מקומיות: מרווח תחתון g1, ממוצע וטווח.. פלט: g1: mean 5.480274 min 1 max 24 ; s1 mean 4.480274 |
| ☑ | `R1/tests/B3.7.py` + `R1/outputs/B3.7.txt` | מרווחים פנימיים g2..g6: ממוצעים, מינימום, מקסימום.. פלט: g2: mean 5.443110 min 1 max 27 |
| ☑ | `R1/tests/B3.8.py` + `R1/outputs/B3.8.txt` | מרווח עליון g7: ממוצע וטווח.. פלט: g7: mean 5.376215 min 1 max 27 ; s7 mean 4.376215 |
| ☑ | `R1/tests/B4.1.py` + `R1/outputs/B4.1.txt` | אופרטור המשלים בגרסת הטקסט (N_A + 2) − x כאוטומורפיזם.. פלט: S11 rows with image inside Delta: 1441 of 1749 |
| ☑ | `R1/tests/B4.2.py` + `R1/outputs/B4.2.txt` | הפעלת אופרטור המשלים על הששייה [2, 17, 19, 21, 26, 31], ובדיקת חוקיות התוצאה.. פלט: filters E4..E7 on the image: {'E4': True, 'E5': True, 'E6': True, 'E7': True} ; sum = 118 ; colex rank = 1972770 |
| ☑ | `R1/tests/B4.3.py` + `R1/outputs/B4.3.txt` | חסם אנטרופיית שנון (← 12.3).. פלט: H_Total = log2(16273488) = 23.956020 bits ; ceil 24 |
| ☑ | `R1/tests/B4.4.py` + `R1/outputs/B4.4.txt` | פירוק הקידוד: ביטים ל־rank (← 12.1).. פלט: bits for rank = log2 C(N_A,6) = 21.148665 ; ceil 22 |
| ☑ | `R1/tests/B4.5.py` + `R1/outputs/B4.5.txt` | פירוק הקידוד: ביטים ל־ABC (← 12.2).. פלט: bits for ABC = log2 K = 2.807355 ; ceil 3 |
| ☑ | `R1/tests/B4.6.py` + `R1/outputs/B4.6.txt` | סכום הרכיבים מול חסם האנטרופיה.. פלט: exact: 21.148665 + 2.807355 = 23.956020 vs H_Total 23.956020 (difference 3.553e-15) |
| ☑ | `R1/tests/B5.1.py` + `R1/outputs/B5.1.txt` | רגישות להפרעה מינימלית (±1 בקואורדינטה).. פלט: closed form: rank(x + e_k) - rank(x) = C(x_k - 1, k - 1) |
| ☑ | `R1/tests/B5.2.py` + `R1/outputs/B5.2.txt` | הדוגמה: הששייה [2, 17, 19, 21, 26, 31] כש־E משתווה ל־W.. פלט:   y+1 -> [2, 17, 19, 21, 26, 32] valid=True rank 795193 dz 997542 |
| ☑ | `R1/tests/B5.3.py` + `R1/outputs/B5.3.txt` | עמידות: שימור הזהויות תחת הפרעה, וקיזוז בין מרווחים סמוכים.. פלט: valid perturbations 17605 ; identities preserved 17605 ; dG = d(e_k - e_{k+1}) in 17605 |
| ☑ | `R1/tests/B5.4.py` + `R1/outputs/B5.4.txt` | דרגת מטריצת הקואורדינטות והבקרה (← 13.1).. פלט: Rank(X_coord) = 7 |
| ☑ | `R1/tests/B5.5.py` + `R1/outputs/B5.5.txt` | דטרמיננטה של תת־מטריצה 7 × 7 (← 13.2).. פלט: Det = 41688 ; non-singular: True |
| ☑ | `R1/tests/B5.6.py` + `R1/outputs/B5.6.txt` | אופרטור המשלים בגרסת הטקסט (N_A + 1) − x.. פלט: example [2, 17, 19, 21, 26, 31] -> [7, 12, 17, 19, 21, 36] |
| ☑ | `R1/tests/B5.7.py` + `R1/outputs/B5.7.txt` | הפעלת אופרטור המשלים על כל שורות S11 ובדיקת חוקיות.. פלט: S11 rows 1749 ; images in Delta: 1749 |
| ☑ | `R1/tests/B6.1.py` + `R1/outputs/B6.1.txt` | איבר המינימום האמפירי ב־S11.. פלט: lattice meet of all S11 rows (componentwise min) = [1, 2, 3, 4, 7, 11] ; attained by a row: False |
| ☑ | `R1/tests/B6.2.py` + `R1/outputs/B6.2.txt` | איבר המקסימום האמפירי ב־S11.. פלט: lattice join of all S11 rows (componentwise max) = [24, 32, 34, 35, 36, 37] ; attained by a row: False |
| ☑ | `R1/tests/B6.3.py` + `R1/outputs/B6.3.txt` | Meet ו־Join על אוסף המצבים.. פלט: global meet [1, 2, 3, 4, 7, 11] ; global join [24, 32, 34, 35, 36, 37] |
| ☑ | `R1/tests/B6.4.py` + `R1/outputs/B6.4.txt` | ממוצעי המרווחים g1..g7, ומונוטוניות פנימית.. פלט: mean g1..g7 = [5.480274, 5.44311, 5.38422, 5.347627, 5.495712, 5.472842, 5.376215] |
| ☑ | `R1/tests/B6.5.py` + `R1/outputs/B6.5.txt` | הגדרת מטרואיד קומבינטורי על תאי החופש (Slack).. פלט: slack gap partition: S = (s1..s7), sum = 31 on all rows: True |
| ☑ | `R1/tests/B6.6.py` + `R1/outputs/B6.6.txt` | שחזור חד־ערכי מ־rank או מ־z על שורות S11.. פלט: S11 rows 1749 ; failures from rank: 0 ; failures from z: 0 ; distinct rank 1749 ; distinct z 1749 |
| ☑ | `R1/tests/B6.7.py` + `R1/outputs/B6.7.txt` | מספר האילוצים המינימלי לנעילת מצב (דרגות חופש).. פלט: degrees of freedom of a state: 6 (x, dim aff Delta) + 1 (Abc) = 7 independent coordinates; alternatively 6 of the 7 gaps + Abc |
| ☑ | `R1/tests/B6.8.py` + `R1/outputs/B6.8.txt` | ערכי z כפולים ברצף S11, ומחזורים סגורים.. פלט: rows 1749 ; distinct z 1749 ; duplicated z values 0 ; closed cycles 0 |
| ☑ | `R1/tests/B7.1.py` + `R1/outputs/B7.1.txt` | בדיקת המסנן הבוליאני על כל שורות S11.. פלט: S11 rows passing Phi_Total: 1749 of 1749 ; Phi_Axiomatic only: 1749 ; E1 duplicates: 0 |
| ☑ | `R1/tests/B7.2.py` + `R1/outputs/B7.2.txt` | N_viable (← 01.6).. פלט: N_viable = ¦D¦ = C(37,6) * 7 = 16273488 |
| ☑ | `R1/tests/B7.3.py` + `R1/outputs/B7.3.txt` | כיסוי מדגמי מחושב באחוזים (← 03.11).. פלט: coverage = 1749 / 16273488 = 1.0747542260e-04 = 0.01074754% |
| ☑ | `R1/tests/B7.4.py` + `R1/outputs/B7.4.txt` | זהות סכום המרווחים הפנימיים מול הפרש הקצוות (← 04.10).. פלט: g2+..+g6 = y - Q : exceptions 0 of 1749 |
| ☑ | `R1/tests/B7.5.py` + `R1/outputs/B7.5.txt` | סטטיסטיקת dz: ממוצע, סטיית תקן, מינימום, מקסימום (← 10.5–10.8).. פלט: Mean 5139.652174 ; Std ddof=0 6497505.892450 (ddof=1 6499365.244582) ; Min -16189066 ; Max 15706594 ; steps 1748 |
| ☑ | `R1/tests/B7.6.py` + `R1/outputs/B7.6.txt` | מתאם בין z_t לבין dz (← 10.11).. פלט: Corr(z_t, dz_t) = -0.694170 |
| ☑ | `R1/tests/B7.7.py` + `R1/outputs/B7.7.txt` | מספר ערכי z ייחודיים בסגמנט (← 09.9).. פלט: unique z in S11 = 1749 of 1749 |
| ☑ | `R1/tests/B7.8.py` + `R1/outputs/B7.8.txt` | שגיאת נוסחת הקידוד (← B2.5).. פלט: max ¦z computed (K*rank+Abc-1) - z column¦ over S11 = 0 ; rows 1749 |
| ☑ | `R1/tests/B7.9.py` + `R1/outputs/B7.9.txt` | כפילויות z ברצף הכרונולוגי, ומחזורים סגורים (← 15.7).. פלט: rows 1749 ; distinct z 1749 ; duplicated z values 0 ; closed cycles 0 |
| ☑ | `R1/tests/F.1.py` + `R1/outputs/F.1.txt` | Total_Phase_Space (N_viable).. פלט: S11: C(37,6)*7 = 16273488 |
| ☑ | `R1/tests/F.10.py` + `R1/outputs/F.10.txt` | Recover_ABC.. פלט: S11: failures 0 of 1749 |
| ☑ | `R1/tests/F.11.py` + `R1/outputs/F.11.txt` | Complement_Operator.. פלט: S11: images valid 1749 of 1749 ; involution holds: True |
| ☑ | `R1/tests/F.12.py` + `R1/outputs/F.12.txt` | Support_Polynomial.. פלט: P_k'(1)/P_k(1) = E[x_k] = ['38/7', '76/7', '114/7', '152/7', '190/7', '228/7'] |
| ☑ | `R1/tests/F.13.py` + `R1/outputs/F.13.txt` | Boolean_Filter.. פלט: S11: passing 1749 of 1749 |
| ☑ | `R1/tests/F.2.py` + `R1/outputs/F.2.txt` | Simplex_Volume.. פלט: S11: 37^6/720 = 2565726409/720 = 3563508.901389 |
| ☑ | `R1/tests/F.3.py` + `R1/outputs/F.3.txt` | Shannon_Entropy_Bits.. פלט: S11: 23.956020 = 21.148665 + 2.807355 |
| ☑ | `R1/tests/F.4.py` + `R1/outputs/F.4.txt` | Gap_Sum_Identity.. פלט: S11: exceptions 0 of 1749 ; value 38 |
| ☑ | `R1/tests/F.5.py` + `R1/outputs/F.5.txt` | Slack_Sum_Identity.. פלט: S11: exceptions 0 of 1749 ; value 31 |
| ☑ | `R1/tests/F.6.py` + `R1/outputs/F.6.txt` | Internal_Gaps_Sum.. פלט: S11: exceptions 0 of 1749 |
| ☑ | `R1/tests/F.7.py` + `R1/outputs/F.7.txt` | Colex_Rank.. פלט: S11: matches csv rank column on 1749 of 1749 |
| ☑ | `R1/tests/F.8.py` + `R1/outputs/F.8.txt` | Global_Address_z.. פלט: S11: matches csv z column on 1749 of 1749 |
| ☑ | `R1/tests/F.9.py` + `R1/outputs/F.9.txt` | Unrank_Index.. פלט: S11: failures 0 of 1749 |

## 4. בדיקה עצמאית שלי (קוד נפרד, לא מייבא את קוד הסוכן)

| ערך בדוח של הסוכן השני | החישוב העצמאי שלי | סטטוס |
|---|---|---|
| זוגות כיסוי ב־Δ: 11,686,752 | 11,686,752 | ✓ |
| איברים בלתי פריקים: 186 | 186 (‏= 6 × 31) | ✓ |
| ששיות עם Σx < 41 / Σx > 182: ‏1,231 / 3,221 | 1,231 / 3,221 | ✓ |
| ששיות שנדחות ב־E6: ‏1,024 | 1,024 | ✓ |
| ספירות Abc ב־S11: ‏{1: 242, …, 7: 239} | זהה | ✓ |
| חורים: W [29, 30, 31], ‏T [8], ‏y [12, 14] | זהה | ✓ |
| ‏Q ≤ 24: 1,749; ‏Q ≤ 23: 1,748 | זהה | ✓ |
| ‏W328 בסדר הפוך: Corr(z, dz) = −0.697822 | ‏−0.697822 | ✓ |
| ערך סינגולרי עליון ותחתון: 41.318902 / 13.600619 | זהה | ✓ |
| עקבת מטריצת גרם: 10,494 | 10,494 | ✓ |
| ‏ρ₁ = 0.036039, ‏ρ₂ = 0.005085 | זהה | ✓ |
| ממוצע ‖dx‖₁ = 30967/874, ממוצע ‖dx‖∞ = 19545/1748 | 35.431350 / 11.181350 | ✓ |
| ‏C(36,6) = 1,947,792; שורות S11 שבהן 39 − x בתחום: 1,441 | זהה | ✓ |
| נדחים ב־E2 בנוסחה סגורה: 16,506 | חשבון יד: 15,862 + 637 + 7 = 16,506 | ✓ |
| נדחים ב־E3 בנוסחה סגורה: 10,202 | חשבון יד: 528 + 2,512 + 7,162 = 10,202 | ✓ |

**הערה:** ‏Aut(Δ, ≤) = {id} נבדק אצל הסוכן בעידון צבעים. התוצאה מתיישבת גם עם המשפט הידוע: ‏Δ ≅ J([6] × [31]), ו־Aut של מכפלת שרשראות m × n עם m ≠ n הוא טריוויאלי.
