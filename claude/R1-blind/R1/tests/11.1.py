#!/usr/bin/env python3
# Check 11.1
# ---------------- common preamble (embedded verbatim in every test script) ----------------
import os, sys, math, itertools, warnings
from math import comb
from fractions import Fraction
import numpy as np
import pandas as pd
warnings.filterwarnings('ignore')
np.set_printoptions(linewidth=220, suppress=True, threshold=100000)

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(BASE, 'data', 'stage2_colex_formal.csv')
XLSX = os.path.join(BASE, 'data', 'jspreadsheet.xlsx')
COLS = ['Q', 'W', 'E', 'R', 'T', 'y']
SEG = 'S11'
WIN_LO, WIN_HI = 3649, 3976


def P(*a):
    print(*a)


def H(title):
    print('\n=== ' + title + ' ===')


def load_all():
    df = pd.read_csv(CSV)
    return df


def load_seg(seg=SEG):
    df = load_all()
    s = df[df.segment == seg].copy().reset_index(drop=True)
    return s


def seg_params(s):
    na = s['N_A'].unique()
    kk = s['K'].unique()
    assert len(na) == 1 and len(kk) == 1
    return int(na[0]), int(kk[0])


def load_xlsx():
    import openpyxl
    import datetime as _dt
    wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(h).strip() for h in rows[0]]
    out = []
    for r in rows[1:]:
        if r is None or all(v is None for v in r):
            continue
        rid = int(str(r[0]).strip())
        dv = r[1]
        if isinstance(dv, (_dt.datetime, _dt.date)):
            dt = pd.Timestamp(dv).normalize()
        else:
            dt = pd.to_datetime(str(dv).strip(), format='%d/%m/%Y')
        vals = [int(str(v).strip()) for v in r[2:9]]
        out.append([rid, dt] + vals)
    x = pd.DataFrame(out, columns=['id', 'date'] + COLS + ['Abc'])
    return x, header


def rank_colex(x):
    return sum(comb(int(x[i]) - 1, i + 1) for i in range(len(x)))


def z_of(x, abc, K):
    return K * rank_colex(x) + (int(abc) - 1)


def unrank_colex(r, k=6):
    r = int(r)
    x = [0] * k
    for i in range(k, 0, -1):
        c = i - 1
        while comb(c + 1, i) <= r:
            c += 1
        x[i - 1] = c + 1
        r -= comb(c, i)
    assert r == 0
    return x


def decode_z(z, K, k=6):
    z = int(z)
    r, d = divmod(z, K)
    return unrank_colex(r, k), d + 1, r


CTN = np.array([[comb(c, i) for i in range(8)] for c in range(80)], dtype=np.int64)


def ranks_np(X):
    X = np.asarray(X, dtype=np.int64)
    r = np.zeros(len(X), dtype=np.int64)
    for i in range(X.shape[1]):
        r += CTN[X[:, i] - 1, i + 1]
    return r


def gaps(X, NA):
    X = np.asarray(X, dtype=np.int64)
    n = len(X)
    ext = np.hstack([np.zeros((n, 1), np.int64), X, np.full((n, 1), NA + 1, np.int64)])
    return np.diff(ext, axis=1)


def slacks(X, NA):
    return gaps(X, NA) - 1


def maxrun(X):
    X = np.asarray(X, dtype=np.int64)
    D = (np.diff(X, axis=1) == 1).astype(np.int64)
    best = np.zeros(len(X), np.int64)
    cur = np.zeros(len(X), np.int64)
    for j in range(D.shape[1]):
        cur = (cur + 1) * D[:, j]
        best = np.maximum(best, cur)
    return best + 1


def ctx(seg=SEG):
    s = load_seg(seg)
    assert s['date'].is_monotonic_increasing
    NA, K = seg_params(s)
    X = s[COLS].values.astype(np.int64)
    A = s['Abc'].values.astype(np.int64)
    r = ranks_np(X)
    z = K * r + (A - 1)
    return dict(s=s, NA=NA, K=K, X=X, A=A, r=r, z=z, G=gaps(X, NA), S=slacks(X, NA), n=len(s))


def window(c):
    s = c['s']
    m = ((s['id'] >= WIN_LO) & (s['id'] <= WIN_HI)).values
    return m


def envelope(c):
    X, A = c['X'], c['A']
    sm = X.sum(1)
    pos = np.array([int(np.sum(X[i] < A[i])) for i in range(len(A))])
    return dict(Qmax=int(X[:, 0].max()), ymin=int(X[:, 5].min()), runmax=int(maxrun(X).max()),
                smin=int(sm.min()), smax=int(sm.max()), posmax=int(pos.max()),
                abc_eq_T=int((A == X[:, 4]).sum()), abc_eq_y=int((A == X[:, 5]).sum()))


def print_envelope(env):
    P('Empirical envelope derived from S11 rows (used as the empirical filter thresholds):')
    P('  E4: Q <= %d   (max Q observed in S11)' % env['Qmax'])
    P('  E5: y >= %d   (min y observed in S11)' % env['ymin'])
    P('  E6: longest run of consecutive integers in x <= %d   (max observed in S11)' % env['runmax'])
    P('  E7: %d <= sum(x) <= %d   (min/max row sum observed in S11)' % (env['smin'], env['smax']))
    P('  E2: Abc not in {T, y}   (observed coincidences Abc==T: %d, Abc==y: %d)' % (env['abc_eq_T'], env['abc_eq_y']))
    P('  E3: #{x_k < Abc} <= %d, i.e. Abc occupies one of the first %d places of sorted(x U {Abc}); equivalent: Abc <= R (x_4)' % (env['posmax'], env['posmax'] + 1))


def tuple_masks(X, env):
    X = np.asarray(X, dtype=np.int64)
    sm = X.sum(1)
    return dict(E4=X[:, 0] <= env['Qmax'], E5=X[:, 5] >= env['ymin'], E6=maxrun(X) <= env['runmax'],
                E7=(sm >= env['smin']) & (sm <= env['smax']))


def state_mask(X, A, env, which):
    X = np.asarray(X, dtype=np.int64)
    A = np.asarray(A, dtype=np.int64)
    if which == 'E2':
        return (A != X[:, 4]) & (A != X[:, 5])
    if which == 'E3':
        return (X < A[:, None]).sum(1) <= env['posmax']
    tm = tuple_masks(X, env)
    return tm[which]


def phi_axiomatic(X, A, NA, K):
    X = np.asarray(X, dtype=np.int64)
    A = np.asarray(A, dtype=np.int64)
    order = np.all(np.diff(X, axis=1) >= 1, axis=1)
    bounds = (X[:, 0] >= 1) & (X[:, 5] <= NA)
    ctrl = (A >= 1) & (A <= K)
    G = gaps(X, NA)
    S = G - 1
    gapok = np.all(G >= 1, axis=1) & (G.sum(1) == NA + 1)
    slackok = np.all(S >= 0, axis=1) & (S.sum(1) == NA - 6)
    return order & bounds & ctrl & gapok & slackok


def phi_total(X, A, NA, K, env):
    m = phi_axiomatic(X, A, NA, K)
    for e in ['E2', 'E3', 'E4', 'E5', 'E6', 'E7']:
        m = m & state_mask(X, A, env, e)
    return m


def enum_delta(NA, k=6):
    N = comb(NA, k)
    it = itertools.chain.from_iterable(itertools.combinations(range(1, NA + 1), k))
    X = np.fromiter(it, dtype=np.int16, count=N * k).reshape(N, k).astype(np.int64)
    return X


def state_counts_over_D(Xd, env, K, which):
    """number of states (x,Abc) in D passing the state-level filter 'which' (list) for all x in Xd"""
    tm = tuple_masks(Xd, env)
    total = 0
    base = np.ones(len(Xd), bool)
    for e in which:
        if e in tm:
            base &= tm[e]
    for a in range(1, K + 1):
        A = np.full(len(Xd), a, np.int64)
        m = base.copy()
        for e in which:
            if e in ('E2', 'E3'):
                m &= state_mask(Xd, A, env, e)
        total += int(m.sum())
    return total


def corr(a, b):
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    return float(np.corrcoef(a, b)[0, 1])


def nyquist_energy(v):
    v = np.asarray(v, float)
    vc = v - v.mean()
    F = np.fft.rfft(vc)
    pw = np.abs(F) ** 2
    f = np.fft.rfftfreq(len(v))
    tot = pw[f > 0].sum()
    hi = pw[f >= 0.25].sum()
    top = pw[-1]
    return dict(n=len(v), share_upper_half=float(hi / tot), nyq_bin_freq=float(f[-1]), nyq_bin_share=float(top / tot), total_energy=float(tot))


def split_metrics(c, idx, label):
    X = c['X'][idx]
    G = c['G'][idx]
    S = c['S'][idx]
    z = c['z'][idx]
    H(label)
    P('rows in part:', len(idx), '  first/last id:', int(c['s']['id'].values[idx][0]), int(c['s']['id'].values[idx][-1]))
    P('sum(G) over all rows and all 7 gap entries =', int(G.sum()), '  (= (N_A+1)*n =', (c['NA'] + 1) * len(idx), ')')
    P('sum(S) over all rows and all 7 slack entries =', int(S.sum()), '  (= (N_A-6)*n =', (c['NA'] - 6) * len(idx), ')')
    P('per-row gap sums unique values:', sorted(set(G.sum(1).tolist())), ' per-row slack sums unique values:', sorted(set(S.sum(1).tolist())))
    P('z_mean = %.6f' % z.mean())
    P('z_std (population, ddof=0) = %.6f   [sample ddof=1: %.6f]' % (z.std(ddof=0), z.std(ddof=1)))
    P('sum_mean (mean of row sums Q+..+y) = %.6f' % X.sum(1).mean())
    P('rank_mean = %.6f' % c['r'][idx].mean())


def dz_series(z):
    z = np.asarray(z, np.int64)
    return np.diff(z)


def interval_count(a, b):
    """number of strictly increasing integer 6-tuples w with a_k <= w_k <= b_k"""
    a = [int(v) for v in a]
    b = [int(v) for v in b]
    lo, hi = min(a), max(b)
    prev = {v: 1 for v in range(a[0], b[0] + 1)}
    for k in range(1, len(a)):
        cur = {}
        acc = 0
        vals = sorted(prev)
        j = 0
        for v in range(a[k], b[k] + 1):
            while j < len(vals) and vals[j] < v:
                acc += prev[vals[j]]
                j += 1
            if acc:
                cur[v] = acc
        prev = cur
    return sum(prev.values())


def mobius_formula(x, y, NA):
    d = [int(y[i]) - int(x[i]) for i in range(len(x))]
    if any(v not in (0, 1) for v in d):
        return 0
    xs = list(map(int, x))
    for i, v in enumerate(d):
        if v == 1:
            xe = xs.copy()
            xe[i] += 1
            if not (all(xe[j] < xe[j + 1] for j in range(len(xe) - 1)) and xe[-1] <= NA):
                return 0
    return (-1) ** sum(d)


def bareiss_det(M):
    M = [[int(v) for v in row] for row in M]
    n = len(M)
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    sw = i
                    break
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]
# ---------------- end of preamble ----------------

ID = '11.1'
print("CHECK", ID)
print("TASK:", '11.1 למצוא את Automorphism_Group: Aut(Delta x K) ואת יוצריה.')

c = ctx(); NA, K = c['NA'], c['K']
H('Definition')
P('Aut(Delta x K) := group of affine lattice bijections of Z^6 x Z mapping D = Delta x {1..K} onto itself.')
P('In gap coordinates Delta = {G in Z^7 : G_i >= 1, sum G = N_A+1}, a dilated lattice 6-simplex with 7 vertices; its affine automorphisms are')
P('the 7! permutations of the gap entries. {1..K} is a lattice segment with automorphisms {id, a -> K+1-a}. Product group S_7 x Z_2.')
H('Computation 1: generators s_i (swap g_i, g_{i+1}, i=1..6) act bijectively on Delta (full enumeration)')
Xd = enum_delta(NA); Gd = gaps(Xd, NA); N = len(Xd)
for i in range(6):
    G2 = Gd.copy(); G2[:, [i, i + 1]] = G2[:, [i + 1, i]]
    X2 = np.cumsum(G2, axis=1)[:, :6]
    valid = bool(np.all(np.diff(X2, axis=1) >= 1) and X2[:, 0].min() >= 1 and X2[:, 5].max() <= NA)
    r2 = ranks_np(X2)
    P('  s_%d: image inside Delta: %s ; bijective (distinct ranks = N): %s' % (i + 1, valid, len(np.unique(r2)) == N))
P('  mu_K: a -> %d - a maps {1..%d} onto itself: %s' % (K + 1, K, sorted(K + 1 - a for a in range(1, K + 1)) == list(range(1, K + 1))))
H('Computation 2: group generated by the generators acting on the 14 vertices of conv(D)')
verts = [(j, a) for j in range(7) for a in (1, K)]
vid = {v: i for i, v in enumerate(verts)}
gens = []
for i in range(6):
    gens.append(tuple(vid[((i + 1 if j == i else i if j == i + 1 else j), a)] for (j, a) in verts))
gens.append(tuple(vid[(j, K + 1 - a)] for (j, a) in verts))
e = tuple(range(14)); seen = {e}; frontier = [e]
while frontier:
    nf = []
    for g in frontier:
        for h in gens:
            gh = tuple(h[g[t]] for t in range(14))
            if gh not in seen:
                seen.add(gh); nf.append(gh)
    frontier = nf
P('order of generated group =', len(seen), '; 7! * 2 =', math.factorial(7) * 2)
H('Result')
P('Aut(Delta x K) = S_7 x Z_2, order', len(seen), '; generators: s_1..s_6 (adjacent gap transpositions) and mu_K')
P('the reversal J_rev / mu_x corresponds to the gap permutation g -> (g7,...,g1), an element of S_7')
