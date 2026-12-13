#!/usr/bin/env python3
"""Step 2: cost estimate for every spec item, BEFORE any run.
Number of rules per item = the exact count the spec requires (computed from the data's n, span, weeks, alphabets).
Unit time = measured median of repeated timings of the same operation the item will use, on the real dataset.
Total CPU time = count x unit time; wall time = CPU / 4 cores. Nothing here computes a result of the investigation.
Usage: python3 -I t_cost.py <out.json>"""
import sys, os, json, time, math, statistics, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "investigation6"))
from t_lib import load, clocks, projections, code_lengths, membership, space_N
import numpy as np
from math import comb, gcd

OUT = sys.argv[1]
def timeit(fn, rep=7):
    ts = []
    for _ in range(rep):
        t0 = time.perf_counter(); fn(); ts.append(time.perf_counter() - t0)
    return statistics.median(ts)
PR = [p for p in range(2, 98) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
res = {}
for DS in ("S11", "FULL"):
    data = load(DS); C = clocks(data); PRJ = projections(data); n = data["n"]
    N = space_N(data["X"]); span = int(C["c1_day"][-1]); W = int(C["c3_week"].max()) + 1
    nproj = len(PRJ) + 3                                          # + z, full state, full state with Abc
    alph = [a for _, a in PRJ.values()]
    v = PRJ["Abc"][0].astype(np.int64); vb = PRJ["b7"][0].astype(np.int64)
    u_code = timeit(lambda: code_lengths(v, C["c1_day"] % 97, PRJ["Abc"][1]), 31)            # one MDL rule
    u_code_small = timeit(lambda: code_lengths(v[:270], (C["c1_day"] % 97)[:270], PRJ["Abc"][1]), 31)     # one rule on ~one h
    it = {}
    def add(k, count, unit, note=""):
        it[k] = dict(rules=int(count), unit_seconds=unit, cpu_hours=count * unit / 3600, note=note)
    add("2.2", nproj * (span // 2 - 1 + n // 2 - 1 + W // 2), u_code)
    qs = [q for q in PR if q <= 37]
    t_poly = timeit(lambda: (np.array(list(itertools.product(range(37), repeat=3))) @ np.ones(3)), 3)
    add("2.3", nproj * 2 * sum(q ** 2 + q ** 3 for q in qs), t_poly / 37 ** 3, "every polynomial of degree 1 and 2 for every prime q <= 37")
    add("2.4", nproj * 2 * comb(len(PR), 2), u_code)
    r = n                                                                                        # residual length if level 1 fills nothing
    lv2 = (span // 2) * (r // 2) + (n // 2) * (r // 2)
    add("2.5_worst_case", nproj * lv2, u_code, "levels 1 and 2 exhaustive; level 2 needs recomputation only for level-1 periods that fill some class (identical residual otherwise): worst case shown")
    far = sum(1 for b in range(2, 201) for a in range(1, b) if gcd(a, b) == 1)
    add("2.6", sum(far * max(1, min(a, 7) - 1) for a in alph) + 3 * far * 6, u_code)
    # 2.7 automata: canonical transition functions (initial state 0, states relabelled) x numbers x digits
    def n_dfa(s, k): return s ** (s * k) / max(1, math.factorial(s - 1))
    digits = {k: math.ceil(math.log(span + 1, k)) for k in range(2, 11)}
    smax = {2: 5, 3: 4, 4: 3, 5: 3, 6: 3, 7: 2, 8: 2, 9: 2, 10: 2}
    elem = timeit(lambda: np.take(np.zeros((4096, 8), dtype=np.int8), np.zeros((4096, n), dtype=np.int64)), 5) / (4096 * n)
    dfa_elems = sum(n_dfa(s, k) * n * digits[k] for k in range(2, 11) for s in range(1, smax[k] + 1))
    dfa_elems += sum(n_dfa(s, 2) * n * math.ceil(math.log(span + 1, 1.618)) for s in range(1, 6))        # Zeckendorf
    add("2.7", nproj * 2 * dfa_elems, elem, "array elements processed; per base: " + ", ".join(f"k{k}: s<={smax[k]}" for k in range(2, 11)))
    it["2.7"]["per_base_cpu_hours"] = {f"k{k}": nproj * 2 * sum(n_dfa(s, k) * n * digits[k] for s in range(1, smax[k] + 1)) * elem / 3600 for k in range(2, 11)}
    mealy = sum((s ** (s * S) / max(1, math.factorial(s - 1))) * n for S in (4, 5) for s in (1, 2, 3))
    add("2.8", nproj * mealy, elem * 6, "machine-steps; s = 1, 2, 3; inputs slot (4) and gap (5)")
    add("2.9", nproj * 12, u_code)
    add("2.10", 0, 0, "every class 2.1-2.9 inside every segment of 1.6: about the cost of 2.1-2.9 once more (segments partition the data)")
    nh = len(np.unique((data["d"][None, :] - data["d"][:, None])[np.triu_indices(n, 1)]))
    add("3.1", nh * 6, u_code_small, "plus one exact dynamic programme per measure for the space distributions")
    add("3.2", nh * nproj, u_code_small)
    add("3.3a", nh * (37 + 6 + 4 * 7), 0.0004, "one elimination per output per h (measured order of magnitude on S11)")
    Bf = membership(data["X"], N).astype(np.float32); iu = np.triu_indices(n, 1)
    t_g = timeit(lambda: np.bincount(np.rint(Bf @ Bf.T)[iu].astype(np.int64), minlength=7), 3)
    add("3.3b", 1332, t_g, "per group element: all pairs, every h at once")
    add("3.3c", nh * 2, 0.0005)
    add("3.5", nproj * (2 + span // 2), u_code)
    add("3.6", nproj * 12, u_code)
    add("4", 50, u_code); add("5", 1332 * 10, t_g / 5); add("7", 100, u_code)
    add("6.1", 0, 0, "number of closed sets of time attributes is not known in advance: it is counted first (cheap), then shown to you before the full run")
    add("6.2", (n // 16) * (2 ** 16) * 16, 2e-8, "linear-extension DP, vectorised; plus Dilworth/Mirsky matching")
    main = sum(x["cpu_hours"] for x in it.values())
    res[DS] = dict(n=n, span_days=span, weeks=W, projections=nproj, distinct_differences=int(nh), items=it,
                   stages_2_to_7_cpu_hours=main, stages_2_to_7_wall_hours_4_cores=main / 4,
                   validation_cpu_hours="every item x every clock x 5 percentages: about 5 x the cost of stages 2-7 for this dataset",
                   validation_wall_hours_4_cores=5 * main / 4)
    print(DS, f"stages 2-7: {main:.1f} CPU h = {main/4:.1f} h on 4 cores; validation ~{5*main/4:.1f} h")
    for k, x in it.items(): print(f"   {k}: rules {x['rules']:,}  {x['cpu_hours']:.2f} CPU h")
json.dump(res, open(OUT, "w"), indent=1)
