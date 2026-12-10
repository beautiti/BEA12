"""Content classification of the 63 copies (Mor -> Mor99/Titi corpus). args: copies63_meta.tsv rows2.json
meta columns: path, Mor branch, path in branch, blob sha, same/DIFF vs Mor original, size.
Writes ../COPIES63_CATEGORIES.md, ../copies63_categories.tsv, ../copies63_categories.xlsx"""
import sys,json,collections
MOR99='https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/'
SHA={'claude/fix-dynamic-system-state-1749-lbkkhg':'6e02a9d2ad0f612035bcbda3e3ef1ac0afb207e9','claude/serene-meitner-ufbwlj':'95715cf79714a16504b1f7d2ded5cb95cff3faa5','claude/github-documentation-system-pm8w4q':'014263ef60abaf68c608f3d0f5b9742c9d646562'}
CAT={
'K01':('אוטומטים','מכונת Mealy מינימלית, T4 המקורי (Z3)','קלט (φ_t, Δ_{t+1}), פלט C_{t+1}; מסלול S11 אחד, q₀ קבוע, אימון עד שורה 1,400; חסם MDL משלו (k ≤ 22); k ≤ 12 UNSAT, k = 13 unknown אחרי 1,218 שניות'),
'K02':('אוטומטים','ביקורת שיטה: מכונה שתולה / נתוני ביקורת','בדיקה שהקידוד מוצא מכונה ידועה: T4 --control (UNSAT k = 2, SAT k = 3, "כפויים 0/348"); t4_control = t4_sb על control_records.csv, שבו C הוחלף ב-1,473 שורות'),
'K03':('אוטומטים','סריקת k עם CaDiCaL ושבירת סימטריה (T4 מחדש)','t4_sb: אותה שאלה כמו T4, קידוד CNF חדש; v0 / v2 (לוח B: יום→יום, h, cls), full / split; run.sh מריץ k עולה עד SAT או 2,400 שניות; לוגים: UNSAT עד k = 17, v2 full ב-k = 17 unknown'),
'K04':('אוטומטים','k = 13 מדויק עם תעודות DRAT','t4_exact13: k = 13 בלבד, אילוצי Adm (C ≤ x₄, j ≤ 3) והקפאה ΔC = 0 אופציונליים, 3 פותרים; run13.sh מריץ 7 תצורות; 4 זוגות CNF/DRAT (gz) לתצורות שהוכרעו UNSAT'),
'K05':('אימות','בודק RUP עצמאי לתעודות DRAT','rupcheck.c (קוד C) והבינארי שלו: בודק שכל lemma נובע ב-RUP ושנגזר הסעיף הריק, ומתעלם ממחיקות; t1/t2 = בדיקה עצמית (נוסחה תקינה / lemma שגוי); out_check_k13 = VERIFIED ל-4 התעודות'),
'K06':('זמן','פרמטרי הלוח העברי: תלות פונקציונלית ויחס אפיני','cal_fd: 11 פרמטרים של לוח B בתאריך n+1 (יום, חודש, שנה מעוברת, אורך שנה, ראש השנה, מחזור מטוני…) כמפתח, לבד או עם C_n / מחלקת B; יעדים C_{n+1}, ΔC, j, Q, Y, m; בדיקת סתירות + קשר אפיני מעל GF(7) ו-ℚ'),
'K07':('אוטומטים','פרמטר לוח עברי כקלט למכונת Mealy, k = 13 עם DRAT','t4_cal13 = t4_exact13 שהסמל שלו מורחב בפרמטר לוח אחד; runcal.sh מריץ 7 פרמטרים ובודק כל תעודה ב-rupcheck; 7 זוגות CNF/DRAT; log_cal13 = UNSAT בכל 7; out_check = VERIFIED'),
'K08':('חוק המעבר','העדפה נגלית (GARP) ו-argmax של תועלת על N_J1 (T1B)','t1b_B: מצב נבחר חייב לנצח כל חלופה בשכונה N_J1 = {|x_y ∩ x_t| ≥ 1} בתוך מסיכת Ω (16,211,398); תועלת w(c)·(m, m²) לכל מחלקת B; שלב A: מחזורי העדפות (SCC) בכל אחת מ-5 המחלקות'),
'K09':('גאומטריה','קונוסים והפרדה ליניארית של מחלקות צעד (LP)','cones: v_n = m_{n+1} − m_n; לכל קבוצת צעדים בודק אם קיים a עם a·v ≥ 1 (קונוס אמיתי), ולזוגות קבוצות הפרדה ליניארית ממש; scipy linprog'),
'K10':('חוק המעבר','מונים כמצב חבוי (G007) ומרחקי הקפאה–אירוע','hidden: מוני added / replaced מצטברים (233 מצבים) כמפתח, עם C_n, מחלקה ו-cls; סופר הקשרים חוזרים וסותרים ליעדים C, ΔC, Δz mod 7, j, Q, Y; בנוסף מרחק באינדקס מכל הקפאה ΔC = 0 לאירוע חריג, ופילוח ההקפאות'),
'K11':('ספירה וזהויות','בדיקות סטטיות של מרחב המצבים והקידודים','space_check: rank קולקסיקוגרפי מול לקסיקוגרפי, z = 7·colex + C − 1, TOOL4 בשני הסדרים, |D| = 7·C(37,6), |Φ(D)| = 10,898,616, מסיכות M4 ו-Ω ותמונותיהן, והמספר 1.0018'),
'K12':('חוק המעבר','מתמר בחלון היסטוריה של 3 שורות (τ_n)','11_transducer: כמה ערכי x_{n+1} באים מ-x_n ∪ x_{n−1} ∪ x_{n−2}; תבנית מקור לכל רכיב (4⁶ אפשרויות, 775 נצפו); האם τ_n נקבע ממפתחות (φ, Δ), ‏(x_n, …); אימון 1,500 / מבחן 248'),
'K13':('סינתזה','דוחות על החישובים','07: T4 מחדש, T1B, זיכרון מסדר k, קונוסים, מונים, 232 הקפאות (מסכם את K03, K08–K10); 08: הוכחת k = 13 ובדיקת התעודות (מסכם את K04–K05)'),
}
def cat(sub):
    n=sub.split('/')[-1]
    if n in('T4_mealy.py','out_T4_mealy.txt'): return 'K01'
    if n in('out_T4_control.txt','t4_control.py','control_records.csv'): return 'K02'
    if n in('t4_sb.py','run.sh') or n.startswith('log_v'): return 'K03'
    if n in('t4_exact13.py','run13.sh','log_k13_exact.txt') or ('T4_rerun/k13_' in sub): return 'K04'
    if '/checker/' in sub: return 'K05'
    if n in('cal_fd.py','out_cal_fd.md'): return 'K06'
    if 'CAL_params/' in sub: return 'K07'
    if 't1b_B' in n: return 'K08'
    if 'cones' in n: return 'K09'
    if 'hidden' in n: return 'K10'
    if 'space_check' in n: return 'K11'
    if '11_transducer' in n: return 'K12'
    if n.endswith('.md') and n[:2] in('07','08'): return 'K13'
    raise ValueError(sub)
def kind(n):
    if n.endswith(('.cnf.gz','.drat.gz','.cnf','.drat')): return 'תעודת SAT / נוסחת CNF'
    if n.endswith(('.py','.c','.sh')): return 'קוד'
    if n=='rupcheck': return 'בינארי'
    if n.endswith('.md'): return 'דוח'
    if n.endswith('.csv'): return 'נתונים'
    return 'פלט / לוג'
PROD={'out_T4_mealy.txt':'T4_mealy.py','out_T4_control.txt':'T4_mealy.py --control','log_v0_full.txt':'run.sh → t4_sb.py','log_v0_split.txt':'run.sh → t4_sb.py','log_v2_full.txt':'run.sh → t4_sb.py','log_v2_split.txt':'run.sh → t4_sb.py',
 'log_k13_exact.txt':'run13.sh → t4_exact13.py','out_check_k13.txt':'rupcheck','log_cal13.txt':'runcal.sh → t4_cal13.py','out_check.txt':'runcal.sh → rupcheck','out_cal_fd.md':'cal_fd.py','log_t1b_B.txt':'t1b_B.py',
 'out_cones.txt':'cones.py','out_hidden.txt':'hidden.py','out_space_check.txt':'space_check.py','out_11_transducer.txt':'11_transducer.py','rupcheck':'rupcheck.c'}
old={x['path']:(x['code'],x['category']) for x in json.load(open(sys.argv[2]))}
rows=[]
for l in open(sys.argv[1]):
    p,br,sub,h,same,sz=l.rstrip('\n').split('\t'); n=sub.split('/')[-1]; k=cat(sub)
    if n.endswith(('.cnf.gz','.drat.gz')): prod='t4_exact13.py proof' if 'T4_rerun' in sub else 't4_cal13.py proof (runcal.sh)'
    elif n in('t1.cnf','t1.drat','t2.cnf','t2.drat'): prod='בדיקה עצמית של rupcheck (ידני)'
    else: prod=PROD.get(n,'—')
    if kind(n)=='קוד':
        st={'t4_control.py':'אין קובץ פלט בתיקייה; התוצאה מדווחת ב-07 §1','c':'—'}.get(n,'יש פלט תואם')
    else: st='—'
    dup=''
    rows.append(dict(cat=k,group=CAT[k][0],catname=CAT[k][1],file=n,folder='/'.join(sub.split('/')[:-1]),branch=br,kind=kind(n),produced_by=prod,run_status=st,
                     identical=('זהה למקור' if same=='same' else 'שונה'),size=int(sz),old=old.get(p,('',''))[0],sha=h,
                     l99=MOR99+p.replace('(','%28').replace(')','%29'),lmor=f"https://github.com/beautiti/Mor/blob/{SHA[br]}/{sub}".replace('(','%28').replace(')','%29')))
byh=collections.defaultdict(list)
for r in rows: byh[r['sha']].append(r)
for h,rs in byh.items():
    if len(rs)>1:
        for r in rs[1:]: r['dup']=f"עותק זהה של {rs[0]['branch']}/{rs[0]['folder']}/{rs[0]['file']}"
for r in rows: r.setdefault('dup','')
rows.sort(key=lambda r:(r['cat'],r['folder'],r['file']))
# outputs
cols=['#','קוד','קבוצה','קטגוריה','קובץ','תיקייה (בענף המקור)','ענף המקור ב-Mor','סוג','מופק על ידי','מצב הרצה','כפילות','זהות למקור','גודל (בתים)','סיווג Titi קודם','קישור Mor99/Titi','קישור למקור ב-Mor']
T=[cols]
for i,r in enumerate(rows,1): T.append([i,r['cat'],r['group'],r['catname'],r['file'],r['folder'],r['branch'],r['kind'],r['produced_by'],r['run_status'],r['dup'],r['identical'],r['size'],r['old'],r['l99'],r['lmor']])
open('../copies63_categories.tsv','w').write('\n'.join('\t'.join(map(str,t)) for t in T)+'\n')
import openpyxl
from openpyxl.styles import Font,Alignment
wb=openpyxl.Workbook(); ws=wb.active; ws.title='קבצים'; ws.sheet_view.rightToLeft=True
for t in T: ws.append(t)
for c in ws[1]: c.font=Font(bold=True)
for row in ws.iter_rows(min_row=2):
    for c in row[14:16]:
        if c.value: c.hyperlink=c.value; c.value='קישור'; c.font=Font(color='0563C1',underline='single')
ws2=wb.create_sheet('קטגוריות'); ws2.sheet_view.rightToLeft=True
ws2.append(['קוד','קבוצה','קטגוריה','מה הקבצים מחשבים בפועל','קבצים']); [setattr(c,'font',Font(bold=True)) for c in ws2[1]]
cnt=collections.Counter(r['cat'] for r in rows)
for k,(g,nm,d) in CAT.items(): ws2.append([k,g,nm,d,cnt[k]])
ws3=wb.create_sheet('סיכום'); ws3.sheet_view.rightToLeft=True
ws3.append(['קבוצה','קבצים']); [setattr(c,'font',Font(bold=True)) for c in ws3[1]]
gc=collections.Counter(r['group'] for r in rows)
for g,v in gc.most_common(): ws3.append([g,v])
for w in (ws,ws2,ws3):
    for col in w.columns: w.column_dimensions[col[0].column_letter].width=min(60,max(10,max(len(str(c.value or '')) for c in col)//1.3))
    for row in w.iter_rows():
        for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save('../copies63_categories.xlsx')
# markdown
L=['# מיפוי 63 העותקים לקטגוריות לפי התוכן בפועל','',
'**מה זה:** ‏63 מתוך 77 קובצי האוטומטים הם עותקים של קבצים מ-Mor, ששמורים ב-Mor99/Titi בתיקייה `three_agents_analysis_2026-11-22_to_2026-12-01/working_materials/corpus/Mor/`.',
'',
'**הבדיקה:** כל קובץ נקרא, והקטגוריה נקבעה לפי מה שהוא מחשב בפועל.',
'- בסיווג Titi הקודם 61 מהם סווגו B01 ("מתמר Mealy") ו-2 סווגו B02. הסיווג החדש מפריד בין מה שהוא באמת אוטומט לבין מה שאינו.',
f"- **כל 63 העותקים זהים בית-בבית למקור** בענף שלהם ב-Mor (השוואת git blob): {sum(r['identical']=='זהה למקור' for r in rows)}/63.",
'','**גרסאות מכונה:** [copies63_categories.xlsx](copies63_categories.xlsx) (שלושה גיליונות: קבצים, קטגוריות, סיכום) ו-[copies63_categories.tsv](copies63_categories.tsv).','',
'## 1. הקטגוריות','','| קוד | קבוצה | קטגוריה | מה הקבצים מחשבים בפועל | קבצים |','|---|---|---|---|---|']
for k,(g,nm,d) in CAT.items(): L.append(f'| {k} | {g} | {nm} | {d} | {cnt[k]} |')
L+=['','## 2. לפי קבוצה','','| קבוצה | קבצים | קטגוריות |','|---|---|---|']
for g,v in gc.most_common(): L.append(f"| {g} | {v} | {', '.join(k for k in CAT if CAT[k][0]==g)} |")
L+=['','## 3. לפי ענף המקור ב-Mor','','| ענף | קבצים | קטגוריות |','|---|---|---|']
bc=collections.defaultdict(list)
for r in rows: bc[r['branch']].append(r['cat'])
for b,v in bc.items(): L.append(f"| `{b}` | {len(v)} | {', '.join(sorted(set(v)))} |")
L+=['','## 4. כל הקבצים','','| # | קוד | קובץ | תיקייה | ענף המקור | סוג | מופק על ידי | מצב הרצה | כפילות | Mor99 | מקור |','|---|---|---|---|---|---|---|---|---|---|---|']
for i,r in enumerate(rows,1):
    L.append(f"| {i} | {r['cat']} | {r['file']} | {r['folder']} | {r['branch'].replace('claude/','')} | {r['kind']} | {r['produced_by']} | {r['run_status']} | {r['dup'] or '—'} | [Mor99]({r['l99']}) | [Mor]({r['lmor']}) |")
open('../COPIES63_CATEGORIES.md','w').write('\n'.join(L)+'\n')
print(dict(cnt)); print(dict(gc))
