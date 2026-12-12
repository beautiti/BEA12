import csv,sys,collections
R=list(csv.DictReader(open(sys.argv[1])))
def st(r): return tuple(sorted(int(r[k]) for k in 'Q W E R T y'.split()))
print('rows',len(R))
for seg in [None,'S11']:
    rr=[r for r in R if seg is None or r['segment']==seg]
    xs=collections.Counter(st(r) for r in rr)
    xc=collections.Counter((st(r),int(r['Abc'])) for r in rr)
    coll=sum(int(r['Abc']) in st(r) for r in rr)
    print(seg or 'ALL','n',len(rr),'distinct x',len(xs),'repeated x groups',sum(v>1 for v in xs.values()),
          'distinct (x,C)',len(xc),'repeated (x,C) groups',sum(v>1 for v in xc.values()),'C in x (collision)',coll)
    for k,v in xc.items():
        if v>1: print('  repeat (x,C)',k,[ (r['id'],r['date'],r['segment']) for r in rr if (st(r),int(r['Abc']))==k])
    if seg is None:
        for k,v in xs.items():
            if v>1: print('  repeat x',k,[(r['id'],r['date'],r['segment'],r['Abc']) for r in rr if st(r)==k])
# per-regime collisions
c=collections.Counter(); n=collections.Counter()
for r in R:
    n[r['segment']]+=1; c[r['segment']]+= int(r['Abc']) in st(r)
print('collisions per segment',{s:(c[s],n[s]) for s in sorted(n,key=lambda s:int(s[1:]))})
