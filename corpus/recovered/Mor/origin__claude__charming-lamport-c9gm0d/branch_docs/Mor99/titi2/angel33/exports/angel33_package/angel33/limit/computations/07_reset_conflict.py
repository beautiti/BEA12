# מכונה עם איפוס בכל פער: אם שני בלוקים באותו משטר מקבלים אותה מילת קלט (לוח) מתחילתם, הם חייבים לתת אותה מילת פלט.
# סתירה כזאת שוללת מכונת Mealy עם איפוס בכל גודל k (הוכחה לוגית). בנוסף: גודל מינימלי מדויק במקטע אוטונומי (קלט קבוע).
from common import *
d=load(); B=blocks(d)
dowc=lambda j: {1:'Tue',5:'Sat',3:'Thu'}.get(int(d.dow.iloc[j]),'oth')
hh=d.h.fillna(0).astype(int).values; C=d.C.values.astype(int); seg=d.segment.values
for inp_name,inp in [('calendar (day,h)',lambda j:(dowc(j),hh[j])),('no input (autonomous)',lambda j:0)]:
    print(f'== input = {inp_name} ==')
    for s in SEGS:
        idx=np.where(seg==s)[0]
        runs=[]
        for b in sorted(set(B[idx])):
            ib=[i for i in idx if B[i]==b]
            runs.append([(inp(j),C[j]) for j in ib[1:]])
        conf=[]
        for a in range(len(runs)):
            for b in range(a+1,len(runs)):
                for t,((u1,o1),(u2,o2)) in enumerate(zip(runs[a],runs[b])):
                    if u1!=u2: break
                    if o1!=o2: conf.append((a,b,t+1)); break
        print(f'  {s}: blocks {len(runs)}; pairs of blocks with same input prefix but different output: {len(conf)} {conf[:6]}')
    print()
# exact minimal size of an autonomous machine (Moore/Mealy, constant input) generating a single sequence: min over period p of (mu(p)+p)
def min_autonomous(o):
    L=len(o); best=L
    for p in range(1,L):
        mu=0
        for t in range(L-p-1,-1,-1):
            if o[t]!=o[t+p]: mu=t+1; break
        best=min(best,mu+p)
    return best
for s in SEGS:
    idx=np.where(seg==s)[0]
    if len(set(B[idx]))==1 and len(idx)>2:
        o=list(C[idx[1:]]); print(f'  {s}: single block, {len(o)} outputs; exact minimal autonomous machine size = {min_autonomous(o)}')
