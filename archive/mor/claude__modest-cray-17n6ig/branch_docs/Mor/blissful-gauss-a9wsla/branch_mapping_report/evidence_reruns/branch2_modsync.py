import sys, numpy as np
sys.argv=['x','b2/analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx','b2/analysis_scripts/blind_audit/agent_workspace/data/segments.csv']
exec(open('b2/analysis_scripts/blind_audit/agent_workspace/gen/common.py').read())
df,segs,iss=load_data(sys.argv[1],sys.argv[2],verbose=False)
for lab,sub in [('ALL4558',chrono(df)),('S11',seg_rows(df,'S11'))]:
    X=sub[COLS6].to_numpy(np.int64); A=sub['Abc'].to_numpy(np.int64)
    R=rank_np(X); dR=np.diff(R)%7; dA=np.diff(A)%7
    print(lab,'steps',len(dR),'ΔRank mod7 == ΔAbc mod7 :',int((dR==dA).sum()))
