# Systematic map of the WHOLE system S1-S11: time, clocks, elements, and their coupling. Exact counts and sets only.
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
D=[dt.date.fromisoformat(r['date']) for r in R]
X=[tuple(int(r[k]) for k in ('Q','W','E','R','T','y')) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; I=[int(r['id']) for r in R]; S=[r['segment'] for r in R]
WD=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
seg=co.OrderedDict()
for n in range(N): seg.setdefault(S[n],[]).append(n)
P=lambda *a: print(*a)
P('## A. REGIMES (parameters, span, size)')
P('seg|first|last|rows|N_A|K|type|id_first|id_last')
for s,ns in seg.items():
    P(f"{s}|{D[ns[0]]}|{D[ns[-1]]}|{len(ns)}|{NA[ns[0]]}|{K[ns[0]]}|{'I' if K[ns[0]]==NA[ns[0]] else 'II'}|{I[ns[0]]}|{I[ns[-1]]}")
P('\n## B. TIME: record days per regime (weekday -> count), step h -> count')
for s,ns in seg.items():
    wd=co.Counter(WD[D[n].weekday()] for n in ns); h=co.Counter((D[n]-D[n-1]).days for n in ns if n>0)
    P(f"{s}| days {dict(sorted(wd.items(),key=lambda t:WD.index(t[0])))} | h {dict(sorted(h.items()))}")
P('\n## B2. TIME: weekday transitions (day_n -> day_{n+1}) per regime')
for s,ns in seg.items():
    tr=co.Counter((WD[D[n-1].weekday()],WD[D[n].weekday()]) for n in ns if n>0 and S[n-1]==s)
    P(f"{s}| "+', '.join(f"{a}->{b}:{c}" for (a,b),c in sorted(tr.items(),key=lambda t:-t[1])))
P('\n## B3. TIME: records per calendar year')
yc=co.Counter(d.year for d in D); P(' '.join(f"{y}:{c}" for y,c in sorted(yc.items())))
P('\n## C. ELEMENTS: observed range of each coordinate and of C per regime, vs law range [k, N_A-6+k]')
P('seg|x1|x2|x3|x4|x5|x6|C|law x1..x6')
for s,ns in seg.items():
    rng=[f"{min(X[n][k] for n in ns)}-{max(X[n][k] for n in ns)}" for k in range(6)]
    P(f"{s}|"+'|'.join(rng)+f"|{min(C[n] for n in ns)}-{max(C[n] for n in ns)}|"+','.join(f"{k+1}-{NA[ns[0]]-6+k+1}" for k in range(6)))
P('\n## C2. ELEMENTS: values never taken by each coordinate within its law range, per regime')
for s,ns in seg.items():
    out=[]
    for k in range(6):
        law=set(range(k+1,NA[ns[0]]-6+k+2)); seen={X[n][k] for n in ns}; out.append(f"x{k+1}:{len(law-seen)}")
    seenC={C[n] for n in ns}; out.append(f"C:{len(set(range(1,K[ns[0]]+1))-seenC)}")
    P(f"{s}| unseen counts "+' '.join(out))
P('\n## D. MOVEMENT between consecutive records (within regime): overlap |x_n ∩ x_{n+1}| -> count')
for s,ns in seg.items():
    ov=co.Counter(len(set(X[n-1])&set(X[n])) for n in ns if n>0 and S[n-1]==s)
    P(f"{s}| {dict(sorted(ov.items()))}")
P('\n## D2. MOVEMENT of C: C_{n+1}-C_n mod K -> count (within regime); C_{n+1}==C_n count; C_{n+1} in x_n count')
for s,ns in seg.items():
    k=K[ns[0]]; pr=[n for n in ns if n>0 and S[n-1]==s]
    dc=co.Counter((C[n]-C[n-1])%k for n in pr)
    P(f"{s}| K={k} same={dc.get(0,0)} C_next_in_x_prev={sum(1 for n in pr if C[n] in X[n-1])} | dC mod K {dict(sorted(dc.items()))}")
P('\n## E. COUPLING time <-> elements: overlap |x_n∩x_{n+1}| by step h (whole system, within regime)')
tab=co.defaultdict(co.Counter)
for n in range(1,N):
    if S[n]==S[n-1]: tab[(D[n]-D[n-1]).days][len(set(X[n-1])&set(X[n]))]+=1
for h in sorted(tab): P(f"h={h}| {dict(sorted(tab[h].items()))}")
P('\n## E2. COUPLING: C value by weekday (whole system, type II regimes only: K<N_A)')
for s,ns in seg.items():
    if K[ns[0]]==NA[ns[0]]: continue
    t=co.defaultdict(co.Counter)
    for n in ns: t[WD[D[n].weekday()]][C[n]]+=1
    P(f"{s}| "+' ; '.join(f"{d}:{dict(sorted(t[d].items()))}" for d in WD if d in t))
P('\n## F. INVARIANTS checked on all rows')
P('ascending chain & law range ok:',sum(1 for n in range(N) if all(X[n][i]<X[n][i+1] for i in range(5)) and all(i+1<=X[n][i]<=NA[n]-6+i+1 for i in range(6))),'of',N)
P('sum of gaps g = N_A-6 (after sorting x):',sum(1 for n in range(N) if (lambda x:(x[0]-1)+sum(x[i]-x[i-1]-1 for i in range(1,6))+(NA[n]-x[5]))(sorted(X[n]))==NA[n]-6),'of',N)
P('type I rows with C not in x:',sum(1 for n in range(N) if K[n]==NA[n] and C[n] not in X[n]),'of',sum(1 for n in range(N) if K[n]==NA[n]))
P('DONE')
