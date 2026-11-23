#!/usr/bin/env python3
"""Recompute pooled chronological lag autocorrelations (lags 1..20) on all 4,558 rows,
for Q..y, Abc and z = 7*rank_colex + (Abc-1) (the pooled 'z_index' of the full_4558 files).
Pearson autocorrelation as corr(x_t, x_{t+k}). Writes mapping/recompute/pooled_acf.json."""
import json, os
from math import comb
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
R = json.load(open(os.path.join(ROOT, 'mapping/reads/jspreadsheet.xlsx.records.json')))['records']
R.sort(key=lambda r: r['date'])
X = {c: np.array([sorted(r['x'])[i] for r in R], float) for i, c in enumerate('QWERTy')}
X['Abc'] = np.array([r['abc'] for r in R], float)
rank = np.array([sum(comb(v - 1, k + 1) for k, v in enumerate(sorted(r['x']))) for r in R], float)
X['z7'] = 7 * rank + X['Abc'] - 1
X['rank'] = rank
out = {}
for k, v in X.items():
    out[k] = {'mean': float(v.mean()), 'std0': float(v.std()), 'acf': [float(np.corrcoef(v[:-L], v[L:])[0, 1]) for L in range(1, 21)]}
t = np.arange(len(R), dtype=float)
out['time_corr'] = {k: float(np.corrcoef(t, v)[0, 1]) for k, v in X.items()}
json.dump(out, open(os.path.join(ROOT, 'mapping/recompute/pooled_acf.json'), 'w'), indent=1)
for k in ['Q','W','E','R','T','y','Abc','z7']:
    print(k, 'mean %.4f' % out[k]['mean'], 'acf1..3,20', [round(a, 4) for a in out[k]['acf'][:3]], round(out[k]['acf'][19], 4), 'time r %.4f' % out['time_corr'][k])
