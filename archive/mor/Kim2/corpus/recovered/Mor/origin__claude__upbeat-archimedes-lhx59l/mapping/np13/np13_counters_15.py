"""NP13 — the counters, on 15 rows, under two readings, side by side. Nothing is decided.
Input: the same file the source script reads (hidden.py line 2), copy in this repo:
  branch_docs/Mor/serene-meitner-ufbwlj/unified_units/06_records_full.csv  (cls column as written there).
Reading 1 — the source code (T4_rerun/hidden.py, lines 4-6, verbatim logic):
  mu_n = (added_sofar, replaced_sofar), cumulative from S11 n=0, no reset, record n included.
Reading 2 — MINE (assumption, not in any source): tau_{n+1} := cls of record n+1; H_n := records 0..n;
  index k_{n+1} = k_n + 1[tau_{n+1} in {added, replaced}], k_0 = 1[cls_0 != regular].
"""
import csv, sys
P='../../branch_docs/Mor/serene-meitner-ufbwlj/unified_units/06_records_full.csv'
R=list(csv.DictReader(open(P,encoding='utf-8-sig')))
N=int(sys.argv[1]) if len(sys.argv)>1 else 15
a=r_=0; cnt=[]                                   # Reading 1: hidden.py lines 4-6
for r in R:
    a+=r['cls']=='added'; r_+=r['cls']=='replaced'; cnt.append((a,r_))
k=[int(R[0]['cls']!='regular')]                  # Reading 2 (mine)
for n in range(len(R)-1):
    k.append(k[n]+int(R[n+1]['cls'] in ('added','replaced')))
print('n | id | date | weekday | cls (as in file) | Reading1 mu_n=(added_sofar,replaced_sofar) | Reading2 k_n (mine)')
for n in range(N):
    r=R[n]; print(n,'|',r['id'],'|',r['date'],'|',r['weekday'],'|',r['cls'],'|',cnt[n],'|',k[n])
