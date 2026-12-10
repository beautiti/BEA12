# What actually re-appears in record n+1 out of record n (whole system, transitions inside a regime). Exact counts only.
import csv,sys,datetime as dt,collections as co
R=list(csv.DictReader(open(sys.argv[1]))); N=len(R)
X=[tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y'))) for r in R]
C=[int(r['Abc']) for r in R]; NA=[int(r['N_A']) for r in R]; K=[int(r['K']) for r in R]; S=[r['segment'] for r in R]
G=[(x[0]-1,)+tuple(x[i]-x[i-1]-1 for i in range(1,6))+(NA[n]-x[5],) for n,x in enumerate(X)]
J=[sum(v<C[n] for v in X[n]) for n in range(N)]
TR=[n for n in range(N-1) if S[n]==S[n+1]]; TI=[n for n in TR if K[n]==NA[n]]; TII=[n for n in TR if K[n]<NA[n]]
P=print; P('transitions inside regime:',len(TR),' type I:',len(TI),' type II:',len(TII))
P('1  shared values |x_n ∩ x_{n+1}|:',dict(sorted(co.Counter(len(set(X[n])&set(X[n+1])) for n in TR).items())))
P('1b transitions with >=1 shared value:',sum(1 for n in TR if set(X[n])&set(X[n+1])),'| total shared values summed over all transitions:',sum(len(set(X[n])&set(X[n+1])) for n in TR))
P('2  same value at same position x_k^{n+1}=x_k^n, per k:',[sum(X[n][k]==X[n+1][k] for n in TR) for k in range(6)])
P('2b number of positions kept per transition:',dict(sorted(co.Counter(sum(X[n][k]==X[n+1][k] for k in range(6)) for n in TR).items())))
P('3  C_{n+1}=C_n: type I',sum(C[n]==C[n+1] for n in TI),'of',len(TI),'| type II',sum(C[n]==C[n+1] for n in TII),'of',len(TII))
P('4  C_{n+1} ∈ x_n (C takes a value of the previous six):',sum(C[n+1] in X[n] for n in TR))
P('5  C_n ∈ x_{n+1} (previous C appears in the next six):',sum(C[n] in X[n+1] for n in TR))
P('6  type I: |(x_n∪{C_n}) ∩ (x_{n+1}∪{C_{n+1}})| :',dict(sorted(co.Counter(len((set(X[n])|{C[n]})&(set(X[n+1])|{C[n+1]})) for n in TI).items())))
P('7  same gap at same index g_i^{n+1}=g_i^n, per i:',[sum(G[n][i]==G[n+1][i] for n in TR) for i in range(7)])
P('8  j_{n+1}=j_n: type I',sum(J[n]==J[n+1] for n in TI),'of',len(TI),'| type II',sum(J[n]==J[n+1] for n in TII),'of',len(TII))
P('9  edge (C∈x) at n and at n+1, type II:',sum((C[n] in X[n]) and (C[n+1] in X[n+1]) for n in TII),'| edge at n:',sum(C[n] in X[n] for n in TII))
P('10 transitions where NOTHING of (x,C) re-appears (no shared value, C changed, C_{n+1}∉x_n, C_n∉x_{n+1}):',sum(1 for n in TR if not (set(X[n])&set(X[n+1])) and C[n]!=C[n+1] and C[n+1] not in X[n] and C[n] not in X[n+1]))
P('DONE')
