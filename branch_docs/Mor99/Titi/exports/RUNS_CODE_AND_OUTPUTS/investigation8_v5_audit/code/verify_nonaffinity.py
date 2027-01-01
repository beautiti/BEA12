# verify_nonaffinity.py - exact check of the chat statement on non-affinity (stages (s,C)->(x,C)->y->m), on the V12 example,
# on the S11 records and exhaustively on D. Ranks are exact (integer Gram matrix + fraction-free elimination).
# Output: investigation8_v5_audit/out/verify_nonaffinity.json
import csv, json, itertools, numpy as np
def irank(R):
    R = [list(map(int, r)) for r in R]; rk, pv = 0, 1
    if not R: return 0
    for c in range(len(R[0])):
        p = next((i for i in range(rk, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rk], R[p] = R[p], R[rk]
        for i in range(rk + 1, len(R)): R[i] = [(R[rk][c] * R[i][j] - R[i][c] * R[rk][j]) // pv for j in range(len(R[0]))]
        pv = R[rk][c]; rk += 1
    return rk
def grank(M): M = np.asarray(M, dtype=object); return irank((M.T.dot(M)).tolist())     # rank(M) = rank(M^T M), exact
def s_of(x): return [x[0] - 1] + [x[k] - x[k - 1] - 1 for k in range(1, 6)] + [37 - x[5]]
def y_of(x, c): return sorted(x + [c])
def m_of(y): return [y[0] - 1] + [y[k] - y[k - 1] for k in range(1, 7)] + [37 - y[6]]
out = {}
x = [2, 27, 28, 32, 35, 36]; ex = []
for c in (1, 2, 3):
    y = y_of(x, c); ex.append(dict(C=c, y=y, len_y=len(y), m=m_of(y), j=sum(v < c for v in x), C_in_x=c in x))
out["V12_example"] = ex
out["V12_differences"] = [[b - a for a, b in zip(ex[0]["m"], ex[1]["m"])], [b - a for a, b in zip(ex[1]["m"], ex[2]["m"])]]
R = list(csv.DictReader(open("investigation8_v4/out/01_states.csv")))
X = [[int(r[k]) for k in ("x1", "x2", "x3", "x4", "x5", "x6")] for r in R]; Cs = [int(r["C"]) for r in R]
S = [s_of(a) for a in X]; Y = [y_of(a, c) for a, c in zip(X, Cs)]; Mv = [m_of(y) for y in Y]; J = [sum(v < c for v in a) for a, c in zip(X, Cs)]
row = lambda *parts: [sum(p, []) for p in zip(*parts)]
one = [[1]] * len(R)
out["S11"] = dict(
    N=len(R), j_values=sorted(set(J)),
    rank_s_C_1=grank(row(S, [[c] for c in Cs], one)), rank_s_C_1_x=grank(row(S, [[c] for c in Cs], one, X)),
    rank_x_C_1=grank(row(X, [[c] for c in Cs], one)), rank_x_C_1_y=grank(row(X, [[c] for c in Cs], one, Y)),
    rank_y_1=grank(row(Y, one)), rank_y_1_m=grank(row(Y, one, Mv)),
    rank_s_C_1_m=grank(row(S, [[c] for c in Cs], one, Mv)),
    per_cell_rank_x_C_1_vs_x_C_1_y={j:
        [grank([X[i] + [Cs[i], 1] for i in range(len(R)) if J[i] == j]), grank([X[i] + [Cs[i], 1] + Y[i] for i in range(len(R)) if J[i] == j])] for j in sorted(set(J))})
# exhaustive over D: Gram matrices of [x, C, 1, y] in total and per cell
Xa = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int64)
Gt = np.zeros((15, 15), dtype=object); Gc = {j: np.zeros((15, 15), dtype=object) for j in range(7)}
for c in range(1, 8):
    Yc = np.sort(np.c_[Xa, np.full(len(Xa), c)], axis=1); jj = (Xa < c).sum(1)
    Mfull = np.c_[Xa, np.full(len(Xa), c), np.ones(len(Xa), dtype=np.int64), Yc]
    for j in range(7):
        sel = Mfull[jj == j]
        if len(sel): g = (sel.T @ sel).astype(object); Gc[j] += g; Gt += g
out["D"] = dict(rank_x_C_1_y_total=irank(Gt.tolist()), rank_x_C_1_total=irank(Gt[:8, :8].tolist()),
                per_cell_rank_x_C_1_y={j: irank(Gc[j].tolist()) for j in range(7)})
json.dump(out, open("investigation8_v5_audit/out/verify_nonaffinity.json", "w"), indent=1)
print(json.dumps(out, indent=1))
