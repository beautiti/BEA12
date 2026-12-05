#!/usr/bin/env python3
"""Formal Concept Analysis of robot/audit77/audit_matrix.tsv (+ catalog coding coverage).

Definitions follow Ignatov, arXiv 1703.02819 (Defs 7-11, 17, 20):
  context K=(G,M,I); A' / B' derivation; concept (A,B) with A'=B, B'=A;
  implication A->B holds iff A' ⊆ B'; Duquenne-Guigues base = {P -> P''\\P : P pseudo-intent}.
Scaling: nominal (each check value is its own binary attribute, '—' = not applicable kept as a value).
Two independent enumerations of the intents (closure of object-intent intersections, and NextClosure)
must agree; otherwise the script stops.

usage: fca.py <repo_root_with_robot/_and_computations_catalog/>
"""
import csv, os, re, sys, subprocess
from collections import Counter

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.reader(open(os.path.join(ROOT, 'robot/audit77/audit_matrix.tsv'), encoding='utf-8'), delimiter='\t'))
head, R = rows[0], rows[1:]
G = [r[1] for r in R]
objs = [frozenset(f'{head[c]}={r[c]}' for c in range(2, len(head))) for r in R]
M = sorted(frozenset().union(*objs))
idx = {m: i for i, m in enumerate(M)}

def ext(B): return [g for g, o in enumerate(objs) if B <= o]
def intent_of(A): return frozenset(M) if not A else frozenset.intersection(*(objs[g] for g in A))
def cl(B): return intent_of(ext(B))                      # B''

# ---- enumeration 1: intents = closure of all intersections of object intents
I1 = {frozenset(M)}
for o in objs: I1 |= {o & i for i in I1}

# ---- enumeration 2 + Duquenne-Guigues base: Ganter's NextClosure with L-closure
L = []
def lclose(X):
    X = set(X)
    while True:
        add = set()
        for P, Q in L:
            if P < X and not Q <= X: add |= Q        # premise strictly inside X
        if not add: return frozenset(X)
        X |= add
def nxt(A):
    for i in range(len(M) - 1, -1, -1):
        m = M[i]
        if m in A: continue
        B = lclose({a for a in A if idx[a] < i} | {m})
        if all(idx[b] >= i or b in A for b in B): return B
    return None
I2, A = set(), lclose(set())
while A is not None:
    C = cl(A)
    if C == A: I2.add(A)
    else: L.append((A, C - A))
    if A == frozenset(M): break
    A = nxt(A)
assert I1 == I2, f'enumerations disagree: {len(I1)} vs {len(I2)}'

# ---- Hasse diagram (reduced labelling: attribute at its attribute concept, object count)
I = sorted(I1, key=lambda i: (len(i), sorted(i)))   # deterministic order (string hashing is randomised)
cov = [(a, b) for a in I for b in I if a < b and not any(a < c < b for c in I)]
attr_at = {i: [m for m in M if cl(frozenset([m])) == i] for i in I}
dot = ['digraph L { rankdir=BT; node [shape=box, fontname="DejaVu Sans", fontsize=9];']
for k, i in enumerate(I):
    n = len(ext(i)); labs = '\\n'.join(attr_at[i])
    own = sum(1 for o in objs if o == i)
    dot.append(f'c{k} [label="#{k} |ext|={n}' + (f' (own {own})' if own else '') + (f'\\n{labs}' if labs else '') + '"];')
pos = {i: k for k, i in enumerate(I)}
for a, b in cov: dot.append(f'c{pos[b]} -> c{pos[a]};')           # smaller intent = larger extent = higher
dot.append('}')
open(os.path.join(HERE, 'lattice.dot'), 'w', encoding='utf-8').write('\n'.join(dot))
subprocess.run(['dot', '-Tsvg', 'lattice.dot', '-o', 'lattice.svg'], cwd=HERE, check=True)

with open(os.path.join(HERE, 'concepts.tsv'), 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['concept', 'extent_size', 'intent', 'extent_files'])
    for k, i in enumerate(I):
        w.writerow([k, len(ext(i)), ' ; '.join(sorted(i)), ' ; '.join(G[g] for g in ext(i))])
with open(os.path.join(HERE, 'dg_base.tsv'), 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['premise', 'conclusion', 'support'])
    for P, Q in sorted(L, key=lambda pq: (-len(ext(pq[0])), sorted(pq[0]))):
        w.writerow([' ; '.join(sorted(P)), ' ; '.join(sorted(Q)), len(ext(P))])

print(f'objects {len(G)}  attributes {len(M)}  concepts {len(I)} (two enumerations agree)  '
      f'covering edges {len(cov)}  DG-base size {len(L)}')
print('DG implications with support >= 5:')
for P, Q in sorted(L, key=lambda pq: (-len(ext(pq[0])), sorted(pq[0]))):
    if len(ext(P)) >= 5: print(f'  [{len(ext(P)):2}] {sorted(P)} -> {sorted(Q)}')

# ---- catalog: which attributes can be coded automatically?
cat = open(os.path.join(ROOT, 'computations_catalog/COMPUTATIONS_FULL_CATALOG.md'), encoding='utf-8').read().split('\n')
sec, crow = None, []
for line in cat:
    m = re.match(r'^## (\d+)\. (.*)', line)
    if m: sec = int(m.group(1)); continue
    if sec and line.startswith('| ') and '](https://' in line:
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 5: crow.append((sec, cells))
REG = re.compile(r'\bS(?:1[01]|[1-9])\b')
LAW = re.compile(r'(?<![A-Za-z0-9])(Z[1-4]|M[1-4]|A1[ab]?|AP1|D1|Y[12]|L[1-4]|Γ|Θ)(?![A-Za-z0-9])')
n = len(crow)
has_out = sum(1 for s, c in crow if c[3] not in ('—', ''))
has_reg = sum(1 for s, c in crow if REG.search(c[0]))
has_law = sum(1 for s, c in crow if LAW.search(c[0]))
paths = {re.sub(r'\.py$|_out\.txt$|\.txt$', '', os.path.basename(p)) for p in G}
in_audit = sum(1 for s, c in crow if any(re.search(r'/' + re.escape(b) + r'\.(py|sh)\]', c[2]) for b in paths))
print(f'\ncatalog rows {n} in {len(set(s for s, _ in crow))} domains')
print(f'  automatic (structural): domain {n}/{n}, repo/branch {n}/{n}, output-found {has_out}/{n}')
print(f'  from description text: regime token {has_reg}/{n} ({has_reg/n:.0%}), law token {has_law}/{n} ({has_law/n:.0%})')
print(f'  rows whose code file is one of the 77 audited files: {in_audit}/{n}')
print('  rows per domain:', dict(sorted(Counter(s for s, _ in crow).items())))
