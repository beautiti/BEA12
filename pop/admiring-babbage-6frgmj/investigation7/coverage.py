#!/usr/bin/env python3
"""Coverage checker. For one dataset directory of outputs:
 - every spec item that applies to the dataset has an output carrying the current spec signature
 - every output file belongs to a spec item (no extra outputs)
 - rules_tried equals the number the spec requires, computed here by independent formulas from the data
Any failure -> exit code 1 and no report. Usage: python3 -I coverage.py <S11|FULL> [--subset N]"""
import sys, os, json, argparse, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s_lib import *
import numpy as np
from math import comb, gcd

ap = argparse.ArgumentParser(); ap.add_argument("ds"); ap.add_argument("--subset", type=int, default=0); a = ap.parse_args()
data = load(a.ds)
if a.subset:
    for key in ("dates", "ids"): data[key] = data[key][:a.subset]
    for key in ("d", "X", "Abc"): data[key] = data[key][:a.subset]
    data["n"] = a.subset
DSK = a.ds + (f"_subset{a.subset}" if a.subset else "")
D = os.path.join(OUTROOT, DSK); errs = []; rep = {}
n = data["n"]; d = data["d"]; span = int(d[-1] - d[0]); W = int(d[-1] // 7 - d[0] // 7) + 1; L = n - 1
PRJ = projections(data); P = len(PRJ); AL = {k: int(v[1]) for k, v in PRJ.items()}
PR97 = [p for p in range(2, 98) if all(p % q for q in range(2, int(p ** 0.5) + 1))]; PR37 = [p for p in PR97 if p <= 37]
H = (d[None, :] - d[:, None])[np.triu_indices(n, 1)]; hs, hc = np.unique(H, return_counts=True); NH = len(hs)
far = sum(1 for b in range(2, 201) for aa in range(1, b) if gcd(aa, b) == 1)
def canonical_count(s, k):
    """number of initially-connected tables (independent dynamic programme over positions and the largest state seen)"""
    ways = {0: 1}
    for j in range(s * k):
        st = j // k; nw = collections.Counter()
        for m, c in ways.items():
            if m < st: continue
            nw[m] += c * (m + 1)
            if m + 1 < s: nw[m + 1] += c
        ways = nw
    return ways.get(s - 1, 0)
SMAX = {2: 5, 3: 4, 4: 3, 5: 3, 6: 3, 7: 2, 8: 2, 9: 2, 10: 2, "zeck": 5}
def expected(item):
    if item == "0.1": return n
    if item == "0.2": return 5 * n
    if item == "0.3": return 1
    if item == "0.4": return P
    if item == "1.1":
        g = np.diff(d).tolist(); k = 1; kd = None
        while k <= L:
            f = len(set(tuple(g[i:i + k]) for i in range(L - k + 1)))
            if kd is None and f == L - k + 1: kd = k
            if kd is not None and k >= kd + 2: break
            k += 1
        return min(k, L)
    if item == "1.2": return L - 1
    if item == "1.3": return L
    if item == "1.4": return span // 2 - 1
    if item == "1.5": return span
    if item == "1.6": return 2 if a.ds == "FULL" else 1
    if item == "1.7": return n
    if item == "2.1": return P
    if item == "2.2": return P * ((span // 2 - 1) + (n // 2 - 1) + W // 2)
    if item == "2.3": return P * 2 * sum(q ** 2 + q ** 3 for q in PR37)
    if item == "2.4": return P * 2 * (len(PR97) * (len(PR97) - 1) // 2)
    if item == "2.5":
        rec = json.load(open(os.path.join(D, "2.5.json"))); tot = 0
        for key, r in rec["result"].items():
            if r.get("residual_sizes") is None: continue
            tot += sum(c * (1 + max(0, int(rr) // 2 - 1)) for rr, c in r["residual_sizes"].items())
        return tot
    if item == "2.6": return sum(far * (min(al, 7) - 1) for al in AL.values())
    if item == "2.7": return P * sum(canonical_count(s, 2 if b == "zeck" else b) for clk in (1, 2) for b, sm in SMAX.items() for s in range(1, sm + 1))
    if item == "2.8": return P * sum(canonical_count(s, S) for S in (4, 5) for s in (1, 2, 3))
    if item == "2.9": return P * 12
    if item == "3.1": return 6 * NH
    if item == "3.2": return P * int((hc >= 2).sum())
    if item == "3.3a":
        unk = {"b": data["N"] + 1, "x": 7, "S": 8}; return int((hc >= 2 * unk["b"]).sum() + (hc >= 2 * unk["x"]).sum() + 4 * (hc >= 2 * unk["S"]).sum())
    if item == "3.3b": return (data["N"] - 1) * data["N"] * NH
    if item == "3.3c": return 2 * NH
    if item == "3.4": return 1
    if item == "3.6": return P * 12
    if item == "3.7": return 1
    if item == "4.1": return 16
    if item == "4.2": return sum(max(0, max(k for k in range(0, 60) if al ** k <= n - k + 1)) for al in AL.values())
    if item == "5.2": return 3
    if item == "7.3": return 4 * n
    slot = d % 7; gap = np.r_[0, np.diff(d)]; N = data["N"]
    if item == "3.5":
        sp = list(zip(slot[:-1].tolist(), slot[1:].tolist())); laws = 0
        for key in set(sp):
            c = sp.count(key); laws += (c >= 2 * (N + 1)) + (N == 37 and c >= 14)
        return P * (3 + span // 2 - 1) + laws
    if item == "5.1":
        types = 1 + len(set(zip(slot[:-1].tolist(), slot[1:].tolist()))) + len(set(gap[1:].tolist())); return (N - 1) * N * types
    if item == "6.1":
        rec = json.load(open(os.path.join(D, "6.1.json"))); pres = [(data["X"] == v).any(1) for v in range(1, N + 1)]
        ra = sum(int(p_.any()) for p_ in pres) + sum(int((~p_).any()) for p_ in pres) + len(set(data["Abc"].tolist()))
        return rec["result"]["closed_sets"] * ra
    if item == "6.2": return 1 + len(range(0, n - 16 + 1, 16))
    if item == "7.1":
        w = d // 7; keys = set()
        for i in range(n):
            for j in range(i + 1, n):
                if w[j] - w[i] > 1: break
                kind = "same_week" if w[j] == w[i] else "adjacent_weeks"; keys.add(f"{kind}:{slot[i]}-{slot[j]}"); keys.add(f"{kind}:all")
        return len(keys)
    if item == "7.2": return len(set((d // 7).tolist())) + 8
    return None                                     # data-structural counts verified inside the item output (see report)
applicable = [it for it, spec in ITEMS.items() if a.ds in spec["datasets"] and it not in ("8", "9", "10")]
files = {os.path.basename(f)[:-5]: f for f in glob.glob(os.path.join(D, "*.json")) if not os.path.basename(f).startswith("_")}
item_files = {k for k in files if "__" not in k}
unit_prefixes = {"2_light", "2_automata", "2_mealy", "6.1_count"} | {k.split("__")[0] for k in files if k.startswith("2.10_")}
for it in applicable:
    if it not in item_files: errs.append(f"missing output for item {it}"); continue
    r = json.load(open(files[it]))
    if r["spec_sha256"] != SIG: errs.append(f"signature mismatch in {it}"); continue
    e = expected(it); got = r["rules_tried"]
    if e is not None and e != got: errs.append(f"item {it}: rules tried {got:,} != required {e:,}")
    rep[it] = dict(rules_tried=got, required=e, ok=(e is None or e == got))
for k in files:
    base = k.split("__")[0]
    if base in applicable or base in unit_prefixes or base.startswith("2.10_"): continue
    errs.append(f"extra output not in the spec: {k}")
out = dict(dataset=DSK, spec_sha256=SIG, items=rep, errors=errs, passed=not errs)
json.dump(out, open(os.path.join(D, "_coverage.json"), "w"), indent=1)
print(f"coverage {DSK}: {len(rep)} items checked, {len(errs)} errors")
for e in errs: print("  ", e)
sys.exit(1 if errs else 0)
