"""verify.py - independent recomputation of every computed claim (class B) in 06_LAWS_DEFINITIONS_S.md.

Inputs (sha256 checked at start; the run stops if any hash differs):
  RAW  ../../discrete_combinatorial_system/sources/stage2_colex_formal/stage2_colex_formal.csv
       Mor/Titi; identical blob 0f178b7a in Mor99/titi2 angel33/data/stage2_colex_formal.csv
  REC  inputs/records_titi2.csv      = git show origin/titi2:angel33/claude/out/records.csv (Mor99)
  R06  inputs/06_records_full.csv    = git show origin/claude/serene-meitner-ufbwlj:unified_units/06_records_full.csv (Mor)

Every quantity is recomputed from RAW (date, id, segment, N_A, K, Q..y, Abc) and from the definitions
cited next to each check. REC and R06 are used only where a claim is ABOUT those files.
Output: one line per claim:  ID | claim | computed | expected | PASS/FAIL
Run:  python3 verify.py > verify_out.txt
"""
import csv, hashlib, datetime as dt, collections as co, itertools as it, sys
from math import comb, log2
import numpy as np

RAW = '../../discrete_combinatorial_system/sources/stage2_colex_formal/stage2_colex_formal.csv'
REC = 'inputs/records_titi2.csv'
R06 = 'inputs/06_records_full.csv'
SHA = {RAW: 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e',
       REC: 'f733cd8e52d1a2bbb6209ea464949fbabf085e5356ce3c7b46bba4672ff33926',
       R06: '06fe0fd4a1232d451f7726f37aa5ac1aac3ecc581a7af3e4a019ebe36382859b'}
for f, h in SHA.items():
    got = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    print(f'INPUT | {f} | sha256 {got} | {"OK" if got == h else "MISMATCH"}')
    if got != h: sys.exit('input hash mismatch')

NFAIL = 0
def V(i, claim, got, exp):
    global NFAIL
    ok = got == exp
    NFAIL += (not ok)
    print(f'{i} | {claim} | {got} | {exp} | {"PASS" if ok else "FAIL"}')

# ------------------------------------------------------------------ raw data
R = list(csv.DictReader(open(RAW, encoding='utf-8-sig')))
N = len(R)
D = [dt.date.fromisoformat(r['date']) for r in R]
T = [d.toordinal() for d in D]
S = [r['segment'] for r in R]
NA = [int(r['N_A']) for r in R]; K = [int(r['K']) for r in R]
ID = [int(r['id']) for r in R]
RAWX = [[int(r[c]) for c in ('Q', 'W', 'E', 'R', 'T', 'y')] for r in R]
X = [tuple(sorted(v)) for v in RAWX]
C = [int(r['Abc']) for r in R]
seg = co.OrderedDict()
for n in range(N): seg.setdefault(S[n], []).append(n)
SEGS = list(seg)
snum = lambda s: int(s[1:])
TR = [n for n in range(N - 1) if S[n] == S[n + 1]]            # transitions inside a regime

V('V001', 'records in RAW', N, 4558)
V('V002', 'records whose raw Q..y are not ascending (id, date)',
  [(ID[n], str(D[n]), RAWX[n]) for n in range(N) if RAWX[n] != sorted(RAWX[n])],
  [(8316, '1983-04-19', [6, 12, 13, 31, 34, 33])])

# ------------------------------------------------------------------ regimes (Def 3.1-3.3)
EXP_REG = {'S1': ('1968-09-03', '1971-11-30', 170, 39, 39), 'S2': ('1971-12-07', '1971-12-21', 3, 36, 8),
           'S3': ('1972-01-04', '1982-01-12', 521, 39, 39), 'S4': ('1982-01-19', '1986-06-10', 230, 40, 40),
           'S5': ('1986-06-17', '1990-11-06', 230, 42, 42), 'S6': ('1990-11-13', '1993-09-07', 147, 45, 45),
           'S7': ('1993-09-14', '2000-07-04', 354, 49, 49), 'S8': ('2000-07-08', '2004-03-09', 384, 45, 45),
           'S9': ('2004-03-12', '2009-02-24', 549, 34, 10), 'S10': ('2009-02-28', '2011-03-01', 221, 37, 8),
           'S11': ('2011-03-05', '2026-11-07', 1749, 37, 7)}
got = {s: (str(D[ns[0]]), str(D[ns[-1]]), len(ns), NA[ns[0]], K[ns[0]]) for s, ns in seg.items()}
V('V003', 'regime table (first date, last date, records, N_A, K)', got, EXP_REG)
V('V004', 'each regime is one contiguous run of records', all(ns == list(range(ns[0], ns[-1] + 1)) for ns in seg.values()), True)
V('V005', 'N_A and K constant inside each regime', all(len({NA[n] for n in ns}) == 1 and len({K[n] for n in ns}) == 1 for ns in seg.values()), True)
V('V006', 'transitions inside regimes', len(TR), 4547)
V('V007', 'type II regimes (K < N_A)', [s for s in SEGS if K[seg[s][0]] < NA[seg[s][0]]], ['S2', 'S9', 'S10', 'S11'])

# ------------------------------------------------------------------ time (Def 2.1-2.7)
WD = [(t - 1) % 7 for t in T]          # Def 2.1: Mon=0
PH = [t % 7 for t in T]                # owner decision 2026-12-03: Sun=0
V('V010', 't = date.toordinal(); example 2011-03-05', dt.date(2011, 3, 5).toordinal(), 734201)
EXC = lambda d: (d - dt.date(1899, 12, 30)).days            # Excel 1900 serial (valid after 1900-03-01)
V('V019', 'Excel serial of 2011-03-05; (serial-1) mod 7 == t mod 7 for all records', (EXC(dt.date(2011, 3, 5)), sum((EXC(D[n]) - 1) % 7 == PH[n] for n in range(N))), (40607, N))
V('V011', '(t-1) mod 7 == date.weekday() (Mon=0), all records', sum(WD[n] == D[n].weekday() for n in range(N)), N)
V('V012', 't mod 7 == (date.isoweekday() mod 7) (Sun=0), all records', sum(PH[n] == D[n].isoweekday() % 7 for n in range(N)), N)
V('V013', 'formula (t-5) mod 7 equals the Sun=0 weekday, records', sum((T[n] - 5) % 7 == PH[n] for n in range(N)), 0)
V('V014', 'Z1: phi_{n+1} == phi_n + h_n (mod 7), consecutive records', sum((PH[n + 1] - PH[n] - (T[n + 1] - T[n])) % 7 == 0 for n in range(N - 1)), N - 1)
V('V015', 'Z1 holds also with Mon=0 coding (shift invariance)', sum((WD[n + 1] - WD[n] - (T[n + 1] - T[n])) % 7 == 0 for n in range(N - 1)), N - 1)
REC_ROWS = list(csv.DictReader(open(REC, encoding='utf-8-sig')))
V('V016', 'records.csv column t == ordinal', sum(int(r['t']) == T[i] for i, r in enumerate(REC_ROWS)), N)
V('V017', 'records.csv column phi == t mod 7', sum(int(r['phi']) == PH[i] for i, r in enumerate(REC_ROWS)), N)
V('V018', 'records.csv column wd == (t-1) mod 7', sum(int(r['wd']) == WD[i] for i, r in enumerate(REC_ROWS)), N)

SLOT = lambda s: {1} if snum(s) <= 7 else {1, 5}        # Def 2.1 coding (Tue=1, Sat=5)
def nxt_slot(t, s):
    u = t + 1
    while (u - 1) % 7 not in SLOT(s): u += 1
    return u
def prev_eq_slot(t, s):
    u = t
    while (u - 1) % 7 not in SLOT(s): u -= 1
    return u
NOM = {n: (WD[n] in SLOT(S[n]) and T[n + 1] == nxt_slot(T[n], S[n])) for n in TR}
V('V020', 'nominal / shifted transitions, all regimes', (sum(NOM.values()), len(TR) - sum(NOM.values())), (3775, 772))
TR11 = [n for n in TR if S[n] == 'S11']
V('V021', 'nominal / shifted transitions, S11', (sum(NOM[n] for n in TR11), len(TR11) - sum(NOM[n] for n in TR11)), (1283, 465))
nomtrip = co.Counter((WD[n], WD[n + 1], T[n + 1] - T[n], 'S1-7' if snum(S[n]) <= 7 else 'S8-11') for n in TR if NOM[n])
V('V022', 'nominal (wd_n, wd_n+1, h) triples', sorted(nomtrip), [(1, 1, 7, 'S1-7'), (1, 5, 4, 'S8-11'), (5, 1, 3, 'S8-11')])
thu = co.Counter(S[n] for n in range(N) if WD[n] == 3)
V('V023', 'records on Thursday (wd=3) by regime', dict(thu), {'S4': 4, 'S5': 9, 'S6': 5, 'S7': 23, 'S8': 1, 'S9': 34, 'S10': 11, 'S11': 164})
V('V024', 'Thursday records: S1-S8 total / S9-S11 total', (sum(v for k, v in thu.items() if snum(k) <= 8), sum(v for k, v in thu.items() if snum(k) >= 9)), (42, 209))
V('V024a', 'Thursday records in S1-S8 that are on a nominal transition', sum(1 for n in TR if WD[n] == 3 and snum(S[n]) <= 8 and NOM[n]), 0)
H11 = co.Counter(min(T[n + 1] - T[n], 7) for n in TR11)
V('V025', 'S11 step lengths {2,3,4,5,>=7}', dict(sorted(H11.items())), {2: 346, 3: 737, 4: 594, 5: 64, 7: 7})
V('V026', 'S11 distinct step lengths (hSet)', sorted({T[n + 1] - T[n] for n in TR11}), [2, 3, 4, 5, 7, 9, 11, 21, 33, 39])

# Z3 (Def 2.4, version B)
from pyluach import dates as hd
fest = [n for n in range(N) if snum(S[n]) >= 6 and hd.HebrewDate.from_pydate(D[n] + dt.timedelta(days=1)).festival(israel=True, include_working_days=False)]
V('V027', 'Z3: records in S6-S11 / records on a festival (version B, pyluach 2.3.0)', (sum(snum(s) >= 6 for s in S), len(fest)), (3404, 0))

# week (Def 2.5)
WK_SAT = [t - ((w + 2) % 7) for t, w in zip(T, WD)]
WK_SAT_CANON = [t - ((p + 1) % 7) for t, p in zip(T, PH)]
V('V028', 'week(t)=t-((wd+2)%7) == t-((phi+1)%7) (canonical form), all records', WK_SAT == WK_SAT_CANON, True)
V('V029', 'week start is a Saturday, all records', all(dt.date.fromordinal(w).weekday() == 5 for w in WK_SAT), True)
I11 = seg['S11']
wk11 = co.Counter(WK_SAT[n] for n in I11)
V('V030', 'S11 Hebrew weeks: total, sizes', (len(wk11), dict(sorted(co.Counter(wk11.values()).items()))), (806, {1: 7, 2: 655, 3: 144}))
WK_TUE = [t - ((w - 1) % 7) for t, w in zip(T, WD)]
V('V031', 'S11 consecutive pairs where Sat-week and Tue-week disagree on same-week', sum((WK_SAT[n] == WK_SAT[n + 1]) != (WK_TUE[n] == WK_TUE[n + 1]) for n in TR11), 1561)

# class: canonical adjacency rule (derive.py lines 24-27)
TSET = set(T)
CLS = []
for n in range(N):
    s = S[n]
    if WD[n] in SLOT(s): CLS.append('regular'); continue
    p = prev_eq_slot(T[n], s); q = nxt_slot(T[n], s)
    near = p if (T[n] - p) < (q - T[n]) else q
    CLS.append('replaced' if near not in TSET else 'added')
V('V032', 'canonical class == records.csv cls, all records', sum(CLS[i] == r['cls'] for i, r in enumerate(REC_ROWS)), N)
cnt = lambda idx: (sum(CLS[n] == 'regular' for n in idx), sum(CLS[n] == 'replaced' for n in idx), sum(CLS[n] == 'added' for n in idx))
V('V033', 'canonical class regular/replaced/added, all', cnt(range(N)), (4163, 198, 197))
V('V034', 'canonical class regular/replaced/added, S11', cnt(I11), (1517, 82, 150))
# comp1 (Def 2.6 as written): per Sat-week, non-slot records by date, first `missing` replaced
COMP = list(CLS)
byweek = co.defaultdict(list)
for n in range(N): byweek[(S[n], WK_SAT[n])].append(n)
for (s, w), ns in byweek.items():
    slots_in_week = [w + k for k in range(7) if (w + k - 1) % 7 in SLOT(s)]
    reg = [n for n in ns if WD[n] in SLOT(s)]
    missing = len(slots_in_week) - len(reg)
    non = sorted([n for n in ns if WD[n] not in SLOT(s)], key=lambda n: T[n])
    for i, n in enumerate(non): COMP[n] = 'replaced' if i < missing else 'added'
V('V035', 'comp1 regular/replaced/added, all', (COMP.count('regular'), COMP.count('replaced'), COMP.count('added')), (4163, 197, 198))
V('V036', 'comp1 regular/replaced/added, S11', tuple(sum(COMP[n] == c for n in I11) for c in ('regular', 'replaced', 'added')), (1517, 88, 144))
V('V037', 'records where comp1 != canonical: all, S11', (sum(COMP[n] != CLS[n] for n in range(N)), sum(COMP[n] != CLS[n] for n in I11)), (33, 22))
R06_ROWS = list(csv.DictReader(open(R06, encoding='utf-8-sig')))
V('V038', '06_records_full cls == comp1 on S11', sum(r['cls'] == COMP[I11[i]] for i, r in enumerate(R06_ROWS)), 1749)
V('V039', '06_records_full phi == t mod 7 on S11', sum(int(r['phi']) == PH[I11[i]] for i, r in enumerate(R06_ROWS)), 1749)
# D-3
reg_reg = lambda n: CLS[n] == 'regular' and CLS[n + 1] == 'regular'
V('V040', 'nominal transitions that are regular->regular, all', sum(reg_reg(n) for n in TR if NOM[n]), 3775)
sh = [n for n in TR if not NOM[n]]
touch = [n for n in sh if not reg_reg(n)]; skip = [n for n in sh if reg_reg(n)]
V('V041', 'shifted: touching replaced/added, regular->regular skip (all)', (len(touch), len(skip)), (760, 12))
V('V042', 'skips by family: S1-S7 with h>7, S8-S11 with h>4',
  (sum(snum(S[n]) <= 7 and T[n + 1] - T[n] > 7 for n in skip), sum(snum(S[n]) >= 8 and T[n + 1] - T[n] > 4 for n in skip)), (4, 8))
V('V043', 'S11 shifted: touching, skip', (sum(S[n] == 'S11' for n in touch), sum(S[n] == 'S11' for n in skip)), (460, 5))
V('V044', 'S11 shifted split by comp1 class of n+1 (regular, added, replaced)',
  tuple(sum(COMP[n + 1] == c for n in TR11 if not NOM[n]) for c in ('regular', 'added', 'replaced')), (233, 144, 88))

# Z4 (Def 2.7)
ANN = [n for n in range(N) if D[n] <= dt.date(1999, 8, 24)]
CNT = [n for n in range(N) if D[n] >= dt.date(1999, 8, 31)]
V('V045', 'annual period records by regime', dict(co.Counter(S[n] for n in ANN)), {'S1': 170, 'S2': 3, 'S3': 521, 'S4': 230, 'S5': 230, 'S6': 147, 'S7': 309})
V('V046', 'counter period: records of S7 / total', (sum(S[n] == 'S7' for n in CNT), len(CNT)), (45, 2948))
V('V047', 'counter period: id == n - 575', sum(ID[n] == n - 575 for n in CNT), len(CNT))
ordv = {}; ok = 0; bad = []
for n in ANN:
    o = 1 if (n == 0 or D[n].year != D[n - 1].year) else ordv[n - 1] + 1
    ordv[n] = o
    if ID[n] == 100 * (D[n].year % 100) + o: ok += 1
    else: bad.append((ID[n], str(D[n])))
V('V048', 'annual period: id == 100*(yy)+ord: matches of 1610; mismatching ids (first,last,count)', (ok, (bad[0], bad[-1], len(bad))), (1598, ((9541, '1995-10-12'), (9552, '1995-12-26'), 12)))
seq = [ID[n] for n in ANN]
gaps = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1) if seq[i + 1] != seq[i] + 1 and D[ANN[i + 1]].year == D[ANN[i]].year]
V('V049', 'annual period: within-year id gaps (id 9540 missing)', gaps, [(9539, 9541)])
V('V050', 'Jan-1 events (year change between consecutive annual-period records)', sum(D[ANN[i + 1]].year != D[ANN[i]].year for i in range(len(ANN) - 1)), 31)

# AP1 / blocks
REGCH = [n for n in range(N - 1) if S[n] != S[n + 1]]
BRK = [n for n in TR if (T[n + 1] - T[n]) >= (14 if snum(S[n]) <= 7 else 7)]
V('V051', 'regime changes', len(REGCH), 10)
V('V052', 'breaks (h>=14 S1-S7, h>=7 S8-S11, inside regime)', len(BRK), 15)
V('V053', 'time blocks by breaks only (whole system) = breaks+1', len(BRK) + 1, 16)
V('V054', 'combined segments (regime change or break) = 10+15+1', len(REGCH) + len(BRK) + 1, 26)
segcount = {s: 1 + sum(S[n] == s for n in BRK) for s in SEGS}
V('V055', 'combined segments per regime', segcount, {'S1': 1, 'S2': 1, 'S3': 3, 'S4': 2, 'S5': 1, 'S6': 2, 'S7': 2, 'S8': 2, 'S9': 3, 'S10': 1, 'S11': 8})
b11 = [i for i, n in enumerate(TR11) if n in set(BRK)]
V('V056', 'S11 break transitions (index inside S11) and h', [(i, T[TR11[i] + 1] - T[TR11[i]]) for i in b11],
  [(1000, 39), (1001, 7), (1049, 33), (1394, 21), (1585, 9), (1586, 7), (1668, 11)])
sizes, cur = [], 1
for i in range(len(TR11)):
    if i in set(b11): sizes.append(cur); cur = 1
    else: cur += 1
sizes.append(cur)
V('V057', 'S11 memory block sizes (sorted)', sorted(sizes), [1, 1, 48, 80, 82, 191, 345, 1001])
V('V058', 'S11 transitions inside block / crossing', (len(TR11) - len(b11), len(b11)), (1741, 7))
V('V059', 'S11 single-record blocks (dates)', [str(D[I11[0] + sum(sizes[:k])]) for k, z in enumerate(sizes) if z == 1], ['2020-04-25', '2025-06-21'])
V('V060', 'beta_0 of S11 path cut at breaks = number of blocks', len(sizes), 8)

# ------------------------------------------------------------------ state space (M1-M4)
V('V070', 'M1: k <= x_k <= N_A-6+k, all records', sum(all(k + 1 <= X[n][k] <= NA[n] - 6 + k + 1 for k in range(6)) for n in range(N)), N)
V('V071', 'M3: 1 <= C <= K, all records', sum(1 <= C[n] <= K[n] for n in range(N)), N)
def m2(s):
    ns = seg[s]; out = []
    for k in range(7):
        v = [X[n][k] if k < 6 else C[n] for n in ns]
        lo, hi = min(v), max(v); out.append((lo, hi, sorted(set(range(lo, hi + 1)) - set(v))))
    return out
M2 = {s: m2(s) for s in SEGS}
for s in SEGS: print(f'TABLE-M2 | {s} | ' + ' ; '.join(f'{"x"+str(k+1) if k<6 else "C"}:{lo}-{hi}\\{h}' for k, (lo, hi, h) in enumerate(M2[s])))
V('V072', 'S11 observed ranges and holes (x1..x6, C)', M2['S11'],
  [(1, 24, []), (2, 32, [29, 30, 31]), (3, 34, []), (4, 35, []), (7, 36, [8]), (11, 37, [12, 14]), (1, 7, [])])
law_unseen = {s: [sorted(set(range(k + 1, NA[seg[s][0]] - 6 + k + 2)) - {X[n][k] for n in seg[s]}) for k in range(6)] for s in SEGS}
V('V073', 'S11 values unseen inside LAW range (titi2 p2 2C definition)', law_unseen['S11'],
  [list(range(25, 33)), [29, 30, 31, 33], [], [], [5, 6, 8], [6, 7, 8, 9, 10, 12, 14]])
V('V074', 'distinct x per regime', {s: len({X[n] for n in ns}) for s, ns in seg.items()},
  {'S1': 170, 'S2': 3, 'S3': 520, 'S4': 230, 'S5': 230, 'S6': 147, 'S7': 354, 'S8': 384, 'S9': 548, 'S10': 220, 'S11': 1749})
xs = co.defaultdict(set)
for n in range(N): xs[X[n]].add(S[n])
V('V075', 'distinct x whole system; x shared between regimes', (len(xs), sorted((k, sorted(v)) for k, v in xs.items() if len(v) > 1)),
  (4553, [((1, 11, 15, 16, 23, 32), ['S11', 'S3']), ((10, 21, 28, 30, 31, 35), ['S11', 'S8'])]))
bound = {}
for s, ns in seg.items():
    le = [sum(C[n] <= X[n][k] for n in ns) for k in range(6)]
    bound[s] = (next((k + 1 for k in range(6) if le[k] == len(ns)), None), le)
V('V076', 'smallest k with C <= x_k in every record (S2,S9,S10,S11)', {s: bound[s][0] for s in ('S2', 'S9', 'S10', 'S11')}, {'S2': 2, 'S9': 5, 'S10': 4, 'S11': 4})
V('V077', 'S9: records with C > x4 (id, date)', [(ID[n], str(D[n])) for n in seg['S9'] if C[n] > X[n][3]], [(2006, '2009-02-05'), (2007, '2009-02-07')])
V('V078', 'type I regimes: records with C in x', sum(C[n] in X[n] for s in SEGS if K[seg[s][0]] == NA[seg[s][0]] for n in seg[s]), 0)
V('V079', 'coincidences C in x (S2,S9,S10,S11)', {s: sum(C[n] in X[n] for n in seg[s]) for s in ('S2', 'S9', 'S10', 'S11')}, {'S2': 1, 'S9': 95, 'S10': 54, 'S11': 294})
J = [sum(v < C[n] for v in X[n]) for n in range(N)]
V('V080', 'S11: j distribution; records with C == x4', (dict(sorted(co.Counter(J[n] for n in I11).items())), sum(C[n] == X[n][3] for n in I11)), ({0: 1073, 1: 526, 2: 126, 3: 24}, 2))

# sizes of spaces (S11: N_A=37, K=7)
V('V081', '|D_S11| = 7*binom(37,6)', 7 * comb(37, 6), 16273488)
lo = [1, 2, 3, 4, 7, 11]; hi = [24, 32, 34, 35, 36, 37]; hol = [set(), {29, 30, 31}, set(), set(), {8}, {12, 14}]
nD4 = nX = nOm = nOm_no6 = 0
for x in it.combinations(range(1, 38), 6):
    nD4 += min(7, x[3])
    inr = all(lo[k] <= x[k] <= hi[k] for k in range(6))
    if inr and all(x[k] not in hol[k] for k in range(5)):
        if x[5] not in hol[5]: nX += 1; nOm += min(7, x[3])
        nOm_no6 += min(7, x[3])
V('V082', '|D_S11 after M4|', nD4, 16263286)
V('V083', 'x-part of S11 after M1-M2 (with x6 holes)', nX, 2317180)
V('V084', '|Omega_S11| (M1-M4, x6 holes {12,14})', nOm, 16211398)
V('V085', '|Omega_S11| without x6 holes', nOm_no6, 16222857)
dup_pre = sum(comb(c - 1, i - 1) * comb(37 - c, 6 - i) for c in range(1, 8) for i in range(1, 7))
dup_post = sum(comb(c - 1, i - 1) * comb(37 - c, 6 - i) for c in range(1, 8) for i in range(1, 5))
V('V086', '|D_dup| before M4 = 7*binom(36,5)', (dup_pre, 7 * comb(36, 5)), (2638944, 2638944))
V('V087', '|D_dup| after M4 (C in x1..x4)', dup_post, 2638300)
V('V088', '|ImPhi| = binom(37,7)-binom(30,7)+|D_dup| (before M4)', comb(37, 7) - comb(30, 7) + dup_pre, 10898616)
V('V089', '|Phi(D_S11 after M4)| = binom(37,7)-binom(30,7)+|D_dup after M4|', comb(37, 7) - comb(30, 7) + dup_post, 10897972)
V('V090', 'lattice points of 36*Delta_7 = binom(43,7); L(31)=binom(37,6)', (comb(43, 7), comb(37, 6)), (32224114, 2324784))
V('V091', 'log2|Omega_S11|, 1741*log2|Omega_S11|, 1741*log2 7', (round(log2(16211398), 4), round(1741 * log2(16211398)), round(1741 * log2(7))), (23.9505, 41698, 4888))
V('V092', 'f-vector Euler characteristic 79-465+1224-1775+1476-665+128', 79 - 465 + 1224 - 1775 + 1476 - 665 + 128, 2)
V('V093', 'Fac1..Fac7 sizes sum 8+1+50+31+7+19+12', 8 + 1 + 50 + 31 + 7 + 19 + 12, 128)

# ------------------------------------------------------------------ encodings (Section 5 of titi2)
def enc(n):
    x, c, na, k = X[n], C[n], NA[n], K[n]
    g = (x[0] - 1,) + tuple(x[i] - x[i - 1] - 1 for i in range(1, 6)) + (na - x[5],)
    y = sorted(x + (c,)); m = (y[0] - 1,) + tuple(y[i] - y[i - 1] for i in range(1, 7)) + (na - y[6],)
    rank = sum(comb(x[i] - 1, i + 1) for i in range(6)); return g, y, m, sum(v < c for v in x), rank, k * rank + c - 1
n0 = I11[0]
V('V100', 'example 2011-03-05: x, C, g, y, m, j, rank, z', (str(D[n0]), X[n0], C[n0]) + enc(n0),
  ('2011-03-05', (2, 17, 19, 21, 26, 31), 6, (1, 14, 1, 1, 4, 4, 6), [2, 6, 17, 19, 21, 26, 31], (1, 4, 11, 2, 2, 5, 5, 6), 1, 652687, 4568814))
E = [enc(n) for n in range(N)]
V('V101', 'S1: sum g = N_A-6, all records', sum(sum(E[n][0]) == NA[n] - 6 for n in range(N)), N)
V('V102', 'S2: sum m = N_A-1, all records', sum(sum(E[n][2]) == NA[n] - 1 for n in range(N)), N)
V('V103', 'S3: sum dg = 0 and sum dm = 0, transitions inside regimes', sum(sum(a - b for a, b in zip(E[n + 1][0], E[n][0])) == 0 and sum(a - b for a, b in zip(E[n + 1][2], E[n][2])) == 0 for n in TR), len(TR))
V('V104', 'S4: z mod K == C-1, all records', sum(E[n][5] % K[n] == C[n] - 1 for n in range(N)), N)
V('V105', 'S4: dC == dz (mod K), transitions inside regimes', sum(((C[n + 1] - C[n]) - (E[n + 1][5] - E[n][5])) % K[n] == 0 for n in TR), len(TR))
V('V106', 'records.csv rank and z agree with recomputation', sum(int(r['rank']) == E[i][4] and int(r['z']) == E[i][5] for i, r in enumerate(REC_ROWS)), N)
first_new = [n + 1 for n in REGCH]
def law_ok(n):
    s = S[n]; x = X[n]; c = C[n]
    m1 = all(k + 1 <= x[k] <= NA[n] - 6 + k + 1 for k in range(6)); m3 = 1 <= c <= K[n]
    kb = {'S2': 2, 'S9': 5, 'S10': 4, 'S11': 4}.get(s)
    m4 = (c not in x) if K[n] == NA[n] else (c <= x[kb - 1])
    return m1 and m3 and m4
V('V107', 'Y2: first record of each new regime satisfies M1, M3, M4 of the new regime', sum(law_ok(n) for n in first_new), 10)

# ------------------------------------------------------------------ S11 pair identities (L2, L3)
Y11 = np.array([sorted(X[n] + (C[n],)) for n in I11]); X11 = np.array([X[n] for n in I11]); C11 = np.array([C[n] for n in I11]); J11 = np.array([J[n] for n in I11])
ii, jj = np.triu_indices(len(I11), 1)
dy = np.abs(Y11[ii] - Y11[jj]).sum(1); dx = np.abs(X11[ii] - X11[jj]).sum(1) + np.abs(C11[ii] - C11[jj])
same = J11[ii] == J11[jj]
V('V110', 'S11 all pairs: count, expansions (|dy|_1 > |dx|_1+|dC|)', (len(ii), int((dy > dx).sum())), (1528626, 0))
V('V111', 'S11 all pairs with same j: count, isometric', (int(same.sum()), int((dy[same] == dx[same]).sum())), (721354, 721354))
cs = np.arange(len(I11) - 1)
dyc = np.abs(Y11[cs + 1] - Y11[cs]).sum(1); dxc = np.abs(X11[cs + 1] - X11[cs]).sum(1) + np.abs(C11[cs + 1] - C11[cs]); sc = J11[cs + 1] == J11[cs]
V('V112', 'S11 consecutive pairs with same j: count, isometric', (int(sc.sum()), int((dyc[sc] == dxc[sc]).sum())), (829, 829))
inb = [i for i in range(len(TR11)) if i not in set(b11)]
V('V113', 'S11 in-block steps: j preserved / j changed', (sum(J11[i + 1] == J11[i] for i in inb), sum(J11[i + 1] != J11[i] for i in inb)), (828, 913))

# ------------------------------------------------------------------ small transition graphs in S11
def edges(lab, idx): return len({(lab[i], lab[i + 1]) for i in idx})
allc = list(range(len(TR11)))
labs = {'j': [J[n] for n in I11], 'C': [C[n] for n in I11], 'class': [CLS[n] for n in I11],
        '(j,class)': [(J[n], CLS[n]) for n in I11], 'wd': [WD[n] for n in I11]}
V('V114', 'S11 graph edges on 1748 / on 1741 in-block (j, C, class, (j,class), wd)',
  {k: (edges(v, allc), edges(v, inb)) for k, v in labs.items()},
  {'j': (15, 15), 'C': (49, 49), 'class': (7, 7), '(j,class)': (57, 57), 'wd': (18, 16)})
V('V115', 'j-graph: edge 3->3 present', (3, 3) in {(labs['j'][i], labs['j'][i + 1]) for i in allc}, False)

# ------------------------------------------------------------------ P9 and mu
viol = [(str(D[n]), ID[n]) for n in I11 if (E[n][4] % 7) + 1 > X[n][3]]
V('V120', 'S11: records violating (rank mod 7)+1 <= x4 ; violating (z mod 7)+1 <= x4',
  (viol, sum((E[n][5] % 7) + 1 > X[n][3] for n in I11)), ([('2014-05-10', 2580), ('2024-03-12', 3671)], 0))
def inOm(x, c): return all(lo[k] <= x[k] <= hi[k] and x[k] not in hol[k] for k in range(6)) and 1 <= c <= 7 and c <= x[3]
xa, ca = (1, 2, 34, 35, 36, 37), 1
xb = tuple(sorted(38 - v for v in xa)); cb = 8 - ca
V('V121', 'mu counterexample: (x,C) in Omega_S11, mu(x,C), mu(x,C) in Omega_S11', (inOm(xa, ca), xb, cb, inOm(xb, cb)), (True, (1, 2, 3, 4, 36, 37), 7, False))
V('V122', 'x6 hole example (1,2,3,4,7,12),C=1: in ranges of M2 except hole; M4', (all(lo[k] <= v <= hi[k] for k, v in enumerate((1, 2, 3, 4, 7, 12))), 12 in hol[5], 1 <= 4), (True, True, True))
V('V123', 'type I: z = K*rank+C-1 misses values (example S3, N_A=K=39): |D| vs K*binom', (comb(39, 6) * (39 - 6), 39 * comb(39, 6)), (comb(39, 6) * 33, comb(39, 6) * 39))

# ------------------------------------------------------------------ simplex volume / Ehrhart (doc §11)
from fractions import Fraction
V('V124', 'vol(31*Delta_6) = 31^6/6! (exact rational)', Fraction(31**6, 720), Fraction(887503681, 720))
V('V125', 'Ehrhart L(t)=binom(t+6,6): L(31)', comb(37, 6), 2324784)

print(f'SUMMARY | failures | {NFAIL}')
