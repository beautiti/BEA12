"""01: S11 observation sequence -> per-state objects. Output: 01_states.csv
t_n = days since 1970-01-01; phi_n = t_n mod 7; Phi, Psi (j = #{x_k < C}), f = |pi^{-1}(m)|, inner = [C in x]."""
import csv, os, sys, datetime as dt
import numpy as np
OUT = os.environ["OUT"]; SUB = int(os.environ.get("SUBSET", "0"))
SRC = os.path.join(os.path.dirname(__file__), "../../../R1/data/stage2_colex_formal.csv")
NA, K = 37, 7
rows = [r for r in csv.DictReader(open(SRC)) if r["segment"] == "S11"]
if SUB: rows = rows[:SUB]
X = np.array([[int(r[c]) for c in ("Q", "W", "E", "R", "T", "y")] for r in rows]); C = np.array([int(r["Abc"]) for r in rows])
t = np.array([(dt.date.fromisoformat(r["date"]) - dt.date(1970, 1, 1)).days for r in rows])
assert np.all(np.diff(t) > 0) and np.all(np.diff(X, axis=1) > 0) and X.min() >= 1 and X.max() <= NA and C.min() >= 1 and C.max() <= K
j = (X < C[:, None]).sum(1)
Y = np.sort(np.c_[X, C], axis=1)
m = np.c_[Y[:, 0] - 1, np.diff(Y, axis=1), NA - Y[:, 6]]
assert np.all(m.sum(1) == NA - 1) and np.all(m >= 0)
# Psi^{-1}
Yb = 1 + np.cumsum(m[:, :7], axis=1)
assert np.all(Yb[np.arange(len(C)), j] == C)
keep = np.ones_like(Yb, bool); keep[np.arange(len(C)), j] = False
assert np.array_equal(Yb[keep].reshape(-1, 6), X)
# fiber f(m) = #{jj : removing y_jj leaves 6 distinct values, y_jj <= K, tie rule 'before'}
f = np.zeros(len(C), int)
for jj in range(7):
    ok = Yb[:, jj] <= K
    if jj > 0: ok &= Yb[:, jj - 1] < Yb[:, jj]
    Xr = Yb[:, [k for k in range(7) if k != jj]]; ok &= np.all(np.diff(Xr, axis=1) > 0, axis=1)
    f += ok
inner = (X == C[:, None]).any(1).astype(int)
assert np.array_equal(inner == 1, (m[:, 1:7] == 0).any(1))
with open(os.path.join(OUT, "01_states.csv"), "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["n", "id", "date", "t", "phi", "x1", "x2", "x3", "x4", "x5", "x6", "C"] + [f"m{i}" for i in range(8)] + ["j", "f", "inner"])
    for n in range(len(C)):
        w.writerow([n, rows[n]["id"], rows[n]["date"], t[n], t[n] % 7, *X[n], C[n], *m[n], j[n], f[n], inner[n]])
print("01 done", len(C))
