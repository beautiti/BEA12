"""11: directional and distance relations by Δn = k (k = 1..30) and by Δt = t_{n+k} - t_n over the same pairs:
cos(v_n, v_{n+k}) and D_1 = mean ||m_{n+k} - m_n||_1 (exact fractions for D_1). Descriptive. Output: 11_lags.json"""
import csv, json, os, collections
from fractions import Fraction as Fr
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv"))))
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R]); t = np.array([int(r["t"]) for r in R]); N = len(m)
v = np.diff(m, axis=0); nv = np.sqrt((v * v).sum(1)); K = min(30, N - 2)
byk = {}; s_dt = collections.defaultdict(int); c_dt = collections.defaultdict(int); cs_dt = collections.defaultdict(float); cc_dt = collections.defaultdict(int)
for k in range(1, K + 1):
    d1 = np.abs(m[k:] - m[:-k]).sum(1); cos = (v[:-k] * v[k:]).sum(1) / (nv[:-k] * nv[k:])
    byk[str(k)] = dict(n_pairs=int(len(d1)), D1=str(Fr(int(d1.sum()), len(d1))), mean_cos=float(cos.mean()))
    for n in range(N - k):
        dt = int(t[n + k] - t[n]); s_dt[dt] += int(d1[n]); c_dt[dt] += 1
        if n < N - 1 - k: cs_dt[dt] += float(cos[n]); cc_dt[dt] += 1
bydt = {str(dt): dict(n_pairs=c_dt[dt], D1=str(Fr(s_dt[dt], c_dt[dt])), n_step_pairs=cc_dt[dt],
                      mean_cos=(cs_dt[dt] / cc_dt[dt]) if cc_dt[dt] else None) for dt in sorted(c_dt)}
json.dump(dict(by_k=byk, by_dt=bydt), open(os.path.join(OUT, "11_lags.json"), "w"), indent=1)
print("11 done", len(bydt))
