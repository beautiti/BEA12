"""Do the arithmetic parameters of the Hebrew calendar (version B) act as direct input to the transition?
A. functional dependency (repeated contexts / contradictions)  B. affine relation over GF(7) and over Q."""
import csv,collections
from fractions import Fraction
SRC='/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/deep/src/step1749_rebuild/hebrew_timeline_S11.csv'
H=list(csv.DictReader(open(SRC,encoding='utf-8-sig')))
R=list(csv.DictReader(open('/home/user/Mor/unified_units/06_records_full.csv',encoding='utf-8-sig')))
T=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
assert all(h['civil_date']==r['date'] for h,r in zip(H,R))
WD={'ראשון':0,'שני':1,'שלישי':2,'רביעי':3,'חמישי':4,'שישי':5,'שבת':6}
KIND={'חסרה':0,'כסדרה':1,'שלמה':2}
P={'heb_day':lambda h:int(h['B_heb_day']),'heb_month_no':lambda h:int(h['B_heb_month_no(Nisan=1)']),
   'day_of_heb_year':lambda h:int(h['B_day_of_heb_year']),'months_since_epoch':lambda h:int(h['B_months_since_epoch']),
   'leap':lambda h:int(h['B_leap']),'year_length':lambda h:int(h['B_year_length']),'year_kind':lambda h:KIND[h['B_year_kind']],
   'rosh_hashana_weekday':lambda h:WD[h['B_rosh_hashana_weekday']],'metonic_year':lambda h:int(h['B_metonic_year']),
   'omer_day':lambda h:int(h['B_omer_day']),'heb_year':lambda h:int(h['B_heb_year'])}
tg={'C_{n+1}':lambda t:int(T[t]['C_n1']),'ΔC':lambda t:int(T[t]['dC']),'j_{n+1}':lambda t:int(T[t]['j_n1']),
    'Q_{n+1}':lambda t:int(T[t]['x_n1'].split()[0]),'Y_{n+1}':lambda t:int(T[t]['x_n1'].split()[5]),'m_{n+1}':lambda t:T[t]['m_n1']}
out=[]
def fd(name,key):
    rows=[]
    for tn,tf in tg.items():
        d=collections.defaultdict(set);c=collections.Counter()
        for t in range(1748): k=key(t); d[k].add(tf(t)); c[k]+=1
        rep=sum(1 for k in d if c[k]>1); bad=sum(1 for k in d if len(d[k])>1)
        rows.append((tn,len(d),rep,bad))
    return rows
out.append('## A. תלות פונקציונלית: האם המפתח קובע את המטרה?')
out.append('**הנקודה:** הפרמטר נלקח בתאריך היעד n+1. "פרמטר ו־C_n" מוסיף את המצב הנוכחי. "פרמטר ומחלקת B" מוסיף את מחלקת המעבר ואת cls.')
out.append('')
out.append('**קריאת התוצאה:**')
out.append('- **"סותרים" > 0:** המפתח **אינו** קובע את המטרה.')
out.append('- **"חוזרים" = 0:** אי אפשר להכריע. כל הקשר מופיע פעם אחת, ולכן אין במה לבדוק.')
out.append('')
out.append('| מפתח | מטרה | הקשרים | חוזרים | סותרים |'); out.append('|---|---|---|---|---|')
keys={}
for p,f in P.items():
    keys[p]=lambda t,f=f:f(H[t+1])
    keys[p+' + C_n']=lambda t,f=f:(f(H[t+1]),T[t]['C_n'])
    keys[p+' + מחלקת B']=lambda t,f=f:(f(H[t+1]),T[t]['class'],T[t]['cls_n1'],T[t]['h'])
keys['כל 11 הפרמטרים (n+1)']=lambda t:tuple(f(H[t+1]) for f in P.values())
keys['כל 11 הפרמטרים (n+1) + C_n']=lambda t:tuple(f(H[t+1]) for f in P.values())+(T[t]['C_n'],)
keys['כל הפרמטרים ב־n וב־n+1 + C_n + מחלקת B']=lambda t:tuple(f(H[t]) for f in P.values())+tuple(f(H[t+1]) for f in P.values())+(T[t]['C_n'],T[t]['class'],T[t]['cls_n1'])
summary=[]
for kn,kf in keys.items():
    for tn,nk,rep,bad in fd(kn,kf):
        out.append(f'| {kn} | {tn} | {nk} | {rep} | {bad} |')
        summary.append((kn,tn,rep,bad))
fd_ok=[s for s in summary if s[2]>0 and s[3]==0]
out.append('')
out.append(f'**מפתחות שקובעים מטרה, כלומר עם הקשרים חוזרים ו־0 סתירות:** {len(fd_ok)}' + (': '+'; '.join(f'{a} → {b} ({c} חוזרים)' for a,b,c,_ in fd_ok) if fd_ok else '.'))
nodec=[s for s in summary if s[2]==0]
out.append(f'**מפתחות שאי אפשר להכריע בהם, כלומר 0 הקשרים חוזרים:** {len(nodec)}' + (': '+'; '.join(sorted({a for a,*_ in nodec})) if nodec else '.'))
# B. affine tests
def solve_mod(rows,rhs,p=7):
    A=[[v%p for v in r]+[b%p] for r,b in zip(rows,rhs)]; n=len(A[0])-1; r=0
    for c in range(n):
        piv=next((i for i in range(r,len(A)) if A[i][c]),None)
        if piv is None: continue
        A[r],A[piv]=A[piv],A[r]; inv=pow(A[r][c],p-2,p); A[r]=[(v*inv)%p for v in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]: f=A[i][c]; A[i]=[(a-f*b)%p for a,b in zip(A[i],A[r])]
        r+=1
    return all(any(row[:-1]) or row[-1]==0 for row in A), r
def solve_q(rows,rhs):
    A=[[Fraction(v) for v in r]+[Fraction(b)] for r,b in zip(rows,rhs)]; n=len(A[0])-1; r=0
    for c in range(n):
        piv=next((i for i in range(r,len(A)) if A[i][c]!=0),None)
        if piv is None: continue
        A[r],A[piv]=A[piv],A[r]; pv=A[r][c]; A[r]=[v/pv for v in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]!=0: f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[r])]
        r+=1
    return all(any(v!=0 for v in row[:-1]) or row[-1]==0 for row in A), r
out.append('')
out.append('## B. קשר אפיני: האם יש נוסחה ליניארית מדויקת לכל 1,748 המעברים?')
out.append('**המשתנים:** 11 הפרמטרים בתאריך n ובתאריך n+1, ועוד φ_n, ‏φ_{n+1}, ‏h, ‏C_n וקבוע. בסך הכול 27 מקדמים.')
out.append('')
out.append('| המשוואה | ‏GF(7) | ‏ℚ | דרגת המערכת |'); out.append('|---|---|---|---|')
feat=lambda t:[f(H[t]) for f in P.values()]+[f(H[t+1]) for f in P.values()]+[int(R[t]['phi']),int(R[t+1]['phi']),int(T[t]['h']),int(T[t]['C_n']),1]
rows=[feat(t) for t in range(1748)]
for nm,tf in (('C_{n+1}',lambda t:int(T[t]['C_n1'])),('ΔC',lambda t:int(T[t]['dC'])),('j_{n+1}',lambda t:int(T[t]['j_n1'])),('Q_{n+1}',lambda t:int(T[t]['x_n1'].split()[0]))):
    rhs=[tf(t) for t in range(1748)]
    g,rk=solve_mod(rows,rhs); q,rq=solve_q(rows,rhs)
    out.append(f'| {nm} = Σ aᵢ·pᵢ + b | {"פתירה" if g else "**אין פתרון**"} | {"פתירה" if q else "**אין פתרון**"} | {rk} / {rq} |')
open('out_cal_fd.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join(out[-8:])); print(len(fd_ok),len(nodec))
