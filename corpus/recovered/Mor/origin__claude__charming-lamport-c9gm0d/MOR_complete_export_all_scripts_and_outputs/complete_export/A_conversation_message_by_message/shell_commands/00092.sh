# Clean matching code and run structures analysis
# timestamp: 2026-11-13T22:42:30.031Z
cd /home/user/Mor/investigation3 && python3 - <<'EOF'
p='i5_structures.py'; s=open(p).read()
a=s.index('def width(rel):'); b=s.index('REL_T, REL_L = LE & T, LE')
new='''def width(rel):
    """Dilworth: width = n - maximum matching in the bipartite graph (i -> j whenever i < j). Kuhn's augmenting paths,
    iterative DFS."""
    adj = [np.nonzero(rel[i])[0].tolist() for i in range(n)]
    mu_, mv = [-1] * n, [-1] * n; match = 0
    for u in range(n):
        seen = set(); stack = [(u, iter(adj[u]))]; parent = {}; found = None
        while stack and found is None:
            node, it = stack[-1]
            for v in it:
                if v in seen: continue
                seen.add(v); parent[v] = node
                if mv[v] == -1: found = v; break
                stack.append((mv[v], iter(adj[mv[v]]))); break
            else: stack.pop()
        if found is not None:
            v = found
            while True:
                uu = parent[v]; prev = mu_[uu]; mu_[uu] = v; mv[v] = uu
                if uu == u: break
                v = prev
            match += 1
    return n - match
'''
s=s[:a]+new+s[b:]
s=s.replace("import sys, os, json, math\n","import sys, os, json, math, itertools\nfrom fractions import Fraction as Fr\n")
open(p,'w').write(s)
EOF
time python3 -I i5_structures.py results structures.json 2>&1 | tail -40 | cut -c1-400
