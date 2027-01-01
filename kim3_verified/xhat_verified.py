"""kim3_verified/xhat_verified.py - the skew product X̂ = B × Omega of Theta, with image() checked exhaustively.

Same API as kim3/xhat.py (XHat: mset, lift, image, post, pre, closure, size, full, trim), with these corrections:
  * built on theta_verified.Law, so Omega and the reset mode are explicit (no silent choice);
  * the assert of kim3/xhat.py line 38 ("observed steps ∈ K_c") is circular for the cone part (the cone is the cone of
    those same steps).  It is replaced by the non-circular cone certificate of time_layer_check K1 and by the checks below;
  * image() (three tiers: lattice-step certificates, functional bounds, exhaustive rest) is compared with a direct
    exhaustive computation over all 10,898,616 points of S, forward and backward, for every observed transition of
    every constrained class and for a fixed sample of source sets per class; tier 1 must give only true positives,
    tier 2 must remove only true negatives;
  * every observed transition s_n -> s_n+1 is in post({(c_n, s_n)}) (history-free X̂: the H_n clause of Kim2 §14.4
    is a property of the path, not of X̂ ; it is applied in theta_verified.Law.candidates).
"""
import os
import time

import numpy as np

from common import Report, HERE
from theta_verified import Law, Space, ND, tn, path_S11

KW = np.array([37 ** i for i in range(7)], dtype=np.int64)


class XHat:
    def __init__(self, law: Law):
        self.L, self.sp = law, law.sp
        self.cl = law.classes
        self.TG = {c: law.tgt_mask(c) for c in self.cl}
        self.SR = {c: law.src_mask(c) for c in self.cl}
        self.stats = {}
        P = law.path; V = np.diff(P["M"], axis=0)
        self.steps = {}
        for c in [c for c in self.cl if c in law.cone or law.sep[c]]:
            idx = [i for i in law.use if P["TC"][i] == c]
            G = [tuple(v[:7]) for v in V[idx]]
            G2 = set(G) | {tuple(np.add(a, b)) for a in G for b in G}
            G2 = np.array(sorted(G2), dtype=np.int64)
            G2 = G2[law.k_ok(c, np.zeros(8, dtype=np.int64), G2)]          # keep only lattice steps that lie in K_c (filter, not an assumption)
            if law.k_ok_zero(c):
                G2 = np.vstack([np.zeros((1, 7), dtype=np.int64), G2])
            self.steps[c] = G2

    def mset(self, zmask):
        out = np.zeros(len(self.sp.uk), dtype=bool); out[self.sp.kidx[zmask]] = True; return out

    def lift(self, smask):
        return smask[self.sp.kidx]

    def _shift_hits(self, src, g, sign):
        sp = self.sp; P = sp.SM[src].astype(np.int64) + sign * g[None, :]
        last = 36 - P.sum(1); good = (P >= 0).all(1) & (P <= 36).all(1) & (last >= 0)
        k = P[good] @ KW; pos = np.searchsorted(sp.uk, k); pos[pos >= len(sp.uk)] = 0
        return pos[sp.uk[pos] == k]

    def _funcs(self, c):
        F = []
        if c in self.L.cone: F += [(r, "ge0", 0) for r in self.L.cone[c]]
        F += [(a, "lt" if s == 0 else "gt", b) for a, b, s in self.L.sep[c]]
        return F

    def image(self, c, src, forward=True, tiers=None):
        sp = self.sp; n = len(sp.uk); out = np.zeros(n, dtype=bool)
        if not src.any(): return out
        sign = 1 if forward else -1
        for g in self.steps[c]:
            out[self._shift_hits(src, g, sign)] = True
        t1 = out.copy()
        cand = ~out; SMs = sp.SM[src].astype(np.int64); SMall = sp.SM.astype(np.int64)
        for a, kind, b in self._funcs(c):
            vs = SMs @ a; va = SMall @ a
            if forward:
                if kind == "ge0": cand &= va >= vs.min()
                elif kind == "lt": cand &= va < b + vs.max()
                else: cand &= va > b + vs.min()
            else:
                if kind == "ge0": cand &= va <= vs.max()
                elif kind == "lt": cand &= va > vs.min() - b
                else: cand &= va < vs.max() - b
        und = np.nonzero(cand)[0]
        key = "undecided_%s_%s" % (tn(c), "fwd" if forward else "bwd"); self.stats[key] = self.stats.get(key, 0) + len(und)
        srcidx = np.nonzero(src)[0]
        for k in und:
            p = sp.S8[k]
            ok = self._k_rev(c, p, sp.S8[srcidx]) if forward else self.L.k_ok(c, p, sp.S8[srcidx])
            if ok.any(): out[k] = True
        if tiers is not None: tiers.update(t1=t1, cand=cand)
        return out

    def _k_rev(self, c, mprime, Ms):
        v = mprime[:7].astype(np.int64)[None, :] - Ms[:, :7].astype(np.int64); ok = np.ones(len(Ms), dtype=bool)
        if c in self.L.cone:
            ok &= (v @ self.L.cone[c].T >= 0).all(1)
            if len(self.L.cone_eq.get(c, [])): ok &= (v @ self.L.cone_eq[c].T == 0).all(1)
        for a, b, s in self.L.sep[c]:
            val = v @ a; ok &= (val < b) if s == 0 else (val > b)
        return ok

    def image_exhaustive(self, c, src, forward=True):
        """direct definition, no tiers: forward {m' : ∃ m ∈ src, m' - m ∈ K_c} ; backward {m : ∃ m' ∈ src, m' - m ∈ K_c}."""
        sp = self.sp; out = np.zeros(len(sp.uk), dtype=bool); S8 = sp.S8
        for k in np.nonzero(src)[0]:
            out |= self.L.k_ok(c, S8[k], S8) if forward else self._k_rev(c, S8[k], S8)
        return out

    def post(self, Z):
        out = {c: np.zeros(ND, dtype=bool) for c in self.cl}
        for c in self.cl:
            if not Z[c].any(): continue
            if c in self.L.uniform:
                for d in self.L.sigma[c]: out[d] |= self.TG[c] & self.SR[d]
            else:
                img = self.lift(self.image(c, self.mset(Z[c]), True))
                for d in self.L.sigma[c]: out[d] |= self.TG[c] & self.SR[d] & img
        return out

    def pre(self, Z):
        out = {c: np.zeros(ND, dtype=bool) for c in self.cl}; om = self.L.om
        for c in self.cl:
            tgt = np.zeros(ND, dtype=bool)
            for d in self.L.sigma[c]: tgt |= self.TG[c] & self.SR[d] & Z[d]
            if not tgt.any(): continue
            out[c] = om.copy() if c in self.L.uniform else om & self.lift(self.image(c, self.mset(tgt), False))
        return out

    def closure(self, Z, step):
        Rr = {c: Z[c].copy() for c in self.cl}
        while True:
            Nn = step(Rr); changed = False
            for c in self.cl:
                new = Nn[c] & ~Rr[c]
                if new.any(): Rr[c] |= new; changed = True
            if not changed: return Rr

    @staticmethod
    def size(Z):
        return int(sum(int(v.sum()) for v in Z.values()))

    def full(self):
        return {c: self.L.om.copy() for c in self.cl}

    def trim(self):
        Yy = self.full(); it = 0
        while True:
            it += 1; P1 = self.post(Yy); P2 = self.pre(Yy)
            Y2 = {c: Yy[c] & P1[c] & P2[c] for c in self.cl}
            if self.size(Y2) == self.size(Yy): return Y2, it
            Yy = Y2


def run(R: Report):
    T0 = time.time()
    R.section("X̂ (xhat_verified.py) - image() against exhaustive computation")
    sp = Space(); P = path_S11()
    rng = np.random.default_rng(20261221)
    for omega, resets in (("kim2", "include"), ("canon", "exclude")):
        L = Law(sp, P, omega, resets); X = XHat(L)
        ccls = [c for c in L.classes if c in L.cone or L.sep[c]]
        nfw = nbw = 0; bad = []; t1bad = 0; t2bad = 0
        for c in ccls:
            idx = [i for i in L.use if P["TC"][i] == c]
            srcs = [np.isin(np.arange(len(sp.uk)), [sp.kidx[P["z"][i]]]) for i in idx]
            for _ in range(3):                                  # fixed (seeded) sample: 3 random sets of 3 points of S per class
                s = np.zeros(len(sp.uk), dtype=bool); s[rng.choice(len(sp.uk), 3, replace=False)] = True; srcs.append(s)
            for s in srcs:
                for fw in (True, False):
                    tiers = {}; a = X.image(c, s, fw, tiers); b = X.image_exhaustive(c, s, fw)
                    if not np.array_equal(a, b): bad.append((tn(c), fw))
                    t1bad += int((tiers["t1"] & ~b).sum()); t2bad += int((b & ~tiers["cand"] & ~tiers["t1"]).sum())
                    nfw += fw; nbw += (not fw)
        R.ok("XH1-%s-%s" % (omega, resets), not bad and t1bad == 0 and t2bad == 0,
             "image() = exhaustive image over all 10,898,616 points of S: %d forward + %d backward source sets (every observed transition of the %d constrained classes "
             "%s, and 3 seeded random 3-point sets per class) ; tier 1 gives only true positives, tier 2 removes only true negatives"
             % (nfw, nbw, len(ccls), [tn(c) for c in ccls]))
        miss = []
        for n in L.use:
            c = P["TC"][n]; z, z2 = int(P["z"][n]), int(P["z"][n + 1])
            Z = {d: np.zeros(ND, dtype=bool) for d in L.classes}; Z[c][z] = True
            if c in L.uniform:
                ok = bool(X.TG[c][z2])
            else:
                img = X.image(c, X.mset(Z[c]), True); ok = bool(X.TG[c][z2] and img[sp.kidx[z2]])
            if not ok: miss.append(n)
        R.ok("XH2-%s-%s" % (omega, resets), not miss,
             "every governed observed transition s_n -> s_n+1 (%d) is an edge of X̂: s_n+1 ∈ TG[c_n] and Phi(s_n+1) ∈ image(c_n, {Phi(s_n)})" % len(L.use))
        R.info("XH3-%s-%s" % (omega, resets), "undecided after tiers 1-2 (resolved exhaustively): %s" % X.stats)
    R.open_("XH4", "trim() (greatest X̂ subset with predecessor and successor) is not run here: |X̂| = 22 x |Omega| ; no claim about its result is made")
    R.info("XH", "section time %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    R = Report(os.path.join(HERE, "out_xhat_verified.txt"))
    run(R); R.line("xhat_verified: all checks passed")
