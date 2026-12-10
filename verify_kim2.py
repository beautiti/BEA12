"""verify_kim2.py - every number in DEFINITIONS_KIM2.md, recomputed from the raw file
and from the definitions alone. No report, synthesis or derived CSV is read.

Input (sha256 pinned):
  analysis_scripts/stage2_formal/stage2_colex_formal.csv   fd6e00da...
Run from the repository root:  python3 -I verify_kim2.py > verify_kim2.out
"""
import csv, collections, hashlib, itertools, sys, datetime as dt
from math import comb, gcd, log2
import numpy as np

RAW = 'analysis_scripts/stage2_formal/stage2_colex_formal.csv'
SHA = 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'
X6 = ('Q', 'W', 'E', 'R', 'T', 'y')
fails = []

def chk(tag, what, got, want=None):
    if want is None:
        print(f'{tag} | {what} | {got} | REPORT'); return
    ok = (got == want)
    if not ok: fails.append(tag)
    print(f'{tag} | {what} | got {got} | want {want} | {"PASS" if ok else "FAIL"}')

h = hashlib.sha256(open(RAW, 'rb').read()).hexdigest()
chk('K000', 'input sha256', h, SHA)
if h != SHA: sys.exit('input hash mismatch')

R = list(csv.DictReader(open(RAW)))
chk('K001', 'records in RAW', len(R), 4558)

seg = collections.defaultdict(list)
for r in R: seg[r['segment']].append(r)
GMR = ['S%d' % i for i in range(1, 12)]
chk('K002', 'regimes', len(seg), 11)

# ---- regime parameters, read from RAW itself (no table) ----
par = {}
for s in GMR:
    na = {int(r['N_A']) for r in seg[s]}; k = {int(r['K']) for r in seg[s]}
    assert len(na) == 1 and len(k) == 1, s
    par[s] = (na.pop(), k.pop())
chk('K003', 'per-regime (N_A,K) unique in RAW', all(True for _ in par), True)
print('K004 | (N_A,K,n) per regime | ' + ' '.join(f'{s}:{par[s][0]},{par[s][1]},{len(seg[s])}' for s in GMR) + ' | REPORT')

# ---- Sec 4.5  multivaluedness, per regime, no mixing ----
state = lambda r: (tuple(int(r[k]) for k in X6), int(r['Abc']))
print('--- Sec 4.5 distinctness per regime (no mixing)')
for s in GMR:
    L = seg[s]; xs = [st[0] for st in map(state, L)]; st = list(map(state, L))
    print(f'K01{GMR.index(s)} | {s} n/x_distinct/state_distinct | {len(L)}/{len(set(xs))}/{len(set(st))} | REPORT')
multi = []
for s in GMR:
    L = seg[s]; succ = collections.defaultdict(set)
    for i in range(len(L) - 1): succ[state(L[i])].add(state(L[i + 1]))
    bad = {k: v for k, v in succ.items() if len(v) > 1}
    if bad: multi.append((s, bad))
chk('K030', 'regimes where some state has >1 successor', [s for s, _ in multi], ['S3'])
s, bad = multi[0]; k0 = list(bad)[0]
chk('K031', 'the branching state', str(k0), "((4, 7, 19, 28, 31, 32), 18)")
chk('K032', 'number of distinct successors', len(bad[k0]), 2)
chk('K033', 'single-valued f: Omega->Omega exists', len(multi) == 0, False)

# ---- Sec 6  layer cardinalities, from definitions only ----
print('--- Sec 6 layers')
NA, K = par['S11']
Xc = np.array(list(itertools.combinations(range(1, NA + 1), 6)), dtype=np.int32)
chk('K100', 'L0 |X_r| = binom(37,6)', len(Xc), comb(37, 6))
chk('K101', 'L0 == 2,324,784', len(Xc), 2324784)
m1 = np.ones(len(Xc), bool)
for k in range(6): m1 &= (Xc[:, k] >= k + 1) & (Xc[:, k] <= NA - 6 + k + 1)
chk('K102', "L0' M1 is vacuous on chains (|L1| == |L0|)", int(m1.sum()), len(Xc))
chk('K110', 'L1 |D_r| = |X_r|*K', len(Xc) * K, 16273488)
m4 = int(np.minimum(Xc[:, 3], K).sum())
chk('K120', 'L2 |Omega_r| after M4 (C<=x4)', m4, 16263286)
M2 = [(1, 24, set()), (2, 32, {29, 30, 31}), (3, 34, set()),
      (4, 35, set()), (7, 36, {8}), (11, 37, {12, 14})]
e = np.ones(len(Xc), bool)
for k, (lo, hi, hol) in enumerate(M2):
    e &= (Xc[:, k] >= lo) & (Xc[:, k] <= hi)
    for hv in hol: e &= Xc[:, k] != hv
chk('K130', 'L3 chains after M1+M2 (sample envelope)', int(e.sum()), 2317180)
chk('K131', 'L3 |E_r| = sum min(x4,K) over M2-chains', int(np.minimum(Xc[e, 3], K).sum()), 16211398)
e2 = np.ones(len(Xc), bool)
for k, (lo, hi, hol) in enumerate(M2):
    e2 &= (Xc[:, k] >= lo) & (Xc[:, k] <= hi)
    if k != 5:
        for hv in hol: e2 &= Xc[:, k] != hv
chk('K132', 'L3 |E_r| without the x6 holes', int(np.minimum(Xc[e2, 3], K).sum()), 16222857)
chk('K140', 'L5 |im gamma| for GMR11', len({state(r) for r in seg['S11']}), 1749)

# ---- L3' D_eff, both threshold sets ----
print("--- Sec 6 L3' D_eff")
Q, W, E_, Rr, T, y = [Xc[:, i] for i in range(6)]
a7 = np.arange(1, K + 1)[None, :]
d = np.diff(Xc, axis=1) == 1
run = np.ones(len(Xc), np.int32); cur = np.ones(len(Xc), np.int32)
for k in range(5): cur = np.where(d[:, k], cur + 1, 1); run = np.maximum(run, cur)
E2r = ~(Xc[:, 4:, None] == a7[:, None, :]).any(1)
E3r = (1 + (Xc[:, :, None] < a7[:, None, :]).sum(1)) <= 4
r1 = ((Q <= 24) & (y >= 11) & (run <= 5) & (Xc.sum(1) >= 39) & (Xc.sum(1) <= 187))[:, None] & E2r & E3r
chk('K150', "D_eff R1 thresholds", int(r1.sum()), 16242723)
E2s = ~(Xc[:, 3:, None] == a7[:, None, :]).any(1); E3s = Xc[:, 3:4] >= a7
s1 = ((Q <= 23) & (y >= 11) & (T - Q > 4) & (y - W > 4) & (Xc.sum(1) >= 41) & (Xc.sum(1) <= 182))[:, None] & E2s & E3s
chk('K151', "D_eff S1 thresholds", int(s1.sum()), 16202683)

# ---- Sec 6 rule 6.3 : z, CRT ----
print('--- Sec 6 rule 6.3')
B = np.array([[comb(v - 1, k) for v in range(1, NA + 1)] for k in range(7)], dtype=np.int64)
rank = sum(B[k][Xc[:, k - 1] - 1] for k in range(1, 7))
chk('K200', 'rank_colex is a bijection onto {0..binom-1}', (len(set(rank.tolist())) == len(Xc)) and int(rank.min()) == 0 and int(rank.max()) == len(Xc) - 1, True)
N = len(Xc) * K
fac = {}; n = N; dd = 2
while dd * dd <= n:
    while n % dd == 0: fac[dd] = fac.get(dd, 0) + 1; n //= dd
    dd += 1
if n > 1: fac[n] = fac.get(n, 0) + 1
chk('K201', 'N factorisation', fac, {2: 4, 3: 1, 7: 2, 11: 1, 17: 1, 37: 1})
cl = [16, 3, 49, 11, 17, 37]; pr = 1
for c in cl: pr *= c
chk('K202', 'CRT claim Z16 x Z3 x Z49 x Z11 x Z17 x Z37 == N', pr, N)
chk('K203', 'CRT factors pairwise coprime', all(gcd(a, b) == 1 for i, a in enumerate(cl) for b in cl[i + 1:]), True)
chk('K204', 'z onto on D_r but not on Omega_r', m4 < N, True)

# ---- Sec 10 coincidence and M4 per regime ----
print('--- Sec 10')
typeI = {'S1', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8'}
coin = {s: sum(1 for r in seg[s] if int(r['Abc']) in {int(r[k]) for k in X6}) for s in GMR}
chk('K300', 'C in x (coincidence) per regime', coin,
    {'S1': 0, 'S2': 1, 'S3': 0, 'S4': 0, 'S5': 0, 'S6': 0, 'S7': 0, 'S8': 0, 'S9': 95, 'S10': 54, 'S11': 294})
chk('K301', 'type I records with C not in x', sum(len(seg[s]) for s in typeI), 2036)
chk('K302', 'type I C not in x holds', all(coin[s] == 0 for s in typeI), True)
for s, k in (('S9', 5), ('S10', 4), ('S11', 4)):
    ok = sum(1 for r in seg[s] if int(r['Abc']) <= int(r[X6[k - 1]]))
    chk(f'K31{k}_{s}', f'{s}: C <= x{k}', (ok, len(seg[s])), (len(seg[s]), len(seg[s])))
ok4 = sum(1 for r in seg['S9'] if int(r['Abc']) <= int(r['R']))
chk('K320', 'S9: C <= x4 is NOT a law', (ok4, len(seg['S9'])), (547, 549))
chk('K321', 'S11: C == x4 count', sum(1 for r in seg['S11'] if int(r['Abc']) == int(r['R'])), 2)
chk('K322', 'D_dup before M4 = 7*binom(36,5)', K * comb(36, 5), 2638944)
chk('K323', 'D_dup after M4', sum(comb(c - 1, i - 1) * comb(NA - c, 6 - i) for c in range(1, K + 1) for i in range(1, 5)), 2638300)
chk('K324', 'ImPhi before M2,M4', comb(37, 7) - comb(30, 7) + K * comb(36, 5), 10898616)

# ---- Sec 11 phi conventions ----
print('--- Sec 11')
bad = collections.Counter()
for r in seg['S11']:
    dd = dt.date.fromisoformat(r['date']); t = dd.toordinal()
    pT = (dd.weekday() - 1) % 7; pC = t % 7; p21 = (t - 1) % 7
    if (pT + 2) % 7 != pC: bad['Tue->canon'] += 1
    if (pT + 1) % 7 != p21: bad['Tue->def2.1'] += 1
    if (pC - 1) % 7 != p21: bad['canon->def2.1'] += 1
    if (p21 + 1) % 7 != pC: bad['def2.1->canon'] += 1
chk('K400', 'all four phi conversions on GMR11', dict(bad), {})
thu = sum(1 for r in seg['S11'] if dt.date.fromisoformat(r['date']).weekday() == 3)
chk('K401', 'Thursday count in GMR11 (label-free)', thu, 164)
nom = {(dt.date.fromisoformat(r['date']).weekday() - 1) % 7 for r in seg['S11']
       if dt.date.fromisoformat(r['date']).weekday() in (1, 5)}
chk('K402', 'nominal phases, Tue=0 encoding', sorted(nom), [0, 4])

# ---- Sec 5.2 / MDL cross-check ----
print('--- Sec 5.2, 10.5')
chk('K500', 'log2|E_r| to 4dp', round(log2(16211398), 4), 23.9505)
chk('K501', '1741*log2|E_r| rounded', round(1741 * log2(16211398)), 41698)
chk('K502', '1741*log2 K', round(1741 * log2(K)), 4888)

print(f'SUMMARY | failures | {len(fails)}' + (' | ' + ','.join(fails) if fails else ''))
