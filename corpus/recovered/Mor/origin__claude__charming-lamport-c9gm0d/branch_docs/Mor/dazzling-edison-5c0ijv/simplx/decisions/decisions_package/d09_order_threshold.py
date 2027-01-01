"""d09 - order preservation of f on D: when are violations a local perturbation, and when a refutation?
Order on D (sections 1, 6 of the answers document): p <= q  iff  x_p <= x_q in the Gale order, C_p <= C_q, and w_p = w_q
(Z/7 carries no order; equality is the only order invariant under the shifts).
Exact quantities on S11:
  P  = the poset of the 1,748 transition sources under this order; comparable ordered pairs.
  V  = violating pairs: p_t <= p_u but NOT f(p_t) <= f(p_u)   (isotone); likewise for antitone (f(p_u) <= f(p_t)).
  tau = minimum number of transitions to delete so that no violation remains (minimum vertex cover of the violation graph).
        bounds: |M| <= tau <= 2|M| for a maximal matching M of the violation graph (exact inequalities).
  width(P) = the largest antichain of P (Dilworth = n - maximum matching of the bipartite strict-comparability graph,
        computed exactly with Hopcroft-Karp).
Criterion: a local perturbation of an order preserving map agrees with it on more transitions than it disagrees on
(alpha > tau). alpha = largest set without a violating pair; exact bounds: lower = a maximum antichain (width(P), exact)
or any greedy independent set; upper = any clique cover of the violation graph."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlib import *
from collections import deque

S = load_s11(); X, C, W, G = arrays(S); n = len(S) - 1
src = np.arange(n); tgt = src + 1

def leq_matrix(idx):
    Xi, Ci, Wi = X[idx], C[idx], W[idx]
    L = np.ones((len(idx), len(idx)), dtype=bool)
    for k in range(6):
        L &= Xi[:, None, k] <= Xi[None, :, k]
    L &= Ci[:, None] <= Ci[None, :]
    L &= Wi[:, None] == Wi[None, :]
    np.fill_diagonal(L, False)
    return L

Ls = leq_matrix(src)
Lt = leq_matrix(tgt)
comp = int(Ls.sum())
print('transitions n =', n, '; comparable ordered pairs of sources (p_t < p_u in the order on D):', comp)

def width(L):
    """Dilworth: width = n - maximum matching in bipartite graph (u -> v iff u < v). Hopcroft-Karp."""
    N = L.shape[0]
    adj = [np.nonzero(L[u])[0].tolist() for u in range(N)]
    INF = 10 ** 9
    mu = [-1] * N; mv = [-1] * N; dist = [0] * N
    def bfs():
        q = deque(); found = False
        for u in range(N):
            if mu[u] == -1: dist[u] = 0; q.append(u)
            else: dist[u] = INF
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = mv[v]
                if w == -1: found = True
                elif dist[w] == INF: dist[w] = dist[u] + 1; q.append(w)
        return found
    def dfs(u):
        stack = [(u, iter(adj[u]))]
        path = []
        while stack:
            uu, it = stack[-1]
            advanced = False
            for v in it:
                w = mv[v]
                if w == -1:
                    # augment along the stack
                    path = [(s_[0]) for s_ in stack]
                    vv = v
                    for node in reversed(path):
                        nxt = mu[node]
                        mu[node] = vv; mv[vv] = node
                        vv = nxt
                    return True
                if dist[w] == dist[uu] + 1:
                    stack.append((w, iter(adj[w]))); advanced = True; break
            if not advanced:
                dist[uu] = INF; stack.pop()
        return False
    match = 0
    while bfs():
        for u in range(N):
            if mu[u] == -1 and dfs(u):
                match += 1
    return N - match

wP = width(Ls)
print('width(P) = largest antichain of the sources (exact, Dilworth/Hopcroft-Karp):', wP)

for name, bad in (('isotone (order preserving)', Ls & ~Lt), ('antitone (order reversing)', Ls & ~Lt.T)):
    nv = int(bad.sum())
    # maximal matching of the violation graph (undirected), greedy in index order -> exact bounds |M| <= tau <= 2|M|
    A = bad | bad.T                                      # undirected violation graph
    np.fill_diagonal(A, False)
    # A set R of transitions on which f is order preserving  <=>  R has no violating pair  <=>  R is an independent set of A.
    # alpha(A) = size of the largest such R (= n - tau).  Exact bounds:
    #   lower: any independent set found (greedy, by increasing degree);
    #   upper: any clique cover of A (each clique holds at most one vertex of an independent set).
    deg = A.sum(1)
    sel = np.zeros(n, dtype=bool)
    for u in np.argsort(deg, kind='stable'):
        if not (A[u] & sel).any():
            sel[u] = True
    a_low = max(int(sel.sum()), wP)                      # a maximum antichain is itself an independent set of A
    best_up = None
    rk = X[src].sum(1) * 8 + C[src]
    for order_name, order in (('Gale rank', np.argsort(rk, kind='stable')), ('degree desc', np.argsort(-deg, kind='stable')),
                              ('time', np.arange(n))):
        cliques = []                                      # list of boolean "member" masks via common-neighbour sets
        common = []
        for u in order:
            placed = False
            for k in range(len(cliques)):
                if common[k][u]:
                    cliques[k].append(u); common[k] &= A[u]; placed = True; break
            if not placed:
                cliques.append([u]); common.append(A[u].copy())
        cover = len(cliques)
        print(f'   clique cover of the violation graph (vertex order: {order_name}): {cover} cliques')
        best_up = cover if best_up is None else min(best_up, cover)
    print(f'{name}: violating pairs {nv} of {comp}; largest set on which f is {name.split()[0]}: alpha in [{a_low}, {best_up}]'
          f'  (tau = n - alpha in [{n - best_up}, {n - a_low}])')
    print(f'   exceptions tau = n - alpha >= {n - best_up}; agreement set alpha <= {best_up}; n/2 = {n/2}')
    # Definition: "f is a LOCAL perturbation of an order preserving map" means f agrees with an order preserving map on more
    # transitions than it disagrees on (alpha > tau, i.e. alpha > n/2). Otherwise the exceptions are the majority and the
    # property describes the minority. (Agreement with SOME order preserving map on R <=> R has no violating pair: an order
    # preserving extension to D exists by g(p) = join of f(r), r <= p in R, since the target is a lattice.)
    if best_up <= n / 2:
        v = (f'REFUTED (not a local perturbation): at least {n - best_up} of {n} transitions must be exceptions, more than half; '
             f'f agrees with an {name.split()[0]} map on at most {best_up} transitions')
    elif a_low > n / 2:
        v = f'LOCAL PERTURBATION: f agrees with an {name.split()[0]} map on at least {a_low} > n/2 transitions'
    else:
        v = f'bounds [{a_low}, {best_up}] straddle n/2; exact alpha required'
    print('   DECISION:', v)
    print(f'   threshold: refutation as a local perturbation from tau >= n/2 = {n/2} exceptions; '
          f'the exact statement "f is {name.split()[0]}" is refuted by 1 violation ({nv} found)')
