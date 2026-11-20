# A5: which "mod" makes the declared wrap-around true on Delta?
# D1 = owner's L31 = 31*A6 acting on s (gaps).  D2 = Z/37 acting on the elements x of S (AGL(1,37): x -> a x + b).
# Criterion (from the owner's own text): a step that crosses the boundary must wrap back INTO Delta (closure).
import sys, warnings, datetime, itertools, math
warnings.filterwarnings("ignore")
import openpyxl
def s_of(x): return (x[0] - 1,) + tuple(x[i + 1] - x[i] - 1 for i in range(5)) + (37 - x[5],)

print("=== D1: translation by v = e0 - e6 on s, reduced mod L31 = 31*A6 ===")
inside = vertex = out = 0
for x in itertools.combinations(range(1, 38), 6):
    s = s_of(x); r = [(a + b) % 31 for a, b in zip(s, (1, 0, 0, 0, 0, 0, -1))]
    if sum(r) == 31: inside += 1
    elif sum(r) == 0: vertex += 1
    else: out += 1
print("points of Delta: %d ; image class in Delta: %d ; image = vertex class: %d ; image class OUTSIDE Delta: %d"
      % (math.comb(37, 6), inside, vertex, out))
print("-> under D1 the step leaves Delta from the whole facet s6 = 0 (C(36,5) = %d points; %d of them leave Delta)" % (math.comb(36, 5), out))

print("\n=== D2: rotation x -> x + 1 (mod 37) on the elements of S (labels 1..37, 37 = 0) ===")
same = wrap = out2 = 0
for x in itertools.combinations(range(1, 38), 6):
    y = tuple(sorted(((v % 37) + 1) for v in x))          # x+1 with 37 -> 1
    if len(set(y)) != 6: out2 += 1; continue
    ds = tuple(b - a for a, b in zip(s_of(x), s_of(y)))
    if ds == (1, 0, 0, 0, 0, 0, -1): same += 1
    else: wrap += 1
print("image is a 6-subset (stays in Delta): %d of %d ; leaves Delta: %d" % (same + wrap, math.comb(37, 6), out2))
print("   on s: step = e0 - e6 exactly when s6 >= 1: %d points ; wrap-around (x6 = 37 -> 1, gaps rotate): %d points" % (same, wrap))
print("-> D2 is the lattice step e0 - e6 inside Delta, WRAPPING BACK INTO Delta on the facet s6 = 0 (no point leaves)")
print("orbits of the rotation group Z/37 on Delta: 37 is prime, so every orbit has size 37: %d / 37 = %d orbits (integer: %s)"
      % (math.comb(37, 6), math.comb(37, 6) // 37, math.comb(37, 6) % 37 == 0))
print("the declared reflection mu: x -> 38 - x equals x -> -x + 1 (mod 37), an element of AGL(1,37):",
      all((38 - v) % 37 == (-v + 1) % 37 for v in range(1, 38)))
print("|AGL(1,37)| = 37 * 36 =", 37 * 36, "; every element is a bijection of Z/37, so it maps every 6-subset to a 6-subset (closure, by construction)")

def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
recs = sorted((as_date(r[1]), tuple(int(r[k]) for k in range(2, 8)), int(r[8])) for r in rows)
i0 = next(i for i, r in enumerate(recs) if r[0] == datetime.date(2011, 3, 5))
S = [frozenset(v % 37 for v in q) for d, q, c in recs[i0:]]; C = [c for d, q, c in recs[i0:]]
print("\n=== D2 law test on the data: S_{t+1} = a*S_t + b (mod 37) as sets, (a,b) in AGL(1,37) ===")
hits = []; used = {}
for t in range(len(S) - 1):
    m = [(a, b) for a in range(1, 37) for b in range(37) if frozenset((a * v + b) % 37 for v in S[t]) == S[t + 1]]
    if m: hits.append(t); used[t] = m
print("transitions realised by some element of AGL(1,37):", len(hits), "of", len(S) - 1, "; details:", [(t + 1, used[t], C[t]) for t in hits][:10])
