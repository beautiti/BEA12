"""Computational checks for the user's formal framework (time coords, blocks,
order-m kernel, non-repetition, colex/lex rank, Inv(B_k), seam test, CMI tests).

Input : stage2_colex_formal.csv (sha256 fd6e00da...; Mor99 a22d6f7 angel33/data/)
Usage : python3 -I kernel_checks.py <stage2.csv>
Index convention (from the system's own NAMESPACE): n = step index, t_n = date
(day ordinal), phi_n = t_n mod W, w_n = floor(t_n / W).  W = 7.
"""
import csv, sys, math, hashlib, collections, itertools
from datetime import date
from math import comb
import numpy as np
from scipy import stats
import sympy as sp
import z3

W = 7
path = sys.argv[1]
print('input sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
rows = list(csv.DictReader(open(path)))
print('records', len(rows))

def rec(r):
    raw = tuple(int(r[k]) for k in ('Q', 'W', 'E', 'R', 'T', 'y'))
    x = tuple(sorted(raw))
    if raw != x: print('  note: raw columns stored unsorted at', r['date'], r['segment'], raw, '-> sorted', x)
    return dict(date=date.fromisoformat(r['date']), seg=r['segment'], NA=int(r['N_A']), K=int(r['K']),
                x=x, C=int(r['Abc']), rank=int(r['rank']), z=int(r['z=K*rank+d']))
R = [rec(r) for r in rows]
R.sort(key=lambda a: a['date'])

def section(s): print('\n=== ' + s)

# ---------------------------------------------------------------- R1 time coordinates
section('R1-R3,R22,R23  time coordinates: t_n = ordinal, phi = t mod W, w = floor(t/W), theta')
for anchor_name, off in (('Sun-start (phi=t mod 7, Sat=6)', 0), ('Sat-start (phi=(t+1) mod 7, Sat=0)', 1)):
    t = [a['date'].toordinal() + off for a in R]
    mono = all(t[i] < t[i + 1] for i in range(len(t) - 1))
    phi = [v % W for v in t]; w = [v // W for v in t]
    # theta check on the day lattice: advancing one day equals theta(w,phi)
    ok = all(((w[i] + (phi[i] == W - 1)), (phi[i] + 1) % W) == ((t[i] + 1) // W, (t[i] + 1) % W) for i in range(len(t)))
    print(f'  {anchor_name}: strictly monotone t_n: {mono};  theta(w,phi) == coords(t+1) on all {len(t)}: {ok}')
    print('    phi histogram', dict(sorted(collections.Counter(phi).items())))

# ---------------------------------------------------------------- S11 working series
S11 = [a for a in R if a['seg'] == 'S11']
n = len(S11)
t = [a['date'].toordinal() for a in S11]
h = [None] + [t[i] - t[i - 1] for i in range(1, n)]
r = [a['rank'] for a in S11]
section(f'S11: n = {n}, {S11[0]["date"]} .. {S11[-1]["date"]}, N_A={S11[0]["NA"]}, K={S11[0]["K"]}')

# blocks: gap h >= 7 starts a new block (the system's memory-erasure rule)
blk = [0] * n
for i in range(1, n):
    blk[i] = blk[i - 1] + (1 if h[i] >= 7 else 0)
sizes = [blk.count(k) for k in range(blk[-1] + 1)]
print('R2 blocks B_k (new block iff h>=7):', sizes, ' disjoint & covering:', sum(sizes) == n)

# ---------------------------------------------------------------- non-repetition
section('R11-R13,R18  non-repetition / AllDifferent / rank injectivity')
X = [(a['x'], a['C']) for a in S11]
print('  |{x_0..x_t}| == t+1 for every t:', all(len(set(X[:i + 1])) == i + 1 for i in (n - 1,)) and len(set(X)) == n)
first_dup = next((i for i in range(n) if len(set(X[:i + 1])) != i + 1), None)
print('  first t with a repeat:', first_dup)
print('  x distinct <=> z distinct:', len(set(X)) == len(set(a['z'] for a in S11)) == n)
print('  6-chain x alone distinct:', len(set(a['x'] for a in S11)), 'of', n, ' rank distinct:', len(set(r)), 'of', n)
# Z3 certificate: Distinct over the observed z (exact integer values)
zs = [z3.IntVal(a['z']) for a in S11]
s = z3.Solver(); s.add(z3.Distinct(*zs))
print('  Z3 Distinct(z_0..z_T) on data:', s.check())
# without-replacement support: every successor is outside the visited set
print('  support without replacement (x_{t+1} not in {x_0..x_t}) holds at', sum(X[i + 1] not in set(X[:i + 1]) for i in range(n - 1)), 'of', n - 1)

section('R11-R13 consistency + maximal path length (Z3, pigeonhole, exact)')
for N in (5, 6, 7):
    for L in (N, N + 1):
        s = z3.Solver(); xs = [z3.Int(f'x{i}') for i in range(L)]
        s.add([z3.And(v >= 0, v < N) for v in xs]); s.add(z3.Distinct(*xs))
        print(f'  |S|={N}, path length {L}: {s.check()}')
print('  => AllDifferent + finite support is consistent iff T+1 <= |S|; max length = |S| (pigeonhole).')
print('  For S11, |S| = |Omega_S11| = 16,211,398 (system definition) -> used', n, 'positions =',
      sp.Rational(n, 16211398), '~', float(sp.Rational(n, 16211398)))

# ---------------------------------------------------------------- rank
section('R14-R16,R19  colex vs lex rank')
def colex(x): return sum(comb(xj - 1, j) for j, xj in enumerate(x, 1))
def lex(x, N):
    k = len(x); return comb(N, k) - 1 - sum(comb(N - xj, k - j + 1) for j, xj in enumerate(x, 1))
def uncolex(rk, k):
    out = []
    for j in range(k, 0, -1):
        c = j - 1
        while comb(c + 1, j) <= rk: c += 1
        out.append(c + 1); rk -= comb(c, j)
    return tuple(sorted(out))
print('  colex(x) == file rank on all S11:', all(colex(a['x']) == a['rank'] for a in S11))
print('  colex(x) == file rank on all 4558:', all(colex(a['x']) == a['rank'] for a in R))
print('  unrank(rank(x)) == x on all 4558:', all(uncolex(a['rank'], 6) == a['x'] for a in R))
print('  order preserving (colex order of sets == rank order): checked by construction of colex')
for N in (8, 9, 10):
    allx = list(itertools.combinations(range(1, N + 1), 4))
    print(f'  exhaustive r=4,N={N}: lex is a bijection onto 0..C(N,4)-1: {sorted(lex(x, N) for x in allx) == list(range(comb(N, 4)))};'
          f' lex order preserved: {[lex(x, N) for x in allx] == list(range(comb(N, 4)))};'
          f' colex bijection: {sorted(colex(x) for x in allx) == list(range(comb(N, 4)))}')
def Ns_for(x): return [max(x), max(x) + 1, 49, 60, 100]
cl_inv = all(colex(a['x']) == a['rank'] for a in R)          # colex has no N argument at all
lx_inv = sum(len({lex(a['x'], N) for N in Ns_for(a['x'])}) == 1 for a in R)
print(f'  N in [max(x), max(x)+1, 49, 60, 100]: colex invariant (and == file rank) for all {len(R)}: {cl_inv};'
      f'  lex invariant for {lx_inv} of {len(R)} records')
print('  lex(x;N_A) vs colex on S11 (N_A=37): equal for', sum(lex(a['x'], 37) == a['rank'] for a in S11), 'of', n)

# ---------------------------------------------------------------- within-block rank, Inv, Kendall
section('R17,R20  within-block rank statistic, Inv(B_k), Kendall tau (exact rationals)')
for k in range(len(sizes)):
    idx = [i for i in range(n) if blk[i] == k]
    rr = [r[i] for i in idx]; m_ = len(rr)
    inv = sum(1 for a_, b_ in itertools.combinations(range(m_), 2) if rr[a_] > rr[b_])
    pairs = comb(m_, 2)
    tau = sp.Rational(pairs - 2 * inv, pairs) if pairs else None
    exp_inv = sp.Rational(pairs, 2)
    p = stats.kendalltau(range(m_), rr).pvalue if m_ > 2 else float('nan')
    wbr_ok = sorted(sum(1 for j in rr if j < v) for v in rr) == list(range(m_))
    print(f'  B_{k}: |B|={m_:5d}  Inv={inv:7d}  E[Inv|random]={exp_inv}  tau={tau}  p={p:.3g}  rank_Bk is a permutation of 0..|B|-1: {wbr_ok}')

# ---------------------------------------------------------------- seam test on delta r
section('R21  weekly seam effect on delta r (KS, Mann-Whitney)')
dr = [None] + [r[i] - r[i - 1] for i in range(1, n)]
for anchor_name, off in (('Sun-start', 0), ('Sat-start', 1)):
    ph = [(v + off) % W for v in t]; wk = [(v + off) // W for v in t]
    seam = [None] + [wk[i] > wk[i - 1] for i in range(1, n)]          # step i-1 -> i crosses a week boundary
    inblk = [i for i in range(1, n) if blk[i] == blk[i - 1]]
    A = [dr[i] for i in inblk if seam[i]]; B = [dr[i] for i in inblk if not seam[i]]
    ks = stats.ks_2samp(A, B); mw = stats.mannwhitneyu(A, B)
    print(f'  {anchor_name}: seam steps {len(A)}, non-seam {len(B)}; KS D={ks.statistic:.4f} p={ks.pvalue:.3g}; '
          f'MWU U={mw.statistic:.0f} p={mw.pvalue:.3g}; |dr| median seam {np.median(np.abs(A)):.0f} vs {np.median(np.abs(B)):.0f}')
    # phi_t = W-1 literal form (the record on the last phase of a week)
    A2 = [dr[i] for i in inblk if ph[i - 1] == W - 1]; B2 = [dr[i] for i in inblk if ph[i - 1] != W - 1]
    if A2 and B2:
        print(f'    literal phi_t = W-1: n={len(A2)} vs {len(B2)}; KS p={stats.ks_2samp(A2, B2).pvalue:.3g}; MWU p={stats.mannwhitneyu(A2, B2).pvalue:.3g}')
    else:
        print(f'    literal phi_t = W-1: n={len(A2)} records on phase W-1 (test undefined)')

# ---------------------------------------------------------------- order-m kernel tests
section('R6-R10,R24-R28  order-m kernel on rank invariants: G^2 / CMI, d(t) truncation')
def terc(v, cuts): return 0 if v <= cuts[0] else (1 if v <= cuts[1] else 2)
drs = [v for v in dr[1:]]
cuts = np.quantile(drs, [1 / 3, 2 / 3])
series = {
    'C_t (7 symbols)': [a['C'] for a in S11],
    'tercile(dr_t)': [None] + [terc(v, cuts) for v in drs],
    'sign(dr_t)': [None] + [int(v > 0) for v in drs],
}
def cmi_g2(Y, Xc, Z):
    """G^2 for Y independent of Z given Xc; returns G2, df, p, CMI (nats)."""
    tab = collections.defaultdict(collections.Counter)
    for y, xc, z in zip(Y, Xc, Z): tab[xc][(z, y)] += 1
    G = 0.0; df = 0; N = len(Y)
    for xc, c in tab.items():
        nz = collections.Counter(); ny = collections.Counter(); tot = sum(c.values())
        for (z, y), v in c.items(): nz[z] += v; ny[y] += v
        for (z, y), v in c.items(): G += 2 * v * math.log(v * tot / (nz[z] * ny[y]))
        df += (len(nz) - 1) * (len(ny) - 1)
    p = stats.chi2.sf(G, df) if df > 0 else float('nan')
    return G, df, p, G / (2 * N)
RNG = np.random.default_rng(20261215)   # fixed seed for the permutation null
def perm_p(Y, Xc, Z, B=300):
    """Conditional permutation: shuffle Z inside each context Xc; p = (1+#{G*>=G})/(B+1)."""
    G0 = cmi_g2(Y, Xc, Z)[0]
    groups = collections.defaultdict(list)
    for i, xc in enumerate(Xc): groups[xc].append(i)
    Z = list(Z); ge = 0
    for _ in range(B):
        Zp = Z[:]
        for idx in groups.values():
            if len(idx) > 1:
                vals = [Z[i] for i in idx]; RNG.shuffle(vals)
                for i, v in zip(idx, vals): Zp[i] = v
        ge += cmi_g2(Y, Xc, Zp)[0] >= G0 - 1e-9
    return (1 + ge) / (B + 1)
for name, Sx in series.items():
    print(f'  series {name}')
    for anchor_name, off in (('Sat-start',),) and (('Sat-start', 1),):
        ph = [(v + off) % W for v in t]; wk = [(v + off) // W for v in t]
        for m in (1, 2, 3, 4):
            # samples i: predict S[i+1] from window S[i..i-m+1] and lag S[i-m], all inside one block
            Y, Xc, Z = [], [], []
            Ytr, Xtr, Ztr = [], [], []
            for i in range(m, n - 1):
                if any(Sx[j] is None for j in range(i - m, i + 2)): continue
                if blk[i - m] != blk[i + 1]: continue
                ctx = (tuple(Sx[i - j] for j in range(m)), blk[i], ph[i])
                Y.append(Sx[i + 1]); Xc.append(ctx); Z.append(Sx[i - m])
                # truncated depth d(t) = min(m, phase-index-in-week + 1): window must not cross the week seam
                if all(wk[i - j] == wk[i] for j in range(m + 1)):
                    Ytr.append(Sx[i + 1]); Xtr.append(ctx); Ztr.append(Sx[i - m])
            G, df, p, I = cmi_g2(Y, Xc, Z)
            Gt, dft, pt, It = cmi_g2(Ytr, Xtr, Ztr) if Ytr else (0, 0, float('nan'), 0)
            pp = perm_p(Y, Xc, Z)
            print(f'    m={m}: I(X_t+1 ; X_t-{m} | window_{m}, b, phi)  N={len(Y)} G2={G:.1f} df={df} p_chi2={p:.3g} p_perm={pp:.3g} CMI_plugin={I:.4f}'
                  f'   | inside-week windows only: N={len(Ytr)} G2={Gt:.1f} df={dft} p={pt:.3g}')
        # determinism hypothesis on this invariant: contexts with >1 distinct successor
        for m in (1, 2, 4, 8):
            succ = collections.defaultdict(set); cnt = collections.Counter()
            for i in range(m - 1, n - 1):
                if any(Sx[j] is None for j in range(i - m + 1, i + 2)) or blk[i - m + 1] != blk[i + 1]: continue
                key = (tuple(Sx[i - j] for j in range(m)), blk[i], ph[i]); succ[key].add(Sx[i + 1]); cnt[key] += 1
            multi = sum(len(v) > 1 for v in succ.values())
            rep = sum(c >= 2 for c in cnt.values())
            print(f'    determinism |R|=1, m={m}: contexts {len(succ)}, occurring >=2 times {rep}, with >1 successor {multi}'
                  f'  -> testable contexts {rep}, consistent with |R|=1: {rep - multi}')

# ---------------------------------------------------------------- raw-value window structure
section('R10 structural note: raw-value windows')
for m in (1, 2, 3):
    wins = collections.Counter(tuple(X[i - j] for j in range(m)) for i in range(m - 1, n))
    print(f'  m={m}: windows {sum(wins.values())}, distinct {len(wins)}, max multiplicity {max(wins.values())}')

# ---------------------------------------------------------------- regime-active forcing / partial-chain CMI
section('R29-R32  partial-chain / regime-active CMI: Z_t = h_t (gap), A = seam steps')
Sx = series['tercile(dr_t)']; off = 1
wk = [(v + off) // W for v in t]; ph = [(v + off) % W for v in t]
for m in (1, 2):
    out = {}
    for label, cond in (('t in A (seam)', True), ('t not in A', False)):
        Y, Xc, Z = [], [], []
        for i in range(m, n - 1):
            if any(Sx[j] is None for j in range(i - m + 1, i + 2)) or blk[i - m + 1] != blk[i + 1]: continue
            if (wk[i + 1] > wk[i]) != cond: continue
            Y.append(Sx[i + 1]); Xc.append(tuple(Sx[i - j] for j in range(m))); Z.append(h[i + 1])
        out[label] = cmi_g2(Y, Xc, Z) + (len(Y), perm_p(Y, Xc, Z))
    for label, (G, df, p, I, N_, pp) in out.items():
        print(f'  m={m} {label}: N={N_} G2={G:.1f} df={df} p_chi2={p:.3g} p_perm={pp:.3g} CMI_plugin={I:.4f}')
print('\ndone')
