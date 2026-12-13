#!/usr/bin/env python3
"""Protocol stage 8: validation. For every test family a known deterministic rule is planted into the real S11 records,
on the same days T, holding on 100/75/50/25/10 % of the eligible days. The unchanged stage script is run on the planted
data (environment T_PLANT) and the result is stored. Detection (raw gain above the global selection cost AND the rule
found = the rule planted) is decided in t_aggregate.py.
Usage: python3 -I t_validate.py <results_dir> [job ...]"""
import sys, os, json, subprocess, random, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
from concurrent.futures import ThreadPoolExecutor

R = sys.argv[1]; only = sys.argv[2:]; VD = os.path.join(R, "validation"); os.makedirs(VD, exist_ok=True)
base = load("S11"); d0 = base["d"]; n = base["n"]; slot = d0 % 7; c1 = d0 - d0[0]
QS = (100, 75, 50, 25, 10)
pos_of = {int(x): i for i, x in enumerate(d0.tolist())}

def unrank(z):
    out = []
    for k in range(6, 0, -1):
        m = k - 1
        while comb(m + 1, k) <= z: m += 1
        out.append(m + 1); z -= comb(m, k)
    return sorted(out)
def with_member(x, v, rng):
    x = list(x)
    if v in x: return x
    x[rng.randrange(6)] = v; return sorted(x)
def without_member(x, v, rng):
    x = list(x)
    if v not in x: return x
    free = [u for u in range(1, 38) if u not in x]; x[x.index(v)] = rng.choice(free); return sorted(x)
def set_x1(x, u1, rng):
    """smallest number becomes u1 (1..32); the other five are kept if larger, otherwise refilled above u1"""
    rest = [u for u in x if u > u1]
    pool = [u for u in range(u1 + 1, 38) if u not in rest]
    while len(rest) < 5: rest.append(pool.pop(rng.randrange(len(pool))))
    rest = sorted(rest)[:5]; return [u1] + rest
def share_k(x_prev, x, k, rng):
    keep = rng.sample(sorted(x_prev), k); others = [u for u in range(1, 38) if u not in x_prev]
    return sorted(keep + rng.sample(others, 6 - k))
def g_act(x, a, b): return sorted(((a * (u - 1) + b) % 37) + 1 for u in x)

def plant(job, q, seed=12345):
    rng = random.Random(seed * 1000 + q); X = [list(map(int, x)) for x in base["X"].tolist()]; A = base["Abc"].tolist()
    def chosen(elig):
        elig = list(elig); k = round(q / 100 * len(elig)); return set(rng.sample(elig, k))
    tab = lambda m, vals: {i: rng.choice(vals) for i in range(m)}
    if job == "P_periodic_c1":                                     # Abc = f(day mod 53)
        f = tab(53, range(1, 8)); S = chosen(range(n))
        for t in S: A[t] = f[int(c1[t] % 53)]
    elif job == "P_periodic_c2":                                   # x1 = f(event index mod 29)
        f = tab(29, range(1, 33)); S = chosen(range(n))
        for t in S: X[t] = set_x1(X[t], f[t % 29], rng)
    elif job == "P_periodic_c3":                                   # 7 in x  <=> f(week mod 5, slot)
        w = d0 // 7 - d0[0] // 7; f = {(i, s): rng.random() < 0.5 for i in range(5) for s in range(7)}; S = chosen(range(n))
        for t in S: X[t] = with_member(X[t], 7, rng) if f[(int(w[t] % 5), int(slot[t]))] else without_member(X[t], 7, rng)
    elif job == "P_poly_c1":                                       # Abc - 1 = 3 d + 5 (mod 7)
        S = chosen(range(n))
        for t in S: A[t] = (3 * int(c1[t]) + 5) % 7 + 1
    elif job == "P_toeplitz_c1":                                   # Abc constant on day classes 0 and 5 mod 11
        S = chosen([t for t in range(n) if c1[t] % 11 in (0, 5)])
        for t in S: A[t] = 3 if c1[t] % 11 == 0 else 6
    elif job == "P_rotation_c4":                                   # 7 in x <=> frac(1234 d / 5003) < 1/2
        S = chosen(range(n))
        for t in S: X[t] = with_member(X[t], 7, rng) if (1234 * int(c1[t])) % 5003 < 5003 / 2 else without_member(X[t], 7, rng)
    elif job == "P_automatic_c2":                                  # 7 in x <=> Thue-Morse(event index)
        S = chosen(range(n))
        for t in S: X[t] = with_member(X[t], 7, rng) if bin(t).count("1") % 2 else without_member(X[t], 7, rng)
    elif job == "P_mealy":                                         # 7 in x from a 2-state machine read by the slot class
        cls = {2: 0, 4: 1, 6: 2}; dl = {(0, 0): 1, (0, 1): 0, (0, 2): 1, (0, 3): 0, (1, 0): 0, (1, 1): 1, (1, 2): 1, (1, 3): 0}
        out = {(0, 0): 1, (0, 1): 0, (0, 2): 0, (0, 3): 1, (1, 0): 0, (1, 1): 1, (1, 2): 1, (1, 3): 0}
        S = chosen(range(n)); st = 0
        for t in range(n):
            i = cls.get(int(slot[t]), 3)
            if t in S: X[t] = with_member(X[t], 7, rng) if out[(st, i)] else without_member(X[t], 7, rng)
            st = dl[(st, i)]
    elif job == "P_calendar_c5":                                   # Abc = f(month)
        f = tab(13, range(1, 8)); S = chosen(range(n))
        for t in S: A[t] = f[base["dates"][t].month]
    elif job == "P_regimes":                                       # from 2017-03-19 Abc in {1,2,3} only
        b0 = int(np.searchsorted(d0, datetime.date(2017, 3, 19).toordinal())); S = chosen(range(b0, n))
        for t in S: A[t] = rng.choice((1, 2, 3))
    elif job == "P_h7_share":                                      # x(d) shares 4 numbers with x(d-7)
        S = chosen([t for t in range(n) if int(d0[t]) - 7 in pos_of])
        for t in sorted(S): X[t] = share_k(X[pos_of[int(d0[t]) - 7]], X[t], 4, rng)
    elif job == "P_h3_abc":                                        # Abc(d) = f(Abc(d-3))
        f = tab(8, range(1, 8)); S = chosen([t for t in range(n) if int(d0[t]) - 3 in pos_of])
        for t in sorted(S): A[t] = f[A[pos_of[int(d0[t]) - 3]]]
    elif job == "P_h3_agl":                                        # x(d) = g . x(d-3), g = (a,b) = (5,11)
        S = chosen([t for t in range(n) if int(d0[t]) - 3 in pos_of])
        for t in sorted(S): X[t] = g_act(X[pos_of[int(d0[t]) - 3]], 5, 11)
    elif job == "P_skew_abc":                                      # Abc(next) = f(Abc(prev), slot(next))
        f = {(a, s): rng.randrange(1, 8) for a in range(1, 8) for s in range(7)}; S = chosen(range(1, n))
        for t in sorted(S): A[t] = f[(A[t - 1], int(slot[t]))]
    elif job == "P_memory2_x1":                                    # x1(next) = f(x1(prev), x1(prev2))
        f = {(a, b): rng.randrange(1, 33) for a in range(1, 38) for b in range(1, 38)}; S = chosen(range(2, n))
        for t in sorted(S): X[t] = set_x1(X[t], f[(X[t - 1][0], X[t - 2][0])], rng)
    elif job == "P_tent_z":                                        # z(next) = tent(z(prev)) on the colex index
        M = comb(37, 6); S = chosen(range(1, n))
        for t in sorted(S):
            z = colex(X[t - 1]); z2 = 2 * z if z < M // 2 else 2 * (M - 1 - z); X[t] = unrank(min(z2, M - 1))
    elif job == "P_forbidden_11_b7":                               # 7 never appears in two consecutive records
        S = chosen(range(1, n))
        for t in sorted(S):
            if 7 in X[t - 1]: X[t] = without_member(X[t], 7, rng)
    elif job == "P_step_agl":                                      # Sat->Tue steps: x(next) = g . x(prev), g = (5,11)
        S = chosen([t for t in range(1, n) if slot[t - 1] == 6 and slot[t] == 2])
        for t in sorted(S): X[t] = g_act(X[t - 1], 5, 11)
    elif job == "P_ca_shift":                                      # b(next)(v) = b(prev)(v-1), circular
        S = chosen(range(1, n))
        for t in sorted(S): X[t] = g_act(X[t - 1], 1, 1)
    elif job == "P_fca_thu7":                                      # slot = Thursday  ->  7 in x
        S = chosen([t for t in range(n) if slot[t] == 4])
        for t in S: X[t] = with_member(X[t], 7, rng)
    elif job == "P_lattice_windows":                               # inside chosen windows of 12, time follows the lattice rank
        wins = list(range(0, n - 11, 12)); S = chosen(wins)
        for s in S:
            idx = list(range(s, s + 12)); xs = sorted([X[t] for t in idx], key=lambda x: (sum(x), x))
            for t, x in zip(idx, xs): X[t] = x
    elif job == "P_same_week_share":                               # the later record of a week shares 3 numbers with the earlier one
        w = d0 // 7; S = chosen([t for t in range(1, n) if w[t] == w[t - 1]])
        for t in sorted(S): X[t] = share_k(X[t - 1], X[t], 3, rng)
    return dict(dates=[str(x) for x in base["dates"]], X=X, Abc=A)

# job -> (script, args, sections/projections, where to read the result, the planted rule)
JOBS = {
    "P_periodic_c1": ("t_stage2.py", ["Abc"], None, ("S2", "Abc", "2.2_periodic_c1"), "p53"),
    "P_periodic_c2": ("t_stage2.py", ["x1"], None, ("S2", "x1", "2.2_periodic_c2"), "p29"),
    "P_periodic_c3": ("t_stage2.py", ["b7"], None, ("S2", "b7", "2.2_periodic_c3"), "weekmod5_slot"),
    "P_poly_c1": ("t_stage2.py", ["Abc"], None, ("S2", "Abc", "2.3_poly_c1"), "mod7_deg1"),
    "P_toeplitz_c1": ("t_stage2.py", ["Abc"], None, ("S2", "Abc", "2.5_toeplitz_c1"), "p11"),
    "P_rotation_c4": ("t_stage2.py", ["b7"], None, ("S2", "b7", "2.6_rotation_c4"), "rot1234/5003_K2"),
    "P_automatic_c2": ("t_stage2.py", ["b7"], None, ("S2", "b7", "2.7_automatic_c2"), "base_2"),
    "P_mealy": ("t_stage2.py", ["b7"], None, ("S2", "b7", "2.8_mealy"), "2states_input_slot"),
    "P_calendar_c5": ("t_stage2.py", ["Abc"], None, ("S2", "Abc", "2.9_calendar_c5"), "month"),
    "P_regimes": ("t_stage2.py", ["Abc"], None, ("S2", "Abc", "2.10_regimes"), "weekly_pattern_segments"),
    "P_h7_share": ("t_stage3.py", [], "3.1", ("S31", "johnson_intersection"), 7),
    "P_h3_abc": ("t_stage3.py", [], "3.2", ("S32", "Abc"), 3),
    "P_h3_agl": ("t_stage3.py", [], "3.3", ("S33",), (5, 11, 3)),
    "P_skew_abc": ("t_stage3.py", [], "3.5", ("S35", "Abc"), ("memory1_x_slot", "memory1_x_slotpair")),
    "P_memory2_x1": ("t_stage3.py", [], "3.5", ("S35", "x1"), ("memory2",)),
    "P_tent_z": ("t_stage45.py", [], "4.1", ("S41",), None),
    "P_forbidden_11_b7": ("t_stage45.py", [], "4.2", ("S42", "b7", "k2"), None),
    "P_step_agl": ("t_stage45.py", [], "5.1", ("S51", "Sat->Tue"), (5, 11)),
    "P_ca_shift": ("t_stage45.py", [], "5.2", ("S52", "r1_circular_autonomous"), None),
    "P_fca_thu7": ("t_stage67.py", [], "6.1", ("S61",), (["slot=Thu"], "7 in x")),
    "P_lattice_windows": ("t_stage67.py", [], "6.2", ("S62",), None),
    "P_same_week_share": ("t_stage67.py", [], "7.1", ("S71",), None),
}

def extract(job, js):
    kind = JOBS[job][3]; planted = JOBS[job][4]
    if kind[0] == "S2":
        r = js["S2_projections"][kind[1]]["classes"][kind[2]]
        return dict(raw_gain=r["raw_gain"], rule_found=r["rule"], rule_matches=(r["rule"] == planted), is_upper_bound=r.get("is_upper_bound", False))
    if kind[0] == "S31":
        r = js["S3_1_by_difference"][kind[1]]; return dict(raw_gain=r["best_raw_gain"], rule_found=r["best_h"], rule_matches=r["best_h"] == planted)
    if kind[0] == "S32":
        r = js["S3_2_by_projection"][kind[1]]; return dict(raw_gain=r["best_raw_gain"], rule_found=r["best_h"], rule_matches=r["best_h"] == planted)
    if kind[0] == "S33":
        r = js["S3_3_autonomous_laws"]["AGL_1_37_actions"]; f = (r["best_a"], r["best_b"], r["best_h"])
        hits = [x["h"] for x in js["S3_3_autonomous_laws"]["b_GF2"]["hits"]]
        return dict(raw_gain=r["best_raw_gain"], rule_found=list(f), rule_matches=f == planted, b_GF2_consistent_at_h3=(3 in hits))
    if kind[0] == "S35":
        r = js["S3_5_6_skew_and_hidden_state"][kind[1]]
        return dict(raw_gain=r["best_raw_gain"], rule_found=r["best_context"], rule_matches=r["best_context"] in planted)
    if kind[0] == "S41":
        best = max(((v["raw_gain"], s, k) for s, ks in js["S4_1_ordinal_patterns"].items() for k, v in ks.items()), key=lambda t: t[0])
        return dict(raw_gain=best[0], rule_found=f"{best[1]} {best[2]}", rule_matches=best[1].startswith("z_event"))
    if kind[0] == "S42":
        r = js["S4_2_forbidden_words"][kind[1]][kind[2]]; return dict(raw_gain=r["raw_gain"], rule_found="b7 k2", rule_matches=True)
    if kind[0] == "S51":
        r = js["S5_1_group_actions"][kind[1]]; return dict(raw_gain=r["raw_gain"], rule_found=[r["a"], r["b"]], rule_matches=(r["a"], r["b"]) == planted)
    if kind[0] == "S52":
        r = js["S5_2_cellular_automata"][kind[1]]; return dict(raw_gain=r["raw_gain"], rule_found=kind[1], rule_matches=True)
    if kind[0] == "S61":
        top = js["S6_1_top_implications"][0] if js["S6_1_top_implications"] else None
        if top is None: return dict(raw_gain=0.0, rule_found=None, rule_matches=False)
        return dict(raw_gain=top["raw_gain"], rule_found=[top["premise"], top["conclusion"]], rule_matches=(top["premise"] == planted[0] and top["conclusion"] == planted[1]))
    if kind[0] == "S62":
        return dict(min_log2_share=float(js["S6_2_min_log2_share_any_tail"]), log2_tails=float(js["S6_2_log2_number_of_tails"]),
                    raw_gain=-float(js["S6_2_min_log2_share_any_tail"]) - float(js["S6_2_log2_number_of_tails"]), rule_found="window tail", rule_matches=True)
    if kind[0] == "S71":
        r = js["S7_1_same_week"]["all_same_week_pairs"]; return dict(raw_gain=r["raw_gain"], rule_found="same week", rule_matches=True)

def run(job, q):
    tag = f"{job}_q{q:03d}"; pj = os.path.join(VD, tag + "_data.json"); oj = os.path.join(VD, tag + "_result.json")
    json.dump(plant(job, q), open(pj, "w"))
    script, args, sec, _, _ = JOBS[job]; env = dict(os.environ, T_PLANT=pj, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    if sec: env["T_SECTIONS"] = sec
    here = os.path.dirname(os.path.abspath(__file__)); s01 = os.path.join(R, "S11_stage01.json")
    if script == "t_stage2.py": cmd = [sys.executable, "-I", os.path.join(here, script), "S11", s01, oj] + args
    elif script == "t_stage3.py": cmd = [sys.executable, "-I", os.path.join(here, script), "S11", s01, oj, os.devnull]
    elif script == "t_stage45.py": cmd = [sys.executable, "-I", os.path.join(here, script), "S11", oj]
    else: cmd = [sys.executable, "-I", os.path.join(here, script), "S11", s01, oj]
    p = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if p.returncode != 0: return tag, dict(error=p.stderr[-2000:])
    r = extract(job, json.load(open(oj))); os.remove(pj)
    return tag, dict(job=job, percent_of_days=q, **r)

if __name__ == "__main__":
    jobs = [(j, q) for j in JOBS if not only or j in only for q in QS]
    res = {}
    resf = os.path.join(R, "S11_validation.json")
    if os.path.exists(resf): res = json.load(open(resf))
    with ThreadPoolExecutor(4) as ex:
        for tag, r in ex.map(lambda a: run(*a), jobs):
            res[tag] = r; print(tag, {k: v for k, v in r.items() if k != "error"} if "error" not in r else r["error"][-300:], flush=True)
            save(resf, res)
