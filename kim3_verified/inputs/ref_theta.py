"""O-1: the corpus transition law Θ for GMR11 (key S11, (N,K) = (37,7)), re-run from its definition.

Source of the law (the corpus, not the sample):
  * Kim2 §14.4:  Π(b,s) = { s' ∈ Ω : Φ(s') ∈ 𝓗_c ∩ 𝓒_c ∩ 𝓔_c, M1–M4, s' ∉ H_n }.
  * the extensional objects 𝓗, 𝓒, 𝓔: the FINAL list of `4_time_layer_v6` ([4.11]),
    stored verbatim in kim3/data/theta_final_v6.txt; P₁₂₈ facets in kim3/data/p128_inequalities.json.
  * cones: v6 stores only their sizes ("20 inequalities"); their H-representation is recomputed here
    exactly (integer facet enumeration of cone(steps of the class)) and checked against those sizes.

Status note (layer audit, see spec/FORMAL_SPEC.md §3): every constraint in the FINAL list was FITTED to
im γ (hulls / separations / "never touches" of observed points).  The law is therefore [מדגם]-derived;
it is run here as the corpus defines it, not adopted as an axiom.

Encodings.  A fibre state s = (x, C) ∈ D is the integer z = 7·rank_colex(x) + C − 1; all per-state arrays
are indexed by z and filled by streaming unrank over z-chunks (no combination table is stored).
A point of S = Φ(D) ⊂ ℤ⁸ is indexed by its position in the sorted key array `uk` (key = Σ m_i 37^i, i<7).
"""
from __future__ import annotations

import datetime
import itertools
import json
import os
import re
from fractions import Fraction
from functools import lru_cache
from math import gcd, comb
from typing import Dict, List, Tuple

import numpy as np

from . import data as kdata

HERE = os.path.dirname(os.path.abspath(__file__))
N_TOP, K_C, KCH = 37, 7, 6
ND = K_C * comb(N_TOP, KCH)                      # |D_S11| = 16,273,488
WD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]   # phi = ordinal mod 7 (v6: t % 7)
Cls = Tuple[int, int, int]                        # (phi_n, phi_n+1, w)


def tn(c: Cls) -> str:
    return "%s->%s,w=%d" % (WD[c[0]], WD[c[1]], c[2])


# ---------------------------------------------------------------- binomials / streaming unrank
@lru_cache(maxsize=None)
def _cols():
    return [np.array([comb(n, i) for n in range(N_TOP + 1)], dtype=np.int64) for i in range(KCH + 1)]


def unrank_vec(r: np.ndarray) -> np.ndarray:
    """colex unrank of an array of ranks -> (len, 6) values in [1,37]; greedy, O(k) per rank."""
    r = r.astype(np.int64).copy()
    x = np.empty((len(r), KCH), dtype=np.int64)
    for i in range(KCH, 0, -1):
        col = _cols()[i]
        c = np.searchsorted(col, r, side="right") - 1
        x[:, i - 1] = c + 1
        r -= col[c]
    assert (r == 0).all()
    return x


def rank_vec(x: np.ndarray) -> np.ndarray:
    out = np.zeros(len(x), dtype=np.int64)
    for i in range(KCH):
        out += _cols()[i + 1][x[:, i] - 1]
    return out


def phi_m(x: np.ndarray, C: np.ndarray) -> np.ndarray:
    y = np.sort(np.hstack([x, C[:, None]]), axis=1)
    return np.hstack([y[:, :1] - 1, np.diff(y, axis=1), N_TOP - y[:, 6:7]])


def mkey(m: np.ndarray) -> np.ndarray:
    w = np.array([37 ** i for i in range(7)], dtype=np.int64)
    return m[:, :7].astype(np.int64) @ w


# ---------------------------------------------------------------- the state space (streamed)
class Space:
    """S = Φ(D) and the per-z attributes of D (Ω mask, j, index into S)."""

    def __init__(self, chunk: int = 2_000_000):
        keys = np.empty(ND, dtype=np.int64)
        self.j = np.empty(ND, dtype=np.int8)
        self.omega = np.empty(ND, dtype=bool)
        for z0 in range(0, ND, chunk):
            z = np.arange(z0, min(ND, z0 + chunk), dtype=np.int64)
            x = unrank_vec(z // K_C); C = z % K_C + 1
            keys[z0:z0 + len(z)] = mkey(phi_m(x, C))
            self.j[z0:z0 + len(z)] = (x < C[:, None]).sum(1)
            self.omega[z0:z0 + len(z)] = C <= x[:, 3]                 # M4_S11 : C ≤ x_4
        self.uk, inv, self.f = np.unique(keys, return_inverse=True, return_counts=True)
        self.kidx = inv.astype(np.int32)
        del keys
        p = np.stack([(self.uk // 37 ** i) % 37 for i in range(7)], axis=1)
        self.SM = p.astype(np.int16)                                    # first 7 coordinates of m
        self.S8 = np.hstack([p, 36 - p.sum(1, keepdims=True)]).astype(np.int16)
        H = json.load(open(os.path.join(HERE, "data", "p128_inequalities.json")))["inequalities_a_dot_m_le_b"]
        self.A = np.array([h["a"] for h in H], dtype=np.int64); self.bv = np.array([h["b"] for h in H], dtype=np.int64)
        self.cf = np.empty((len(self.uk), 16), dtype=np.uint8)          # carrier face (tight facets), bit-packed
        for s0 in range(0, len(self.uk), 1_000_000):
            sl = self.S8[s0:s0 + 1_000_000].astype(np.int64)
            T = sl @ self.A.T
            assert (T <= self.bv).all()
            self.cf[s0:s0 + len(sl)] = np.packbits(T == self.bv, axis=1)

    def index(self, m: np.ndarray) -> np.ndarray:
        k = np.searchsorted(self.uk, mkey(m))
        assert (self.uk[k] == mkey(m)).all()
        return k

    def face_mask(self, item) -> np.ndarray:
        t = np.zeros(128, dtype=bool); t[list(item)] = True
        return (self.cf == np.packbits(t)).all(1)


# ---------------------------------------------------------------- the observed path (L5, data)
def path_S11():
    P = kdata.load()["S11"]["path"]
    t = np.array([datetime.date.fromisoformat(d).toordinal() for d, _, _, _ in P], dtype=np.int64)
    X = np.array([x for _, _, x, _ in P], dtype=np.int64); C = np.array([c for _, _, _, c in P], dtype=np.int64)
    phi = t % 7; h = np.diff(t); w = h // 7
    assert (((phi[1:] - phi[:-1]) % 7 + 7 * w) == h).all()
    TC = [(int(a), int(b), int(c)) for a, b, c in zip(phi[:-1], phi[1:], w)]
    M = phi_m(X, C)
    z = K_C * rank_vec(X) + C - 1
    return dict(t=t, X=X, C=C, phi=phi, h=h, TC=TC, M=M, z=z, J=(X < C[:, None]).sum(1))


# ---------------------------------------------------------------- exact integer cone facets
def _nullvec(rows: List[List[int]]) -> List[int]:
    """primitive integer vector spanning the kernel of a rank-(d-1) integer matrix (d-1)×d, else None."""
    d = len(rows[0]); Mx = [[Fraction(v) for v in r] for r in rows]
    piv = []; r = 0
    for c in range(d):
        p = next((i for i in range(r, len(Mx)) if Mx[i][c] != 0), None)
        if p is None:
            continue
        Mx[r], Mx[p] = Mx[p], Mx[r]
        Mx[r] = [v / Mx[r][c] for v in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][c] != 0:
                Mx[i] = [a - Mx[i][c] * b for a, b in zip(Mx[i], Mx[r])]
        piv.append(c); r += 1
    if r != d - 1:
        return None
    free = next(c for c in range(d) if c not in piv)
    v = [Fraction(0)] * d; v[free] = Fraction(1)
    for i, c in enumerate(piv):
        v[c] = -Mx[i][free]
    L = 1
    for q in v:
        L = L * q.denominator // gcd(L, q.denominator)
    iv = [int(q * L) for q in v]; g = 0
    for q in iv:
        g = gcd(g, abs(q))
    return [q // g for q in iv]


def cone_facets(G: np.ndarray) -> np.ndarray:
    """H-representation {v : R v ≥ 0} of cone(G), G ⊂ ℤ^d of full rank d (checked)."""
    G = [list(map(int, g)) for g in G]; d = len(G[0]); out = set()
    for sub in itertools.combinations(range(len(G)), d - 1):
        n = _nullvec([G[i] for i in sub])
        if n is None:
            continue
        s = [sum(a * b for a, b in zip(n, g)) for g in G]
        if all(v >= 0 for v in s):
            out.add(tuple(n))
        elif all(v <= 0 for v in s):
            out.add(tuple(-q for q in n))
    return np.array(sorted(out), dtype=np.int64)


# ---------------------------------------------------------------- the FINAL list
RX = re.compile(r"^\[4\.11\]\s+(\S+)\s+(.+?)\s{2,}(.+?)\s+M=\s*(\d+)\s+\[(.+?)\]\s+(.*)$")


def _cls_of(label: str) -> Cls:
    a, rest = label.split("->"); b, w = rest.split(",w=")
    return (WD.index(a), WD.index(b), int(w))


def load_final():
    rows = []
    for line in open(os.path.join(HERE, "data", "theta_final_v6.txt")):
        mt = RX.match(line.rstrip("\n"))
        if mt:
            rows.append(mt.groups())
    return rows


class Law:
    """Θ for S11: constraints per transition class, applied as Kim2 §14.4 states (history clause aside)."""

    def __init__(self, sp: Space, path: dict):
        self.sp, self.path = sp, path
        TC = path["TC"]; M = path["M"]; V = np.diff(M, axis=0)
        self.classes: List[Cls] = sorted(set(TC))
        self.sep: Dict[Cls, list] = {c: [] for c in self.classes}     # (a(7), b, side): side0  a·v<b ; side1 a·v>b
        self.cone: Dict[Cls, np.ndarray] = {}
        self.cone_size_claim: Dict[Cls, int] = {}
        self.tgt: Dict[Cls, list] = {c: [] for c in self.classes}     # ('face'|'cell'|'fibre', item)
        self.src: Dict[Cls, list] = {c: [] for c in self.classes}
        self.state: Dict[int, list] = {g: [] for g in range(7)}        # keyed by the day of the state
        self.final = load_final()
        fam_map = {"face": "face", "cell": "cell", "fibre": "fibre", "carrier": "face"}
        for typ, fam, lab, n_, kind, desc in self.final:
            if typ == "separation":
                p0, p1 = [q.strip() for q in lab.split("|")]
                a = [int(q) for q in desc.split("a = [")[1].split("]")[0].split(", ")]; b = int(desc.split("b = ")[1])
                for side, nm in ((0, p0), (1, p1)):
                    self.sep[_cls_of(nm)].append((np.array(a, dtype=np.int64), b, side))
            elif typ == "cone":
                c = _cls_of(lab); idx = [i for i in range(len(TC)) if TC[i] == c]
                self.cone[c] = cone_facets(V[idx][:, :7])
                self.cone_size_claim[c] = int(desc.split(" inequalities")[0])
                assert " 0 equations" in desc
            elif typ == "exclusion":
                who, item = lab.split(" never on ")
                item = tuple(int(q) for q in item.strip("()").split(",") if q.strip()) if item.startswith("(") else int(item)
                kindw = fam.split()[1] if fam.split()[0] in ("source", "target") else fam.split()[0]
                kindw = fam_map[kindw]
                if who.startswith("phi="):
                    self.state[int(who[4])].append((kindw, item))
                elif fam.startswith("source"):
                    self.src[_cls_of(who)].append((kindw, item))
                else:
                    self.tgt[_cls_of(who)].append((kindw, item))
            else:
                raise ValueError(typ)
        self.sigma = {c: [d for d in self.classes if d[0] == c[1]] for c in self.classes}
        self.uniform = [c for c in self.classes if c not in self.cone and not self.sep[c]]
        self._mcache: Dict = {}

    # -- static (s-independent) admissibility masks over z
    def _excl_mask_z(self, lst) -> np.ndarray:
        sp = self.sp; ok = np.ones(ND, dtype=bool); okS = np.ones(len(sp.uk), dtype=bool)
        for kindw, item in lst:
            if kindw == "face":
                key = ("face", item)
                if key not in self._mcache:
                    self._mcache[key] = sp.face_mask(item)
                okS &= ~self._mcache[key]
            elif kindw == "fibre":
                okS &= sp.f != item
            elif kindw == "cell":
                ok &= sp.j != item
        return ok & okS[sp.kidx]

    def tgt_mask(self, c: Cls) -> np.ndarray:
        """targets allowed for transition class c: Ω ∧ target exclusions of c ∧ state exclusions of day φ_{n+1}."""
        return self.sp.omega & self._excl_mask_z(self.tgt[c] + self.state[c[1]])

    def src_mask(self, c: Cls) -> np.ndarray:
        """states from which class c may depart (source exclusions of c)."""
        return self._excl_mask_z(self.src[c])

    # -- s-dependent part K_c
    def k_ok(self, c: Cls, m: np.ndarray, Mp: np.ndarray) -> np.ndarray:
        """bool over rows of Mp (7-coord): m' − m satisfies the cone and separations of c."""
        v = Mp[:, :7].astype(np.int64) - m[:7].astype(np.int64)
        ok = np.ones(len(Mp), dtype=bool)
        if c in self.cone:
            ok &= (v @ self.cone[c].T >= 0).all(1)
        for a, b, side in self.sep[c]:
            val = v @ a
            ok &= (val < b) if side == 0 else (val > b)
        return ok

    def k_ok_zero(self, c: Cls) -> bool:
        """does v = 0 satisfy K_c (fibre reflexivity at the level of m)?"""
        return all((0 < b) if side == 0 else (0 > b) for a, b, side in self.sep[c])

    def edge(self, c: Cls, z: int, c2: Cls, z2: int) -> bool:
        """(c2, z2) ∈ Π̂(c, z) ?"""
        sp = self.sp
        if c2 not in self.sigma[c] or not sp.omega[z2]:
            return False
        if not (self.tgt_mask_single(c, z2) and self.src_mask_single(c2, z2)):
            return False
        m = sp.S8[sp.kidx[z]]; m2 = sp.S8[sp.kidx[z2]][None, :]
        return bool(self.k_ok(c, m, m2)[0])

    def _single(self, lst, z2) -> bool:
        sp = self.sp; k = sp.kidx[z2]
        for kindw, item in lst:
            if kindw == "face" and bool(sp.face_mask_single(k, item) if hasattr(sp, "face_mask_single") else
                                        (sp.cf[k] == np.packbits(np.isin(np.arange(128), item))).all()):
                return False
            if kindw == "fibre" and sp.f[k] == item:
                return False
            if kindw == "cell" and sp.j[z2] == item:
                return False
        return True

    def tgt_mask_single(self, c, z2):
        return bool(self.sp.omega[z2]) and self._single(self.tgt[c] + self.state[c[1]], z2)

    def src_mask_single(self, c, z2):
        return self._single(self.src[c], z2)
