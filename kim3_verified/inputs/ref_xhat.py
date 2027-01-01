"""[A] §2.1–2.4, §3.5–3.6 on the skew product Π̂ of the corpus law Θ (kim3/theta.py), GMR11.

X̂ = B × Ω,  B = the corpus's finite time-class quotient (the 22 classes (φ_n, φ_{n+1}, ⌊h/7⌋) of v6 [4.1]),
Π̂(c, s) = { (c', s') : c' ∈ σ(c) (c'.φ_n = c.φ_{n+1}),  s' ∈ Ω,  target/state exclusions of c on s',
              source exclusions of c' on s',  Φ(s') − Φ(s) ∈ K_c (cone 𝓒_c and half-spaces 𝓗_c) }.

The graph has |X̂| = 22 · 16,263,286 vertices and is never built.  It is handled symbolically: a vertex set
is one boolean mask over z per class.  For a class c without cone/half-space ("uniform") every (c, s) has the
same successor set, so Post/Pre are mask operations.  For the 4 cone classes the image of a set of points
of S under K_c is computed EXACTLY in three tiers (positive certificates by lattice steps of K_c, negative
certificates by a single linear functional, and an exhaustive check of whatever remains undecided).
"""
from __future__ import annotations

from typing import Dict, List, Tuple

import numpy as np

from .theta import Law, Space, ND, tn, mkey

KW = np.array([37 ** i for i in range(7)], dtype=np.int64)


class XHat:
    def __init__(self, law: Law):
        self.L, self.sp = law, law.sp
        self.cl = law.classes
        self.TG = {c: law.tgt_mask(c) for c in self.cl}
        self.SR = {c: law.src_mask(c) for c in self.cl}
        self.stats: Dict[str, int] = {}
        P = law.path; V = np.diff(P["M"], axis=0)
        self.steps: Dict = {}
        for c in law.cone:
            idx = [i for i in range(len(P["TC"])) if P["TC"][i] == c]
            G = [tuple(v[:7]) for v in V[idx]]
            G2 = set(G) | {tuple(np.add(a, b)) for a in G for b in G}
            G2 = np.array(sorted(G2), dtype=np.int64)
            assert law.k_ok(c, np.zeros(8, dtype=np.int64), np.array(G, dtype=np.int64)).all()   # observed steps ∈ K_c
            G2 = G2[law.k_ok(c, np.zeros(8, dtype=np.int64), G2)]   # keep the pair sums that lie in K_c
            if law.k_ok_zero(c):
                G2 = np.vstack([np.zeros((1, 7), dtype=np.int64), G2])
            self.steps[c] = G2

    # ------------------------------------------------------------ m-level helpers
    def mset(self, zmask: np.ndarray) -> np.ndarray:
        out = np.zeros(len(self.sp.uk), dtype=bool)
        out[self.sp.kidx[zmask]] = True
        return out

    def lift(self, smask: np.ndarray) -> np.ndarray:
        return smask[self.sp.kidx]

    def _shift_hits(self, src: np.ndarray, g: np.ndarray, sign: int) -> np.ndarray:
        """indices of S points equal to src_point + sign·g (src: bool mask over S)."""
        sp = self.sp; P = sp.SM[src].astype(np.int64) + sign * g[None, :]
        last = 36 - P.sum(1)
        good = (P >= 0).all(1) & (P <= 36).all(1) & (last >= 0)
        k = P[good] @ KW
        pos = np.searchsorted(sp.uk, k); pos[pos >= len(sp.uk)] = 0
        return pos[sp.uk[pos] == k]

    def _funcs(self, c):
        """linear functionals: list of (vector a, kind) with constraint on v = m' − m:
        kind 'ge0' a·v ≥ 0 ; 'lt' a·v < b ; 'gt' a·v > b."""
        F = []
        if c in self.L.cone:
            F += [(r, "ge0", 0) for r in self.L.cone[c]]
        F += [(a, "lt" if s == 0 else "gt", b) for a, b, s in self.L.sep[c]]
        return F

    def image(self, c, src: np.ndarray, forward: bool = True) -> np.ndarray:
        """forward: {m' : ∃ m ∈ src, m'−m ∈ K_c};  backward: {m : ∃ m' ∈ src, m'−m ∈ K_c}.  Exact."""
        sp = self.sp; n = len(sp.uk)
        out = np.zeros(n, dtype=bool)
        if not src.any():
            return out
        sign = 1 if forward else -1
        for g in self.steps[c]:                                   # tier 1: positive certificates
            out[self._shift_hits(src, g, sign)] = True
        cand = ~out                                               # tier 2: negative certificates
        SMs = sp.SM[src].astype(np.int64)
        for a, kind, b in self._funcs(c):
            vals_src = SMs @ a
            vals = sp.SM.astype(np.int64) @ a
            if forward:   # m' must satisfy  a·m' (≥ / < / >) a·m (+b) for SOME m: compare with extreme of src
                if kind == "ge0":
                    cand &= vals >= vals_src.min()
                elif kind == "lt":
                    cand &= vals < b + vals_src.max()
                else:
                    cand &= vals > b + vals_src.min()
            else:
                if kind == "ge0":
                    cand &= vals <= vals_src.max()
                elif kind == "lt":
                    cand &= vals > vals_src.min() - b
                else:
                    cand &= vals < vals_src.max() - b
        und = np.nonzero(cand)[0]
        self.stats["undecided_%s_%s" % (tn(c), "fwd" if forward else "bwd")] = \
            self.stats.get("undecided_%s_%s" % (tn(c), "fwd" if forward else "bwd"), 0) + len(und)
        if len(und):                                              # tier 3: exhaustive
            srcidx = np.nonzero(src)[0]
            for k in und:
                p = sp.S8[k]
                if forward:
                    ok = self._k_rev(c, p, sp.S8[srcidx])
                else:
                    ok = self.L.k_ok(c, p, sp.S8[srcidx])
                if ok.any():
                    out[k] = True
        return out

    def _k_rev(self, c, mprime, Ms):
        """bool over rows m of Ms: mprime − m ∈ K_c."""
        v = mprime[:7].astype(np.int64)[None, :] - Ms[:, :7].astype(np.int64)
        ok = np.ones(len(Ms), dtype=bool)
        if c in self.L.cone:
            ok &= (v @ self.L.cone[c].T >= 0).all(1)
        for a, b, s in self.L.sep[c]:
            val = v @ a
            ok &= (val < b) if s == 0 else (val > b)
        return ok

    # ------------------------------------------------------------ Post / Pre on X̂
    def post(self, Z: Dict) -> Dict:
        out = {c: np.zeros(ND, dtype=bool) for c in self.cl}
        for c in self.cl:
            if not Z[c].any():
                continue
            if c in self.L.uniform:
                for d in self.L.sigma[c]:
                    out[d] |= self.TG[c] & self.SR[d]
            else:
                img = self.lift(self.image(c, self.mset(Z[c]), True))
                for d in self.L.sigma[c]:
                    out[d] |= self.TG[c] & self.SR[d] & img
        return out

    def pre(self, Z: Dict) -> Dict:
        out = {c: np.zeros(ND, dtype=bool) for c in self.cl}
        om = self.sp.omega
        for c in self.cl:
            tgt = np.zeros(ND, dtype=bool)
            for d in self.L.sigma[c]:
                tgt |= self.TG[c] & self.SR[d] & Z[d]
            if not tgt.any():
                continue
            if c in self.L.uniform:
                out[c] = om.copy()
            else:
                out[c] = om & self.lift(self.image(c, self.mset(tgt), False))
        return out

    def closure(self, Z: Dict, step) -> Dict:
        R = {c: Z[c].copy() for c in self.cl}
        while True:
            N = step(R); changed = False
            for c in self.cl:
                new = N[c] & ~R[c]
                if new.any():
                    R[c] |= new; changed = True
            if not changed:
                return R

    @staticmethod
    def size(Z: Dict) -> int:
        return int(sum(int(v.sum()) for v in Z.values()))

    def full(self) -> Dict:
        return {c: self.sp.omega.copy() for c in self.cl}

    def trim(self) -> Tuple[Dict, int]:
        """greatest Y ⊆ X̂ in which every vertex has a predecessor and a successor inside Y (contains every cycle)."""
        Y = self.full(); it = 0
        while True:
            it += 1
            P1 = self.post(Y); P2 = self.pre(Y)
            Y2 = {c: Y[c] & P1[c] & P2[c] for c in self.cl}
            if self.size(Y2) == self.size(Y):
                return Y2, it
            Y = Y2
