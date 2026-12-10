# V18: the merged point m (36*Delta_7) TOGETHER WITH the time coordinates, on SYS (2,505 records).
#   d = days since Tuesday 2011-03-01 (day clock), phi = d mod 7 (Tue = 0), h = days since the previous record in the file.
#   Affine rank and lattice index of (m, phi, h), (m, j, phi, h), (m, d); occupancy of the time base.
import warnings, datetime, itertools, math, collections
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import openpyxl, sympy
from sympy.matrices.normalforms import smith_normal_form
def as_date(v): return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = sorted((as_date(r[1]), [int(r[k]) for k in range(2, 8)], int(r[8])) for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
prev = {raw[i][0]: raw[i - 1][0] for i in range(1, len(raw))}; T0 = datetime.date(2011, 3, 1)
P = []
for d, x, c in raw:
    if max(x) > 37 or c > 7: continue
    y = sorted(x + [c]); m = [y[0] - 1] + [y[k + 1] - y[k] for k in range(6)] + [37 - y[6]]
    P.append(dict(m=m, j=y.index(c), d=(d - T0).days, phi=(d - T0).days % 7, h=(d - prev[d]).days if d in prev else None))
PH = [p for p in P if p["h"] is not None]
print("SYS %d points ; h defined on %d" % (len(P), len(PH)))
def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        q = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def hermite_rows(M):
    M = [r[:] for r in M if any(r)]; basis = []
    for c in range(len(M[0])):
        while True:
            nz = [r for r in M if r[c] != 0]
            if len(nz) <= 1: break
            nz.sort(key=lambda r: abs(r[c])); p = nz[0]
            M = [r if r is p or r[c] == 0 else [a - (r[c] // p[c]) * b for a, b in zip(r, p)] for r in M]
            M = [r for r in M if any(r)]
        nz = [r for r in M if r[c] != 0]
        if nz: basis.append(nz[0]); M = [r for r in M if r is not nz[0]]
    return basis
def report(name, V, maxdim):
    ar = rank_Q([v + [1] for v in V]) - 1
    B = hermite_rows([[a - b for a, b in zip(v, V[0])] for v in V[1:]])
    S = smith_normal_form(sympy.Matrix(B), domain=sympy.ZZ); inv = [abs(int(S[i, i])) for i in range(min(S.shape)) if S[i, i] != 0]
    print("%-34s affine rank %d of %d ; lattice index (Smith normal form) %d" % (name, ar, maxdim, math.prod(inv)))
report("(m0..m6, phi, h)", [p["m"][:7] + [p["phi"], p["h"]] for p in PH], 9)
report("(m0..m6, j, phi, h)", [p["m"][:7] + [p["j"], p["phi"], p["h"]] for p in PH], 10)
report("(m0..m6, d)", [p["m"][:7] + [p["d"]] for p in P], 8)
print("time base occupancy: (phi, h) cells %d ; (j, phi) cells %d ; distinct (m, phi, h) %d of %d"
      % (len({(p["phi"], p["h"]) for p in PH}), len({(p["j"], p["phi"]) for p in P}), len({(tuple(p["m"]), p["phi"], p["h"]) for p in PH}), len(PH)))
print("phi values %s ; h values %s" % (dict(sorted(collections.Counter(p["phi"] for p in P).items())), sorted({p["h"] for p in PH})))
