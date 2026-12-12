# AGENT2 — יומן כיסוי קריאה

נלווה ל-`AGENT2_MACHINE_CONDITIONS.md`. מקורות ה-blobs: מטמון ה-blobs לקריאה בלבד, ‏`allblobs/{Mor,mor99,x}`. ה-"blob" בטבלה הוא תחילית ה-SHA. "מלא" = כל השורות נקראו. "חלקי" = רק השורות שצוינו נקראו. "נפתח" = נפתח בלי קריאה רציפה.

## א. תיעוד קיים בתיקייה הזו (שימוש חוזר, בלי חיפוש חוזר)

| קובץ | כיסוי |
|---|---|
| CLAUDE_MAIN.md | מלא |
| AGENT.md | מלא |
| CLAUDE_MEALY17.md | מלא |
| AGENT_MEALY17.md | מלא |
| AGENT_SKEW_MEALY.md | חלקי: 150 השורות הראשונות והזנב |
| CLAUDE_MACHINE_NAME.md | מלא |
| AGENT_MACHINE_NAME.md | מלא |
| PROGRESS_MEALY17.md | מלא |
| CLAUDE_MACHINE_CONDITIONS.md | **לא נקרא** (לפי ההוראה) |

## ב. סקריפטים ופלטים גולמיים

| מזהה | קובץ (blob, קומיט) | כיסוי |
|---|---|---|
| R1 | A7_skew_product.py (f6a02c18, Mor c8bf8af) | מלא (188 שורות) |
| R2 | A7_skew_product_output.txt (4fb7ef97) | מלא (54 שורות) |
| R3 | 10_identity.py (12ebfe8d) | חלקי: שורות 1–60, 150–175, 236–388 |
| R4 | 10_identity.txt (eafa3064) | מלא (252 שורות). שורות 190 ו-249 נקראו עד תו 400 |
| R5 | math_axioms.py (6f8793dd) | מלא |
| R6 | math_axioms.txt (6c3fedfe) | מלא |
| R7 | W2_weighted.py (6681f7ec) | מלא |
| R8 | W2_weighted.txt (d8decd7b) | מלא |
| R10 | robot/laws/verify_out.txt (c5eec996) | מלא (118 שורות). **הסקריפט שמפיק אותו לא נקרא** |
| R11 | A0_alphabet_output.txt (1b871462) | מלא |
| R12 | kim3/skew.py (4aeda684, da02014) | מלא (57 שורות) |
| R13 | spec/FORMAL_SPEC.md (60d8f877, 071e9ee) | חלקי: שורות 88–110, 250–262 |
| R14 | DEFINITIONS_KIM2.md (74de84f6, 3135a2d) | חלקי: שורות 320–336 |
| R15 | 4_time_layer_v6.txt (f65a8d2f, ‏6,159 שורות) | חלקי: שורות 1–12, 1640–1665, ‏grep על "[4.10]", "DECISION" ו-"Theta reduction" (118 שורות). **הסקריפט 4_time_layer_v6.py (3307dd4e) לא נקרא** |
| R16 | 11_transducer.py (8abf6d0f) | מלא |
| R17 | out_11_transducer.txt (f3e139ba) | מלא |
| R18 | a4_clique.py (dac17767, Mor 7547069) | מלא |
| R19 | a4_verify.py (ae79dd1b) | מלא |
| R20 | a4_clique_out.txt (8ac407ab) | מלא |
| R21 | 07_reset_conflict.out (mor99 2cd6b28b, 6dd4220) | מלא |
| R22 | joint_check.txt (d820f928) | מלא |
| R23 | kim3/sat.py (865e3cb3) | חלקי: שורות 1–20 |
| R24 | P_plantA_ranks.py (db70ee68) | מלא |
| R25 | 06_LAWS_DEFINITIONS_S.md (bf260c55, דוח) | חלקי: שורות 601–672 ושורות grep. הטענות שלא אומתו מסומנות [ד] במסמך |
| — | laws_review/main/recompute/sft_check.py ו-sft_check.txt | מלא. הורץ מחדש והפלט זהה בייט-לבייט: agent2/out/sft_check_rerun.txt |
| — | system_identity/REPORT.md | נפתח: שורה 138 בלבד ("הזזה מלאה על 3 סמלים"). [ד→ג] |

## ג. כלים ופלטים שלי (`Kiki2/agent2/`)

| קובץ | תוכן |
|---|---|
| code/scan2.py | סורק אובייקטים, 15 קבוצות תבניות, על כל ה-blobs של Mor ‏(8,555) ו-Mor99 ‏(2,965). שלב x/ נעצר אחרי 1,907 מתוך 8,843 קבצים |
| code/scan2x.py | סריקה מלאה של x/ ‏(8,843) באותן תבניות, עם סינון מוקדם ב-grep ‏-P |
| out/hits2.tsv.gz | 110,918 שורות התאמה (topic, repo, blob, path, line, text) |
| out/hits2_summary.txt | ספירות לפי קבוצה, ורשימת השורות עם מונחי SCT מדויקים (18) |
| code/verify_machine.py → out/verify_machine.txt | ‏E0–E18: חישוב מחדש מ-06_records_full.csv ‏(1,749 שורות) |
| out/sft_check_rerun.txt | הרצה חוזרת של sft_check.py |

## ד. סקירת התאמות
- **נבדק שורה-שורה:** הקבוצות full_shift ‏(25), ‏event_alphabet ‏(38), ו-18 שורות מונחי ה-SCT המדויקים.
- **נדגם לפי נתיב ותוכן:** שאר הקבוצות, כדי לאתר מקורות. המקורות שנבחרו נקראו לפי הטבלה בסעיף ב.
