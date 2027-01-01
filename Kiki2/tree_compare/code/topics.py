"""Topic (finding) level coverage: for each finding, does each tree contain it? regex searched in TREE.md text (node texts + file names)."""
import re
B='/home/user/Mor/Kiki2/'
M = open(B+'tree/TREE.md').read() + open(B+'tree/COVERAGE.md').read()
A = open(B+'agent/tree/TREE.md').read() + open(B+'agent/tree/TREE_JOURNAL.md').read()
T = [  # level, topic, regex
 ('הגדרות', 'Θ / DN1', r'DN1'), ('הגדרות', 'δ_A, λ_A', r'δ_A'), ('הגדרות', 'AP1', r'AP1'), ('הגדרות', 'הגדרה 9.1 / H_n', r'9\.1'),
 ('הגדרות', 'ρ_beg ∈ H_n (06_LAWS:899)', r'ρ_beg'), ('הגדרות', 'Ψ_Θ (DEFINITIONS_KIM2)', r'Ψ_Θ'), ('הגדרות', 'מעמד אפיסטמי של DN1 (לא ניתן להפרכה)', r'לא יכולים להפריך'),
 ('הגדרות', 'ששת הקלטים (records/06/transitions)', r'06_transitions_full'),
 ('איפוס q0', 'התנגשות צעד ראשון (c8_reset_first_steps)', r'c8_reset_first_steps'), ('איפוס q0', 'a3: התנגשות 2011-03-05/2025-06-28', r'a3_checks'),
 ('איפוס q0', 'a_inputs: 5 זוגות סותרים', r'a_inputs_out'), ('איפוס q0', 'SAT K=13 / K=30', r'K = 30|K=30'), ('איפוס q0', '06_hidden_state: אין איפוס בכל בלוק (26 בלוקים)', r'26 בלוקים'),
 ('איפוס q0', '05_mealy לפי קטע (k≤20 / S2=2)', r'05_mealy_S2'), ('איפוס q0', '05b נקטע', r'05b'), ('איפוס q0', '07_reset_conflict', r'07_reset_conflict'),
 ('איפוס q0', '07_C_alone_and_reset', r'07_C_alone_and_reset'), ('איפוס q0', 't2_c3c', r't2_c3c'),
 ('התחלה חופשית', 'K=13 UNSAT (t2_c1b)', r't2_c1_c1b|t2_c1b'), ('התחלה חופשית', 'K=14–17 (t2_c1d)', r't2_c1d'), ('התחלה חופשית', 'K=17 v0 TIMEOUT', r'TIMEOUT|לא הוכרע'),
 ('התחלה חופשית', 't2_c1e בלי תוצאה', r't2_c1e'), ('התחלה חופשית', 'a2 K=13 DRAT/RUP', r'a2_k13_proof'), ('התחלה חופשית', 'k13 free_canon שוחזר', r'free_canon|REGENERATED'),
 ('התחלה חופשית', 'a2_v0_k17_free נעצר', r'a2_v0_k17_free'), ('התחלה חופשית', 'variant h>7', r'h ?> ?7'),
 ('חסמי קליקה', '411/408/411', r'411'), ('חסמי קליקה', 'a4_verify 0 כשלים', r'a4_verify'), ('חסמי קליקה', 'CAL 258…31', r'258'),
 ('חסמי קליקה', 'L_max: 75,561 ביט ל-411 מצבים', r'75,?561'), ('חסמי קליקה', 'a3 אורך תיאור / L_max', r'L_max'), ('חסמי קליקה', 'מבנה הקליקה Sat→Tue', r'כל 411 המיקומים|הם אותו מעבר: Sat'),
 ('חסמי קליקה', 'sh-2 מונים סותרים', r'sh-2|מונים'),
 ('בלי איפוס (T4)', 'Z3 k≤12, k=13 unknown', r'out_T4_mealy'), ('בלי איפוס (T4)', 'T4_rerun v0 K13–17', r'log_v0_full'), ('בלי איפוס (T4)', 'v2 full K=17 UNKNOWN', r'2,?400'),
 ('בלי איפוס (T4)', 'v2 split K=16,17 UNSAT', r'2,?185'), ('בלי איפוס (T4)', 'היסק split⇒full', r'גורר'), ('בלי איפוס (T4)', 'k13 exact 4×VERIFIED', r'out_check_k13'),
 ('בלי איפוס (T4)', 'CAL 7×VERIFIED', r'CAL_params/out_check'), ('בלי איפוס (T4)', 'TA9: לא שאלת AP1', r'TA9'), ('בלי איפוס (T4)', 'בקרת T4 0/348', r'348'),
 ('לפי קטע', 'B13 חסמים (mealy_test)', r'mealy_test'), ('לפי קטע', 'B13.json (maps3, [מוכח] 168)', r'B13\.json'), ('לפי קטע', 'אוטונומי S1=168 S2=2 S10=218', r'218'),
 ('לפי קטע', 'תיקון "Q אינסופי"', r'אינסופי|not finite|WRONG'),
 ('מערכת כולה', '06_hidden_state 519/760/504/712', r'519'), ('מצבי סיכום', 'Z1 מונה 7 / 113,479,786', r'113,?479,?786'), ('מצבי סיכום', 'קורא 4,556', r'4,?556'),
 ('משתני מצב', 'x כמצב (3 סתירות)', r'X_n|x כמצב'), ('משתני מצב', '(X_n,C_n) סתירה אחת 1981-12-22', r'1981-12-22|סתירה אחת'), ('משתני מצב', 'M202', r'M202'),
 ('משתני מצב', 'D0–D2', r'D2'), ('משתני מצב', 'hidden.py / out_hidden', r'out_hidden'),
 ('זיכרון', 'k* לפי קטע', r'k\*'), ('זיכרון', 'k* = שינון (repeated contexts = 0)', r'repeated contexts|שינון'), ('זיכרון', 'SPEC_DRAFT D2', r'SPEC_DRAFT'), ('זיכרון', 'memory1 ‏+2.365/+2.562', r'2\.365'),
 ('K בסיס', 'A1a לא k-אוטומטי', r'A1a'), ('K בסיס', 'DFA 173 מצבים', r'173'), ('K בסיס', 'inv6: 52 לא הוכרעו', r'52'), ('K בסיס', 'inv6: c2 נשלל', r'automatic_c2'),
 ('K בסיס', 'inv6 V_summary: דפוסים שתולים זוהו', r'שתול זוהה|V_summary'), ('K בסיס', 'inv7: 62 אוטומטים', r'62'), ('K בסיס', 'inv7: טבלת חריגות מול הקבוע', r'חריג'),
 ('K בסיס', 'inv7: 2.7/2.8.json לא נוצרו (MDL לא חושב)', r'2\.7\.json'), ('K בסיס', 'inv7: gap_s3 חסר', r'gap_s3'),
 ('K טווח C', 'אפיני mod K אפס פתרונות', r'mod K'), ('K טווח C', 'סיבוכיות לינארית ≈ n/2', r'n/2'),
 ('השערות אחרות', 'T1 GARP', r'GARP'), ('השערות אחרות', 'T1b שלב A', r'log_t1b_B|t1b_B'), ('השערות אחרות', 'T1b LP 0/1, בקרה exit=124', r'124'),
 ('השערות אחרות', 'cones', r'cones'), ('השערות אחרות', 'deg23 126 תעודות', r'126'), ('השערות אחרות', 'deg23 1503/1748', r'1,?503'), ('השערות אחרות', 'deg23 x_check', r'x_check'),
 ('כלים', 'rupcheck.c / c8_rupcheck v1,v2', r'c8_rupcheck'), ('כלים', 't1/t2 cnf/drat', r't1\.cnf|t1\.drat'), ('כלים', 'kim3 pytest 36/34', r'RESULTS\.txt'),
 ('כלים', 'reproduce_fast.sh', r'reproduce_fast'), ('כלים', 'a_registry', r'a_registry'), ('כלים', 'c8_mealy בלי פלט', r'c8_mealy'),
 ('סיכום', 'טבלת חסמים', r'טבלת חסמים'), ('סיכום', 'כיסוי מול הרשימות (186)', r'תכנים מהרשימות|included_index|186 התכנים'),
]
rows = []; cnt = {'שניהם': 0, 'רק שלי': 0, 'רק הסוכן': 0, 'אף אחד': 0}
for lvl, t, rx in T:
    m = bool(re.search(rx, M)); a = bool(re.search(rx, A))
    k = 'שניהם' if m and a else 'רק שלי' if m else 'רק הסוכן' if a else 'אף אחד'; cnt[k] += 1; rows.append((lvl, t, m, a, k))
for r in rows: print('\t'.join(map(str, r)))
print(cnt, len(T))
