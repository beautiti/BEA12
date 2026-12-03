# A0: the base alphabet (state space as a bare finite Set) of regime S11.
# Layer 0 only: elements are labels. No order, no addition, no distance,
# no cyclic structure is used anywhere below (only equality and counting).
import sys, warnings, datetime, itertools, math, collections, hashlib
warnings.filterwarnings("ignore")
import openpyxl

SRC = sys.argv[1] if len(sys.argv) > 1 else "R1/data/jspreadsheet.xlsx"
print("source:", SRC, "sha256:", hashlib.sha256(open(SRC, "rb").read()).hexdigest())

def as_date(v):
    if isinstance(v, datetime.datetime): return v.date()
    return datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()

ws = openpyxl.load_workbook(SRC, read_only=True).active
rows = list(ws.iter_rows(values_only=True))
print("header:", rows[0][:9])
recs = []
for r in rows[1:]:
    recs.append((as_date(r[1]), int(r[0]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])))
recs.sort()
print("records:", len(recs), "; distinct dates:", len({r[0] for r in recs}) == len(recs))

# S11 = the contiguous block from 2011-03-05 to the end (regime boundary as in the repository)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5))
S11 = recs[i0:]
pred = recs[i0 - 1]
print("S11 records:", len(S11), "; first", S11[0][0], "; last", S11[-1][0], "; predecessor", pred[0])

WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
obs_S, obs_C, obs_gap, obs_wd, obs_h, obs_state = [], [], [], [], [], []
prev = pred[0]
for d, _id, q, c in S11:
    S = frozenset(q)                       # S as an unordered 6-element set of labels
    assert len(S) == 6
    gap = (d - prev).days; prev = d        # h: days since the previous record (label only below)
    wd = WD[d.weekday()]
    obs_S.append(S); obs_C.append(c); obs_gap.append(gap); obs_wd.append(wd)
    obs_h.append((gap, wd)); obs_state.append((S, c, (gap, wd)))

print("\n=== ATOMS (ground labels) ===")
A = sorted(set().union(*obs_S))
print("A (labels appearing inside S):", A, "; |A| =", len(A))
print("C labels observed:", sorted(set(obs_C)), "; |Sigma_C| =", len(set(obs_C)))

print("\n=== SIGMA_S : the alphabet of S ===")
N, k = len(A), 6
print("Sigma_S = { 6-element subsets of A } ; |Sigma_S| = C(%d,%d) =" % (N, k), math.comb(N, k))
cnt = sum(1 for _ in itertools.combinations(A, k))
print("enumerated:", cnt, "; equal:", cnt == math.comb(N, k))
print("observed distinct S:", len(set(obs_S)), "of", len(obs_S), "; coverage of Sigma_S:", len(set(obs_S)), "/", cnt)
rep = [s for s, n in collections.Counter(obs_S).items() if n > 1]
print("S values occurring more than once:", len(rep), [sorted(s) for s in rep][:10])

print("\n=== SIGMA_C ===")
print("Sigma_C = {1,...,7} as 7 labels ; observed counts:", dict(sorted(collections.Counter(obs_C).items())))

print("\n=== SIGMA_h (observed, no exclusions) ===")
print("gap labels G:", sorted(set(obs_gap)), "; |G| =", len(set(obs_gap)))
print("weekday labels:", dict(collections.Counter(obs_wd)), "; |weekdays observed| =", len(set(obs_wd)))
H = collections.Counter(obs_h)
print("h = (gap, weekday) pairs observed: |Sigma_h_obs| =", len(H))
for key, n in sorted(H.items(), key=lambda kv: -kv[1]): print("   ", key, n)
nom = {(3, "Tue"), (4, "Sat")}
inn = sum(n for key, n in H.items() if key in nom)
print("nominal pair set {(3,Tue),(4,Sat)}: records inside", inn, "; outside", len(obs_h) - inn)
print("in the nominal set, gap determines weekday and weekday determines gap (bijection):",
      len({g for g, w in nom}) == len({w for g, w in nom}) == len(nom))

print("\n=== OMEGA = Sigma_S x Sigma_C x Sigma_h (Cartesian product of Sets) ===")
sS = math.comb(N, k); sC = 7
for name, sh in [("h_nominal (2 labels)", 2), ("h = weekday only (7 labels)", 7),
                 ("h = gap only, observed (|G|)", len(set(obs_gap))),
                 ("h = (gap,weekday) observed", len(H))]:
    print("  |Omega| with %-30s = %d x %d x %d = %d" % (name, sS, sC, sh, sS * sC * sh))
print("observed distinct (S,C):", len(set(zip(obs_S, obs_C))),
      "; observed distinct (S,C,h):", len(set(obs_state)), "of", len(obs_state))
