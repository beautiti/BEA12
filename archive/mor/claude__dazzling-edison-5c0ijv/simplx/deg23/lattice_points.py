"""lattice_points - writes EVERY S11 state as it entered deg23_Q.py:
date | raw x (6 numbers) | Abc | lattice point s=(s0..s6) in Delta | point of D = (s0..s5, C, w) used as input.
Also prints per-coordinate ranges and the number of distinct lattice points."""
import sys, os, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'decisions'))
from dlib import load_s11, arrays
S = load_s11(); X, C, W, G = arrays(S)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outputs', 'lattice_points_S11.csv')
with open(out, 'w', newline='') as f:
    wr = csv.writer(f)
    wr.writerow(['t', 'date', 'x1', 'x2', 'x3', 'x4', 'x5', 'x6', 's0', 's1', 's2', 's3', 's4', 's5', 's6', 'sum_s', 'C', 'w(1=Sun..7=Sat)'])
    for t in range(len(S)):
        wr.writerow([t + 1, S[t][0]] + X[t].tolist() + G[t].tolist() + [int(G[t].sum()), int(C[t]), int(W[t])])
print('rows written:', len(S), '->', os.path.basename(out))
print('distinct lattice points s in Delta:', len({tuple(r) for r in G.tolist()}))
for j in range(7):
    print(f'  s{j}: min {int(G[:, j].min())}, max {int(G[:, j].max())}')
print(f'  C : min {int(C.min())}, max {int(C.max())};  w: min {int(W.min())}, max {int(W.max())}')
print('first 5 and last 2 rows:')
for t in list(range(5)) + [len(S) - 2, len(S) - 1]:
    print(f'  t={t+1} {S[t][0]}  x={X[t].tolist()}  s={G[t].tolist()}  C={int(C[t])}  w={int(W[t])}')
