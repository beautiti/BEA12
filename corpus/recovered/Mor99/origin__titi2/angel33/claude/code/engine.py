import numpy as np
def codes(vals):
    d={};return np.array([d.setdefault(v,len(d)) for v in vals],dtype=np.int64)
def contra(P,Y):
    """number of excess values: |distinct (P,Y)| - |distinct P|  (0 <=> P determines Y)"""
    return len(np.unique(P*(Y.max()+1)+Y))-len(np.unique(P))
def shift_test(P,Y):
    """P,Y aligned arrays of equal length M. Real alignment L=0 vs all cyclic shifts L=1..M-1 of Y.
    returns real, min/max over shifts, #shifts with contradictions <= real (exhaustive over Z_M)."""
    M=len(P); P=np.asarray(P); Y=np.asarray(Y); real=contra(P,Y)
    base=Y.max()+1; nP=len(np.unique(P)); cs=np.empty(M-1,dtype=np.int64)
    for L in range(1,M):
        cs[L-1]=len(np.unique(P*base+np.roll(Y,L)))-nP
    return dict(M=int(M),keys=int(nP),ydistinct=int(len(np.unique(Y))),real=int(real),
                shift_min=int(cs.min()),shift_max=int(cs.max()),
                shifts_le_real=int((cs<=real).sum()),shifts_lt_real=int((cs<real).sum()),n_shifts=int(M-1))
