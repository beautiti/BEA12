"""G2 - GEOMETRIC AND ALGEBRAIC STRUCTURE OF h (= days between Tuesday and Saturday, anchored at Tuesday). Exact; no probability.
 Day line Z, Tuesday = 0. Nominal day set P = {0, 4} + 7Z (Tuesdays and Saturdays).
 Geometry:
   (G-a) consecutive points of P are separated alternately by 4 (Tue->Sat) and 3 (Sat->Tue): h in {4, 3};
   (G-b) the week read from Tuesday is the composition (4,3), a lattice point of 7*Delta_1; read from Saturday it is (3,4);
   (G-c) on the week circle Z/7 the nominal phases are {0, 4}; phase(t+1) = phase(t) + h_{t+1} (mod 7).
 Algebra:
   (A-a) h as a displacement in Z/7: 4 + 3 = 0 (mod 7), i.e. 3 = -4: the nominal h are the pair {4, -4};
   (A-b) the step map sigma(h) = 7 - h exchanges 4 and 3 and sigma^2 = id: the group Z/2;
   (A-c) symmetry group of P inside the isometries x -> e*x + b of Z (e = +-1): translations by 7Z and reflections
         x -> 4 + 7k - x (infinite dihedral group); modulo 7: the stabiliser of {0,4} in the dihedral group D7 (all 14 maps
         enumerated) is {id, x -> 4 - x} = Z/2;
   (A-d) anchoring at Tuesday (fixing phase 0) leaves only the identity: the reflection, which exchanges (4,3) and (3,4), is removed.
 Data (every S11 element, sets and their sizes only): value set of h, of h mod 7, transitions with h_t in {3,4} and
 h_{t+1} = 7 - h_t, and the identity phase(t+1) = phase(t) + h_{t+1} (mod 7) on all transitions."""
import os, csv, datetime, warnings
warnings.filterwarnings('ignore')
import openpyxl
inP = lambda x: x % 7 in (0, 4)
Pw = [x for x in range(0, 70) if inP(x)]
gaps = [Pw[j + 1] - Pw[j] for j in range(len(Pw) - 1)]
print('(G-a) P in [0,70):', Pw, '; gaps:', gaps, '; alternate 4,3:', all(g == (4 if j % 2 == 0 else 3) for j, g in enumerate(gaps)))
readT = ((4 - 0) % 7, (0 - 4) % 7); readS = ((0 - 4) % 7, (4 - 0) % 7)
print('(G-b) week read from Tue:', readT, '; read from Sat:', readS, '; both in 7*Delta_1:', sum(readT) == 7 == sum(readS),
      '; distinct:', readT != readS, '; rotation (a,b)->(b,a) maps one to the other:', readS[::-1] == readT)
print('(G-c) nominal phases on Z/7:', sorted({x % 7 for x in Pw}), '; phase(Sat) = phase(Tue) + 4:', (0 + 4) % 7 == 4,
      '; phase(next Tue) = phase(Sat) + 3:', (4 + 3) % 7 == 0)
print('(A-a) 4 + 3 mod 7 =', (4 + 3) % 7, '; -4 mod 7 =', (-4) % 7, '; nominal h = {4, -4 mod 7}:', {4, (-4) % 7} == {3, 4})
sig = lambda h: 7 - h
print('(A-b) sigma(4) =', sig(4), '; sigma(3) =', sig(3), '; sigma^2 = id on {3,4}:', all(sig(sig(h)) == h for h in (3, 4)))
iso = [(e, b) for e in (1, -1) for b in range(-21, 22) if all(inP(e * x + b) for x in range(0, 7) if inP(x))
       and all(inP(x) for x in range(-7, 14) if inP(e * x + b))]
print('(A-c) isometries x->e*x+b of Z with |b|<=21 preserving P:', iso)
print('      translations: b in', [b for e, b in iso if e == 1], '(= 7Z in the window); reflections: b in', [b for e, b in iso if e == -1], '(= 4 + 7Z)')
D7 = [(e, b) for e in (1, -1) for b in range(7)]
stab = [(e, b) for e, b in D7 if {(e * x + b) % 7 for x in (0, 4)} == {0, 4}]
print('      D7 enumerated:', len(D7), 'maps; stabiliser of {0,4}:', stab, '-> order', len(stab))
anch = [(e, b) for e, b in stab if (e * 0 + b) % 7 == 0]
print('(A-d) stabiliser elements that fix Tuesday (phase 0):', anch, '-> order', len(anch))
H = os.path.dirname(os.path.abspath(__file__))
ws = openpyxl.load_workbook(os.path.join(H, '..', 'data', 'jspreadsheet.xlsx'), read_only=True).worksheets[0]
rows = []
for i, r in enumerate(ws.iter_rows(values_only=True)):
    if i == 0 or r[0] is None: continue
    d = r[1] if not isinstance(r[1], str) else datetime.datetime.strptime(r[1].strip(), '%d/%m/%Y')
    rows.append(d.date())
rows.sort()
sg = {r['date']: r['segment'] for r in csv.DictReader(open(os.path.join(H, '..', 'data', 'stage2_colex_formal.csv')))}
idx = [i for i, d in enumerate(rows) if sg[d.isoformat()] == 'S11']
h = [(rows[i] - rows[i - 1]).days for i in idx]
ph = [(rows[i].weekday() - 1) % 7 for i in idx]
n = len(idx)
print(f'DATA ({n} elements): value set of h:', sorted(set(h)), '; value set of h mod 7:', sorted({v % 7 for v in h}))
print('  identity phase(t+1) = phase(t) + h_{t+1} (mod 7) on all', n - 1, 'transitions:', all((ph[t] + h[t + 1]) % 7 == ph[t + 1] for t in range(n - 1)))
print('  elements with h in {3,4}:', sum(1 for v in h if v in (3, 4)), '; elements at a nominal phase with the nominal h '
      '(Tue with 3, Sat with 4):', sum(1 for v, p in zip(h, ph) if (p, v) in ((0, 3), (4, 4))))
alt = sum(1 for t in range(n - 1) if h[t] in (3, 4) and h[t + 1] == 7 - h[t])
print('  transitions with h_t in {3,4} and h_{t+1} = sigma(h_t) = 7 - h_t:', alt, 'of', n - 1)
