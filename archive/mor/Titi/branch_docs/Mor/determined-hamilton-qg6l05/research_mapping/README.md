# מיפוי מחקרי של כל הענפים במאגר Mor

נוצר ב-2026-11-21. כל הקבצים כאן נוצרו בצינור אחד שאפשר להריץ שוב: `bash research_mapping/run_all.sh`. השיטה, ההגדרות והגבולות מפורטים ב-[`reports/METHOD.md`](reports/METHOD.md).

## היקף
| | |
|---|---|
| ענפים | **16** (כל הענפים המרוחקים, כל אחד בקצה המדויק שלו) |
| מופעי קבצים (ענף × נתיב) | **10,640** |
| blobs ייחודיים | **1,582** |
| main | `claude/fervent-knuth-gd0wpk` (ענף ברירת המחדל). `determined-hamilton-qg6l05` זהה לו |
| CODEOWNERS | **לא קיים בשום ענף** |
| ‏tex / ipynb / pdf / sage / cpp | **אין בשום ענף**. התוכן הוא Python, ‏Markdown, ‏JSON, ‏TXT, ‏CSV, ‏SH ו-XLSX |

## 1. טופולוגיית הענפים
```
                ┌─ brave-brown ─┐   ┌─ nice-pasteur ─┐  ┌─ focused-ramanujan ─┐
 f003b9e ── … ──┴── hopeful-darwin ┴──── PR#2 ─────────┴──── PR#3 ──────────────┴── PR#4 = e1c38e0 = main (fervent-knuth = determined-hamilton)
                                                                                         │
     9 ענפים שהתפצלו מ-e1c38e0 (2026-11-15) ולא מוזגו:                                   ├─ blissful-gauss        branch_mapping_report/
       כל אחד מוסיף תיקייה חדשה ברמה העליונה                                             ├─ branch2-scientific-protocol  spec_v2/ spec_v3/ s11_*/ branch2_*/
       אף אחד מהם אינו מאחורי main (behind = 0)                                         ├─ dazzling-edison  ≈ simplx  simplx/   (Jaccard 0.58)
       אף אחד מהם אינו משנה קבצים קיימים, חוץ מ-.gitignore                               ├─ upbeat-davinci       simplx/ (גרסה מוקדמת s00–s04)
                                                                                         ├─ festive-brown        s11_alphabet/
                                                                                         ├─ upbeat-brown         system_identity/
                                                                                         ├─ youthful-lamport     investigation8_time_element/ literature_review_time/
                                                                                         └─ epic-gauss           prereg/
 0df6227 (שורש נפרד) ── R1-blind: ‏R1/tests (213 סקריפטים עיוורים), R1/outputs, R2/, agent2_examiner_package/, breaks_dependence/
```
- **5 ענפים מוזגו**: brave-brown, hopeful-darwin, nice-pasteur, focused-ramanujan ו-determined-hamilton. לא אבד בהם תוכן. ב-hopeful-darwin יש רק 2 גרסאות ישנות שהוחלפו מאז ב-main.
- **R1-blind** הוא היסטוריה בלתי קשורה (`git merge-base` נכשל). ב-main יש רק את ההנחיות ואת הנתונים של R1. כל 444 קבצי המחקר שבו לא נמצאים ב-main, וגם לא בתוך הארכיונים של main: נמצאו רק 10 התאמות שם.

## 2. ממצאים עיקריים
1. **הפער המרכזי הוא הקו הגאומטרי, הדינמי והטופולוגי.** בתצוגת קבצי המחקר (קוד ומסמכים) יש שישה תחומים שאין להם אף קובץ ברמה 4 בשום מקום: גאומטריה של סריג הסימפלקס, מערכות דינמיות, הומולוגיית מסלולים, קמירות ומבנה אפיני, חבורות וסימטריות, ורגישות/ג'קנייף. בחמישה מהם שיעור התוכן שנמצא **מחוץ ל-main** הוא 74% עד 100%. ברגישות/ג'קנייף השיעור הוא 50%. העבודה הבשלה בתחומים האלה נמצאת בענפים `simplx` / `dazzling-edison`, ‏`festive-brown` (s11_alphabet) ו-`upbeat-brown` (system_identity).
2. **אותו דפוס בשעונים ובזמן.** ‏93% מקבצי המחקר בתחום "איבר הזמן, שעונים ולוח שנה" נמצאים מחוץ ל-main: ב-R1-blind, ב-simplx וב-investigation8.
3. **מסמכים מסכמים שלמים שלא מוזגו.** אלה מסמכים ברמה פנימית 4 שמוגבלים לרמה 3 כי אינם ב-main: `simplx/deg23/REPORT_deg23.md`, ‏`system_identity/REPORT.md`, ‏`s11_alphabet/FINAL_ANSWERS.md`, ‏`SUMMARY_GEOMETRIC_IDENTITY.md`, ‏`SUMMARY_JOINT.md`, ‏`AUDIT_PASTED_ANSWER.md`, ‏`branch2_direction_report/REPORT_DIRECTION.md` ו-`branch2_protocol_review/REPORT_v2.md`.
4. **כפילות קווים.** ‏`simplx` ו-`dazzling-edison` הם אותו קו מחקר בשתי גרסאות: 110 blobs משותפים, ו-dazzling-edison מאוחר יותר ומכיל את X1 unified. ‏`upbeat-davinci` הוא טיוטה מוקדמת של אותו קו. לפני מיזוג צריך לבחור גרסה אחת.
5. **קבצים מבוטלים.** ב-`branch2-scientific-protocol` יש 4 קבצים שמסומנים "בטל" (spec_v2 ו-spec_v3), ולכן הם לא מועמדים למיזוג.
6. **אשכולות שלא מוזגו.** ב-18 מתוך 31 אשכולות המחקר (HDBSCAN), לפחות 80% מהתוכן נמצא מחוץ ל-main. ביניהם: הומולוגיית מסלולים (20 קבצים ב-simplx), ענן הנקודות ב-31Δ₆ (18 קבצים, משותף ל-s11_alphabet ול-system_identity), ועשר תתי-קבוצות של בדיקות R1 (סימטריה, אלגברה ליניארית, מנייה, סריג ועוד). פירוט ב-[`reports/CLUSTERS.md`](reports/CLUSTERS.md).
7. **מיפוי קודם חלקי.** ב-`blissful-gauss` כבר יש `branch_mapping_report/`, אבל הוא מכסה רק 5 ענפים. המיפוי כאן מכסה את כל 16.

## 3. אמינות הסיווג (חשוב)
- **אין "אמת קרקע", ולכן בניתי מדגם זהב:** 60 קבצי מחקר שנבחרו באקראי ותויגו ידנית לפי התוכן ([`data/gold_labels.csv`](data/gold_labels.csv)).
- **הסיווג הסופי** משלב את BGE-M3 (עם תיקון hubness) עם מילות מפתח במשקל 0.5. דיוק במדגם הזהב:
  - **top-1:** ‏28%. רמת מקרי: 3%.
  - **top-3:** ‏52%.
  - **מאקרו-תחום (8 קבוצות):** ‏55%, ו-72% כשמקבלים גם תחום משני שתויג כקביל.
  - **אומדן leave-one-out:** הוא מתקן את הבחירה של המשקל על אותו מדגם, והוא נמוך יותר: כ-22% ב-top-1 וכ-42% ברמת המאקרו.
  - כל המספרים, עם רווחי סמך של Wilson, נמצאים ב-[`data/classifier_validation.json`](data/classifier_validation.json).
- **המשמעות:** השיוך של קובץ בודד לאחד מ-33 התחומים הוא אינדיקציה בלבד. התמונה המצטברת (אילו תחומים נמצאים בעיקר מחוץ ל-main) יציבה יותר מכל שיוך בודד. כדי לקבל החלטות כדאי להסתמך על [`viz/heatmap_macro_all.html`](viz/heatmap_macro_all.html).
- **ההסכמה בין BGE-M3 לבין המסווג המילוני לבדו נמוכה** (κ = 0.15). לכן אף אחד מהם, לבדו, אינו מספיק.
- **ל-94% מקבצי הפלט הוקצה תחום לפי מקור** ולא לפי טקסט: הקוד שיצר אותם, שם קובץ משותף, או התיקייה שבה הם נמצאים.

## 4. התוצרים
| קובץ | תוכן |
|---|---|
| [`reports/ORPHAN_BRANCHES_REPORT.md`](reports/ORPHAN_BRANCHES_REPORT.md) | דוח הענפים היתומים: סיכום לפי ענף, הקבצים המשמעותיים, וחפיפה בין ענפים |
| [`reports/GAPS_REPORT.md`](reports/GAPS_REPORT.md) | טבלת תחום × רמה, ותחומים בלי רמה 4 ב-main |
| [`reports/branches/`](reports/branches/) | **מיפוי עמוק לכל ענף בנפרד** (16 קבצים): מבנה תיקיות, cloc, תפקידים, תחום × רמה, תלויות, אשכולות, תוכן ייחודי, TODO וקבצים מבוטלים |
| [`reports/CLUSTERS.md`](reports/CLUSTERS.md) | אשכולות לא מונחים (c-TF-IDF) |
| [`viz/heatmap_research_files.html`](viz/heatmap_research_files.html) | מפת חום של תחום × רמה, קבצי מחקר בלבד |
| [`viz/heatmap_macro_all.html`](viz/heatmap_macro_all.html) | מפת חום ברמת 8 מאקרו-תחומים, התצוגה האמינה יותר |
| `viz/heatmap_all_branches.html`, ‏`viz/heatmap_main.html`, ‏`viz/heatmap_per_branch.html` | כל התוכן, main בלבד, ובחירת ענף מתפריט |
| [`viz/treemap_non_main_content.html`](viz/treemap_non_main_content.html) | Treemap של התוכן שלא מוזג. הגודל לפי שורות, הצבע לפי כיסוי |
| `viz/treemap_branches_dirs.html`, ‏`viz/sunburst_domains_levels.html` | כל הענפים והתיקיות, וגם תחום → רמה |
| [`viz/dependency_graph_modules.html`](viz/dependency_graph_modules.html) | גרף תלויות של המודולים. כחול: קיים ב-main. אדום: קיים רק בענפים |
| `data/files_classified.csv` | **הטבלה המרכזית:** לכל ענף × קובץ יש תפקיד, תחום (3 מובילים), מאקרו, מקור התחום, רמה פנימית, רמה אפקטיבית, בטל, האם ב-main, ותלויות |
| `data/domain_summary.csv`, ‏`data/domain_by_branch.csv`, ‏`data/orphans.csv`, ‏`data/clusters_research.csv` | טבלאות סיכום |
| `scripts/` | ‏01 מלאי ו-tree-sitter, ‏02 cloc, ‏03 תלויות, ‏04 embeddings, סיווג ואשכולות, ‏05 בשלות ודוחות, ‏06 תיקוף, ו-`taxonomy.py` (33 תחומים) |

קבצי ה-HTML טוענים את plotly מ-cdnjs. אפשר לפתוח אותם ישירות בדפדפן.

## 5. תוספות: זהות, טופולוגיה ואימות
| תיקייה | תוכן |
|---|---|
| [`s11_identity/`](s11_identity/IDENTITY_AND_CHARTS.md) | המלצות 1 עד 4: הרצה חוזרת על S11 בלבד, קריטריון לבחירת ייצוג, הוכחת חד-חד-ערכיות, וזהות הסימפלקס |
| [`topology/`](topology/TOPOLOGY_REPORT.md) | המלצה 5: לכל אוכלוסייה בנפרד, קומפלקס רשומות, שלמות, הומולוגיה, π₁, דיאגרמות התמדה וקשרים מסדר גבוה |
| [`recommendation6/`](recommendation6/) | אימות מקורות ב-arXiv ותוכנית מיזוג. שום מיזוג לא בוצע |
| [`verification/`](verification/reproduce_adhoc_checks.py) | שחזור של בדיקות שהורצו קודם כסקריפטים חד-פעמיים: פיתול בראשוניים עד 200, הרכב SYS לפי מקטע, ובדיקת השיכון של הסימפלקסים |
