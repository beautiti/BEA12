"""sprt_U_vs_M/sprt.py - sequential likelihood-ratio test U (uniform, independent) vs M (the mechanism, built from the training prefix only).

Everything is fixed in prereg.json / PREREG.md, committed to git BEFORE this script is run.  The script refuses to run if
prereg.json, PREREG.md, build_M.py or sprt.py differ from the committed HEAD.

U : P_U(z) = 1 / |D| for every z in D, |D| = 16,273,488, independent of the past.
M : Pi_n = the candidate set for z_{n+1} given everything known at time n (built from M_train) ;
    P_M(z) = (1 - eps) * [z in Pi_n] / |Pi_n| + eps / |D|   (a proper distribution on D) ; if Pi_n is empty, P_M = P_U.
Likelihood ratio factor of transition n:  P_M(z_{n+1}) / P_U(z_{n+1}) = (1 - eps) |D| / |Pi_n| + eps  if z_{n+1} in Pi_n, else eps.
Decision: the first time the running product reaches >= 100 -> M ; <= 1/100 -> U ; end of the budget -> undecided.
All likelihood ratios are exact integers / Fractions ; floating point is used only to print log10 for reading.
"""
import csv
import datetime
import hashlib
import importlib.metadata as im
import json
import math
import os
import platform
import subprocess
import sys
import time
from fractions import Fraction as Fq

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KV = os.path.join(ROOT, "kim3_verified")
sys.path.insert(0, KV); sys.path.insert(0, HERE)
from common import Report, inp, sha256_file, load_cert, load_xlsx_S11, WD  # noqa: E402
from theta_verified import Space, path_S11, ND, RESET_N  # noqa: E402
from time_layer_check import parse_final  # noqa: E402
import build_M  # noqa: E402

OUT = os.path.join(HERE, "out")
FROZEN = ["prereg.json", "PREREG.md", "build_M.py", "sprt.py", "SPEC_for_independent.md"]


def git(*a):
    return subprocess.run(["git", "-C", ROOT] + list(a), capture_output=True, text=True)


def sprt_path(ins, pis, eps, thr, D=ND, full=False):
    """running LR as an exact integer pair (num, den). Returns decision, step of decision (1-based), and the trajectory if full."""
    en, ed = eps.numerator, eps.denominator
    num = den = 1; dec = None; kd = None; traj = []
    for k, (inn, pi) in enumerate(zip(ins, pis)):
        if pi == 0: fn, fd = 1, 1
        elif inn: fn, fd = (ed - en) * D + en * pi, ed * pi
        else: fn, fd = en, ed
        num *= fn; den *= fd
        g = math.gcd(num, den); num //= g; den //= g
        if full: traj.append((fn, fd, num, den))
        if dec is None:
            if num >= thr * den: dec, kd = "M", k + 1
            elif thr * num <= den: dec, kd = "U", k + 1
            if dec and not full: break
    return (dec or "undecided"), kd, num, den, traj


def log10q(num, den):
    return math.log10(num) - math.log10(den)


class Predictor:
    """Pi_n for z_{n+1}: Omega ∩ target exclusions (class c_n, day phi_{n+1}) ∩ source exclusions of the next class c_{n+1}
    ∩ cone and separations of c_n on v = m' - m_n ∩ day separations on m' ∩ w separations ∩ { z' not in H_n }."""

    def __init__(self, sp, P, model):
        self.sp, self.P = sp, P
        S = model["STRUCT"]
        self.cones = S["cones"]; self.step_seps = S["step_seps"]; self.day_seps = S["day_seps"]; self.w_seps = S["w_seps"]
        self.day_ex, self.tgt_ex, self.src_ex = {}, {}, {}
        kw = lambda lab: "face" if "face" in lab else ("cell" if "cell" in lab else "fibre")
        for label, it, ecl in S["excl"]:
            d = self.day_ex if label in ("carrier face", "cell j", "fibre size f") else (self.src_ex if label.startswith("source") else self.tgt_ex)
            d.setdefault(ecl, []).append((kw(label), it))
        self.S7 = sp.S8[:, :7].astype(np.int64)
        self._face = {}; self._comb = {}
        self.TC = P["TC"]; self.phi = P["phi"]; self.w = P["h"] // 7

    def packed(self, item):
        t = np.zeros(128, dtype=bool); t[list(item)] = True
        return np.packbits(t)

    def excl_list(self, n):
        c = self.TC[n]; g1 = int(self.phi[n + 1]); cn = self.TC[n + 1] if n + 1 < len(self.TC) else None
        return self.day_ex.get(g1, []) + self.tgt_ex.get(c, []) + (self.src_ex.get(cn, []) if cn is not None else [])

    def comb_mask(self, n):
        c = self.TC[n]; g1 = int(self.phi[n + 1]); cn = self.TC[n + 1] if n + 1 < len(self.TC) else None
        key = (c, g1, cn)
        if key not in self._comb:
            sp = self.sp; okS = np.ones(len(sp.uk), dtype=bool); okD = sp.omega_kim2.copy()
            for k, it in self.excl_list(n):
                if k == "face":
                    if it not in self._face: self._face[it] = (sp.cf == self.packed(it)).all(1)
                    okS &= ~self._face[it]
                elif k == "fibre": okS &= sp.f != it
                else: okD &= sp.j != it
            self._comb[key] = (okS, okD)
        return self._comb[key]

    def mask(self, n):
        sp, P = self.sp, self.P
        c = self.TC[n]; g1 = int(self.phi[n + 1]); wn = int(self.w[n])
        okS0, okD0 = self.comb_mask(n)
        okS = okS0.copy(); m = self.S7[sp.kidx[P["z"][n]]]
        if c in self.cones:
            R, E = self.cones[c]
            for r in R: okS &= self.S7 @ np.array(r, dtype=np.int64) >= int(np.dot(m, r))
            for e in E: okS &= self.S7 @ np.array(e, dtype=np.int64) == int(np.dot(m, e))
        for a, b, sA, sB, _ in self.step_seps:
            if c in sA: okS &= self.S7 @ np.array(a, dtype=np.int64) < b + int(np.dot(m, a))
            if c in sB: okS &= self.S7 @ np.array(a, dtype=np.int64) > b + int(np.dot(m, a))
        for a, b, _ in self.w_seps:
            if wn >= 1: okS &= self.S7 @ np.array(a, dtype=np.int64) < b + int(np.dot(m, a))
            else: okS &= self.S7 @ np.array(a, dtype=np.int64) > b + int(np.dot(m, a))
        for a, b, sA, sB, _ in self.day_seps:
            if g1 in sA: okS &= self.S7 @ np.array(a, dtype=np.int64) < b
            if g1 in sB: okS &= self.S7 @ np.array(a, dtype=np.int64) > b
        msk = okD0 & okS[sp.kidx]
        msk[self.history(n)] = False
        return msk

    def history(self, n):
        P = self.P; b = P["block"][n]
        return P["z"][: n + 1][P["block"][: n + 1] == b]

    def admits(self, n, z2):
        """the same set as mask(n), evaluated at one state with Python integers (second implementation, cross-check)."""
        sp, P = self.sp, self.P
        c = self.TC[n]; g1 = int(self.phi[n + 1]); wn = int(self.w[n]); z2 = int(z2)
        if not sp.omega_kim2[z2] or z2 in set(self.history(n).tolist()): return False
        k = int(sp.kidx[z2]); m2 = [int(x) for x in sp.S8[k][:7]]; m = [int(x) for x in sp.S8[sp.kidx[P["z"][n]]][:7]]
        v = [a - b for a, b in zip(m2, m)]; dot = lambda a, x: sum(int(p) * q for p, q in zip(a, x))
        carrier = tuple(int(i) for i in np.nonzero(np.unpackbits(sp.cf[k])[:128])[0])
        for kk, it in self.excl_list(n):
            if kk == "face" and carrier == tuple(it): return False
            if kk == "fibre" and int(sp.f[k]) == it: return False
            if kk == "cell" and int(sp.j[z2]) == it: return False
        if c in self.cones:
            R, E = self.cones[c]
            if not (all(dot(r, v) >= 0 for r in R) and all(dot(e, v) == 0 for e in E)): return False
        for a, b, sA, sB, _ in self.step_seps:
            if c in sA and not dot(a, v) < b: return False
            if c in sB and not dot(a, v) > b: return False
        for a, b, _ in self.w_seps:
            if (wn >= 1 and not dot(a, v) < b) or (wn == 0 and not dot(a, v) > b): return False
        for a, b, sA, sB, _ in self.day_seps:
            if g1 in sA and not dot(a, m2) < b: return False
            if g1 in sB and not dot(a, m2) > b: return False
        return True


def main():
    T0 = time.time(); os.makedirs(OUT, exist_ok=True)
    pr = json.load(open(os.path.join(HERE, "prereg.json")))
    R = Report(os.path.join(OUT, "run_report.txt"))
    R.section("provenance")
    head = git("rev-parse", "HEAD").stdout.strip()
    tracked = all(git("ls-files", "--error-unmatch", os.path.join("sprt_U_vs_M", f)).returncode == 0 for f in FROZEN)
    clean = git("diff", "--quiet", "HEAD", "--", *[os.path.join("sprt_U_vs_M", f) for f in FROZEN]).returncode == 0
    R.ok("P0", tracked and clean, "the pre-registered files %s are committed and unchanged from HEAD %s" % (FROZEN, head))
    R.info("P1", "commit time of the pre-registration: %s" % git("log", "-1", "--format=%cI", "--", "sprt_U_vs_M/prereg.json").stdout.strip())
    prov = dict(git_head=head, utc=datetime.datetime.utcnow().isoformat() + "Z", python=sys.version, platform=platform.platform(), machine=platform.machine(),
                numpy=np.__version__, pycddlib=im.version("pycddlib"), openpyxl=im.version("openpyxl"),
                arithmetic="decisions and likelihood ratios in Python int / Fraction (exact); separations and cones by cddlib-GMP (pycddlib cdd.gmp) verified in integers ; log10 only for display")
    files = {f: sha256_file(os.path.join(HERE, f)) for f in FROZEN}
    for f in ("common.py", "theta_verified.py", "space_check.py", "time_layer_check.py"): files["kim3_verified/" + f] = sha256_file(os.path.join(KV, f))
    for f in ("stage2_colex_formal.csv", "certificate_convS_v2_run2.json", "theta_final_v6.txt", "config_v6_batch9.json"): files["kim3_verified/inputs/" + f] = sha256_file(inp(f))
    cfg = json.load(open(inp("config_v6_batch9.json")))
    xpath, O = load_xlsx_S11(cfg["section_1"]); files[os.path.relpath(xpath, ROOT)] = sha256_file(xpath)
    prov["sha256"] = files
    for k, v in files.items(): R.info("IN", "%s sha256 %s" % (k, v))
    R.info("ENV", json.dumps({k: v for k, v in prov.items() if k != "sha256"}))

    R.section("data and split")
    P = path_S11(); N = len(P["z"])
    R.ok("D0", files[os.path.relpath(xpath, ROOT)].startswith(pr["data"]["xlsx_sha256_prefix"]) and len(O) == N == pr["data"]["records"]
         and all(str(O[n][0]) == datetime.date.fromordinal(int(P["t"][n])).isoformat() and tuple(O[n][1]) == tuple(P["X"][n]) and O[n][2] == P["C"][n] for n in range(N)),
         "xlsx (sha %s...) = stage2_colex_formal.csv on S11: %d records, same (date, x, C) in the same order" % (pr["data"]["xlsx_sha256_prefix"], N))
    T = pr["split"]["train_transitions"]; test = list(range(T, N - 1))
    R.ok("D1", len(test) == pr["split"]["test_transitions"] and list(np.nonzero(P["reset"])[0]) == RESET_N,
         "train: transitions 0..%d (records 0..%d) ; test: transitions %d..%d (%d) ; reset transitions in train %s, in test %s (all included)"
         % (T - 1, T, T, N - 2, len(test), [r for r in RESET_N if r < T], [r for r in RESET_N if r >= T]))
    cert, V, H, E, TRI = load_cert()
    A = np.array([a for a, b in H], dtype=np.int64); bv = np.array([b for a, b in H], dtype=np.int64)
    NS, NT = cfg["section_4_v6"]["min_points_separation"], cfg["section_4_v6"]["min_vectors_cone"]

    R.section("the builder of M, checked on the whole series (S1) and run on the training prefix only")
    t_ = time.time()
    full = build_M.build(P["t"], P["X"], P["C"], A, bv, NS, NT)
    norm = lambda rows: [(a, b, c, int(d), e, f) for a, b, c, d, e, f in rows]
    mine = [(typ, fam, lab, n_, kind, desc) for typ, fam, lab, n_, desc, kind in full["FINAL"]]
    ref = parse_final(inp("theta_final_v6.txt"))
    R.ok("S1", len(ref) == 223 and norm(ref) == norm(mine),
         "build_M on all 1749 records = theta_final_v6.txt item by item (223 items) -> the builder is the v6 rule (%.0fs)" % (time.time() - t_))
    t_ = time.time()
    model = build_M.build(P["t"][: T + 1], P["X"][: T + 1], P["C"][: T + 1], A, bv, NS, NT)
    R.ok("S2", model["n_records"] == T + 1, "M_train built from records 0..%d only (%d records, %d transitions) ; the test records were not passed to the builder (%.0fs)"
         % (T, T + 1, T, time.time() - t_))
    import collections
    R.info("S2b", "M_train: %d items %s ; classes seen in training %d ; days present %s"
           % (len(model["FINAL"]), dict(collections.Counter(r[0] for r in model["FINAL"])), len(model["classes"]), [WD[g] for g in model["present_days"]]))
    with open(os.path.join(OUT, "M_train_FINAL.txt"), "w") as fh:
        for r in model["FINAL"]: print("\t".join(str(x) for x in r), file=fh)

    R.section("Pi_n")
    sp = Space()
    R.ok("S3", int(sp.omega_kim2.sum()) == 16263286 and bool(sp.omega_kim2[P["z"]].all()), "Omega = D ∩ {C <= x4}: 16,263,286 states ; all 1749 observed states in Omega")
    pred = Predictor(sp, P, model)
    bad = [n for n in range(T - 1) if not pred.admits(n, P["z"][n + 1])]
    R.ok("S4", not bad, "self-consistency: M_train admits every training transition n = 0..%d (its own data) - 0 failures" % (T - 2))
    R.info("S4b", "transition %d (last training transition; the source exclusions of the next class come from training data that does not contain z_%d as a source): admitted = %s"
           % (T - 1, T, pred.admits(T - 1, P["z"][T])))

    R.section("the test")
    eps = Fq(pr["model_M"]["eps_primary"]); thr = pr["decision"]["threshold"]
    rng = np.random.default_rng(pr["controls"]["seed"]); K = pr["controls"]["n_sims"]
    tgt_test = np.array([P["z"][n + 1] for n in test], dtype=np.int64)
    pis, ins, inU, inM, inT, xchk = [], [], [], [], [], 0
    for q, n in enumerate(test):
        msk = pred.mask(n); pi = int(msk.sum()); z2 = int(P["z"][n + 1]); inn = bool(msk[z2])
        probe = rng.integers(0, ND, size=pr["controls"]["crosscheck_random_states"])
        if not (inn == pred.admits(n, z2) and all(bool(msk[int(z)]) == pred.admits(n, z) for z in probe)):
            R.ok("X1", False, "mask and admits disagree at test transition %d" % n)
        xchk += 1 + len(probe)
        pis.append(pi); ins.append(inn)
        inU.append(msk[rng.integers(0, ND, size=K)])
        idx = np.flatnonzero(msk)
        leak = rng.integers(0, eps.denominator, size=K) < eps.numerator          # with probability eps: a uniform draw from D
        zin = idx[rng.integers(0, len(idx), size=K)] if len(idx) else rng.integers(0, ND, size=K)   # empty Pi: P_M = P_U
        zM = np.where(leak, rng.integers(0, ND, size=K), zin)
        inM.append(msk[zM]); inT.append(msk[tgt_test])
        if q % 50 == 0: R.info("PROG", "test transition %d (%d/%d) |Pi| = %d in = %s  (%.0fs)" % (n, q + 1, len(test), pi, inn, time.time() - T0))
    R.ok("X1", True, "two independent implementations of Pi_n (numpy mask over all of D, and Python-integer evaluation at one state) agree on %d (transition, state) pairs" % xchk)
    inU = np.array(inU); inM = np.array(inM); inT = np.array(inT)

    dec, kd, num, den, traj = sprt_path(ins, pis, eps, thr, full=True)
    with open(os.path.join(OUT, "log_steps.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["k", "n", "date_n+1", "class", "Pi_size", "Pi_fraction_of_D", "z_n+1", "in_Pi", "factor_num", "factor_den", "LR_num", "LR_den", "log10_LR"])
        for k, (n, (fn, fd, a, b)) in enumerate(zip(test, traj)):
            wr.writerow([k + 1, n, datetime.date.fromordinal(int(P["t"][n + 1])).isoformat(), "%s->%s,w=%d" % (WD[P["TC"][n][0]], WD[P["TC"][n][1]], P["TC"][n][2]),
                         pis[k], "%.9f" % (pis[k] / ND), int(P["z"][n + 1]), int(ins[k]), fn, fd, a, b, "%.6f" % log10q(a, b)])
    R.info("RES", "primary (eps = %s, threshold %d): decision = %s at test step %s ; LR at the end of the budget = 10^%.4f ; inside Pi: %d of %d ; mean |Pi|/|D| = %.6f ; empty Pi: %d"
           % (eps, thr, dec, kd, log10q(num, den), sum(ins), len(ins), sum(pis) / len(pis) / ND, sum(1 for p in pis if p == 0)))
    sec = {}
    for e in pr["model_M"]["eps_secondary"]:
        d2, k2, n2, d2_, _ = sprt_path(ins, pis, Fq(e), thr, full=True); sec[e] = dict(decision=d2, step=k2, log10_LR_end=log10q(n2, d2_))
    R.info("RES2", "secondary eps (do not change the decision): %s" % sec)

    R.section("controls (conditional on the realised sequence Pi_n)")
    cU = [sprt_path(inU[:, s], pis, eps, thr)[0] for s in range(K)]
    cM = [sprt_path(inM[:, s], pis, eps, thr)[0] for s in range(K)]
    perm = [rng.permutation(len(test)) for _ in range(K)]
    cT = [sprt_path(inT[np.arange(len(test)), p_], pis, eps, thr)[0] for p_ in perm]
    kU = cU.count("M")
    tail = sum(math.comb(K, i) * Fq(1, 100) ** i * Fq(99, 100) ** (K - i) for i in range(kU, K + 1))
    R.ok("C1", tail >= Fq(1, 1000),
         "control (a), data drawn from U: M chosen in %d of %d (%.2f%%), U %d, undecided %d ; Ville bound 1%% ; exact binomial tail P(X >= %d | 1%%) = %.4g (fail only if < 0.001)"
         % (kU, K, 100 * kU / K, cU.count("U"), cU.count("undecided"), kU, float(tail)))
    R.info("C2", "control (b), data drawn from M: M chosen in %d of %d (power), U %d, undecided %d" % (cM.count("M"), K, cM.count("U"), cM.count("undecided")))
    R.info("C3", "control (c), test targets shuffled across the test transitions (breaks the source -> target link): M %d, U %d, undecided %d of %d"
           % (cT.count("M"), cT.count("U"), cT.count("undecided"), K))

    cert_ = dict(question="U (uniform, independent) vs M (mechanism built from training only) on held-out S11 transitions",
                 prereg=pr, provenance=prov,
                 result=dict(decision=dec, decision_step=kd, test_transitions=len(test), inside_Pi=int(sum(ins)), log10_LR_end=log10q(num, den),
                             LR_end_exact=[str(num), str(den)], mean_Pi_fraction=sum(pis) / len(pis) / ND, empty_Pi=sum(1 for p in pis if p == 0), secondary=sec),
                 controls=dict(a_from_U=dict(M=kU, U=cU.count("U"), undecided=cU.count("undecided"), binomial_tail=float(tail)),
                               b_from_M=dict(M=cM.count("M"), U=cM.count("U"), undecided=cM.count("undecided")),
                               c_shuffled=dict(M=cT.count("M"), U=cT.count("U"), undecided=cT.count("undecided"))),
                 M_train=dict(items=len(model["FINAL"]), by_type=dict(collections.Counter(r[0] for r in model["FINAL"]))),
                 runtime_s=round(time.time() - T0))
    json.dump(cert_, open(os.path.join(OUT, "CERTIFICATE.json"), "w"), indent=1, default=str)
    outs = {f: sha256_file(os.path.join(OUT, f)) for f in ("CERTIFICATE.json", "log_steps.csv", "M_train_FINAL.txt")}
    R.info("OUT", "output sha256: %s" % outs)
    R.line("sprt: done in %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    main()
