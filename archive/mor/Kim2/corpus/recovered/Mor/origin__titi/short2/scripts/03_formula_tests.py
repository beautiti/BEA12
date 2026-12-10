#!/usr/bin/env python3
"""03: the requested formula templates tested on the raw file, per regime.

Each test binds the template's tokens ONLY to objects that the inputs define
(curated meaning_id given in BIND), and runs separately on every regime R1..R9
(regime rows from 02) using only transitions whose two rows lie in the same
regime.  Nothing is fitted: a template "holds on the data" iff the induced
relation is a function (0 conflicts).
Output: outputs/03_formula_tests.json, outputs/03_markov_<R>.tsv"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_rows, pdate, OUT

# Requested tests: every data token is bound to one of ITS OWN curated meanings
# (meaning_id of that exact token string in raw/curated_meanings.tsv).
# Function symbols (F, f, δ, Δ, g…) and index letters (t) are the template's own
# variables: the test is whether such a function exists on the data.
REQUESTED = {
 "Q_s_state": dict(atoms=["F01.a2", "F09.a2"], bind={"s": "s.state", "s'": "s.state", "σ": "sig.input", "δ": "del.automaton"},
                   object="s_n = (x_n, C_n); σ_n = (φ_n+1, h_n): קלט הזמן שבציטוט של sig.input (t_n+1, ודרכו φ, h)"),
 "Q_s_slack": dict(atoms=["F01.a2", "F09.a2"], bind={"s": "s.slack", "s'": "s.slack", "σ": "sig.input", "δ": "del.automaton"},
                   object="s_n = וקטור ה-slack של x_n (s_0 = x_1 − 1, …, s_6 = N_A − x_6); σ_n = (φ_n+1, h_n)"),
 "Q_y_x6": dict(atoms=["F11.a1"], bind={"y": "y.x6", "x": "x.chain"}, object="y = x_6 (עמודת y); x = (Q..y)"),
 "Q_y_sorted": dict(atoms=["F11.a1"], bind={"y": "y.sorted", "x": "x.chain"}, object="y = sort(x ∪ {C}); x = (Q..y)"),
}
# Not requested (section "לא התבקש"): bindings that use objects of OTHER strings
# (labels T, Z1, C, h …), not curated meanings of the requested tokens.
ADJACENT = {
 "A_x": dict(near=["F01.a1", "F12.a1"], object="x_n → x_n+1 בלי u (כמו ב-T4.noF: x_n+1 = F(x_n))"),
 "A_xCu": dict(near=["F01.a1", "F12.a1"], object="X_n = (x_n, C_n), u_n = (φ_n, Δ_n+1), כמו בציטוט של T.operator: X_n+1 = T(X_n, u_n)"),
 "A_phi_h": dict(near=["F04.a1"], object="Z1.law: φ_n+1 ≡ φ_n + h_n (mod 7). האם h_n mod 7 פונקציה של φ_n (φ לפי phi.sun0, ראשון = 0)"),
 "A_C_diff": dict(near=["F04.a1"], object="C (עמודת Abc), K_r (K.cmax): האם (C_n+1 − C_n) mod K_r פונקציה של C_n"),
 "A_C_dfa": dict(near=["F09.a2"], object="(C_n, φ_n+1) → C_n+1"),
 "A_C_dfa2": dict(near=["F09.a2"], object="(C_n, φ_n+1, h_n) → C_n+1"),
 "A_C_markov": dict(near=["F10.a2"], object="P(C_n+1 | C_n) אמפירי; הספירות ב-outputs/03_markov_<R>.tsv"),
}

def functional(pairs):
    succ = collections.defaultdict(set); cnt = collections.Counter()
    for a, b in pairs:
        succ[a].add(b); cnt[a] += 1
    rep = [a for a in cnt if cnt[a] > 1]
    conf = [a for a in succ if len(succ[a]) > 1]
    return dict(n_pairs=len(pairs), n_distinct_sources=len(succ), n_repeated_sources=len(rep), n_conflicting_sources=len(conf),
                is_function=len(conf) == 0, conflict_examples=[str(a) for a in sorted(conf, key=str)[:5]])

def main():
    rows = load_rows()
    reg = json.load(open(os.path.join(OUT, "02_regimes.json")))
    res = dict(requested=REQUESTED, adjacent=ADJACENT, per_regime={}, full={})
    phi = lambda d: (d.isoweekday() % 7)  # Sunday = 0 (phi.sun0)
    for t in reg["regime_table"]:
        r = t["regime"]; a, b = pdate(t["start"]), pdate(t["end"])
        rs = [x for x in rows if a <= x["date"] <= b]
        K = t["computed"]["K"]; NA = t["computed"]["N_A"]
        P = [(rs[k], rs[k + 1]) for k in range(len(rs) - 1)]
        h = lambda p: (p[1]["date"] - p[0]["date"]).days
        out = {}
        out["A_x"] = functional([(p[0]["x"], p[1]["x"]) for p in P])
        out["A_xC"] = functional([((p[0]["x"], p[0]["C"]), (p[1]["x"], p[1]["C"])) for p in P])
        out["A_xCu"] = functional([((p[0]["x"], p[0]["C"], phi(p[0]["date"]), h(p)), (p[1]["x"], p[1]["C"])) for p in P])
        out["A_phi_h"] = functional([(phi(p[0]["date"]), h(p) % 7) for p in P])
        out["A_phi_h"]["values"] = {str(k): sorted(v) for k, v in sorted(_succ([(phi(p[0]["date"]), h(p) % 7) for p in P]).items())}
        out["A_phi_h"]["identity_holds"] = all((phi(p[1]["date"]) - phi(p[0]["date"]) - h(p)) % 7 == 0 for p in P)
        out["A_C_diff"] = functional([(p[0]["C"], (p[1]["C"] - p[0]["C"]) % K) for p in P]); out["A_C_diff"]["K_r"] = K
        out["A_C_dfa"] = functional([((p[0]["C"], phi(p[1]["date"])), p[1]["C"]) for p in P])
        out["A_C_dfa2"] = functional([((p[0]["C"], phi(p[1]["date"]), h(p)), p[1]["C"]) for p in P])
        sig = lambda p: (phi(p[1]["date"]), h(p))
        slack = lambda x: (x[0] - 1,) + tuple(x[k + 1] - x[k] - 1 for k in range(5)) + (NA - x[5],)
        out["Q_s_state"] = functional([(((p[0]["x"], p[0]["C"]), sig(p)), (p[1]["x"], p[1]["C"])) for p in P])
        out["Q_s_slack"] = functional([((slack(p[0]["x"]), sig(p)), slack(p[1]["x"])) for p in P])
        out["Q_y_x6"] = functional([(x["x"], x["x"][5]) for x in rs])
        out["Q_y_sorted"] = functional([(x["x"], tuple(sorted(x["x"] + (x["C"],)))) for x in rs])
        m = collections.Counter((p[0]["C"], p[1]["C"]) for p in P)
        succ = _succ([(p[0]["C"], p[1]["C"]) for p in P])
        out["A_C_markov"] = dict(n_pairs=len(P), states=K, min_successors=min(len(v) for v in succ.values()),
                                 max_successors=max(len(v) for v in succ.values()),
                                 deterministic=all(len(v) == 1 for v in succ.values()),
                                 matrix_file="outputs/03_markov_%s.tsv" % r)
        with open(os.path.join(OUT, "03_markov_%s.tsv" % r), "w") as f:
            f.write("C_n\\C_n+1\t" + "\t".join(str(j) for j in range(1, K + 1)) + "\trow_total\n")
            for i in range(1, K + 1):
                tot = sum(m[(i, j)] for j in range(1, K + 1))
                f.write("%d\t%s\t%d\n" % (i, "\t".join(str(m[(i, j)]) for j in range(1, K + 1)), tot))
        # owner laws M1, M3, M4 (consistency of [נקבע] laws with the data)
        out["M1"] = dict(N_A=NA, violations=[x["id"] for x in rs if not (all(x["x"][k] < x["x"][k + 1] for k in range(5)) and all(k + 1 <= x["x"][k] <= NA - 6 + k + 1 for k in range(6)))])
        out["M3"] = dict(K_r=K, violations=[x["id"] for x in rs if not (1 <= x["C"] <= K)])
        out["M4_typeI"] = dict(rows=len(rs), rows_C_not_in_x=sum(x["C"] not in x["x"] for x in rs), violations=[x["id"] for x in rs if x["C"] in x["x"]][:20])
        out["n_rows"] = len(rs); out["n_transitions_within"] = len(P)
        res["per_regime"][r] = out
    P = [(rows[k], rows[k + 1]) for k in range(len(rows) - 1)]
    res["full"]["A_x"] = functional([(p[0]["x"], p[1]["x"]) for p in P])
    res["full"]["A_xC"] = functional([((p[0]["x"], p[0]["C"]), (p[1]["x"], p[1]["C"])) for p in P])
    res["full"]["Q_y_sorted"] = functional([(x["x"], tuple(sorted(x["x"] + (x["C"],)))) for x in rows])
    xs = collections.Counter(r["x"] for r in rows)
    res["full"]["repeated_x"] = {str(k): v for k, v in xs.items() if v > 1}
    res["full"]["n_cross_regime_transitions"] = len(P) - sum(v["n_transitions_within"] for v in res["per_regime"].values())
    json.dump(res, open(os.path.join(OUT, "03_formula_tests.json"), "w"), ensure_ascii=False, indent=1)
    for r, o in res["per_regime"].items():
        print(r, {k: (v.get("is_function", v.get("deterministic")), v.get("n_conflicting_sources"), v.get("n_repeated_sources")) for k, v in o.items() if isinstance(v, dict) and ("is_function" in v or "deterministic" in v)},
              "M1:", len(o["M1"]["violations"]), "M3:", len(o["M3"]["violations"]), "M4 C∉x:", o["M4_typeI"]["rows_C_not_in_x"], "/", o["M4_typeI"]["rows"])
        print("   phi->h%7:", o["A_phi_h"]["values"])
    print("full", {k: v for k, v in res["full"].items() if k != "repeated_x"}, "repeated_x:", res["full"]["repeated_x"])

def _succ(pairs):
    d = collections.defaultdict(set)
    for a, b in pairs:
        d[a].add(b)
    return d

if __name__ == "__main__":
    main()
