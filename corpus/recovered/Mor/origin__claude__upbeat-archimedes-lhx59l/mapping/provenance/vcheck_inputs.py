#!/usr/bin/env python3
"""For every V-check in robot/verify.py: which inputs does it depend on? (static AST analysis, reaching definitions)
  raw fields   : date (D, T), id (ID), Q..y (RAWX, X), Abc (C)        -> equal to the raw xlsx (check_raw.py)
  derived      : segment (S), N_A (NA), K (K)                        -> from structural_breaks.py, not in the raw xlsx
  other files  : REC (records_titi2.csv), R06 (06_records_full.csv)   -> files the claim is about
  none         : the check reads no data at all (constants / arithmetic written in the code)
Method: for a name used by V(...) at line L, take the latest plain assignment of that name before L
plus later in-place mutations (x.append, x[k]=..., x+=...) before L; recurse on the names those statements read.
Comprehension variables, lambda/function arguments and loop indices are local and not followed.
usage: vcheck_inputs.py <robot/verify.py>"""
import ast, sys, csv
src = open(sys.argv[1], encoding='utf-8').read(); tree = ast.parse(src)

def free_names(node):
    """names read by node, excluding comprehension / lambda / for-loop local variables"""
    bound = set()
    for n in ast.walk(node):
        if isinstance(n, ast.comprehension) or isinstance(n, ast.For):
            bound |= {m.id for m in ast.walk(n.target) if isinstance(m, ast.Name)}
        elif isinstance(n, (ast.Lambda, ast.FunctionDef)):
            bound |= {a.arg for a in n.args.args}
            if isinstance(n, ast.FunctionDef):
                bound |= {m.id for s in ast.walk(n) if isinstance(s, (ast.Assign, ast.AugAssign)) for t in (s.targets if isinstance(s, ast.Assign) else [s.target]) for m in ast.walk(t) if isinstance(m, ast.Name)}
    return {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)} - bound

defs = {}   # name -> [(line, kind, reads)]  kind: 'set' resets, 'mut' accumulates
def add(name, line, kind, reads): defs.setdefault(name, []).append((line, kind, reads - {name}))
def scan(st, line, inblock):
    for s in ast.walk(st):
        if isinstance(s, ast.Assign):
            for t in s.targets:
                if isinstance(t, (ast.Name, ast.Tuple, ast.List)):
                    for m in ast.walk(t):
                        if isinstance(m, ast.Name): add(m.id, line, 'mut' if inblock else 'set', free_names(st if inblock else s.value))
                elif isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name):
                    add(t.value.id, line, 'mut', free_names(st))
        elif isinstance(s, ast.AugAssign) and isinstance(s.target, ast.Name):
            add(s.target.id, line, 'mut', free_names(st))
        elif isinstance(s, ast.Call) and isinstance(s.func, ast.Attribute) \
                and s.func.attr in ('append', 'add', 'update', 'extend', 'setdefault', 'insert'):
            b = s.func.value
            while isinstance(b, (ast.Subscript, ast.Attribute)): b = b.value      # xs[k].add(..) mutates xs
            if isinstance(b, ast.Name): add(b.id, line, 'mut', free_names(st))
for st in tree.body:
    if isinstance(st, ast.FunctionDef): add(st.name, st.lineno, 'set', free_names(st))
    elif isinstance(st, (ast.For, ast.While, ast.If, ast.With)): scan(st, st.lineno, True)
    else: scan(st, st.lineno, False)

def reach(name, line):
    out = set()
    for l, kind, reads in sorted(defs.get(name, []), key=lambda d: d[0]):
        if l >= line: break
        if kind == 'set': out = set(reads)
        else: out |= reads
    return out
def closure(ns, line):
    seen, stack = set(), [(x, line) for x in ns]
    while stack:
        x, l = stack.pop()
        if (x, l) in seen: continue
        seen.add((x, l))
        dl = max([d[0] for d in defs.get(x, []) if d[0] < l], default=None)
        if dl is not None: stack += [(y, dl + 1) for y in reach(x, l)]
    return {x for x, _ in seen}
RAWF = {'R': 'rows', 'D': 'date', 'T': 'date', 'ID': 'id', 'RAWX': 'Q..y', 'X': 'Q..y', 'C': 'Abc'}
DER = {'S': 'segment', 'NA': 'N_A', 'K': 'K'}
OTH = {'REC_ROWS': 'REC', 'REC': 'REC', 'R06': 'R06', 'R06_ROWS': 'R06'}
out = []
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'V' and node.args and isinstance(node.args[0], ast.Constant):
        cl = closure(free_names(node) - {'V'}, node.lineno)
        r = [node.args[0].value, ','.join(sorted({v for k, v in RAWF.items() if k in cl})), ','.join(sorted({v for k, v in DER.items() if k in cl})),
             ','.join(sorted({v for k, v in OTH.items() if k in cl}))]
        r.append('none' if not any(r[1:]) else 'derived' if r[2] else 'raw_only' if not r[3] else 'file')
        r.append(node.lineno); out.append(r)
out.sort(key=lambda r: r[0])
with open('vcheck_inputs.tsv', 'w', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['V', 'raw_fields', 'derived_params', 'other_files', 'class', 'line']); w.writerows(out)
import collections; print(len(out), 'V-checks;', dict(collections.Counter(r[4] for r in out)))
