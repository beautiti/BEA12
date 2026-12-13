#!/usr/bin/env python3
"""M0.1-M0.2: extract the S11 sequences and cross-check against investigation 1 (sources.json).
Usage: python3 -I i2_data.py <xlsx> <sources.json> <out_dir>"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from xcommon import load, colex, G_np, S_np, mean, var, fstr, d50, dsqrt
import numpy as np

xlsx, srcp, od = sys.argv[1:4]
rows, chron, s11, w328 = load(xlsx)
X = np.array([r["x"] for r in s11], dtype=np.int64); A = [r["abc"] for r in s11]
rk = [colex(x) for x in X.tolist()]; z = [7 * r + a - 1 for r, a in zip(rk, A)]
G = G_np(X).tolist(); S = S_np(X).tolist()
seq = dict(t=list(range(len(s11))), date=[str(r["date"]) for r in s11], id=[r["id"] for r in s11], x=X.tolist(), Abc=A,
           rank=rk, z=z, S=S, G=G)
json.dump(seq, open(os.path.join(od, "seq.json"), "w"))
json.dump(S[:874], open(os.path.join(od, "S_train.json"), "w"))
src = json.load(open(srcp)); V = lambda k: src[k]["value"]
out = {}
def put(k, v): out[k] = v; print(f"{k} = {v}")
n = len(z); put("M0.1_n_records", n); put("M0.1_t_range", [0, n - 1])
put("M0.1_train_records_t", [0, 873]); put("M0.1_test_records_t", [874, n - 1])
put("M0.1_train_count", 874); put("M0.1_test_count", n - 874)
put("M0.1_order1_train_pairs", 873); put("M0.1_order1_test_pairs", n - 874)
put("M0.1_order2_train_triples", 872); put("M0.1_order2_test_triples", n - 874)
put("M0.1_next_record_index", n); put("M0.1_next_record_ordinal", n + 1)
dz = [b - a for a, b in zip(z, z[1:])]
checks = {
 "z_first_last": [z[0], z[-1]] == V("S11_z_first_last"),
 "n": n == V("n_S11"),
 "mean_dz": fstr(mean(dz)) == V("S11_mean_dz"),
 "var1_dz": fstr(var(dz, 1)) == V("S11_var1_dz"),
 "min_max_dz": [min(dz), max(dz)] == [V("S11_min_dz"), V("S11_max_dz")],
 "distinct_z": len(set(z)) == V("S11_distinct_z"),
 "first_row": [X[0].tolist(), G[0], S[0]] == [V("F3.4_first_row")["x"], V("F3.4_first_row")["G"], V("F3.4_first_row")["S"]],
}
put("M0.2_crosscheck_with_investigation1", checks); put("M0.2_all_equal", all(checks.values()))
json.dump(out, open(os.path.join(od, "m0.json"), "w"), ensure_ascii=False, indent=1)
