# 02_supports.py - supports of every time class and the derived constraints, with exact counting bounds.
# Scopes: B_state (m_n by phi_n), B_arrival (m_{n+1} by transition class), C_feedback (m_n by transition class, reference = same phi_n),
# B_step (step items by transition class). Constraints: universal facet, universal value, exclusive item (blocks-checked).
# Output: out/02_supports.json
import collections
from common import *
def state_items(i):
    return [("facet", k, "lattice") for k in sorted(T[i])] + [("face", FACE[i], "lattice"), ("dim", int(DIM[i]), "lattice"),
            ("j", int(J[i]), "order"), ("f", int(F[i]), "order"), ("inner", int(INN[i]), "order")]
def step_items(n):
    return [("j_transition", (int(J[n]), int(J[n + 1])), "order"), ("face_transition", (FACE[n], FACE[n + 1]), "lattice"),
            ("step_sign", tuple(int(x) for x in np.sign(V[n])), "lattice")]
def scope_groups(scope):
    """list of reference groups; each = list of (unit index, item-source index, class label, position for blocks)."""
    if scope == "B_state": return [[(i, i, WD[phi[i]], i) for i in range(N)]]
    if scope == "B_arrival": return [[(n, n + 1, tcname(TC[n]), n) for n in range(N - 1)]]
    if scope == "B_step": return [[(n, n, tcname(TC[n]), n) for n in range(N - 1)]]
    if scope == "C_feedback": return [[(n, n, tcname(TC[n]), n) for n in range(N - 1) if phi[n] == g] for g in sorted(set(phi[:-1].tolist()))]
inst = []
for scope in ("B_state", "B_arrival", "C_feedback", "B_step"):
    items_of = step_items if scope == "B_step" else state_items
    for grp in scope_groups(scope):
        Ng = len(grp); size = collections.Counter(c for _, _, c, _ in grp)
        occ = collections.defaultdict(lambda: collections.defaultdict(list)); kind = {}
        for u, s, c, pos in grp:
            for typ, val, kd in items_of(s): occ[(typ, val)][c].append(pos); kind[(typ, val)] = kd
        tot = {it: sum(len(v) for v in d.values()) for it, d in occ.items()}
        classes = sorted(size)
        if scope != "B_step":
            for c in classes:
                n = size[c]; members = [s for _, s, cc, _ in grp if cc == c]
                tcap = frozenset.intersection(*[T[s] for s in members])
                for k in sorted(tcap):
                    NF = tot.get(("facet", k), 0)
                    if NF < Ng: inst.append(dict(scope=scope, type="universal_facet", kind="lattice", cls=c, item="facet %d" % k, n=n, N=Ng, holds=True, hereditary=True,
                                                 bound=frac(C(NF, n), C(Ng, n)), family="universal_facet:" + scope, blocks_ok=True))
                for typ in ("dim", "j", "f", "inner"):
                    vals = {items_of(s)[[x[0] for x in items_of(s)].index(typ)][1] for s in members}
                    if len(vals) == 1:
                        v = vals.pop(); Nv = tot[(typ, v)]
                        if Nv < Ng: inst.append(dict(scope=scope, type="universal_value", kind=kind[(typ, v)], cls=c, item="%s=%s" % (typ, v), n=n, N=Ng, holds=True, hereditary=True,
                                                     bound=frac(C(Nv, n), C(Ng, n)), family="universal_value:" + scope, blocks_ok=True))
        for it, d in occ.items():
            if len(d) != 1: continue
            (c, pos), = d.items(); k = len(pos); nc = size[c]
            ok = True
            for B in BLOCKS:
                Bs = set(B); inb = [p for p in pos if p in Bs]
                if not inb: continue
                others = sum(1 for u, s, cc, p in grp if p in Bs and cc != c and it in [(x[0], x[1]) for x in items_of(s)])
                ok &= others == 0
            inst.append(dict(scope=scope, type="exclusive_item", kind=kind[it], cls=c, item="%s=%s" % (it[0], str(it[1])[:60]), n=nc, N=Ng, k=k, holds=True, hereditary=False,
                             bound=frac(C(nc, k), C(Ng, k)), family="exclusive_item:" + scope, blocks_ok=ok))
fam = collections.Counter(x["family"] for x in inst)
# instance counts per family: universal = classes x candidate items tested; exclusive = number of distinct items in the reference
tested = collections.Counter()
for scope in ("B_state", "B_arrival", "C_feedback", "B_step"):
    items_of = step_items if scope == "B_step" else state_items
    for grp in scope_groups(scope):
        ncls = len({c for _, _, c, _ in grp}); its = {(x[0], x[1]) for _, s, _, _ in grp for x in items_of(s)}
        if scope != "B_step": tested["universal_facet:" + scope] += ncls * 128; tested["universal_value:" + scope] += ncls * 4
        tested["exclusive_item:" + scope] += len(its)
for x in inst: x["M_family"] = tested[x["family"]]
dump("02_supports.json", dict(instances=inst, tested_per_family=dict(tested), holding_per_family=dict(fam)))
print("02 done", dict(fam), dict(tested))
