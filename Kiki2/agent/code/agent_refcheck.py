"""Files named inside the agent-included scripts/outputs (AGENT_ADDS) that exist nowhere: not as a path in any
commit of either repo (rev-list --all --objects), not as a member of any archive (ag_archive_members.tsv).
Writes Kiki2/agent/out/ag_referenced_missing.tsv."""
import csv, re, subprocess, os, collections
csv.field_size_limit(10**9)
A = '/home/user/Mor/Kiki2/agent/out'; D = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
names = set()
for d in D.values():
    for l in subprocess.run(['git', '-c', 'core.quotePath=false', '-C', d, 'rev-list', '--all', '--objects'], capture_output=True, text=True).stdout.splitlines():
        if ' ' in l: names.add(l.split(' ', 1)[1].rsplit('/', 1)[-1].lower())
for r in csv.DictReader(open(f'{A}/ag_archive_members.tsv', encoding='utf-8'), delimiter='\t'):
    names.add(r['member'].rsplit('/', 1)[-1].rsplit('!/', 1)[-1].lower())
delta = [r for r in csv.DictReader(open(f'{A}/ag_delta.tsv', encoding='utf-8'), delimiter='\t') if r['kind'] == 'AGENT_ADDS']
rows = list(csv.DictReader(open(f'{A}/ag_classified.tsv', encoding='utf-8'), delimiter='\t'))
pick = {}
for r in rows:
    if r['decision'] == 'INCLUDE' and r['sha256'][:12] in {d['sha12'] for d in delta} and r['sha256'] not in pick: pick[r['sha256']] = r
FN = re.compile(r'([A-Za-z0-9_\-\.\(\)=+]+\.(?:py|out|txt|cnf|drat|gz|csv|tsv|json|log|sh|c))\b', re.I)
miss = collections.defaultdict(set)
for h, r in pick.items():
    if r['member']: continue   # archive members: reading them needs the archive; skipped, noted in exclusions
    data = subprocess.run(['git', '-C', D[r['repo']], 'cat-file', 'blob', r['blob']], capture_output=True).stdout.decode('utf-8', 'replace')
    for n in set(FN.findall(data)):
        b = n.rsplit('/', 1)[-1].lower()
        if '{' in b or b.startswith('.') or len(b) < 5: continue
        if b not in names: miss[b].add(f"{r['repo']}:{r['path']}")
with open(f'{A}/ag_referenced_missing.tsv', 'w') as f:
    f.write('missing_name\tmentioned_in\n')
    for b, w in sorted(miss.items()): f.write(f'{b}\t{" ; ".join(sorted(w))}\n')
print(len(pick), 'contents checked;', len(miss), 'names missing')
for b, w in sorted(miss.items()): print(b, '<-', '; '.join(sorted(w))[:200])
