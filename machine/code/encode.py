"""Task b-1: alphabet and encoding. Full enumeration of all 16,273,488 states --
not a sample. Builds Phi, Psi, Psi^-1, Amat_j = Dif*Perm_j + off, rank, z, f
and checks every acceptance number of section b-1 against the corpus.
"""
import itertools, os, sys, time
from math import comb
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
from common import N_MAX, K_CH, C_MAX

T0 = time.time()
def P(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)

FAIL = []
def chk(name, got, want):
    ok = got == want
    if not ok:
        FAIL.append(name)
    print("  %-5s %-52s got %-22s want %s" % ("PASS" if ok else "FAIL", name,
          str(got)[:22], str(want)[:40]), flush=True)

# ---------------------------------------------------------------- matrices
Dif = np.zeros((8, 7), dtype=np.int64)
for i in range(7):
    Dif[i, i] += 1
    if i:
        Dif[i, i - 1] -= 1
Dif[7, 6] = -1
off = np.zeros(8, dtype=np.int64); off[0] = -1; off[7] = N_MAX

def Perm(j):
    """(x1..x6, C) -> (x1..xj, C, x_{j+1}..x6): puts C in place j+1."""
    Pm = np.zeros((7, 7), dtype=np.int64)
    for r, c in enumerate(list(range(j)) + [6] + list(range(j, 6))):
        Pm[r, c] = 1
    return Pm

Amat = [Dif @ Perm(j) for j in range(7)]

print("=" * 78)
print("b-1  ALPHABET AND ENCODING -- full enumeration of D")
print("=" * 78)

# ---------------------------------------------------------------- 1. enumerate D
P("generating all C(37,6) ascending chains ...")
X = np.fromiter(itertools.chain.from_iterable(
        itertools.combinations(range(1, N_MAX + 1), K_CH)),
        dtype=np.int16, count=comb(N_MAX, K_CH) * K_CH).reshape(-1, K_CH)
M = X.shape[0]
P("chains: %d   (|D| = 7 * that = %d)" % (M, 7 * M))
chk("|chains| = C(37,6)", M, comb(N_MAX, K_CH))
chk("|D| = 7*C(37,6)", 7 * M, 16273488)

# ---------------------------------------------------------------- 2. rank, z
P("rank (colex) over all chains ...")
CB = np.zeros((N_MAX + 1, K_CH + 1), dtype=np.int64)
for n in range(N_MAX + 1):
    for k in range(K_CH + 1):
        CB[n, k] = comb(n, k)
rank = np.zeros(M, dtype=np.int64)
for k in range(1, K_CH + 1):
    rank += CB[X[:, k - 1].astype(np.int64) - 1, k]
srank = np.sort(rank)
chk("rank is a bijection onto [0, 2324783]",
    bool((srank == np.arange(M, dtype=np.int64)).all()), True)
chk("rank range", (int(rank.min()), int(rank.max())), (0, M - 1))
# z = 7*rank + C - 1 is then a bijection D -> [0, 16273487] by construction;
# verified here on the z mod 7 law for every state
zmod_ok = True
for C in range(1, C_MAX + 1):
    zmod_ok &= bool((((7 * rank + C - 1) % 7) == C - 1).all())
chk("z mod 7 = C - 1 on all of D", zmod_ok, True)
chk("z range", (0, int(7 * rank.max() + C_MAX - 1)), (0, 16273487))

# ---------------------------------------------------------------- 3. Phi, j, Amat_j
P("Phi, j and the matrix identity, per C ...")
B37 = (np.int64(37) ** np.arange(8, dtype=np.int64))
keys_all = np.empty(7 * M, dtype=np.int64)
jcount = np.zeros(7, dtype=np.int64)
mat_mismatch = 0
psi_mismatch = 0
dup_keys = []
X64 = X.astype(np.int64)

for C in range(1, C_MAX + 1):
    j = (X64 < C).sum(axis=1)                       # j = #{x_i < C}
    np.add.at(jcount, np.arange(7), np.bincount(j, minlength=7))
    # y = sort(x + [C]) built by inserting C at place j
    y = np.empty((M, 7), dtype=np.int64)
    for i in range(7):
        lo = X64[:, i] if i < K_CH else np.zeros(M, dtype=np.int64)
        hi = X64[:, i - 1] if i >= 1 else np.zeros(M, dtype=np.int64)
        y[:, i] = np.where(i < j, lo, np.where(i == j, C, hi))
    assert bool((np.diff(y, axis=1) >= 0).all()), "y not ascending for C=%d" % C
    m = np.empty((M, 8), dtype=np.int64)
    m[:, 0] = y[:, 0] - 1
    m[:, 1:7] = np.diff(y, axis=1)
    m[:, 7] = N_MAX - y[:, 6]
    assert bool((m.sum(axis=1) == 36).all()) and bool((m >= 0).all())

    # the matrix route, per cell: m = Amat_j @ (x,C) + off
    u = np.concatenate([X64, np.full((M, 1), C, dtype=np.int64)], axis=1)
    for jj in range(7):
        sel = (j == jj)
        if not sel.any():
            continue
        mat_mismatch += int((u[sel] @ Amat[jj].T + off != m[sel]).any(axis=1).sum())

    # Psi^-1 o Psi = id, vectorised
    ycum = 1 + np.cumsum(m[:, :7], axis=1)
    Cback = ycum[np.arange(M), j]
    mask = np.ones((M, 7), dtype=bool); mask[np.arange(M), j] = False
    xback = ycum[mask].reshape(M, 6)
    psi_mismatch += int((Cback != C).sum() + (xback != X64).any(axis=1).sum())

    k = m @ B37
    keys_all[(C - 1) * M:C * M] = k
    dup_keys.append(k[(m[:, 1:7] == 0).any(axis=1)])
    P("  C=%d done" % C)

chk("Phi = Dif*Perm_j*(x,C) + off on all of D (mismatches)", mat_mismatch, 0)
chk("Psi^-1 o Psi = id on all of D (mismatches)", psi_mismatch, 0)
# the corpus (U05.10241) states only the two endpoints: {0: 9990681, ..., 6: 1}.
# The five middle values are not in the corpus and are computed here.
chk("|D_j| j=0  (corpus)", int(jcount[0]), 9990681)
chk("|D_j| j=6  (corpus)", int(jcount[6]), 1)
print("       |D_j| full (j=1..5 computed here, not in the corpus): %s" %
      {i: int(jcount[i]) for i in range(7)})
chk("sum |D_j|", int(jcount.sum()), 16273488)

# ---------------------------------------------------------------- 4. S and f
P("distinct m and the fibre sizes ...")
uk, cnt = np.unique(keys_all, return_counts=True)
S_size = int(uk.size)
chk("|S| = |Im Phi|", S_size, 10898616)
chk("|S| closed form  C(37,7)-C(30,7)+7*C(36,5)", S_size,
    comb(37, 7) - comb(30, 7) + 7 * comb(36, 5))
fdist = {int(v): int(c) for v, c in zip(*np.unique(cnt, return_counts=True))}
chk("f range", (int(cnt.min()), int(cnt.max())), (1, 7))
chk("f distribution: f=1", fdist.get(1), 6795369)
chk("f distribution: f=7", fdist.get(7), 1)
chk("sum of fibres = |D|", int(cnt.sum()), 16273488)
print("       f distribution (full):", fdist)

# ---------------------------------------------------------------- 5. S_dup
P("S_dup ...")
dk = np.unique(np.concatenate(dup_keys))
chk("|S_dup| (exists k in 1..6 with m_k = 0)", int(dk.size), 2638944)
pos = np.searchsorted(uk, dk)
chk("every point of S_dup has f = 1", int((cnt[pos] != 1).sum()), 0)
chk("|S_dist| = |S| - |S_dup|", S_size - int(dk.size), 10898616 - 2638944)

# ---------------------------------------------------------------- 6. Amat_j spectra
P("singular values and char.poly of Amat_j^T Amat_j ...")
sv = [np.round(np.linalg.svd(A.astype(float), compute_uv=False), 9).tolist() for A in Amat]
chk("singular values identical in all 7 cells", all(v == sv[0] for v in sv), True)
cp = [np.round(np.poly((A.T @ A).astype(float)), 6).tolist() for A in Amat]
chk("char.poly of Amat_j^T Amat_j identical in all 7 cells",
    all(c == cp[0] for c in cp), True)
chk("char.poly coefficients", [int(round(v)) for v in cp[0]],
    [1, -14, 78, -220, 330, -252, 84, -8])

# ---------------------------------------------------------------- 7. N factorisation
P("the order of D ...")
n, fac = 16273488, {}
d = 2
while d * d <= n:
    while n % d == 0:
        fac[d] = fac.get(d, 0) + 1; n //= d
    d += 1
if n > 1:
    fac[n] = fac.get(n, 0) + 1
chk("|D| = 2^4*3*7^2*11*17*37", fac, {2: 4, 3: 1, 7: 2, 11: 1, 17: 1, 37: 1})

# ---------------------------------------------------------------- 8. raw records
P("the 1,749 records of S11 against the enumeration ...")
ALL, S11 = common.load()
chk("ALL rows", len(ALL), 4558)
chk("S11 rows", len(S11), 1749)
chk("S11 steps", len(S11) - 1, 1748)
mk = np.array([sum(v * 37 ** i for i, v in enumerate(r["m"])) for r in S11], dtype=np.int64)
chk("every observed m lies in S", int((~np.isin(mk, uk)).sum()), 0)
obs_f = cnt[np.searchsorted(uk, mk)]
chk("E3: j <= 3 on all records  (pass, fail)",
    (sum(1 for r in S11 if r["j"] <= 3), sum(1 for r in S11 if r["j"] > 3)), (1749, 0))
chk("C in x  <=>  exists k: m_k = 0   (records)",
    sum(1 for r in S11 if r["C"] in r["x"]),
    sum(1 for r in S11 if any(v == 0 for v in r["m"][1:7])))
chk("C in x => f = 1", sum(1 for r, f in zip(S11, obs_f) if r["C"] in r["x"] and f != 1), 0)
chk("C not in x => f >= j+1",
    sum(1 for r, f in zip(S11, obs_f) if r["C"] not in r["x"] and f < r["j"] + 1), 0)
print("       records with C in x: %d ; with C not in x: %d" % (
    sum(1 for r in S11 if r["C"] in r["x"]), sum(1 for r in S11 if r["C"] not in r["x"])))
print("       |D_j| restricted to the records:",
      {jj: sum(1 for r in S11 if r["j"] == jj) for jj in range(7)})

print("=" * 78)
print("FAILED CHECKS: %d %s" % (len(FAIL), FAIL if FAIL else ""))
print("=" * 78)
