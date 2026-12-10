import re
files=[l.rstrip('\n').split('\t') for l in open('b2_files.tsv')]
FR,RI,SV,PR='FULL_READ','RERUN_IDENTICAL','SCRIPT_VERIFIED','PARTIAL'
def st(f):
    b=f.split('/')[-1]
    if f.endswith('.xlsx') and 'uploads' in f: return PR,'נקראו השורות הראשונות של כל גיליון; 173 הבדיקות נספרו; התוכן לא נקרא תא־תא'
    if f.endswith('.xlsx'): return SV,'נטען במלואו (4,558 שורות) ע״י common.py; raw ו־agent data זהים בבתים'
    if f.endswith('.tar.gz'): return SV,'חולץ: 66/66 קבצים זהים בבתים לתיקייה blind_audit/'
    if b=='MANIFEST.sha256': return SV,'sha256sum -c: 41/41 OK'
    if '/tests/T' in f: return SV,'הוכח בסקריפט: shebang + common.py + gen/'+b+' + main guard (19/19); התוכן נקרא דרך common+gen'
    if f.endswith('outputs/T07.txt'): return SV,'1,749/1,749 שורות אומתו בסקריפט; שורות פתיחה/סיום נקראו; הרצה חוזרת זהה'
    if '/outputs/T' in f: return FR,'נקרא במלואו; הרצה חוזרת זהה בבתים (19/19)'
    if b=='PASS.md': return SV,'201/201 השורות המועתקות אומתו בסקריפט מול המקור'
    if 'uploads/' in f and f.endswith('.csv'): return SV,'table7 == W328 בסדר הפוך; קובצי alt/combos תואמים (סקריפט)'
    if b in('stage2_traces.txt','stage2_formal_traces.txt'): return RI,'הרצה חוזרת זהה בבתים; נקראו רשומות פתיחה/סיום בלבד, לא שורה־שורה'
    if b=='STAGE2_STEPS.md': return RI,'קובץ פלט שנוצר מקוד; הרצה חוזרת זהה בבתים; לא נקרא שורה־שורה'
    if f.startswith('analysis_scripts/generator/') and (b.endswith('.csv') or b.endswith('.json')): return RI,'הרצה חוזרת זהה בבתים'
    if b in('stage1_sec2_params.csv','stage2_colex.csv','stage2_colex_formal.csv','stage1_time_results.json','structural_breaks_results.json'): return RI,'הרצה חוזרת זהה בבתים'
    if b=='z_and_dz_comprehensive_dynamics.csv': return SV,'4,559 שורות; ממוצע z ו־dz שוחזרו בסקריפט'
    if b=='complete_fft_spectrum_4558.csv': return SV,'נבדק בסקריפט: לא משתחזר; נקראו שורות פתיחה/סיום'
    if f.startswith('analysis_scripts/full_4558/') and b.endswith('.csv'): return FR,'נקרא במלואו (≤21 שורות)'
    return FR,'נקרא במלואו'
rows=[(int(n),f)+st(f) for n,f in files]
assert len(rows)==178 and len({r[1] for r in rows})==178
from collections import Counter
c=Counter(r[2] for r in rows)
out=['# טבלת כיסוי: ענף 2 (brave-brown-zobtpd), כל 178 הקבצים','',
'נוצרה אוטומטית מתוך `git ls-files` של הענף (178 קבצים). בדיקה אוטומטית: אף קובץ לא חסר ואף קובץ לא כפול.','',
'## מקרא','',
'| סטטוס | משמעות |','|---|---|',
'| FULL_READ | נקרא במלואו, שורה אחר שורה |',
'| SCRIPT_VERIFIED | התוכן נבדק במלואו בסקריפט (קובץ בינארי, נתונים, או קובץ שהוכח זהה לרכיבים שנקראו) |',
'| RERUN_IDENTICAL | הקוד שמייצר אותו נקרא במלואו והורץ מחדש, והפלט זהה בבתים. **הקובץ עצמו לא נקרא שורה־שורה** |',
'| PARTIAL | נקרא חלקית בלבד |','',
'## סיכום','',
'| סטטוס | קבצים |','|---|---|']+[f'| {k} | {v} |' for k,v in sorted(c.items())]+[f'| **סה״כ** | **{sum(c.values())}** |','',
'**מה לא נקרא שורה־שורה:** קובצי ה־RERUN_IDENTICAL וה־PARTIAL שלמעלה. עליהם אין לי טענת "קראתי". יש רק טענת "שוחזר בבתים" או "נקרא חלקית".','',
'## הטבלה','','| # | קובץ | שורות | סטטוס | אופן הכיסוי |','|---|---|---|---|---|']
for i,(n,f,s,h) in enumerate(rows,1): out.append(f'| {i} | `{f}` | {n} | {s} | {h} |')
open('/home/user/Mor/branch_mapping_report/02_brave-brown_COVERAGE_178.md','w').write('\n'.join(out)+'\n')
print(c, sum(c.values()))
for r in rows:
    if r[2]!=FR: print(r[2],r[1])
