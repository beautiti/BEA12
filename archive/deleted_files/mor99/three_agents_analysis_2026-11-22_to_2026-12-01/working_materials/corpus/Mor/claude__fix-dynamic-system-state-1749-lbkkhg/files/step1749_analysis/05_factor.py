#!/usr/bin/env python3
"""Prime factorisation of the moduli relevant to the z-recurrence."""
from math import comb
def fac(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def s(f): return " * ".join(f"{p}^{e}" if e>1 else str(p) for p,e in sorted(f.items()))
for name,N in [("|D| = 7*C(37,6)",7*comb(37,6)),
               ("C(37,6)",comb(37,6)),
               ("|S|",10898616),
               ("|C_1749| from 04",16244296),
               ("claimed 8*7*290077",8*7*290077)]:
    print(f"{name:24s} = {N:>12,}   =  {s(fac(N))}")
print()
print(f"check: 8 * 7 * 290077 = {8*7*290077:,}   vs  |C_1749| = 16,244,296   difference {8*7*290077-16244296}")
print(f"is 290077 prime? {fac(290077)}")
print(f"\ndivisors of |D| = {7*comb(37,6):,} up to 100000:")
N=7*comb(37,6); dv=[d for d in range(2,100001) if N%d==0]
print(" ",dv)
