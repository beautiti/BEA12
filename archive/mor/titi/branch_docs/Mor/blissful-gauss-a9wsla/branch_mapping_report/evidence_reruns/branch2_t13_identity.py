import sys, numpy as np, math
sys.argv=['x','b2/analysis_scripts/blind_audit/agent_workspace/data/jspreadsheet.xlsx','b2/analysis_scripts/blind_audit/agent_workspace/data/segments.csv']
exec(open('b2/analysis_scripts/blind_audit/agent_workspace/gen/common.py').read())
df,segs,iss=load_data(sys.argv[1],sys.argv[2],verbose=False)
s=seg_rows(df,'S11'); X=s[COLS6].to_numpy(np.int64); A=s['Abc'].to_numpy(np.int64)
z=(7*rank_np(X)+A-1).astype(float)
def ac(x,k):
    x=x-x.mean(); return (x[:-k]*x[k:]).sum()/(x*x).sum()
r1,r2=ac(z,1),ac(z,2)
print('lag1 r1=%.4f lag2 r2=%.4f'%(r1,r2))
print('pred Corr(z,dz)  = -sqrt((1-r1)/2) = %.4f  | observed -0.6942'%(-math.sqrt((1-r1)/2)))
print('pred Corr(dz,dz+)= (2r1-1-r2)/(2(1-r1)) = %.4f | observed -0.4842'%((2*r1-1-r2)/(2*(1-r1))))
print('pred Corr(z,d2z) = -(1-r1)/sqrt((1-r1)*... ) approx -sqrt(2/3)= %.4f | observed -0.8061'%(-math.sqrt(2/3)))
# HF share of |1-e^{iw}|^2 weighted flat spectrum: integral_{.25}^{.5} (2-2cos 2pi f) / integral_0^.5
f=np.linspace(0,0.5,200001); w=2-2*np.cos(2*np.pi*f)
print('HF share of differencing filter under flat spectrum = %.4f | observed 0.7942'%(w[f>0.25].sum()/w.sum()))
