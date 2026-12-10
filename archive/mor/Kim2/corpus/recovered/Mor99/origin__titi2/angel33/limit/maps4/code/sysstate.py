"""sysstate.py -- the system's state and objects per regime (definitions cited in ACK.md).
m = Phi(x, C) = (y1-1, y2-y1, ..., y7-y6, N_A-y7), y = sorted(x + [C]) (duplicates kept), sum m = N_A - 1 (comparison_v6/other/config.json).
j = #{x_i < C} (= index of the first occurrence of C in y, Psi of the system). phi = t mod 7, t = proleptic Gregorian day number,
h_{n+1} = t_{n+1} - t_n, w = floor(h/7); transition class = (phi_n, phi_{n+1}, w)  (comparison_v6/other/4_time_layer_v6.py).
P = conv(S) from out/P/P_<regime>.json (S11: identical to geometric_study/1_hull_certificate.json); T(m) = tight inequalities,
face dimension d = 7 - rank(A_T) in V_0 coordinates (investigation8_v4/code/05_state_geometry.py)."""
import os, json, itertools
import numpy as np
from math import comb
from common import OUT

WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


def wname(phi):  # phi = ordinal mod 7, ordinal 1 = Monday 0001-01-01 -> phi 1 = Mon
    return WD[(phi - 1) % 7]


def sysstate(g):
    X = g[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].to_numpy().astype(np.int64)
    C = g['C'].to_numpy().astype(np.int64); NA = int(g['NA'].iloc[0])
    Y = np.sort(np.c_[X, C], axis=1)
    m = np.c_[Y[:, :1] - 1, np.diff(Y, axis=1), NA - Y[:, -1:]]
    assert (m.sum(1) == NA - 1).all() and (m >= 0).all()
    j = (X < C[:, None]).sum(1)
    phi = g['phi'].to_numpy(); t = g['t'].to_numpy()
    h = np.r_[np.diff(t), -1]
    w = np.where(h >= 0, h // 7, -1)
    P = json.load(open(os.path.join(OUT, 'P', 'P_%s.json' % g['reg'].iloc[0])))
    A8 = np.array([r[:8] for r in P['inequalities_8(a0..a7,b)']], dtype=np.int64); b = np.array([r[8] for r in P['inequalities_8(a0..a7,b)']], dtype=np.int64)
    assert ((m @ A8.T) <= b).all(), 'a record violates P'
    tight = (m @ A8.T) == b
    A7 = A8[:, :7] - A8[:, 7:8]  # eliminate m7 = (N_A-1) - sum(m0..m6)
    dims = []
    for row in tight:
        idx = np.flatnonzero(row)
        dims.append(7 - (int(np.linalg.matrix_rank(A7[idx].astype(float))) if len(idx) else 0))
    cls = [(int(phi[i]), int(phi[i + 1]), int(w[i])) for i in range(len(g) - 1)]
    return {'m': m, 'X': X, 'C': C, 'Y': Y, 'j': j, 'phi': phi, 'h': h, 'w': w, 'NA': NA, 'K': int(g['K'].iloc[0]), 'type': g['type'].iloc[0],
            'A8': A8, 'b': b, 'A7': A7, 'T': [frozenset(np.flatnonzero(r).tolist()) for r in tight], 'dim': np.array(dims), 'cls': cls,
            'S_size': P['S_size'], 'P': P, 'ids': g['id'].to_numpy()}


def label(c):
    return '%s->%s,w=%d' % (wname(c[0]), wname(c[1]), c[2])


def S_iter(NA, K, typ, chunk_first=True):
    """yield blocks of S (8-coordinate m vectors) exactly: type II = unique Phi over all (x, C); type I = all 7-subsets"""
    if typ == 'II':
        combs = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int64)
        ms = []
        for c in range(1, K + 1):
            Y = np.sort(np.c_[combs, np.full(len(combs), c)], axis=1)
            ms.append(np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]].astype(np.int16))
        yield np.unique(np.concatenate(ms), axis=0).astype(np.int64)
    else:
        for f in range(1, NA - 5):
            rest = np.array(list(itertools.combinations(range(f + 1, NA + 1), 6)), dtype=np.int64)
            if len(rest) == 0:
                continue
            Y = np.c_[np.full(len(rest), f), rest]
            yield np.c_[Y[:, :1] - 1, np.diff(Y, axis=1), NA - Y[:, -1:]]
