"""Coverage comparison of the two trees at file level (sha256) and against the 186 listed contents."""
import json, re, subprocess, hashlib, urllib.parse, collections
K = '/home/user/Mor/Kiki2/'; REP = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
def blob(repo, c, p): return subprocess.run(['git', '-C', REP[repo], 'cat-file', 'blob', f'{c}:{p}'], capture_output=True).stdout
def files_from_md(path):
    out = {}
    for repo, c, p in set(re.findall(r'https://github.com/beautiti/(Mor(?:99)?)/blob/([0-9a-f]{40})/([^)#\s]+)', open(path).read())):
        p = urllib.parse.unquote(p); b = blob(repo, c, p)
        if b: out[hashlib.sha256(b).hexdigest()] = f'{repo}:{p}'
    return out
mine = {}
IDXd = {x['sha12']: x for x in json.load(open(K + 'tree/out/included_index.json'))}
for node in json.load(open(K + 'tree/out/tree.json')):
    for e in node['evidence']:
        r = e['ref']
        if isinstance(r, str): mine[r + '?' * 52] = IDXd[r]['locs'][0][0] + ':' + IDXd[r]['locs'][0][1]
        else:
            repo, path = r
            for c in subprocess.run(['git', '-C', REP[repo], 'log', '--all', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
                b = blob(repo, c, path)
                if b: mine[hashlib.sha256(b).hexdigest()] = f'{repo}:{path}'; break
# key by 12-char prefix for comparison
mine = {k[:12]: v for k, v in mine.items()}
# my tree also names files only by sha12 in the generator (all rendered as links), and regenerated/restored dirs: links above cover them
agent = {}
for n in json.load(open(K + 'agent/tree/out/tree_nodes.json')).values():
    if n.get('sha'): agent[n['sha']] = f"{n['repo']}:{n['path']}"
agent_md = files_from_md(K + 'agent/tree/TREE.md')
for s, v in agent_md.items(): agent.setdefault(s, v)
agent = {k[:12]: v for k, v in agent.items()}
IDX = json.load(open(K + 'tree/out/included_index.json'))
lst = {x['sha12'] for x in IDX}
def cov(S): return len({s[:12] for s in S} & lst)
both = set(mine) & set(agent); only_m = set(mine) - set(agent); only_a = set(agent) - set(mine)
print(f'files (distinct sha256): mine {len(mine)}, agent {len(agent)}, both {len(both)}, only mine {len(only_m)}, only agent {len(only_a)}')
print(f'listed contents (186): mine {cov(mine)}, agent {cov(agent)}, both {cov(both)}, union {cov(set(mine)|set(agent))}')
print(f'files outside both lists: mine {len([s for s in mine if s[:12] not in lst])}, agent {len([s for s in agent if s[:12] not in lst])}')
with open(K + 'tree_compare/out_files.tsv', 'w') as f:
    f.write('side\tsha12\tin_lists\tfile\n')
    for tag, S, D in (('both', both, mine), ('only_mine', only_m, mine), ('only_agent', only_a, agent)):
        for s in sorted(S, key=lambda s: D[s]): f.write(f'{tag}\t{s[:12]}\t{"yes" if s[:12] in lst else "no"}\t{D[s]}\n')
# ---- level: file identity by normalised name (same file even if one side cites the .gz and the other its member, or another version)
import os
def norm(v):
    p = v.split(':', 1)[1].split('!')[-1]; b = os.path.basename(p)
    b = re.sub(r'^[0-9a-f]{12}_', '', b); b = re.sub(r'\.gz$', '', b); return b
Nm = collections.defaultdict(set); Na = collections.defaultdict(set)
for k, v in mine.items(): Nm[norm(v)].add(k)
for k, v in agent.items(): Na[norm(v)].add(k)
bm, ba = set(Nm), set(Na)
print(f'files by name: mine {len(bm)}, agent {len(ba)}, both {len(bm & ba)}, only mine {len(bm - ba)}, only agent {len(ba - bm)}')
same_name_diff_version = sorted(n for n in bm & ba if not (Nm[n] & Na[n]) and not n.endswith(('.cnf', '.drat')))
print('same name, no shared version:', same_name_diff_version)
with open(K + 'tree_compare/out_names.tsv', 'w') as f:
    f.write('side\tname\n')
    for n in sorted(bm & ba): f.write(f'both\t{n}\n')
    for n in sorted(bm - ba): f.write(f'only_mine\t{n}\n')
    for n in sorted(ba - bm): f.write(f'only_agent\t{n}\n')
# ---- level: the 186 listed contents, by name (any version of the same file counts)
LN = collections.defaultdict(set)
for x in IDX:
    LN[re.sub(r'\.gz$', '', re.sub(r'^[0-9a-f]{12}_', '', os.path.basename(x['locs'][0][1].split('!')[-1])))].add(x['sha12'])
print(f'listed names: {len(LN)}; covered by mine {len(set(LN) & bm)}, agent {len(set(LN) & ba)}, both {len(set(LN) & bm & ba)}')
print('listed names in neither tree:', sorted(set(LN) - bm - ba))
