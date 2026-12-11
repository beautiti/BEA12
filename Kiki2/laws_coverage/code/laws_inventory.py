"""Inventory of law / rule / automata / definition documents in Mor and Mor99 (all refs, all history,
Kim3 archive paths, zip members at tips), and their coverage by the two trees (sha256 and basename)."""
import subprocess, re, hashlib, collections, io, zipfile, os, csv
REP = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
K = '/home/user/Mor/Kiki2/'
PAT = re.compile(r'(?i)(law|חוק|rule|automat|definition|system_map|tokens|locked_rule)')
def g(repo, *a, text=True): return subprocess.run(['git', '-C', REP[repo], *a], capture_output=True, text=text).stdout
rows = {}   # sha256 -> dict
for repo in REP:
    tips = [l.split() for l in g(repo, 'for-each-ref', '--format=%(objectname) %(refname:short)', 'refs/remotes').splitlines()]
    at_tip = collections.defaultdict(set)
    for c, ref in tips:
        if ref.endswith('/HEAD'): continue
        for l in g(repo, 'ls-tree', '-r', c).splitlines():
            meta, p = l.split('\t', 1); s = meta.split()[2]
            at_tip[s].add(ref)
            if p.endswith('.zip') and re.search(r'(?i)archive|deleted|unmerged', p) is None: pass
    # every blob ever, with one path
    for l in g(repo, 'rev-list', '--all', '--objects').splitlines():
        parts = l.split(' ', 1)
        if len(parts) < 2 or not PAT.search(os.path.basename(parts[1])): continue
        s, p = parts
        if g(repo, 'cat-file', '-t', s).strip() != 'blob': continue
        b = subprocess.run(['git', '-C', REP[repo], 'cat-file', 'blob', s], capture_output=True).stdout
        h = hashlib.sha256(b).hexdigest()
        if p.startswith('archive/unmerged_commits'): src = 'archive_unmerged'
        elif p.startswith('archive/'): src = 'archive_deleted'
        elif at_tip.get(s): src = 'live_tip'
        else: src = 'history_only'
        r = rows.setdefault(h, {'sha12': h[:12], 'repo': repo, 'path': p, 'size': len(b), 'src': set(), 'tips': set()})
        r['src'].add(src); r['tips'] |= {t.replace('origin/', '') for t in at_tip.get(s, ())}
    # zip members at tips
    for c, ref in tips:
        if ref.endswith('/HEAD'): continue
        for l in g(repo, 'ls-tree', '-r', c).splitlines():
            meta, p = l.split('\t', 1)
            if not p.endswith('.zip'): continue
            b = subprocess.run(['git', '-C', REP[repo], 'cat-file', 'blob', meta.split()[2]], capture_output=True).stdout
            try: z = zipfile.ZipFile(io.BytesIO(b))
            except Exception: continue
            for m in z.namelist():
                if m.endswith('/') or not PAT.search(os.path.basename(m)): continue
                d = z.read(m); h = hashlib.sha256(d).hexdigest()
                r = rows.setdefault(h, {'sha12': h[:12], 'repo': repo, 'path': f'{p}!{m}', 'size': len(d), 'src': set(), 'tips': set()})
                r['src'].add('zip_member')
# coverage by trees (sha256 prefixes from tree_compare/out_files.tsv)
cov = collections.defaultdict(set)
names = collections.defaultdict(set)
for x in csv.DictReader(open(K + 'tree_compare/out_files.tsv'), delimiter='\t'):
    sides = {'both': ('mine', 'agent'), 'only_mine': ('mine',), 'only_agent': ('agent',)}[x['side']]
    for s in sides:
        cov[s].add(x['sha12']); names[s].add(os.path.basename(x['file'].split('!')[-1]).removesuffix('.gz'))
def bn(p): return os.path.basename(p.split('!')[-1]).removesuffix('.gz')
with open(K + 'laws_coverage/inventory.tsv', 'w') as f:
    f.write('sha12\trepo\tpath\tsize\tsources\tlive_tips\tmine_sha\tagent_sha\tmine_name\tagent_name\n')
    for r in sorted(rows.values(), key=lambda r: (r['repo'], r['path'])):
        f.write('\t'.join([r['sha12'], r['repo'], r['path'], str(r['size']), ','.join(sorted(r['src'])), ','.join(sorted(r['tips']))[:200],
                           *['1' if r['sha12'] in cov[s] else '0' for s in ('mine', 'agent')],
                           *['1' if bn(r['path']) in names[s] else '0' for s in ('mine', 'agent')]]) + '\n')
# summary
print('distinct contents (sha256):', len(rows), '| distinct basenames:', len({bn(r['path']) for r in rows.values()}))
cat = lambda r: 'live_tip' if 'live_tip' in r['src'] else ('archive_unmerged' if 'archive_unmerged' in r['src'] else ('archive_deleted' if 'archive_deleted' in r['src'] else ('zip_member' if 'zip_member' in r['src'] else 'history_only')))
C = collections.Counter(cat(r) for r in rows.values())
for k in ('live_tip', 'history_only', 'archive_deleted', 'archive_unmerged', 'zip_member'):
    S = [r for r in rows.values() if cat(r) == k]
    print(f"{k:17s} n={len(S):5d}  mine_sha={sum(r['sha12'] in cov['mine'] for r in S):3d}  agent_sha={sum(r['sha12'] in cov['agent'] for r in S):3d}"
          f"  mine_name={sum(bn(r['path']) in names['mine'] for r in S):3d}  agent_name={sum(bn(r['path']) in names['agent'] for r in S):3d}")
