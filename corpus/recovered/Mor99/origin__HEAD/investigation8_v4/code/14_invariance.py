"""14: classification of the quantities used in the decision:
(a) set invariant (by definition: depends only on the multiset of states, not on their time labels) -> blind to time, excluded
    from the decision. Each is also checked to be unchanged on three deterministic re-orderings (reversal, rotation by one, lexicographic
    sort of m); for the other quantities the same check is reported (equality there can be coincidental, e.g. an empty intersection).
(b) order-only: unchanged under a strictly increasing map of the values (g(v) = v^2, K -> g(7) = 49): j, f, [C in x] and quantities built only from them.
(c) lattice-dependent: built from differences y_i - y_{i-1} (m, P_128, faces, norms, Δ) -> rely on the lattice structure of the values.
Output: 14_invariance.json"""
import csv, json, os, math
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); G = json.load(open(os.path.join(OUT, "05_state_geometry.json")))
N = len(R); t = np.array([int(r["t"]) for r in R]); phi = t % 7; h = np.diff(t)
X = np.array([[int(r[c]) for c in ("x1", "x2", "x3", "x4", "x5", "x6")] for r in R]); C = np.array([int(r["C"]) for r in R])
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R]); j = np.array([int(r["j"]) for r in R]); f = np.array([int(r["f"]) for r in R])
inner = np.array([int(r["inner"]) for r in R])
def jf(Xa, Ca, Kt):
    jj = (Xa < Ca[:, None]).sum(1); inn = (Xa == Ca[:, None]).any(1).astype(int); Y = np.sort(np.c_[Xa, Ca], axis=1); ff = np.zeros(len(Ca), int)
    for q in range(7):
        ok = Y[:, q] <= Kt
        if q > 0: ok &= Y[:, q - 1] < Y[:, q]
        ok &= np.all(np.diff(Y[:, [k for k in range(7) if k != q]], axis=1) > 0, axis=1); ff += ok
    return jj, ff, inn
def Q(p, jv, fv, iv):
    """quantities -> (value, kind) ; kind: 'order' (only j,f,inner) or 'lattice' (uses m / P_128)."""
    T = [frozenset(G[k]["T"]) for k in p]; face = [tuple(G[k]["face"]) for k in p]; mm = m[p]; J = jv[p]; Fv = fv[p]; I = iv[p]
    q = {}
    for g in range(7):
        w = np.where(phi == g)[0]
        if len(w) == 0: continue
        q[f"phi={g}: support j"] = (sorted(set(J[w].tolist())), "order"); q[f"phi={g}: support f"] = (sorted(set(Fv[w].tolist())), "order")
        q[f"phi={g}: #(C in x)"] = (int(I[w].sum()), "order")
        q[f"phi={g}: support facets"] = (sorted(set().union(*[T[i] for i in w])), "lattice"); q[f"phi={g}: #faces"] = (len({face[i] for i in w}), "lattice")
        q[f"phi={g}: T_cap"] = (sorted(frozenset.intersection(*[T[i] for i in w])), "lattice")
    for hv in (2, 3, 4):
        w = np.where(h == hv)[0]
        q[f"h={hv}: support (j_n,j_n+1)"] = (sorted({(int(J[i]), int(J[i + 1])) for i in w}), "order")
        q[f"h={hv}: sum ||v||_1"] = (int(np.abs(mm[w + 1] - mm[w]).sum()), "lattice")
    q["overall: support j"] = (sorted(set(J.tolist())), "order"); q["overall: support f"] = (sorted(set(Fv.tolist())), "order")
    q["overall: support facets"] = (sorted(set().union(*T)), "lattice"); q["overall: #faces"] = (len(set(face)), "lattice")
    q["overall: RR(eps=0)"] = (0 if len({tuple(x) for x in mm}) == len(mm) else 1, "lattice")
    q["overall: I(S_n;S_n+1) bits (all states distinct)"] = (round(math.log2(len(p) - 1), 12) if len({tuple(x) for x in mm}) == len(mm) else None, "lattice")
    q["TRANS: support (j_n,j_n+1)"] = (sorted({(int(J[i]), int(J[i + 1])) for i in range(len(p) - 1)}), "order")
    q["TRANS: sum ||v||_1"] = (int(np.abs(np.diff(mm, axis=0)).sum()), "lattice")
    return q
ident = np.arange(N)
base = Q(ident, j, f, inner)
reorders = {"reverse": ident[::-1].copy(), "rotate1": np.roll(ident, -1), "lexsort_m": np.lexsort(m.T[::-1])}
alt = {k: Q(p, j, f, inner) for k, p in reorders.items()}
jg, fg, ig = jf(X ** 2, C ** 2, 49)
assert np.array_equal(jg, j) and np.array_equal(fg, f) and np.array_equal(ig, inner)
gq = Q(ident, jg, fg, ig)
out = {}
for k, (val, kind) in base.items():
    set_inv = k.startswith("overall:")          # by definition: depends only on the multiset of states, not on their time labels
    unchanged = all(alt[r][k][0] == val for r in alt)
    if set_inv: assert unchanged, k
    out[k] = dict(kind=kind, set_invariant=set_inv, unchanged_on_3_reorderings=unchanged,
                  unchanged_under_g=(gq[k][0] == val) if kind == "order" else "lattice-dependent (uses differences)")
cnt = dict(total=len(out), set_invariant=sum(v["set_invariant"] for v in out.values()),
           order_only=sum(v["kind"] == "order" for v in out.values()), lattice_dependent=sum(v["kind"] == "lattice" for v in out.values()))
json.dump(dict(j_f_inner_invariant_under_g=True, counts=cnt, quantities=out), open(os.path.join(OUT, "14_invariance.json"), "w"), indent=1)
print("14 done", cnt)
