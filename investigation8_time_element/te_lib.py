"""Investigation 8: the time element of the observed system, S1-S11.

Library: data loading, day numbers, exact enumerative code lengths, optimal
segmentation. No probabilistic model, no shuffling, no sampling.

Code lengths are enumerative (Cover 1973): the number of bits needed to
point at one sequence inside the finite set of sequences that share the same
symbol counts, plus the bits needed to point at the count vector itself.
"""
import csv
import datetime as dt
import hashlib
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'discrete_combinatorial_system', 'sources',
                    'stage2_colex_formal', 'stage2_colex_formal.csv')
DATA_SHA256 = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
SEG_ORDER = ['S%d' % i for i in range(1, 12)]


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def rata_die(date):
    """Rata Die day number: 0001-01-01 (proleptic Gregorian) = 1."""
    return date.toordinal()


def from_rata_die(d):
    return dt.date.fromordinal(d)


def weekday_rd(d):
    """ISO weekday from the day number: 1 = Monday ... 7 = Sunday."""
    r = d % 7
    return 7 if r == 0 else r


def week_index(d):
    """Index of the Monday-start week that contains day d."""
    return (d - 1) // 7


def load():
    """Return the records in file order, with the six values sorted.

    Each record: dict(i, date, d, id, seg, N_A, K, x (tuple), abc, sorted_fix)
    """
    if sha256(DATA) != DATA_SHA256:
        raise SystemExit('input file hash mismatch')
    out = []
    with open(DATA, newline='') as f:
        for i, r in enumerate(csv.DictReader(f)):
            raw = tuple(int(r[k]) for k in ('Q', 'W', 'E', 'R', 'T', 'y'))
            x = tuple(sorted(raw))
            date = dt.date.fromisoformat(r['date'])
            out.append(dict(i=i, date=date, d=rata_die(date), id=int(r['id']),
                            seg=r['segment'], N_A=int(r['N_A']), K=int(r['K']),
                            x=x, abc=int(r['Abc']), sorted_fix=(x != raw)))
    return out


# ---------------------------------------------------------------- codes

def log2_int(n):
    """log2 of a positive integer, accurate for big integers."""
    if n <= 0:
        raise ValueError(n)
    b = n.bit_length()
    if b <= 1000:
        return math.log2(n)
    shift = b - 900
    return math.log2(n >> shift) + shift


def multinomial(counts):
    n = 0
    m = 1
    for c in counts:
        n += c
        m *= math.comb(n, c)
    return m


def enum_code(counts, A):
    """Two-part enumerative code length (bits) of a sequence over an
    alphabet of size A with the given symbol counts:
    log2 C(n+A-1, A-1)  (which count vector)  +  log2 multinomial (which order).
    """
    n = sum(counts)
    return log2_int(math.comb(n + A - 1, A - 1)) + log2_int(multinomial(counts))


def counts_of(seq):
    c = {}
    for v in seq:
        c[v] = c.get(v, 0) + 1
    return list(c.values())


def code_plain(seq, A):
    return enum_code(counts_of(seq), A)


def code_conditional(seq, cls, A):
    """Code length of seq when the class label of every position is known
    (the class labels come from the time column, which is given):
    one enumerative code per class."""
    groups = {}
    for v, c in zip(seq, cls):
        groups.setdefault(c, []).append(v)
    return sum(code_plain(g, A) for g in groups.values())


# ---------------------------------------------------------- segmentation

def optimal_segmentation(word, A, kmax):
    """Exact minimum of the total code length of `word` cut into at most
    kmax contiguous blocks, each coded by its own enumerative code.

    Cost of a cut into k blocks:
        log2(kmax)                     (how many blocks)
      + log2 C(n-1, k-1)               (where the cuts are)
      + sum of block enumerative codes.
    Dynamic programming over (blocks used, end position). Returns
    (best_total, best_k, cut_positions, table_of_best_by_k).
    """
    n = len(word)
    # prefix counts for O(1) block counts
    symbols = sorted(set(word))
    idx = {s: j for j, s in enumerate(symbols)}
    pref = [[0] * len(symbols)]
    for v in word:
        row = pref[-1][:]
        row[idx[v]] += 1
        pref.append(row)

    cache = {}

    def block(a, b):  # word[a:b]
        key = (a, b)
        if key not in cache:
            cnt = [pref[b][j] - pref[a][j] for j in range(len(symbols))]
            cache[key] = enum_code([c for c in cnt if c], A)
        return cache[key]

    INF = float('inf')
    best = [[INF] * (n + 1) for _ in range(kmax + 1)]
    arg = [[-1] * (n + 1) for _ in range(kmax + 1)]
    best[0][0] = 0.0
    for k in range(1, kmax + 1):
        for b in range(1, n + 1):
            bv, ba = INF, -1
            for a in range(k - 1, b):
                if best[k - 1][a] == INF:
                    continue
                v = best[k - 1][a] + block(a, b)
                if v < bv:
                    bv, ba = v, a
            best[k][b] = bv
            arg[k][b] = ba
    by_k = {}
    for k in range(1, kmax + 1):
        if best[k][n] == INF:
            continue
        total = log2_int(kmax) + log2_int(math.comb(n - 1, k - 1)) + best[k][n]
        cuts = []
        b = n
        kk = k
        while kk > 0:
            a = arg[kk][b]
            cuts.append(a)
            b = a
            kk -= 1
        cuts = sorted(c for c in cuts if c > 0)
        by_k[k] = dict(total=total, cuts=cuts)
    kbest = min(by_k, key=lambda k: by_k[k]['total'])
    return by_k[kbest]['total'], kbest, by_k[kbest]['cuts'], by_k


def optimal_segmentation_np(word, A, kmax):
    """Same optimum as optimal_segmentation, computed with a table of
    log2(m!) values and numpy vectors (float64). Used for long words;
    te_tests.py checks it against the exact integer version."""
    import numpy as np
    n = len(word)
    symbols = sorted(set(word))
    S = len(symbols)
    idx = {s: j for j, s in enumerate(symbols)}
    pref = np.zeros((n + 1, S), dtype=np.int64)
    for t, v in enumerate(word):
        pref[t + 1] = pref[t]
        pref[t + 1, idx[v]] += 1
    lf = np.zeros(n + A + 2)
    for m in range(1, n + A + 2):
        lf[m] = lf[m - 1] + math.log2(m)

    def lcomb(a, b):  # log2 C(a, b), vectorised in a
        return lf[a] - lf[b] - lf[a - b]

    INF = np.inf
    best = np.full((kmax + 1, n + 1), INF)
    arg = np.full((kmax + 1, n + 1), -1, dtype=np.int64)
    best[0, 0] = 0.0
    # block cost for all starts a < b
    for b in range(1, n + 1):
        a = np.arange(0, b)
        ln = b - a
        cnt = pref[b][None, :] - pref[a]
        cost = lcomb(ln + A - 1, np.full_like(ln, A - 1)) + lf[ln] - lf[cnt].sum(axis=1)
        for k in range(1, kmax + 1):
            prev = best[k - 1, :b]
            tot = prev + cost
            j = int(np.argmin(tot))
            best[k, b] = tot[j]
            arg[k, b] = j
    by_k = {}
    for k in range(1, kmax + 1):
        if not np.isfinite(best[k, n]):
            continue
        total = math.log2(kmax) + log2_int(math.comb(n - 1, k - 1)) + float(best[k, n])
        cuts = []
        b = n
        for kk in range(k, 0, -1):
            a = int(arg[kk, b])
            cuts.append(a)
            b = a
        by_k[k] = dict(total=total, cuts=sorted(c for c in cuts if c > 0))
    kbest = min(by_k, key=lambda k: by_k[k]['total'])
    return by_k[kbest]['total'], kbest, by_k[kbest]['cuts'], by_k
