# Replace matching with a clean Hopcroft-Karp
# timestamp: 2026-11-14T09:20:20.730Z
python3 - <<'EOF'
p='s37.py'; s=open(p).read()
a=s.index("def hopcroft_karp(adj, n):"); b=s.index("def linear_extensions(pred):")
s=s[:a]+'''def hopcroft_karp(adj, n):
    """maximum matching in the bipartite graph left i -> right j (j in adj[i]); iterative, exact"""
    from collections import deque
    mL = [-1] * n; mR = [-1] * n; total = 0
    while True:
        dist = [-1] * n; q = deque()
        for u in range(n):
            if mL[u] == -1: dist[u] = 0; q.append(u)
        found = False
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = mR[v]
                if w == -1: found = True
                elif dist[w] == -1: dist[w] = dist[u] + 1; q.append(w)
        if not found: break
        it = [0] * n
        for u in range(n):
            if mL[u] != -1: continue
            stack = [u]; vs = []
            while stack:
                x = stack[-1]
                if it[x] < len(adj[x]):
                    v = adj[x][it[x]]; it[x] += 1; w = mR[v]
                    if w == -1:
                        vs.append(v)
                        for xi, vi in zip(stack, vs): mL[xi] = vi; mR[vi] = xi
                        total += 1; stack = []; break
                    if dist[w] == dist[x] + 1: stack.append(w); vs.append(v)
                else:
                    dist[x] = -2; stack.pop()
                    if vs: vs.pop()
    return total
'''+s[b:]
open(p,'w').write(s)
EOF
python3 -c "import ast;ast.parse(open('s37.py').read());ast.parse(open('s2.py').read());ast.parse(open('s01.py').read());print('ok')"
