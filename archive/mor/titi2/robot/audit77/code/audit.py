"""Binary audit of the 77 files against S = (T, r, {Omega_r}, {M1-M4}, {SH1-SH5}, AP1, Theta) of titi2.
args: list of 77 paths -> ../AUDIT_77.md, ../audit_matrix.tsv, ../audit_findings.tsv
Extents E1..E10 from out/extents_out.txt."""
import sys,collections
MOR99='https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/'
CHK=['Z1','Z3','CLS','Z4','R','A1','Ω','SH','ERR','Γ']
P='PASS';F='FAIL';N='—'
def m(**k): return {c:k.get(c,N) for c in CHK}
# finding = (category 1-5, violated law, extent)
f_z3=(1,'ZT3 + הגדרה 2.4: קלט הזמן (φ_n, h_{n+1}) משמיט את hd_{n+1}','S11: 465 מעברים מוזזים מתוך 1,748 (E6)')
f_cls0=(1,'הגדרה 2.6: מחלקת השבוע העברי לא בקלט','S11: 1,748 מעברים; 232 רשומות replaced/added')
f_cls1=(1,'הגדרה 2.6 (כלל records.csv הקנוני): מחלקה לפי comp1','S11: 22 רשומות / 22 מעברים (E5)')
f_split=(1,'𝒯: t_n מוחלף באינדקס שורה n (חלוקת אימון/מבחן לפי שורה)',None)
f_reg=(2,'הגדרה 3.2, SH5, M3: N_A, K, סוג ו-Ω_r של 11 משטרים במכונה אחת','11 משטרים, 4,558 רשומות, 10 גבולות משטר (E7); C ∈ [1..49] מול K_S11 = 7')
f_a1_7=(3,'AP1, הגדרה 9.1: מסלול רציף ללא חיתוך H_n בהפסקות h ≥ 7','S11: 7 מעברים חוצי הפסקה מתוך 1,748 (E1)')
f_a1_15=(3,'AP1: איפוס רק בחילוף משטר, הפסקות בתוך משטר לא נחתכות','S1–S11: 15 הפסקות (E8)')
f_a1_q0=(3,'הגדרה 9.1: ρ_beg ∈ H_n; איפוס ל-q₀ יחיד מתעלם מ-ρ_beg','S11: 8 בלוקים; 5 זוגות התחלות סותרים (אותו קלט (Sat,3), C = 3/1/6/6)')
f_a1_g5=(3,'AP1: הפסקה h ≥ 7; הקוד חותך רק ב-h > 7','S11: 2 הפסקות (h = 7: 2020-05-02, 2025-06-28) לא נחתכות')
f_a1_mark=(3,'AP1 + DN1: תועלת אחת לכל מחלקה על פני H_n שונים (הנחה מרקובית)','S11: 1,231 צעדים בכיסוי N_J1, מהם 4 חוצי הפסקה (E2)')
f_a1_cnt=(3,'AP1: מונים מצטברים מ-2011 ללא איפוס בהפסקה','S11: 748 רשומות (1001..1748) נושאות מצב מבלוקים קודמים (E3)')
f_a1_win=(3,'AP1: חלון של 3 שורות חוצה הפסקה','S11: 17 חלונות מתוך 1,746 (10 אימון, 7 מבחן) (E4)')
f_conly=(4,'DN1 + M4: הפלט C מנותק מ-x (s = (x, C); C ≤ x₄ ב-S11)','S11: 1,741–1,748 פלטים')
f_dec=(4,'הגדרה 1.3: x מפורק לרכיבים (Q_{n+1}=x₁, Y_{n+1}=x₆ כיעדים נפרדים)',None)
f_dec11=(4,'הגדרה 1.3: x מפורק ל-6 תבניות מקור לכל רכיב (τ_n)','S11: 1,746 מעברים')
f_D11=(4,'Ω_r (M1–M2): מודל אפס על D (כל תת-קבוצה בת 6 מ-1..37)','2,324,784 מול 2,317,180 ב-Ω (E10)')
f_gam=(5,'DN1: תועלת סטטית f = w(c)·(m, m²) על תכונות המכל כמחוללת של s_{n+1}','S11: 5 מחלקות, 1,231 צעדים')
PROF={
 'C8_MULTI':('קובץ קוד עם 5 מצבים; ראו רכיבים',None,None,None),
 'FREE_V0V2':(m(Z1=P,Z3=F,CLS=F,R=P,A1=P,Ω=F,SH=N,ERR=P,Γ=P),[f_z3,f_cls1,f_conly],'חלקי','התחלה חופשית, 8 בלוקי AP1'),
 'Q0':(m(Z1=P,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_q0,f_z3,f_cls1,f_conly],'פסול','איפוס ל-q₀'),
 'PLANT':(m(R=P,ERR=P),[],'תקין','ביקורת שיטה עם מכונה שתולה'),
 'RUP':(m(),[],'תקין','בודק RUP / בדיקה עצמית'),
 'T4':(m(Z1=F,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[(1,f_split[1],'S11: חיתוך בשורה 1,400 (348 שורות מבחן), לא בגבול בלוק (E9)'),f_a1_7,f_z3,f_cls0,f_conly],'פסול','T4 (Z3), בלי איפוס'),
 'T4C':(m(Z1=F,R=P,ERR=P),[(1,f_split[1],'S11: "0 מתוך 348" נמדד על חיתוך שורה 1,400 (E9)')],'חלקי','ביקורת T4 עם סטטיסטיקה על חיתוך שורה'),
 'T4R':(m(Z1=F,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_7,(1,f_split[1],'S11: מצב split חותך בשורה 1,400 (E9)'),f_z3,f_cls1,f_conly],'פסול','T4 מחדש / k = 13, בלי איפוס'),
 'CAL':(m(Z1=P,Z3=P,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_7,f_cls1,f_conly],'פסול','k = 13 עם פרמטר לוח עברי, בלי איפוס'),
 'CALFD':(m(Z1=P,Z3=P,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_7,f_cls1,(4,f_dec[1],'S11: 1,748 מעברים, יעדים Q_{n+1}, Y_{n+1}')],'פסול','תלות פונקציונלית של פרמטרי לוח'),
 'CHKOUT':(m(),[],'תקין','פלט בודק RUP (אי-ספיקות CNF בלבד)'),
 'CONES':(m(Z1=P,CLS=F,R=P,A1=F,Ω=P,SH=P,ERR=P,Γ=P),[f_a1_7,f_cls1],'פסול','קונוסים והפרדות על v_n = Δm'),
 'HIDDEN':(m(Z1=P,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_cnt,f_cls1,(4,f_dec[1],'S11: 1,748 מעברים, יעדים Q_{n+1}, Y_{n+1}')],'פסול','מונים כמצב חבוי (G007)'),
 'T1B':(m(Z1=P,CLS=F,R=P,A1=F,Ω=P,ERR=P,Γ=F),[f_a1_mark,f_cls1,f_gam],'פסול','T1B: GARP / argmax על N_J1'),
 'SPACE':(m(R=P,Ω=P,SH=P,ERR=P),[],'תקין','בדיקות סטטיות: colex, z = 7·colex + C − 1, |D|, |Φ(D)|, מסיכת Ω'),
 'CTRLREC':(m(),[],'תקין','נתוני ביקורת (C הוחלף ב-1,473 שורות)'),
 'T11':(m(Z1=F,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[(1,f_split[1]+'; חלון לפי 3 שורות ולא לפי ימים','S11: חיתוך בשורה 1,500 (248 מבחן) (E9)'),f_z3,f_cls0,f_a1_win,f_dec11,f_D11],'פסול','מתמר בחלון 3 שורות'),
 'FIRST':(m(Z1=P,Z3=F,CLS=F,R=P,A1=P,ERR=P),[f_z3,f_cls1],'חלקי','רשימת צעדים ראשונים בבלוקי AP1'),
 'EMPTY':(m(),[],'חלקי','שורת כותרת בלבד; רכיב = התחלה חופשית v0, ללא תוצאה'),
}
# components for multi-part files
COMP={
 'c8_mealy.py':[('מצב global',m(Z1=P,Z3=F,CLS=F,R=F,A1=F,Ω=F,ERR=P,Γ=P),[f_reg,f_a1_15,f_z3,f_cls0,f_conly],'פסול'),
                ('מצב per_segment_reset / per_segment_free',m(Z1=P,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_15,f_z3,f_cls0,f_conly],'פסול'),
                ('מצב S11 (בלי איפוס)',m(Z1=P,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_7,f_z3,f_cls1,f_conly],'פסול'),
                ('מצב S11_reset (q₀)',m(Z1=P,Z3=F,CLS=F,R=P,A1=F,Ω=F,ERR=P,Γ=P),[f_a1_q0,f_z3,f_cls1,f_conly],'פסול'),
                ('מצב S11_free',m(Z1=P,Z3=F,CLS=F,R=P,A1=P,Ω=F,ERR=P,Γ=P),[f_z3,f_cls1,f_conly],'חלקי')],
 't2_c1_c1b_out.txt':[('שורות reset (q₀)',None,[f_a1_q0,f_z3,f_cls1,f_conly],'פסול'),('שורות freestart',None,[f_z3,f_cls1,f_conly],'חלקי')],
 't2_c1c_mealy_all.py':[('RESET=q0',None,[f_a1_q0,f_z3,f_cls1,f_conly],'פסול'),('GAPS=5',None,[f_a1_g5,f_z3,f_cls1,f_conly],'פסול'),('GAPS=7, RESET=free',None,[f_z3,f_cls1,f_conly],'חלקי'),('planted',None,[],'תקין')],
 't2_c1c_out.txt':[('שורות planted',None,[],'תקין'),('שורות reset=q0 (K=13, K=30)',None,[f_a1_q0,f_z3,f_cls1,f_conly],'פסול'),('שורות gaps(h>7)',None,[f_a1_g5,f_z3,f_cls1,f_conly],'פסול')],
 '07_T4_T1B_RERUN_AND_CHECKS.md':[('§1 T4 מחדש',None,[f_a1_7,f_z3,f_cls1,f_conly],'פסול'),('§2 T1B',None,[f_a1_mark,f_cls1,f_gam],'פסול'),
      ('§3.1 זיכרון על המצב המלא',None,[],'תקין'),('§3.2 קונוסים',None,[f_a1_7,f_cls1],'פסול'),('§3.3 מונים',None,[f_a1_cnt,f_cls1,(4,f_dec[1],'יעדים Q, Y')],'פסול'),
      ('§3.4 מרחק הקפאה–אירוע "באינדקס"',None,[(1,'𝒯: מרחק נמדד באינדקס שורה n ולא ב-t','S11: 232 הקפאות')],'חלקי')],
 '08_T4_k13_EXACT_PROOF.md':[('§2–§4 הוכחת k = 13',None,[f_a1_7,f_z3,f_cls1,f_conly],'פסול'),('§4 TOOL4 1,748/1,748',None,[],'תקין')],
}
def prof(p):
    n=p.split('/')[-1]
    if n=='c8_mealy.py': return 'C8_MULTI'
    if n.startswith('c8_control'): return 'PLANT'
    if n.startswith('c8_reset_first_steps'): return 'FIRST'
    if n.startswith('c8_rupcheck') or '/checker/rupcheck' in p or '/checker/t' in p: return 'RUP'
    if n in('t2_c1_mealy_reset.py',): return 'Q0'
    if n in('t2_c1b_mealy_freestart.py','t2_c1d_out_k14_17.txt'): return 'FREE_V0V2'
    if n.startswith('t2_c1e'): return 'EMPTY'
    if n in COMP: return 'C8_MULTI'
    if n in('T4_mealy.py','out_T4_mealy.txt'): return 'T4'
    if n=='out_T4_control.txt': return 'T4C'
    if 'CAL_params/cal_fd' in p or 'out_cal_fd' in p: return 'CALFD'
    if 'CAL_params/out_check' in p or 'checker/out_check' in p: return 'CHKOUT'
    if 'CAL_params/' in p: return 'CAL'
    if 'cones' in n: return 'CONES'
    if 'hidden' in n: return 'HIDDEN'
    if 't1b_B' in n: return 'T1B'
    if 'space_check' in n: return 'SPACE'
    if 'control_records' in n: return 'CTRLREC'
    if n=='t4_control.py': return 'PLANT'
    if 'T4_rerun/' in p: return 'T4R'
    if '11_transducer' in n: return 'T11'
    raise ValueError(p)
paths=[l.strip() for l in open(sys.argv[1]) if l.strip()]; assert len(paths)==77
rank={'פסול':2,'חלקי':1,'תקין':0}
mat=['#\tfile\t'+'\t'.join(CHK)+'\tverdict']; fnd=['#\tfile\tcomponent\tcategory\tlaw\textent\tverdict']; rows=[]
for i,p in enumerate(paths,1):
    n=p.split('/')[-1]; pr=prof(p); link=MOR99+p.replace('(','%28').replace(')','%29')
    if pr=='C8_MULTI':
        comps=COMP[n]
        verdict=max((c[3] for c in comps),key=lambda v:rank[v])
        chk={c:(F if any((cm[1] or {}).get(c)==F for cm in comps) else (P if any((cm[1] or {}).get(c)==P for cm in comps) else N)) for c in CHK} if n=='c8_mealy.py' else None
        if chk is None:
            cats={f[0] for c in comps for f in c[2]}
            chk={c:N for c in CHK}; chk.update(Z1=P,R=P,ERR=P)
            for f in (f for c in comps for f in c[2]):
                key={1:'Z3' if 'ZT3' in f[1] else ('CLS' if '2.6' in f[1] else 'Z1'),2:'R',3:'A1',4:'Ω',5:'Γ'}[f[0]]; chk[key]=F
        for c in comps:
            for f in c[2] or [(None,'—','—')]:
                fnd.append('\t'.join(map(str,[i,n,c[0],f[0] or '—',f[1],f[2] or '—',c[3]])))
    else:
        chk,fs,verdict,desc=PROF[pr]
        for f in fs or [(None,'—','—')]:
            fnd.append('\t'.join(map(str,[i,n,desc,f[0] or '—',f[1],f[2] or '—',verdict])))
    mat.append('\t'.join([str(i),p]+[chk[c] for c in CHK]+[verdict])); rows.append((i,n,link,chk,verdict,p))
open('../audit_matrix.tsv','w').write('\n'.join(mat)+'\n'); open('../audit_findings.tsv','w').write('\n'.join(fnd)+'\n')
# markdown
V=collections.Counter(r[4] for r in rows)
cat=collections.Counter(); catfiles=collections.defaultdict(set)
for l in fnd[1:]:
    a=l.split('\t')
    if a[3]!='—': cat[int(a[3])]+=1; catfiles[int(a[3])].add(a[0])
L=open('AUDIT_HEAD.md').read().rstrip('\n').split('\n')
L+=['','## 3. מטריצה בינארית: 77 קבצים × 10 בדיקות','','| # | קובץ | '+' | '.join(CHK)+' | הכרעה |','|---|---|'+'---|'*len(CHK)+'---|']
for i,n,link,chk,v,p in rows: L.append(f'| {i} | [{n}]({link}) | '+' | '.join(chk[c] for c in CHK)+f' | **{v}** |')
L+=['','## 4. טבלת הממצאים','','| # | קובץ / רכיב | קטגוריית כשל | החוק המופר | היקף החריגה | הכרעה |','|---|---|---|---|---|---|']
for l in fnd[1:]:
    a=l.split('\t'); L.append(f'| {a[0]} | {a[1]} · {a[2]} | {a[3]} | {a[4]} | {a[5]} | {a[6]} |')
L+=['','## 5. סיכום','','| הכרעה | קבצים |','|---|---|']+[f'| {k} | {V[k]} |' for k in ('פסול','חלקי','תקין')]
L+=['','| קטגוריה | ממצאים | קבצים |','|---|---|---|']
names={1:'1 עיוורון לציר הזמן',2:'2 ערבוב משטרים ופרמטרים',3:'3 מרקוביות / רציפות ללא איפוס',4:'4 ניתוק C מ-x, D_r במקום Ω_r, פירוק x',5:'5 מבנה סטטי כמחולל של Θ'}
for k in range(1,6): L.append(f'| {names[k]} | {cat[k]} | {len(catfiles[k])} |')
L+=['',open('AUDIT_TAIL.md').read().rstrip('\n')]
open('../AUDIT_77.md','w').write('\n'.join(L)+'\n'); print(V, dict(cat))
