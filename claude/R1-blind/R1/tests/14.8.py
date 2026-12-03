#!/usr/bin/env python3
# Check 14.8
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

ID = '14.8'
print("CHECK", ID)
print("TASK:", '14.8 לגזור את Interval_Counting_via_Mobius_Inversion.')

c = ctx(); NA, K = c['NA'], c['K']; X = c['X']; n = c['n']
def is_valid(T):
    T = np.asarray(T)
    return np.all(np.diff(T, axis=-1) >= 1, axis=-1) & (T[..., 0] >= 1) & (T[..., -1] <= NA)
P('Poset: Delta with componentwise order x <= w iff x_k <= w_k for all k. rank function rho(x) = sum_k (x_k - k).')

def poset_elems(N, k):
    return [tuple(t) for t in itertools.combinations(range(1, N + 1), k)]
def leq(u, v):
    return all(a <= b for a, b in zip(u, v))
def mobius_all(E):
    E = sorted(E, key=lambda t: (sum(t), t))
    mu = {}
    for x in E:
        up = [w for w in E if leq(x, w)]
        mu[(x, x)] = 1
        for y in up:
            if y == x: continue
            s = 0
            for w in up:
                if w != y and leq(w, y):
                    s += mu[(x, w)]
            mu[(x, y)] = -s
    return mu, E
def mob_formula_k(x, y, N):
    d = [b - a for a, b in zip(x, y)]
    if any(v not in (0, 1) for v in d): return 0
    for i, v in enumerate(d):
        if v:
            xe = list(x); xe[i] += 1
            if not (all(xe[j] < xe[j + 1] for j in range(len(xe) - 1)) and xe[-1] <= N): return 0
    return (-1) ** sum(d)

H('Definition')
P('Interval count |[x,y]| = #{w in Delta : x <= w <= y}, computed by the transfer recursion f_1(v)=1 (x1<=v<=y1), f_k(v) = sum_{u<v} f_{k-1}(u) (x_k<=v<=y_k).')
P('Mobius inversion: with f(w) = |[x,w]| = sum_{x<=u<=w} 1, inversion gives sum_{x<=u<=y} mu(u,y) f(u) = 1 for every x <= y (and = delta for x>y).')
H('Verification on small lattices (brute force)')
for (N, k) in [(10, 6), (12, 3)]:
    E = poset_elems(N, k)
    mu, E = mobius_all(E)
    cnt = {}
    for (x, y) in mu: cnt[(x, y)] = sum(1 for w in E if leq(x, w) and leq(w, y))
    ok = True
    for (x, y) in mu:
        s = sum(mu[(u, y)] * cnt[(x, u)] for u in E if leq(x, u) and leq(u, y))
        ok &= (s == 1)
    ok2 = all(cnt[(x, y)] == interval_count(x, y) for (x, y) in mu)
    P('  Delta(%d,%d): pairs %d ; inversion identity holds: %s ; brute-force counts == transfer recursion: %s' % (N, k, len(mu), ok, ok2))
H('Application to Delta(%d,6)' % NA)
b = list(range(1, 7)); t = list(range(NA - 5, NA + 1))
P('|[bottom, top]| =', interval_count(b, t), '(= C(N_A,6) =', comb(NA, 6), ')')
P('|[meet(S11), join(S11)]| =', interval_count(X.min(0), X.max(0)))
for i in range(5):
    P('  S11 row %d x=%s : |[bottom,x]| = %d ; |[x,top]| = %d' % (i, X[i].tolist(), interval_count(b, X[i]), interval_count(X[i], t)))
