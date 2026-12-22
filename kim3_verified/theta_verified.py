"""kim3_verified/theta_verified.py - the corpus law Theta for S11, rebuilt with explicit parameters and checked.

Same API as kim3/theta.py (Space, Law, path_S11, ND, tn, mkey), with these corrections:
  * Omega is an explicit parameter: omega = "kim2" (D ∩ M4, 16,263,286 - what kim3/theta.py uses silently)
    or "canon" (D ∩ M2 ∩ M4, 16,211,398 - robot/06, kernel_checks). No default.
  * the A1a memory resets are an explicit parameter: resets = "include" (the 7 reset transitions are in the classes,
    as in v6 a6d17199 and kim3) or "exclude" (robot/06: H/C/E recomputed without them ; the law is then built from
    final_per_side_no_reset of derived_theta.json). No default.
  * the history clause of Kim2 §14.4 (s' ∉ H_n, H_n = states since the last reset) is implemented: Law.candidates(n).
  * cones: the R matrices come from cddlib-GMP (derived_theta.json, certified in time_layer_check K1), and are
    compared with kim3/theta.py cone_facets (K4).
  * the FINAL list is read from theta_final_v6.txt only after it was rebuilt from the data (time_layer_check FIN1).
  * spec/FORMAL_SPEC.md (cited by kim3/theta.py) does not exist in the repositories: no claim here rests on it.
"""
import datetime
import json
import os
import re
import time

import numpy as np

from common import Report, inp, HERE, unrank_vec, rank_vec, phi_m, load_cert, load_csv_S11, sha256_file, N_A, K_C, KCH, WD
import math

ND = K_C * math.comb(N_A, KCH)
W7 = np.array([37 ** i for i in range(7)], dtype=np.int64)
RESET_N = [1000, 1001, 1049, 1394, 1585, 1586, 1668]


def tn(c):
    return "%s->%s,w=%d" % (WD[c[0]], WD[c[1]], c[2])


def cls_of(label):
    a, rest = label.split("->"); b, w = rest.split(",w=")
    return (WD.index(a), WD.index(b), int(w))


def mkey(m):
    return m[:, :7].astype(np.int64) @ W7


class Space:
    """S = Phi(D) and per-z attributes of D: both Omega masks, j, index into S, carrier faces of S."""

    def __init__(self, chunk=2_000_000):
        from space_check import m2_mask, m4_mask
        keys = np.empty(ND, dtype=np.int64); self.j = np.empty(ND, dtype=np.int8)
        self.omega_kim2 = np.empty(ND, dtype=bool); self.omega_canon = np.empty(ND, dtype=bool)
        for z0 in range(0, ND, chunk):
            z = np.arange(z0, min(ND, z0 + chunk), dtype=np.int64); x = unrank_vec(z // K_C); C = z % K_C + 1
            sl = slice(z0, z0 + len(z))
            keys[sl] = mkey(phi_m(x, C)); self.j[sl] = (x < C[:, None]).sum(1)
            a4 = m4_mask(x, C); self.omega_kim2[sl] = a4; self.omega_canon[sl] = a4 & m2_mask(x, C)
        self.uk, inv, self.f = np.unique(keys, return_inverse=True, return_counts=True); self.kidx = inv.astype(np.int32); del keys
        p = np.stack([(self.uk // 37 ** i) % 37 for i in range(7)], axis=1)
        self.SM = p.astype(np.int16); self.S8 = np.hstack([p, 36 - p.sum(1, keepdims=True)]).astype(np.int16)
        cert, V, H, E, TRI = load_cert()
        self.A = np.array([a for a, b in H], dtype=np.int64); self.bv = np.array([b for a, b in H], dtype=np.int64)
        self.cf = np.empty((len(self.uk), 16), dtype=np.uint8)
        for s0 in range(0, len(self.uk), 1_000_000):
            T = self.S8[s0:s0 + 1_000_000].astype(np.int64) @ self.A.T
            assert (T <= self.bv).all()
            self.cf[s0:s0 + len(T)] = np.packbits(T == self.bv, axis=1)

    def omega(self, name):
        if name == "kim2": return self.omega_kim2
        if name == "canon": return self.omega_canon
        raise ValueError("omega must be 'kim2' or 'canon' (no default)")

    def index(self, m):
        k = np.searchsorted(self.uk, mkey(m)); assert (self.uk[k] == mkey(m)).all(); return k

    def face_mask(self, item):
        t = np.zeros(128, dtype=bool); t[list(item)] = True
        return (self.cf == np.packbits(t)).all(1)


def path_S11():
    P = load_csv_S11()
    t = np.array([datetime.date.fromisoformat(d).toordinal() for d, *_ in P], dtype=np.int64)
    X = np.array([r[2] for r in P], dtype=np.int64); C = np.array([r[3] for r in P], dtype=np.int64)
    phi = t % 7; h = np.diff(t); w = h // 7
    assert (((phi[1:] - phi[:-1]) % 7 + 7 * w) == h).all()
    TC = [(int(a), int(b), int(c)) for a, b, c in zip(phi[:-1], phi[1:], w)]
    reset = (h >= 7); block = np.concatenate([[0], np.cumsum(reset)])
    z = K_C * rank_vec(X) + C - 1
    return dict(t=t, X=X, C=C, phi=phi, h=h, TC=TC, M=phi_m(X, C), z=z, J=(X < C[:, None]).sum(1), reset=reset, block=block)


RX = re.compile(r"^\[4\.11\]\s+(\S+)\s+(.+?)\s{2,}(.+?)\s+M=\s*(\d+)\s+\[(.+?)\]\s+(.*)$")


def load_final(resets):
    if resets == "include":
        rows = []
        for line in open(inp("theta_final_v6.txt")):
            mt = RX.match(line.rstrip("\n"))
            if mt: rows.append(tuple(s.strip() for s in mt.groups()))
        return rows
    if resets == "exclude":
        d = json.load(open(os.path.join(HERE, "derived_theta.json")))
        return [(r[0], r[1], r[2], str(r[3]), r[5], r[4]) for r in d["final_per_side_no_reset"]]
    raise ValueError("resets must be 'include' or 'exclude' (no default)")


class Law:
    """Theta for S11: Pi(b, s) = { s' in Omega : Phi(s') - Phi(s) in K_c (cone C_c, half-spaces H_c), exclusions E_c, s' not in H_n }."""

    def __init__(self, sp, path, omega, resets):
        self.sp, self.path, self.omega_name, self.resets = sp, path, omega, resets
        self.om = sp.omega(omega)
        d = json.load(open(os.path.join(HERE, "derived_theta.json")))
        cones = d["cones_all"] if resets == "include" else d["cones_no_reset"]
        TC = path["TC"]
        use = [i for i in range(len(TC)) if resets == "include" or not path["reset"][i]]
        self.use = use
        self.classes = sorted(set(TC[i] for i in use))
        self.sep = {c: [] for c in self.classes}; self.cone = {}; self.cone_size_claim = {}
        self.tgt = {c: [] for c in self.classes}; self.src = {c: [] for c in self.classes}; self.state = {g: [] for g in range(7)}
        self.final = load_final(resets)
        fam_map = {"face": "face", "cell": "cell", "fibre": "fibre", "carrier": "face"}
        for typ, fam, lab, n_, kind, desc in self.final:
            if typ == "separation":
                p0, p1 = [q.strip() for q in lab.split("|")]
                a = [int(q) for q in desc.split("a = [")[1].split("]")[0].split(", ")]; b = int(desc.split("b = ")[1])
                for side, nm in ((0, p0), (1, p1)):
                    if nm in ("rest", "w=0", "w>=1") or nm.startswith("{") or nm.startswith("phi="):
                        raise ValueError("separation side %r is not a transition class: not representable as K_c" % nm)
                    self.sep[cls_of(nm)].append((np.array(a, dtype=np.int64), b, side))
            elif typ == "cone":
                c = cls_of(lab); k = cones[tn(c)]
                self.cone[c] = np.array(k["R"], dtype=np.int64).reshape(-1, 7); self.cone_eq = getattr(self, "cone_eq", {}); self.cone_eq[c] = np.array(k["E"], dtype=np.int64).reshape(-1, 7)
                self.cone_size_claim[c] = int(desc.split(" inequalities")[0])
            elif typ == "exclusion":
                who, item = lab.split(" never on ")
                item = tuple(int(q) for q in item.strip("()").split(",") if q.strip()) if item.startswith("(") else int(item)
                kw = fam.split()[1] if fam.split()[0] in ("source", "target") else fam.split()[0]
                kw = fam_map[kw]
                if who.startswith("phi="): self.state[int(who[4])].append((kw, item))
                elif fam.startswith("source"): self.src[cls_of(who)].append((kw, item))
                else: self.tgt[cls_of(who)].append((kw, item))
            else:
                raise ValueError(typ)
        self.cone_eq = getattr(self, "cone_eq", {})
        self.sigma = {c: [d_ for d_ in self.classes if d_[0] == c[1]] for c in self.classes}
        self.uniform = [c for c in self.classes if c not in self.cone and not self.sep[c]]
        self._mcache = {}

    def _excl_mask_z(self, lst):
        sp = self.sp; ok = np.ones(ND, dtype=bool); okS = np.ones(len(sp.uk), dtype=bool)
        for kw, item in lst:
            if kw == "face":
                if ("face", item) not in self._mcache: self._mcache[("face", item)] = sp.face_mask(item)
                okS &= ~self._mcache[("face", item)]
            elif kw == "fibre": okS &= sp.f != item
            elif kw == "cell": ok &= sp.j != item
        return ok & okS[sp.kidx]

    def tgt_mask(self, c):
        return self.om & self._excl_mask_z(self.tgt[c] + self.state[c[1]])

    def src_mask(self, c):
        return self._excl_mask_z(self.src[c])

    def k_ok(self, c, m, Mp):
        v = Mp[:, :7].astype(np.int64) - m[:7].astype(np.int64); ok = np.ones(len(Mp), dtype=bool)
        if c in self.cone:
            ok &= (v @ self.cone[c].T >= 0).all(1)
            if len(self.cone_eq.get(c, [])): ok &= (v @ self.cone_eq[c].T == 0).all(1)
        for a, b, side in self.sep[c]:
            val = v @ a; ok &= (val < b) if side == 0 else (val > b)
        return ok

    def k_ok_zero(self, c):
        return all((0 < b) if side == 0 else (0 > b) for a, b, side in self.sep[c])

    def _single(self, lst, z2):
        sp = self.sp; k = sp.kidx[z2]
        for kw, item in lst:
            if kw == "face" and (sp.cf[k] == np.packbits(np.isin(np.arange(128), item))).all(): return False
            if kw == "fibre" and sp.f[k] == item: return False
            if kw == "cell" and sp.j[z2] == item: return False
        return True

    def edge(self, c, z, c2, z2):
        sp = self.sp
        if c2 not in self.sigma[c] or not self.om[z2]: return False
        if not (self._single(self.tgt[c] + self.state[c[1]], z2) and self._single(self.src[c2], z2)): return False
        return bool(self.k_ok(c, sp.S8[sp.kidx[z]], sp.S8[sp.kidx[z2]][None, :])[0])

    def history(self, n):
        """H_n: the states since the last reset, up to and including s_n (A1a)."""
        P = self.path; b = P["block"][n]
        return P["z"][: n + 1][P["block"][: n + 1] == b]

    def candidates(self, n):
        """Pi(b_n, s_n) as a mask over z, Kim2 §14.4 including the history clause s' ∉ H_n."""
        P = self.path; c = P["TC"][n]; sp = self.sp
        msk = self.tgt_mask(c).copy()
        kS = self.k_ok(c, sp.S8[sp.kidx[P["z"][n]]], sp.S8) if (c in self.cone or self.sep[c]) else np.ones(len(sp.uk), dtype=bool)
        msk &= kS[sp.kidx]; msk[self.history(n)] = False
        return msk


def run(R: Report):
    T0 = time.time()
    R.section("Theta (theta_verified.py) - checked against the data and against kim3/theta.py")
    sp = Space(); P = path_S11()
    R.ok("TH0", len(P["z"]) == 1749 and len(set(P["z"].tolist())) == 1749 and list(np.nonzero(P["reset"])[0]) == RESET_N,
         "observed path from stage2_colex_formal.csv (= xlsx, time_layer_check T2): 1749 distinct states z_n ; reset transitions n = %s" % RESET_N)
    R.ok("TH1", bool(sp.omega_kim2[P["z"]].all()) and bool(sp.omega_canon[P["z"]].all()) and int(sp.omega_kim2.sum()) == 16263286 and int(sp.omega_canon.sum()) == 16211398,
         "all 1749 observed states lie in both Omega_Kim2 (16,263,286) and Omega_canon (16,211,398)")
    for omega in ("kim2", "canon"):
        for resets in ("include", "exclude"):
            L = Law(sp, P, omega, resets)
            nfin = dict(__import__("collections").Counter(r[0] for r in L.final))
            sizes = all(len(L.cone[c]) == L.cone_size_claim[c] for c in L.cone)
            bad = []; nchk = 0
            for n in L.use:
                c = P["TC"][n]; z, z2 = int(P["z"][n]), int(P["z"][n + 1]); nchk += 1
                ok = L._single(L.src[c], z)                            # source exclusions of the class of transition n, on s_n
                ok &=L._single(L.tgt[c] + L.state[c[1]], z2) and bool(L.om[z2])
                ok &= bool(L.k_ok(c, sp.S8[sp.kidx[z]], sp.S8[sp.kidx[z2]][None, :])[0])
                ok &= z2 not in set(L.history(n).tolist())
                if not ok: bad.append(n)
            R.ok("TH2-%s-%s" % (omega, resets), sizes and not bad,
                 "Law(omega=%s, resets=%s): FINAL %s ; %d classes, %d cone classes (R matrices of the claimed sizes %s), %d uniform ; "
                 "every governed observed transition (%d) is in Pi(b_n, s_n): source exclusions, target and day exclusions, Omega, K_c, s' ∉ H_n - 0 failures"
                 % (omega, resets, nfin, len(L.classes), len(L.cone), {tn(c): len(L.cone[c]) for c in L.cone}, len(L.uniform), nchk))
    # comparison with the original kim3/theta.py (copy in inputs/, executed unmodified on the same inputs)
    import types, sys as _sys
    pkg = types.ModuleType("k3ref"); pkg.__path__ = []; _sys.modules["k3ref"] = pkg
    dm = types.ModuleType("k3ref.data")
    dm.load = lambda: {"S11": {"path": [(r[0], r[1], r[2], r[3]) for r in load_csv_S11()]}}
    _sys.modules["k3ref.data"] = dm; pkg.data = dm
    import tempfile, shutil
    td = tempfile.mkdtemp(); os.makedirs(os.path.join(td, "data"))
    shutil.copy(inp("p128_inequalities.json"), os.path.join(td, "data")); shutil.copy(inp("theta_final_v6.txt"), os.path.join(td, "data"))
    src = open(inp("ref_theta.py")).read()
    mod = types.ModuleType("k3ref.theta"); mod.__file__ = os.path.join(td, "theta.py"); mod.__package__ = "k3ref"; _sys.modules["k3ref.theta"] = mod
    exec(compile(src, os.path.join(td, "theta.py"), "exec"), mod.__dict__)
    oP = mod.path_S11(); oL = mod.Law(sp_like(sp, mod), oP)
    L = Law(sp, P, "kim2", "include")
    same_cls = oL.classes == L.classes and oL.uniform == L.uniform and oL.sigma == L.sigma
    same_cone = all({tuple(r) for r in oL.cone[c].tolist()} == {tuple(r) for r in L.cone[c].tolist()} for c in L.cone) and set(oL.cone) == set(L.cone)
    same_sep = all(len(oL.sep[c]) == len(L.sep[c]) and all(np.array_equal(a1, a2) and b1 == b2 and s1 == s2 for (a1, b1, s1), (a2, b2, s2) in zip(oL.sep[c], L.sep[c])) for c in L.classes)
    same_ex = oL.tgt == L.tgt and oL.src == L.src and oL.state == L.state
    sm = all(np.array_equal(oL.tgt_mask(c), L.tgt_mask(c)) and np.array_equal(oL.src_mask(c), L.src_mask(c)) for c in L.classes)
    R.ok("TH3", same_cls and same_cone and same_sep and same_ex and sm,
         "kim3/theta.py (copy, unmodified, run on the same inputs) = Law(omega='kim2', resets='include'): same classes, sigma, uniform classes, cone R matrices, "
         "separations, all 9 kinds of exclusions, and identical tgt/src masks over all %d states for all %d classes -> kim3/theta.py is the special case "
         "Omega = D ∩ M4, resets included, history clause omitted" % (ND, len(L.classes)))
    L2 = Law(sp, P, "canon", "include")
    diffs = {tn(c): int((L.tgt_mask(c) & ~L2.tgt_mask(c)).sum()) for c in L.classes}
    R.info("TH4", "states admitted as targets under Omega_Kim2 but not under Omega_canon, per class: %s" % diffs)
    R.open_("TH5", "candidate-set sizes |Pi(b_n, s_n)| per transition are not tabulated here (v6 [4.10] tabulates the 110 reductions it applies)")
    R.info("TH", "section time %.0fs" % (time.time() - T0))


def sp_like(sp, mod):
    """an object with the attributes kim3/theta.py's Law expects from its Space, built from our Space (Omega = D ∩ M4)."""
    o = type("SpaceRef", (), {})()
    o.uk, o.f, o.kidx, o.j, o.SM, o.S8, o.A, o.bv, o.cf = sp.uk, sp.f, sp.kidx, sp.j, sp.SM, sp.S8, sp.A, sp.bv, sp.cf
    o.omega = sp.omega_kim2
    o.face_mask = sp.face_mask; o.index = sp.index
    return o


if __name__ == "__main__":
    R = Report(os.path.join(HERE, "out_theta_verified.txt"))
    run(R); R.line("theta_verified: all checks passed")
