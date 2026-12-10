"""Module P3-ext: LCG, QCG, GF(2) operators on z. Identical functions applied to planted controls and to S11."""
import sys, json, math
sys.path.insert(0, '/tmp/claude-0/-home-user/47368e64-f8c9-5e9d-a5a8-8b5ad0cca52c/scratchpad/blind/work_fixed')
from common import *

MAX_DIVS = 20000


def candidates_from_gcd(g, maxz):
    if g == 0:
        return 'degenerate(g=0)', []
    f = factorize(g)
    divs = divisors_above(f, maxz)
    return {str(p): e for p, e in f.items()}, divs


# ---------------- P3-ext.1 LCG ----------------
def lcg_analyze(z, tlist, maxz):
    P = [(z[t], z[t + 1]) for t in tlist]
    g = 0
    for i in range(len(P) - 3):
        (xa, ya), (xb, yb), (xc, yc), (xd, yd) = P[i:i + 4]
        det = (ya - yb) * (xc - xd) - (yc - yd) * (xa - xb)
        g = math.gcd(g, det)
    fac, divs = candidates_from_gcd(g, maxz)
    consistent = []
    tested = 0
    for M in divs[:MAX_DIVS]:
        tested += 1
        rows = [(x, 1, y) for x, y in P]
        ok, lg, sol = solve_linear_mod(rows, factorize(M))
        if ok:
            consistent.append(dict(M=M, log10_nsol=lg, unique=sol is not None, a_c=sol))
    return dict(n_pairs=len(P), n_quads=max(0, len(P) - 3), g=g, g_factorization=fac,
                n_divisors_above_maxz=len(divs) if isinstance(divs, list) else 0, tested=tested,
                consistent=consistent)


# ---------------- P3-ext.2 QCG ----------------
def det4(m):
    # Bareiss fraction-free determinant
    a = [row[:] for row in m]
    n = 4; sign = 1; prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            sw = None
            for i in range(k + 1, n):
                if a[i][k] != 0: sw = i; break
            if sw is None: return 0
            a[k], a[sw] = a[sw], a[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def quad_indices(n, mode):
    q = [(i, i + 1, i + 2, i + 3) for i in range(n - 3)]
    if mode == 'consecutive':
        return q
    # mode = 5000
    s = 2
    while len(q) < 5000:
        added = False
        for i in range(n - 3 * s):
            q.append((i, i + s, i + 2 * s, i + 3 * s)); added = True
            if len(q) >= 5000: break
        if not added: break
        s += 1
    return q[:5000]


QCG_MODS = [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (7, 1), (7, 2), (11, 1), (17, 1), (37, 1), (613, 1), (1889, 1)]


def qcg_analyze(z, tlist, maxz, mode, table=True):
    P = [(z[t], z[t + 1]) for t in tlist]
    rows = [(x * x, x, 1, y) for x, y in P]
    res = dict(n_pairs=len(P))
    if table:
        tab = {}
        for p, e in QCG_MODS:
            ok, lc, _ = solve_mod_pk(rows, p, e)
            tab[str(p ** e)] = dict(solvable=ok, n_solutions=(p ** lc if ok else 0), unique=(ok and lc == 0))
        res['solvability'] = tab
    Q = quad_indices(len(P), mode)
    G = 0
    for qd in Q:
        m = [[P[i][0] ** 2, P[i][0], 1, P[i][1]] for i in qd]
        G = math.gcd(G, det4(m))
    fac, divs = candidates_from_gcd(G, maxz)
    consistent = []
    for M in divs[:MAX_DIVS]:
        ok, lg, sol = solve_linear_mod(rows, factorize(M))
        if ok:
            consistent.append(dict(M=M, log10_nsol=lg, unique=sol is not None, coeffs=sol))
    res.update(n_quads=len(Q), G2=G, G2_factorization=fac, n_divisors_above_maxz=len(divs) if isinstance(divs, list) else 0,
               consistent=consistent)
    return res


# ---------------- P3-ext.3 GF(2) ----------------
NB = 24
MASK = (1 << NB) - 1


def berlekamp_massey(s):
    """s: list of bits. Returns (L, C) with C connection polynomial as int (bit i = coeff of x^i)."""
    C, Bp = 1, 1
    L, m = 0, 1
    for n in range(len(s)):
        d = s[n]
        Ci = C >> 1; i = 1
        while Ci:
            if Ci & 1: d ^= s[n - i]
            Ci >>= 1; i += 1
        if d == 0:
            m += 1
        elif 2 * L <= n:
            Tm = C; C ^= Bp << m; L = n + 1 - L; Bp = Tm; m = 1
        else:
            C ^= Bp << m; m += 1
    return L, C


def reciprocal(C, L):
    r = 0
    for i in range(L + 1):
        if (C >> i) & 1: r |= 1 << (L - i)
    return r


def pdeg(a): return a.bit_length() - 1


def pmod(a, b):
    db = pdeg(b)
    while a and pdeg(a) >= db: a ^= b << (pdeg(a) - db)
    return a


def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1; b >>= 1
    return r


def pgcd(a, b):
    while b: a, b = b, pmod(a, b)
    return a


def pdiv(a, b):
    q = 0; db = pdeg(b)
    while a and pdeg(a) >= db:
        s = pdeg(a) - db; q |= 1 << s; a ^= b << s
    assert a == 0
    return q


def plcm(a, b): return pdiv(pmul(a, b), pgcd(a, b))


def pstr(a):
    t = [('x^%d' % i if i > 1 else ('x' if i == 1 else '1')) for i in range(pdeg(a), -1, -1) if (a >> i) & 1]
    return '+'.join(t)


def rank_gf2(vecs):
    basis = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    return len(basis)


def apply_cols(cols, v):
    r = 0; j = 0
    while v:
        if v & 1: r ^= cols[j]
        v >>= 1; j += 1
    return r


def solve_matrix(pairs):
    """Find L (as columns) with L v = w for all pairs, if rank 24 and consistent."""
    basis = {}  # pivot -> (v, w)
    consistent = True
    for v, w in pairs:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                bv, bw = basis[h]; v ^= bv; w ^= bw
            else:
                basis[h] = (v, w); break
        if v == 0 and w != 0: consistent = False
    if len(basis) < NB or not consistent: return None
    # full reduction
    piv = sorted(basis)
    for h in piv:
        v, w = basis[h]
        for h2 in piv:
            if h2 < h and (v >> h2) & 1:
                pass
    # Gauss-Jordan from low to high
    for h in sorted(basis):
        v, w = basis[h]
        for h2 in sorted(basis):
            if h2 != h:
                v2, w2 = basis[h2]
                if (v2 >> h) & 1: basis[h2] = (v2 ^ v, w2 ^ w)
    cols = [0] * NB
    for h, (v, w) in basis.items():
        assert v == 1 << h
        cols[h] = w
    return cols


def minpoly_matrix(cols):
    m = 1
    for i in range(NB):
        # Krylov of e_i
        vecs = []  # list of (reduced vector, combination polynomial)
        basis = {}
        v = 1 << i; k = 0
        while True:
            comb = 1 << k
            w = v
            while w:
                h = w.bit_length() - 1
                if h in basis:
                    bw, bc = basis[h]; w ^= bw; comb ^= bc
                else:
                    break
            if w == 0:
                m = plcm(m, comb); break
            basis[w.bit_length() - 1] = (w, comb)
            v = apply_cols(cols, v); k += 1
    return m


def gf2_regime(z, tlist):
    V = [z[t] for t in tlist]; W = [z[t + 1] for t in tlist]
    r1 = rank_gf2(V); r2 = rank_gf2([(w << NB) | v for v, w in zip(V, W)])
    return dict(n=len(tlist), rank_V=r1, rank_VW=r2, L_exists=(r1 == r2))


def bm_lanes(z):
    out = []
    poly = 1
    for b in range(NB):
        s = [(v >> b) & 1 for v in z]
        L, C = berlekamp_massey(s)
        out.append(L)
        poly = plcm(poly, reciprocal(C, L)) if L > 0 else poly
    return out, poly


def xorshift24(v):
    v ^= (v << 7) & MASK; v ^= v >> 9; v ^= (v << 8) & MASK
    return v


def lfsr24(v):
    f = ((v >> 23) ^ (v >> 22) ^ (v >> 21) ^ (v >> 16)) & 1
    return ((v << 1) | f) & MASK


def gf2_control(step, z0):
    v = z0 & MASK
    assert v
    seq = [v]
    for _ in range(NTR): seq.append(step(seq[-1]))
    true_cols = [step(1 << j) for j in range(NB)]
    # linearity check of step
    pairs = [(seq[t], seq[t + 1]) for t in range(NTR)]
    rec = solve_matrix(pairs)
    lanes, poly = bm_lanes(seq)
    mp = minpoly_matrix(true_cols)
    reg = gf2_regime(seq, list(range(NTR)))
    ok = (rec == true_cols) and (poly == mp) and reg['L_exists']
    return dict(matrix_recovered=(rec == true_cols), bm_lanes=lanes, bm_lcm_poly=pstr(poly), minpoly_L=pstr(mp),
                minpoly_match=(poly == mp), ranks=reg, passed=ok)


def run():
    R = load(); classify(R); T = transitions(R); idx = regime_index(T)
    z = [r['z'] for r in R]
    maxz = max(z)
    out = {'maxz_S11': maxz}
    regimes = ['TUE', 'SAT', 'SHIFTED_OTHER', 'all', 'cls_regular', 'cls_added', 'cls_replaced']

    # ======= P3-ext.1 control =======
    M = 2324784
    a1, c1, a2, c2 = 1103515245 % M, 12345, 69069, 1013904223 % M
    while math.gcd(a1, M) != 1: a1 += 1
    while math.gcd(a2, M) != 1: a2 += 1
    zc = [z[0] % M]
    for tr in T:
        a, c = (a1, c1) if tr['regime'] == 'TUE' else (a2, c2)
        zc.append((a * zc[-1] + c) % M)
    cidx = dict(idx); cidx['NON_TUE'] = [tr['t'] for tr in T if tr['regime'] != 'TUE']
    mzc = max(zc)
    ctrl = {}
    passed = True
    for rg, exp in [('TUE', [a1, c1]), ('SAT', [a2, c2]), ('SHIFTED_OTHER', [a2, c2]), ('NON_TUE', [a2, c2])]:
        res = lcg_analyze(zc, cidx[rg], mzc)
        good = len(res['consistent']) == 1 and res['consistent'][0]['M'] == M and res['consistent'][0]['a_c'] == exp
        res['recovered'] = good; passed &= good
        ctrl[rg] = res
    out['P3_1_control'] = dict(M=M, a1=a1, c1=c1, a2=a2, c2=c2, maxz=mzc, results=ctrl, passed=passed)
    print('P3.1 control', passed, flush=True)
    s11 = {}
    if passed:
        for rg in regimes:
            s11[rg] = lcg_analyze(z, idx[rg], maxz)
            print('LCG', rg, s11[rg]['g'], len(s11[rg]['consistent']), flush=True)
    out['P3_1_S11'] = s11

    # ======= P3-ext.2 control =======
    Mq = 16211383
    assert is_probable_prime(Mq)
    co = {'TUE': (3, 5, 7), 'SAT': (11, 13, 17), 'SHIFTED_OTHER': (19, 23, 29)}
    zq = [z[0] % Mq]
    for tr in T:
        A2, A1, C0 = co[tr['regime']]
        x = zq[-1]
        zq.append((A2 * x * x + A1 * x + C0) % Mq)
    mzq = max(zq)
    ctrl = {}; passed2 = True
    for rg in ['TUE', 'SAT', 'SHIFTED_OTHER']:
        mode = 'consecutive' if rg == 'SHIFTED_OTHER' else '5000'
        res = qcg_analyze(zq, idx[rg], mzq, mode, table=False)
        good = len(res['consistent']) == 1 and res['consistent'][0]['M'] == Mq and res['consistent'][0]['coeffs'] == list(co[rg])
        res['recovered'] = good; passed2 &= good
        ctrl[rg] = res
    out['P3_2_control'] = dict(M=Mq, coeffs=co, maxz=mzq, results=ctrl, passed=passed2)
    print('P3.2 control', passed2, flush=True)
    s11 = {}
    if passed2:
        for rg in regimes:
            mode = '5000' if rg in ('TUE', 'SAT') else 'consecutive'
            s11[rg] = qcg_analyze(z, idx[rg], maxz, mode)
            print('QCG', rg, s11[rg]['G2'], len(s11[rg]['consistent']), flush=True)
    out['P3_2_S11'] = s11

    # ======= P3-ext.3 =======
    cx = gf2_control(xorshift24, z[0]); cl = gf2_control(lfsr24, z[0])
    passed3 = cx['passed'] and cl['passed']
    out['P3_3_control'] = dict(xorshift24=cx, lfsr24=cl, passed=passed3)
    print('P3.3 control', passed3, cx['passed'], cl['passed'], flush=True)
    s11 = {}
    if passed3:
        lanes, poly = bm_lanes(z)
        s11['bm_lanes'] = lanes
        s11['bm_lcm_degree'] = pdeg(poly)
        s11['regimes'] = {rg: gf2_regime(z, idx[rg]) for rg in regimes}
        print('BM', lanes, s11['regimes'], flush=True)
    out['P3_3_S11'] = s11
    json.dump(out, open(WORK + 'p3ext.json', 'w'), indent=1, default=str)


if __name__ == '__main__':
    run()
