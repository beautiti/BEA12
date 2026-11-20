# A9: identity of the observed system in space: points AND transitions.
# System = the 2,505 elements X = (s, C, phi, h) with s in 31*Delta_6, C in 1..7 (owner's decisions).
# Transition = consecutive elements of the system on the day clock d (no file row index).
import sys, warnings, datetime, itertools, math
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
import numpy as np, openpyxl
from scipy.spatial import ConvexHull
def as_date(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(str(v).strip(), "%d/%m/%Y").date()
raw = sorted((as_date(r[1]), tuple(sorted(int(r[k]) for k in range(2, 8))), int(r[8]))
             for r in list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:])
prevfile = {raw[i][0]: raw[i - 1][0] for i in range(1, len(raw))}
P = []
for d, x, c in raw:
    if max(x) > 37 or c > 7: continue
    s = (x[0] - 1,) + tuple(x[i + 1] - x[i] - 1 for i in range(5)) + (37 - x[5],)
    P.append(dict(d=d, s=s, C=c, phi=(d.weekday() - 1) % 7, h=(d - prevfile[d]).days if d in prevfile else None))
n = len(P); print("system: %d points ; transitions on the clock d: %d" % (n, n - 1))

def affrank(V):
    M = [[Fr(a - b) for a, b in zip(v, V[0])] for v in V[1:]]; r = 0
    for c in range(len(V[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
print("\n=== SPACE AND DIMENSION ===")
print("s in 31*Delta_6 (s>=0, sum 31): %d/%d" % (sum(min(p["s"]) >= 0 and sum(p["s"]) == 31 for p in P), n))
Ph = [p for p in P if p["h"] is not None]
print("affine dim of the points in (s0..s6, C, phi, h): %d of 9 possible (7 coords of s on 1 hyperplane = 6, + C + phi + h)"
      % affrank([list(p["s"]) + [p["C"], p["phi"], p["h"]] for p in Ph]))
print("affine dim of s alone: %d of 6" % affrank([list(p["s"]) for p in P]))

print("\n=== TRANSITIONS p -> p+ (consecutive on the clock d) ===")
T = [(P[t], P[t + 1]) for t in range(n - 1)]
ds = [tuple(b["s"][i] - a["s"][i] for i in range(7)) for a, b in T]
print("delta s in A6 (sum 0): %d/%d ; distinct delta s: %d" % (sum(sum(v) == 0 for v in ds), len(ds), len(set(ds))))
print("affine dim of the steps delta s: %d of 6" % affrank([list(v) for v in ds]))
H = ConvexHull(np.array([v[:6] for v in ds], float))
print("step polytope: dim 6, vertices %d, origin strictly inside: %s"
      % (len(H.vertices), bool(np.all(H.equations[:, -1] < 0))))
dd = [(b["d"] - a["d"]).days for a, b in T]
print("clock law phi+ = phi + (d+ - d) mod 7: %d/%d" % (sum(b["phi"] == (a["phi"] + k) % 7 for (a, b), k in zip(T, dd)), len(T)))
print("day steps d+ - d observed:", sorted(set(dd)))

def consistent(A, b, p):
    m = [[v % p for v in r] + [w % p] for r, w in zip(A, b)]; r = 0
    for c in range(len(A[0])):
        q = next((i for i in range(r, len(m)) if m[i][c]), None)
        if q is None: continue
        m[r], m[q] = m[q], m[r]; inv = pow(m[r][c], p - 2, p); m[r] = [(v * inv) % p for v in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]; m[i] = [(x - f * y) % p for x, y in zip(m[i], m[r])]
        r += 1
    return all(row[-1] == 0 for row in m[r:])
oh = lambda c: [int(c == k) for k in range(1, 8)]
print("affine law s+ = A s + b(C) (mod 31), per coordinate: solution exists for coordinates:",
      [i for i in range(7) if consistent([list(a["s"]) + oh(a["C"]) for a, b in T], [b["s"][i] for a, b in T], 31)])
print("affine law C+ = w.s + alpha C + gamma phi + beta (mod 7): solution exists:",
      consistent([[v % 7 for v in a["s"]] + [a["C"], a["phi"], 1] for a, b in T], [b["C"] for a, b in T], 7))
def rank_mod(A, p=2147483647):
    A = np.array(A, dtype=np.int64) % p; r = 0; rows, cols = A.shape
    for c in range(cols):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        k = r + nz[0]; A[[r, k]] = A[[k, r]]; A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        f = A[:, c].copy(); f[r] = 0; nzr = np.nonzero(f)[0]
        if len(nzr): A[nzr] = (A[nzr] - (f[nzr, None] * A[r]) % p) % p
        r += 1
        if r == rows: break
    return r
G = [list(a["s"][:6]) + [a["C"], a["phi"]] + list(b["s"][:6]) + [b["C"], b["phi"]] for a, b in T]
for k in (1, 2):
    ms = [e for deg in range(k + 1) for e in itertools.combinations_with_replacement(range(16), deg)]
    r = rank_mod([[math.prod(v[i] for i in e) % 2147483647 for e in ms] for v in G])
    print("polynomial relation between p and p+ (16 variables), degree <= %d: monomials %d, rank %d -> %s"
          % (k, len(ms), r, "none exists over Q" if r == len(ms) else "%d relations" % (len(ms) - r)))
