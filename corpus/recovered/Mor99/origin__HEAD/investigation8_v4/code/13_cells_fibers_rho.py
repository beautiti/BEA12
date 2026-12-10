"""13: PL coupling. j_n -> j_{n+1} matrices per exact h and per transition class; j by phi; contraction ratio
rho_n = ||Phi(u_{n+1}) - Phi(u_n)||_2 / ||u_{n+1} - u_n||_2 (u = (x_1..x_6, C)) per exact h and per (j_n, j_{n+1}); singular values of the
cell matrices A_j and check of sigma_min <= rho <= sigma_max for intra-cell steps; f_{n+1} given f_n and phi_n; f = 1 for C in x vs not.
TRANS (time-free) universal statements: absent j-transition a->b counted iff row a has >= 8 steps and value b is taken by >= 8 states.
Output: 13_cells_fibers_rho.json"""
import csv, json, os
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv")))); TC = json.load(open(os.path.join(OUT, "04_time_classes.json")))
j = np.array([int(r["j"]) for r in R]); f = np.array([int(r["f"]) for r in R]); inner = np.array([int(r["inner"]) for r in R])
t = np.array([int(r["t"]) for r in R]); phi = t % 7; h = np.diff(t)
u = np.array([[int(r[c]) for c in ("x1", "x2", "x3", "x4", "x5", "x6", "C")] for r in R]); m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R])
dm = np.diff(m, axis=0); du = np.diff(u, axis=0); rho = np.sqrt((dm * dm).sum(1)) / np.sqrt((du * du).sum(1))
def mat(w): return [[int(((j[:-1] == a) & (j[1:] == b) & w).sum()) for b in range(7)] for a in range(7)]
def cellA(c):
    Ys = np.zeros((7, 7), int)
    for pos in range(7): Ys[pos, pos if pos < c else (6 if pos == c else pos - 1)] = 1
    A = np.zeros((8, 7), int); A[0] = Ys[0]
    for i in range(1, 7): A[i] = Ys[i] - Ys[i - 1]
    A[7] = -Ys[6]; return A
sv = {c: np.linalg.svd(cellA(c).astype(float), compute_uv=False) for c in range(7)}
same = j[:-1] == j[1:]
intra_ok = bool(all(sv[j[n]].min() - 1e-12 <= rho[n] <= sv[j[n]].max() + 1e-12 for n in np.where(same)[0]))
rowcnt = np.bincount(j[:-1], minlength=7); valcnt = np.bincount(j, minlength=7); full = mat(np.ones(len(h), bool))
absent = [dict(a=a, b=b, row_steps=int(rowcnt[a]), states_with_b=int(valcnt[b])) for a in range(7) for b in range(7)
          if full[a][b] == 0 and rowcnt[a] >= 8 and valcnt[b] >= 8]
def ftab(w): return [[int(((f[:-1] == a) & (f[1:] == b) & w).sum()) for b in range(1, 8)] for a in range(1, 8)]
out = dict(j_counts=np.bincount(j, minlength=7).tolist(),
           j_by_phi={str(g): np.bincount(j[phi == g], minlength=7).tolist() for g in range(7) if (phi == g).any()},
           j_transitions_all=full, j_transitions_by_exact_h={str(x): mat(h == x) for x in sorted(set(h.tolist()))},
           j_transitions_by_transition_class={k: mat(np.isin(np.arange(len(h)), c["steps"])) for k, c in TC["transition_classes"].items()},
           rho_formula="||Delta m||_2 / ||Delta u||_2", rho_by_exact_h={str(x): [float(rho[h == x].min()), float(rho[h == x].mean()), float(rho[h == x].max())] for x in sorted(set(h.tolist()))},
           rho_by_jj={f"{a}->{b}": [int(w.sum()), float(rho[w].min()), float(rho[w].mean()), float(rho[w].max())]
                      for a in range(7) for b in range(7) for w in [(j[:-1] == a) & (j[1:] == b)] if w.any()},
           cell_singular_values={str(c): sv[c].tolist() for c in range(7)}, intra_cell_rho_within_singular_bounds=intra_ok,
           f_counts={str(k): int(c) for k, c in zip(*np.unique(f, return_counts=True))},
           f_transitions_by_phi={str(g): ftab(phi[:-1] == g) for g in range(7) if (phi[:-1] == g).any()},
           f1_C_in_x=[int(((f == 1) & (inner == 1)).sum()), int(inner.sum())], f1_C_not_in_x=[int(((f == 1) & (inner == 0)).sum()), int((inner == 0).sum())],
           TRANS_absent_j_transitions=absent)
json.dump(out, open(os.path.join(OUT, "13_cells_fibers_rho.json"), "w"), indent=1)
print("13 done", intra_ok, absent)
