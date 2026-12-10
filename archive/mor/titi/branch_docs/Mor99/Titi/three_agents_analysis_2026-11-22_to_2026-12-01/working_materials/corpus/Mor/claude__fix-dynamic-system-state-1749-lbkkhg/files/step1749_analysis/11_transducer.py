#!/usr/bin/env python3
"""Sliding-window transducer (computation 2, model 2).
Pattern tau_n = the order relation between x_(n+1) and the union x_n U x_(n-1) U x_(n-2),
encoded as, for each of the 6 coordinates of x_(n+1), whether the value appeared in
x_n, in x_(n-1), in x_(n-2), or in none.  Tests whether (tau pattern, omega) is
determined by the window, with train 1..1500 / test 1501..1748."""
import json, collections, datetime as dt, numpy as np
with open("s11.json",encoding="utf-8") as fh: R=json.load(fh)
n=len(R); SPLIT=1500
X=[set(r["x"]) for r in R]; XL=[list(r["x"]) for r in R]
C=[r["C"] for r in R]; phi=[r["phi"] for r in R]
D=[0]+[R[i]["Delta"] for i in range(1,n)]
dd=[dt.date.fromisoformat(r["date"]) for r in R]

print("=== A. how many values of x_(n+1) come from the 3-step window")
rows=[]
for i in range(2,n-1):
    U=X[i]|X[i-1]|X[i-2]
    inw=len(X[i+1]&U)
    rows.append(inw)
cnt=collections.Counter(rows)
print(f"  transitions examined: {len(rows)}")
print(f"  |x_(n+1) ∩ (x_n ∪ x_(n-1) ∪ x_(n-2))| :", dict(sorted(cnt.items())))
print(f"  mean overlap: {np.mean(rows):.4f}  of 6")
tot=len(set(range(1,38)))
print(f"  expected overlap if x_(n+1) were any 6-subset of 1..37 : 6*|U|/37 for mean |U| = "
      f"{np.mean([len(X[i]|X[i-1]|X[i-2]) for i in range(2,n-1)]):.3f}  ->  "
      f"{6*np.mean([len(X[i]|X[i-1]|X[i-2]) for i in range(2,n-1)])/37:.4f}")

print("\n=== B. per-coordinate source pattern tau_n")
pat=collections.Counter()
for i in range(2,n-1):
    t=[]
    for v in XL[i+1]:
        t.append(1 if v in X[i] else 2 if v in X[i-1] else 3 if v in X[i-2] else 0)
    pat[tuple(t)]+=1
print(f"  distinct tau patterns observed: {len(pat)} of 4^6 = 4096 possible")
print(f"  the 8 most frequent:")
for p,k in pat.most_common(8): print(f"     {p}  x{k}")
print(f"  patterns occurring once: {sum(1 for v in pat.values() if v==1)}")

print("\n=== C. is tau_n determined by the window and omega ?  train/test")
KEYS={
 "(phi_n, Delta)":                 lambda i:(phi[i],D[i+1]),
 "(phi_n, Delta, |overlap|)":      lambda i:(phi[i],D[i+1],len(X[i]&X[i-1])),
 "(x_n, phi_n, Delta)":            lambda i:(tuple(XL[i]),phi[i],D[i+1]),
 "(x_n, x_(n-1), x_(n-2), omega)": lambda i:(tuple(XL[i]),tuple(XL[i-1]),tuple(XL[i-2]),phi[i],D[i+1]),
}
print(f"{'key':34s} {'ctx(train)':>11s} {'contradictory':>14s} {'test matched':>13s} {'test correct':>13s}")
for name,f in KEYS.items():
    g=collections.defaultdict(set)
    for i in range(2,SPLIT):
        t=tuple(1 if v in X[i] else 2 if v in X[i-1] else 3 if v in X[i-2] else 0 for v in XL[i+1])
        g[f(i)].add(t)
    bad=sum(1 for v in g.values() if len(v)>1)
    matched=0; correct=0
    for i in range(SPLIT,n-1):
        k=f(i)
        if k in g and len(g[k])==1:
            matched+=1
            t=tuple(1 if v in X[i] else 2 if v in X[i-1] else 3 if v in X[i-2] else 0 for v in XL[i+1])
            if t==next(iter(g[k])): correct+=1
    print(f"{name:34s} {len(g):11d} {bad:14d} {matched:13d} {correct:13d}")
