# 02_polytope.py - incidence structure of P_128 = conv(S) from the certified data (investigation8_v4/out/03_P128.json, identical to
# geometric_study/1_hull_certificate.json): vertex-facet incidence matrix, degrees, facet families, vertex types, edge graph
# (degrees, diameter, cycle rank), triangulation participation, and the combinatorial automorphism group of the incidence
# structure by colour refinement (a discrete stable colouring proves the group is trivial). Integer arithmetic only.
# Outputs: system_report/out/02_polytope.json, system_report/out/02_vertex_facet_incidence.csv
import json, math, collections, csv
P = json.load(open("investigation8_v4/out/03_P128.json"))
V = [tuple(v) for v in P["vertices"]]; F = [tuple(f) for f in P["facets"]]; E = [tuple(e) for e in P["edges"]]; T = [tuple(s) for s in P["simplices"]]
nV, nF = len(V), len(F)
dot = lambda a, m: sum(x * y for x, y in zip(a, m))
I = [[int(dot(F[k][:7], V[i][:7]) == F[k][7]) for k in range(nF)] for i in range(nV)]
assert all(dot(F[k][:7], V[i][:7]) <= F[k][7] for i in range(nV) for k in range(nF))
with open("system_report/out/02_vertex_facet_incidence.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["vertex"] + ["F%d" % k for k in range(nF)]); [w.writerow([i] + I[i]) for i in range(nV)]
row = [sum(r) for r in I]; col = [sum(I[i][k] for i in range(nV)) for k in range(nF)]
# facet families (classifier of geometric_study/1_hull_certificate.py, section 10)
def pretty(n, h):
    best = None
    for lam in set([0] + [-a for a in n]):
        c8 = [a + lam for a in n] + [lam]; r = h + 36 * lam; g = math.gcd(*[abs(v) for v in c8 + [r]]) or 1
        c8 = [v // g for v in c8]; r //= g; key = (sum(v != 0 for v in c8), sum(abs(v) for v in c8))
        if best is None or key < best[0]: best = (key, c8, r)
    return best[1], best[2]
def family(c8, r):
    nz = {i: c for i, c in enumerate(c8) if c}
    if len(nz) == 1 and list(nz.values())[0] == -1 and r == 0: return "F1"
    if nz == {0: 1} and r == 6: return "F2"
    if all(c == -1 for c in nz.values()) and set(nz) <= set(range(1, 7)) and r == -(len(nz) - 1): return "F3"
    if nz.get(0) == 1 and 1 not in nz and 7 not in nz and all(nz[i] == -(i - 1) for i in nz if i > 0) and r == 6 - sum(i - 1 for i in nz if i > 0): return "F4"
    if nz.get(0) == 1 and nz.get(7) == 1 and all(c == 1 for c in nz.values()): return "F5"
    if nz.get(0) == 1 and nz.get(1) == 1: return "F6"
    if nz.get(7) == -1: return "F7"
    return "OTHER"
fam = [family(*pretty(list(f[:7]), f[7])) for f in F]
famc = collections.Counter(fam)
# vertex types via the merged values y
def y_of(m): return [1 + sum(m[:k]) for k in range(1, 8)]
vtype = []
for v in V:
    y = y_of(v); d = [a for a in set(y) if y.count(a) == 2]; vtype.append("dup v=%d" % d[0] if d else "distinct")
# edge graph
adj = collections.defaultdict(set)
for a, b in E: adj[a].add(b); adj[b].add(a)
deg = [len(adj[i]) for i in range(nV)]
def bfs(s):
    d = {s: 0}; q = [s]
    while q:
        nq = []
        for u in q:
            for w_ in adj[u]:
                if w_ not in d: d[w_] = d[u] + 1; nq.append(w_)
        q = nq
    return d
ecc = [max(bfs(s).values()) for s in range(nV)]; comps = len({frozenset(bfs(s)) for s in range(nV)})
# triangulation participation
part = collections.Counter(i for s in T for i in s)
# colour refinement on the bipartite vertex-facet incidence graph
col_v = {("v", i): ("v", row[i]) for i in range(nV)}; col_f = {("f", k): ("f", col[k]) for k in range(nF)}
colour = {**col_v, **col_f}
nbr = {("v", i): [("f", k) for k in range(nF) if I[i][k]] for i in range(nV)}
nbr.update({("f", k): [("v", i) for i in range(nV) if I[i][k]] for k in range(nF)})
rounds = 0
while True:
    sig = {u: (colour[u], tuple(sorted(colour[w_] for w_ in nbr[u]))) for u in colour}
    lab = {s: n for n, s in enumerate(sorted(set(sig.values()), key=repr))}
    new = {u: lab[sig[u]] for u in colour}; rounds += 1
    if len(set(new.values())) == len(set(colour.values())): colour = new; break
    colour = new
n_classes = len(set(colour.values())); discrete = n_classes == nV + nF
cls_sizes = collections.Counter(collections.Counter(colour.values()).values())
claimed = dict(f_vector=[79, 465, 1224, 1775, 1476, 665, 128])
out = dict(
    n_vertices=nV, n_facets=nF, n_edges=len(E), n_simplices=len(T),
    incidence_total=sum(row), incidence_total_by_columns=sum(col), double_counting_incidences=sum(row) == sum(col),
    facets_per_vertex_distribution=dict(sorted(collections.Counter(row).items())),
    vertices_per_facet_distribution=dict(sorted(collections.Counter(col).items())),
    simplicial_facets=sum(1 for c in col if c == 7), simple_vertices=sum(1 for r in row if r == 7),
    facet_families=dict(sorted(famc.items())), facet_family_of_each_facet=fam,
    vertex_types=dict(sorted(collections.Counter(vtype).items())), vertex_type_of_each_vertex=vtype,
    edge_degree_distribution=dict(sorted(collections.Counter(deg).items())), degree_sum=sum(deg), degree_sum_equals_2E=sum(deg) == 2 * len(E),
    min_degree=min(deg), graph_components=comps, graph_diameter=max(ecc), graph_radius=min(ecc),
    cycle_rank_E_minus_V_plus_C=len(E) - nV + comps,
    triangulation_vertex_participation=dict(sorted(collections.Counter(part.values()).items())),
    triangulation_participation_sum=sum(part.values()), triangulation_sum_equals_8T=sum(part.values()) == 8 * len(T),
    vertices_in_no_simplex=nV - len(part),
    euler_characteristic_f_vector=sum((-1) ** d * x for d, x in enumerate(claimed["f_vector"])),
    colour_refinement_rounds=rounds, colour_classes=n_classes, colour_refinement_discrete=discrete,
    colour_class_size_distribution=dict(sorted(cls_sizes.items())),
)
json.dump(out, open("system_report/out/02_polytope.json", "w"), indent=1)
print("02 done", {k: out[k] for k in ("facet_families", "vertex_types", "graph_diameter", "min_degree", "colour_refinement_discrete", "colour_classes", "simplicial_facets", "simple_vertices")})
