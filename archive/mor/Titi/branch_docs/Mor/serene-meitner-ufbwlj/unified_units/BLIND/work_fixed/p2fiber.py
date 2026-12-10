"""Module P2-fiber: valid fibers of Phi and 12 visible selection rules."""
import sys, json
from collections import Counter
sys.path.insert(0, '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work_fixed')
from common import *

REGS = ['TUE', 'SAT', 'SHIFTED_OTHER', 'cls_regular', 'cls_added', 'cls_replaced', 'all']


def valid_fiber(m, prev):
    xp, Cp = prev
    zp = zval(xp, Cp)
    out = []
    for x, C in fiber(m):
        if not in_bounded(x, C): continue
        if jval(x, C) > 3: continue
        z = zval(x, C)
        if ((C - Cp) - (z - zp)) % 7: continue
        out.append((x, C))
    return out


def rule_keys(cand, prev):
    x, C = cand; xn, Cn = prev
    z = zval(x, C)
    L1 = sum(abs(a - b) for a, b in zip(x, xn))
    ov = len(set(x) & set(xn))
    j = jval(x, C)
    dC = abs(C - Cn)
    return {1: (z,), 2: (-z,), 3: (L1,), 4: (-ov,), 5: (j,), 6: (dC,),
            7: (L1, z), 8: (L1, -z), 9: (-ov, z), 10: (-ov, -z), 11: (j, z), 12: (dC, z)}


def choose(cands, prev, rule):
    ks = [(rule_keys(c, prev)[rule], c) for c in cands]
    best = min(k for k, _ in ks)
    winners = [c for k, c in ks if k == best]
    return winners[0] if len(winners) == 1 else None


def analyze(states, T, idx):
    fv = []
    for tr in T:
        t = tr['t']
        m = phi_map(*states[t + 1])
        fv.append(valid_fiber(m, states[t]))
    edge = [states[t + 1][1] in states[t + 1][0] for t in range(NTR)]
    dist = {'edge': Counter(), 'interior': Counter()}
    for t in range(NTR):
        dist['edge' if edge[t] else 'interior'][len(fv[t])] += 1
    domain = [t for t in range(NTR) if len(fv[t]) >= 2]
    actual_in = sum(1 for t in domain if states[t + 1] in fv[t])
    tables = {}
    for rg in REGS:
        tset = set(idx[rg])
        tab = {}
        for rule in range(1, 13):
            d = {'train': [0, 0, 0], 'test': [0, 0, 0]}  # correct, undecided, total
            for t in domain:
                if t not in tset: continue
                part = 'train' if t + 1 <= TRAIN_LAST else 'test'
                ch = choose(fv[t], states[t], rule)
                d[part][2] += 1
                if ch is None: d[part][1] += 1
                elif ch == states[t + 1]: d[part][0] += 1
            tab[rule] = {p: dict(correct=v[0], undecided=v[1], total=v[2]) for p, v in d.items()}
        tables[rg] = tab
    return dict(f_valid_dist={k: dict(sorted(v.items())) for k, v in dist.items()},
                n_edge=sum(edge), n_interior=NTR - sum(edge), domain_size=len(domain),
                domain_train=sum(1 for t in domain if t + 1 <= TRAIN_LAST), domain_test=sum(1 for t in domain if t + 1 > TRAIN_LAST),
                actual_in_valid_fiber_on_domain=actual_in, tables=tables)


def run():
    R = load(); classify(R); T = transitions(R); idx = regime_index(T)
    S = [(r['x'], r['C']) for r in R]
    # ---- control: planted chain ----
    planted_rule = {'TUE': 9, 'SAT': 8, 'SHIFTED_OTHER': 12}
    P = [S[0]]
    fallbacks = 0
    for tr in T:
        t = tr['t']
        m = phi_map(*S[t + 1])
        c = valid_fiber(m, P[t])
        if len(c) >= 2:
            nxt = choose(c, P[t], planted_rule[tr['regime']]); assert nxt is not None
        elif len(c) == 1:
            nxt = c[0]
        else:
            nxt = S[t + 1]; fallbacks += 1
        P.append(nxt)
    assert all(phi_map(*P[t]) == phi_map(*S[t]) for t in range(NREC))
    ctrl = analyze(P, T, idx)
    passed = True
    for rg, rl in planted_rule.items():
        for part in ('train', 'test'):
            d = ctrl['tables'][rg][rl][part]
            ok = d['total'] > 0 and d['correct'] == d['total']
            passed &= ok
    ctrl['planted_rule'] = planted_rule; ctrl['empty_fiber_fallbacks'] = fallbacks; ctrl['passed'] = passed
    print('P2 control', passed, ctrl['domain_size'], fallbacks, flush=True)
    out = {'control': ctrl}
    if passed:
        s = analyze(S, T, idx)
        # best rule per regime
        best = {}
        for rg in REGS:
            sc = []
            for rule, d in s['tables'][rg].items():
                c = d['train']['correct'] + d['test']['correct']; tot = d['train']['total'] + d['test']['total']
                sc.append((c, -rule, rule, tot))
            c, _, rule, tot = max(sc)
            best[rg] = dict(rule=rule, correct=c, total=tot, train=s['tables'][rg][rule]['train'], test=s['tables'][rg][rule]['test'],
                            zero_contradiction=(c == tot and tot > 0))
        s['best'] = best
        out['S11'] = s
        print(json.dumps({k: s[k] for k in ('f_valid_dist', 'domain_size', 'domain_train', 'domain_test', 'actual_in_valid_fiber_on_domain')}))
        print(json.dumps(best, indent=0))
    json.dump(out, open(WORK + 'p2fiber.json', 'w'), indent=1)


if __name__ == '__main__':
    run()
