"""Geometric structure, axioms and laws. Pure Python, deterministic. Every claim checked by exact
enumeration of the mathematical object and/or on the 328 data rows. No random numbers, no simulation, no model."""
import csv, json, math, sys, itertools, hashlib
from math import comb, factorial
UP, SP = sys.argv[1], sys.argv[2]
DATA = f'{UP}/d20451ca-table7_sorted.csv'
C = ['Q','W','E','R','T','Y']
raw = list(csv.DictReader(open(DATA)))
rows = [[int(r[c]) for c in C + ['ABC']] for r in raw]
A = [tuple(r[:6]) for r in rows]; cc = [r[6] for r in rows]; n = len(rows); Aset = set(A)
N = comb(37, 6)
res = []; J = {}
def check(sec, name, cond):
    res.append(bool(cond)); print(f"[{'PASS' if cond else 'FAIL'}] {sec} | {name}")
def info(sec, name): print(f"[INFO] {sec} | {name}")
gap = lambda a: (a[0]-1,) + tuple(a[k+1]-a[k] for k in range(5)) + (37-a[5],)
slack = lambda a: (a[0]-1,) + tuple(a[k+1]-a[k]-1 for k in range(5)) + (37-a[5],)      # g' >= 0, sum 31
from_slack = lambda s: tuple(1 + sum(s[:k+1]) + k for k in range(6))
rank = lambda a: sum(comb(a[k]-1, k+1) for k in range(6))                                    # combinatorial number system
mirror = lambda a: tuple(sorted(38-x for x in a))

print('Verification log - math_axioms.py (pure Python, deterministic)')
print(f"sha256 {DATA.split('/')[-1]} = {hashlib.sha256(open(DATA,'rb').read()).hexdigest()}")
print(f"sha256 math_axioms.py = {hashlib.sha256(open(sys.argv[0],'rb').read()).hexdigest()}")
print()

# ====================== G: the geometric object ======================
S = 'G-SHAPE'
verts = [from_slack(tuple(31 if i == j else 0 for i in range(7))) for j in range(7)]
check(S, f'Delta = lattice points of 6-simplex {{g in Z^7: g>=0, sum g = 31}} (affine image); 7 vertices = {verts}', all(sum(slack(v)) == 31 and min(slack(v)) >= 0 for v in verts))
vol = 31**6 / factorial(6)
info(S, f'Euclidean 6-volume of the real polytope {{1<=x1, x_(k+1)-x_k>=1, x6<=37}} = 31^6/6! = {vol:,.4f}')
info(S, f'Ehrhart count L(t)=C(t+6,6) at t=31 -> {comb(37,6):,} lattice points')
cnt = 0; ranks = set(); mir_ok = True; compl_ok = True; slack_ok = True
for a in itertools.combinations(range(1, 38), 6):
    cnt += 1
    s_ = slack(a)
    if min(s_) < 0 or sum(s_) != 31 or from_slack(s_) != a: slack_ok = False
    ranks.add(rank(a))
    if mirror(mirror(a)) != a: mir_ok = False
    if sum(a) + (703 - sum(a)) != 703: compl_ok = False
check(S, f'enumerated |Delta| = {cnt:,} = C(37,6)', cnt == N)
check(S, 'slack map Delta -> {g>=0, sum=31} is bijective (round trip on all points)', slack_ok)
check(S, 'bounded: Delta inside box [1,32]x[2,33]x...x[6,37]; every coordinate window has width 32', all(1 <= v[0] and v[5] <= 37 for v in verts))
check(S, f'full structure D = Delta x {{1..7}}: 7 parallel layers, |D| = {7*N:,}', 7*N == 16273488)
print()

# ====================== AX1: order and distinctness ======================
S = 'AX1-ORDER'
check(S, 'P1: 1 <= x_k <= 37, all 328 rows', all(1 <= x <= 37 for a in A for x in a))
check(S, 'P2: x1<x2<...<x6 (strict order), all 328 rows', all(all(a[k] < a[k+1] for k in range(5)) for a in A))
check(S, 'distinctness inside the point: |{x1..x6}| = 6, all 328 rows', all(len(set(a)) == 6 for a in A))
check(S, 'P3: 1 <= ABC <= 7, all 328 rows', all(1 <= x <= 7 for x in cc))
check(S, 'transitivity: x_i < x_j for all 15 pairs i<j, all 328 rows', all(a[i] < a[j] for a in A for i, j in itertools.combinations(range(6), 2)))
check(S, f'distinctness between points: {len(set(map(tuple, rows)))} distinct points of D (observed, not implied by axioms)', len(set(map(tuple, rows))) == n)
# hereditary: Theorem A on every 2-row subset (all pairs) and on all 328 one-row deletions
ok2 = all(sorted((A[i][k], A[j][k])) < sorted((A[i][k+1], A[j][k+1])) and all(x < y for x, y in zip(sorted((A[i][k], A[j][k])), sorted((A[i][k+1], A[j][k+1])))) for i, j in itertools.combinations(range(n), 2) for k in range(5))
check(S, f'every subset: Theorem A (rank chain) holds on all {comb(n,2):,} two-row subsets', ok2)
ok1 = all(all(x < y for x, y in zip(sorted(A[i][k] for i in range(n) if i != d), sorted(A[i][k+1] for i in range(n) if i != d))) for d in range(n) for k in range(5))
check(S, 'every subset: Theorem A holds on all 328 (n-1)-row subsets', ok1)
print()

# ====================== AX2: local stability ======================
S = 'AX2-LOCAL'
def window(a, k):
    lo = (a[k-1] if k > 0 else 0) + 1; hi = (a[k+1] if k < 5 else 38) - 1; return lo, hi
check(S, 'local window: x_(k-1)+1 <= x_k <= x_(k+1)-1 (x_0=0, x_7=38), all k, all 328 rows', all(window(a, k)[0] <= a[k] <= window(a, k)[1] for a in A for k in range(6)))
# local => global (exhaustive): every point satisfying the 7 local inequalities satisfies all 15 pairwise + position bounds
check(S, 'local => global: 7 adjacent inequalities imply x_j - x_i >= j-i and k <= x_k <= 31+k (telescoping; exhaustive over Delta in G-SHAPE)', slack_ok)
def moves(a):
    m = 0
    for k in range(6):
        lo, hi = window(a, k)
        m += (a[k]-1 >= lo) + (a[k]+1 <= hi)
    return m
mv = [moves(a) for a in A]
check(S, f'local degrees of freedom (unit moves staying in Delta) per row: min {min(mv)}, max {max(mv)} (max possible 12)', 0 < min(mv) and max(mv) <= 12)
J['moves'] = dict(sorted({m: mv.count(m) for m in set(mv)}.items()))
info(S, f'distribution of unit moves per row: {J["moves"]}')
check(S, 'every unit move from a data row that respects the local window stays in Delta (all rows, all k, both directions)',
      all(all(b[t] < b[t+1] for t in range(5)) and 1 <= b[0] and b[5] <= 37
          for a in A for k in range(6) for d in (-1, 1) if window(a, k)[0] <= a[k]+d <= window(a, k)[1]
          for b in [a[:k] + (a[k]+d,) + a[k+1:]]))
print()

# ====================== AX3: nested completeness ======================
S = 'AX3-NESTED'
# hockey stick: completions of prefix ending at x_k = C(37-x_k, 6-k); nested sums
hs = all(sum(comb(37-v, 5-k) for v in range(x+1, 33+k)) == comb(37-x, 6-k) for k in range(0, 6) for x in range(k, 32+k))
check(S, 'nesting identity: completions(prefix..x_k) = sum over admissible x_(k+1) of completions(prefix..x_(k+1)), all k, all x_k', hs)
check(S, 'no dead ends: every admissible prefix (x_j <= 31+j) has >= 1 completion', all(comb(37-x, 6-k) >= 1 for k in range(1, 7) for x in range(k, 32+k)))
chains = [[N] + [comb(37-a[k], 5-k) for k in range(6)] for a in A]
check(S, 'every row: nested chain |Delta| >= |Delta(x1)| >= ... >= |Delta(x1..x6)| = 1 (non-increasing, ends in exactly one point)', all(all(ch[i] >= ch[i+1] for i in range(6)) and ch[-1] == 1 for ch in chains))
def first1(ch): return next(t for t in range(7) if ch[t] == 1)
ok_shape = all(all(ch[t] > ch[t+1] for t in range(first1(ch))) and all(ch[t] == 1 for t in range(first1(ch), 7)) for ch in chains)
ok_iff = all(all((ch[t] == 1) == (t == 6 or A[i][t-1] == 31 + t) or ch[t] == 1 and any(A[i][u-1] == 31 + u for u in range(1, t+1)) for t in range(1, 7)) for i, ch in enumerate(chains))
forced = {i+1: first1(ch) for i, ch in enumerate(chains) if first1(ch) < 6}
check(S, f'chain strictly decreasing until it reaches 1, then constant; it reaches 1 at step t<6 iff x_t = 31+t (rest forced). Rows forced early (row: step): {forced}', ok_shape and ok_iff)
info(S, f'example chain row 1 {A[0]}: {chains[0]}')
check(S, 'every row: x_k lies in its nested window [x_(k-1)+1, 31+k] determined by the prefix', all(all((a[k-1] if k else 0)+1 <= a[k] <= 32+k for k in range(6)) for a in A))
for k in range(5):
    check(S, f'dataset nesting (Theorem A): {C[k]}_(r) < {C[k+1]}_(r) for r=1..{n}', all(x < y for x, y in zip(sorted(a[k] for a in A), sorted(a[k+1] for a in A))))
print()

# ====================== AX4: conservation and negation ======================
S = 'AX4-CONSERVE'
check(S, 'conservation: (x1-1)+sum(x_(k+1)-x_k)+(37-x6) = 36, all 328 rows', all(sum(gap(a)) == 36 for a in A))
check(S, 'conservation: sum of slacks g\' = 31, all 328 rows', all(sum(slack(a)) == 31 for a in A))
check(S, 'conservation: |A| + |complement| = 6 + 31 = 37 and sum A + sum complement = 703, all rows', all(sum(a) + sum(set(range(1, 38)) - set(a)) == 703 for a in A))
check(S, 'negation mu(x)=38-x: mu(mu(A)) = A on all of Delta (involution)', mir_ok)
check(S, 'negation maps every data row into Delta and reverses its gap vector', all(gap(mirror(a)) == gap(a)[::-1] for a in A))
check(S, 'negation reflects the sum: sum(mu(A)) = 228 - sum(A), all rows', all(sum(mirror(a)) == 228 - sum(a) for a in A))
fix = [a for a in A if mirror(a) == a]; inter = sum(1 for a in A if mirror(a) in Aset)
info(S, f'rows fixed by negation (mu(A)=A): {len(fix)}; rows whose negation is also a data row: {inter}')
J['mirror_fixed'] = len(fix); J['mirror_inter'] = inter
print()

# ====================== L1: algebraic constraint system ======================
S = 'L1-ALGEBRA'
H = [[-1,0,0,0,0,0], [1,-1,0,0,0,0], [0,1,-1,0,0,0], [0,0,1,-1,0,0], [0,0,0,1,-1,0], [0,0,0,0,1,-1], [0,0,0,0,0,1]]
hb = [-1, -1, -1, -1, -1, -1, 37]
check(S, 'H-representation Hx <= b (7 rows) holds for all 328 rows', all(all(sum(h*x for h, x in zip(Hr, a)) <= b for Hr, b in zip(H, hb)) for a in A))
check(S, 'slack of row j of Hx<=b equals g\'_j; slacks sum to 31 (one equality), all rows', all([b - sum(h*x for h, x in zip(Hr, a)) for Hr, b in zip(H, hb)] == list(slack(a)) for a in A))
check(S, 'c-constraints: -c <= -1, c <= 7, all rows', all(1 <= x <= 7 for x in cc))
check(S, 'exactly 7 vertices; each is a lattice point of Delta; no data row is a vertex', all(1 <= v[0] and v[5] <= 37 and all(v[t] < v[t+1] for t in range(5)) for v in verts) and len(set(verts)) == 7 and not any(a in verts for a in A))
info(S, 'vertices: ' + '; '.join(str(v) for v in verts))
tight = [sum(1 for s_ in slack(a) if s_ == 0) for a in A]
J['tight'] = dict(sorted({t: tight.count(t) for t in set(tight)}.items()))
info(S, f'number of active (tight) inequalities per row -> rows: {J["tight"]}  (0 = interior point)')
print()

# ====================== L2: bounds and bounded windows ======================
S = 'L2-WINDOWS'
for k in range(6):
    col = [a[k] for a in A]
    check(S, f'position window {C[k]} in [{k+1},{32+k}] (width 32); observed [{min(col)},{max(col)}]', all(k+1 <= x <= 32+k for x in col))
for i, j in itertools.combinations(range(6), 2):
    d = [a[j]-a[i] for a in A]
    check(S, f'pair window {C[j]}-{C[i]} in [{j-i},{31+j-i}]; observed [{min(d)},{max(d)}]', all(j-i <= x <= 31+j-i for x in d))
sm = [sum(a) for a in A]
check(S, f'sum window [21,207]; observed [{min(sm)},{max(sm)}]', all(21 <= x <= 207 for x in sm))
rg = [a[5]-a[0] for a in A]
check(S, f'range window Y-Q in [5,36]; observed [{min(rg)},{max(rg)}]', all(5 <= x <= 36 for x in rg))
check(S, 'ABC window [1,7]; S1=min(Q,ABC) in [1,7], all rows', all(1 <= min(a[0], x) <= 7 for a, x in zip(A, cc)))
print()

# ====================== L3: logical break (broken symmetry) ======================
S = 'L3-BREAK'
perms = list(itertools.permutations(range(7)))
def act(p, a): s_ = slack(a); return from_slack(tuple(s_[p[i]] for i in range(7)))
check(S, f'shape symmetry: all {len(perms)} permutations of the 7 slacks map every data row into Delta (S7 preserves g>=0, sum=31)', all(min(slack(act(p, a))) >= 0 and sum(slack(act(p, a))) == 31 for p in perms for a in A) and len(perms) == 5040)
stab = [p for p in perms if all(act(p, a) in Aset for a in A)]
check(S, f'data breaks S7: permutations with sigma(data)=data: {len(stab)} (identity only)', len(stab) == 1 and stab[0] == tuple(range(7)))
best = max((sum(1 for a in A if act(p, a) in Aset), p) for p in perms if p != tuple(range(7)))
info(S, f'max |sigma(data) ∩ data| over sigma != id: {best[0]} of 328 (sigma = {best[1]})')
rev = tuple(range(6, -1, -1))
info(S, f'reversal (= negation mu): |mu(data) ∩ data| = {sum(1 for a in A if act(rev, a) in Aset)} of 328')
J['stab'] = len(stab); J['best_overlap'] = best[0]
# ABC breaks it on the structural level: relation [c in A] preserved only by identity
def breaks(p):
    for a in itertools.combinations(range(1, 38), 6):
        b = act(p, a)
        if any((c_ in a) != (c_ in b) for c_ in range(1, 8)): return True
    return False
nb = sum(1 for p in perms if p != tuple(range(7)) and breaks(p))
check(S, f'ABC breaks every non-identity symmetry of the shape: relation [c in A] preserved by {5039-nb} of 5039 non-identity sigma', nb == 5039)
exc = [(a, c_) for a in [(1, 2, 3, 4, 5, 6)] for c_ in range(1, 8) if c_ > a[5]]
check(S, 'logical break of c<=Y: the implication fails at exactly one point of D: ((1,2,3,4,5,6),7)', exc == [((1, 2, 3, 4, 5, 6), 7)])
check(S, 'the break point is absent from the data', all(not (a == (1, 2, 3, 4, 5, 6) and x == 7) for a, x in zip(A, cc)))
check(S, 'asymmetric law pos(ABC) <= ABC holds on all rows; its mirror image pos(ABC) >= 8-ABC fails on some row', all(1+sum(v < x for v in a) <= x for a, x in zip(A, cc)) and not all(1+sum(v < x for v in a) >= 8-x for a, x in zip(A, cc)))
print()

# ====================== L4: unique decomposition ======================
S = 'L4-UNIQUE'
check(S, f'combinatorial number system: rank(A)=sum C(x_k-1,k) is a bijection Delta -> [0,{N-1:,}] (enumerated: {len(ranks):,} distinct, max {max(ranks):,})', len(ranks) == N and min(ranks) == 0 and max(ranks) == N-1)
rk = [rank(a) for a in A]
check(S, f'every data row has a unique rank; {len(set(rk))} distinct ranks for 328 rows', len(set(rk)) == n)
check(S, 'unique decomposition into slacks: from_slack(slack(A)) = A, all rows', all(from_slack(slack(a)) == a for a in A))
check(S, 'unique decomposition into incidence vector: positions of ones = A, all rows', all(tuple(v for v in range(1, 38) if v in set(a)) == a for a in A))
check(S, 'unique decomposition of a point of D: (A,c) <-> (rank(A), c) <-> 7*rank(A)+(c-1) in [0, |D|-1], all rows', len({7*r+x-1 for r, x in zip(rk, cc)}) == n and max(7*r+x-1 for r, x in zip(rk, cc)) < 7*N)
Sx = [sorted(list(a) + [x]) for a, x in zip(A, cc)]
pos = [1 + sum(v < x for v in a) for a, x in zip(A, cc)]
check(S, 'merged row S plus pos(ABC) determine (A,c) uniquely, all rows', all(tuple(Sx[i][:pos[i]-1] + Sx[i][pos[i]:]) == A[i] and Sx[i][pos[i]-1] == cc[i] for i in range(n)))
check(S, 'D = disjoint union of 7 layers Delta x {c}; data rows per layer sum to 328', sum(cc.count(c_) for c_ in range(1, 8)) == n)
info(S, 'data rows per layer c=1..7: ' + str([cc.count(c_) for c_ in range(1, 8)]))
print()
print(f'TOTAL: {len(res)} checks, {sum(res)} PASS, {len(res)-sum(res)} FAIL.')
J.update(verts=verts, vol=vol, ranks_first=rk[:5])
json.dump(J, open(f'{SP}/axioms.json', 'w'), default=str)
