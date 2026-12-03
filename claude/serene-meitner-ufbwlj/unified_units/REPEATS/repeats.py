"""Tests on structures with REAL repetitions (deterministic, exact).
P1 functional dependency on reduced/cyclic calendar keys (no running counters), with small state parts.
P2 boundary (C in x, 294) vs interior (1,455).
P3 operators on z_n / m_n per transition type cls_{n+1} and per B class: affine over Q, GF(7), GF(37) on m;
   LCG z_{n+1} = a z_n + c (mod M) for fixed M, and unknown-modulus recovery.
Every test family has a positive control (a planted rule of that family must be detected)."""
import csv,collections,math,random,itertools,json
from fractions import Fraction
from math import comb,gcd
SRC='/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/deep/src/step1749_rebuild/hebrew_timeline_S11.csv'
H=list(csv.DictReader(open(SRC,encoding='utf-8-sig')))
R=list(csv.DictReader(open('/home/user/Mor/unified_units/06_records_full.csv',encoding='utf-8-sig')))
T=list(csv.DictReader(open('/home/user/Mor/unified_units/06_transitions_full.csv',encoding='utf-8-sig')))
N=1748
X=[list(map(int,r['x'].split())) for r in R]; C=[int(r['C']) for r in R]; M8=[list(map(int,r['m'].split())) for r in R]
Z=[int(r['z']) for r in R]; RK=[z//7 for z in Z]; J=[int(r['j']) for r in R]; F=[int(r['f']) for r in R]
BND=[int(C[i] in X[i]) for i in range(1749)]
def lexr(x):
    r=0;p=0
    for i,v in enumerate(x):
        for u in range(p+1,v): r+=comb(37-u,6-i-1)
        p=v
    return r
RL=[lexr(x) for x in X]
WD={'ראשון':0,'שני':1,'שלישי':2,'רביעי':3,'חמישי':4,'שישי':5,'שבת':6}
out=[];P=out.append
# ---------- P1
def fdtest(key,target,idx=range(N)):
    d=collections.defaultdict(set);c=collections.Counter()
    for t in idx: k=key(t); d[k].add(target(t)); c[k]+=1
    rep=sum(1 for k in d if c[k]>1); bad=sum(1 for k in d if len(d[k])>1)
    cov=sum(c[k] for k in d if c[k]>1)
    return len(d),rep,cov,bad
cal={
 'מחלקת B (יום→יום, h)':lambda t:(T[t]['class'],T[t]['h']),
 'cls_{n+1}':lambda t:T[t]['cls_n1'],
 'מחלקת B + cls':lambda t:(T[t]['class'],T[t]['h'],T[t]['cls_n1']),
 'חודש עברי (n+1)':lambda t:H[t+1]['B_heb_month_no(Nisan=1)'],
 'יום בחודש (n+1)':lambda t:H[t+1]['B_heb_day'],
 'סוג שנה + מעוברת':lambda t:(H[t+1]['B_year_kind'],H[t+1]['B_leap']),
 'יום ר"ה':lambda t:H[t+1]['B_rosh_hashana_weekday'],
 'קטגוריית מועד (n+1)':lambda t:H[t+1]['B_categories'],
 'φ_n, φ_{n+1}':lambda t:(R[t]['phi'],R[t+1]['phi']),
}
state={'—':lambda t:(),'C_n':lambda t:(C[t],),'j_n':lambda t:(J[t],),'(C_n, j_n)':lambda t:(C[t],J[t]),'שפה_n':lambda t:(BND[t],),'(C_n, שפה_n)':lambda t:(C[t],BND[t])}
targets={'C_{n+1}':lambda t:C[t+1],'ΔC mod 7 (= Δz mod 7)':lambda t:(C[t+1]-C[t])%7,'j_{n+1}':lambda t:J[t+1],'שפה_{n+1}':lambda t:BND[t+1],'f_{n+1}':lambda t:F[t+1]}
P('## P1. תלות פונקציונלית על מפתחות לוח מצומצמים, עם חזרות אמיתיות')
P('**מה יש בטבלה:**')
P('- **הקשרים:** מספר ערכי המפתח.')
P('- **חוזרים:** מספר ההקשרים שמופיעים יותר מפעם אחת, ובסוגריים מספר המעברים שהם מכסים.')
P('- **סותרים:** הקשרים חוזרים שמקבלים יותר ממטרה אחת.')
P('')
P('**הכרעה:** "קובע" = 0 סתירות, כשיש לפחות הקשר חוזר אחד. "לא קובע" = יש סתירה.')
P('')
P('| מפתח לוח | מצב | מטרה | הקשרים | חוזרים (מעברים) | סותרים | הכרעה |'); P('|---|---|---|---|---|---|---|')
det=[]
for kn,kf in cal.items():
    for sn,sf in state.items():
        for tn,tf in targets.items():
            nk,rep,cov,bad=fdtest(lambda t:(kf(t),sf(t)),tf)
            v='**קובע**' if rep and not bad else ('לא קובע' if bad else 'אין חזרות')
            if rep and not bad: det.append((kn,sn,tn,rep,cov))
            P(f'| {kn} | {sn} | {tn} | {nk} | {rep} ({cov}) | {bad} | {v} |')
P('')
P(f'**מפתחות שקובעים מטרה:** {len(det)}.' + (' '+'; '.join(f'{a} + {b} → {c} ({d} הקשרים חוזרים, {e} מעברים)' for a,b,c,d,e in det) if det else ''))
# positive control P1
rnd=random.Random(1749)
tab={}
def planted(t):
    k=(cal['מחלקת B + cls'](t),C[t])
    if k not in tab: tab[k]=rnd.randint(1,7)
    return tab[k]
nk,rep,cov,bad=fdtest(lambda t:(cal['מחלקת B + cls'](t),C[t]),planted)
P(f'- **ביקורת חיובית P1:** מטרה שתולה שהיא פונקציה של (מחלקת B, ‏cls, ‏C_n). התוצאה: {bad} סתירות מתוך {rep} הקשרים חוזרים, כלומר **זוהתה כקובעת**.')
# ---------- P2
P('')
P('## P2. השפה (C ∈ x, ‏294) מול הפנים (1,455)')
P(f'- **ספירה:** {sum(BND)} רשומות על השפה, ו־{1749-sum(BND)} בפנים.')
tr=collections.Counter((BND[t],BND[t+1]) for t in range(N))
P(f'- **מעברים:** שפה→שפה {tr[(1,1)]}; שפה→פנים {tr[(1,0)]}; פנים→שפה {tr[(0,1)]}; פנים→פנים {tr[(0,0)]}.')
byc=collections.defaultdict(lambda:[0,0])
for t in range(N): byc[T[t]['cls_n1']][BND[t+1]]+=1
P('- **לפי cls_{n+1} (פנים / שפה):** '+'; '.join(f'{k}: {v[0]} / {v[1]}' for k,v in sorted(byc.items())))
kpos=collections.Counter(X[i].index(C[i])+1 for i in range(1749) if BND[i])
P('- **ברשומות השפה, האינדקס k שבו C = x_k:** '+', '.join(f'k={k}: {v}' for k,v in sorted(kpos.items())))
for part,idx in (('שפה_{n+1}',[t for t in range(N) if BND[t+1]]),('פנים_{n+1}',[t for t in range(N) if not BND[t+1]])):
    rows=[]
    for kn in ('מחלקת B + cls','חודש עברי (n+1)','φ_n, φ_{n+1}'):
        for sn in ('C_n','(C_n, j_n)'):
            nk,rep,cov,bad=fdtest(lambda t:(cal[kn](t),state[sn](t)),lambda t:C[t+1],idx)
            rows.append(f'{kn} + {sn} → C_{{n+1}}: חוזרים {rep}, סותרים {bad}')
    P(f'- **תת־הקבוצה {part}, ‏{len(idx)} מעברים:** '+' | '.join(rows))
# ---------- P3 operators
def solve(rows,rhs,field):
    if field=='Q':
        A=[[Fraction(v) for v in r]+[Fraction(b)] for r,b in zip(rows,rhs)]; z=lambda v:v==0
        inv=lambda v:1/v; sub=lambda a,b,f:a-f*b
    else:
        p=field; A=[[v%p for v in r]+[b%p] for r,b in zip(rows,rhs)]; z=lambda v:v%p==0
        inv=lambda v:pow(v,p-2,p); sub=lambda a,b,f:(a-f*b)%p
    n=len(A[0])-1; r=0
    for c in range(n):
        piv=next((i for i in range(r,len(A)) if not z(A[i][c])),None)
        if piv is None: continue
        A[r],A[piv]=A[piv],A[r]; iv=inv(A[r][c]); A[r]=[(v*iv) if field=='Q' else (v*iv)%field for v in A[r]]
        for i in range(len(A)):
            if i!=r and not z(A[i][c]): f=A[i][c]; A[i]=[sub(a,b,f) for a,b in zip(A[i],A[r])]
        r+=1
    return all(any(not z(v) for v in row[:-1]) or z(row[-1]) for row in A), r
groups=collections.OrderedDict()
for u in ('regular','added','replaced'): groups['cls_{n+1} = '+u]=[t for t in range(N) if T[t]['cls_n1']==u]
for c in ('Sat→Tue','Tue→Sat','Tue→Thu','Thu→Sat'): groups['מחלקה '+c]=[t for t in range(N) if T[t]['class']==c]
groups['כל 1,748']=list(range(N))
P('')
P('## P3. אופרטור על המצב לפי סוג המעבר')
P('### P3.1 אופרטור אפיני על m: ‏m_{n+1} = A·m_n + b')
P('**הבדיקה:** לכל קואורדינטה, 9 נעלמים (8 מקדמים וקבוע). אופרטור קיים רק אם כל 8 הקואורדינטות פתירות.')
P('')
P('| קבוצה | מעברים | ‏ℚ | ‏GF(7) | ‏GF(37) |'); P('|---|---|---|---|---|')
for gn,idx in groups.items():
    res=[]
    for fld in ('Q',7,37):
        ok=all(solve([M8[t]+[1] for t in idx],[M8[t+1][i] for t in idx],fld)[0] for i in range(8))
        res.append('**קיים**' if ok else 'אין')
    P(f'| {gn} | {len(idx)} | '+' | '.join(res)+' |')
# control
Ac=[[rnd.randint(-2,2) for _ in range(8)] for _ in range(8)]; bc=[rnd.randint(-5,5) for _ in range(8)]
idx=groups['cls_{n+1} = replaced']
okc=all(solve([M8[t]+[1] for t in idx],[sum(Ac[i][k]*M8[t][k] for k in range(8))+bc[i] for t in idx],'Q')[0] for i in range(8))
P(f'- **ביקורת חיובית P3.1:** יעד שתול A·m + b על אותם 88 מעברים. התוצאה: {"זוהה כקיים" if okc else "לא זוהה (תקלה!)"}.')
P('- **הערה:** כש־1,748 משוואות פתירות, הדבר משמעותי רק אם מספר המשוואות גדול בהרבה מ־9. בקבוצות עם 9 מעברים או פחות, אופרטור "קיים" באופן ריק.')
# LCG
def lin_cong(a_coef,rhs,M):
    g=gcd(a_coef,M)
    if rhs%g: return []
    a0=(rhs//g)*pow(a_coef//g,-1,M//g)%(M//g)
    return [a0+k*(M//g) for k in range(g)]
def lcg_test(xs,ys,M):
    """exists (a,c) with y = a x + c mod M for all pairs? returns (exists, number of (a,c) solutions up to 50)"""
    n=len(xs)
    if n<3: return None
    sols=None
    for i in range(1,n):
        dx=(xs[i]-xs[0])%M; dy=(ys[i]-ys[0])%M
        cand=set(lin_cong(dx,dy,M)) if dx else (None if dy==0 else set())
        if cand is None: continue
        sols=cand if sols is None else sols&cand
        if not sols: return (False,0)
        if len(sols)==1: break
    if sols is None: return (True,'כל a')
    good=[a for a in list(sols)[:1000] if all((ys[i]-a*xs[i]-(ys[0]-a*xs[0]))%M==0 for i in range(n))]
    return (bool(good),len(good))
P('')
P('### P3.2 מחולל קונגרואנטי ליניארי (LCG): ‏y_{n+1} ≡ a·y_n + c (mod M)')
P('**המועמדים:** ‏y = z (colex), ‏y = rank colex, ‏y = rank lex.')
P('')
seqs={'z colex, M = ∣D∣ = 16,273,488':(Z,7*comb(37,6)),'rank colex, M = C(37,6) = 2,324,784':(RK,comb(37,6)),'rank lex, M = 2,324,784':(RL,comb(37,6)),'z colex, M = 2^24':(Z,2**24),'rank colex, M = 2^21':(RK,2**21)}
P('| קבוצה | '+' | '.join(seqs)+' |'); P('|---|'+'---|'*len(seqs))
for gn,idx in groups.items():
    row=[]
    for sn,(s,M) in seqs.items():
        r=lcg_test([s[t] for t in idx],[s[t+1] for t in idx],M)
        row.append('—' if r is None else ('**קיים**' if r[0] else 'אין'))
    P(f'| {gn} | '+' | '.join(row)+' |')
# control LCG
M=comb(37,6); a,c=1103515245%M,12345; y=[RK[0]]
for i in range(N): y.append((a*y[-1]+c)%M)
r=lcg_test(y[:-1],y[1:],M)
P(f'- **ביקורת חיובית P3.2:** סדרת LCG שתולה באורך 1,748, עם M = 2,324,784. התוצאה: {"זוהתה" if r[0] else "לא זוהתה (תקלה!)"}.')
# unknown modulus
def mod_recover(xs,ys,lim=400):
    g=0;n=len(xs)
    for i in range(min(n-3,lim)):
        a,b,c_,d=i,i+1,i+2,i+3
        det=(ys[a]-ys[b])*(xs[c_]-xs[d])-(ys[c_]-ys[d])*(xs[a]-xs[b])
        g=gcd(g,abs(det))
    return g
P('')
P('### P3.3 שחזור מודולוס לא ידוע')
P('**הבדיקה:** אם y = a·x + c (mod M), אז M מחלק כל דטרמיננטה (y_a − y_b)(x_c − x_d) − (y_c − y_d)(x_a − x_b). ה־gcd של הדטרמיננטות הוא כפולה של M. אם יוצא gcd = 1 או ערך קטן, אין LCG.')
P('')
for sn,s in (('z colex',Z),('rank colex',RK),('rank lex',RL)):
    g=mod_recover(s[:-1],s[1:])
    P(f'- **{sn}, על כל הסדרה:** gcd = {g}')
g=mod_recover(y[:-1],y[1:])
P(f'- **ביקורת חיובית P3.3:** על ה־LCG השתול, gcd = {g} (M = {M}). {"שוחזר" if g%M==0 and g>0 else "לא שוחזר"}.')
open('out_repeats.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('\n'.join([l for l in out if not l.startswith('| ')][:60]))
