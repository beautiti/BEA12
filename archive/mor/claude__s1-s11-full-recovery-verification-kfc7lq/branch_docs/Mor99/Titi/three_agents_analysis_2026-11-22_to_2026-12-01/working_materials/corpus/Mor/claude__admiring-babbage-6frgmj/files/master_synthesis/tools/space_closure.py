# -*- coding: utf-8 -*-
"""Layer I recomputation on the whole space (no data): D, S, fibres, cells, S_dup, S_r, faces of P_128,
f-vector from the vertex-facet incidence, carrier faces of S, stratification by face dimension, Ehrhart checks,
and the Conservation & Closure Ledger (identities, each printed as LHS = RHS : PASS/FAIL).

Input: geometric_study/1_hull_certificate.json on branch claude/simplex-merge-identity-iilny6 (via git show).
Output: master_synthesis/outputs/space_closure_output.txt
Exact integer arithmetic only.
"""
import hashlib, itertools, json, math, os, subprocess, sys, collections, time
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BR = "origin/claude/simplex-merge-identity-iilny6"
OUT = []; LEDGER = []
def out(tag, msg): OUT.append(f"[{tag}] {msg}"); print(OUT[-1], flush=True)
def ident(name, lhs, rhs, note=""):
    ok = (lhs == rhs); LEDGER.append(ok); out(f"I{len(LEDGER):02d}", f"{name}: {lhs} = {rhs} : {'PASS' if ok else 'FAIL'}{(' ; ' + note) if note else ''}")
cert_b = subprocess.run(["git", "-C", R, "show", f"{BR}:geometric_study/1_hull_certificate.json"], capture_output=True, check=True).stdout
cert = json.loads(cert_b)
out("IN", f"certificate sha256 {hashlib.sha256(cert_b).hexdigest()} ; python {sys.version.split()[0]} ; numpy {np.__version__}")
A = np.array([q["a"] for q in cert["inequalities_a_dot_m_le_b"]], dtype=np.int64); b = np.array([q["b"] for q in cert["inequalities_a_dot_m_le_b"]], dtype=np.int64)
V = np.array(cert["vertices"], dtype=np.int64); E = cert["edges"]; T = cert["triangulation_simplices"]; cl = cert["claimed"]
C = math.comb

# ---------------------------------------------------------------- faces of P_128 from the vertex-facet incidence
INC = (V @ A.T == b[None, :])                      # 79 x 128
fac_sets = [frozenset(np.nonzero(INC[:, k])[0].tolist()) for k in range(128)]
def rank_int(M):
    M = [list(map(int, r)) for r in M]; rk = 0; rows = len(M); cols = len(M[0]) if M else 0; prev = 1
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if M[r][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(rk + 1, rows): M[r] = [(M[r][k] * M[rk][c] - M[rk][k] * M[r][c]) // prev for k in range(cols)]
        prev = M[rk][c]; rk += 1
    return rk
def affdim(vs): return rank_int([[1] + V[i].tolist() for i in vs]) - 1
faces = set(fac_sets); frontier = set(fac_sets)
while frontier:                                     # all faces = all nonempty intersections of facets (closure)
    new = set()
    for F in frontier:
        for G in fac_sets:
            H = F & G
            if H and H not in faces: new.add(H)
    faces |= new; frontier = new
fv = collections.Counter(affdim(sorted(F)) for F in faces)
fvec = [fv[d] for d in range(7)]
out("P1", f"proper faces enumerated from the incidence: {len(faces)} ; f-vector {fvec} ; certificate claims {cl['f_vector']}")
ident("f-vector recomputed = certificate f-vector", fvec, cl["f_vector"])
ident("Euler-Poincare for a 7-polytope: f0 - f1 + f2 - f3 + f4 - f5 + f6", sum((-1) ** i * fvec[i] for i in range(7)), 1 - (-1) ** 7)
ident("incidence closure: sum over facets of |vertices| = sum over vertices of |facets|", int(INC.sum(0).sum()), int(INC.sum(1).sum()))
deg = collections.Counter(); [deg.update(e) for e in E]
ident("handshake on the edge graph: sum of vertex degrees = 2 |E|", sum(deg.values()), 2 * len(E))
ident("edges in the certificate = 1-faces from the incidence", len(E), fvec[1])

# ---------------------------------------------------------------- the whole space D -> S
t0 = time.time()
xs = np.array(list(itertools.combinations(range(1, 38), 6)), dtype=np.int16)          # 2,324,784 x 6
ident("|Delta| = C(37,6)", len(xs), C(37, 6))
keys = []; jcount = collections.Counter(); dupc = 0
pw = (np.int64(64) ** np.arange(8)).astype(np.int64)
for Cv in range(1, 8):
    j = (xs < Cv).sum(1); dup = (xs == Cv).any(1); dupc += int(dup.sum())
    jcount.update(j.tolist())
    y = np.sort(np.hstack([xs, np.full((len(xs), 1), Cv, dtype=np.int16)]), axis=1).astype(np.int64)
    m = np.hstack([y[:, :1] - 1, np.diff(y, axis=1), 37 - y[:, 6:7]])
    keys.append(m @ pw)
keys = np.concatenate(keys)
ident("|D| = 7 C(37,6) (pairs (x, C))", len(keys), 7 * C(37, 6))
uk, f = np.unique(keys, return_counts=True)
out("D1", f"enumeration time {time.time() - t0:.0f}s")
ident("|S| = |Phi(D)| = C(37,7) - C(30,7) + 7 C(36,5)", len(uk), C(37, 7) - C(30, 7) + 7 * C(36, 5))
ident("sum over m in S of f(m) = |D|", int(f.sum()), 7 * C(37, 6))
ident("sum over cells j of |D_j| = |D|", sum(jcount.values()), 7 * C(37, 6), f"|D_j| = {dict(sorted(jcount.items()))}")
ident("|D_dup| (pairs with C in x) = 7 C(36,5)", dupc, 7 * C(36, 5))
M = np.stack([(uk // pw[k]) % 64 for k in range(8)], axis=1).astype(np.int64)
interior_zero = (M[:, 1:7] == 0).any(1)                                                # C in x  <=>  an inner coordinate is 0
fd = collections.Counter(f.tolist())
out("D2", f"fibre sizes over S: {dict(sorted(fd.items()))}")
ident("S_dup = {m : an inner coordinate m_1..m_6 is 0} and f = 1 on S_dup", int((f[interior_zero] == 1).sum()), int(interior_zero.sum()))
ident("|S_dup| = |D_dup| (S_dup has fibres of size 1)", int(interior_zero.sum()), 7 * C(36, 5))
Sr = collections.Counter(f[~interior_zero].tolist())
ident("|S_dup| + sum_r |S_r| = |S|", int(interior_zero.sum()) + sum(Sr.values()), len(uk), f"|S_r| (r = fibre size off S_dup) = {dict(sorted(Sr.items()))}")
ident("|S_dup| + sum_r r |S_r| = |D|", int(interior_zero.sum()) + sum(r * c for r, c in Sr.items()), 7 * C(37, 6))
# ---------------------------------------------------------------- carrier faces and strata of S
t0 = time.time(); carrier = collections.Counter(); feasible = 0; dupint = 0; CH = 400000
bitw = (np.uint64(1) << np.arange(64, dtype=np.uint64))
for s in range(0, len(M), CH):
    G = M[s:s + CH] @ A.T; feasible += int((G <= b).all(1).sum()); Tt = (G == b)
    lo = (Tt[:, :64].astype(np.uint64) * bitw).sum(1); hi = (Tt[:, 64:].astype(np.uint64) * bitw).sum(1)
    dupint += int((interior_zero[s:s + CH] & ~Tt.any(1)).sum())
    pr = np.stack([lo, hi], axis=1); u, c = np.unique(pr, axis=0, return_counts=True)
    for (l, hh), cc in zip(u.tolist(), c.tolist()): carrier[(l, hh)] += cc
out("D3", f"facet evaluation time {time.time() - t0:.0f}s")
ident("every m in S satisfies all 128 inequalities (S ⊆ P_128)", feasible, len(uk))
ident("S_dup ∩ int(P_128) = ∅ (every m in S_dup lies on a facet): points of S_dup with no tight facet", dupint, 0)
def tight_of(key): l, hh = key; return [k for k in range(64) if l >> k & 1] + [64 + k for k in range(64) if hh >> k & 1]
strata = collections.Counter(); per_face_dim = collections.Counter(); nonempty_faces_by_dim = collections.Counter()
for key, cnt in carrier.items():
    tf = tight_of(key)
    vs = sorted(frozenset.intersection(*[fac_sets[k] for k in tf])) if tf else list(range(79))
    d = affdim(vs) if tf else 7
    strata[d] += cnt; nonempty_faces_by_dim[d] += 1
out("D4", f"carrier faces of S (faces of P_128 whose relative interior contains >= 1 point of S, incl. P_128 itself): {len(carrier)} ; by face dimension {dict(sorted(nonempty_faces_by_dim.items()))}")
out("D5", f"stratification of S by dim F(m): {dict(sorted(strata.items()))}")
ident("sum over carrier faces of |S ∩ relint F| = |S|", sum(carrier.values()), len(uk))
ident("Ehrhart: interior lattice points of P_128 = (-1)^7 L(-1) = h*_7", strata[7], cl.get("ehrhart_h_star", [None] * 8)[7] if "ehrhart_h_star" in cl else 4688720, "4688720 from 2_verify_certificate.txt [N2]")
hstar = [1, 10898608, 991805948, 8681559833, 16064609220, 7275006200, 664956320, 4688720]
ident("Ehrhart: sum h* = normalized volume", sum(hstar), cl["normalized_volume"])
ident("Ehrhart: h*_1 = L(1) - (d + 1) = |S| - 8", hstar[1], len(uk) - 8)
vol = 0
for simp in T:
    P = np.array([V[i] for i in simp], dtype=object); Mx = [[int(P[k][i] - P[0][i]) for i in range(1, 8)] for k in range(1, 8)]
    # exact determinant (Bareiss)
    Mm = [r[:] for r in Mx]; n = 7; prev = 1; sign = 1
    for c in range(n - 1):
        if Mm[c][c] == 0:
            sw = next((r for r in range(c + 1, n) if Mm[r][c] != 0), None)
            if sw is None: Mm = None; break
            Mm[c], Mm[sw] = Mm[sw], Mm[c]; sign = -sign
        for r in range(c + 1, n):
            for k in range(c + 1, n): Mm[r][k] = (Mm[r][k] * Mm[c][c] - Mm[r][c] * Mm[c][k]) // prev
        prev = Mm[c][c]
    vol += 0 if Mm is None else abs(sign * Mm[n - 1][n - 1])
ident("triangulation: sum of |det| over 2,915 simplices = normalized volume", vol, cl["normalized_volume"])
ident("lattice points of Q = 36Delta_7 = C(43,7)", C(43, 7), 32224114)
ident("relative-interior decomposition of Q: sum_q C(8,q) C(35,q-1) = C(43,7)", sum(C(8, q) * C(35, q - 1) for q in range(1, 9)), C(43, 7))
out("L", f"ledger: {sum(LEDGER)} PASS of {len(LEDGER)}")
open(os.path.join(R, "master_synthesis/outputs/space_closure_output.txt"), "w").write("\n".join(OUT) + "\n")
