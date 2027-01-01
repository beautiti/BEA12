"""states.py (maps4 shim) -- same dictionary as maps3/states.py, but the state vector 'm' is the SYSTEM state
m = Phi(x, C) = (y1-1, y2-y1, ..., y7-y6, N_A-y7) (comparison_v6/other/config.json), for every regime; 'S_size' = |S| from out/P."""
import os, json
import numpy as np
from states_base import states as _states
from common import OUT


def states(g):
    st = _states(g)
    Y = np.sort(np.c_[st['X'], st['C']], axis=1)
    st['m'] = np.c_[Y[:, :1] - 1, np.diff(Y, axis=1), st['NA'] - Y[:, -1:]]
    st['type_orig'] = st['type']
    st['S_size'] = json.load(open(os.path.join(OUT, 'P', 'P_%s.json' % g['reg'].iloc[0])))['S_size']
    return st
