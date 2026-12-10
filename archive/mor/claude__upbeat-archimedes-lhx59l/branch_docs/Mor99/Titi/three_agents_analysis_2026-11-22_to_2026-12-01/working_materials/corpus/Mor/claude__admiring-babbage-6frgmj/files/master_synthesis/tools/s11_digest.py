# -*- coding: utf-8 -*-
"""Mechanical digest of S11-relevant result files (txt/md/json/csv) not yet read directly.
For each file: first line, lines mentioning S11 / 1,749 / 1,748 / R9, and verdict lines (PASS/FAIL/MATCH/verdict/conclusion/מסקנה/הכרעה).
Output: one digest file per owner branch under the given directory. Read-only."""
import csv, json, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
out = sys.argv[1]; only = sys.argv[2] if len(sys.argv) > 2 else None
cand = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
def ref(o): return ('origin/' + o) if o == 'simplx' else ('origin/claude/' + o)
S11 = re.compile(r"S11|1,?749|1,?748|\bR9\b")
VER = re.compile(r"PASS|FAIL|MATCH|MISMATCH|verdict|conclusion|DECISION|ANSWER|מסקנ|הכרעה|הופרך|הוכח|לא נמצא|✓|✗|✅|❌", re.I)
for o, p, ext, size, n in cand:
    if only and o != only: continue
    if ext in ('py', 'sh'): continue
    t = subprocess.run(['git', '-C', R, 'show', f'{ref(o)}:{p}'], capture_output=True).stdout.decode('utf-8', 'replace')
    L = t.splitlines()
    if ext == 'json':
        try:
            d = json.loads(t)
            def walk(x, k='', acc=None, depth=0):
                acc = [] if acc is None else acc
                if len(acc) > 25: return acc
                if isinstance(x, dict):
                    for kk, vv in x.items(): walk(vv, f'{k}.{kk}' if k else kk, acc, depth + 1)
                elif isinstance(x, (int, float, str, bool)) and (S11.search(k) or S11.search(str(x)) or re.search(r'verdict|decision|detected|gain|count|n$|N$|max|min', k)):
                    acc.append(f'{k} = {str(x)[:120]}')
                return acc
            sel = walk(d)
        except Exception: sel = [l[:200] for l in L if S11.search(l)][:15]
    else:
        sel = [l.strip()[:220] for l in L if S11.search(l) or VER.search(l)]
    head = next((l.strip()[:160] for l in L if l.strip()), '')
    with open(os.path.join(out, f'{o}.md'), 'a') as f:
        f.write(f"\n### {p}  ({ext}, {size} B, S11-hits {n})\n- first line: {head}\n")
        for s in sel[:14]: f.write(f"  - {s}\n")
