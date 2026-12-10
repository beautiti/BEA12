"""states.py -- formal state vectors used by M1-M3 (definitions in REPORT_maps2.md, section 0).
x = sorted 6-set (x1<...<x6) in [N_A];  C = Abc;  j = #{i : x_i < C}  (0..6);  tie = [C in x] (only possible in type II).
y  = the 7-term sequence obtained by inserting C into x at index j (C is placed BEFORE an equal x_i; this is the tie rule).
m  = 8 gaps of y : (y1-1, y2-y1-1, ..., y7-y6-1, N_A-y7); sum m = N_A-7.
     type I : m >= 0, m in the lattice simplex Delta^7(N_A-7).
     type II: a gap equals -1 exactly when C = x_{j+1} (tie); otherwise >= 0.
mx = 7 gaps of x : (x1-1, x2-x1-1, ..., N_A-x6); sum = N_A-6; mx in Delta^6(N_A-6)  (boundary restriction: delete vertex C).
"""
import numpy as np


def states(g):
    X = g[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].to_numpy().astype(int)
    C = g['C'].to_numpy().astype(int)
    NA = int(g['NA'].iloc[0])
    j = (X < C[:, None]).sum(1)
    tie = np.array([c in row for c, row in zip(C, X)])
    Y = np.array([list(r[:k]) + [c] + list(r[k:]) for r, c, k in zip(X, C, j)])
    m = np.c_[Y[:, :1] - 1, np.diff(Y, axis=1) - 1, NA - Y[:, -1:]]
    mx = np.c_[X[:, :1] - 1, np.diff(X, axis=1) - 1, NA - X[:, -1:]]
    assert (m.sum(1) == NA - 7).all() and (mx.sum(1) == NA - 6).all()
    return {'X': X, 'C': C, 'j': j, 'tie': tie, 'Y': Y, 'm': m, 'mx': mx, 'NA': NA, 'K': int(g['K'].iloc[0]), 'type': g['type'].iloc[0]}
