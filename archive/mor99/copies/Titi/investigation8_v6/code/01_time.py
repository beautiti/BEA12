# 01_time.py - exact time coordinates of S11: identity h = (phi_{n+1} - phi_n) mod 7 + 7 floor(h/7), the transition classes
# (phi_n, phi_{n+1}, floor(h/7)), explicit isolation of the 7 transitions with h >= 7, phi x phi table, blocks. Output: out/01_time.json
import collections
from common import *
ident = all((phi[n + 1] - phi[n]) % 7 + 7 * q[n] == h[n] for n in range(N - 1))
func = collections.defaultdict(set)
for n in range(N - 1):
    if h[n] < 7: func[(phi[n], phi[n + 1])].add(int(h[n]))
h_is_function_of_pair = all(len(s) == 1 for s in func.values())
hge7 = [dict(n=n, date=R[n]["date"], next_date=R[n + 1]["date"], phi_n=int(phi[n]), phi_n1=int(phi[n + 1]), day_n=WD[phi[n]], day_n1=WD[phi[n + 1]], h=int(h[n]), q=int(q[n]))
        for n in range(N - 1) if h[n] >= 7]
cls = collections.Counter(TC)
dump("01_time.json", dict(N=N, transitions=N - 1, identity_verified=ident, h_is_function_of_phi_pair_when_h_lt_7=h_is_function_of_pair,
     phi_weekday=WD, phi_counts={WD[k]: int(v) for k, v in sorted(collections.Counter(phi.tolist()).items())},
     h_counts={int(k): int(v) for k, v in sorted(collections.Counter(h.tolist()).items())},
     transitions_h_ge_7=hge7, transition_classes={tcname(k): v for k, v in cls.most_common()},
     blocks=[[b[0], b[-1], len(b)] for b in BLOCKS], sigma_N="outside the decision (unlike v2 and v5)"))
print("01 done", ident, h_is_function_of_pair, len(hge7), len(cls))
