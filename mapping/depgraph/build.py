#!/usr/bin/env python3
"""Dependency graph with computed status for the Γ chapter of 06 — Lean Blueprint rule.

Status rule = leanblueprint/Packages/blueprint.py (make_lean_data, colorizer, fillcolorizer):
  stated        : the node's statement exists in 06 (anchor verified) and the node is not an open decision
  notready      : the node is an open decision (§15, P#)
  can_state     = all(statement-dependency stated) and not notready
  proved        : result -> all its V-checks PASS in a fresh verify.py run (mechanical; no checks -> not proved)
  can_prove     = all(statement- and proof-dependency stated)
  fully_proved  = all(n proved or n is a definition, for n in ancestors ∪ {node})
Two additions approved in the method table:
  refuted       : the node's refuted_by V-checks PASS (they reproduce a counterexample)
  conditional   : an open decision P# is an ancestor
Owner rule (2026-12-05): a decision ([הכרעת בעלים] / [הכרעה] / decision) requires proof —
  type 'decision' is NOT counted as proved by default (unlike a definition); proved only by its V-checks.
Owner rule (2026-12-05): a [נקבע] item that is an envelope law (one of the 17 laws of 06 §0) requires proof —
  type 'envelope', proved only by its V-checks; a computational [נקבע] definition does not (type 'definition').
Optional extension, OFF by default (owner decision pending): --population-scope
  conditional only if the population of P# intersects the node's population.

usage: build.py <repo_root_with_robot/> [--population-scope]
"""
import csv, re, subprocess, sys, os

ROOT = sys.argv[1]
SCOPE = '--population-scope' in sys.argv[2:]
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {'06': 'robot/06_LAWS_DEFINITIONS_S.md', '04': 'robot/04_DECISIONS.md'}
sp = lambda s: [u for u in s.split(',') if u]

nodes = list(csv.DictReader(open(os.path.join(HERE, 'nodes.tsv'), encoding='utf-8'), delimiter='\t'))
N = {n['id']: n for n in nodes}
assert len(N) == len(nodes), 'duplicate ids'
for n in nodes:
    assert n['type'] in ('definition', 'decision', 'envelope', 'result', 'open'), n['id']
    for k in ('uses_statement', 'uses_proof', 'checks', 'refuted_by'): n[k] = sp(n[k])
    n['deps'] = n['uses_statement'] + n['uses_proof']
    for u in n['deps']: assert u in N, f'{n["id"]}: unknown dependency {u}'

# anchors
src = {k: open(os.path.join(ROOT, v), encoding='utf-8').read().split('\n') for k, v in FILES.items()}
bad = [n['id'] for n in nodes if n['anchor'] not in src[n['file']][int(n['line']) - 1]]
assert not bad, f'anchor not found on cited line: {bad}'

# acyclic, topological order (parents first)
order, st = [], {}
def visit(i, path=()):
    if st.get(i) == 2: return
    assert st.get(i) != 1, 'cycle: ' + ' -> '.join(path + (i,))
    st[i] = 1
    for u in N[i]['deps']: visit(u, path + (i,))
    st[i] = 2; order.append(i)
for i in N: visit(i)

# fresh verify.py run
out = subprocess.run([sys.executable, 'verify.py'], cwd=os.path.join(ROOT, 'robot'),
                     capture_output=True, text=True, timeout=900).stdout
V = {m.group(1): m.group(2) for m in (re.match(r'^(V\d+[a-z]?) \|.*\| (PASS|FAIL)\s*$', l) for l in out.splitlines()) if m}
missing = sorted({c for n in nodes for c in n['checks'] + n['refuted_by'] if c not in V})
assert not missing, f'V-ids not produced by verify.py: {missing}'

# Blueprint flags
for n in nodes:
    n['notready'] = n['type'] == 'open'
    n['stated'] = not n['notready']
    n['proved'] = n['type'] in ('result', 'decision', 'envelope') and bool(n['checks']) and all(V[c] == 'PASS' for c in n['checks'])
    n['refuted'] = bool(n['refuted_by']) and all(V[c] == 'PASS' for c in n['refuted_by'])
for n in nodes:
    n['can_state'] = all(N[u]['stated'] for u in n['uses_statement']) and not n['notready']
    n['can_prove'] = all(N[u]['stated'] for u in n['deps'])
anc = {}
for i in order:
    s = set()
    for u in N[i]['deps']: s |= {u} | anc[u]
    anc[i] = s
def popset(s):
    if s == 'ALL': return set(range(1, 12))
    a, _, b = s.partition('-'); a = int(a[1:]); return set(range(a, (int(b[1:]) if b else a) + 1))
for n in nodes:
    i = n['id']
    n['fully_proved'] = all(N[a]['proved'] or N[a]['type'] == 'definition' for a in anc[i] | {i})
    opens = sorted(a for a in anc[i] if N[a]['notready'])
    if SCOPE:
        n['cond'] = [a for a in opens if popset(N[a]['pop']) & popset(n['pop'])]
        n['cond_out'] = [a for a in opens if a not in n['cond']]
    else:
        n['cond'], n['cond_out'] = opens, []

# gap labels — derived only from the flags above (no new status):
#   פער-הכרעה  : notready (open decision P#)
#   פער-החלטה  : decision, not proved
#   פער-תוצאה  : result, not proved, not refuted (not a wrong errata claim)
#   פער-שגיאה  : wrong errata claim (id E<number>) not refuted mechanically
desc = {i: [j for j in order if i in anc[j]] for i in order}
for n in nodes:
    i, g = n['id'], ''
    wrong = re.fullmatch(r'E\d+', i) is not None
    if n['notready']: g = 'פער-הכרעה'
    elif n['type'] == 'decision' and not n['proved']: g = 'פער-החלטה'
    elif n['type'] == 'envelope' and not n['proved']: g = 'פער-מעטפת'
    elif wrong and not n['refuted']: g = 'פער-שגיאה'
    elif n['type'] == 'result' and not wrong and not n['proved'] and not n['refuted']: g = 'פער-תוצאה'
    n['gap'] = g
    n['gap_label'] = (f"{g} · {i} · {n['pop']} · " + ('אין בדיקת V' if not n['checks'] else 'בדיקות: ' + ','.join(n['checks']))
                      + f" · משפיע על {len(desc[i])} צאצאים" + (' · מותנה ב: ' + ','.join(n['cond']) if n['cond'] else '')) if g else ''

# outputs
tag = '_scoped' if SCOPE else ''
with open(os.path.join(HERE, f'status{tag}.tsv'), 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'type', 'pop', 'stated', 'can_state', 'notready', 'proved', 'can_prove', 'fully_proved',
                'refuted', 'gap', 'gap_label', 'conditional_on', 'open_outside_population', 'checks', 'source', 'title'])
    yn = lambda b: 'yes' if b else 'no'
    for i in order:
        n = N[i]
        w.writerow([i, n['type'], n['pop'], yn(n['stated']), yn(n['can_state']), yn(n['notready']), yn(n['proved']),
                    yn(n['can_prove']), yn(n['fully_proved']), yn(n['refuted']), n['gap'], n['gap_label'], ','.join(n['cond']),
                    ','.join(n['cond_out']), ','.join(n['checks']), f"{FILES[n['file']]}:{n['line']}", n['title']])

def border(n):                                    # blueprint colorizer (no mathlib here)
    if n['stated']: return 'green'
    if n['can_state']: return 'blue'
    if n['notready']: return '#FFAA33'
    return 'black'
def fill(n):                                      # blueprint fillcolorizer
    c = ''
    if n['proved']: c = '#9CEC8B'
    elif n['can_prove'] and (n['can_state'] or n['stated']): c = '#A3D6FF'
    if n['type'] == 'definition':
        if n['stated']: c = '#B0ECA3'
        elif n['can_state']: c = '#A3D6FF'
    elif n['fully_proved']: c = '#1CAC78'
    if n['refuted']: c = '#FF6060'               # addition: refuted
    return c or 'white'
dot = ['digraph G {', 'rankdir=BT; node [style="filled,setlinewidth(3)", fontname="DejaVu Sans", fontsize=10];']
for i in order:
    n = N[i]
    lab = f"{i} [{n['pop']}]" + (f" · {n['gap']}" if n['gap'] else '') + f"\\n{n['title'].replace('"', '\\"')}" + ('\\nמותנה ב: ' + ','.join(n['cond']) if n['cond'] else '')
    style = 'filled,dashed,setlinewidth(3)' if n['cond'] else 'filled,setlinewidth(3)'   # addition: conditional
    dot.append(f'"{i}" [label="{lab}", color="{border(n)}", fillcolor="{fill(n)}", style="{style}", '
               f'shape={"box" if n["type"] == "definition" else ("hexagon" if n["type"] == "decision" else ("house" if n["type"] == "envelope" else "ellipse"))}];')
    for u in n['uses_statement']: dot.append(f'"{u}" -> "{i}" [style=dashed];')   # statement edge
    for u in n['uses_proof']: dot.append(f'"{u}" -> "{i}" [style=solid];')        # proof edge
# law families: parsed from the 06 §0 table "17 החוקים, ב-6 משפחות" at build time (not hard-coded);
# every listed law must be a node, the per-family counts and the total must match the table.
def expand(spec):
    m = re.fullmatch(r'([A-Z])(\d+)\s*[–-]\s*\1?(\d+)', spec.strip())
    return [f'{m.group(1)}{k}' for k in range(int(m.group(2)), int(m.group(3)) + 1)] if m else [spec.strip()]
s06 = src['06']
h = next(k for k, l in enumerate(s06) if '17 החוקים' in l and 'משפחות' in l)
FAM = []
for l in s06[h + 1:]:
    if FAM and not l.startswith('|'): break
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) == 3 and c[2].isdigit():
        FAM.append((c[0], c[1], int(c[2]), expand(c[1]), h + 1))
for fam, spec, cnt, mem, _ in FAM:
    assert len(mem) == cnt, f'family {fam}: {spec} expands to {len(mem)}, table says {cnt}'
    miss = [m for m in mem if m not in N]
    assert not miss, f'family {fam}: laws missing from the graph: {miss}'
assert sum(f[2] for f in FAM) == 17 and len(FAM) == 6, 'expected 17 laws in 6 families'
for k, (fam, spec, cnt, mem, _) in enumerate(FAM):
    dot.append(f'subgraph "cluster_family_{k}" {{ label="משפחה: {fam} ({spec}, {cnt})"; style="rounded,bold"; color="gray30"; fontsize=12; '
               + ' '.join(f'"{m}";' for m in mem) + ' }')
with open(os.path.join(HERE, 'families.tsv'), 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['family', 'laws', 'count', 'nodes_in_graph', 'types', 'proved', 'source'])
    for fam, spec, cnt, mem, ln in FAM:
        w.writerow([fam, spec, cnt, f'{sum(m in N for m in mem)}/{cnt}', ','.join(f'{m}:{N[m]["type"]}' for m in mem),
                    ','.join(m for m in mem if N[m]['proved']) or '-', f'{FILES["06"]}:{ln}'])
dot.append('}')
open(os.path.join(HERE, f'graph{tag}.dot'), 'w', encoding='utf-8').write('\n'.join(dot))
subprocess.run(['dot', '-Tsvg', f'graph{tag}.dot', '-o', f'graph{tag}.svg'], cwd=HERE, check=True)

print(f'population-scope={SCOPE}  nodes {len(nodes)}  V-checks used {len({c for n in nodes for c in n["checks"]})}'
      f'  verify failures {sum(v == "FAIL" for v in V.values())}')
for k in ('proved', 'fully_proved', 'refuted'):
    print(f'{k}:', [i for i in order if N[i][k]])
print('results not proved (no mechanical check):', [i for i in order if N[i]['type'] == 'result' and not N[i]['proved']])
print('conditional:', {i: N[i]['cond'] for i in order if N[i]['cond']})
if SCOPE: print('excluded by population:', {i: N[i]['cond_out'] for i in order if N[i]['cond_out']})

# gap report
with open(os.path.join(HERE, f'gaps{tag}.tsv'), 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['gap', 'id', 'label', 'title', 'source'])
    for n in sorted((n for n in nodes if n['gap']), key=lambda n: (n['gap'], -len(desc[n['id']]))):
        w.writerow([n['gap'], n['id'], n['gap_label'], n['title'], f"{FILES[n['file']]}:{n['line']}"])
from collections import Counter
print('gaps:', dict(Counter(n['gap'] for n in nodes if n['gap'])), 'total', sum(1 for n in nodes if n['gap']))
