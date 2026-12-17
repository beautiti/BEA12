# run.py -- moy / titi. Input: jspreadsheet_3.xlsx only (stdlib + openpyxl).
# Order of layers (document_2, section 4): 1 Definition -> 2 Data -> 3 Identity -> 4 Structure.
# Every printed line is tagged by its kind (SOURCES.md section 0, item 5):
#   [PROOF] derivation that holds for the whole object, re-checked here by computation
#   [ALL]   every option computed, because the definition is not fixed by the owner
#   [STOP]  explicit stop: the step and the missing word are named
#   [DATA]  a count / value computed in this run from the xlsx
import sys, zipfile, re, hashlib, datetime, itertools, collections, warnings
from math import comb, factorial, gcd
from fractions import Fraction
warnings.filterwarnings('ignore')

SRC = sys.argv[1] if len(sys.argv) > 1 else 'jspreadsheet_3.xlsx'
def P(tag, key, *a):
    print(f'[{tag}] {key} ' + ' '.join(str(x) for x in a))

print('# moy run. input', SRC)
print('# sha256', hashlib.sha256(open(SRC, 'rb').read()).hexdigest())

# ---------------------------------------------------------------- reader A: raw XML
def read_xml(path):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    ss = []
    if 'xl/sharedStrings.xml' in names:
        x = z.read('xl/sharedStrings.xml').decode('utf8')
        for si in re.findall(r'<si>(.*?)</si>', x, re.S):
            ss.append(''.join(re.findall(r'<t[^>]*>(.*?)</t>', si, re.S)))
    sheet = [n for n in names if n.startswith('xl/worksheets/sheet')][0]
    x = z.read(sheet).decode('utf8')
    rows = []
    for rm in re.finditer(r'<row [^>]*r="(\d+)"[^>]*>(.*?)</row>', x, re.S):
        cells = {}
        for cm in re.finditer(r'<c ([^>]*?)(?:/>|>(.*?)</c>)', rm.group(2), re.S):
            attrs, body = cm.group(1), cm.group(2) or ''
            ref = re.search(r'r="([A-Z]+)\d+"', attrs).group(1)
            t = re.search(r't="(\w+)"', attrs)
            t = t.group(1) if t else 'n'
            v = re.search(r'<v>(.*?)</v>', body, re.S)
            isv = re.search(r'<is>.*?<t[^>]*>(.*?)</t>', body, re.S)
            if t == 's': val = ss[int(v.group(1))]
            elif t == 'inlineStr': val = isv.group(1) if isv else ''
            else: val = v.group(1) if v else None
            cells[ref] = (t, val)
        rows.append((int(rm.group(1)), cells))
    return rows

XR = read_xml(SRC)
COLS = 'ABCDEFGHI'
# ---------------------------------------------------------------- reader B: openpyxl
import openpyxl
ws = openpyxl.load_workbook(SRC).active
BR = [list(r) for r in ws.iter_rows(values_only=True)]
HEAD = BR[0]
EXCEL0 = datetime.datetime(1899, 12, 30)

def norm_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(v.strip(), '%d/%m/%Y').date()
def norm_int(v):  # owner rule: leading 0 is format only ("01" -> 1)
    return int(str(v).strip())

R = []  # (id, date, x tuple(6), C)
for r in BR[1:]:
    R.append((norm_int(r[0]), norm_date(r[1]), tuple(norm_int(v) for v in r[2:8]), norm_int(r[8])))
n = len(R)
T = list(range(n))  # row index, row 0 = first data row (newest date)
X = [r[2] for r in R]; C = [r[3] for r in R]

# ---------------------------------------------------------------- objects fixed by the owner's text
# document_2: Delta_6(31), AGL(1,37), S11 = 1,749 records / 1,748 transitions.
d, L = 6, 31
NMAX = L + d          # 37 : x in [1..37], slack sum 31
K = 7                 # C in [1..7] (Omega of SOURCES.md R41: |Omega| = 16,273,488 = C(37,6)*7)
def in_omega(x, c):
    return all(1 <= v <= NMAX for v in x) and all(x[i] < x[i+1] for i in range(5)) and 1 <= c <= K
def slack(x):
    return (x[0]-1,) + tuple(x[i+1]-x[i]-1 for i in range(5)) + (NMAX-x[5],)
def colex(x):
    return sum(comb(v-1, i+1) for i, v in enumerate(x))
def colex_inv(r):
    out = []
    for i in range(6, 0, -1):
        v = i
        while comb(v, i) <= r: v += 1
        out.append(v); r -= comb(v-1, i)
    return tuple(reversed(out))
def lex(x):
    r, prev = 0, 0
    for i, v in enumerate(x):
        for u in range(prev+1, v): r += comb(NMAX-u, 5-i)
        prev = v
    return r

# S11: maximal run from row 0 with (x,C) in Omega
s11 = 0
while s11 < n and in_omega(X[s11], C[s11]): s11 += 1
S11 = list(range(s11))

U1 = NMAX**6 * K                       # box [1..37]^6 x [1..7]
xmax_all = max(max(x) for x in X); xmin_all = min(min(x) for x in X)
cmax_all = max(C); cmin_all = min(C)
U2 = (xmax_all-xmin_all+1)**6 * (cmax_all-cmin_all+1)   # observed box of all O
OMEGA = comb(NMAX, 6) * K

print('\n## LAYER 1 - DEFINITION')
# ---- P1 well-definedness & totality, Phi^-1 o Phi = id
cnt = collections.Counter(); fails_colex = fails_lex = 0
seen_colex = set(); seen_lex = set(); total = 0
for x in itertools.combinations(range(1, NMAX+1), 6):
    total += 1
    rc = colex(x); rl = lex(x)
    seen_colex.add(rc); seen_lex.add(rl)
    if colex_inv(rc) != x: fails_colex += 1
P('PROOF', 'P1', 'enumerated |Omega_x| =', total, '= C(37,6) =', comb(37, 6))
P('PROOF', 'P1', 'colex: image size', len(seen_colex), 'min', min(seen_colex), 'max', max(seen_colex),
  'injective', len(seen_colex) == total, 'onto [0,C(37,6))', seen_colex == set(range(total)),
  '#{x: colex^-1(colex(x)) != x} =', fails_colex)
P('PROOF', 'P1', 'lex: image size', len(seen_lex), 'injective', len(seen_lex) == total,
  'onto [0,C(37,6))', seen_lex == set(range(total)))
del seen_colex, seen_lex
P('PROOF', 'P1', 'Phi(x,C)=(colex(x),C): Omega -> [0,%d) x [1..%d] bijective = product of bijections; |Omega| =' % (comb(37, 6), K), OMEGA)
# on O: well-definedness of every field-to-field map (the map f is not named -> all options)
fields = {'id': lambda k: R[k][0], 'date': lambda k: R[k][1], 'x': lambda k: R[k][2],
          'C': lambda k: R[k][3], '(x,C)': lambda k: (R[k][2], R[k][3]), 'row': lambda k: k}
for scope, idx in (('O_all', T), ('O_S11', S11)):
    for a in fields:
        for b in fields:
            if a == b: continue
            m = collections.defaultdict(set)
            for k in idx: m[fields[a](k)].add(fields[b](k))
            conf = sum(1 for v in m.values() if len(v) > 1)
            rep = sum(1 for k2 in m if sum(1 for k in idx if fields[a](k) == k2) > 1) if conf else None
            P('ALL', 'P1', scope, f'f:{a}->{b}', 'keys', len(m), 'keys with >1 value', conf,
              'single-valued', conf == 0)

# ---- P2 SAT / refutation
P('PROOF', 'P2', '|Omega_def| =', OMEGA, '; U1 = [1..37]^6 x [1..7], |U1| =', U1,
  '; empty < Omega_def < U1 :', 0 < OMEGA < U1)
P('DATA', 'P2', 'U2 = observed box of all O: x in [%d..%d], C in [%d..%d], |U2| =' % (xmin_all, xmax_all, cmin_all, cmax_all), U2,
  '; empty < Omega_def < U2 :', 0 < OMEGA < U2)
P('PROOF', 'P2', 'ratio |Omega|/|U1| =', Fraction(OMEGA, U1), '=', f'{OMEGA/U1:.6e}')
P('DATA', 'P2', 'ratio |Omega|/|U2| =', Fraction(OMEGA, U2), '=', f'{OMEGA/U2:.6e}')

# ---- P3 reparametrization x <-> slack
def comps(total, parts):
    if parts == 1: yield (total,); return
    for a in range(total+1):
        for rest in comps(total-a, parts-1): yield (a,) + rest
A = set(); B = set()
for s in comps(L, 7):
    x = tuple(itertools.accumulate((s[0]+1,) + tuple(v+1 for v in s[1:6])))
    A.add(x)
for x in itertools.combinations(range(1, NMAX+1), 6): B.add(x)
P('PROOF', 'P3', '|Omega_slack| = #{s in Z^7_{>=0}: sum s = 31} =', len(A), '; |unslack(Omega_slack) symdiff Omega_x| =', len(A ^ B))
del A, B
dis = sum(1 for k in T if (all(v >= 0 for v in slack(X[k])) and sum(slack(X[k])) == L)
          != (all(1 <= v <= NMAX for v in X[k]) and all(X[k][i] < X[k][i+1] for i in range(5))))
P('DATA', 'P3', 'O_all: #{rows: [slack(x) in Delta_6(31)] != [x in Omega_x]} =', dis, 'of', n)

print('\n## LAYER 2 - DATA')
# ---- D1 inclusion & coverage
out_all = [k for k in T if not in_omega(X[k], C[k])]
P('DATA', 'D1', 'O_all: |T| =', n, '; |O \\ Omega| =', len(out_all), '; |O cap Omega| =', n-len(out_all))
P('DATA', 'D1', 'O_all: rows outside U1 =', sum(1 for k in T if not (all(1 <= v <= 37 for v in X[k]) and 1 <= C[k] <= 7)),
  '; rows with x not strictly increasing =', sum(1 for k in T if not all(X[k][i] < X[k][i+1] for i in range(5))))
for k in T:
    if not all(X[k][i] < X[k][i+1] for i in range(5)):
        P('DATA', 'D1', 'row (excel row %d) not strictly increasing:' % (k+2), R[k][0], R[k][1], X[k], C[k])
P('DATA', 'D1', 'S11 = maximal run from newest row inside Omega: rows', s11, '; ids', R[0][0], '..', R[s11-1][0],
  '; dates', R[s11-1][1], '..', R[0][1], '; first row after run:', R[s11][0], R[s11][1], X[s11], C[s11] if s11 < n else '')
for scope, idx in (('O_S11', S11), ('O_all_in_Omega', [k for k in T if in_omega(X[k], C[k])])):
    im = {(X[k], C[k]) for k in idx}; imx = {X[k] for k in idx}
    P('DATA', 'D1', scope, '|O \\ Omega| =', sum(1 for k in idx if not in_omega(X[k], C[k])),
      '; |Im(O)| =', len(im), '; |Im|/|Omega| =', Fraction(len(im), OMEGA), '=', f'{len(im)/OMEGA:.6e}',
      '; |Omega \\ Im| =', OMEGA-len(im))
    P('DATA', 'D1', scope, '|Im_x| =', len(imx), '; |Im_x|/C(37,6) =', f'{len(imx)/comb(37,6):.6e}',
      '; |Im_C| =', len({C[k] for k in idx}), 'of', K)

# ---- D2 counts
def blocks_of(labels):
    b = 1
    for k in range(1, len(labels)):
        if labels[k] != labels[k-1]: b += 1
    return b
gap_lab = [0]*n
for k in range(1, n): gap_lab[k] = gap_lab[k-1] + (R[k-1][0]-R[k][0] != 1)
om_lab = [0]*n
for k in range(1, n): om_lab[k] = om_lab[k-1] + (in_omega(X[k], C[k]) != in_omega(X[k-1], C[k-1]))
PARTS = {'b1_whole': [0]*n, 'id_step_ne_1': gap_lab, 'Omega_membership_runs': om_lab}
for scope, idx in (('O_all', T), ('O_S11', S11)):
    im = collections.Counter((X[k], C[k]) for k in idx); imx = collections.Counter(X[k] for k in idx)
    P('DATA', 'D2', scope, '|T| =', len(idx), '; |Im (x,C)| =', len(im), '; n-|Im| =', len(idx)-len(im),
      '; m(u)>=2:', sorted((m, u) for u, m in im.items() if m > 1))
    P('DATA', 'D2', scope, '|Im x| =', len(imx), '; n-|Im x| =', len(idx)-len(imx),
      '; x with m>=2:', sorted((m, u) for u, m in imx.items() if m > 1))
    for pn, lab in PARTS.items():
        b = len({lab[k] for k in idx})
        P('ALL', 'D2', scope, 'partition', pn, ': b =', b, '; transitions |T|-b =', len(idx)-b)
P('DATA', 'D2', 'id steps (id[t]-id[t+1]) histogram on O_all:', sorted(collections.Counter(R[k-1][0]-R[k][0] for k in range(1, n)).items()))

# ---- D3 observed vs axiomatic bounds
for scope, idx in (('O_S11', S11), ('O_all', T)):
    for i in range(6):
        col = [X[k][i] for k in idx]
        P('DATA', 'D3', scope, f'x{i+1}: observed [{min(col)},{max(col)}] ; Omega [{i+1},{L+i+1}]',
          'inf attained', min(col) == i+1, 'sup attained', max(col) == L+i+1)
    col = [C[k] for k in idx]
    P('DATA', 'D3', scope, f'C : observed [{min(col)},{max(col)}] ; Omega [1,{K}]', 'inf attained', min(col) == 1, 'sup attained', max(col) == K)
    for i in range(7):
        col = [slack(X[k])[i] for k in idx]
        P('DATA', 'D3', scope, f's{i}: observed [{min(col)},{max(col)}] ; Delta_6(31) [0,{L}]',
          'conv(O) touches facet s%d=0:' % i, min(col) == 0, '; vertex s%d=31 attained:' % i, max(col) == L)
    for i in range(5):
        col = [X[k][i+1]-X[k][i] for k in idx]
        P('DATA', 'D3', scope, f'g{i+1}=x{i+2}-x{i+1}: observed [{min(col)},{max(col)}] ; Omega [1,{L+1}]')

# ---- D4 lossless round trip
xml_rows = [r for r in XR]
P('DATA', 'D4', 'reader A (raw XML) rows =', len(xml_rows), '; reader B (openpyxl) rows =', len(BR),
  '; data rows =', len(BR)-1, '; xml row numbers consecutive 1..N:', [r[0] for r in xml_rows] == list(range(1, len(xml_rows)+1)))
mism = 0; lead0 = collections.Counter(); types = collections.Counter(); rt_plain = rt_meta = 0
for (rn, cells), brow in zip(xml_rows[1:], BR[1:]):
    ok_plain = ok_meta = True
    for j, col in enumerate(COLS):
        t, raw = cells.get(col, (None, None))
        types[(col, t)] += 1
        if j == 1:  # date
            dv = norm_date(brow[1]); rawd = EXCEL0.date() + datetime.timedelta(days=int(float(raw))) if t == 'n' else norm_date(raw)
            if dv != rawd: mism += 1
            continue
        v = norm_int(brow[j])
        if str(int(raw)) != str(v): mism += 1
        if t in ('s', 'str', 'inlineStr') and len(raw) > 1 and raw.startswith('0'): lead0[col] += 1
        back_plain = str(v)
        back_meta = (str(v).zfill(len(raw)) if (t in ('s', 'str', 'inlineStr') and raw.startswith('0')) else str(v))
        if back_plain != raw: ok_plain = False
        if back_meta != raw: ok_meta = False
    rt_plain += ok_plain; rt_meta += ok_meta
P('DATA', 'D4', 'cell value mismatches reader A vs reader B after owner normalisation =', mism)
P('DATA', 'D4', 'cell storage types (column, xml type) =', sorted(types.items()))
P('DATA', 'D4', 'cells with explicit leading 0 by column =', sorted(lead0.items()), '; total', sum(lead0.values()))
P('DATA', 'D4', 'rows whose integer fields re-encode to the raw strings: without width metadata', rt_plain, 'of', n,
  '; with width metadata', rt_meta, 'of', n)
enc = [(R[k][0], R[k][1].isoformat(), *X[k], C[k]) for k in T]
txt = '\n'.join(','.join(str(v) for v in e) for e in enc)
dec = [tuple([int(a), b] + [int(v) for v in rest]) for a, b, *rest in (l.split(',') for l in txt.split('\n'))]
P('DATA', 'D4', 'decode(encode(r_t)) == r_t over normalised records:', sum(1 for a, b in zip(enc, dec) if tuple(a) == b), 'of', n)
dd = [(R[k-1][1]-R[k][1]).days for k in range(1, n)]
P('DATA', 'D4', 'row index vs date: dates strictly decreasing with row index:', all(v > 0 for v in dd),
  '; date diffs (days) histogram', sorted(collections.Counter(dd).items()))
idd = [R[k-1][0]-R[k][0] for k in range(1, n)]
P('DATA', 'D4', 'row index vs id: ids strictly decreasing with row index:', all(v > 0 for v in idd),
  '; rows where id increases:', [(k+2, R[k-1][0], R[k][0]) for k in range(1, n) if idd[k-1] < 0])
P('DATA', 'D4', 'ids unique:', len({r[0] for r in R}) == n, '; dates unique:', len({r[1] for r in R}) == n)

print('\n## LAYER 3 - IDENTITY')
# I1/I2/I3: each identity on Omega (deductive scope) and on O (observed scope)
# (a) sum s = 31 in x-representation: telescoping, holds for every real 6-tuple -> no refutation power
tele = sum(1 for k in T if sum(slack(X[k])) != L)
P('PROOF', 'I1', '(a) sum_i s_i(x) = 37-6 = 31 telescopes for every 6-tuple -> no refutation power; check on O_all: #{LHS!=RHS} =', tele, 'of', n)
# replacement with refutation power: s(x) in Delta_6(31) i.e. sum s = 31 AND s_i >= 0
neg = [k for k in T if min(slack(X[k])) < 0]
P('DATA', 'I1', '(a\') replacement: #{rows: some s_i(x) < 0} on O_all =', len(neg), 'of', n,
  '; on O_S11 =', sum(1 for k in S11 if min(slack(X[k])) < 0), 'of', s11)
P('DATA', 'I2', '(a\') verdict forall t in O_all:', 'REFUTED' if neg else 'HOLDS', '; forall t in O_S11:',
  'REFUTED' if any(min(slack(X[k])) < 0 for k in S11) else 'HOLDS')
# (b) Phi^-1 o Phi = id
P('PROOF', 'I3', '(b) Omega scope: #{x in Omega: colex^-1(colex(x)) != x} =', fails_colex, '(see P1)')
f_o = sum(1 for k in T if in_omega(X[k], C[k]) and colex_inv(colex(X[k])) != X[k])
P('DATA', 'I3', '(b) O scope: #{t in O cap Omega: Phi^-1 Phi != id} =', f_o, 'of', n-len(out_all),
  '; on O_S11:', sum(1 for k in S11 if colex_inv(colex(X[k])) != X[k]), 'of', s11)
# (c) Vandermonde on Omega: #{x in Omega: |x cap [1..a]| = j} = C(a,j) C(37-a,6-j) for all a, j
cntv = collections.Counter()
for x in itertools.combinations(range(1, NMAX+1), 6):
    for a in range(NMAX+1):
        cntv[(a, sum(1 for v in x if v <= a))] += 1
bad = sum(1 for a in range(NMAX+1) for j in range(7) if cntv[(a, j)] != comb(a, j)*comb(NMAX-a, 6-j))
P('PROOF', 'I1', '(c) Vandermonde split counts on Omega_x: #{(a,j): count != C(a,j)C(37-a,6-j)} =', bad, 'of', (NMAX+1)*7,
  '; sum_j C(a,j)C(37-a,6-j) = C(37,6) for all a:', all(sum(comb(a, j)*comb(NMAX-a, 6-j) for j in range(7)) == comb(37, 6) for a in range(NMAX+1)))
del cntv
# (d) Moebius inversion mu*zeta=delta : the poset is not named in the owner's text
P('STOP', 'I1', '(d) Moebius mu*zeta=delta: step = choose the poset; missing word = the poset (incidence algebra) on which mu is taken')
# (e) l0 = 0 on supp: Hamming distance between raw field list and re-encoded field list
P('DATA', 'I1', '(e) l0(raw, decode(encode(raw))) = 0 rows (owner normalisation):', sum(1 for a, b in zip(enc, dec) if tuple(a) == b), 'of', n)

print('\n## LAYER 4 - STRUCTURE')
# ---- S1 groups: trivial {e} vs free; Lagrange / orbit-stabilizer; Burnside
def count_k_subsets_fixed(cycles, k):
    ways = [1] + [0]*k
    for c in cycles:
        for s in range(k, c-1, -1): ways[s] += ways[s-c]
    return ways[k]
def cycles_of(perm):
    seen = set(); out = []
    for i in range(len(perm)):
        if i in seen: continue
        j, l = i, 0
        while j not in seen: seen.add(j); j = perm[j]; l += 1
        out.append(l)
    return out
Zp = 37
def to_z(v): return v % Zp          # 1..36 -> 1..36, 37 -> 0
def from_z(z): return Zp if z == 0 else z
GROUPS = {}
GROUPS['trivial{e}'] = [list(range(Zp))]
GROUPS['Z2 reflection v->38-v'] = [list(range(Zp)), [to_z(38-from_z(z)) for z in range(Zp)]]
GROUPS['Z37 translations'] = [[(z+b) % Zp for z in range(Zp)] for b in range(Zp)]
GROUPS['AGL(1,37)'] = [[(a*z+b) % Zp for z in range(Zp)] for a in range(1, Zp) for b in range(Zp)]
im_x_s11 = {X[k] for k in S11}
for gname, G in GROUPS.items():
    fix = [count_k_subsets_fixed(cycles_of(g), 6) for g in G]
    tot = sum(fix)
    P('PROOF', 'S1', gname, '|G| =', len(G), '; Burnside sum Fix =', tot, '; |G| divides sum:', tot % len(G) == 0,
      '; #orbits on 6-subsets of [37] =', tot // len(G) if tot % len(G) == 0 else 'n/a')
    # orbit-stabilizer on Im_x(O_S11)
    orbit_id = {}; stab_ok = 0; lens = collections.Counter(); closed_fail = 0
    for x in im_x_s11:
        zx = frozenset(to_z(v) for v in x)
        orb = set(); st = 0
        for g in G:
            img = frozenset(g[z] for z in zx); orb.add(img); st += (img == zx)
        stab_ok += (len(orb)*st == len(G)); lens[len(orb)] += 1
        orbit_id[x] = min(tuple(sorted(o)) for o in orb)
        for g in G:
            y = tuple(sorted(from_z(g[z]) for z in zx))
            if y not in im_x_s11: closed_fail += 1; break
    P('DATA', 'S1', gname, 'on Im_x(O_S11) (|Im_x| = %d):' % len(im_x_s11), '#{|orb|*|stab| = |G|} =', stab_ok,
      '; orbit lengths', sorted(lens.items()), '; all lengths divide |G|:', all(len(G) % l == 0 for l in lens),
      '; #orbits hit =', len(set(orbit_id.values())), '; #{u in Im: exists g, g.u notin Im} =', closed_fail,
      '; g.Im = Im for all g:', closed_fail == 0)
# S7 on slack coordinates (symmetry of Delta_6(31))
orbs = collections.Counter()
for s in comps(L, 7): orbs[tuple(sorted(s))] += 1
okos = all(factorial(7) % v == 0 for v in orbs.values())
P('PROOF', 'S1', 'S7 permuting slack coords: |G| = 5040 ; #orbits on Delta_6(31) =', len(orbs), '; every orbit length divides 5040:', okos,
  '; sum of orbit lengths =', sum(orbs.values()))
im_s = {slack(x) for x in im_x_s11}
fail = sum(1 for s in im_s if any(p not in im_s for p in set(itertools.permutations(s))))
P('DATA', 'S1', 'S7 on Im_slack(O_S11): #orbits hit =', len({tuple(sorted(s)) for s in im_s}), '; #{u in Im: some sigma.u notin Im} =', fail,
  '; closed:', fail == 0)
P('PROOF', 'S1', 'Sym(Omega_x) acts transitively -> Im closed iff Im = Omega_x ; |Im_x(O_S11)| =', len(im_x_s11), 'vs', comb(37, 6), ':', len(im_x_s11) == comb(37, 6))
# ---- S1 geometry: cube vs simplex, Ehrhart, 1/d!
P('PROOF', 'S1', 'Ehrhart L_{Delta_6}(31) = C(31+6,6) =', comb(37, 6), '; enumerated lattice points of Delta_6(31) =', sum(1 for _ in comps(L, 7)))
P('PROOF', 'S1', 'cube [0,31]^6 lattice points = 32^6 =', 32**6, '; ratio simplex/cube lattice =', Fraction(comb(37, 6), 32**6), '=', f'{comb(37,6)/32**6:.6e}')
P('PROOF', 'S1', 'volume {y in [0,31]^6 : sum y <= 31} = 31^6/6! =', Fraction(31**6, 720), '; cube volume 31^6 =', 31**6,
  '; ratio =', Fraction(31**6, 720) / 31**6, '= 1/d! with d=6:', Fraction(31**6, 720) / 31**6 == Fraction(1, factorial(6)))
for t in range(0, 6):
    P('PROOF', 'S1', f'Ehrhart check t={t}: #lattice points of Delta_6(t) =', sum(1 for _ in comps(t, 7)), '; C(t+6,6) =', comb(t+6, 6))
bnd = sum(1 for k in S11 if min(slack(X[k])) == 0)
P('DATA', 'S1', 'O_S11 points on boundary of Delta_6(31) (some s_i=0):', bnd, '; interior (all s_i>0):', s11-bnd)
P('PROOF', 'S1', 'Delta_6(31): boundary lattice points =', comb(37, 6) - comb(31, 6), '; interior = C(31,6) =', comb(31, 6))
# ---- S1 states: Myhill-Nerode. The language is not named -> all options listed below
def suffix_automaton_states(seq):
    sa_next = [{}]; link = [-1]; length = [0]; last = 0
    for ch in seq:
        cur = len(length); length.append(length[last]+1); link.append(0); sa_next.append({})
        p = last
        while p != -1 and ch not in sa_next[p]: sa_next[p][ch] = cur; p = link[p]
        if p != -1:
            q = sa_next[p][ch]
            if length[p]+1 == length[q]: link[cur] = q
            else:
                cl = len(length); length.append(length[p]+1); link.append(link[q]); sa_next.append(dict(sa_next[q]))
                while p != -1 and sa_next[p].get(ch) == q: sa_next[p][ch] = cl; p = link[p]
                link[q] = cl; link[cur] = cl
        last = cur
    return len(length)
ALPH = {'C': lambda k: C[k], 'x': lambda k: X[k], '(x,C)': lambda k: (X[k], C[k])}
for scope, idx in (('O_S11', S11), ('O_all', T)):
    seq_time = list(reversed(idx))  # oldest -> newest
    for an, f in ALPH.items():
        q = suffix_automaton_states([f(k) for k in seq_time])
        P('ALL', 'S1', scope, 'language = Suffixes(w), w = alphabet', an, 'in time order: minimal DFA |Q| =', q,
          '; bounds n+1 =', len(idx)+1, '<= |Q| <=', 2*len(idx)-1, '; memoryless |Q|=1:', q == 1)
P('STOP', 'S1', 'Myhill-Nerode: step = fix the language L; missing word = which language over which alphabet (owner decision per SOURCES.md 0.1)')
# ---- S1 graphs: Markov-1 transition graph on alphabet C within O_S11
def scc_count(nodes, edges):
    adj = collections.defaultdict(list); radj = collections.defaultdict(list)
    for a, b in edges: adj[a].append(b); radj[b].append(a)
    order = []; seen = set()
    for s0 in nodes:
        if s0 in seen: continue
        stack = [(s0, iter(adj[s0]))]; seen.add(s0)
        while stack:
            v, it = stack[-1]
            for w in it:
                if w not in seen: seen.add(w); stack.append((w, iter(adj[w]))); break
            else: order.append(v); stack.pop()
    comp = {}; c = 0
    for s0 in reversed(order):
        if s0 in comp: continue
        st = [s0]; comp[s0] = c
        while st:
            v = st.pop()
            for w in radj[v]:
                if w not in comp: comp[w] = c; st.append(w)
        c += 1
    return c
for scope, idx in (('O_S11', S11), ('O_all', T)):
    for an, f in ALPH.items():
        nodes = {f(k) for k in idx}
        e = {(f(idx[j+1]), f(idx[j])) for j in range(len(idx)-1)}  # older -> newer
        P('DATA', 'S1', scope, 'transition graph alphabet', an, ': |V| =', len(nodes), '; |E| (distinct) =', len(e),
          '; |E(K_V with loops)| =', len(nodes)**2, '; #SCC =', scc_count(nodes, e))

# ---- S2 minimality: remove one constraint at a time
def count_box(lo, hi, rel, csz):
    # lo/hi per x position, rel[i] in {'<', None} between x_i and x_{i+1}; csz = number of C values
    if any(l > h for l, h in zip(lo, hi)): return 0
    ways = {v: 1 for v in range(lo[0], hi[0]+1)}
    for i in range(1, 6):
        nw = {}
        acc = 0; tot = sum(ways.values())
        for v in range(lo[i], hi[i]+1):
            if rel[i-1] == '<': nw[v] = sum(c for u, c in ways.items() if u < v)
            else: nw[v] = tot
        ways = nw
    return sum(ways.values()) * csz
for uname, (blo, bhi, clo, chi) in {'U1=[1..37]^6x[1..7]': (1, 37, 1, 7),
                                     'U2=[%d..%d]^6x[%d..%d]' % (xmin_all, xmax_all, cmin_all, cmax_all): (xmin_all, xmax_all, cmin_all, cmax_all)}.items():
    cons = [('x%d>=1' % (i+1), 'lo', i) for i in range(6)] + [('x%d<=37' % (i+1), 'hi', i) for i in range(6)] + \
           [('x%d<x%d' % (i+1, i+2), 'rel', i) for i in range(5)] + [('C>=1', 'clo', 0), ('C<=7', 'chi', 0), ('sum s=31', 'tele', 0)]
    def omega_count(drop):
        lo = [blo]*6; hi = [bhi]*6; rel = ['<']*5; cl, ch = clo, chi
        for nm, kind, i in cons:
            if nm == drop: continue
            if kind == 'lo': lo[i] = max(lo[i], 1)
            if kind == 'hi': hi[i] = min(hi[i], 37)
            if kind == 'clo': cl = max(cl, 1)
            if kind == 'chi': ch = min(ch, 7)
        if drop and drop.startswith('x') and '<x' in drop: rel[int(drop[1])-1] = None
        return count_box(lo, hi, rel, ch-cl+1)
    base = omega_count(None)
    P('PROOF', 'S2', uname, '|Omega(C)| =', base)
    for nm, kind, i in cons:
        v = omega_count(nm)
        P('PROOF', 'S2', uname, 'drop', nm, ': |Omega(C\\{c})| =', v, '; strictly larger:', v > base, '; redundant:', v == base)
P('PROOF', 'S2', 'slack representation in Z^7: dropping sum s=31 or any s_i>=0 gives an infinite set (unbounded) -> each is irredundant')

# memory order m on Markov-m maps: keys (previous m symbols) -> next symbol, inside blocks of each partition
def markov(seq_blocks, m):
    mp = collections.defaultdict(collections.Counter)
    for blk in seq_blocks:
        for j in range(m, len(blk)):
            mp[tuple(blk[j-m:j])][blk[j]] += 1
    keys = len(mp); rep = sum(1 for v in mp.values() if sum(v.values()) >= 2)
    conf = sum(1 for v in mp.values() if len(v) >= 2)
    return keys, rep, conf
def split_blocks(idx, lab, f):
    out = collections.OrderedDict()
    for k in reversed(idx): out.setdefault(lab[k], []).append(f(k))  # time order inside block
    return list(out.values())
for scope, idx in (('O_S11', S11), ('O_all', T)):
    for pn, lab in PARTS.items():
        for an, f in ALPH.items():
            blks = split_blocks(idx, lab, f)
            first_zero = None; rows = []
            for m in range(0, 9):
                kk, rep, conf = markov(blks, m)
                rows.append((m, kk, rep, conf))
                if conf == 0 and first_zero is None: first_zero = m
                if rep == 0: break
            for m, kk, rep, conf in rows:
                P('ALL', 'S2', scope, pn, 'alphabet', an, f'm={m}: keys={kk} repeated_keys(mult>=2)={rep} conflicting_keys={conf}',
                  '; refutation power (repeated_keys>0):', rep > 0)
            if first_zero is not None:
                kk, rep, conf = rows[first_zero][1:]
                P('ALL', 'S2', scope, pn, 'alphabet', an, 'least m with 0 conflicts =', first_zero,
                  '; at that m repeated_keys =', rep, '-> claim has refutation power:', rep > 0,
                  '; conflicts at m-1 =', rows[first_zero-1][3] if first_zero > 0 else 'n/a')

# ---- S3 block / regime boundary preservation
for pn, lab in PARTS.items():
    b = len(set(lab))
    cross = sum(1 for k in range(1, n) if lab[k] != lab[k-1])
    P('ALL', 'S3', 'O_all partition', pn, ': b =', b, '; within-block transitions =', n-b, '; cross-boundary pairs excluded =', cross)
    for an, f in ALPH.items():
        within = set(); pooled = set()
        for k in range(1, n):
            e = (f(k), f(k-1)); pooled.add(e)
            if lab[k] == lab[k-1]: within.add(e)
        nodes = {f(k) for k in T}
        P('ALL', 'S3', 'O_all partition', pn, 'alphabet', an, ': #SCC within blocks =', scc_count(nodes, within),
          '; #SCC pooled across blocks =', scc_count(nodes, pooled), '; edges only created by crossing =', len(pooled - within))
P('STOP', 'S3', 'step = choose the block criterion; missing word = the owner\'s partition rule (SOURCES.md 0.1); all three listed partitions computed above')

print('\n## DATA PROPERTIES (document_2 section 2, seven classes) on O_S11 and O_all')
for scope, idx in (('O_S11', S11), ('O_all', T)):
    xs = [X[k] for k in idx]
    P('DATA', 'DP-order', scope, 'strictly increasing x:', sum(1 for x in xs if all(x[i] < x[i+1] for i in range(5))), 'of', len(idx),
      '; AllDifferent within record:', sum(1 for x in xs if len(set(x)) == 6))
    inv = sum(1 for a, b in itertools.combinations([x for x in set(xs) if all(1 <= v <= 37 for v in x) and all(x[i] < x[i+1] for i in range(5))], 2)
              if (colex(a) < colex(b)) != (lex(a) < lex(b)))
    P('DATA', 'DP-order', scope, 'pairs of distinct valid x whose colex order differs from lex order =', inv)
    par = collections.Counter(sum(x) % 2 for x in xs)
    P('DATA', 'DP-intra', scope, 'sum(x) mod 2 histogram', sorted(par.items()), '; #odd values per record histogram', sorted(collections.Counter(sum(v % 2 for v in x) for x in xs).items()))
    P('DATA', 'DP-seq', scope, 'C deltas histogram (newer-older)', sorted(collections.Counter(C[idx[j]]-C[idx[j+1]] for j in range(len(idx)-1)).items()))
    words = collections.Counter((C[idx[j+1]], C[idx[j]]) for j in range(len(idx)-1))
    P('DATA', 'DP-seq', scope, 'C words length 2 present =', len(words), 'of', len({C[k] for k in idx})**2,
      '; absent =', len(set(itertools.product(sorted({C[k] for k in idx}), repeat=2)) - set(words)))
print('# end')
