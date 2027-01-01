"""04: time coordinates and comparison classes. Output: 04_time_classes.json
Identity h_{n+1} ≡ phi_{n+1} - phi_n (mod 7); time coordinates (phi_n, phi_{n+1}, floor(h/7)).
Classes: phi-classes (state m_n) and transition classes (arrival state m_{n+1} of step n).
Size condition (decision A): n_c >= 8 and aff dim(E_c) = 7. Blocks: 4 contiguous blocks by n (np.array_split)."""
import csv, json, os
import numpy as np
OUT = os.environ["OUT"]
R = list(csv.DictReader(open(os.path.join(OUT, "01_states.csv"))))
N = len(R); t = np.array([int(r["t"]) for r in R]); phi = t % 7; h = np.diff(t)
m = np.array([[int(r[f"m{i}"]) for i in range(8)] for r in R])
assert np.all((phi[1:] - phi[:-1]) % 7 == h % 7)
def adim(M): return int(np.linalg.matrix_rank((M[:, :7] - M[0, :7]).astype(float))) if len(M) > 1 else 0
def cond(M): return bool(len(M) >= 8 and adim(M) == 7)
blocks = [b.tolist() for b in np.array_split(np.arange(N), 4)]
tkey = lambda n: f"{phi[n]}->{phi[n + 1]}|{h[n] // 7}"
phi_classes = {}
for g in range(7):
    idx = [n for n in range(N) if phi[n] == g]
    if not idx: continue
    phi_classes[str(g)] = dict(members=idx, n=len(idx), affdim=adim(m[idx]), meets_condition=cond(m[idx]),
        blocks=[dict(n=len([i for i in idx if i in set(b)]), meets_condition=cond(m[[i for i in idx if i in set(b)]]) if [i for i in idx if i in set(b)] else False) for b in blocks])
tr_classes = {}
for k in sorted({tkey(n) for n in range(N - 1)}):
    steps = [n for n in range(N - 1) if tkey(n) == k]; arr = [n + 1 for n in steps]
    tr_classes[k] = dict(steps=steps, arrival_states=arr, n=len(steps), affdim=adim(m[arr]), meets_condition=cond(m[arr]),
        h_values=sorted(set(int(h[n]) for n in steps)),
        blocks=[dict(n=len([s for s in steps if s + 1 in set(b)]),
                     meets_condition=cond(m[[s + 1 for s in steps if s + 1 in set(b)]]) if [s for s in steps if s + 1 in set(b)] else False) for b in blocks])
json.dump(dict(N=N, identity_h_mod7_verified=True, n_h_ge7=int((h >= 7).sum()),
               h_ge7=[dict(n=int(n), phi_n=int(phi[n]), phi_n1=int(phi[n + 1]), h=int(h[n]), q=int(h[n] // 7)) for n in np.where(h >= 7)[0]],
               phi_x_phi_table={k: v["n"] for k, v in tr_classes.items()}, blocks=[[b[0], b[-1], len(b)] for b in blocks],
               phi_classes=phi_classes, transition_classes=tr_classes), open(os.path.join(OUT, "04_time_classes.json"), "w"))
print("04 done", {k: (v["n"], v["affdim"], v["meets_condition"]) for k, v in phi_classes.items()})
