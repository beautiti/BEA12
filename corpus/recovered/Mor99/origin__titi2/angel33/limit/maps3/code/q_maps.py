"""q_maps.py REGIMES|all -- computations behind the user's questions:
Q5/Q6 transition matrices (counts) for the information carriers and for every component: C, j, phi, h, class, N/S, face size |Z|,
       x_1..x_6, overlap; with support size, zero entries, and which zeros are decidable by the counting bound (row total >= #columns).
Q9  topology: directed transition graphs of C, j, phi (strong components, directed diameter, undirected beta0 and beta1 = E - V + beta0),
    and the state path (step complex) : beta0, beta1.
Q16 momentum / isotropy per value: for every v in 1..N_A: occurrences in x, enter / leave / stay counts, net flow = enter - leave;
    for every C value c: next C larger / equal / smaller (directionality), and mean of C_{n+1} - c as an exact fraction.
Q17 types of states and transitions actually present."""
import sys, os, collections
from fractions import Fraction
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from states import states

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
d = load()
od = os.path.join(OUT, 'Q'); os.makedirs(od, exist_ok=True)


def tmat(a, b, labels):
    L = sorted(labels); ix = {v: i for i, v in enumerate(L)}
    M = np.zeros((len(L), len(L)), dtype=int)
    for u, v in zip(a, b):
        M[ix[u], ix[v]] += 1
    rows = M.sum(1)
    dec = int(sum(1 for i in range(len(L)) if rows[i] >= len(L)))
    zeros_dec = int(sum(int((M[i] == 0).sum()) for i in range(len(L)) if rows[i] >= len(L)))
    return {'labels': [str(v) for v in L], 'matrix': M.tolist(), 'support': int((M > 0).sum()), 'cells': len(L) ** 2,
            'zero_cells': int((M == 0).sum()), 'rows_with_total>=#columns': dec, 'zero_cells_in_those_rows(not observed, still not a proven exclusion)': zeros_dec}


def graph(a, b, labels):
    L = sorted(set(labels)); ix = {v: i for i, v in enumerate(L)}; nV = len(L)
    adj = [set() for _ in L]
    for u, v in zip(a, b):
        adj[ix[u]].add(ix[v])
    # directed BFS distances
    INF = 10 ** 9; diam = 0; strongly = True
    for s in range(nV):
        dist = [INF] * nV; dist[s] = 0; q = [s]
        for x in q:
            for y in adj[x]:
                if dist[y] == INF:
                    dist[y] = dist[x] + 1; q.append(y)
        if INF in dist:
            strongly = False
        diam = max(diam, max(v for v in dist if v < INF))
    und = set()
    for x in range(nV):
        for y in adj[x]:
            if x != y:
                und.add((min(x, y), max(x, y)))
    # components (undirected)
    par = list(range(nV))
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for x, y in und:
        par[f(x)] = f(y)
    b0 = len({f(x) for x in range(nV)})
    return {'vertices': nV, 'directed_edges(incl loops)': sum(len(s) for s in adj), 'loops': sum(1 for x in range(nV) if x in adj[x]),
            'strongly_connected': strongly, 'directed_diameter(over reachable pairs)': diam,
            'undirected_edges': len(und), 'beta0': b0, 'beta1=E-V+beta0': len(und) - nV + b0}


summary = {}
for s in regs:
    g = regime(d, s); st = states(g); n = len(g); NA = st['NA']; K = st['K']
    C = st['C'].tolist(); j = st['j'].tolist(); phi = g['phi'].tolist(); h = g['h'].tolist(); cls = g['cls'].tolist(); tr = g['tr'].tolist()
    X = st['X']; M = st['m'] if st['type'] == 'I' else st['mx']
    Z = [int((r == 0).sum()) for r in M]
    r = {'regime': s, 'type': st['type'], 'records': n}
    mats = {'C': tmat(C[:-1], C[1:], range(1, K + 1)), 'j': tmat(j[:-1], j[1:], range(7)), 'phi': tmat(phi[:-1], phi[1:], range(7)),
            'h': tmat(h[:-2], h[1:-1], set(h[:-1])) if n > 2 else None, 'class': tmat(cls[:-1], cls[1:], {'R', 'A', 'P'}),
            'N/S': tmat(tr[:-2], tr[1:-1], {'N', 'S'}) if n > 2 else None, 'face_zeros': tmat(Z[:-1], Z[1:], range(M.shape[1]))}
    for i in range(6):
        mats['x%d' % (i + 1)] = tmat(X[:-1, i].tolist(), X[1:, i].tolist(), range(1, NA + 1))
    ov = [len(set(X[i]) & set(X[i + 1])) for i in range(n - 1)]
    mats['overlap'] = tmat(ov[:-1], ov[1:], range(7)) if n > 2 else None
    r['Q5_Q6_transition_matrices'] = mats
    r['Q9_topology'] = {'C_graph': graph(C[:-1], C[1:], C), 'j_graph': graph(j[:-1], j[1:], j), 'phi_graph': graph(phi[:-1], phi[1:], phi),
                        'state_path(step complex)': {'vertices(distinct states)': len({tuple(v) for v in (st['m'] if st['type'] == 'I' else np.c_[st['mx'], st['C']]).tolist()}),
                                                     'edges': n - 1, 'beta0': 1, 'beta1': 'number of distinct states revisited (cycles) = %d' % (n - len({tuple(v) for v in (st['m'] if st['type'] == 'I' else np.c_[st['mx'], st['C']]).tolist()}))}}
    mom = {}
    for v in range(1, NA + 1):
        inx = (X == v).any(1)
        enter = int((~inx[:-1] & inx[1:]).sum()); leave = int((inx[:-1] & ~inx[1:]).sum()); stay = int((inx[:-1] & inx[1:]).sum())
        mom[v] = {'occurrences': int(inx.sum()), 'enter': enter, 'leave': leave, 'stay': stay, 'net_flow': enter - leave}
    cm = {}
    for c in range(1, K + 1):
        nxt = [C[i + 1] for i in range(n - 1) if C[i] == c]
        if nxt:
            cm[c] = {'count': len(nxt), 'up': sum(1 for v in nxt if v > c), 'same': sum(1 for v in nxt if v == c), 'down': sum(1 for v in nxt if v < c),
                     'mean_velocity(C_next - c)': str(Fraction(sum(v - c for v in nxt), len(nxt)))}
    r['Q16_momentum'] = {'x_values': mom, 'C_values': cm,
                         'note': 'net_flow = enter - leave = [v in x_last] - [v in x_first] for every v (telescoping identity, proved); velocity of C: exact mean of C_next - c over occurrences'}
    r['Q17_types'] = {'state_types': {'face_zeros(|Z|)': dict(collections.Counter(Z)), 'j': dict(collections.Counter(j)),
                                      'tie(C in x)': int(st['tie'].sum()), 'class': dict(collections.Counter(cls)), 'phi': dict(collections.Counter(phi))},
                      'transition_types': {'N/S': dict(collections.Counter(tr[:-1])), 'h': dict(collections.Counter(h[:-1])),
                                           'Delta_j': dict(collections.Counter(np.diff(st['j']).tolist())), 'overlap': dict(collections.Counter(ov)),
                                           'class_pair': dict(collections.Counter(zip(cls[:-1], cls[1:])).__iter__() and {('%s->%s' % k): v for k, v in collections.Counter(zip(cls[:-1], cls[1:])).items()})}}
    summary[s] = r
    p = os.path.join(od, 'Q_%s.json' % s); dump(r, p); print('OUT: ' + p)
    print(s, 'C support', mats['C']['support'], '/', mats['C']['cells'], 'Cgraph', r['Q9_topology']['C_graph']['strongly_connected'], r['Q9_topology']['C_graph']['directed_diameter(over reachable pairs)'], r['Q9_topology']['C_graph']['beta1=E-V+beta0'])
