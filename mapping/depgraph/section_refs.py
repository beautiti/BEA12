#!/usr/bin/env python3
"""Deterministic §-reference extraction (KnowTeX rule D2 analogue, the optional aid in the method table).
Prints, for every 06 section not yet in the graph, the internal § references it contains.
Known limits: refs preceded by an external document name are skipped by a regex; a § right after
"AUDIT_77; " is skipped wrongly (E4 -> §11), and "titi2 §12–§13" yields a false internal §13.
usage: run from mapping/: section_refs.py <titi3 worktree>"""
import re,csv,sys
W=sys.argv[1]
doc=open(W+'/robot/06_LAWS_DEFINITIONS_S.md',encoding='utf-8').read().split('\n')
H=[(i+1,l) for i,l in enumerate(doc) if re.match(r'^#{2,3} ',l)]
key=lambda h:(re.match(r'^#{2,3} (\d+(?:\.\d+)?א?)',h) or [None,None])[1]
secs=[(key(h),ln,(H[k+1][0]-1 if k+1<len(H) else len(doc))) for k,(ln,h) in enumerate(H)]
keys={s[0] for s in secs}
EXT=re.compile(r'(titi2|DEFINITIONS|robot|REPORT|profile|time_layer|v6|FINAL|ממצאים|SYSTEM_MAP|limit|AUDIT|Tomi|`)[^§|]{0,12}$')
def refs(text,own):
    out=set()
    for m in re.finditer(r'§(\d+(?:\.\d+)?א?)',text):
        if EXT.search(text[max(0,m.start()-25):m.start()]): continue
        r=m.group(1); r=r if r in keys else r.split('.')[0]
        if r in keys and r!=own: out.add(r)
    return sorted(out)
nodes=list(csv.DictReader(open('depgraph/nodes.tsv',encoding='utf-8'),delimiter='\t'))
nl=[int(n['line']) for n in nodes if n['file']=='06']
unc=[s for s in secs if not any(s[1]<=x<=s[2] for x in nl) and s[0] not in('16','16.1')]
uk={s[0] for s in unc}
for s in unc:
    r=refs('\n'.join(doc[s[1]:s[2]]),s[0])
    print(f"§{s[0]:5} internal refs={r}  -> to uncovered={sorted(set(r)&uk)}")
print('mapped nodes -> uncovered (internal only):',{n['id']:sorted(set(refs(doc[int(n['line'])-1],''))&uk) for n in nodes if n['file']=='06' and set(refs(doc[int(n['line'])-1],''))&uk})
