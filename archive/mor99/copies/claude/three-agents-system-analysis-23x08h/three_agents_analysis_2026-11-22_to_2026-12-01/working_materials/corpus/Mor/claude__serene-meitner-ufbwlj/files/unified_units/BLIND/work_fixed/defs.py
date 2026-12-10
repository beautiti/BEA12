"""Definition checks: z colex, spaces D/S, D_bounded, modular invariant, edge, nominal, cls, regimes."""
import sys, json, itertools
import numpy as np
sys.path.insert(0, '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work_fixed')
from common import *

R = load()
classify(R)
T = transitions(R)
out = {}
# 1 colex z
bad = [r['n'] for r in R if zval(r['x'], r['C']) != r['z']]
assert all(1 <= r['C'] <= 7 for r in R)
out['z_colex_mismatches'] = len(bad)
assert not bad
# lex order would differ: sanity (we never use it)
# 5 modular invariant
out['mod7_invariant_violations'] = sum(1 for t in range(NTR) if ((R[t+1]['C'] - R[t]['C']) - (R[t+1]['z'] - R[t]['z'])) % 7)
assert out['mod7_invariant_violations'] == 0
# 6 edge
out['edge_records'] = sum(1 for t in range(NTR) if R[t+1]['C'] in R[t+1]['x'])
# 7 nominal
out['nominal'] = sum(tr['nominal'] for tr in T)
# 8 cls
from collections import Counter
out['cls_records'] = dict(Counter(r['cls'] for r in R))
# 9 regimes
out['regimes'] = dict(Counter(tr['regime'] for tr in T))
out['cls_transitions'] = dict(Counter(str(tr['cls']) for tr in T))
out['train'] = sum(tr['train'] for tr in T); out['test'] = NTR - out['train']
out['dC0'] = sum(1 for t in range(NTR) if R[t+1]['C'] == R[t]['C'])

# 2/4 spaces via numpy
combs = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)
nC = len(combs)
assert nC == comb(37, 6)
# colex rank of each comb (for index sanity)
rk = sum(np.array([comb(v - 1, k + 1) for v in range(1, 38)], dtype=np.int64)[combs[:, k] - 1] for k in range(6))
assert len(np.unique(rk)) == nC and rk.min() == 0 and rk.max() == nC - 1
out['D_size'] = 7 * nC
Q, W, E, Rr, Tt, Y = [combs[:, i] for i in range(6)]
cellok = ((Q >= 1) & (Q <= 24) & (W >= 2) & (W <= 32) & (E >= 3) & (E <= 34) & (Rr >= 4) & (Rr <= 35) &
          (Tt >= 7) & (Tt <= 36) & (Y >= 11) & (Y <= 37) & ~np.isin(W, [29, 30, 31]) & (Tt != 8) & ~np.isin(Y, [12, 14]))
keys_all = []
keys_b = []
nb = 0
for C in range(1, 8):
    y = np.concatenate([combs, np.full((nC, 1), C, dtype=np.int16)], axis=1)
    y.sort(axis=1)
    key = np.zeros(nC, dtype=np.int64)
    for i in range(7):
        key = key * 38 + y[:, i]
    keys_all.append(key)
    msk = cellok & (Rr >= C)
    nb += int(msk.sum())
    keys_b.append(key[msk])
out['S_size'] = int(len(np.unique(np.concatenate(keys_all))))
out['D_bounded_size'] = nb
out['S_bounded_image'] = int(len(np.unique(np.concatenate(keys_b))))
expected = dict(edge_records=294, nominal=1283, D_size=16273488, S_size=10898616, D_bounded_size=16211398,
                S_bounded_image=10855528, dC0=232, cls_records={'regular': 1517, 'added': 144, 'replaced': 88},
                regimes={'TUE': 760, 'SAT': 756, 'SHIFTED_OTHER': 232})
out['expected'] = expected
out['mismatches'] = {k: [out[k], v] for k, v in expected.items() if out[k] != v}
print(json.dumps(out, indent=1, default=str))
json.dump(out, open(WORK + 'defs.json', 'w'), indent=1, default=str)
