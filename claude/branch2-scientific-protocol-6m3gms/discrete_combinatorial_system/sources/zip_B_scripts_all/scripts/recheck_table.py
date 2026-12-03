"""Independent re-check of every number in the D/G tables, from the raw CSV only (pure Python).
Does not read constraints.json. Prints each claimed value next to the recomputed value."""
import csv, sys, itertools, hashlib
P = sys.argv[1]
C = ['Q','W','E','R','T','Y']
R = [[int(r[c]) for c in C + ['ABC']] for r in csv.DictReader(open(P))]
n = len(R); A = [r[:6] for r in R]; c = [r[6] for r in R]
print('sha256 input', hashlib.sha256(open(P, 'rb').read()).hexdigest()); print('rows', n)
# the 342 subsets (row indices 0-based)
sizes = [33]*8 + [32]*2; blocks = []; s0 = 0
for z in sizes: blocks.append(set(range(s0, s0+z))); s0 += z
SUBS = [set(range(n)) - {i} for i in range(n)] + [set(range(n)) - b for b in blocks] + \
       [set(range(164)), set(range(164, n)), set(range(0, n, 2)), set(range(1, n, 2))]
res = []
def rep(code, claim, got):
    ok = claim == got; res.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {code:7s} claim={claim}  recomputed={got}")
def row_rule(code, holds, tight, claim):
    h = [i for i in range(n) if holds(i)]; t = [i for i in range(n) if tight(i)]
    surv = sum(all(holds(i) for i in S) for S in SUBS)
    tsurv = sum(any(i in S for i in t) for S in SUBS)
    got = (len(h), n - len(h), len(t), [i+1 for i in t[:6]], surv, tsurv)
    rep(code, claim, got)
pos = lambda i: 1 + sum(v < c[i] for v in A[i])
for k in range(6):
    lo, hi = k+1, 32+k
    row_rule(f'D1.{k+1}', lambda i, k=k, lo=lo, hi=hi: lo <= A[i][k] <= hi, lambda i, k=k, lo=lo, hi=hi: A[i][k] in (lo, hi),
             {0: (328,0,67,[4,7,10,16,17,20],342,342), 1: (328,0,10,[16,63,89,91,128,176],342,342), 2: (328,0,1,[291],342,338),
              3: (328,0,2,[127,151],342,340), 4: (328,0,5,[104,127,151,177,216],342,342), 5: (328,0,50,[1,7,11,32,33,34],342,342)}[k])
row_rule('D2', lambda i: (A[i][0]-1) + sum(A[i][k+1]-A[i][k] for k in range(5)) + (37-A[i][5]) == 36, lambda i: True, (328,0,328,[1,2,3,4,5,6],342,342))
D3 = {'QW':(53,[3,6,16,19,29,30],342),'QE':(7,[19,29,62,137,167,240],342),'QR':(1,[62],338),'QT':(0,[],0),'QY':(0,[],0),
      'WE':(44,[11,19,27,29,34,40],342),'WR':(4,[62,79,255,284],342),'WT':(1,[255],338),'WY':(0,[],0),'ER':(65,[2,3,15,18,35,52],342),
      'ET':(10,[61,66,136,142,237,255],342),'EY':(2,[66,290],341),'RT':(65,[9,10,12,20,28,29],342),'RY':(10,[31,66,82,118,127,134],342),'TY':(55,[2,3,13,17,21,26],342)}
for i_, j_ in itertools.combinations(range(6), 2):
    key = C[i_] + C[j_]; t, w, ts = D3[key]
    row_rule('D3.'+key, lambda i, a=i_, b=j_: A[i][b]-A[i][a] >= b-a, lambda i, a=i_, b=j_: A[i][b]-A[i][a] == b-a, (328,0,t,w,342,ts))
row_rule('D4', lambda i: len(set(A[i])) == 6, lambda i: True, (328,0,328,[1,2,3,4,5,6],342,342))
mn = min(A[i][5]-c[i] for i in range(n))
row_rule('D5', lambda i: c[i] <= A[i][5], lambda i: A[i][5]-c[i] == mn, (328,0,1,[72],342,338)); print('        D5 min(Y-ABC) =', mn)
row_rule('D6', lambda i: sum(v == c[i] for v in A[i]) <= 1, lambda i: sum(v == c[i] for v in A[i]) == 1, (328,0,57,[1,5,6,14,17,20],342,342))
row_rule('D7', lambda i: pos(i) <= c[i], lambda i: pos(i) == c[i], (328,0,53,[4,12,16,19,22,33],342,342))
row_rule('D8', lambda i: not (A[i][0] > 7) or c[i] < A[i][0], lambda i: A[i][0] > 7, (328,0,92,[2,9,11,26,28,29],342,342))
row_rule('D9', lambda i: min(A[i][0], c[i]) <= 7, lambda i: min(A[i][0], c[i]) == 7, (328,0,11,[38,75,78,137,157,191],342,342))
row_rule('D10', lambda i: len(set(A[i]) | {c[i]}) in (6, 7), lambda i: len(set(A[i]) | {c[i]}) == 6, (328,0,57,[1,5,6,14,17,20],342,342))
row_rule('D11', lambda i: 21 <= sum(A[i]) <= 207, lambda i: sum(A[i]) in (21, 207), (328,0,0,[],342,0))
print('        D11 observed row-sum range:', min(map(sum, A)), max(map(sum, A)))
# G rules
G1 = {0:(1,[1,2,3,4,5,6]),1:(1,[1]),2:(2,[2,328]),3:(1,[1,5,327,328]),4:(1,[324,325,326,327,328])}
G2 = {0:list(range(28,38)),1:[1,33,34,35,36,37],2:[1,2,35,36,37],3:[1,2,3,4,5,36,37],4:[1,2,3,4,5,6,37]}
G3 = {0:5.3232,1:5.7165,2:5.1159,3:5.2287,4:5.4604}
for k in range(5):
    s1 = sorted(a[k] for a in A); s2 = sorted(a[k+1] for a in A); d = [y-x for x, y in zip(s1, s2)]
    surv = sum(all(x < y for x, y in zip(sorted(A[i][k] for i in S), sorted(A[i][k+1] for i in S))) for S in SUBS)
    rep(f'G1.{k+1}', (328,)+G1[k][:1]+(G1[k][1],342), (sum(x>=1 for x in d), min(d), [r+1 for r,x in enumerate(d) if x==min(d)][:6], surv))
    diff = [sum(a[k]<=t for a in A)-sum(a[k+1]<=t for a in A) for t in range(1,38)]
    surv = sum(all(sum(A[i][k]<=t for i in S) >= sum(A[i][k+1]<=t for i in S) for t in range(1,38)) for S in SUBS)
    rep(f'G2.{k+1}', (37,0,G2[k],342), (sum(x>=0 for x in diff), min(diff), [t+1 for t,x in enumerate(diff) if x==0], surv))
    zero_ok = all((sum(a[k]<=t+1 for a in A), sum(a[k+1]<=t+1 for a in A)) in ((0,0),(n,n)) for t,x in enumerate(diff) if x==0)
    print(f'        G2.{k+1} every zero-gap t has both counts 0 or both 328: {zero_ok}')
    md = round(sum(a[k+1]-a[k] for a in A)/n, 4)
    surv = sum(sum(A[i][k+1]-A[i][k] for i in S)/len(S) >= 1 for S in SUBS)
    rep(f'G3.{k+1}', (G3[k],342), (md, surv))
print(f'TOTAL {sum(res)} PASS / {len(res)}')
