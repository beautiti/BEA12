"""common.py -- load angel33 data, verify SHA-256, derive every working column.

All derived quantities are deterministic functions of the CSV.
Conventions (documented in LOG.md / REPORT.md):
  t      = proleptic Gregorian ordinal (date.toordinal()); t mod 7: 0=Sun,1=Mon,2=Tue,...,6=Sat
  phi    = t mod 7
  slots  = {2} (Tue) in S1..S7 ; {2,6} (Tue,Sat) in S8..S11
  h      = t_{n+1} - t_n  (inside the regime; undefined for the last record of a regime)
  tr     = transition n->n+1 nominal (N) iff phi_n in slots and t_{n+1} is the first slot day after t_n; else shifted (S)
  cls    = regular (R) if phi in slots; otherwise added (A) / replaced (P) by the Saturday-to-Friday week rule:
           in a week (Sat..Fri) with r records of which o are off-slot, the number of added records is
           min(o, max(0, r-|slots|)); the rest of the off-slot records of the week are replaced.
  type I = K == N_A (C is a 7th number, C not in x) ; type II = K < N_A (C in [K] separately)
  j      = #{i : x_i < C}
  y,m    : type I  -> y = sort(x u {C}) (7 numbers), m = 8 gaps (y1-1, y2-y1-1, ..., N_A-y7), sum N_A-7
           type II -> m = 7 gaps of x (x1-1, ..., N_A-x6), sum N_A-6 ; C kept as a separate coordinate
"""
import hashlib, os, json, datetime as dt
import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))  # angel33/
DATA = os.path.join(ROOT, 'data', 'stage2_colex_formal.csv')
SUMS = os.path.join(ROOT, 'data', 'SHA256SUMS')
OUT = os.path.join(ROOT, 'limit', 'maps4', 'out')
REGIMES = ['S%d' % i for i in range(1, 12)]
YT = {(7, 1), (7, 2), (7, 10), (7, 15), (7, 22), (1, 15), (1, 21), (3, 6)}  # Torah Yom Tov, Israel (pyluach month: Nisan=1, Tishrei=7)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def verify_sha():
    want = None
    for line in open(SUMS):
        p = line.split()
        if p and p[1].endswith('stage2_colex_formal.csv'):
            want = p[0]
    got = sha256(DATA)
    if got != want:
        raise SystemExit('SHA-256 mismatch: %s != %s' % (got, want))
    return got


def comb(n, k):
    from math import comb as c
    return c(n, k) if n >= k >= 0 else 0


def hebrew(o):
    from pyluach import dates
    return dates.GregorianDate.from_pydate(dt.date.fromordinal(int(o))).to_heb()


def load():
    verify_sha()
    raw = pd.read_csv(DATA)
    d = pd.DataFrame({
        'id': raw['id'].astype(int), 'date': raw['date'], 'reg': raw['segment'],
        'NA': raw['N_A'].astype(int), 'K': raw['K'].astype(int),
        'C': raw['Abc'].astype(int), 'rank': raw['rank'].astype(np.int64), 'z': raw['z=K*rank+d'].astype(np.int64),
    })
    # x = the SET {Q,W,E,R,T,y}, sorted. (Row id 8316 is stored as 6,12,13,31,34,33 -- not ascending;
    # the file's own rank/c-columns use the sorted set. Recorded in d.attrs['unsorted_rows'].)
    R6 = raw[['Q', 'W', 'E', 'R', 'T', 'y']].to_numpy().astype(int)
    d.attrs['unsorted_rows'] = [int(i) for i, r in zip(raw['id'], R6) if any(r[k] >= r[k + 1] for k in range(5))]
    R6 = np.sort(R6, axis=1)
    for k in range(6):
        d['x%d' % (k + 1)] = R6[:, k]
    d['pos'] = np.arange(len(d))
    d['t'] = pd.to_datetime(d['date']).map(lambda v: v.toordinal()).astype(int)
    d['phi'] = d['t'] % 7
    d['type'] = np.where(d['K'] == d['NA'], 'I', 'II')
    d['nslot'] = np.where(d['reg'].str[1:].astype(int) <= 7, 1, 2)
    d['onslot'] = [(p == 2) if ns == 1 else (p in (2, 6)) for p, ns in zip(d['phi'], d['nslot'])]
    X = d[['x1', 'x2', 'x3', 'x4', 'x5', 'x6']].to_numpy()
    d['j'] = (X < d['C'].to_numpy()[:, None]).sum(1)
    d['sumx'] = X.sum(1)
    # regime-internal neighbours
    d['ri'] = d.groupby('reg', sort=False).cumcount()
    d['rn'] = d.groupby('reg', sort=False)['id'].transform('size')
    last = d['ri'] == d['rn'] - 1
    tnext = d['t'].shift(-1)
    d['h'] = np.where(last, -1, tnext - d['t']).astype(int)
    # transitions
    trs = []
    for i in range(len(d)):
        if last.iloc[i]:
            trs.append('-'); continue
        t = d['t'].iat[i]; S = {2} if d['nslot'].iat[i] == 1 else {2, 6}
        u = t + 1
        while u % 7 not in S:
            u += 1
        ok = (d['phi'].iat[i] in S) and (d['t'].iat[i + 1] == u)
        trs.append('N' if ok else 'S')
    d['tr'] = trs
    # classes (Saturday..Friday week)
    d['week'] = (d['t'] + 1) // 7  # Saturday (t%7==6) starts a week
    cls = np.array(['R'] * len(d), dtype=object)
    amb = []
    for (reg, wk), g in d.groupby(['reg', 'week'], sort=False):
        ns = g['nslot'].iat[0]
        off = g.index[~g['onslot'].to_numpy()]
        if len(off) == 0:
            continue
        nadd = min(len(off), max(0, len(g) - ns))
        if 0 < nadd < len(off):
            amb.append((reg, int(wk), [int(v) for v in g['id']]))
        # deterministic assignment when ambiguous: the latest off-slot records are 'added'
        for k, ix in enumerate(off):
            cls[ix] = 'A' if k >= len(off) - nadd else 'P'
    d['cls'] = cls
    d.attrs['class_ambiguous_weeks'] = amb
    # geometry
    ms = []
    for row in d.itertuples():
        x = [row.x1, row.x2, row.x3, row.x4, row.x5, row.x6]
        if row.type == 'I':
            y = sorted(x + [row.C])
        else:
            y = list(x)
        g = [y[0] - 1] + [y[i] - y[i - 1] - 1 for i in range(1, len(y))] + [row.NA - y[-1]]
        ms.append(tuple(int(v) for v in g))
    d['m'] = ms
    d['xt'] = [tuple(int(v) for v in r) for r in X]
    d['rankK'] = d['rank'] % d['K']
    # hebrew (version A: the date; version B: date+1)
    hA, hB = [], []
    for o in d['t']:
        a = hebrew(o); b = hebrew(o + 1)
        hA.append((a.month, a.day)); hB.append((b.month, b.day))
    d['ytA'] = [v in YT for v in hA]
    d['ytB'] = [v in YT for v in hB]
    d['hebA'] = ['%d-%02d' % v for v in hA]
    return d


def regime(d, s):
    return d[d['reg'] == s].reset_index(drop=True)


def dump(obj, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    return sha256(path)
