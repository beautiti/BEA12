#!/usr/bin/env python3
"""Dependency graph with computed status for the Γ chapter of 06.

The status rule is borrowed from leanblueprint's blueprint.py (can_state /
fully_proved): a node's status is COMPUTED from its ancestors, not typed by hand.
Two extensions for this repo:
  1. OPEN decisions (P#) whose effect is 'semantic' propagate a CONDITIONAL mark to every descendant,
  2. but only when the decision's population scope intersects the node's
     population (e.g. P1 concerns S1-S7, so S11-only nodes are not conditional).
Mechanical evidence: a node's checks are verify.py V-ids; they are re-run here.

usage: build.py <repo_root_with_robot/>   (e.g. a titi3 worktree)
"""
import csv, re, subprocess, sys, os
from collections import defaultdict

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {'06': 'robot/06_LAWS_DEFINITIONS_S.md', '04': 'robot/04_DECISIONS.md'}

nodes = list(csv.DictReader(open(os.path.join(HERE, 'nodes.tsv'), encoding='utf-8'), delimiter='\t'))
N = {n['id']: n for n in nodes}
assert len(N) == len(nodes), 'duplicate ids'
for n in nodes:
    n['uses'] = [u for u in n['uses'].split(',') if u]
    n['checks'] = [c for c in n['checks'].split(',') if c]
    for u in n['uses']:
        assert u in N, f'{n["id"]}: unknown dependency {u}'

# ---- 1. anchors: the cited line must contain the anchor text -------------
src = {k: open(os.path.join(ROOT, v), encoding='utf-8').read().split('\n') for k, v in FILES.items()}
bad = [n['id'] for n in nodes if n['anchor'] not in src[n['file']][int(n['line']) - 1]]
assert not bad, f'anchor not found on cited line: {bad}'

# ---- 2. acyclicity + topological order ------------------------------------
order, state = [], {}
def visit(i, stack=()):
    if state.get(i) == 2: return
    assert state.get(i) != 1, 'cycle: ' + ' -> '.join(stack + (i,))
    state[i] = 1
    for u in N[i]['uses']: visit(u, stack + (i,))
    state[i] = 2; order.append(i)
for i in N: visit(i)

# ---- 3. re-run verify.py and read PASS/FAIL per V-id ----------------------
out = subprocess.run([sys.executable, 'verify.py'], cwd=os.path.join(ROOT, 'robot'),
                     capture_output=True, text=True, timeout=900).stdout
V = {}
for line in out.splitlines():
    m = re.match(r'^(V\d+[a-z]?) \|.*\| (PASS|FAIL)\s*$', line)
    if m: V[m.group(1)] = m.group(2)
missing = sorted({c for n in nodes for c in n['checks'] if c not in V})
assert not missing, f'V-ids not produced by verify.py: {missing}'

# ---- 4. own evidence -------------------------------------------------------
for n in nodes:
    if n['kind'] == 'open':
        n['ev'] = 'OPEN'
    elif n['checks']:
        n['ev'] = 'VERIFIED' if all(V[c] == 'PASS' for c in n['checks']) else 'FAILED'
    else:
        n['ev'] = n['own']            # SET / CLAIMED / CANDIDATE / TARGET

# ---- 5. populations and conditional propagation ---------------------------
def pop(s):
    if s == 'ALL': return set(range(1, 12))
    a, _, b = s.partition('-')
    a = int(a[1:]); b = int(b[1:]) if b else a
    return set(range(a, b + 1))
for n in nodes: n['P'] = pop(n['pop'])

anc = {}
for i in order:                       # parents before children
    s = set()
    for u in N[i]['uses']: s |= {u} | anc[u]
    anc[i] = s
for n in nodes:
    i = n['id']
    sem = lambda a: N[a]['kind'] == 'open' and N[a]['effect'] == 'semantic'
    n['cond'] = sorted(a for a in anc[i] if sem(a) and N[a]['P'] & n['P'])
    n['editorial'] = sorted(a for a in anc[i] if N[a]['kind'] == 'open' and N[a]['effect'] == 'editorial')
    n['cond_out'] = sorted(a for a in anc[i] if sem(a) and not (N[a]['P'] & n['P']))
    weak = [a for a in anc[i] if N[a]['ev'] not in ('VERIFIED', 'SET')]
    n['fully'] = n['ev'] in ('VERIFIED', 'SET') and not n['cond'] and not weak
    n['weak'] = sorted(a for a in weak if N[a]['kind'] != 'open')

def path(i, target):                  # one dependency path i -> ... -> target
    if i == target: return [i]
    for u in N[i]['uses']:
        if u == target or target in anc[u]:
            return [i] + path(u, target)

# ---- 6. outputs -------------------------------------------------------------
with open(os.path.join(HERE, 'status.tsv'), 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'kind', 'pop', 'evidence', 'conditional_on', 'open_ancestors_outside_population',
                'editorial_open_ancestors', 'unverified_ancestors', 'fully_verified', 'source', 'title'])
    for i in order:
        n = N[i]
        w.writerow([i, n['kind'], n['pop'], n['ev'], ','.join(n['cond']), ','.join(n['cond_out']),
                    ','.join(n['editorial']), ','.join(n['weak']), 'yes' if n['fully'] else 'no', f"{FILES[n['file']]}:{n['line']}", n['title']])

FILL = {'VERIFIED': '#1CAC78', 'SET': '#B0ECA3', 'CLAIMED': '#FFF3A3', 'CANDIDATE': '#FFFFFF',
        'TARGET': '#D9D9D9', 'OPEN': '#FF9A9A', 'FAILED': '#FF4040'}
SHAPE = {'def': 'box', 'decision': 'box', 'open': 'octagon', 'target': 'doubleoctagon'}
dot = ['digraph G {', 'rankdir=BT; node [style="filled,setlinewidth(3)", fontname="DejaVu Sans", fontsize=10];']
for i in order:
    n = N[i]
    border = '#C00000' if n['kind'] == 'open' else ('#FF8C00' if n['cond'] else '#006400')
    lab = f"{i} [{n['pop']}]\\n{n['title']}"
    if n['cond']: lab += '\\nמותנה ב: ' + ','.join(n['cond'])
    per = 2 if n['fully'] else 1
    dot.append(f'"{i}" [label="{lab}", fillcolor="{FILL[n["ev"]]}", color="{border}", '
               f'shape={SHAPE.get(n["kind"], "ellipse")}, peripheries={per}];')
    for u in n['uses']:
        style = ('dotted' if N[u]['effect'] == 'editorial' else 'dashed') if N[u]['kind'] == 'open' else 'solid'
        dot.append(f'"{u}" -> "{i}" [style={style}];')
dot.append('}')
open(os.path.join(HERE, 'graph.dot'), 'w', encoding='utf-8').write('\n'.join(dot))
subprocess.run(['dot', '-Tsvg', 'graph.dot', '-o', 'graph.svg'], cwd=HERE, check=True)

# ---- 7. console summary (the report is written from this) ----------------
cnt = defaultdict(int)
for n in nodes: cnt[n['ev']] += 1
print('nodes', len(nodes), dict(cnt), '| V-checks used', len({c for n in nodes for c in n['checks']}),
      '| verify failures', sum(1 for v in V.values() if v == 'FAIL'))
print('fully verified:', [i for i in order if N[i]['fully']])
for i in order:
    n = N[i]
    if n['cond']:
        print(f"COND {i:7} [{n['pop']}] <- " + '; '.join(' -> '.join(reversed(path(i, p))) for p in n['cond']))
for i in order:
    if N[i]['cond_out']:
        print(f"NOT-COND {i:7} [{N[i]['pop']}]: open ancestors outside population: {N[i]['cond_out']}")
