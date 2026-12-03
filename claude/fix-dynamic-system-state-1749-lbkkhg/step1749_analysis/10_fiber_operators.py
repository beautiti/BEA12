#!/usr/bin/env python3
"""Fiber conditioning (computation 2, step 'separation of variables').
For each fiber Omega_c = {n : pi(omega_n) = c} test whether the transition acts as
  (a) a fixed coordinate permutation sigma_c in S_7 on the m-vector,
  (b) a fixed translation v_c (same step vector every time),
  (c) an affine map m_(n+1) = A_c m_n + b_c over Z,
all validated on train 1..1500 and tested on 1501..1748."""
import json, collections, itertools, datetime as dt, numpy as np
NA=37
with open("s11.json",encoding="utf-8") as fh: R=json.load(fh)
n=len(R)
def mvec(x,C):
    Y=sorted(list(x)+[C]); return [Y[0]-1]+[Y[i+1]-Y[i] for i in range(6)]+[NA-Y[6]]
M=np.array([mvec(r["x"],r["C"]) for r in R],dtype=np.int64)
phi=np.array([r["phi"] for r in R]); D=np.array([0]+[R[i]["Delta"] for i in range(1,n)])
dd=[dt.date.fromisoformat(r["date"]) for r in R]
PROJ={ "(phi_n, Delta)":        lambda i:(int(phi[i]),int(D[i+1])),
       "(phi_n, phi_n+1, w)":   lambda i:(int(phi[i]),int(phi[i+1]),int(D[i+1])//7),
       "(phi_n, Delta, month)": lambda i:(int(phi[i]),int(D[i+1]),dd[i].month) }
SPLIT=1500
print(f"transitions: {n-1}   train 0..{SPLIT-1}   test {SPLIT}..{n-2}")
for pname,f in PROJ.items():
    fib=collections.defaultdict(list)
    for i in range(n-1): fib[f(i)].append(i)
    print(f"\n=== projection {pname} : {len(fib)} fibers")
    print(f"{'fiber':26s} {'size':>5s} {'const v':>8s} {'perm in S_7':>12s} {'affine A,b':>11s}")
    for c,ix in sorted(fib.items(), key=lambda t:-len(t[1]))[:8]:
        V=M[np.array(ix)+1]-M[np.array(ix)]
        constv = len({tuple(v) for v in V.tolist()})==1
        # fixed permutation of coordinates:  m_(n+1) = P m_n for one P in S_8
        perm=None
        for p in itertools.permutations(range(8)):
            if all((M[i+1]==M[i][list(p)]).all() for i in ix): perm=p; break
        # affine over Z fitted on the train part, verified on the test part
        tr=[i for i in ix if i<SPLIT]; te=[i for i in ix if i>=SPLIT]
        aff="n/a"
        if len(tr)>=9:
            Xtr=np.c_[M[tr].astype(float),np.ones(len(tr))]
            Ytr=M[np.array(tr)+1].astype(float)
            sol,res,rk,sv=np.linalg.lstsq(Xtr,Ytr,rcond=None)
            pred_tr=np.rint(Xtr@sol).astype(np.int64)
            exact_tr=int((pred_tr==M[np.array(tr)+1]).all(1).sum())
            if te:
                Xte=np.c_[M[te].astype(float),np.ones(len(te))]
                pred_te=np.rint(Xte@sol).astype(np.int64)
                exact_te=int((pred_te==M[np.array(te)+1]).all(1).sum())
                aff=f"{exact_tr}/{len(tr)},{exact_te}/{len(te)}"
            else: aff=f"{exact_tr}/{len(tr)},-"
        print(f"{str(c):26s} {len(ix):5d} {str(constv):>8s} {str(perm is not None):>12s} {aff:>11s}")
