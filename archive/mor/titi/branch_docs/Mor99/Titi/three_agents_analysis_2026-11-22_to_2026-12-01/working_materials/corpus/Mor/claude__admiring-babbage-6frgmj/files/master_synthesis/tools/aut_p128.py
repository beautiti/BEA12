# -*- coding: utf-8 -*-
"""Aut(P_128): combinatorial automorphisms of the vertex-facet incidence of P_128 (79 vertices x 128 facets).
Every affine (or lattice) automorphism of P_128 induces a combinatorial automorphism, so a trivial combinatorial
group implies a trivial affine group. Method: 1-dimensional Weisfeiler-Leman colour refinement on the bipartite
incidence graph; automorphisms preserve the stable colouring, so a discrete stable colouring proves Aut = {id};
otherwise the result is reported as not concluded.
Input: geometric_study/1_hull_certificate.json (branch claude/simplex-merge-identity-iilny6). Output: master_synthesis/outputs/aut_p128_output.txt
"""
import json, os, subprocess, hashlib
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
cb = subprocess.run(["git", "-C", R, "show", "origin/claude/simplex-merge-identity-iilny6:geometric_study/1_hull_certificate.json"], capture_output=True, check=True).stdout
c = json.loads(cb)
A = np.array([q["a"] for q in c["inequalities_a_dot_m_le_b"]]); b = np.array([q["b"] for q in c["inequalities_a_dot_m_le_b"]]); V = np.array(c["vertices"])
INC = (V @ A.T == b)
nv, nf = INC.shape
nbr = [list(np.nonzero(INC[i])[0] + nv) for i in range(nv)] + [list(np.nonzero(INC[:, k])[0]) for k in range(nf)]
def refine(col):
    while True:
        sig = [(col[u], tuple(sorted(col[w] for w in nbr[u]))) for u in range(nv + nf)]
        ids = {s: k for k, s in enumerate(sorted(set(sig)))}; new = [ids[s] for s in sig]
        if len(set(new)) == len(set(col)): return new
        col = new
col = refine([0] * nv + [1] * nf)
lines = [f"certificate sha256 {hashlib.sha256(cb).hexdigest()}",
         f"incidence {nv} x {nf}, {int(INC.sum())} incidences",
         f"stable colour classes after refinement: {len(set(col))} of {nv + nf} elements ; discrete: {len(set(col)) == nv + nf}"]
if len(set(col)) == nv + nf:
    lines.append("RESULT: the stable colouring is discrete, hence the combinatorial automorphism group of P_128 is trivial and so is every affine / lattice automorphism group: Aut(P_128) = {id}")
else:
    lines.append("RESULT: colouring not discrete; full search required (not concluded by refinement alone)")
open(os.path.join(R, "master_synthesis/outputs/aut_p128_output.txt"), "w").write("\n".join(lines) + "\n"); print("\n".join(lines))
