"""id (transaction number) as a component of the system. Runs exactly the items of SPEC.md.
usage: python3 -I id_component/id_component.py <jspreadsheet.xlsx> <1_hull_certificate.json>"""
import sys, json, hashlib, datetime, warnings
from math import comb
from collections import Counter, defaultdict
import numpy as np
import openpyxl
warnings.filterwarnings('ignore')
XLSX, CERT = sys.argv[1], sys.argv[2]
for p in (XLSX, CERT):
    print('input', p, 'sha256', hashlib.sha256(open(p, 'rb').read()).hexdigest())

# ---------- data: S11 ----------
ws = openpyxl.load_workbook(XLSX, read_only=True, data_only=True).worksheets[0]
R = []
for r in list(ws.iter_rows(values_only=True))[1:]:
    d = r[1]
    if isinstance(d, str): d = datetime.datetime.strptime(d.strip(), '%d/%m/%Y')
    R.append((int(r[0]), d.date(), sorted(int(v) for v in r[2:8]), int(r[8])))
R.sort(key=lambda t: t[1])
i = len(R)
while i > 0 and R[i - 1][3] <= 7: i -= 1
S = R[i:]
N = len(S)
ID = [r[0] for r in S]; D = [r[1] for r in S]; X = [r[2] for r in S]; C = [r[3] for r in S]
print('S11 records', N, D[0], D[-1])

# ---------- atlas ----------
def rank(x): return sum(comb(x[k] - 1, k + 1) for k in range(6))
def unrank_x(r):
    x = [0] * 6
    for k in range(6, 0, -1):
        c = k - 1
        while comb(c + 1, k) <= r: c += 1
        x[k - 1] = c + 1; r -= comb(c, k)
    return x
def unrank_z(z): return unrank_x(z // 7), z % 7 + 1
def phi(x, c):
    y = sorted(x + [c]); return [y[0] - 1] + [y[t] - y[t - 1] for t in range(1, 7)] + [37 - y[6]]
def jj(x, c): return sum(v < c for v in x)
assert all(unrank_x(rank(x)) == x for x in X)

cert = json.load(open(CERT))
A = np.array([f['a'] for f in cert['inequalities_a_dot_m_le_b']], dtype=np.int64)
B = np.array([f['b'] for f in cert['inequalities_a_dot_m_le_b']], dtype=np.int64)
V = [tuple(v) for v in cert['vertices']]; Vset = set(V); Varr = np.array(V)
ONE = np.ones(8, dtype=np.int64)
def tight(m):
    s = A @ np.array(m); assert (s <= B).all(); return tuple(np.nonzero(s == B)[0])
def dimF(T):
    if not T: return 7
    return 7 - (np.linalg.matrix_rank(np.vstack([A[list(T)], ONE]).astype(float)) - 1)
def nearest_vertex(m):
    d = np.abs(Varr - np.array(m)).sum(1) // 2; k = int(d.argmin()); return k, int(d[k])

M = [phi(x, c) for x, c in zip(X, C)]
T = [tight(m) for m in M]
DIM = [dimF(t) for t in T]

def section(s): print('\n==== ' + s)

def divisors(n): return {d for d in range(2, 875) if n % d == 0}
QS = sorted(divisors(16273488) | divisors(10898616))
def functional(values, label):
    """is `values` a function of id mod q ? report contradictory residues / occupied residues"""
    out = []
    for q in QS:
        cls = defaultdict(set)
        for a, v in zip(ID, values): cls[a % q].add(v)
        bad = sum(1 for s in cls.values() if len(s) > 1)
        out.append(f'q={q}:{bad}/{len(cls)}')
    funcs = [o for o in out if o.split(':')[1].split('/')[0] == '0']
    print(f'{label}: function of id mod q for q in {funcs if funcs else "none"}')
    print('   contradictory/occupied residues:', ' '.join(out))

# ---------- A ----------
section('A1 id as an object in S11')
st = Counter(ID[k + 1] - ID[k] for k in range(N - 1))
print('min', min(ID), 'max', max(ID), 'distinct', len(set(ID)), 'steps', dict(st))
w = [ (ID[k + 1] - 1) - (ID[k - 1] + 1) for k in range(1, N - 1)]
print('local window id(n-1)+1 <= id(n) <= id(n+1)-1 : free values', dict(Counter(w)), '-> unit moves allowed: 0')
section('A2 id = 2234 + n')
print('holds for all n:', all(a == 2234 + n for n, a in enumerate(ID)))

# ---------- B ----------
for lab, Z in (('B1 R1: z := id', ID), ('B2 R0: z := n = id - 2234', [a - 2234 for a in ID])):
    section(lab)
    pts = [unrank_z(z) for z in Z]
    rk = [z // 7 for z in Z]
    print('rank range', min(rk), max(rk), '; C\' = z mod 7 + 1 :', dict(sorted(Counter(c for _, c in pts).items())))
    xs = [x for x, _ in pts]
    print('x\' value range per coordinate:', [(min(x[k] for x in xs), max(x[k] for x in xs)) for k in range(6)])
    Mp = [tuple(phi(x, c)) for x, c in pts]
    Tp = [tight(m) for m in Mp]
    print('distinct m\'', len(set(Mp)), '; j\' ', dict(sorted(Counter(jj(x, c) for x, c in pts).items())))
    print('number of tight facets:', dict(sorted(Counter(len(t) for t in Tp).items())))
    print('dim of minimal face:', dict(sorted(Counter(dimF(t) for t in set(Tp)).items())), '(over distinct tight sets)')
    hitv = sorted({V.index(m) for m in Mp if m in Vset})
    print('points that are vertices of P128:', sum(m in Vset for m in Mp), '; vertex indices', hitv,
          '; vertices', [V[k] for k in hitv])
    fac = Counter(f for t in Tp for f in t)
    print('facets touched by the representation:', len(fac), 'of 128 ; overlap with facets hit by S11 states:',
          len(set(fac) & {f for t in T for f in t}))
    print('representation point equal to an actual S11 state m_n:', len(set(Mp) & set(map(tuple, M))))

# ---------- C ----------
section('C1 ABC: C_n against C\'(id) = id mod 7 + 1')
print('C_n == id mod 7 + 1 :', sum(c == a % 7 + 1 for a, c in zip(ID, C)), 'of', N)
print('(C_n - id) mod 7 :', dict(sorted(Counter((c - a) % 7 for a, c in zip(ID, C)).items())))
functional(C, 'C_n')
section('C2 time')
phis = [d.toordinal() % 7 for d in D]  # Monday-based ordinal; label only
wd = [d.weekday() for d in D]
print('distinct (id mod 7, weekday) pairs:', len(Counter(zip([a % 7 for a in ID], wd))), 'of 49')
functional(wd, 'weekday')
nominal = [k for k in range(N) if wd[k] in (1, 5)]
phase = {k: (ID[k] + (wd[k] == 5)) % 2 for k in nominal}
flips = []
for a, b in zip(nominal, nominal[1:]):
    if phase[a] != phase[b]:
        between = [k for k in range(a + 1, b)]
        gap = (D[b] - D[a]).days
        flips.append((a, b, between, gap))
print('Tue/Sat records', len(nominal), '; phase changes between consecutive Tue/Sat records:', len(flips))
cause = Counter()
for a, b, btw, gap in flips:
    if btw: cause['non-Tue/Sat record(s) in between: count ' + str(len(btw))] += 1
    else: cause['no record in between, days ' + str(gap)] += 1
print('what lies at each phase change:', dict(cause))
nonflip_with_insert = sum(1 for a, b in zip(nominal, nominal[1:]) if phase[a] == phase[b] and b - a > 1)
print('runs with record(s) in between but NO phase change:', nonflip_with_insert)
print('phase-0 runs/phase-1 runs record counts:', dict(Counter(phase.values())))
section('C3 QWERTY')
functional([rank(x) % 7 for x in X], 'rank(x_n) mod 7')
functional([x[0] for x in X], 'Q_n')
functional([x[5] for x in X], 'Y_n')
functional([sum(x) % 7 for x in X], 'sum x_n mod 7')

# ---------- D ----------
section('D1 faces along id')
fac_first, fac_last, fac_cnt = {}, {}, Counter()
for a, t in zip(ID, T):
    for f in t:
        fac_first.setdefault(f, a); fac_last[f] = a; fac_cnt[f] += 1
print('facets hit:', len(fac_cnt), 'of 128 ; dim F distribution:', dict(sorted(Counter(DIM).items())))
print('facet : first id, last id, hits')
for f in sorted(fac_cnt, key=lambda f: fac_first[f]):
    print(f'  F{f:03d} a={list(A[f])} b={B[f]} : {fac_first[f]} {fac_last[f]} {fac_cnt[f]}')
seen = set(); curve = []
for k, (a, t) in enumerate(zip(ID, T)):
    seen |= set(t)
    if (k + 1) % 125 == 0 or k == N - 1: curve.append((a, len(seen)))
print('coverage curve (id, distinct facets hit so far):', curve)
section('D2 face position as a function of id mod q')
functional([len(t) > 0 for t in T], 'boundary (vs interior)')
functional(DIM, 'dim F(m_n)')
section('D3 vertices')
print('states that are vertices:', sum(tuple(m) in Vset for m in M))
NV = [nearest_vertex(m) for m in M]
print('distance d_M to nearest vertex:', dict(sorted(Counter(d for _, d in NV).items())))
print('distinct nearest vertices used:', len(set(k for k, _ in NV)))
functional([k for k, _ in NV], 'nearest vertex')

# ---------- C2b (added for reading C2): which in-between records change the phase ----------
section('C2b in-between records: phase change (record added) vs no change (day replaced)')
dn = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
grp = {True: Counter(), False: Counter()}; yrs = {True: Counter(), False: Counter()}
for a, b in zip(nominal, nominal[1:]):
    if b - a > 1:
        ch = phase[a] != phase[b]
        key = dn[wd[a]] + '->' + '+'.join(dn[wd[k]] for k in range(a + 1, b)) + '->' + dn[wd[b]]
        grp[ch][key] += 1
        yrs[ch][D[a + 1].year] += 1
for ch in (True, False):
    print('phase change' if ch else 'no phase change', sum(grp[ch].values()), dict(grp[ch].most_common()))
    print('   by year of the in-between record:', dict(sorted(yrs[ch].items())))
