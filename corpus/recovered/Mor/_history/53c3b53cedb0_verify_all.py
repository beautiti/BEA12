# Reproducible verification of every claim in REPORT.md.  Exact arithmetic only (int / Fraction).
# Run from repo root:  python3 -I s11_merge_identities/verify_all.py
import math, itertools, collections, warnings
from fractions import Fraction as Fr
warnings.filterwarnings("ignore")
Cb = math.comb
N, k, K = 37, 6, 7
def y_of(x, c): return sorted(list(x) + [c])
def m_of_y(y): return tuple([y[0] - 1] + [y[t + 1] - y[t] for t in range(6)] + [N - y[6]])
def j_of(x, c): return sum(xi < c for xi in x)
def m_closed(x, c):                      # Prop 6: m = affine(s,C) + Delta2 r,  r_i = (C - x_i)_+
    r = [max(c - xi, 0) for xi in x]; s = [x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [N - x[5]]
    aff = [c - 1, s[0] + 1 - c] + [s[t - 1] + 1 for t in range(2, 7)] + [s[6]]
    D = [[(2 if row == i + 1 else -1 if abs(row - (i + 1)) == 1 else 0) for i in range(6)] for row in range(8)]
    return tuple(aff[row] + sum(D[row][i] * r[i] for i in range(6)) for row in range(8))
def in_char(m):                          # Prop 4
    if m[0] > 6: return False
    z = [t for t in range(1, 7) if m[t] == 0]
    return len(z) == 0 or (len(z) == 1 and sum(m[:z[0]]) <= 6)
print("== E1-E4: exhaustive pass over D = X x [7] ==")
fiber = collections.Counter(); phi = set(); bad_closed = bad_j = 0
for x in itertools.combinations(range(1, N + 1), k):
    for c in range(1, K + 1):
        y = y_of(x, c); m = m_of_y(y); j = j_of(x, c)
        if y.index(c) != j: bad_j += 1
        if m_closed(x, c) != m: bad_closed += 1
        fiber[m] += 1; phi.add((m, j))
nD = Cb(N, k) * K
print("|D| =", nD, "; |{(m,j)}| =", len(phi), "-> Phi injective:", len(phi) == nD)
print("y.index(C) == #{x_i < C} failures:", bad_j)
print("closed-form (Prop 6) mismatches:", bad_closed)
img = Cb(37, 7) - Cb(30, 7) + 7 * Cb(36, 5)
print("|Im m| enumerated =", len(fiber), "; formula =", img, "; equal:", len(fiber) == img)
dist = collections.Counter(fiber.values())
print("fiber-size histogram (enumerated):", dict(sorted(dist.items())))
pred = {r: Cb(7, r) * Cb(30, 7 - r) for r in range(1, 8)}; pred[1] += 7 * Cb(36, 5)
print("fiber-size histogram (Prop 3)    :", pred, "; equal:", dict(dist) == pred)
def comps(n, p):
    if p == 1: yield (n,); return
    for a in range(n + 1):
        for rest in comps(n - a, p - 1): yield (a,) + rest
nT = 0; char_ok = True
for m in comps(36, 8):
    nT += 1
    if in_char(m) != (m in fiber): char_ok = False
print("|T| enumerated =", nT, "= C(43,7) =", Cb(43, 7), "; Prop 4 characterization exact on all of T:", char_ok)
print("== identities ==")
print("Pascal  7C(37,6) = 7C(36,6)+7C(36,5):", 7 * Cb(37, 6) == 7 * Cb(36, 6) + 7 * Cb(36, 5))
print("Vandermonde sum_r r C(7,r)C(30,7-r) = 7C(36,6):", sum(r * Cb(7, r) * Cb(30, 7 - r) for r in range(8)) == 7 * Cb(36, 6))
print("hockey  C(37,7)-C(30,7) = sum_{v=1..7} C(37-v,6):", Cb(37, 7) - Cb(30, 7) == sum(Cb(37 - v, 6) for v in range(1, 8)))
print("collisions |D|-|Im| =", nD - img)
print("== D1-D3: data SYS ==")
import openpyxl
rows = list(openpyxl.load_workbook("R1/data/jspreadsheet.xlsx", read_only=True).active.iter_rows(values_only=True))[1:]
SYS = [([int(r[q]) for q in range(2, 8)], int(r[8])) for r in rows if max(int(r[q]) for q in range(2, 8)) <= 37 and int(r[8]) <= 7]
n = len(SYS); print("n =", n, "; all x strictly increasing:", all(all(x[i] < x[i + 1] for i in range(5)) for x, _ in SYS))
def rank_Q(M):
    M = [[Fr(v) for v in r] for r in M]; r = 0
    for col in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r
Z, R, Mm = [], [], []
for x, c in SYS:
    s = [x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [N - x[5]]
    Z.append(s + [c, 1]); R.append([max(c - xi, 0) for xi in x]); Mm.append(list(m_of_y(y_of(x, c))))
active = [sum(r[i] > 0 for r in R) for i in range(6)]
print("records with r_i > 0, i=1..6:", active)
print("exact ranks over Q: rank[Z] =", rank_Q(Z), "; rank[Z,r] =", rank_Q([a + b for a, b in zip(Z, R)]),
      "; rank[Z,m] =", rank_Q([a + b for a, b in zip(Z, Mm)]), "; rank[Z,r,m] =", rank_Q([a + b + c for a, b, c in zip(Z, R, Mm)]))
obs = collections.Counter(j_of(x, c) for x, c in SYS)
p = {t: Fr(sum(Cb(c - 1, t) * Cb(38 - c, 6 - t) for c in range(1, 8)), 7 * Cb(37, 6)) for t in range(7)}
print("H0 probabilities sum to 1:", sum(p.values()) == 1)
o = [obs[0], obs[1], obs[2], sum(obs[t] for t in range(3, 7))]; e = [n * p[0], n * p[1], n * p[2], n * sum(p[t] for t in range(3, 7))]
chi = sum((a - float(b)) ** 2 / float(b) for a, b in zip(o, e))
pv = math.erfc(math.sqrt(chi / 2)) + math.sqrt(2 * chi / math.pi) * math.exp(-chi / 2)   # chi2 survival, df = 3
print("j observed (0,1,2,>=3):", o, "; expected:", [round(float(v), 2) for v in e])
print("Pearson chi2 = %.4f, df = 3, p = %.4f" % (chi, pv))
dbl = sum(c in x for x, c in SYS); pp = 6 / 37
print("C in x: observed %d, expected %.2f, z = %.3f" % (dbl, n * pp, (dbl - n * pp) / math.sqrt(n * pp * (1 - pp))))
