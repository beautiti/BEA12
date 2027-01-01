import csv, collections, re
R = list(csv.DictReader(open('/home/user/Mor/Kiki2/laws_coverage/inventory.tsv'), delimiter='\t'))
def prov(r):
    p, s = r['path'], r['sources']
    if 'investigation7/outputs' in p: return '0 inv7 automata outputs (not law documents)'
    if p.startswith('archive/unmerged_commits'): return '5 archive: unmerged commits (Kim3)'
    if p.startswith('archive/'): return '4 archive: deleted files (Kim3)'
    if p.startswith('corpus/recovered') or p.startswith('Kiki2/restore'): return '3 recovered from deleted branches/commits'
    if 'live_tip' not in s: return '2 history only (deleted, not at any tip)'
    return '1 live branch tip'
G = collections.defaultdict(list)
for r in R: G[prov(r)].append(r)
print('category | contents | mine sha | agent sha | mine name | agent name')
for k in sorted(G):
    S = G[k]; f = lambda c: sum(r[c] == '1' for r in S)
    print(f"{k} | {len(S)} | {f('mine_sha')} | {f('agent_sha')} | {f('mine_name')} | {f('agent_name')}")
L = [r for r in R if not prov(r).startswith('0')]
f = lambda c: sum(r[c] == '1' for r in L)
print(f"TOTAL law docs | {len(L)} | {f('mine_sha')} | {f('agent_sha')} | {f('mine_name')} | {f('agent_name')}")
print('covered:', [(r['path'], r['mine_sha'], r['agent_sha'], r['mine_name'], r['agent_name']) for r in L if '1' in (r['mine_sha'], r['agent_sha'], r['mine_name'], r['agent_name'])])
