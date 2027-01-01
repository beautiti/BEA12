"""r04_qa.py REGIME [REGIME...] | all -- Q-A: exhaustive search "who carries information from record n to n+1".

Keys: EVERY subset of size 1..4 of the lagged features F@k (k=1: record n, k=2: record n-1, k=3: record n-2) plus the
time-of-next features phi@0 (= phi_{n+1}) and cls@0 (= class_{n+1}).
  Base features: x (6-set), m (gap vector), id, t, C, j, phi, h, cls, tr, rankK (=rank mod K), sumx, id mod q (q=2,3,7,14,49).
Targets at n+1: X, C, M, j, rankK, dCK (=(C_{n+1}-C_n) mod K), x1..x6, sumx, ov (=|x_n & x_{n+1}|),
  V (= m_{n+1}-m_n, with dC appended for type II), phi1 (=phi_{n+1}), cls1 (=class_{n+1}).
Domain of a key with maximal lag L: all transitions n->n+1 inside the regime with n >= L-1 (complete).
Per (key, target): classes, largest class, D (defect), contradicting classes, and
  * key-level split control: number of valid cyclic shifts of the target (engine.valid_shifts) with D=0, computed for every
    key with D=0 (a key with D=0 is a law candidate only if NO valid shift also gives D=0);
  * for single-feature keys also the minimum D over all valid shifts;
  * family-level control: D under 8 fixed valid shifts s_k = round(k*N/9), k=1..8 -> per target and key size the number of
    keys with D=0 observed vs. under each control shift (written in the summary).
Keys that contain a feature which is injective on the domain (x, m, id, t, ...) are injective: D=0 and D_s=0 for every s
(split closure by definition); they are counted per size, and written row-by-row only for size 1.
Checkpoint: keys are processed in chunks of 5000; each chunk is one gz file + a .done marker; restart skips finished chunks.
"""
import sys, os, itertools, json, gzip, time
import numpy as np
from common import load, regime, dump, OUT, REGIMES
from engine import codes, defect, ctrl_defects, zero_shifts, valid_shifts, multi_defect

regs = REGIMES if sys.argv[1:] == ['all'] else sys.argv[1:]
MAXSIZE = 4
CHUNK = 5000
BASE = ['x', 'm', 'id', 't', 'C', 'j', 'phi', 'h', 'cls', 'tr', 'rankK', 'sumx', 'id2', 'id3', 'id7', 'id14', 'id49']
TARGETS = ['X', 'C', 'M', 'j', 'rankK', 'dCK', 'x1', 'x2', 'x3', 'x4', 'x5', 'x6', 'sumx', 'ov', 'V', 'phi1', 'cls1']
d = load()


def build(g):
    n = len(g)
    rec = {'x': g['xt'].tolist(), 'm': g['m'].tolist(), 'id': g['id'].tolist(), 't': g['t'].tolist(), 'C': g['C'].tolist(),
           'j': g['j'].tolist(), 'phi': g['phi'].tolist(), 'h': g['h'].tolist(), 'cls': g['cls'].tolist(), 'tr': g['tr'].tolist(),
           'rankK': g['rankK'].tolist(), 'sumx': g['sumx'].tolist()}
    for q in (2, 3, 7, 14, 49):
        rec['id%d' % q] = [v % q for v in rec['id']]
    K = int(g['K'][0]); typ = g['type'][0]
    T = n - 1
    tg = {'X': rec['x'][1:], 'C': rec['C'][1:], 'M': rec['m'][1:], 'j': rec['j'][1:], 'rankK': rec['rankK'][1:],
          'dCK': [(rec['C'][i + 1] - rec['C'][i]) % K for i in range(T)]}
    for k in range(6):
        tg['x%d' % (k + 1)] = [rec['x'][i + 1][k] for i in range(T)]
    tg['sumx'] = rec['sumx'][1:]
    tg['ov'] = [len(set(rec['x'][i]) & set(rec['x'][i + 1])) for i in range(T)]
    tg['V'] = [tuple(a - b for a, b in zip(rec['m'][i + 1], rec['m'][i])) + ((rec['C'][i + 1] - rec['C'][i],) if typ == 'II' else ()) for i in range(T)]
    tg['phi1'] = rec['phi'][1:]; tg['cls1'] = rec['cls'][1:]
    feats = {}
    for b in BASE:
        for k in (1, 2, 3):
            feats['%s@%d' % (b, k)] = [rec[b][i - k + 1] if i - k + 1 >= 0 else None for i in range(T)]
    feats['phi@0'] = rec['phi'][1:]; feats['cls@0'] = rec['cls'][1:]
    return T, tg, feats


def lag(f):
    return max(int(f.split('@')[1]), 1)


def run(s):
    g = regime(d, s)
    T, tg, feats = build(g)
    od = os.path.join(OUT, 'qa', s); os.makedirs(od, exist_ok=True)
    fnames = list(feats)
    keys = [c for r in range(1, MAXSIZE + 1) for c in itertools.combinations(fnames, r)]
    enc, inj1 = {}, {}
    for L in (1, 2, 3):
        lo = L - 1
        for f in fnames:
            if lag(f) <= L and T - lo > 0:
                c, nc = codes(feats[f][lo:])
                enc[(f, L)] = c; inj1[(f, L)] = (nc == T - lo)
    tenc, tinj, tnb = {}, {}, {}
    for t in TARGETS:
        for L in (1, 2, 3):
            if T - L + 1 > 0:
                c, nb_ = codes(tg[t][L - 1:])
                tenc[(t, L)] = c; tnb[(t, L)] = nb_; tinj[(t, L)] = (nb_ == T - L + 1)
    fam = {}
    for L in (1, 2, 3):
        N = T - L + 1
        if N <= 0:
            continue
        vs = set(valid_shifts(N).tolist())
        fam[L] = sorted({int(round(k * N / 9)) for k in range(1, 9)} & vs)
    meta = {'regime': s, 'transitions': T, 'features': fnames, 'targets': TARGETS, 'n_keys': len(keys), 'chunk': CHUNK,
            'family_shifts_by_L': fam}
    dump(meta, os.path.join(od, 'meta.json'))
    nchunks = (len(keys) + CHUNK - 1) // CHUNK
    t0 = time.time()
    for ci in range(nchunks):
        done = os.path.join(od, 'chunk%03d.done' % ci)
        if os.path.exists(done):
            continue
        rows = []
        injcount = {}
        famcount = {}
        for key in keys[ci * CHUNK:(ci + 1) * CHUNK]:
            L = max(lag(f) for f in key)
            nd = T - (L - 1)
            sz = len(key)
            if nd <= 0:
                for t in TARGETS:
                    rows.append('%s,%s,%d,%d,0,,,,,,,,,' % ('|'.join(key), t, sz, L))
                continue
            if any(inj1[(f, L)] for f in key):
                injcount[sz] = injcount.get(sz, 0) + 1
                if sz == 1:
                    for t in TARGETS:
                        rows.append('%s,%s,%d,%d,%d,%d,1,1,0,0,all,,,' % ('|'.join(key), t, sz, L, nd, nd))
                continue
            a = enc[(key[0], L)]
            for f in key[1:]:
                b = enc[(f, L)]
                a = np.unique(a * (int(b.max()) + 1) + b, return_inverse=True)[1].astype(np.int64).ravel()
            ncl = int(a.max()) + 1
            mxc = int(np.bincount(a).max())
            inj = int(ncl == nd)
            for t in TARGETS:
                if t in ('phi1', 'cls1') and ('phi@0' in key or 'cls@0' in key):
                    rows.append('%s,%s,%d,%d,%d,%d,%d,identity,,,,,,' % ('|'.join(key), t, sz, L, nd, ncl, mxc))
                    continue
                b = tenc[(t, L)]
                fsh = fam.get(L, [])
                if tinj[(t, L)]:
                    # injective target: every class of size c contributes c-1, whatever the shift (exact shortcut)
                    D = nd - ncl; nc = int((np.bincount(a) > 1).sum()); fz = [D] * len(fsh)
                else:
                    allD = multi_defect(a, ncl, b, tnb[(t, L)], fsh)
                    D, fz = allD[0], allD[1:]
                    nc = defect(a, b)[1] if D else 0
                zs = nv = cmin = ''
                if D == 0:
                    zs, nv = zero_shifts(a, b)
                if sz == 1:
                    vs, cd = ctrl_defects(a, b)
                    nv = len(vs); cmin = int(cd.min()) if len(cd) else ''
                    if D == 0:
                        zs = int((cd == 0).sum())
                fk = (t, sz, L)
                fc = famcount.setdefault(fk, [0, 0] + [0] * 8)
                fc[0] += 1; fc[1] += (D == 0)
                for k, v in enumerate(fz):
                    fc[2 + k] += (v == 0)
                rows.append('%s,%s,%d,%d,%d,%d,%d,%d,%d,%d,%s,%s,%s,%s' % ('|'.join(key), t, sz, L, nd, ncl, mxc, inj, D, nc, zs, nv, cmin,
                                                                          ' '.join(map(str, fz))))
        p = os.path.join(od, 'chunk%03d.csv.gz' % ci)
        with gzip.open(p, 'wt') as f:
            f.write('key,target,size,maxlag,n_dom,n_classes,max_class,injective,D,n_contra_classes,ctrl_zero_shifts,ctrl_valid_shifts,ctrl_minD,family_shift_D\n')
            f.write('\n'.join(rows) + '\n')
        dump({'injective_keys_by_size': injcount, 'family': {'|'.join(map(str, k)): v for k, v in famcount.items()}},
             os.path.join(od, 'chunk%03d.agg.json' % ci))
        open(done, 'w').write('ok\n')
        print('%s chunk %d/%d %.0fs' % (s, ci + 1, nchunks, time.time() - t0), flush=True)
    from common import sha256
    man = {('chunk%03d.csv.gz' % ci): sha256(os.path.join(od, 'chunk%03d.csv.gz' % ci)) for ci in range(nchunks)}
    dump(man, os.path.join(od, 'manifest.json'))
    print('OUT: ' + os.path.join(od, 'manifest.json'))
    print(s, 'complete', nchunks, 'chunks', flush=True)


for s in regs:
    run(s)
