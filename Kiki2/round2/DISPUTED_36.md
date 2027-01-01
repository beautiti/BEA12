# 36 התכנים השנויים במחלוקת: האם הם מודדים מצבי מכונה?

הסוכן טען ש-36 תכנים שנכללו ברשימה שלי (`MACHINE_STATES_LIST.md`) לא שייכים לה. כאן קראתי את המבנה, את הכותרות ודגימות מכל אחד מהם. את הסקריפטים קראתי במלואם. כל שורת ריצה שמצוטטת בו נבדקה מול כל ה-blobs וכל קובצי הארכיון בשני המאגרים (`code/orphan.py`).

**הכלל שלך:** מה שיש בו מדידה ישירה או עקיפה של מצבי מכונה, שייך.

**התשובה בקצרה:**
- **אין מדידה שאבדה:** אף אחד מ-36 התכנים לא מכיל מדידה של מצבי מכונה שאין לה קובץ פלט מקורי במאגר.
- **181 שורות ריצה שונות מצוטטות בהם:**
  - ל-105 מהן נמצא קובץ מקורי שכבר ברשימה.
  - 76 השורות האחרות הן משפטי סיכום ("k ≤ 12 הוכחו UNSAT") או שורות קטלוג שמתארות קובץ, ולא שורות פלט.
  - 4 מהן מקוצרות משורות פלט שקיימות ברשימה, למשל `K=14 free gaps(h>=7) sb=on -> UNSAT` מתוך `t2_c1d_out_k14_17.txt`.
  - הפירוט המלא נמצא ב-`out/orphan_table.tsv`.
- **הקשר העקיף:**
  - **קבוצה C (שני קטלוגי audit77) וקבוצה D (titi14.py):** קשר עקיף חזק. הם מפת הקבצים של מצבי המכונה: מה כל קובץ עושה, באיזה משטר איפוס, והאם הורץ.
  - **קבוצות A ו-B:** קשר עקיף חלש. הן אינדקס של כל המאגר.
- **קבוצות E ו-F:** בודקות מודלים מתחרים לאותו מעבר (תועלת לינארית, פולינום) ולא את מספר המצבים K.

| קבוצה | מה זה | מודד מצבי מכונה? | סוג הקשר | תכנים | מיקומים |
|---|---|---|---|---|---|
| A | קובצי אינדקס ומלאי של המאגר | לא מודדים. לכל שורת ריצה גולמית שמצוטטת בהם נמצא קובץ פלט מקורי שכבר ברשימה. שאר הציטוטים הם משפטי סיכום (למשל "k ≤ 12 הוכחו UNSAT"). | עקיפה בלבד: אינדקס שמצביע על המדידות | 27 | 36 |
| B | רשימות קומיטים | לא מודדות. הודעת הקומיט מתארת ריצה שהפלט שלה נמצא בענף. | עקיפה בלבד: מתעדות מתי נוצרה מדידה | 2 | 4 |
| C | קטלוגים של קובצי מצבי מכונה (audit77) | לא מודדים, אבל יחד עם הגרסאות שלהם ב-.md (שאינן ברשימה) הם המקור שמתאר, לכל קובץ מצבי מכונה, מה הוא עושה ואם הורץ. שורות התוצאה שבהם ("k = 13 … UNSAT") מצוטטות מפלטים שקיימים ברשימה. | עקיפה וחזקה: מפת הקבצים של מצבי המכונה | 2 | 2 |
| D | titi14.py | לא מודד. הוא כותב קטלוג (קבוצה C). | עקיפה: מפיק את הקטלוג | 1 | 1 |
| E | T1b_lp.py ו-t1b_B.py (מודל תועלת לינארית, z3) | לא מודדים מספר מצבי מכונה K. הם בודקים מודל מתחרה (בחירה רציונלית) לאותו מעבר. | אין מדידה של K. קשורים רק דרך אותו מעבר | 3 | 5 |
| F | deg23_Q.txt (מבחן פולינום) | לא מודד מצבי מכונה. הוא בודק מודל מתחרה (מפה פולינומית) לאותו מעבר, והתוצאה היא שאין פולינום כזה (rank מלא). | אין מדידה של K. קשור רק דרך אותו מעבר | 1 | 1 |

## קבוצה A: קובצי אינדקס ומלאי של המאגר

**מה יש בתוכן:** שורה לכל קטע טקסט, הגדרה, אסימון או ציטוט מכל המאגר: עמודות כמו blob, line, text, quote, location. הם לא מריצים שום חישוב. הם מעתיקים משפטים מקבצים אחרים, וחלק מהמשפטים האלה הם שורות ריצה ("K=13 … UNSAT").

**מדידה:** לא מודדים. לכל שורת ריצה גולמית שמצוטטת בהם נמצא קובץ פלט מקורי שכבר ברשימה. שאר הציטוטים הם משפטי סיכום (למשל "k ≤ 12 הוכחו UNSAT").

| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |
|---|---|---|---|---|---|
| 1 | [Mor:Beni1/bundle/Beni1_bundle.tar.gz!Beni1/inputs/duplicates_27199f9/raw/auto_quotes.tsv](https://github.com/beautiti/Mor/blob/114be06712f27ed851c90ff4598512b50519e206/Beni1/bundle/Beni1_bundle.tar.gz)<br>[Mor:mapping/duplicates/raw/auto_quotes.tsv](https://github.com/beautiti/Mor/blob/27199f9e687fade2296aeb8b89798e6152652357/mapping/duplicates/raw/auto_quotes.tsv)<br>[Mor:michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz!formulas14/inputs/duplicates_27199f9/raw/auto_quotes.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz)<br>[Mor:michel/42_639517b/short1/short1_bundle.zip!short1/inputs/mapping/duplicates/raw/auto_quotes.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/42_639517b/short1/short1_bundle.zip) | ✍️ sha256 | לא | 5 / 10 | meta file about other files (duplicates_) |
| 2 | [Mor:Beni1/bundle/Beni1_bundle.tar.gz!Beni1/inputs/duplicates_27199f9/raw/strong_defs.tsv.gz!/strong_defs.tsv](https://github.com/beautiti/Mor/blob/114be06712f27ed851c90ff4598512b50519e206/Beni1/bundle/Beni1_bundle.tar.gz)<br>[Mor:mapping/duplicates/raw/strong_defs.tsv.gz!strong_defs.tsv](https://github.com/beautiti/Mor/blob/27199f9e687fade2296aeb8b89798e6152652357/mapping/duplicates/raw/strong_defs.tsv.gz)<br>[Mor:michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz!formulas14/inputs/duplicates_27199f9/raw/strong_defs.tsv.gz!/strong_defs.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz)<br>[Mor:michel/42_639517b/short1/short1_bundle.zip!short1/inputs/mapping/duplicates/raw/strong_defs.tsv.gz!/strong_defs.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/42_639517b/short1/short1_bundle.zip) | לא | לא | 35 / 11 | meta file about other files (duplicates_) |
| 3 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/382b7438871287fd1e5adef3aae025037419fe9e/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 11 | meta file about other files (sources_inventory) |
| 4 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/a1b848062791627d7670c399a3a5a873c919dbd2/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 11 | meta file about other files (sources_inventory) |
| 5 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/4bb4e8b1d7df1619947bc15c6c1b51f8df346301/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 16 | meta file about other files (sources_inventory) |
| 6 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/21e1814584fa3406a99ac82af92c39ea09d104bb/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 7 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/673659e2473fcbb14f7e281e6961a98e49a62a21/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 8 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/cc74e449ad073997f196c6d6f0c781a3a64d5ef4/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 9 | meta file about other files (sources_inventory) |
| 9 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/bbb76ef8e918681cd79b96921a69fb4eca964f82/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 10 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/eecdac1fa82e281be8569dfb3c1e71763dfaf21e/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 11 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/56f4436118dd3f30b34c18348581d5c0333d9306/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 12 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/16c85031166b53a4e3948a7cbabb8f095a75c0ad/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 13 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/70fdf09e7c0e8e5a4e9b842184d1150416fe7254/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 14 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/ca5b027eee91388b878fa6949797f9776e1ce6ab/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 9 | meta file about other files (sources_inventory) |
| 15 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/31e6070a25afbfb6e78f96762bdc2335fec10078/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 11 | meta file about other files (sources_inventory) |
| 16 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/46036858906063162f56625011f461d96b557dfb/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 11 | meta file about other files (sources_inventory) |
| 17 | [Mor:mapping/sources_inventory/FULL_LIST.tsv](https://github.com/beautiti/Mor/blob/ff6cb0e69c35c1005d5c067525cd8743d03e789b/mapping/sources_inventory/FULL_LIST.tsv) | לא | לא | 0 / 17 | meta file about other files (sources_inventory) |
| 18 | [Mor:mapping/sources_inventory/agent2_contradictions_items.tsv](https://github.com/beautiti/Mor/blob/31e6070a25afbfb6e78f96762bdc2335fec10078/mapping/sources_inventory/agent2_contradictions_items.tsv) | לא | לא | 0 / 2 | meta file about other files (sources_inventory) |
| 19 | [Mor:mapping/sources_inventory/epistemic18_items.tsv](https://github.com/beautiti/Mor/blob/bbb76ef8e918681cd79b96921a69fb4eca964f82/mapping/sources_inventory/epistemic18_items.tsv) | לא | לא | 0 / 1 | meta file about other files (sources_inventory) |
| 20 | [Mor:mapping/sources_inventory/marker_lines.tsv](https://github.com/beautiti/Mor/blob/4cdef56ad960a824a6e24a4a724df2146a27a585/mapping/sources_inventory/marker_lines.tsv) | לא | לא | 0 / 7 | meta file about other files (sources_inventory) |
| 21 | [Mor:mapping/sources_inventory/owner_section_units.tsv](https://github.com/beautiti/Mor/blob/96941c64fcf982ce3c707ef151d997a200f22695/mapping/sources_inventory/owner_section_units.tsv) | לא | לא | 0 / 2 | meta file about other files (sources_inventory) |
| 22 | [Mor:mapping/sources_inventory/tomi2_positive_items.tsv](https://github.com/beautiti/Mor/blob/4bb4e8b1d7df1619947bc15c6c1b51f8df346301/mapping/sources_inventory/tomi2_positive_items.tsv) | לא | לא | 0 / 1 | meta file about other files (sources_inventory) |
| 23 | [Mor:mapping/sources_inventory/units.tsv](https://github.com/beautiti/Mor/blob/4cdef56ad960a824a6e24a4a724df2146a27a585/mapping/sources_inventory/units.tsv) | לא | לא | 0 / 4 | meta file about other files (sources_inventory) |
| 24 | [Mor:mapping/tokens/ALL_TOKENS_definitions.tsv](https://github.com/beautiti/Mor/blob/beebb8d8c39835f8465613270dfba33a1068e193/mapping/tokens/ALL_TOKENS_definitions.tsv) | לא | לא | 96 / 40 | meta file about other files (tokens/) |
| 25 | [Mor:michel/40_a8155d7/mapping/formulas14/ACCOUNTING.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/ACCOUNTING.tsv)<br>[Mor:michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz!formulas14/ACCOUNTING.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz) | ✍️ sha256 | לא | 0 / 3 | meta file about other files (ACCOUNTING) |
| 26 | [Mor:michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz!formulas14/raw/hits_all_lines.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz)<br>[Mor:michel/40_a8155d7/mapping/formulas14/raw/hits_all_lines.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/raw/hits_all_lines.tsv) | ✍️ sha256 | לא | 0 / 3 | meta file about other files (/raw/) |
| 27 | [Mor:michel/40_a8155d7/mapping/formulas14/raw/statements.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/raw/statements.tsv)<br>[Mor:michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz!formulas14/raw/statements.tsv](https://github.com/beautiti/Mor/blob/869b80612cb23247901e82d7fe2771e4f7ad9715/michel/40_a8155d7/mapping/formulas14/bundle/formulas14_bundle.tar.gz) | ✍️ sha256 | לא | 0 / 3 | meta file about other files (/raw/) |

## קבוצה B: רשימות קומיטים

**מה יש בתוכן:** רשימת קומיטים של ענף serene-meitner: hash, תאריך והודעת קומיט. שורת "הריצה" היא הודעת קומיט שמתארת ריצה.

**מדידה:** לא מודדות. הודעת הקומיט מתארת ריצה שהפלט שלה נמצא בענף.

| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |
|---|---|---|---|---|---|
| 1 | [Mor:branch_docs/Mor99/Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/angel/inventory/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt)<br>[Mor99:angel/inventory/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt](https://github.com/beautiti/Mor99/blob/803ba77f44bb29f3548f061fed0d30bdad896eef/angel/inventory/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt) | לא | לא | 0 / 1 | meta file about other files (inventor) |
| 2 | [Mor:branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/scope_index/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt](https://github.com/beautiti/Mor/blob/2da89f438a733e1f36cd62e7cd19b77a398666d7/branch_docs/Mor99/Titi/three_agents_analysis_2026-11-22_to_2026-12-01/scope_index/Mor__claude__serene-meitner-ufbwlj__COMMITS.txt)<br>[Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/COMMITS_IN_RANGE.txt](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/COMMITS_IN_RANGE.txt) | לא | לא | 0 / 1 | meta file about other files (scope_index) |

## קבוצה C: קטלוגים של קובצי מצבי מכונה (audit77)

**מה יש בתוכן:** טבלת סיווג שנכתבה ביד בתוך copies63.py ו-titi14.py. יש בה שורה לכל קובץ מצבי מכונה: קוד K, קטגוריה (למשל "מכונת Mealy מינימלית, T4 המקורי"), משטר האיפוס, מה הקובץ עושה, האם יש לו פלט, גודל, וקישור.

**מדידה:** לא מודדים, אבל יחד עם הגרסאות שלהם ב-.md (שאינן ברשימה) הם המקור שמתאר, לכל קובץ מצבי מכונה, מה הוא עושה ואם הורץ. שורות התוצאה שבהם ("k = 13 … UNSAT") מצוטטות מפלטים שקיימים ברשימה.

| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |
|---|---|---|---|---|---|
| 1 | [Mor:robot/audit77/copies63_categories.tsv](https://github.com/beautiti/Mor/blob/5127de3b05b839c3a8ac81e4500e7286a42f7fd8/robot/audit77/copies63_categories.tsv) | לא | לא | 0 / 22 | meta file about other files (_categories) |
| 2 | [Mor:robot/audit77/titi14_categories.tsv](https://github.com/beautiti/Mor/blob/4c81ea7408d05b69d8ac399ec2dacecce650e99e/robot/audit77/titi14_categories.tsv) | לא | לא | 2 / 2 | meta file about other files (_categories) |

## קבוצה D: titi14.py

**מה יש בתוכן:** הסקריפט שמפיק את titi14_categories.tsv ואת TITI14_CATEGORIES.md. כל התוכן הוא מילון שנכתב ביד (CAT, F), ואין בו קלט נתונים, פותר או חישוב.

**מדידה:** לא מודד. הוא כותב קטלוג (קבוצה C).

| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |
|---|---|---|---|---|---|
| 1 | [Mor:robot/audit77/code/titi14.py](https://github.com/beautiti/Mor/blob/4c81ea7408d05b69d8ac399ec2dacecce650e99e/robot/audit77/code/titi14.py) | לא | לא | 2 / 2 | script: machine-state words only, no solver and no state construct |

## קבוצה E: T1b_lp.py ו-t1b_B.py (מודל תועלת לינארית, z3)

**מה יש בתוכן:** מבחן אחר על אותו מעבר X_t → X_{t+1}: האם קיים וקטור משקלים w(c) לכל מחלקת לוח, כך שהמצב הבא תמיד ממקסם w·φ(y) על השכנים. z3 פותר אי-שוויונות לינאריים, ולא נוסחת SAT של מכונה. "planted" כאן הוא פונקציית מטרה לינארית שתולה, לא מכונה שתולה. "states" הם רשומות המערכת (X_t), לא מצבי מכונה.

**מדידה:** לא מודדים מספר מצבי מכונה K. הם בודקים מודל מתחרה (בחירה רציונלית) לאותו מעבר.

| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |
|---|---|---|---|---|---|
| 1 | [Mor:step1749_rebuild/T1b_lp.py](https://github.com/beautiti/Mor/blob/1302f639a2fcabfe027a5cca685baf9aabae565d/step1749_rebuild/T1b_lp.py) | ✍️ sha256 | לא | 0 / 0 | script: machine-state words only, no solver and no state construct |
| 2 | [Mor:step1749_rebuild/T1b_lp.py](https://github.com/beautiti/Mor/blob/4121443140eab58c2251c561fcd750813bea121b/step1749_rebuild/T1b_lp.py)<br>[Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/T1b_lp.py](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__fix-dynamic-system-state-1749-lbkkhg/files/step1749_rebuild/T1b_lp.py) | ✍️ sha256 | לא | 0 / 0 | script: machine-state words only, no solver and no state construct |
| 3 | [Mor:unified_units/T4_rerun/t1b_B.py](https://github.com/beautiti/Mor/blob/dd49ded65d804cb5fdb452850a9f372f4e1a0036/unified_units/T4_rerun/t1b_B.py)<br>[Mor99:three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/t1b_B.py](https://github.com/beautiti/Mor99/blob/d4b43e2383516bd9e05b927831c55e539abee6e0/three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units/T4_rerun/t1b_B.py) | לא | לא | 0 / 0 | script: machine-state words only, no solver and no state construct |

## קבוצה F: deg23_Q.txt (מבחן פולינום)

**מה יש בתוכן:** פלט של deg23_Q.py: האם X_{t+1} הוא פולינום מדרגה 2 או 3 של המצב, תחת הזזה k = 0..6. "k" כאן הוא הזזה של יום בשבוע, ו-"Sat" הוא שבת, בשורה "states per weekday label k=0 (1=Sun..7=Sat)".

**מדידה:** לא מודד מצבי מכונה. הוא בודק מודל מתחרה (מפה פולינומית) לאותו מעבר, והתוצאה היא שאין פולינום כזה (rank מלא).

| # | קישור | ✍️ | נמחק | שורות ריצה מצוטטות: מקור ברשימה / משפט או קטלוג בלבד | נימוק הסוכן |
|---|---|---|---|---|---|
| 1 | [Mor:simplx/deg23/outputs/deg23_Q.txt](https://github.com/beautiti/Mor/blob/c42d15f0a58a9fb9e809ecea33cd439e176d2cbc/simplx/deg23/outputs/deg23_Q.txt) | ✍️ sha256 | לא | 0 / 1 | output with machine-state words but no run line, status, bound or verification |
