# 05_theta_trans.py - Theta (case B): given the state context s = (j_n, d_n) and the transition class c, is a next value (j, d, f, inner of
# m_{n+1}) that follows s elsewhere never reached under c?  Exact hypergeometric bound C(N_s - K_sv, k_sc) / C(N_s, k_sc).
# (The full context (..., m_n, j_n) is unique for every n because all 1,749 states are distinct, so a reduction on it is trivial;
# the test therefore uses the coarse context, as stated in the instruction's spirit.)
# TRANS (A_operator, time-free): transitions a -> b of j, d, f, inner, boundary that never occur, with the exact arrangement counts
# C(N-k+1, k)/C(N, k) (a = b) and the inclusion-exclusion formula (a != b). Output: out/05_theta_trans.json
import collections
from common import *
feat = dict(j=J, d=DIM, f=F, inner=INN, bnd=np.array([int(len(x) > 0) for x in T]))
kinds = dict(j="order", d="lattice", f="order", inner="order", bnd="lattice")
inst = []
# ---- Theta ----
ctx = [(int(J[n]), int(DIM[n])) for n in range(N - 1)]
for fname in ("j", "d", "f", "inner"):
    nxt = feat[fname][1:]
    by_s = collections.defaultdict(list)
    for n in range(N - 1): by_s[ctx[n]].append(n)
    for s, idx in by_s.items():
        Ns = len(idx); Kv = collections.Counter(int(nxt[n]) for n in idx); byc = collections.defaultdict(list)
        for n in idx: byc[TC[n]].append(n)
        for c, ic in byc.items():
            k = len(ic); seen = {int(nxt[n]) for n in ic}
            for v, K in Kv.items():
                holds = v not in seen
                inst.append(dict(scope="B_theta", type="theta_absent", kind=kinds[fname], cls=tcname(c), item="context (j_n,d_n)=%s: next %s=%d never reached" % (s, fname, v),
                                 n=k, N=Ns, K=K, holds=holds, hereditary=True, blocks_ok=True, bound=frac(C(Ns - K, k), C(Ns, k)), family="theta_absent:B_theta"))
# ---- TRANS (time-free) ----
def absent_ab(Nn, ka, kb):
    tot = Fr(0); fa, fb, fN = math.factorial(ka), math.factorial(kb), math.factorial(Nn)
    for i in range(min(ka, kb) + 1):
        tot += Fr((-1) ** i * math.factorial(Nn - i) * fa * fb, math.factorial(ka - i) * math.factorial(kb - i) * math.factorial(i) * fN)
    return tot
for fname, a_ in feat.items():
    seq = a_.tolist(); cnt = collections.Counter(seq); pairs = collections.Counter(zip(seq[:-1], seq[1:]))
    for a in sorted(cnt):
        for b in sorted(cnt):
            holds = pairs.get((a, b), 0) == 0
            if not holds: inst.append(dict(scope="A_operator", type="trans_absent", kind=kinds[fname], cls="-", item="%s: %d->%d" % (fname, a, b), holds=False,
                                           hereditary=True, blocks_ok=True, bound=Fr(1), family="trans_absent:A_operator")); continue
            ka, kb = cnt[a], cnt[b]
            bound = frac(C(N - ka + 1, ka), C(N, ka)) if a == b else absent_ab(N, ka, kb)
            inst.append(dict(scope="A_operator", type="trans_absent", kind=kinds[fname], cls="-", item="%s: %d->%d never occurs (k_a=%d, k_b=%d)" % (fname, a, b, ka, kb),
                             holds=True, hereditary=True, blocks_ok=True, bound=bound, family="trans_absent:A_operator"))
tested = collections.Counter(x["family"] for x in inst)
for x in inst: x["M_family"] = tested[x["family"]]
dump("05_theta_trans.json", dict(instances=inst, tested_per_family=dict(tested),
     holding_per_family=dict(collections.Counter(x["family"] for x in inst if x["holds"]))))
print("05 done", dict(tested), dict(collections.Counter(x["family"] for x in inst if x["holds"])))
