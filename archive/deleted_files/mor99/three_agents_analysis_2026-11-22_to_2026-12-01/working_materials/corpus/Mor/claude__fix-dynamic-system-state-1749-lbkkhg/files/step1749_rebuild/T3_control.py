#!/usr/bin/env python3
"""Planted control for test 3: replace the target of a transition by the state that a given rule
selects (argmin/argmax over D minus X_t, ties -> smallest z), and check that one() reports exactly
that rule as selecting it.  Done for three rules on three transitions."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import T3_rules as T
for t, k, direction in ((500, 0, "min"), (900, 9, "max"), (1600, 13, "min")):
    s = T.scores(t, slice(0, T.N_D))[k].astype(np.int64)
    s[T.z[t]] = (1 << 60) if direction == "min" else -(1 << 60)        # exclude X_t
    best = s.min() if direction == "min" else s.max()
    pick = int(T.ZZ[s == best].min())
    old = int(T.z[t + 1]); T.z[t + 1] = pick
    r = T.one(t)
    T.z[t + 1] = old
    ok = (r[1] if direction == "min" else r[2])[k]
    print(f"transition {t}: planted target = {direction} {T.NAMES[k]} -> rule reports selection: {ok}")
