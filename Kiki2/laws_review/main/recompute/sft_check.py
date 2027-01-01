"""Recompute from raw 06_records_full.csv: C pair matrix, h forbidden pairs, weekly patterns (Tue..Mon), slot stealing, golden-mean skeleton."""
import csv,sys,numpy as np,datetime as dt,collections
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8-sig')))
C=[int(r['C']) for r in R]; M=np.zeros((7,7))
for a,b in zip(C,C[1:]): M[a-1,b-1]+=1
P=M/M.sum(1,keepdims=True); ev=sorted(abs(np.linalg.eigvals(P)),reverse=True)
print('C pairs nonzero',int((M>0).sum()),'/49 ; min count',int(M.min()),'; lambda_max of 0/1 matrix',round(max(abs(np.linalg.eigvals((M>0).astype(float)))),6),'; ln =',round(np.log(7),4),'; 2nd eigenvalue of P',round(ev[1],4))
h=[int(r['h']) for r in R[1:]]; hs=sorted(set(h)); pr=collections.Counter(zip(h,h[1:]))
print('hSet',hs,'; pairs observed',len(pr),'of',len(hs)**2,'; forbidden',len(hs)**2-len(pr),'; 5->5',pr[(5,5)],'; successors of h>=7',sorted(set(b for (a,b) in pr if a>=7)),'; h>=7 followed by h>=7:',sum(v for (a,b),v in pr.items() if a>=7 and b>=7), {k:v for k,v in pr.items() if k[0]>=7 and k[1]>=7})
D=[dt.date.fromisoformat(r['date']) for r in R]
tue=lambda d: d-dt.timedelta(days=(d.weekday()-1)%7)
w=collections.OrderedDict(); k=tue(D[0])
while k<=tue(D[-1]): w[k]=[0]*7; k+=dt.timedelta(7)
for d in D: w[tue(d)][(d-tue(d)).days]=1
pat=[''.join(map(str,v)) for v in w.values()]; T=collections.Counter(zip(pat,pat[1:]))
print('weekly patterns (Tue..Mon)',len(set(pat)),'; active transitions',len(T),'of',len(set(pat))**2)
for a in sorted(set(a for a,b in T if a[-1]=='1')): print('  week ending with Monday',a,'->',{b:v for (x,b),v in T.items() if x==a})
st=sorted(set(pat)); ix={p:i for i,p in enumerate(st)}; A=np.zeros((len(st),)*2)
for (a,b),v in T.items(): A[ix[a],ix[b]]=v
for thr in (1,100):
    B=(A>=thr).astype(float); kp=np.where((B.sum(0)+B.sum(1))>0)[0]; B=B[np.ix_(kp,kp)]; lam=max(abs(np.linalg.eigvals(B)))
    print('threshold',thr,': states',len(kp),[st[i] for i in kp] if len(kp)<4 else '','; lambda_max',round(lam,6),'; h_top (nats)',round(np.log(lam),4))
print('most frequent week transitions',T.most_common(4))
