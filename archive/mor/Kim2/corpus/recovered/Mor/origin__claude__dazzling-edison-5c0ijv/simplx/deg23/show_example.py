"""show_example - prints, for the first two S11 transitions, exactly what enters the deg23 computation:
raw row values (date, x, Abc) -> lattice point s -> state p=(s0..s5,C,w) -> one row of the design matrix -> target."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'decisions'))
from dlib import load_s11, arrays
from deg23_Q import design_int, monomials
import numpy as np
S = load_s11(); X, C, W, G = arrays(S)
V = np.concatenate([G[:, :6], C[:, None], W[:, None]], axis=1)
names = ['s0', 's1', 's2', 's3', 's4', 's5', 'C', 'w']
for t in range(2):
    d, x, a = S[t]; d2, x2, a2 = S[t + 1]
    print(f'--- transition t={t+1}: {d} -> {d2}')
    print('  raw source row: x =', sorted(x), ' Abc =', a, ' weekday(1=Sun) =', int(W[t]))
    print('  source lattice point s =', G[t].tolist(), ' sum =', int(G[t].sum()))
    print('  raw target row: x =', sorted(x2), ' Abc =', a2, ' weekday =', int(W[t + 1]))
    print('  target lattice point s =', G[t + 1].tolist(), ' sum =', int(G[t + 1].sum()))
    M2, mons = design_int(V[t:t + 1], 2)
    print('  design row (degree<=2, 45 monomials), first 12:',
          [('1' if m == () else '*'.join(names[j] for j in m)) + '=' + str(v) for m, v in zip(mons[:12], M2[0][:12])])
    print('  9 targets (s0..s6, C, w) of this row:', G[t + 1].tolist() + [int(C[t + 1]), int(W[t + 1])])
print('matrix shapes: degree 2 ->', (len(S) - 1, len(monomials(2))), '; degree 3 ->', (len(S) - 1, len(monomials(3))))
