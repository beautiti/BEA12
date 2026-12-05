#!/usr/bin/env python3
"""Resolve every row of robot/registry.tsv to an actual git object and read it from the source.
No summary document is used: only the file content at the cited ref.
usage: resolve.py <titi3 worktree> <Mor clone> <Mor99 clone>"""
import csv, subprocess, sys, os, collections
W, MOR, MOR99 = sys.argv[1:4]
R = list(csv.DictReader(open(os.path.join(W, 'robot/registry.tsv'), encoding='utf-8'), delimiter='\t'))
repo = {'Mor': MOR, 'Mor99': MOR99}
def git(d, *a): return subprocess.run(['git', '-C', d, *a], capture_output=True, text=True)
def resolve(d, ref, path):
    for cand in (ref, 'origin/' + ref):
        if git(d, 'cat-file', '-e', f'{cand}:{path}').returncode == 0: return cand
    # branch name may differ between repos: search every ref for the path
    for r in git(d, 'for-each-ref', '--format=%(refname:short)').stdout.split():
        if ref.split('/')[-1] in r and git(d, 'cat-file', '-e', f'{r}:{path}').returncode == 0: return r
    return None
out = []
for r in R:
    d = repo[r['repo']]
    ref = resolve(d, r['ref'], r['path'])
    row = dict(r, resolved_ref=ref or '', exists='yes' if ref else 'no', actual_lines='', sha='')
    if ref:
        txt = git(d, 'show', f"{ref}:{r['path']}").stdout
        row['actual_lines'] = str(txt.count('\n') + (0 if txt.endswith('\n') or not txt else 1))
        row['sha'] = git(d, 'rev-parse', f"{ref}:{r['path']}").stdout.strip()[:12]
    out.append(row)
F = list(out[0].keys())
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'registry_resolved.tsv'), 'w', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=F, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(out)
print(collections.Counter((o['repo'], o['exists']) for o in out))
print('lines differ from registry:', [(o['path'], o['lines'], o['actual_lines']) for o in out if o['exists'] == 'yes' and o['lines'] != o['actual_lines']][:10])
print('not found:', [(o['repo'], o['ref'], o['path']) for o in out if o['exists'] == 'no'])
