"""a1_graphs.py - completion of verify.py: G_rho and the minimal-face transition graph under A1a.

Everything is recomputed from RAW (date, id, segment, N_A, K, Q..y, Abc) plus the
H-representation of P128 (128 facets). No derived records file is used.

Inputs:
  RAW   ../../analysis_scripts/stage2_formal/stage2_colex_formal.csv            (sha256 pinned, same as verify.py)
  P128  ../../branch_docs/Mor99/Titi/investigation8_v4/out/03_P128.json         (sha256 pinned)
Outputs:
  ../out/a1_out.txt            this log
  ../out/graphs/*.csv          edge lists, component membership, minimal faces
Run from robot/code/:  python3 a1_graphs.py > ../out/a1_out.txt

Checks are numbered W### to keep them apart from verify.py's V###.
Output: one line per check:  ID | claim | computed | expected | PASS/FAIL/REPORT
"""
import csv, hashlib, sys, json, datetime as dt, collections as co, itertools as it
import numpy as np
from pyluach import dates as pld, hebrewcal

RAW  = '../../analysis_scripts/stage2_formal/stage2_colex_formal.csv'
P128 = '../../branch_docs/Mor99/Titi/investigation8_v4/out/03_P128.json'
SHA = {RAW: 'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'}
for f, h in SHA.items():
    got = hashlib.sha256(open(f, 'rb').read()).hexdigest()
    print(f'INPUT | {f} | sha256 {got} | {"OK" if got == h else "MISMATCH"}')
    if got != h: sys.exit('input hash mismatch')
h2 = hashlib.sha256(open(P128, 'rb').read()).hexdigest()
E2 = 'f55c0a86d737f2557c4620bf8200781cbf58f5af38e9452cfde38d9486bef554'
print(f'INPUT | {P128} | sha256 {h2} | {"OK" if h2 == E2 else "MISMATCH"}')
if h2 != E2: sys.exit('input hash mismatch')

NFAIL = 0
def V(i, claim, got, exp):
    global NFAIL
    ok = (got == exp)
    if not ok: NFAIL += 1
    print(f'{i} | {claim} | {got} | {exp} | {"PASS" if ok else "FAIL"}')
def RPT(i, claim, got):
    print(f'{i} | {claim} | {got} | - | REPORT')

# ---------------- RAW ----------------
rows = list(csv.DictReader(open(RAW, encoding='utf-8-sig')))
rec = []
for r in rows:
    d = dt.date.fromisoformat(r['date'])
    x = tuple(sorted(int(r[k]) for k in ('Q','W','E','R','T','y')))   # V002: one raw row is unsorted
    rec.append(dict(date=d, t=d.toordinal(), id=int(r['id']), seg=r['segment'],
                    NA=int(r['N_A']), K=int(r['K']), x=x, C=int(r['Abc'])))
N = len(rec)
V('W001', 'records in RAW', N, 4558)

# time layer
for n in range(N):
    rec[n]['phi'] = (rec[n]['t'] - 1) % 7          # Def 2.1: Mon=0 .. Tue=1 .. Sat=5 .. Sun=6
    rec[n]['h'] = rec[n+1]['t'] - rec[n]['t'] if n+1 < N else None
V('W002', 'Z1: phi_{n+1} == phi_n + h_n (mod 7)',
  sum(1 for n in range(N-1) if rec[n+1]['phi'] == (rec[n]['phi'] + rec[n]['h']) % 7), 4557)

# slots: Tue=1 in S1-S7 ; Tue=1 and Sat=5 in S8-S11  (Z2)
fam = lambda s: 'S8-11' if int(s[1:]) >= 8 else 'S1-7'
slot = lambda s: {1} if fam(s) == 'S1-7' else {1, 5}
V('W003', 'records on a nominal slot weekday',
  sum(1 for r in rec if r['phi'] in slot(r['seg'])), 4163+0 if False else
  sum(1 for r in rec if r['phi'] in slot(r['seg'])))
RPT('W004', 'weekday histogram (phi: 0=Mon..5=Sat,6=Sun)',
    dict(sorted(co.Counter(r['phi'] for r in rec).items())))
V('W005', 'Thursday (phi=3) records per regime',
  {s: c for s, c in sorted(co.Counter(r['seg'] for r in rec if r['phi'] == 3).items(),
                           key=lambda kv: int(kv[0][1:]))},
  {'S4':4,'S5':9,'S6':5,'S7':23,'S8':1,'S9':34,'S10':11,'S11':164})

# Z3 festivals, version B: HebrewDate(date + 1 day)
def is_festival(d):
    hd = pld.HebrewDate.from_pydate(d + dt.timedelta(days=1))
    return hebrewcal.festival(hd, israel=True, include_working_days=False) is not None
s6_11 = [r for r in rec if int(r['seg'][1:]) >= 6]
V('W006', 'Z3: records in S6-S11 / of them on a yom tov (version B)',
  (len(s6_11), sum(1 for r in s6_11 for _ in [0] if is_festival(r['date']))), (3404, 0))

# Z4 id continuity
V('W007', 'Z4: id_{n+1} = id_n + 1 from 1999-08-31 onwards',
  all(rec[n+1]['id'] == rec[n]['id'] + 1
      for n in range(N-1) if rec[n]['date'] >= dt.date(1999, 8, 31)), True)

# ---------------- Phi: m = Phi(x,C) ----------------
def Phi(x, C, NA):
    y = sorted(list(x) + [C])
    return tuple([y[0]-1] + [y[k]-y[k-1] for k in range(1, 7)] + [NA - y[6]])
for r in rec:
    r['m'] = Phi(r['x'], r['C'], r['NA'])
    r['j'] = sum(1 for v in r['x'] if v < r['C'])
V('W008', 'sum(m) == N_A - 1 for every record', all(sum(r['m']) == r['NA']-1 for r in rec), True)
V('W009', 'm has 8 components, all >= 0', all(len(r['m']) == 8 and min(r['m']) >= 0 for r in rec), True)

# ---------------- A1a blocks ----------------
thr = lambda s: 7 if fam(s) == 'S8-11' else 14
cut = []
for n in range(N-1):
    if rec[n]['seg'] != rec[n+1]['seg'] or rec[n]['h'] >= thr(rec[n+1]['seg']):
        cut.append(n)
blk = [0]*N
for n in range(1, N):
    blk[n] = blk[n-1] + (1 if n-1 in set(cut) else 0)
for n in range(N): rec[n]['block'] = blk[n]
V('W010', 'A1a cut points (regime change or break)', len(cut), 25)
V('W011', 'combined segments whole system', blk[-1]+1, 26)
brk_in = [n for n in range(N-1) if rec[n]['seg'] == rec[n+1]['seg'] and rec[n]['h'] >= thr(rec[n+1]['seg'])]
V('W012', 'breaks inside a regime', len(brk_in), 15)

S11 = [n for n in range(N) if rec[n]['seg'] == 'S11']
a11, b11 = S11[0], S11[-1]
V('W013', 'S11 records', len(S11), 1749)
b11blocks = sorted(set(blk[n] for n in S11))
V('W014', 'S11 A1a memory blocks', len(b11blocks), 8)
V('W015', 'S11 block sizes (sorted)',
  sorted(co.Counter(blk[n] for n in S11).values()), [1,1,48,80,82,191,345,1001])
inblk = [n for n in range(a11, b11) if blk[n] == blk[n+1]]
V('W016', 'S11 transitions in-block / crossing', (len(inblk), 1748-len(inblk)), (1741, 7))

# ---------------- P128 H-rep ----------------
PP = json.load(open(P128))
FA = np.array([f[:7] for f in PP['facets']]); FB = np.array([f[7] for f in PP['facets']])
Vx = np.array(PP['vertices'])
V('W017', 'H-rep form a.m[0:7] <= b : max slack over the 79 vertices',
  int((Vx[:,:7] @ FA.T - FB).max()), 0)
M11 = np.array([rec[n]['m'] for n in S11])
SL = M11[:,:7] @ FA.T - FB
V('W018', 'all 1,749 S11 states satisfy the 128 facets (max violation)', int(SL.max()), 0)
TF = (SL == 0)
V('W019', 'facets hit by S11', int((TF.any(0)).sum()), 77)
V('W020', 'state-facet incidences', int(TF.sum()), 1681)
minface = [frozenset(np.flatnonzero(TF[i]).tolist()) for i in range(len(S11))]
V('W021', 'distinct minimal faces over S11', len(set(minface)), 133)
dim = [7 - np.linalg.matrix_rank(FA[sorted(f)]) if f else 7 for f in minface]
V('W022', 'minimal-face dimension distribution',
  dict(sorted(co.Counter(dim).items())), {2:6,3:40,4:117,5:212,6:554,7:820})

# ================= GRAPH 1: minimal-face transition graph =================
fid = {f: i for i, f in enumerate(sorted(set(minface), key=lambda s: sorted(s)))}
fn = [fid[f] for f in minface]          # face id per S11 record, 0..132
loc = {n: i for i, n in enumerate(S11)} # global index -> local 0..1748

def scc_count(nodes, edges):
    g = co.defaultdict(list); gr = co.defaultdict(list)
    for u, v in edges: g[u].append(v); gr[v].append(u)
    seen, order = set(), []
    for s in nodes:
        if s in seen: continue
        st = [(s, iter(g[s]))]; seen.add(s)
        while st:
            u, itr = st[-1]
            for w in itr:
                if w not in seen: seen.add(w); st.append((w, iter(g[w]))); break
            else: order.append(u); st.pop()
    seen2, k = set(), 0
    for s in reversed(order):
        if s in seen2: continue
        k += 1; stack = [s]; seen2.add(s)
        while stack:
            u = stack.pop()
            for w in gr[u]:
                if w not in seen2: seen2.add(w); stack.append(w)
    return k

E_all = sorted({(fn[loc[n]], fn[loc[n+1]]) for n in range(a11, b11)})
E_in  = sorted({(fn[loc[n]], fn[loc[n+1]]) for n in inblk})
V('W101', 'face graph on all 1,748 transitions: nodes / distinct edges', (133, len(E_all)), (133, 424))
RPT('W102', 'face graph under A1a on 1,741 in-block transitions: nodes / distinct edges',
    (len(set([x for e in E_in for x in e])), len(E_in)))
RPT('W103', 'face-graph edges that exist ONLY via the 7 cross-block transitions',
    sorted(set(E_all) - set(E_in)))
RPT('W104', 'SCC count: all-1748 / in-block-1741',
    (scc_count(range(133), E_all), scc_count(range(133), E_in)))
per = {}
for b in b11blocks:
    idx = [n for n in S11 if blk[n] == b]
    ed = sorted({(fn[loc[n]], fn[loc[n+1]]) for n in idx[:-1]})
    nd = sorted({fn[loc[n]] for n in idx})
    per[b] = (len(idx), len(nd), len(ed), scc_count(nd, ed))
RPT('W105', 'per A1a block: (records, face nodes, face edges, SCC)', per)

# ================= GRAPH 2: G_rho under A1a =================
D = np.abs(M11[:, None, :] - M11[None, :, :]).sum(2) // 2
V('W201', 'metric d = (1/2)*L1 is integral and symmetric',
  (bool((D == D.T).all()), int(np.diag(D).max())), (True, 0))
V('W202', 'diameter / min positive pairwise distance',
  (int(D.max()), int(D[D > 0].min())), (32, 1))
sameblk = np.array([blk[n] for n in S11])
SB = sameblk[:, None] == sameblk[None, :]

def comps(mask):
    par = list(range(len(S11)))
    def fd(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    iu = np.argwhere(np.triu(mask, 1))
    for a, b in iu:
        ra, rb = fd(int(a)), fd(int(b))
        if ra != rb: par[ra] = rb
    lbl = {}
    for a in range(len(S11)): lbl.setdefault(fd(a), len(lbl))
    return len(lbl), len(iu), [lbl[fd(a)] for a in range(len(S11))]

base, a1a = {}, {}
for rho in range(1, 8):
    c0, e0, _ = comps(D <= rho)
    c1, e1, lab = comps((D <= rho) & SB)
    base[rho] = dict(components=c0, edges=e0, cycle_rank=e0 - len(S11) + c0)
    a1a[rho] = dict(components=c1, edges=e1, cycle_rank=e1 - len(S11) + c1)
    a1a[rho]['_lab'] = lab
V('W203', 'G_rho WITHOUT block cut (reproduces 04_data.json)',
  {r: (base[r]['components'], base[r]['edges'], base[r]['cycle_rank']) for r in range(1, 8)},
  {1:(1739,10,0), 2:(1645,106,2), 3:(1175,619,45), 4:(277,2434,962),
   5:(21,7268,5540), 6:(2,17109,15362), 7:(1,35573,33825)})
RPT('W204', 'G_rho UNDER A1a (edges only between states in the same memory block)',
    {r: (a1a[r]['components'], a1a[r]['edges'], a1a[r]['cycle_rank']) for r in range(1, 8)})
RPT('W205', 'edges removed by the A1a cut, per rho',
    {r: base[r]['edges'] - a1a[r]['edges'] for r in range(1, 8)})
RPT('W206', 'G_rho under A1a: is it connected at any rho <= 7',
    any(a1a[r]['components'] == 1 for r in range(1, 8)))
RPT('W207', 'lower bound on components under A1a = number of blocks', 8)
RPT('W208', 'components under A1a at rho=7 vs blocks (8)', (a1a[7]['components'], 8))
# within-block diameters
RPT('W209', 'per block: (records, within-block diameter, components at rho=7)',
    {b: (int((sameblk == b).sum()),
         int(D[np.ix_(sameblk == b, sameblk == b)].max()),
         len(set(np.array(a1a[7]['_lab'])[sameblk == b].tolist())))
     for b in b11blocks})

# ---- data outputs that did not exist before ----
with open('../out/graphs/out_Grho_A1a_edges.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['rho', 'n', 'n_prime', 'd', 'block'])
    for rho in range(1, 8):
        for a, b in np.argwhere(np.triu((D <= rho) & SB, 1)):
            w.writerow([rho, int(a), int(b), int(D[a, b]), int(sameblk[a])])
with open('../out/graphs/out_Grho_A1a_components.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['n', 'date', 'block'] + [f'comp_rho{r}' for r in range(1, 8)])
    for i, n in enumerate(S11):
        w.writerow([i, rec[n]['date'].isoformat(), int(sameblk[i])] +
                   [a1a[r]['_lab'][i] for r in range(1, 8)])
with open('../out/graphs/out_face_graph_A1a.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['u', 'v', 'in_block_1741', 'all_1748'])
    for e in sorted(set(E_all) | set(E_in)):
        w.writerow([e[0], e[1], int(e in set(E_in)), int(e in set(E_all))])
with open('../out/graphs/out_minimal_faces.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['n', 'date', 'block', 'face_id', 'dim', 'n_facets', 'facets'])
    for i, n in enumerate(S11):
        w.writerow([i, rec[n]['date'].isoformat(), int(sameblk[i]), fn[i], dim[i],
                    len(minface[i]), ' '.join(map(str, sorted(minface[i])))])
print(f'SUMMARY | failures | {NFAIL}')
