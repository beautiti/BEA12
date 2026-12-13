#!/usr/bin/env python3
"""Step 1: extract S11 from the raw file; optional cross-check against investigation 2's seq.json.
Usage: python3 -I i3_data.py <xlsx> <out_dir> [<inv2 seq.json>]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i3_lib import *
xlsx, od = sys.argv[1], sys.argv[2]
rows, s11 = load_s11(xlsx)
X = [r["x"] for r in s11]; A = [r["abc"] for r in s11]; D = [str(r["date"]) for r in s11]; I = [r["id"] for r in s11]
out = {}
def put(k, v): out[k] = v; print(f"{k} = {v}")
put("D1_file_records", len(rows)); put("D1_s11_records", len(s11)); put("D1_s11_first_last_date", [D[0], D[-1]])
put("D1_s11_rows_not_strictly_increasing", sum(1 for x in X if not all(x[k] < x[k + 1] for k in range(5))))
put("D1_s11_values_in_1_37", all(1 <= v <= 37 for x in X for v in x))
put("D1_s11_abc_values", sorted(set(A)))
put("D1_s11_distinct_x", len(set(map(tuple, X)))); put("D1_s11_distinct_x_abc", len(set((tuple(x), a) for x, a in zip(X, A))))
if len(sys.argv) > 3:
    q = json.load(open(sys.argv[3]))
    put("D1_crosscheck_inv2_seq_equal", q["x"] == X and q["Abc"] == A and q["date"] == D and q["id"] == I)
json.dump(dict(id=I, date=D, x=X, Abc=A), open(os.path.join(od, "s11.json"), "w"))
save(os.path.join(od, "data.json"), out)
