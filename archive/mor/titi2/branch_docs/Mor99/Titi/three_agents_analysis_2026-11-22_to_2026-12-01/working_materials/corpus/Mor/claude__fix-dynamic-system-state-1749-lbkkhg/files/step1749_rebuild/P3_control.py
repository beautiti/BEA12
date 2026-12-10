#!/usr/bin/env python3
"""Control for P3: plant z = A*tau + B (mod N) on 40 of the records of one context group (the rest real),
and check that best_support finds support >= 40 with the planted A."""
import sys, os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import P3_counter as P
from common import N_D
A, B = 7919, 123456
ix = [t + 1 for t in range(P.n - 1) if P.ctx["phi"][t] == 2][:300]
tau = P.TAU["day count d"]
for i in ix[100:140]: P.z[i] = (A * tau[i] + B) % N_D
(sup, Afound, anc), usable = P.best_support(ix, tau)
print(f"planted 40 of {len(ix)} records with A={A}: found support {sup}, A={Afound}  -> PASS={sup >= 40 and Afound == A}")
