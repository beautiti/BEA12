#!/usr/bin/env python3
"""show.py STRING [N] : distinct strong glosses of STRING (curation helper, auditor)"""
import sys, csv, re, collections
csv.field_size_limit(10**9)
S = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
D = '/tmp/claude-0/s/773924516103/scratchpad/dup/raw/strong_defs.tsv'
g = collections.defaultdict(list)
for row in csv.DictReader(open(D), delimiter='\t', quoting=csv.QUOTE_NONE):
    if row['string'] == S:
        k = re.sub(r'\d+', '#', row['gloss'].lower())[:90]
        g[k].append(row)
print(S, 'distinct', len(g), 'rows', sum(map(len, g.values())))
for k in sorted(g, key=lambda k: -len(set(r['corpus_id'] for r in g[k])))[:N]:
    r = g[k][0]
    print(f"{len(set(x['corpus_id'] for x in g[k])):3d} {r['dates'][:10]} {r['voice'][:5]} {r['pattern'][:9]:9s} {r['gloss'][:130]}")
