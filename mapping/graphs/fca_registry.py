#!/usr/bin/env python3
"""Method 2 (FCA) over the existing table robot/registry.tsv, grouped by topic.
Objects = registry topics (section+topic). Attributes come only from the git check of the files (registry_resolved.tsv),
never from the registry's descriptive text:
  code=yes/no, output(non-md)=yes/no, md-only, linked (the code names its output or shares its stem), moved-to-copies (a file was
  deleted from its cited ref and found bit-identical on 'copies').
Same algorithm as ../fca/fca.py: two independent intent enumerations must agree; Duquenne–Guigues base via NextClosure."""
import csv
T=list(csv.DictReader(open('topics_status.tsv'),delimiter='\t'))
R=list(csv.DictReader(open('registry_resolved.tsv'),delimiter='\t'))
G,objs=[],[]
for t in T:
    rs=[r for r in R if r['section']==t['section'] and r['topic']==t['topic']]
    a={'code' if int(t['n_code']) else 'no-code',
       'output' if int(t['n_out'])-int(t['n_out_md'])>0 else 'no-output',
       'linked' if int(t['n_links']) else 'not-linked'}
    if int(t['n_out'])>0 and int(t['n_out'])==int(t['n_out_md']): a.add('md-only')
    if any(r['status'].startswith('deleted') for r in rs): a.add('moved-to-copies')
    G.append(t['section']+' | '+t['topic']); objs.append(frozenset(a))
M=sorted(frozenset().union(*objs)); idx={m:i for i,m in enumerate(M)}
ext=lambda B:[g for g,o in enumerate(objs) if B<=o]
intent=lambda A: frozenset(M) if not A else frozenset.intersection(*(objs[g] for g in A))
cl=lambda B: intent(ext(B))
I1={frozenset(M)}
for o in objs: I1|={o&i for i in I1}
L=[]
def lclose(X):
    X=set(X)
    while True:
        add=set()
        for P,Q in L:
            if P<X and not Q<=X: add|=Q
        if not add: return frozenset(X)
        X|=add
def nxt(A):
    for i in range(len(M)-1,-1,-1):
        m=M[i]
        if m in A: continue
        B=lclose({a for a in A if idx[a]<i}|{m})
        if all(idx[b]>=i or b in A for b in B): return B
I2,A=set(),lclose(set())
while A is not None:
    C=cl(A)
    if C==A: I2.add(A)
    else: L.append((A,C-A))
    if A==frozenset(M): break
    A=nxt(A)
assert I1==I2
with open('fca_registry_concepts.tsv','w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['extent_size','intent','topics'])
    for i in sorted(I1,key=lambda i:(-len(ext(i)),sorted(i))): w.writerow([len(ext(i)),' ; '.join(sorted(i)),' || '.join(G[g] for g in ext(i))])
print(f'objects {len(G)} attributes {M} concepts {len(I1)} (two enumerations agree) DG-base {len(L)}')
for P,Q in sorted(L,key=lambda pq:-len(ext(pq[0]))): print(f'  [{len(ext(P)):2}] {sorted(P)} -> {sorted(Q)}')
from collections import Counter
print('object intents:'); [print(f'  {n:2} × {sorted(k)}') for k,n in Counter(objs).most_common()]
