# circular_shift.py - computes the reference set fixed in LOCKED_RULE.json (sha 787ee786...): all 1,748 circular shifts of the time labels
# relative to the fixed state / step sequence; statistics T_cone, T_sep, T_geo, T_excl; exact LPs (cddlib GMP). Output: shift_results.json
import sys, os, json, collections, itertools, hashlib
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "investigation8_v6", "code"))
from common import *
H = os.path.dirname(os.path.abspath(__file__))
assert hashlib.sha256(open(os.path.join(H, "LOCKED_RULE.json"), "rb").read()).hexdigest().startswith("787ee786f6d06511")
V7 = [tuple(int(x) for x in V[n, :7]) for n in range(N - 1)]
TCL = [tuple(t) for t in TC]; PHI = [int(p) for p in phi]
FA = [FACE[s] for s in range(N)]; JJ = J.tolist(); FF = F.tolist()
def open_halfspace(vs):
    lp = cdd.gmp.linprog_from_array([[-1] + list(v) for v in vs] + [[0] * 8], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    return lp.status == cdd.LPStatusType.OPTIMAL
def sep(A_, B_):
    rows = [[-1] + [-x for x in p] + [1] for p in A_] + [[-1] + list(q) + [-1] for q in B_]
    lp = cdd.gmp.linprog_from_array(rows + [[0] * 9], obj_type=cdd.LPObjType.MAX); cdd.gmp.linprog_solve(lp)
    return lp.status == cdd.LPStatusType.OPTIMAL
def excl_count(items, classes):
    occ = collections.defaultdict(collections.Counter); size = collections.Counter(classes); k = 0
    for it, cl in zip(items, classes): occ[it][cl] += 1
    for it, cnt in occ.items():
        tot = sum(cnt.values())
        for cl in size:
            if cnt.get(cl, 0) == 0 and size[cl] >= 9 and tot >= 9: k += 1
    return k
def stats(k):
    lab = TCL[-k:] + TCL[:-k] if k else TCL                    # label of transition n after shifting by k
    plab = PHI[-k:] + PHI[:-k] if k else PHI
    G = collections.defaultdict(list)
    for v, c in zip(V7, lab): G[c].append(v)
    cone = sum(1 for c, vs in G.items() if len(vs) >= 8 and irank(vs) == 7 and open_halfspace(vs))
    el = [c for c, vs in G.items() if len(vs) >= 9 and affdim(vs) == 7]
    sp = sum(1 for a, b in itertools.combinations(el, 2) if sep(G[a], G[b]))
    ex = excl_count(FA, plab) + excl_count(JJ, plab) + excl_count(FF, plab)
    for seq, sh in ((FA, 0), (FA, 1), (JJ, 0), (JJ, 1), (FF, 0), (FF, 1)): ex += excl_count([seq[n + sh] for n in range(N - 1)], lab)
    return dict(k=k, T_cone=cone, T_sep=sp, T_geo=cone + sp, T_excl=ex)
if __name__ == "__main__":
    obs = stats(0); print("observed", obs, flush=True)
    with Pool(4) as pool: res = pool.map(stats, range(N - 1 + 1), chunksize=8)   # shifts k = 0..1748? labels have length N-1 = 1748 -> k = 0..1747
    res = [r for r in res if r["k"] < N - 1]
    out = {"observed": obs, "n_shifts": len(res)}
    for s in ("T_cone", "T_sep", "T_geo", "T_excl"):
        r_ = sum(1 for x in res if x[s] >= obs[s]); out[s] = dict(observed=obs[s], r=r_, fraction="%d/%d" % (r_, len(res)),
            distribution=dict(sorted(collections.Counter(x[s] for x in res).items())))
    json.dump(dict(summary=out, all=res), open(os.path.join(H, "shift_results.json"), "w"), indent=1, default=int)
    print(json.dumps(out, indent=1, default=int))
