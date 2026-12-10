"""Content classification of the 14 original Titi files (angel/Tomi1, angel/Tomi2) among the 77.
Same K codes as copies63.py where the content is the same kind; new codes K14-K15 where it is new.
Writes ../TITI14_CATEGORIES.md, ../titi14_categories.tsv, ../titi14_categories.xlsx"""
import collections
BASE='https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/'
CAT={
'K02':('אוטומטים','ביקורת שיטה: מכונה שתולה','הקידוד מקבל פלט של מכונה ידועה בת 3 מצבים ובודק שהיא נמצאת ב-k = 3 ולא ב-k = 2'),
'K05':('אימות','בודק RUP עצמאי לתעודות DRAT','קוד C ובינארי שבודקים שכל lemma נובע ב-RUP ושנגזר הסעיף הריק; מחיקות לא נבדקות'),
'K14':('אוטומטים','מכונת Mealy על C עם איפוס זיכרון בבלוקים','SAT (CaDiCaL): מכונה אחת (T, O) לכל הבלוקים; מעבר פער לא מאולץ; בתחילת בלוק המצב הוא q₀ (איפוס) או מצב שרירותי (התחלה חופשית); קלט v0 = (φ, h) או v2 = לוח B (יום→יום, h, cls); פלט C_{n+1}'),
'K15':('אוטומטים','עדות ישירה: הצעד הראשון אחרי כל איפוס','ללא פותר: רשימת הקלט והפלט של הצעד הראשון והשני בכל אחד מ-8 בלוקי S11 (פער h ≥ 7)'),
}
F=[ # file, folder, cat, kind, produced_by, reset_mode, what it actually does / shows, run_status, sha, size
('c8_mealy.py','angel/Tomi1/computations','K14','קוד','—','מצבים: global (אין איפוס); per_segment_reset (q₀ בכל חילוף משטר); seg:Sx; S11; S11_reset (q₀ בכל h ≥ 7); S11_reset:i (בלוק אחד); S11_free / per_segment_free (מצב שרירותי)',
 'מקודד את השאלה "האם יש מכונת Mealy עם k מצבים" על רשימת בלוקים, עם שבירת סימטריה לפי הופעה ראשונה; בודק פתרון SAT בסימולציה; ב-UNSAT עם proof כותב cnf/drat. נתונים: עמודות date, segment, Abc ו-cls מקובץ t6 (רק ל-S11). h מחושב בין רשומות עוקבות',
 'אין במאגר קובץ פלט של הרצה ישירה ואין קובצי cnf/drat שלו; משמש כספרייה ל-c8_control ול-c8_reset_first_steps','76e0f550',6778),
('c8_control.py','angel/Tomi1/computations','K02','קוד','—','S11 (ללא איפוס), S11_reset (q₀), S11_free (מצב התחלה תלוי בלוק)',
 'מחליף את C ב-S11 בפלט של מכונה שתולה בת 3 מצבים (קלט v0) ומריץ את c8_mealy ב-k = 2, 3','יש פלט תואם','3d13cd66',1503),
('c8_control_out.txt','angel/Tomi1/computations','K02','פלט / לוג','c8_control.py','כמו בקוד',
 'בכל 3 המצבים: k = 2 UNSAT, ‏k = 3 SAT; סימולציה: 1748/1748 (S11), ‏1741/1741 (S11_reset, ‏S11_free)','—','380a06f8',329),
('c8_reset_first_steps.py','angel/Tomi1/computations','K15','קוד','—','S11_reset',
 'מדפיס לכל בלוק את התאריך שבו הוא מתחיל, את הקלט והפלט C של הצעד הראשון ואת הצעד השני, ב-v0 וב-v2','יש פלט תואם','dc65eba5',554),
('c8_reset_first_steps_out.txt','angel/Tomi1/computations','K15','פלט / לוג','c8_reset_first_steps.py','S11_reset',
 '8 בלוקים, 2 מהם (2020-04-25, ‏2025-06-21) של רשומה אחת. 4 בלוקים (2011-03-05, ‏2020-05-02, ‏2025-06-28, ‏2026-03-07) מתחילים באותו קלט (Sat, 3) ב-v0 ובאותו קלט (Sat, Tue, 3, regular) ב-v2, עם פלט C = 3, 1, 6, 6. לכן אין מכונה שמתאפסת ל-q₀ בשום k','—','b0d41b99',1649),
('c8_rupcheck.c','angel/Tomi1/computations','K05','קוד','—','—',
 'גרסה v2 של בודק RUP: lemma שהוא unit ברמה העליונה מופץ. קוד שונה מ-checker/rupcheck.c של serene-meitner, ואינו עותק','מקור הבינארי c8_rupcheck; אין במאגר פלט בדיקה שלו','bbf52fac',4629),
('c8_rupcheck','angel/Tomi1/computations','K05','בינארי','c8_rupcheck.c','—',
 'ELF x86-64; המחרוזות שלו ("lemma falsified at top level", ‏"formula refuted at top level") קיימות רק ב-c8_rupcheck.c','—','8e41be35',17304),
('t2_c1_mealy_reset.py','angel/Tomi2/computations','K14','קוד','—','q₀ בכל אחד מ-8 בלוקים (h ≥ 7)',
 'הקידוד של t4_exact13 עם שני שינויים: q₀ בתחילת כל בלוק, ו-7 מעברי הפער לא מאולצים. אילוצי Adm והקפאה אופציונליים (CONSTR). נתונים: 06_records_full.csv (מחלקת comp1, ‏phi לפי isoweekday)','יש פלט תואם (t2_c1_c1b_out)','ca452b17',3941),
('t2_c1b_mealy_freestart.py','angel/Tomi2/computations','K14','קוד','—','מצב שרירותי בתחילת כל בלוק; רק t = 0 מסומן q₀',
 'זהה ל-t2_c1_mealy_reset.py חוץ משלוש שורות: אילוץ ההתחלה, הסימולציה ושם הפלט','יש פלט תואם (t2_c1_c1b_out)','90da1a47',3991),
('t2_c1_c1b_out.txt','angel/Tomi2/computations','K14','פלט / לוג','t2_c1_mealy_reset.py + t2_c1b_mealy_freestart.py','q₀ וגם התחלה חופשית',
 'k = 13, ‏8 בלוקים, 1,741 צעדים מאולצים: reset v0/v2 UNSAT; ‏freestart v0/v2 UNSAT, עם שבירת סימטריה ובלעדיה; כולל את קלט ההתחלה של כל בלוק','—','0766e417',1521),
('t2_c1c_mealy_all.py','angel/Tomi2/computations','K14','קוד','—','RESET ∈ {q0, free} × GAPS ∈ {h ≥ 7: ‏8 בלוקים, ‏h > 7: ‏6 בלוקים}',
 'כל הצירופים, ומצב planted: מכונה שתולה בת 3 מצבים עם אותו כלל איפוס (T = (q + b) mod 3, ‏O = (2q + b) mod 7). בלי אילוצי Adm','יש פלט תואם (t2_c1c_out, ‏t2_c1d_out)','bad8e402',2916),
('t2_c1c_out.txt','angel/Tomi2/computations','K14','פלט / לוג','t2_c1c_mealy_all.py','q₀ וגם התחלה חופשית; h ≥ 7 וגם h > 7',
 '8 שורות בקרה שתולה (k = 3 SAT, ‏k = 2 UNSAT) ו-6 שורות על הנתונים: q₀ ב-k = 13 וב-k = 30, והתחלה חופשית ב-k = 13 עם h > 7. כולן UNSAT','—','d56a9ef1',1506),
('t2_c1d_out_k14_17.txt','angel/Tomi2/computations','K14','פלט / לוג','t2_c1c_mealy_all.py','התחלה חופשית, h ≥ 7',
 'k = 14–16: ‏UNSAT ב-v0 וב-v2. ‏k = 17: ב-v2 UNSAT (1,163 שניות), ב-v0 TIMEOUT של 1,200 שניות (לא הוכרע)','—','b5a8bdd2',847),
('t2_c1e_out_k17_v0_notimeout.txt','angel/Tomi2/computations','K14','פלט / לוג','t2_c1c_mealy_all.py (לפי שם הקובץ)','התחלה חופשית, h ≥ 7',
 'שורה אחת: הודעה שההרצה החוזרת של v0, ‏k = 17, ללא מגבלת זמן התחילה ב-2026-12-01 16:17:26 UTC. אין בקובץ תוצאה','הריצה התחילה; אין תוצאה','927c0a1b',135),
]
rows=[dict(file=f,folder=d,cat=k,kind=ki,prod=p,mode=m,what=w,status=s,sha=h,size=z,link=BASE+d+'/'+f) for f,d,k,ki,p,m,w,s,h,z in F]
rows.sort(key=lambda r:(r['cat'],r['folder'],r['file']))
cnt=collections.Counter(r['cat'] for r in rows); gc=collections.Counter(CAT[r['cat']][0] for r in rows)
cols=['#','קוד','קבוצה','קטגוריה','קובץ','תיקייה','סוג','מופק על ידי','משטר איפוס בפועל','מה הקובץ עושה או מראה בפועל','מצב הרצה','blob','גודל (בתים)','סיווג Titi קודם','קישור']
T=[cols]+[[i,r['cat'],CAT[r['cat']][0],CAT[r['cat']][1],r['file'],r['folder'],r['kind'],r['prod'],r['mode'],r['what'],r['status'],r['sha'],r['size'],'B01',r['link']] for i,r in enumerate(rows,1)]
open('../titi14_categories.tsv','w').write('\n'.join('\t'.join(map(str,t)) for t in T)+'\n')
import openpyxl
from openpyxl.styles import Font,Alignment
wb=openpyxl.Workbook(); ws=wb.active; ws.title='קבצים'
for t in T: ws.append(t)
for c in ws[1]: c.font=Font(bold=True)
for row in ws.iter_rows(min_row=2):
    c=row[14]; c.hyperlink=c.value; c.value='קישור'; c.font=Font(color='0563C1',underline='single')
ws2=wb.create_sheet('קטגוריות'); ws2.append(['קוד','קבוצה','קטגוריה','תיאור','קבצים'])
for k,(g,n,d) in CAT.items(): ws2.append([k,g,n,d,cnt[k]])
ws3=wb.create_sheet('סיכום'); ws3.append(['קבוצה','קבצים'])
for g,v in gc.most_common(): ws3.append([g,v])
for w in (ws,ws2,ws3):
    w.sheet_view.rightToLeft=True
    for c in w[1]: c.font=Font(bold=True)
    for col in w.columns: w.column_dimensions[col[0].column_letter].width=min(60,max(10,max(len(str(c.value or '')) for c in col)//1.3))
    for row in w.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save('../titi14_categories.xlsx')
L=['# מיפוי 14 הקבצים המקוריים של Titi לקטגוריות לפי התוכן בפועל','',
'**מה זה:** 14 מתוך 77 הקבצים אינם עותקים. הם נכתבו ב-Titi עצמו: 7 ב-`angel/Tomi1/computations/` (c8_*) ו-7 ב-`angel/Tomi2/computations/` (t2_c1*).',
'- בסיווג Titi הקודם כל ה-14 סווגו B01.',
'- כל קובץ נקרא במלואו. הקודים זהים לאלה של [COPIES63_CATEGORIES.md](COPIES63_CATEGORIES.md) כשהתוכן מאותו סוג. K14 ו-K15 חדשים.',
'','**גרסאות מכונה:** [titi14_categories.xlsx](titi14_categories.xlsx) ו-[titi14_categories.tsv](titi14_categories.tsv).','',
'## 1. הקטגוריות','','| קוד | קבוצה | קטגוריה | תיאור | קבצים |','|---|---|---|---|---|']
for k,(g,n,d) in CAT.items(): L.append(f'| {k} | {g} | {n} | {d} | {cnt[k]} |')
L+=['','**ההבדל מה-63:** בכל 63 העותקים חיפוש המכונה רץ על מסלול רציף אחד בלי איפוס (K01, K03, K04, K07). כל 14 הקבצים כאן מחלקים את המסלול לבלוקים לפי פער h ≥ 7, ‏h > 7 או חילוף משטר.','',
'## 2. כל הקבצים','','| # | קוד | קובץ | תיקייה | סוג | מופק על ידי | משטר איפוס | מה הקובץ עושה או מראה | מצב הרצה | קישור |','|---|---|---|---|---|---|---|---|---|---|']
for i,r in enumerate(rows,1):
    L.append(f"| {i} | {r['cat']} | {r['file']} | {r['folder'].replace('angel/','')} | {r['kind']} | {r['prod']} | {r['mode']} | {r['what']} | {r['status']} | [Mor99]({r['link']}) |")
L+=['','## 3. עובדות שעלו מהקריאה','',
'1. **c8_mealy.py לא הורץ ישירות.** אין במאגר פלט של הרצה ישירה שלו, ואין קובצי cnf/drat שלו. הוא משמש רק כספרייה לבקרה ולרשימת הצעדים הראשונים. הדוחות של Tomi1 (`TOMI1_GAPS_DECISIONS_CONTRADICTIONS.md` G3.3 ו-§3א, ‏`TOMI1_RUN_RECORD.md` שורה 27) כותבים שמתמר עם איפוס "לא נבדק — אין פותר SAT", ולא מזכירים את קובצי c8.',
'2. **השלילה של איפוס ל-q₀ לא תלויה בפותר.** היא נובעת ישירות מ-`c8_reset_first_steps_out.txt`: אותו קלט ראשון בתחילת 4 בלוקים, עם 3 ערכי C שונים. אותה עדות מופיעה ב-`t2_c1_c1b_out.txt` (מעברים 0, 1002, 1587, 1669).',
'3. **התחלה חופשית לא נשללה לכל k.** היא נשללה עד k = 16 בשני הקלטים, ועד k = 17 רק בקלט v2. בקלט v0 ב-k = 17 לא הוכרע: היה TIMEOUT, וההרצה החוזרת (`t2_c1e`) תיעדה רק את ההתחלה שלה.',
'4. **Tomi2 קורא את 06_records_full.csv.** בקובץ הזה המחלקה היא comp1 (1517/88/144), שונה מהקובץ הקנוני ב-22 רשומות, ו-phi מחושב לפי isoweekday. זה משפיע על הסמל ב-v2 (שבו cls הוא חלק מהקלט). ב-v0 הסמל אינו כולל cls.',
'5. **c8_rupcheck.c אינו עותק של בודק ה-RUP מ-serene-meitner.** זו גרסה אחרת שמפיצה lemma-ים שהם unit ברמה העליונה. אין במאגר פלט של בדיקה שהוא ביצע.']
open('../TITI14_CATEGORIES.md','w').write('\n'.join(L)+'\n')
print(dict(cnt),dict(gc))
