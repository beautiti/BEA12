#!/usr/bin/env python3
"""Recall of the deterministic census (out/*_hitcounts.tsv) on the checks the blind agent
verified by reading (blind_agent/hits.tsv.gz, kind=check). usage: python3 -I compare_with_agent.py"""
import csv, gzip, collections, os
D = os.path.dirname(os.path.abspath(__file__))
km = {'P1':'P1_welldef_totality','P2':'P2_sat_refutation','P3':'P3_reparam_invariance','I1':'I1_zero_residual',
      'I2':'I2_forall_vs_counterexample','I3':'I3_scope_omega_vs_O','S1':'S1_trivial_vs_free_extremes',
      'S2':'S2_minimality_irreducibility','S3':'S3_block_regime_boundaries','D1':'D1_inclusion_coverage',
      'D2':'D2_exact_counts','D3':'D3_observed_vs_axiomatic_bounds','D4':'D4_lossless_roundtrip'}
mine = collections.defaultdict(set)
for n in ('Mor', 'mor99'):
    for r in csv.DictReader(open(f'{D}/out/{n}_hitcounts.tsv'), delimiter='\t'):
        mine[(n.lower(), r['key'])].add(r['blob'])
rows = [r for r in csv.DictReader(gzip.open(f'{D}/blind_agent/hits.tsv.gz', 'rt'), delimiter='\t') if r['kind'] == 'check']
pairs = {}
for r in rows:
    pairs.setdefault((r['repo'].lower(), km[r['ref_point_key']], r['blob_sha']), r)
same = [p for p in pairs if p[2] in mine[(p[0], p[1])]]
anyk = [p for p in pairs if any(p[2] in mine[(p[0], k)] for k in km.values())]
print('agent-verified (repo,key,blob) pairs:', len(pairs))
print('census hit, same key :', len(same), '= %.1f%%' % (100 * len(same) / len(pairs)))
print('census hit, any key  :', len(anyk), '= %.1f%%' % (100 * len(anyk) / len(pairs)))
per = collections.Counter(p[1] for p in pairs); ph = collections.Counter(p[1] for p in same)
for k in km.values():
    print(f'  {k:34s} {ph[k]}/{per[k]}')
print('missed under same key (repo | key | path | line | evidence):')
for p in sorted(set(pairs) - set(same)):
    r = pairs[p]
    print(' ', p[0], '|', p[1], '|', r['path'], '| L' + r['line_no'], '|', r['evidence'][:140])
