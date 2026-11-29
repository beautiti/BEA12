#!/usr/bin/env python3
"""Does the id column carry information about the state in S11?  Empirical test, exact counts.
For each modulus q and each target derived from the state, is the target a function of id mod q
(contradiction test: same id residue, different target value)?  Also the same with (id mod q, C_prev)."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import csv
from common import load_records
R = load_records(); n = len(R)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "R1", "data", "stage2_colex_formal.csv")
idmap = {r["date"]: int(r["id"]) for r in csv.DictReader(open(src, encoding="utf-8")) if r["segment"] == "S11"}
ID = [idmap[r["date"]] for r in R]
print(f"id = {ID[0]} + n for all n: {all(ID[k] == ID[0] + k for k in range(n))}  -> every function of id is a function of n")
T = {"C": lambda i: R[i]["C"], "z mod 7 (=C-1)": lambda i: R[i]["z"] % 7, "x_1": lambda i: R[i]["x"][0],
     "x_6": lambda i: R[i]["x"][5], "sum x mod 7": lambda i: sum(R[i]["x"]) % 7, "z mod 37": lambda i: R[i]["z"] % 37}
print(f"\n{'target':16s} " + " ".join(f"q={q:<3d}" for q in (2, 3, 7, 11, 17, 37, 49)) + "   (contradictory residues / residues)")
for tn, tf in T.items():
    cells = []
    for q in (2, 3, 7, 11, 17, 37, 49):
        g = collections.defaultdict(set)
        for i in range(n): g[ID[i] % q].add(tf(i))
        cells.append(f"{sum(1 for v in g.values() if len(v) > 1)}/{len(g)}")
    print(f"{tn:16s} " + " ".join(f"{c:6s}" for c in cells))
print("\njoint counts (id mod 7 rows, C columns 1..7):")
J = collections.Counter((ID[i] % 7, R[i]["C"]) for i in range(n))
for a in range(7): print(f"  id mod 7 = {a}: {[J[(a, c)] for c in range(1, 8)]}")
