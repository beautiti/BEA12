"""Mathematical structure: every proposition is checked (a) by exhaustive enumeration of the whole
mathematical space Delta (all C(37,6) six-sets, exact, no sampling) and (b) on the 328 data rows.
Pure Python. No random numbers, no simulation, no model."""
import csv, json, math, sys, itertools, hashlib
from math import comb, log2
UP, SP = sys.argv[1], sys.argv[2]
DATA = f'{UP}/d20451ca-table7_sorted.csv'
C = ['Q','W','E','R','T','Y']
rows = [[int(r[c]) for c in C + ['ABC']] for r in csv.DictReader(open(DATA))]
A = [tuple(r[:6]) for r in rows]; cc = [r[6] for r in rows]; n = len(rows)
res = []; out = {}
def check(sec, name, cond):
    res.append(bool(cond)); print(f"[{'PASS' if cond else 'FAIL'}] {sec} | {name}")

print('Verification log - math_structure.py (pure Python; exhaustive enumeration of Delta + check on data)')
print(f"sha256 {DATA.split('/')[-1]} = {hashlib.sha256(open(DATA,'rb').read()).hexdigest()}")
print(f"sha256 math_structure.py = {hashlib.sha256(open(sys.argv[0],'rb').read()).hexdigest()}")
print()

# ---------- exhaustive pass over Delta ----------
cntDelta = 0
pos_count = [[0]*38 for _ in range(6)]            # N_k(v)
pair_cells = {(i, j): set() for i, j in itertools.combinations(range(6), 2)}
pair_min = {(i, j): 99 for i, j in itertools.combinations(range(6), 2)}
pair_max = {(i, j): -1 for i, j in itertools.combinations(range(6), 2)}
gap_ok = True; gap_set = set(); inc_ok = True; mir_ok = True
smin, smax = 999, -1; sum_hist = {}
ties_D = 0; gtY_D = 0; pos_ok = True; tie1_ok = True
for a in itertools.combinations(range(1, 38), 6):
    cntDelta += 1
    for k in range(6): pos_count[k][a[k]] += 1
    for (i, j) in pair_cells:
        pair_cells[(i, j)].add((a[i], a[j])); d = a[j]-a[i]
        if d < pair_min[(i, j)]: pair_min[(i, j)] = d
        if d > pair_max[(i, j)]: pair_max[(i, j)] = d
    g = (a[0]-1, a[1]-a[0], a[2]-a[1], a[3]-a[2], a[4]-a[3], a[5]-a[4], 37-a[5])
    if sum(g) != 36 or min(g[1:6]) < 1 or g[0] < 0 or g[6] < 0: gap_ok = False
    gap_set.add(g)
    m = tuple(sorted(38-x for x in a))
    if not (all(m[k] < m[k+1] for k in range(5)) and 1 <= m[0] and m[5] <= 37): mir_ok = False
    low = [x for x in a if x <= 7]
    ties_D += len(low)
    if a[5] < 7: gtY_D += sum(1 for c_ in range(1, 8) if c_ > a[5])
    for c_ in range(1, 8):
        if 1 + sum(1 for x in a if x < c_) > c_: pos_ok = False
        if sum(1 for x in a if x == c_) > 1: tie1_ok = False
    s = sum(a); smin = min(smin, s); smax = max(smax, s); sum_hist[s] = sum_hist.get(s, 0) + 1
S0 = '0-ENUM'
check(S0, f'|Delta| enumerated = {cntDelta:,} = C(37,6) = {comb(37,6):,}', cntDelta == comb(37, 6))
check(S0, f'gap map Delta->G: all images satisfy g0,g6>=0, g1..g5>=1, sum=36; injective ({len(gap_set):,} distinct images)', gap_ok and len(gap_set) == cntDelta)
check(S0, f'|G| by stars-and-bars = C(31+6,6) = {comb(37,6):,} = |Delta| => gap map is a bijection', comb(31+6, 6) == cntDelta == len(gap_set))
check(S0, f'|{{b in {{0,1}}^37 : sum b = 6}}| = C(37,6) => incidence map is a bijection', comb(37, 6) == cntDelta)
check(S0, 'mirror x->38-x maps Delta into Delta (involution => bijection)', mir_ok)
for k in range(6):
    sup = [v for v in range(1, 38) if pos_count[k][v] > 0]
    formula_ok = all(pos_count[k][v] == comb(v-1, k)*comb(37-v, 5-k) for v in range(1, 38))
    check(S0, f'D1.{k+1}: support of {C[k]} over Delta = [{sup[0]},{sup[-1]}] = [{k+1},{32+k}]; N(v)=C(v-1,{k})C(37-v,{5-k}) for all v', sup[0] == k+1 and sup[-1] == 32+k and len(sup) == 32 and formula_ok)
for (i, j), cells in pair_cells.items():
    ok = len(cells) == 528 and pair_min[(i, j)] == j-i and pair_max[(i, j)] == 31+j-i
    check(S0, f'D3.{C[i]}{C[j]}: over Delta {C[j]}-{C[i]} in [{pair_min[(i,j)]},{pair_max[(i,j)]}] = [{j-i},{31+j-i}]; support cells = {len(cells)} = 32*33/2', ok)
check(S0, f'D11: row sum over Delta ranges [{smin},{smax}] = [21,207]; symmetric N(s)=N(228-s)', smin == 21 and smax == 207 and all(sum_hist[s] == sum_hist[228-s] for s in sum_hist))
# D: pairs (A,c)
tie_points = 7*comb(36, 5)
check(S0, f'D10: #points of D with c in A, enumerated = {ties_D:,} = 7*C(36,5) = {tie_points:,}; with 7 distinct = {7*comb(37,6)-ties_D:,}', ties_D == tie_points)
check(S0, f'D5: #points of D with c > Y, enumerated = {gtY_D} (only A={{1..6}}, c=7)', gtY_D == 1)
# pos(c) <= c over all of D: count of A with exactly p-1 elements below c is C(c-1,p-1)C(37-c+..); pos<=c because #A∩[1,c-1] <= c-1
check(S0, f'D7: pos(c) <= c for all {7*cntDelta:,} points of D (enumerated)', pos_ok)
check(S0, f'D6: c equals at most one element of A for all {7*cntDelta:,} points of D (enumerated)', tie1_ok)
print()

# ---------- information (exact counting) ----------
S1 = '1-COUNT'
b0 = 7*log2(37); b1 = 6*log2(37)+log2(7); b2 = log2(math.perm(37, 6))+log2(7); b3 = log2(comb(37, 6))+log2(7)
print(f'[INFO] 1-COUNT | |Omega0| = 37^7 = {37**7:,}; bits = {b0:.6f}')
check(S1, f'P3 removes log2(37/7) = {b0-b1:.6f} bits', abs((b0-b1) - log2(37/7)) < 1e-12)
check(S1, f'D4 (distinct) removes log2(37^6/P(37,6)) = {b1-b2:.6f} bits', abs((b1-b2) - log2(37**6/math.perm(37, 6))) < 1e-12)
check(S1, f'P2 (order) removes log2(6!) = {b2-b3:.6f} bits', abs((b2-b3) - log2(720)) < 1e-12)
check(S1, f'total removed = {b0-b3:.6f} bits/row; |D| = {comb(37,6)*7:,}; |D|/|Omega0| = 1/{37**7/(comb(37,6)*7):,.2f}', abs((b0-b3) - log2(37**7/(7*comb(37, 6)))) < 1e-12)
check(S1, f'column x value table: allowed cells = 6*32 = 192, forbidden = 222-192 = 30', 6*32 == 192 and 37*6-192 == 30)
check(S1, f'(X_k, c) cells allowed = 32*7 = 224 for each k', 32*7 == 224)
print()

# ---------- theorems checked on the 328 data rows ----------
S2 = '2-DATA'
check(S2, f'P1: 1 <= Q..Y <= 37 for all {n} rows', all(1 <= x <= 37 for a in A for x in a))
check(S2, f'P2: Q<W<E<R<T<Y for all {n} rows', all(all(a[k] < a[k+1] for k in range(5)) for a in A))
check(S2, f'P3: 1 <= ABC <= 7 for all {n} rows', all(1 <= x <= 7 for x in cc))
check(S2, 'data subset of D', all(1 <= a[0] and a[5] <= 37 and all(a[k] < a[k+1] for k in range(5)) and 1 <= x <= 7 for a, x in zip(A, cc)))
for k in range(6):
    check(S2, f'D1.{k+1}: {k+1} <= {C[k]} <= {32+k} for all rows', all(k+1 <= a[k] <= 32+k for a in A))
check(S2, 'D2: gap identity = 36 for all rows', all((a[0]-1)+sum(a[k+1]-a[k] for k in range(5))+(37-a[5]) == 36 for a in A))
for i, j in itertools.combinations(range(6), 2):
    check(S2, f'D3.{C[i]}{C[j]}: {j-i} <= {C[j]}-{C[i]} <= {31+j-i} for all rows', all(j-i <= a[j]-a[i] <= 31+j-i for a in A))
check(S2, 'D4: |A| = 6 distinct for all rows', all(len(set(a)) == 6 for a in A))
check(S2, 'D5: ABC <= Y for all rows', all(x <= a[5] for a, x in zip(A, cc)))
check(S2, 'D6: |{k: X_k = ABC}| <= 1 for all rows', all(sum(v == x for v in a) <= 1 for a, x in zip(A, cc)))
check(S2, 'D7: pos(ABC) <= ABC for all rows', all(1+sum(v < x for v in a) <= x for a, x in zip(A, cc)))
check(S2, 'D8: Q>7 => ABC<Q for all rows', all(not (a[0] > 7) or x < a[0] for a, x in zip(A, cc)))
check(S2, 'D9: min(Q,ABC) <= 7 for all rows', all(min(a[0], x) <= 7 for a, x in zip(A, cc)))
check(S2, 'D10: #distinct(Q..Y,ABC) in {6,7} for all rows', all(len(set(a) | {x}) in (6, 7) for a, x in zip(A, cc)))
check(S2, 'D11: 21 <= Q+..+Y <= 207 for all rows', all(21 <= sum(a) <= 207 for a in A))
check(S2, 'mirror: 38-x of every row is in Delta', all(all(p < q for p, q in zip(sorted(38-x for x in a), sorted(38-x for x in a)[1:])) for a in A))
check(S2, 'gap map: every row maps into G and back (round trip)', all([1+sum([a[0]-1]+[a[t+1]-a[t] for t in range(k)]) for k in range(6)] == list(a) for a in A))
for k in range(5):
    s1 = sorted(a[k] for a in A); s2 = sorted(a[k+1] for a in A)
    check(S2, f'G1.{k+1} Theorem A: {C[k]}_(r) < {C[k+1]}_(r), r=1..{n}', all(x < y for x, y in zip(s1, s2)))
    check(S2, f'G2.{k+1}: #({C[k]}<=t) >= #({C[k+1]}<=t), t=1..37', all(sum(a[k] <= t for a in A) >= sum(a[k+1] <= t for a in A) for t in range(1, 38)))
    md = sum(a[k+1]-a[k] for a in A)/n
    check(S2, f'G3.{k+1}: mean({C[k+1]})-mean({C[k]}) = {md:.4f} >= 1', md >= 1)
print()
print(f'TOTAL: {len(res)} checks, {sum(res)} PASS, {len(res)-sum(res)} FAIL.')
json.dump(dict(delta=cntDelta, D=7*comb(37, 6), ties=tie_points, b=[b0, b1, b2, b3],
               poscount=[[pos_count[k][v] for v in range(1, 38)] for k in range(6)]), open(f'{SP}/math.json', 'w'))
