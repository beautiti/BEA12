# Regime boundaries from data alone: interval (L, U] where the boundary must lie, plus calendar changes inside it.
import sys, numpy as np
sys.argv=['x','b2/analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx','b2/analysis_scripts/blind_audit/agent_workspace/data/segments.csv']
exec(open('b2/analysis_scripts/blind_audit/agent_workspace/gen/common.py').read())
df,segs,iss=load_data(sys.argv[1],sys.argv[2],verbose=False); c=chrono(df)
X=c[COLS6].to_numpy(); A=c['Abc'].to_numpy(); D=list(c['date']); N=len(c)
wd=[d.isoweekday()%7 for d in D]  # 0=Sun..6=Sat
names=['א','ב','ג','ד','ה','ו','ש']
def ok(i,s):
    r=(X[i].max()<=s['N_A']) and (A[i]<=s['K'])
    if s['separation']=='True': r=r and (A[i] not in X[i])
    return r
first={s['segment']:min(i for i in range(N) if c.segment[i]==s['segment']) for s in segs}
print('S | תאריכים | שורות | N_A | K | הפרדה | max x בפועל | max Abc בפועל | Abc∈x בשורות')
for s in segs:
    I=[i for i in range(N) if c.segment[i]==s['segment']]
    print(f"{s['segment']} | {D[I[0]]}…{D[I[-1]]} | {len(I)} | {s['N_A']} | {s['K']} | {s['separation']} | {X[I].max()} | {A[I].max()} | {sum(A[i] in X[i] for i in I)}")
print()
for a,b in zip(segs[:-1],segs[1:]):
    U=next((i for i in range(first[a['segment']],N) if not ok(i,a)),None)
    Ls=[i for i in range(0,U if U is not None else N) if not ok(i,b)]
    L=Ls[-1] if Ls else -1
    seg_b=first[b['segment']]
    Ue=U if U is not None else N
    amb=Ue-L-1
    # calendar: gap pattern / weekday set change inside (L,U]
    cal=[]
    for i in range(max(L,1),min(Ue+1,N)):
        g0=(D[i]-D[i-1]).days
        if wd[i] not in {wd[j] for j in range(max(0,i-60),i)}: cal.append(f"יום {names[wd[i]]} ראשון ב־{D[i]}")
    why_U = f"{D[U]} ({'x max '+str(X[U].max()) if X[U].max()>a['N_A'] else ('Abc '+str(A[U]) if A[U]>a['K'] else 'Abc∈x')})" if U is not None else 'אין'
    why_L = f"{D[L]} ({'x max '+str(X[L].max()) if X[L].max()>b['N_A'] else ('Abc '+str(A[L]) if A[L]>b['K'] else 'Abc∈x')})" if L>=0 else 'אין'
    print(f"{a['segment']}→{b['segment']} | גבול ב־segments: {D[seg_b]} | L (אחרון שפוסל את {b['segment']}): {why_L} | U (ראשון שפוסל את {a['segment']}): {why_U} | שורות בתוך המרווח: {amb} | לוח שנה במרווח: {cal[:2]}")
