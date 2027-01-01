# 04_cones.py - for every transition class: is the cone of its step vectors v_n (in V_0 = R^7 via v_0..v_6) a proper cone (contained in a
# closed half-space)?  Exact (cddlib GMP H-representation). Counting bound: exact count of proper cones over the 2^n orientations of the
# steps (n <= 16); otherwise Wendel-Cover 2 sum_{k<r} C(n-1, k) / 2^n with r = rank. Output: out/04_cones.json
import collections, itertools
from common import *
cl = collections.defaultdict(list)
for n in range(N - 1): cl[tcname(TC[n])].append(n)
inst = []
for c in sorted(cl):
    Vs = [V[n, :7].tolist() for n in cl[c]]; n = len(Vs); r = irank(Vs)
    proper = cone_proper(Vs); exact = None
    if proper and n <= 16:
        cnt = 0
        for signs in itertools.product((1, -1), repeat=n - 1):            # first sign fixed: s and -s give the same properness
            cnt += 2 * cone_proper([Vs[0]] + [[s * x for x in v] for s, v in zip(signs, Vs[1:])])
        bound = Fr(cnt, 2 ** n); exact = True
    else:
        bound = min(Fr(1), Fr(2 * sum(C(n - 1, k) for k in range(r)), 2 ** n)); exact = False
    inst.append(dict(scope="B_step", type="cone", kind="lattice", cls=c, n=n, rank=r, holds=proper, hereditary=True, blocks_ok=True,
                     bound=bound, bound_is_exact_count=exact, family="cone:B_step"))
for x in inst: x["M_family"] = len(inst)
dump("04_cones.json", dict(instances=inst))
print("04 done", [(x["cls"], x["n"], x["holds"], str(x["bound"])) for x in inst if x["holds"]])
