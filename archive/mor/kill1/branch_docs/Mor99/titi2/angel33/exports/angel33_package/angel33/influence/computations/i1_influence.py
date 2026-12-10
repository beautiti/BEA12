# Influence checks on the WHOLE system S1-S11, per regime, with an alignment control.
# A component "influences" a target here in one of two exact senses:
#  (E) exact constraint: some combinations never occur although allowed by the laws (reported with record counts);
#  (R) refinement: adding the component to a key closes conflicts (two rows, same key, different target).
#  Refinement always closes some conflicts just by splitting keys, so each result is compared with a CONTROL
#  key of identical structure but shifted by one record (component taken from record n+1 instead of n).
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]; PH=[d.weekday() for d in D]
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; I=[int(r['id']) for r in R]; S=[r['segment'] for r in R]
seg=co.OrderedDict()
for n in range(N): seg.setdefault(S[n],[]).append(n)
P=print
P('## 0. Is the regime (hence Omega_n) a function of the date? segments as date intervals:')
iv=[(s,str(D[ns[0]]),str(D[ns[-1]])) for s,ns in seg.items()]
P(iv); P('intervals disjoint and ordered:',all(D[seg[a][-1]]<D[seg[b][0]] for a,b in zip(list(seg)[:-1],list(seg)[1:])))
def conflicts(rows,keyf,tg):
    m=co.defaultdict(set)
    for n in rows: m[keyf(n)].add(tg(n))
    return sum(1 for v in m.values() if len(v)>1),len(m)
P('\n## 1. C ← x (same record): exact constraints')
for s,ns in seg.items():
    k=K[ns[0]]; na=NA[ns[0]]
    tI=sum(C[n] not in X[n] for n in ns)
    bnd=[sum(C[n]<=X[n][q] for n in ns) for q in range(6)]
    P(f"{s}| type {'I' if k==na else 'II'} rows={len(ns)} | C∉x: {tI} | C<=x_k counts {bnd}")
P('\n## 2. C ← weekday φ (same record): for each weekday with >= 3K records, C values that never occur')
for s,ns in seg.items():
    k=K[ns[0]]; byd=co.defaultdict(list)
    for n in ns: byd[PH[n]].append(C[n])
    out=[]
    for d,vs in sorted(byd.items()):
        miss=sorted(set(range(1,k+1))-set(vs))
        out.append(f"φ={d}:n={len(vs)}{' missing '+str(miss) if (miss and len(vs)>=3*k) else ''}")
    P(f"{s}| K={k} | "+' ; '.join(out))
P('\n## 3. C_{n+1} ← (C_n, φ_{n+1}) and the added effect of id mod q, with control (id taken from the next record)')
for s,ns in seg.items():
    rows=[n for n in ns if n+1<N and S[n+1]==s and n+2<N]
    if len(rows)<20: continue
    base=conflicts(rows,lambda n:(C[n],PH[n+1]),lambda n:C[n+1])
    line=[f"base(C_n,φ)={base[0]}/{base[1]}"]
    for q in (2,3,7,14,49):
        a=conflicts(rows,lambda n:(C[n],PH[n+1],I[n+1]%q),lambda n:C[n+1])
        c=conflicts(rows,lambda n:(C[n],PH[n+1],I[n+2]%q),lambda n:C[n+1])
        line.append(f"q={q}: with id {a[0]}/{a[1]} | control {c[0]}/{c[1]}")
    P(f"{s}| "+' ; '.join(line))
P('\n## 4. C_n ← id_n mod q (same record): conflicts with id vs control (id of next record), q in {2,3,7,14,49}')
for s,ns in seg.items():
    rows=[n for n in ns if n+1<N]
    out=[]
    for q in (2,3,7,14,49):
        a=conflicts(rows,lambda n:I[n]%q,lambda n:C[n]); c=conflicts(rows,lambda n:I[n+1]%q,lambda n:C[n])
        out.append(f"q={q}: id {a[0]}/{a[1]} control {c[0]}/{c[1]}")
    P(f"{s}| "+' ; '.join(out))
P('\n## 5. exact relation C ≡ a·id + b (mod K) inside each regime (all a,b)')
for s,ns in seg.items():
    k=K[ns[0]]; sol=[(a,b) for a in range(k) for b in range(k) if all((C[n]-1-a*I[n]-b)%k==0 for n in ns)]
    P(f"{s}| K={k} solutions={sol}")
P('DONE')
