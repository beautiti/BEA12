#!/usr/bin/env python3
"""Independent check (does not import build.py): every law of 06 §0 is a node, its anchor line is the law
itself (not a regime row), it is drawn in graph.dot inside its family cluster and appears in graph.svg;
plus every other law-worded item of 06 (**חוק:**, L1–L4 of §10.3).
usage: run from mapping/depgraph: check_laws.py <titi3 worktree>     exit 1 on any failure."""
import re, csv, sys
L = open(sys.argv[1] + '/robot/06_LAWS_DEFINITIONS_S.md', encoding='utf-8').read().split('\n')
N = {r['id']: r for r in csv.DictReader(open('nodes.tsv', encoding='utf-8'), delimiter='\t')}
dot = open('graph.dot', encoding='utf-8').read(); svg = open('graph.svg', encoding='utf-8').read()
h = next(k for k, l in enumerate(L) if '17 החוקים' in l)
fam = []
for l in L[h + 1:]:
    if fam and not l.startswith('|'): break
    c = [x.strip() for x in l.strip('|').split('|')]
    if len(c) == 3 and c[2].isdigit(): fam.append(c)
def exp(s):
    m = re.fullmatch(r'([A-Z])(\d+)[–-]\1?(\d+)', s)
    return [m[1] + str(k) for k in range(int(m[2]), int(m[3]) + 1)] if m else [s]
bad = 0
print(f'families in 06 §0: {len(fam)}, laws: {sum(int(f[2]) for f in fam)}')
for f in fam:
    cl = re.search(r'subgraph "cluster_family_\d+" \{ label="משפחה: ' + re.escape(f[0]) + r' \([^"]*\)";[^}]*\}', dot)
    ok = bool(cl) and ('משפחה: ' + f[0]) in svg; bad += not ok
    print(f'family {f[0]} ({f[1]}): cluster={ok}')
    for m in exp(f[1]):
        n = N.get(m)
        if not n: print('  MISSING', m); bad += 1; continue
        t = L[int(n['line']) - 1]
        chain, lvl = [], 9                                                  # headings the line sits under
        for l in reversed(L[:int(n['line'])]):
            hm = re.match(r'^(#+) ', l)
            if hm and len(hm.group(1)) < lvl: chain.append(l); lvl = len(hm.group(1))
        law_line = (re.search(rf'(?<![\w]){m}(?!\d)', t) or any(re.search(rf'(?<![\w]){m}(?!\d)', c) for c in chain[:-1])) \
                   and not re.match(r'^\| S\d+ \| \d{4}-', t)                  # not a regime-table row
        where = 'line' if re.search(rf'(?<![\w]){m}(?!\d)', t) else 'heading: ' + next(c for c in chain if re.search(rf'(?<![\w]){m}(?!\d)', c)).strip()[:40] if law_line else '-'
        ok = law_line and f'"{m}" [label=' in dot and f'"{m}";' in cl.group(0) and f'<title>{m}</title>' in svg
        bad += not ok
        print(f'  {m:3} {n["type"]:9} 06:{n["line"]:>4} ok={ok}  id found in: {where}')
others = [(k + 1, 'OMEGARULE') for k, l in enumerate(L) if '**חוק:**' in l]
others += [(k + 1, m.group(1)) for k, l in enumerate(L) for m in [re.match(r'^\| (?:\*\*)?(L\d):', l)] if m]
print('other law-worded items:')
for ln, i in others:
    hit = i in N and int(N[i]['line']) == ln
    print(f'  06:{ln} {i:9} node={hit}' + ('' if hit else '  (not in graph)'))
print('FAILURES (17 laws / families):', bad)
sys.exit(1 if bad else 0)
