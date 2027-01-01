"""Verify every GitHub blob link in the agent documents: (1) locally, git rev-parse <commit>:<path> resolves;
(2) on the server, gh api repos/beautiti/<repo>/commits/<commit> answers. Writes out/ag_linkcheck.tsv."""
import re, subprocess, urllib.parse, sys
D = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
links = set()
for f in ('AGENT_COMPLEMENT_LIST.md', 'AGENT_EXCLUSIONS.md'):
    links |= set(re.findall(r'https://github\.com/beautiti/(Mor99|Mor)/blob/([0-9a-f]{40})/([^)\s]+)', open(f'/home/user/Mor/Kiki2/agent/{f}', encoding='utf-8').read()))
bad, commits = [], set()
for repo, c, p in sorted(links):
    path = urllib.parse.unquote(p)
    r = subprocess.run(['git', '-C', D[repo], 'rev-parse', '--verify', '-q', f'{c}:{path}'], capture_output=True)
    if r.returncode: bad.append((repo, c, path, 'local'))
    commits.add((repo, c))
for repo, c in sorted(commits):
    r = subprocess.run(['gh', 'api', f'repos/beautiti/{repo}/commits/{c}', '--jq', '.sha'], capture_output=True, text=True)
    if r.stdout.strip() != c: bad.append((repo, c, '', 'server'))
with open('/home/user/Mor/Kiki2/agent/out/ag_linkcheck.tsv', 'w') as f:
    f.write(f'links\t{len(links)}\ncommits\t{len(commits)}\nbad\t{len(bad)}\n')
    for b in bad: f.write('\t'.join(b) + '\n')
print(len(links), 'links,', len(commits), 'commits,', len(bad), 'bad'); [print(b) for b in bad]
