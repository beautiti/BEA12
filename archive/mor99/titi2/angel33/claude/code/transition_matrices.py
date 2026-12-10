import sys,io,contextlib; sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()):
    from derive import *
import numpy as np
def mat(a,b,K):
    M=np.zeros((K,K),dtype=np.int64)
    for u,w in zip(a,b): M[u,w]+=1
    return M
def dev(M):  # distance from the rank-1 matrix of its own marginals (Frobenius^2, exact rational *n)
    n=M.sum(); E=np.outer(M.sum(1),M.sum(0))
    return int(((M*n-E)**2).sum())
out={}
for s in SEGS:
    v=S[s]; n=len(v)
    if n<10: continue
    res={}
    for var,K,f in (('C',v[0]['K'],lambda r:r['C']-1),('j',7,lambda r:r['j'])):
        seq=[f(r) for r in v]; a,b=seq[:-1],seq[1:]
        M=mat(a,b,K); real=dev(M)
        ctrl=[dev(mat(a,list(np.roll(b,L)),K)) for L in range(1,len(b))]
        res[var]=dict(matrix=M.tolist(),rank1_deviation=real,shifts_with_smaller_or_equal=int(sum(c<=real for c in ctrl)),n_shifts=len(ctrl))
    out[s]=res
    print(s,'C: real dev rank among shifts',res['C']['shifts_with_smaller_or_equal'],'/',res['C']['n_shifts'],'| j:',res['j']['shifts_with_smaller_or_equal'],'/',res['j']['n_shifts'])
print(dump('transition_matrices.json',out))
print(np.array(out['S11']['C']['matrix']))
