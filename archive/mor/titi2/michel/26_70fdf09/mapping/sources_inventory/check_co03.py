"""C__03_CO_combinatorial_optimization.md — checks on raw S11 (x sorted). Readings (mine, stated):
fibre f(m)=1 if C∈x else #{y≤7}; d_M = ½‖Δm‖₁; 'c mod 2' conservation = C_{t+1} ≡ C_t (mod 2), exceptions counted over 1,748 steps;
comparable pairs = S11 pairs (i<j) comparable in the componentwise order on x (Δ lattice), and separately on m."""
import csv, itertools as it, collections as co
R=[r for r in csv.DictReader(open('../decisions/input_from_raw_S.csv')) if r['segment']=='S11']
for r in R:
    r['x']=sorted(int(r[c]) for c in 'Q W E R T y'.split()); r['C']=int(r['Abc']); y=sorted(r['x']+[r['C']])
    r['m']=[y[0]-1]+[y[i]-y[i-1] for i in range(1,7)]+[37-y[6]]; r['j']=sum(v<r['C'] for v in r['x'])
    r['fib']=1 if r['C'] in r['x'] else sum(v<=7 for v in y)
inx=[r for r in R if r['C'] in r['x']]; out=[r for r in R if r['C'] not in r['x']]
print('M-B174 C∈x ⟹ f=1:',sum(r['fib']==1 for r in inx),'of',len(inx),'| C∉x ⟹ f≥j+1 violations',sum(r['fib']<r['j']+1 for r in out),'of',len(out))
print('M-B153 C parity changes (exceptions to c mod 2 conservation):',sum((a['C']-b['C'])%2!=0 for a,b in zip(R,R[1:])),'of',len(R)-1)
dM=[sum(abs(p-q) for p,q in zip(a['m'],b['m']))//2 for a,b in zip(R,R[1:])]; print('M-B173 d_M on S11 steps: min',min(dM),'max',max(dM))
le=lambda a,b: all(p<=q for p,q in zip(a,b))
cx=sum(1 for a,b in it.combinations(R,2) if le(a['x'],b['x']) or le(b['x'],a['x']))
cm=sum(1 for a,b in it.combinations(R,2) if le(a['m'],b['m']) or le(b['m'],a['m']))
cxc=sum(1 for a,b in it.combinations(R,2) if le(a['x']+[a['C']],b['x']+[b['C']]) or le(b['x']+[b['C']],a['x']+[a['C']]))
print('M-B191 comparable S11 pairs: on x',cx,'| on (x,C)',cxc,'| on m',cm,'(source 118,074)')
print('M-B187 max e with e·S<W:',[(W,S,(W-1)//S) for W,S in ((1740,10),(1704,63),(1584,211))])
