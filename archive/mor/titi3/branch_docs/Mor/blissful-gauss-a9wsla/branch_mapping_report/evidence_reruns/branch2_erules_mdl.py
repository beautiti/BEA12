# E-rules on S11: (a) falsifiability over D, (b) exact two-part MDL with selection cost, (c) prequential (past-only) exceptions.
import sys, numpy as np, math
from math import comb, log2
sys.argv=['x','b2/analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx','b2/analysis_scripts/blind_audit/agent_workspace/data/segments.csv']
exec(open('b2/analysis_scripts/blind_audit/agent_workspace/gen/common.py').read())
df,segs,iss=load_data(sys.argv[1],sys.argv[2],verbose=False)
s=seg_rows(df,'S11'); X=s[COLS6].to_numpy(np.int64); A=s['Abc'].to_numpy(np.int64); n=len(X)
Q,W,E,R,T,Y=X.T; sm=X.sum(1)
ND=7*comb(37,6)
# |D_E| from full enumeration (T06 output, reproduced there)
DE={'E2':16256982,'E3':16263286,'E4':16252467,'E5':16272018,'E6':16266320,'E7':16242324}
ok={'E2':(A!=R)&(A!=T)&(A!=Y),'E3':R>=A,'E4':Q<=23,'E5':Y>=11,'E6':((T-Q)>4)&((Y-W)>4),'E7':(sm>=41)&(sm<=182)}
# R = size of the family the rule was selected from (threshold families): E4 Q<=q q=1..32 ->32; E5 y>=v 6..37 ->32; E7 two thresholds over [21,207] -> C(187,2)+187; E6 run<=r r=1..6 ->6; E3 pos<=p p=1..7 ->7; E2 Abc not in subset of 6 positions ->2^6
Rfam={'E2':64,'E3':7,'E4':32,'E5':32,'E6':6,'E7':comb(187,2)+187}
print(f"n={n}  baseline L0 = n*log2|D| = {n*log2(ND):.1f} bits")
print("rule | viol_in_D | k_exc_S11 | gain_bits(before sel.) | sel_cost log2R | net_gain | prequential exceptions")
for e in ['E2','E3','E4','E5','E6','E7']:
    k=int((~ok[e]).sum()); de=DE[e]
    L= log2(n+1) + log2(comb(n,k)) + k*log2(ND-de) + (n-k)*log2(de)
    gain=n*log2(ND)-L; sel=log2(Rfam[e])
    print(f"{e} | {ND-de:>6} | {k} | {gain:8.2f} | {sel:6.2f} | {gain-sel:8.2f} |", end=' ')
    # prequential: threshold from past only
    if e=='E4': v=Q; run=np.maximum.accumulate(v); pe=int((v[1:]>run[:-1]).sum())
    elif e=='E5': v=Y; run=np.minimum.accumulate(v); pe=int((v[1:]<run[:-1]).sum())
    elif e=='E7':
        lo=np.minimum.accumulate(sm); hi=np.maximum.accumulate(sm); pe=int(((sm[1:]<lo[:-1])|(sm[1:]>hi[:-1])).sum())
    else: pe=k
    print(pe)
