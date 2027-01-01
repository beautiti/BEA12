# robot/automata: סינתזת האוטומטים (77 קבצים) מול נקודת הייחוס titi2

**נקודת הייחוס ונקודת ההשוואה:** מאגר Mor99, ענף `titi2` (‏`angel33/formal_map/SYSTEM_MAP_FORMAL.md`).

**הקבצים שנבדקו:** ‏77 קבצים מ-Mor99/Titi: ‏73 מתמרי Mealy (SAT, ‏DRAT, ‏RUP), ועוד 4 קבצים של 11_transducer.

**סדר העבודה (כפי שהתבקש):**
1. סריקה מהירה של titi2 בנושא אוטומטים, עם שאילתות מתועדות.
2. סריקה מהירה של 77 הקבצים.
3. מסמך הטעויות המהותיות.
4. סינתזה.
5. דוח החלטות.

| קובץ | תוכן |
|---|---|
| [10_INFRA_TITI2_AUTOMATA.md](10_INFRA_TITI2_AUTOMATA.md) | **שלב א:** שאילתות Q1–Q7; ההגדרות המחייבות (δ_A, ‏λ_A, ‏DN1, הגדרה 9.1, ‏AP1); האוטומטים של titi2; אי-התאמות I7 ו-I8 |
| [11_REGISTRY_AUTOMATA.md](11_REGISTRY_AUTOMATA.md) | **שלב ב, תיעוד רישומי:** ‏77 קבצים עם קישורים ל-Mor99 ולמקור ב-Mor, סטטוס וקודים TA1–TA9. גרסת מכונה: [registry_automata.tsv](registry_automata.tsv) |
| [12_CORE_ERRORS_AUTOMATA.md](12_CORE_ERRORS_AUTOMATA.md) | **שלב ג:** חמשת השורשים |
| [13_SYNTHESIS_AUTOMATA.md](13_SYNTHESIS_AUTOMATA.md) | **שלב ד, הסינתזה המלאה:** מה תקין; חסם הקליקה בתוך AP1 (k ≥ 411); חוק הזמן, פונקציית ההזזה, האופרטור והאיפוס; רכיבים שהשתמשו בהגדרות לא נכון |
| [14_DECISIONS_AUTOMATA.md](14_DECISIONS_AUTOMATA.md) | **דוח החלטות:** ‏A-1 עד A-7; החלטה אחת שנדרשת ממך (ה-1); ארבעת העקרונות; גורל החישובים; יומן שאילתות ש-0 עד ש-5 |
| [code/](code/) | ‏`a_inputs.py`, ‏`a2_mealy.py`, ‏`a3_checks.py`, ‏`a4_clique.py`, ‏`a4_verify.py`, ‏`a5_open.py`, ‏`a6_verify_cal.py` (בדיקה עצמאית של קליקות CAL ושל המונים), ‏`a_registry.py` |
| [out/](out/) | הפלטים, כולל הקליקות (`clique_*.json`) ולוג התעודות |

**הרצה מחדש:**
```bash
git -C <Mor99> show origin/titi2:angel33/claude/out/records.csv > records.csv
P=three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/claude__serene-meitner-ufbwlj/files/unified_units
git -C <Mor99> show origin/Titi:$P/06_records_full.csv > 06_records_full.csv
git -C <Mor99> show origin/Titi:$P/06_transitions_full.csv > 06_transitions_full.csv
python3 code/a4_clique.py 06_records_full.csv records.csv
python3 code/a4_verify.py 06_records_full.csv out/clique_v0_411.json
```
‏`a2_mealy.py` דורש `pip install python-sat`. התעודות (`PROOF=<prefix>`) נבדקות עם `c8_rupcheck.c` של Tomi1.
