"""Investigation 2 - algorithm library (exact integer / Fraction / GF(2) arithmetic only).
Every algorithm here is validated on synthetic sequences with a planted answer in i2_selftest.py
before it is applied to the data."""
import itertools, zlib, bz2, lzma
from fractions import Fraction as Fr
from decimal import Decimal, getcontext, ROUND_DOWN
from math import gcd
import numpy as np

getcontext().prec = 130

def d50(x):
    if isinstance(x, (int, Fr)):
        x = Fr(x); x = Decimal(x.numerator) / Decimal(x.denominator)
    out = format(x.quantize(Decimal(1).scaleb(-50), rounding=ROUND_DOWN), "f")
    if out.startswith("-") and set(out[1:]) <= set("0."): out = out[1:]
    return out

def factorize(n):
    """trial division; returns {p: e}"""
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def crt_pair(r1, m1, r2, m2):
    """solve x = r1 (mod m1), x = r2 (mod m2); return (r, lcm) or None"""
    g = gcd(m1, m2)
    if (r2 - r1) % g: return None
    l = m1 // g * m2
    k = ((r2 - r1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g) if m2 // g > 1 else 0
    return ((r1 + m1 * k) % l, l)

# ---------------- modular affine recurrences, complete by prime-power brute force ----------------
def affine1_solutions_mod_q(seq, pairs, q):
    """all (a,b) in Z_q^2 with seq[t+1] = a*seq[t] + b (mod q) for every t in pairs"""
    x = np.array([seq[t] % q for t in pairs], dtype=np.int64); y = np.array([seq[t + 1] % q for t in pairs], dtype=np.int64)
    sols = []
    for a in range(q):
        r = (y - a * x) % q
        if np.all(r == r[0]): sols.append((a, int(r[0])))
    return sols

def affine2_solutions_mod_q(seq, idx, q):
    """all (a,b,c) in Z_q^3 with seq[t+1] = a*seq[t] + b*seq[t-1] + c (mod q) for every t in idx (t>=1)"""
    x1 = np.array([seq[t] % q for t in idx], dtype=np.int64); x0 = np.array([seq[t - 1] % q for t in idx], dtype=np.int64)
    y = np.array([seq[t + 1] % q for t in idx], dtype=np.int64)
    sols = []
    for a in range(q):
        ya = (y - a * x1) % q
        for b in range(q):
            r = (ya - b * x0) % q
            if np.all(r == r[0]): sols.append((a, b, int(r[0])))
    return sols

def holds1(seq, pairs, a, b, m):
    return all((a * seq[t] + b - seq[t + 1]) % m == 0 for t in pairs)

def holds2(seq, idx, a, b, c, m):
    return all((a * seq[t] + b * seq[t - 1] + c - seq[t + 1]) % m == 0 for t in idx)

def rational_affine1(seq, pairs):
    """exact rational (a,b) from the first two usable pairs, then verification"""
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            t, s = pairs[i], pairs[j]
            if seq[t] != seq[s]:
                a = Fr(seq[t + 1] - seq[s + 1], seq[t] - seq[s]); b = seq[t + 1] - a * seq[t]
                return a, b
    return None

def rational_affine2(seq, idx):
    """exact rational (a,b,c) from the first three independent equations"""
    rows = []
    for t in idx:
        rows.append([Fr(seq[t]), Fr(seq[t - 1]), Fr(1), Fr(seq[t + 1])])
        if len(rows) >= 3:
            M = [r[:] for r in rows[-3:]]
            try:
                for c in range(3):
                    p = next(i for i in range(c, 3) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
                    for i in range(3):
                        if i != c and M[i][c] != 0:
                            f = M[i][c] / M[c][c]; M[i] = [u - f * v for u, v in zip(M[i], M[c])]
                return tuple(M[i][3] / M[i][i] for i in range(3))
            except StopIteration:
                continue
    return None

# ---------------- GF(2) ----------------
def bits(v, w=24): return [(v >> (w - 1 - k)) & 1 for k in range(w)]       # big-endian, bit 0 = most significant

def gf2_solve(rows, rhs, nvar):
    """rows: list of int bitmasks over nvar unknowns; rhs: list of 0/1. Returns (consistent, rank, one_solution_mask)."""
    piv = {}   # pivot bit -> (row mask, rhs)
    for r, b in zip(rows, rhs):
        for p in sorted(piv, reverse=True):
            if (r >> p) & 1: r ^= piv[p][0]; b ^= piv[p][1]
        if r == 0:
            if b: return False, len(piv), None
            continue
        p = r.bit_length() - 1
        for q in list(piv):                        # keep reduced
            if (piv[q][0] >> p) & 1: piv[q] = (piv[q][0] ^ r, piv[q][1] ^ b)
        piv[p] = (r, b)
    sol = 0
    for p in sorted(piv):                          # free variables = 0
        r, b = piv[p]
        v = b ^ (bin((r & ~(1 << p)) & sol).count("1") & 1)
        if v: sol |= 1 << p
    return True, len(piv), sol

def gf2_eval(mask, rowmask): return bin(mask & rowmask).count("1") & 1

def affine_gf2_rows(vec_bits):
    """unknown order: [x bits..., constant]; returns bitmask with constant at position 0"""
    m = 1
    for k, bt in enumerate(vec_bits):
        if bt: m |= 1 << (len(vec_bits) - k)
    return m

def berlekamp_massey(s):
    """GF(2) BM. Returns (L, C) with C a list of 0/1 coefficients C[0]=1, s[n] = sum_{i=1..L} C[i] s[n-i]."""
    n = len(s); C = [1] + [0] * n; B = [1] + [0] * n; L = 0; m = 1
    for i in range(n):
        d = s[i]
        for j in range(1, L + 1): d ^= C[j] & s[i - j]
        if d == 0: m += 1; continue
        T = C[:]
        for j in range(m, n + 1): C[j] ^= B[j - m]
        if 2 * L <= i: L = i + 1 - L; B = T; m = 1
        else: m += 1
    return L, C[:L + 1]

def lfsr_predict_next(history, C):
    L = len(C) - 1; v = 0
    for j in range(1, L + 1): v ^= C[j] & history[-j]
    return v

# ---------------- relations among consecutive triples ----------------
def triple_relations_exhaustive(seq, idx, bound, mod=None):
    """all (a,b,c) with |.|<=bound, not all 0, and d fixed by the first triple, such that
    a*s[t]+b*s[t+1]+c*s[t+2]+d = 0 (mod `mod`, or over Z if mod is None) for all t in idx."""
    t0 = idx[0]; found = []; tried = 0
    arr = [(seq[t], seq[t + 1], seq[t + 2]) for t in idx]
    for a in range(-bound, bound + 1):
        for b in range(-bound, bound + 1):
            for c in range(-bound, bound + 1):
                if a == b == c == 0: continue
                if mod and a % mod == 0 and b % mod == 0 and c % mod == 0: continue   # degenerate: holds for every sequence
                tried += 1
                d = -(a * arr[0][0] + b * arr[0][1] + c * arr[0][2])
                if mod: d %= mod
                ok = True
                for u, v, w in arr:
                    val = a * u + b * v + c * w + d
                    if (val % mod if mod else val) != 0: ok = False; break
                if ok: found.append((a, b, c, d))
    return found, tried

def lll(B, delta=Fr(3, 4)):
    """exact LLL on integer row basis B (list of lists)"""
    B = [list(map(int, r)) for r in B]; n = len(B)
    def dot(u, v): return sum(x * y for x, y in zip(u, v))
    def gso(B):
        Bs = []; mu = [[Fr(0)] * n for _ in range(n)]
        for i in range(n):
            v = [Fr(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = Fr(dot(B[i], Bs[j])) / dot(Bs[j], Bs[j]) if dot(Bs[j], Bs[j]) else Fr(0)
                v = [x - mu[i][j] * y for x, y in zip(v, Bs[j])]
            Bs.append(v)
        return Bs, mu
    Bs, mu = gso(B); k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                B[k] = [x - q * y for x, y in zip(B[k], B[j])]
                Bs, mu = gso(B)
        if dot(Bs[k], Bs[k]) >= (delta - mu[k][k - 1] ** 2) * dot(Bs[k - 1], Bs[k - 1]): k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]; Bs, mu = gso(B); k = max(k - 1, 1)
    return B

def lll_triple_relations(seq, sub_idx, mod, weight):
    """lattice of (a,b,c,d) with a*s[t]+b*s[t+1]+c*s[t+2]+d = 0 (mod mod) on sub_idx; returns reduced relations"""
    m = len(sub_idx)
    rows = []
    for var in range(4):
        tail = []
        for t in sub_idx:
            coef = (seq[t], seq[t + 1], seq[t + 2], 1)[var]
            tail.append(weight * coef)
        rows.append([1 if i == var else 0 for i in range(4)] + tail)
    for j in range(m):
        rows.append([0, 0, 0, 0] + [weight * mod if i == j else 0 for i in range(m)])
    R = lll(rows)
    rel = [r[:4] for r in R if all(x == 0 for x in r[4:]) and any(x % mod for x in r[:3])]   # exclude degenerate a=b=c=0 (mod)
    rel.sort(key=lambda r: sum(x * x for x in r))
    return rel

# ---------------- compression and entropy ----------------
def compressed_sizes(data: bytes):
    return {"zlib_9": len(zlib.compress(data, 9)), "bz2_9": len(bz2.compress(data, 9)),
            "lzma_9e": len(lzma.compress(data, preset=9 | lzma.PRESET_EXTREME))}

def entropy_exact(counts):
    """plug-in entropy H = log2(n) - (1/n) sum c log2 c ; returns (counts, 50-digit value)"""
    n = sum(counts); L2 = lambda v: Decimal(v).ln() / Decimal(2).ln()
    H = L2(n) - sum(Decimal(c) * L2(c) for c in counts if c > 0) / Decimal(n)
    return d50(H)

# ---------------- symbolic search over a finite pre-registered grammar ----------------
OPS = [("+", np.add), ("-", np.subtract), ("min", np.minimum), ("max", np.maximum)]
def symbolic_search(terms, names, Y, pre=8):
    """Grammar (pre-registered): E1 = terminal; E2 = op(E1,E1); E3 = op(E2,E1) or (E1 - E2);
    ops = + - min max; each expression is evaluated raw and wrapped mod 32.
    terms: (T, n) int array; Y: (n,) target. Returns (matches, number_of_(expression,wrap)_evaluations)."""
    T = np.asarray(terms, dtype=np.int64); nT, n = T.shape; Y = np.asarray(Y, dtype=np.int64)
    matches = []; count = 0
    def check(R, label_fn, rows_idx=None):
        nonlocal count
        count += 2 * R.shape[0]
        for wrap in ("raw", "mod32"):
            RR = R if wrap == "raw" else R % 32
            ok = np.where((RR == Y[None, :]).all(axis=1))[0]
            for i in ok: matches.append(label_fn(i) + ("" if wrap == "raw" else " mod 32"))
    check(T, lambda i: names[i])
    E2 = []; E2lab = []
    for on, f in OPS:
        R = f(T[:, None, :], T[None, :, :]).reshape(nT * nT, n); E2.append(R)
        E2lab += [f"({names[i]} {on} {names[j]})" for i in range(nT) for j in range(nT)]
    E2 = np.vstack(E2); check(E2, lambda i: E2lab[i])
    # depth 3 with a first-rows prefilter, then full verification of survivors
    nE = E2.shape[0]; Yp = Y[:pre]
    forms = [(on, f, False) for on, f in OPS] + [("-", np.subtract, True)]
    for on, f, rev in forms:
        for k in range(nT):
            t3 = T[k]
            Rp = f(t3[None, :pre], E2[:, :pre]) if rev else f(E2[:, :pre], t3[None, :pre])
            count += 2 * nE
            for wrap in ("raw", "mod32"):
                RRp = Rp if wrap == "raw" else Rp % 32
                cand = np.where((RRp == Yp[None, :]).all(axis=1))[0]
                for i in cand:
                    full = f(t3, E2[i]) if rev else f(E2[i], t3)
                    if wrap == "mod32": full = full % 32
                    if np.array_equal(full, Y):
                        lab = f"({names[k]} - {E2lab[i]})" if rev else f"({E2lab[i]} {on} {names[k]})"
                        matches.append(lab + ("" if wrap == "raw" else " mod 32"))
    return matches, count

def eval_expression_on(terms_test, names, expr):
    """re-evaluate a matched expression string on test terminals (safe: only names, ops, mod)"""
    env = {nm: np.asarray(terms_test[i], dtype=np.int64) for i, nm in enumerate(names)}
    e = expr.replace(" mod 32", "")
    wrap = expr.endswith(" mod 32")
    def ev(s):
        s = s.strip()
        if s in env: return env[s]
        assert s[0] == "(" and s[-1] == ")"
        inner = s[1:-1]; depth = 0
        for i, ch in enumerate(inner):
            if ch == "(": depth += 1
            elif ch == ")": depth -= 1
            elif depth == 0 and inner[i:i + 3] in (" + ", " - "):
                l, op, r = inner[:i], inner[i + 1], inner[i + 3:]
                return ev(l) + ev(r) if op == "+" else ev(l) - ev(r)
            elif depth == 0 and inner[i:i + 5] in (" min ", " max "):
                l, op, r = inner[:i], inner[i + 1:i + 4], inner[i + 5:]
                return np.minimum(ev(l), ev(r)) if op == "min" else np.maximum(ev(l), ev(r))
        raise ValueError(s)
    r = ev(e)
    return r % 32 if wrap else r

def triple_relations_mod_q_complete(seq, idx, q):
    """ALL (a,b,c,d) in Z_q^4 with (a,b,c) != 0 (mod q) and a*s[t]+b*s[t+1]+c*s[t+2]+d = 0 (mod q) for every t in idx.
    Complete: every (a,b,c) is tried; d is then forced by the first triple."""
    u = np.array([seq[t] % q for t in idx], dtype=np.int64); v = np.array([seq[t + 1] % q for t in idx], dtype=np.int64)
    w = np.array([seq[t + 2] % q for t in idx], dtype=np.int64); sols = []
    for a in range(q):
        ua = a * u
        for b in range(q):
            uv = ua + b * v
            for c in range(q):
                if a == 0 and b == 0 and c == 0: continue
                r = (uv + c * w) % q
                if np.all(r == r[0]): sols.append((a, b, c, int((-r[0]) % q)))
    return sols

def rank_over_Q(rows):
    M = [[Fr(x) for x in r] for r in rows]; rk = 0; ncol = len(M[0])
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
