"""Module P1-cycle: calendar keys vs targets; contradiction counting."""
import sys, json, itertools, hashlib
from collections import defaultdict
sys.path.insert(0, '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work_fixed')
from common import *

FEATS = ['year_kind', 'leap', 'month', 'holiday', 'weekday', 'cls']


def contexts(keys, targets):
    g = defaultdict(list)
    for k, y in zip(keys, targets): g[k].append(y)
    rep = [k for k, v in g.items() if len(v) >= 2]
    return dict(contexts=len(g), repeated=len(rep), repeated_cover=sum(len(g[k]) for k in rep),
                contradictory=sum(1 for v in g.values() if len(set(v)) > 1))


def planted(k):
    return int(hashlib.sha256(repr(k).encode()).hexdigest(), 16) % 3


def run():
    R = load(); classify(R); T = transitions(R)
    feat = []
    for tr in T:
        b = R[tr['t'] + 1]
        feat.append(dict(year_kind=b['year_kind'], leap=b['leap'], month=b['month'], holiday=b['holiday'],
                         weekday=b['phi'], cls=tr['cls']))
    tg = {
        'I_edge': [int(R[t + 1]['C'] in R[t + 1]['x']) for t in range(NTR)],
        'I_dC0': [int(R[t + 1]['C'] == R[t]['C']) for t in range(NTR)],
        'j': [jval(R[t + 1]['x'], R[t + 1]['C']) for t in range(NTR)],
    }
    assert sum(tg['I_dC0']) == 232
    rows = []
    ctrl_pass = True
    for r in range(1, 7):
        for combo in itertools.combinations(FEATS, r):
            sel = [t for t in range(NTR) if ('cls' not in combo) or feat[t]['cls'] is not None]
            keys = [tuple(feat[t][f] for f in combo) for t in sel]
            for tname, tv in tg.items():
                res = contexts(keys, [tv[t] for t in sel])
                cres = contexts(keys, [planted(k) for k in keys])
                cok = cres['contradictory'] == 0 and cres['contexts'] == res['contexts']
                ctrl_pass &= cok
                rows.append(dict(key='+'.join(combo), target=tname, n=len(sel), control_ok=cok, **res))
    assert len(rows) == 63 * 3
    zero = [r for r in rows if r['contradictory'] == 0]
    out = dict(rows=rows, control_passed=ctrl_pass, n_rows=len(rows),
               zero_contradiction_rows=[(r['key'], r['target'], r['contexts'], r['repeated']) for r in zero],
               n_zero_contradiction_rows=len(zero),
               n_zero_contradiction_rows_with_repeats=sum(1 for r in zero if r['repeated'] > 0))
    print('P1 control', ctrl_pass, 'zero-contradiction rows', len(zero), out['zero_contradiction_rows'][:20])
    json.dump(out, open(WORK + 'p1cycle.json', 'w'), indent=1)


if __name__ == '__main__':
    run()
