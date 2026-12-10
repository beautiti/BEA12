#!/usr/bin/env python3
"""Data-generation side of plant A (not the detector): recompute the T3 records of the affected steps on the
planted history and merge them into a copy of the real T3 checkpoint -> T3_checkpoint_plantA.jsonl."""
import sys, os, json, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import T3_rules as T
from common import load_records, mvec
P = load_records("planted_A.json")
for i, r in enumerate(P):
    T.M[i] = mvec(r["x"], r["C"]); T.z[i] = r["z"]; T.rk[i] = r["rank"]; T.mask[i] = sum(1 << (v - 1) for v in r["x"])
aff = json.load(open("sealed/plant_A.json"))["affected"]
real = {json.loads(l)[0]: l for l in open("T3_checkpoint.jsonl", encoding="utf-8")}
with mp.get_context("fork").Pool(4) as pool:
    new = {r[0]: json.dumps(list(r)) + "\n" for r in pool.imap_unordered(T.one, aff, chunksize=1)}
with open("T3_checkpoint_plantA.jsonl", "w", encoding="utf-8") as fh:
    for t in sorted(real): fh.write(new.get(t, real[t]))
print(f"recomputed {len(new)} steps; merged checkpoint written")
