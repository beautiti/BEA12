# Tomi2 C4: recount D_bounded ([U19] III: 16,211,398 pairs, image in S 10,855,528) from laws III.1-III.4, exhaustively over D.
# Also: identity R>=C <=> j<=3, and |{C not in x}| = 7*C(36,6).
from itertools import combinations
from math import comb
variants={
 'III.1+III.2+III.3': lambda x,C: x[3]>=C and x[5]>=11 and x[0]<=24 and x[1]<=32 and x[2]<=34 and x[3]<=35 and x[4]>=7,
 'III.1+III.2+III.3+III.4': lambda x,C: x[3]>=C and x[5]>=11 and x[0]<=24 and x[1]<=32 and x[2]<=34 and x[3]<=35 and x[4]>=7 and x[1] not in (29,30,31) and x[4]!=8 and x[5] not in (12,14),
 'III.1+III.2': lambda x,C: x[3]>=C and x[5]>=11,
}
cnt={k:0 for k in variants}; img={k:set() for k in variants}; eq=0
for x in combinations(range(1,38),6):
    for C in range(1,8):
        j=sum(v<C for v in x); eq+= (x[3]>=C)==(j<=3)
        y=sorted(x+(C,)); m=(y[0]-1,)+tuple(y[i]-y[i-1] for i in range(1,7))+(37-y[6],)
        key=0
        for v in m: key=key*38+v
        for k,p in variants.items():
            if p(x,C): cnt[k]+=1; img[k].add(key)
print("R>=C <=> j<=3 on all of D:",eq,"of",7*comb(37,6))
for k in variants: print(f"{k:28s} pairs {cnt[k]:>12,d}  image in S {len(img[k]):>12,d}")
print("target [U19]: pairs 16,211,398 image 10,855,528")
