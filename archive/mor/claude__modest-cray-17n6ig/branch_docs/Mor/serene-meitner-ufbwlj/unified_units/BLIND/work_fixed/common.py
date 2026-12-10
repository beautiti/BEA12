"""Common data loading and definitions (blind replication). Colex order only."""
import json, csv, datetime, math, random
from math import comb

INPUT = '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/input/'
WORK = '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work_fixed/'
NREC = 1749
NTR = 1748
TRAIN_LAST = 1400  # transition t is train iff t+1 <= 1400


def rank_colex(x):
    assert all(x[i] < x[i + 1] for i in range(5)) and 1 <= x[0] and x[5] <= 37
    return sum(comb(x[k] - 1, k + 1) for k in range(6))


def zval(x, C):
    return 7 * rank_colex(x) + C - 1


def jval(x, C):
    return sum(1 for v in x if v < C)


def phi_map(x, C):
    y = sorted(list(x) + [C])
    m = [y[0] - 1] + [y[i] - y[i - 1] for i in range(1, 7)] + [37 - y[6]]
    assert sum(m) == 36
    return tuple(m)


def m_to_y(m):
    y = []
    acc = 0
    for i in range(7):
        acc += m[i]
        y.append(acc + 1)
    return y


def in_bounded(x, C):
    Q, W, E, R, T, Y = x
    if not (1 <= Q <= 24 and 2 <= W <= 32 and 3 <= E <= 34 and 4 <= R <= 35 and 7 <= T <= 36 and 11 <= Y <= 37):
        return False
    if W in (29, 30, 31) or T == 8 or Y in (12, 14):
        return False
    return R >= C


def fiber(m):
    """All (x', C') in D with Phi(x', C') = m."""
    y = m_to_y(m)
    out = set()
    for i in range(7):
        rest = y[:i] + y[i + 1:]
        if len(set(rest)) == 6 and y[i] <= 7:   # FIX: C' must be in 1..7 (D)
            out.add((tuple(rest), y[i]))
    return sorted(out)


def load():
    recs = json.load(open(INPUT + 's11.json'))
    rows = list(csv.DictReader(open(INPUT + 'hebrew_timeline_S11.csv', encoding='utf-8-sig')))
    assert len(recs) == NREC and len(rows) == NREC
    R = []
    for n, (r, h) in enumerate(zip(recs, rows)):
        assert r['date'] == h['civil_date']
        x = tuple(r['x']); C = r['C']
        d = datetime.date.fromisoformat(r['date'])
        phi = (d.weekday() + 1) % 7
        assert phi == int(h['phi(Sun=0)'])
        R.append(dict(n=n, date=d, x=x, C=C, z=r['z'], phi=phi,
                      year_kind=h['B_year_kind'], leap=h['B_leap'],
                      month=int(h['B_heb_month_no(Nisan=1)']),
                      holiday=int(h['B_categories'].strip() != '')))
    return R


def classify(R):
    """cls per record (regular/added/replaced) using Sat..Fri weeks."""
    weeks = {}
    for r in R:
        off = (r['phi'] + 1) % 7  # Sat->0 ... Fri->6
        ws = r['date'] - datetime.timedelta(days=off)
        r['week'] = ws
        weeks.setdefault(ws, []).append(r)
    for ws, lst in weeks.items():
        T = len(lst)
        ab = [r for r in lst if r['phi'] not in (2, 6)]
        for r in lst:
            if r['phi'] in (2, 6):
                r['cls'] = 'regular'
        a = len(ab)
        nadd = min(a, max(0, T - 2))
        nrep = a - nadd
        if nrep == 0:
            for r in ab: r['cls'] = 'added'
            continue
        if nadd == 0:
            for r in ab: r['cls'] = 'replaced'
            continue
        slots = [ws, ws + datetime.timedelta(days=3)]
        present = set(r['date'] for r in lst)
        missing = [s for s in slots if s not in present]
        assert missing
        key = sorted(ab, key=lambda r: (min(abs((r['date'] - s).days) for s in missing), r['date']))
        for i, r in enumerate(key):
            r['cls'] = 'replaced' if i < nrep else 'added'


def transitions(R):
    T = []
    for t in range(NTR):
        a, b = R[t], R[t + 1]
        h = (b['date'] - a['date']).days
        nominal = (a['phi'] == 2 and b['phi'] == 6 and h == 4) or (a['phi'] == 6 and b['phi'] == 2 and h == 3)
        reg = 'TUE' if b['phi'] == 2 else ('SAT' if b['phi'] == 6 else 'SHIFTED_OTHER')
        if nominal:
            cl = 'regular'
        elif b['cls'] in ('added', 'replaced'):
            cl = b['cls']
        else:
            cl = None
        T.append(dict(t=t, h=h, nominal=nominal, regime=reg, cls=cl, train=(t + 1 <= TRAIN_LAST)))
    return T


def regime_index(T):
    idx = {'TUE': [], 'SAT': [], 'SHIFTED_OTHER': [], 'all': [], 'cls_regular': [], 'cls_added': [], 'cls_replaced': []}
    for tr in T:
        idx[tr['regime']].append(tr['t'])
        idx['all'].append(tr['t'])
        if tr['cls']:
            idx['cls_' + tr['cls']].append(tr['t'])
    return idx


# ---------------- number theory helpers ----------------
def is_probable_prime(n):
    if n < 2: return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True


def pollard_rho(n):
    if n % 2 == 0: return 2
    rnd = random.Random(n)
    while True:
        c = rnd.randrange(1, n); y = rnd.randrange(2, n); m = 128; g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r): y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n; q = q * abs(x - y) % n
                g = math.gcd(q, n); k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n; g = math.gcd(abs(x - ys), n)
        if g != n: return g


def factorize(n):
    assert n > 0
    f = {}
    for p in range(2, 10000):
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        if n == 1: return f
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1: continue
        if is_probable_prime(m): f[m] = f.get(m, 0) + 1; continue
        d = pollard_rho(m); stack += [d, m // d]
    return f


def divisors_above(f, lo):
    divs = [1]
    for p, e in f.items():
        divs = [d * p ** k for d in divs for k in range(e + 1)]
    return sorted(d for d in divs if d > lo)


def solve_mod_pk(rows, p, k):
    """rows: list of (coeffs..., rhs). Solve A u = b over Z/p^k by diagonalisation
    (full pivoting on minimal p-adic valuation, row ops + column ops on coefficient part).
    Returns (consistent, log_p(#solutions), None)."""
    mod = p ** k
    u = len(rows[0]) - 1
    A = [[c % mod for c in r] for r in rows]
    n = len(A)

    def val(v):
        v %= mod
        if v == 0: return k
        e = 0
        while v % p == 0: v //= p; e += 1
        return e
    rcur = 0
    cols = list(range(u))
    logc = 0
    while rcur < n and cols:
        best = None
        for i in range(rcur, n):
            for c in cols:
                if A[i][c]:
                    v = val(A[i][c])
                    if best is None or v < best[0]:
                        best = (v, i, c)
            if best and best[0] == 0: break
        if best is None: break
        v, i, c = best
        A[rcur], A[i] = A[i], A[rcur]
        pk = p ** v
        winv = pow(A[rcur][c] // pk, -1, mod)
        for i2 in range(rcur + 1, n):
            e = A[i2][c]
            if e:
                f = (e // pk) * winv % mod
                A[i2] = [(a - f * b) % mod for a, b in zip(A[i2], A[rcur])]
        # column ops: clear the rest of pivot row (coeff part only); valuations >= v
        for c2 in cols:
            if c2 != c and A[rcur][c2]:
                f = (A[rcur][c2] // pk) * winv % mod
                for rr in range(n):
                    A[rr][c2] = (A[rr][c2] - f * A[rr][c]) % mod
        if val(A[rcur][u]) < v: return False, None, None
        logc += v
        cols.remove(c)
        rcur += 1
    for i in range(rcur, n):
        if A[i][u] % mod: return False, None, None
    logc += k * len(cols)
    return True, logc, None


def solve_linear_mod(rows, fact):
    """Solve over Z/M, M = prod p^e. Returns (consistent, log10 #solutions approx, unique solution or None)."""
    total_log = 0.0
    sols = []
    for p, e in fact.items():
        ok, lc, _ = solve_mod_pk(rows, p, e)
        if not ok: return False, None, None
        total_log += lc * math.log10(p)
        sols.append((p, e, lc))
    unique = all(lc == 0 for (_, _, lc) in sols)
    sol = None
    if unique:
        M = 1
        for p, e in fact.items(): M *= p ** e
        sol = unique_solution(rows, fact)
    return True, total_log, sol


def unique_solution(rows, fact):
    """When unique mod each p^e, find it by elimination mod p^e (all pivots units) and CRT."""
    u = len(rows[0]) - 1
    res = [0] * u; Mtot = 1
    for p, e in fact.items():
        mod = p ** e
        A = [[c % mod for c in r] for r in rows]
        n = len(A); r0 = 0; pc = []
        for c in range(u):
            pi = None
            for i in range(r0, n):
                if A[i][c] % p:
                    pi = i; break
            assert pi is not None
            A[r0], A[pi] = A[pi], A[r0]
            inv = pow(A[r0][c], -1, mod)
            A[r0] = [a * inv % mod for a in A[r0]]
            for i2 in range(n):
                if i2 != r0 and A[i2][c]:
                    f = A[i2][c]
                    A[i2] = [(a - f * b) % mod for a, b in zip(A[i2], A[r0])]
            r0 += 1
        s = [A[i][u] for i in range(u)]
        # CRT
        for i in range(u):
            res[i] = crt(res[i], Mtot, s[i], mod)
        Mtot *= mod
    # verify
    for r in rows:
        assert (sum(a * b for a, b in zip(r[:u], res)) - r[u]) % Mtot == 0
    return res


def crt(a1, m1, a2, m2):
    if m1 == 1: return a2 % m2
    inv = pow(m1, -1, m2)
    return (a1 + m1 * ((a2 - a1) * inv % m2)) % (m1 * m2)
