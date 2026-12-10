"""X1 - ONE clock, ONE state: s, C, h (with phase p) together. S11 only. Exact integer/rational arithmetic except where marked.
 Clock: the event index t = 1..1749 (each event is one point). Phase p_t = (weekday - Tuesday) mod 7 (Tue = 0, Sat = 4).
 PART A  full state x_t = (s_t, C_t, h_t, p_t), s_t in Delta (lattice point of the simplex, s0..s6, sum 31).
   A1 distinct states and the joint transition graph x_t -> x_t+1 (counts kept, directed).
   A2 directed path homology (GLMY) of that graph: beta0, beta1 over Q (rank mod a large prime; Omega_2 computed exactly).
   A3 affine dimension of the observed points (s, C, h, p) (kernel sum s = 31 verified exactly).
   A4 coupling of s with (C, p): affine dimension of s inside every fibre (C), (p), (C,p) that has >= 8 points.
 PART B  symbolic event state y_t = (C_t, h_t, p_t) (no s): joint count matrix, directed threshold filtration with directed path
   homology, strongly connected components; topological entropy of the joint shift vs. the sum of the marginal shifts; the
   bound that 1748 steps impose on the number of distinct joint 2-words; empirical (count-based) entropies H(C), H(C|h,p), I(C;h,p).
 PART C  week clock: v_k in {0..7}^7 (coordinate j = C of the event with phase j, 0 if none).
   C1 distinct weekly vectors; C2 hyperplane test: is there (alpha, K) != 0 with sum alpha_j v_kj = K for all k (exact rank);
   C3 downward closure of the supports; C4 clique complex of the bidirectional weekly transitions."""
import os, csv, datetime, warnings, math
from collections import Counter, defaultdict
from itertools import combinations
warnings.filterwarnings('ignore')
import numpy as np, openpyxl
P = 2147483647
def rank_mod(M):
    A = np.array(M, dtype=np.int64) % P
    if A.size == 0: return 0
    r = 0
    for c in range(A.shape[1]):
        if r == A.shape[0]: break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0: continue
        k = r + nz[0]; A[[r, k]] = A[[k, r]]
        A[r] = (A[r] * pow(int(A[r, c]), P - 2, P)) % P
        idx = np.nonzero(A[:, c])[0]; idx = idx[idx != r]
        if idx.size: A[idx] = (A[idx] - (A[idx, c][:, None] * A[r][None, :]) % P) % P
        r += 1
    return r
def nullspace_mod(M, ncols):
    """basis (rows) of {x : M x = 0} mod P; M given as list of rows (may be empty)."""
    if not M: return np.eye(ncols, dtype=np.int64)
    A = np.array(M, dtype=np.int64) % P; piv = []; r = 0
    for c in range(ncols):
        if r == A.shape[0]: break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0: continue
        k = r + nz[0]; A[[r, k]] = A[[k, r]]
        A[r] = (A[r] * pow(int(A[r, c]), P - 2, P)) % P
        idx = np.nonzero(A[:, c])[0]; idx = idx[idx != r]
        if idx.size: A[idx] = (A[idx] - (A[idx, c][:, None] * A[r][None, :]) % P) % P
        piv.append(c); r += 1
    free = [c for c in range(ncols) if c not in piv]
    B = np.zeros((len(free), ncols), dtype=np.int64)
    for i, f in enumerate(free):
        B[i, f] = 1
        for j, pc in enumerate(piv): B[i, pc] = (-A[j, f]) % P
    return B
def path_homology(nodes, edges):
    """GLMY path homology beta0, beta1 of a digraph (no loops). Exact over F_P (P large prime)."""
    V = list(nodes); vi = {v: i for i, v in enumerate(V)}
    E = sorted({(a, b) for a, b in edges if a != b}); ei = {e: i for i, e in enumerate(E)}
    d1 = np.zeros((len(V), len(E)), dtype=np.int64)
    for (a, b), i in ei.items(): d1[vi[b], i] += 1; d1[vi[a], i] -= 1
    r1 = rank_mod(d1) if len(E) else 0
    out = defaultdict(list)
    for a, b in E: out[a].append(b)
    A2 = [(a, b, c) for a, b in E for c in out[b] if c != a]
    if not A2: return len(V) - r1, len(E) - r1, 0
    bad = sorted({(a, c) for a, b, c in A2 if (a, c) not in ei}); bi = {e: i for i, e in enumerate(bad)}
    Nb = np.zeros((len(bad), len(A2)), dtype=np.int64)
    for j, (a, b, c) in enumerate(A2):
        if (a, c) in bi: Nb[bi[(a, c)], j] -= 1
    Om = nullspace_mod(Nb.tolist() if len(bad) else [], len(A2))
    D2 = np.zeros((len(E), len(A2)), dtype=np.int64)
    for j, (a, b, c) in enumerate(A2):
        D2[ei[(b, c)], j] += 1; D2[ei[(a, b)], j] += 1
        if (a, c) in ei: D2[ei[(a, c)], j] -= 1
    im2 = rank_mod((D2 % P) @ (Om.T % P) % P if Om.shape[0] else np.zeros((len(E), 1), dtype=np.int64))
    return len(V) - r1, len(E) - r1 - im2, Om.shape[0]
def sccs(nodes, edges):
    out = defaultdict(set)
    for a, b in edges: out[a].add(b)
    def reach(u):
        s, st = {u}, [u]
        while st:
            x = st.pop()
            for y in out[x]:
                if y not in s: s.add(y); st.append(y)
        return s
    R = {u: reach(u) for u in nodes}; comps = []
    for u in nodes:
        c = frozenset(v for v in nodes if v in R[u] and u in R[v])
        if c not in comps: comps.append(c)
    return comps
def perron(A):
    if len(A) == 0: return 0.0
    ev = np.linalg.eigvals(np.array(A, dtype=float)); return float(max(abs(ev)))
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append((d.date(), [int(v) for v in r[2:8]], int(r[8])))
rows.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, r in enumerate(rows) if sg[r[0].isoformat()] == 'S11']
gap = lambda S: (S[0] - 1,) + tuple(S[j + 1] - S[j] - 1 for j in range(5)) + (37 - S[5],)
X = []
for i in idx:
    d, S, c = rows[i]
    X.append((gap(S), c, (d - rows[i - 1][0]).days, (d.weekday() - 1) % 7, d))
n = len(X)
print(f'S11 events (one clock): {n}')
# ---------------- PART A
full = [(x[0], x[1], x[2], x[3]) for x in X]
EA = Counter(zip(full, full[1:]))
print('PART A  full state x = (s, C, h, p)')
print(f'  A1 distinct full states: {len(set(full))} of {n}; distinct directed transitions: {len(EA)}; max count of a transition: {max(EA.values())}; '
      f'max out-degree: {max(Counter(a for a, b in EA).values())}; max in-degree: {max(Counter(b for a, b in EA).values())}')
b0, b1, om2 = path_homology(set(full), EA.keys())
print(f'  A2 directed path homology of the full-state graph: beta0 = {b0}, beta1 = {b1} (dim Omega_2 = {om2})')
pts = [list(x[0]) + [x[1], x[2], x[3]] for x in X]
M = [[1] + p for p in pts]; k = [-31] + [1] * 7 + [0, 0, 0]
print(f'  A3 affine dim of observed (s0..s6, C, h, p): {rank_mod(M) - 1}; kernel sum s - 31 = 0 holds exactly on all rows: '
      f'{all(sum(a * b for a, b in zip(r, k)) == 0 for r in M)}; columns 11 -> maximal possible dim 9')
def affdim(S_): return rank_mod([[1] + list(s[:6]) for s in S_]) - 1
for name, key in (('C', lambda x: x[1]), ('p', lambda x: x[3]), ('(C,p)', lambda x: (x[1], x[3]))):
    fib = defaultdict(list)
    for x in X: fib[key(x)].append(x[0])
    big = {f: v for f, v in fib.items() if len(v) >= 8}
    dims = Counter(affdim(v) for v in big.values())
    print(f'  A4 fibres of {name}: {len(fib)}; with >= 8 points: {len(big)}; affine dim of s in those fibres -> count: {dict(sorted(dims.items()))}')
# ---------------- PART B
Y = [(x[1], x[2], x[3]) for x in X]
EB = Counter(zip(Y, Y[1:])); NB = sorted(set(Y))
print('PART B  symbolic event state y = (C, h, p)')
print(f'  alphabet (observed triples): {len(NB)}; distinct directed 2-words: {len(EB)}; possible 2-words on this alphabet: {len(NB) ** 2}; '
      f'steps available: {n - 1}')
print('  directed filtration: k | nodes in support | directed edges (no loops) | loops | beta0 | beta1 (path homology) | SCCs | largest SCC')
for kk in (300, 100, 50, 20, 10, 5, 3, 2, 1):
    E = [e for e, c in EB.items() if c >= kk]
    Vs = sorted({a for a, b in E} | {b for a, b in E})
    loops = sum(1 for a, b in E if a == b)
    if not Vs: print(f'     {kk} | 0 | 0 | 0 | - | - | - | -'); continue
    b0, b1, _ = path_homology(Vs, E)
    sc = sccs(Vs, E)
    print(f'     {kk} | {len(Vs)} | {sum(1 for a, b in E if a != b)} | {loops} | {b0} | {b1} | {len(sc)} | {max(len(c) for c in sc)}')
top = sorted(EB.items(), key=lambda z: -z[1])[:8]
print('  heaviest joint transitions (C,h,p) -> (C,h,p): count:', [(a, b, c) for (a, b), c in top])
def adj(seq):
    S_ = sorted(set(seq)); ix = {s: i for i, s in enumerate(S_)}; A = np.zeros((len(S_), len(S_)))
    for a, b in zip(seq, seq[1:]): A[ix[a], ix[b]] = 1
    return A
hj = math.log(perron(adj(Y))); hC = math.log(perron(adj([y[0] for y in Y]))); hHP = math.log(perron(adj([(y[1], y[2]) for y in Y])))
print(f'  [numerical] topological entropy of the observed joint shift: {hj:.6f}; C alone: {hC:.6f}; (h,p) alone: {hHP:.6f}; sum: {hC + hHP:.6f}; joint < sum: {hj < hC + hHP}')
nHP = len({(y[1], y[2]) for y in Y})
print(f'  bound: the product shift has {7 * nHP} symbols and {(7 * nHP) ** 2} 2-words; 1748 steps can show at most {n - 1} distinct 2-words;'
      f' hence a joint entropy below the sum is FORCED by the length of the record and cannot by itself prove forbidden words')
def H_(cnt):
    N = sum(cnt.values()); return -sum(c / N * math.log2(c / N) for c in cnt.values())
HC = H_(Counter(y[0] for y in Y)); HCHP = H_(Counter(Y)) - H_(Counter((y[1], y[2]) for y in Y))
print(f'  [count-based] H(C) = {HC:.6f} bits; H(C | h, p) = {HCHP:.6f} bits; I(C; h, p) = {HC - HCHP:.6f} bits; '
      f'cells (C,h,p) observed: {len(NB)} for {n} events')
# ---------------- PART C
start = X[0][4] - datetime.timedelta(days=(X[0][4].weekday() - 1) % 7)
nW = (X[-1][4] - start).days // 7 + 1
Vw = [[0] * 7 for _ in range(nW)]
for x in X:
    kk, j = divmod((x[4] - start).days, 7); Vw[kk][j] = x[1]
Vw = [tuple(v) for v in Vw]
print('PART C  week clock: v_k in {0..7}^7 (C value placed at its phase)')
print(f'  C1 weeks: {nW}; distinct weekly vectors: {len(set(Vw))}')
print(f'  C2 hyperplane test: rank of [v_k | 1] over all weeks = {rank_mod([list(v) + [1] for v in Vw])} of 8 columns -> '
      f'a relation sum alpha_j v_kj = K exists iff rank < 8')
supp = {frozenset(j for j in range(7) if v[j]) for v in Vw}
missing = sorted({tuple(sorted(t)) for s_ in supp for r in range(1, len(s_)) for t in combinations(sorted(s_), r) if frozenset(t) not in supp})
print(f'  C3 supports observed: {sorted(tuple(sorted(s_)) for s_ in supp)}')
print(f'     proper non-empty subsets of observed supports that are NOT observed: {missing}')
EW = Counter(zip(Vw, Vw[1:])); bid = {frozenset((a, b)) for (a, b) in EW if a != b and (b, a) in EW}
print(f'  C4 weekly transitions: {len(EW)} distinct; bidirectional pairs (a->b and b->a, a != b): {len(bid)}')
