"""05: per state: tight facets T(m_n) of P_128, |T|, dim of minimal face d = 7 - rank(A_T), minimal face F(m_n) (vertices tight
on all of T), carrier simplex of the lex pulling triangulation and its carrier face. Output: 05_state_geometry.json"""
import csv, json, os
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); P = json.load(open(os.path.join(OUT, "03_P128.json")))
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R]); V = np.array(P["vertices"]); F = np.array(P["facets"]); T_ = np.array(P["simplices"])
A, b = F[:, :7], F[:, 7]
T = m[:, :7] @ A.T == b; VT = V[:, :7] @ A.T == b
out = []
Vh = np.c_[V[:, :7].astype(float), np.ones(len(V))]; inv = np.linalg.inv(np.stack([Vh[s].T for s in T_]))
Mh = np.c_[m[:, :7].astype(float), np.ones(len(m))]
top = np.full(len(m), -1); lam = np.zeros((len(m), 8))
for ti in range(len(T_)):
    L = Mh @ inv[ti].T; ok = (L.min(1) >= -1e-9) & (top < 0); top[ok] = ti; lam[ok] = L[ok]
assert np.all(top >= 0)
for n in range(len(m)):
    tset = np.where(T[n])[0].tolist()
    d = 7 - (int(np.linalg.matrix_rank(A[tset].astype(float))) if tset else 0)
    face = np.where(np.all(VT[:, tset], axis=1))[0].tolist() if tset else list(range(len(V)))
    car = [int(T_[top[n]][k]) for k in range(8) if lam[n, k] > 1e-9]
    assert np.abs(lam[n] @ Vh[T_[top[n]]] - Mh[n]).max() < 1e-8
    out.append(dict(n=n, T=tset, nT=len(tset), d=d, face=face, carrier_simplex=int(top[n]), carrier_face=car))
json.dump(out, open(os.path.join(OUT, "05_state_geometry.json"), "w"))
print("05 done")
