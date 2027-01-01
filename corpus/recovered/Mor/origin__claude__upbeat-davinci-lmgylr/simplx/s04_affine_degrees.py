"""s04 - polynomial ("affine of degree d") transition laws, d = 1..7, on ALL free
coordinates of the state, for every regime with its own space and field.

For a regime with free coordinates p = (p_1..p_v) (S9-S11: s_0..s_5, C, w; v = 8.
S1, S3-S8: s_0..s_6, m, w; v = 9), and degree d, the hypothesis class is

    H_d = { f : p'_j = sum_{|e| <= d} a_{j,e} p^e   for every target coordinate j }

over the field F_p of the regime (table of the request) and over Q.
For each target coordinate j the data give a linear system  M a_j = y_j  where M is
the n x m matrix of monomial values (n = number of transitions, m = C(v+d, d)).

Reported per (regime, branch, d):
  m (unknowns), n (equations), rank M, and for each target j whether the system is
  consistent (a law of degree <= d exists that reproduces ALL n observed transitions).
  falsifiable = (rank M < n): only then can the data contradict the class at all.
  Hold-out (chronological, no shuffling): fit on the first 75 % of transitions,
  then for each later transition: is the prediction DETERMINED by the fitted class
  (test row in the row space of the training matrix), and if so is it correct.

Statements over Q are certified from the computation modulo P = 2^31-1:
  rank_Q >= rank_P always.  If rank_P(M) = m and the target is inconsistent mod P
  then it is inconsistent over Q (proof: rank_Q[M|y] >= m+1 > m = rank_Q M).
  If rank_P(M) = n then the system is consistent over Q (rank_Q M = n = rank_Q[M|y]).
"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

rows = load_rows()
P = regime_params(rows)
DEGS = [1, 2, 3, 4, 5, 6, 7]


def analyse(X, Y, d, p, holdout=True):
    v = X.shape[1]
    mons = monomials(v, d)
    m = len(mons)
    n = X.shape[0]
    M = design(X, mons, p)
    A = np.concatenate([M, Y % p], axis=1)
    E, piv = echelon_mod(A, p, ncols_pivot=m)
    r = len(piv)
    cons = [bool((E[r:, m + j] == 0).all()) for j in range(Y.shape[1])]
    res = dict(n=n, m=m, rank=r, consistent=cons, falsifiable=r < n)
    if holdout:
        ntr = (3 * n) // 4
        Etr, ptr = echelon_mod(A[:ntr], p, ncols_pivot=m)
        rtr = len(ptr)
        cons_tr = [bool((Etr[rtr:, m + j] == 0).all()) for j in range(Y.shape[1])]
        R = reduce_by(Etr, ptr, A[ntr:], p)
        det = (R[:, :m] == 0).all(1)
        corr = [int(((R[:, m + j] == 0) & det).sum()) if cons_tr[j] else None for j in range(Y.shape[1])]
        res.update(train=ntr, test=n - ntr, train_rank=rtr, train_consistent=cons_tr,
                   test_determined=int(det.sum()), test_correct=corr)
    return res


records = []
t0 = time.time()
for s in REGIMES:
    if s == 'S2':
        continue
    g, X, G = regime_arrays(rows, s, P)
    names = coord_names(s, P)
    p = FIELD[s]
    src, tgt = X[:-1], X[1:]
    branches = [('all', np.ones(len(src), bool))]
    if s == 'S11':
        for w in (3, 7, 5):
            branches.append((f'source w={DAY_NAMES[w]}', src[:, -1] == w))
    for bname, mask in branches:
        for d in DEGS:
            Xs, Ys = src[mask], tgt[mask]
            rec = dict(regime=s, branch=bname, degree=d, field=p, targets=names)
            rec['Fp'] = analyse(Xs, Ys, d, p)
            if bname == 'all':
                rq = analyse(Xs, Ys, d, BIGP, holdout=False)
                cert = []
                for j in range(Ys.shape[1]):
                    if rq['rank'] == rq['n']:
                        cert.append('consistent over Q (full row rank)')
                    elif rq['rank'] == rq['m'] and not rq['consistent'][j]:
                        cert.append('INCONSISTENT over Q (full column rank)')
                    else:
                        cert.append(('consistent' if rq['consistent'][j] else 'inconsistent') + ' mod P only')
                rq['certificate'] = cert
                rec['Q'] = rq
            records.append(rec)
            F = rec['Fp']
            ho = (f" holdout: train={F['train']} test={F['test']} determined={F['test_determined']} "
                  f"correct={F['test_correct']}")
            q = rec.get('Q')
            qs = f" | over Q: rank={q['rank']} consistent={[int(c) for c in q['consistent']]}" if q else ''
            print(f"{s:4s} {bname:16s} d={d} F_{p}: n={F['n']} m={F['m']} rank={F['rank']} "
                  f"falsifiable={F['falsifiable']} consistent={[int(c) for c in F['consistent']]}{ho}{qs}"
                  f"  [{time.time()-t0:.0f}s]", flush=True)
save('s04', records)
print()
print('SUMMARY: for each regime/branch the smallest degree at which an exact law exists for each target coordinate (F_p),'
      ' and whether that degree is still falsifiable (rank < n)')
for s in REGIMES:
    for bname in ('all', 'source w=Tue', 'source w=Sat', 'source w=Thu'):
        rs = [r for r in records if r['regime'] == s and r['branch'] == bname]
        if not rs:
            continue
        names = rs[0]['targets']
        line = []
        for j, nm in enumerate(names):
            dmin = next((r['degree'] for r in rs if r['Fp']['consistent'][j]), None)
            fal = next((r['Fp']['falsifiable'] for r in rs if r['degree'] == dmin), None)
            line.append(f"{nm}:{dmin if dmin else '>7'}{'' if dmin is None else ('(F)' if fal else '(not falsifiable)')}")
        print(f'  {s:4s} {bname:14s} ' + '  '.join(line))
