"""perm_order_test/perm_test.py - permutation test: does the real time order of the S11 draws give FINAL predictive power
that the same draws in shuffled order do not give?

No model of chance is assumed (no uniformity, no fixed distribution). The only assumption is the null hypothesis itself:
"if there is no mechanism in time, the order of the draws does not matter" (exchangeability).
Everything below is fixed in prereg.json / PREREG.md, committed to git before this script is run; the script refuses to run
otherwise.

For one ordering (the real one, or a shuffle of the outcomes (x, C) over the fixed dates):
  1. FINAL is built from the first 1,166 records only (transitions 0..1164), by the v6 rule (sprt_U_vs_M/build_M.py,
     checked here to give the 223 items of theta_final_v6.txt on the whole real series).
  2. For each test transition n = 1165..1747: Pi_n = the candidate set for z_{n+1} (Omega ∩ exclusions ∩ cone ∩ separations
     ∩ not in H_n), as in Kim2 §14.4.  hit_n = [z_{n+1} in Pi_n] ; frac_n = share of a fixed random sample Z of D inside Pi_n.
  3. Statistic: EXCESS = sum_n hit_n - sum_n frac_n  (hits beyond what the size of Pi_n alone gives).
p-value (one-sided) = (1 + #{shuffles with EXCESS >= real EXCESS}) / (1 + number of shuffles).
Primary: full shuffle over all dates.  Secondary: shuffle within the same weekday (keeps any weekday effect, breaks the order).
"""
import collections
import datetime
import hashlib
import importlib.metadata as im
import json
import math
import multiprocessing as mp
import os
import platform
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KV = os.path.join(ROOT, "kim3_verified")
sys.path.insert(0, KV); sys.path.insert(0, os.path.join(ROOT, "sprt_U_vs_M"))
from common import Report, inp, sha256_file, load_cert, load_xlsx_S11, unrank_vec, phi_m, rank_vec, WD, K_C  # noqa: E402
from theta_verified import path_S11, ND, RESET_N  # noqa: E402
from time_layer_check import parse_final  # noqa: E402
import build_M  # noqa: E402

OUT = os.path.join(HERE, "out")
FROZEN = ["perm_order_test/prereg.json", "perm_order_test/PREREG.md", "perm_order_test/perm_test.py",
          "perm_order_test/SPEC_for_independent.md", "sprt_U_vs_M/build_M.py"]
G = {}          # shared read-only data for the workers


def git(*a):
    return subprocess.run(["git", "-C", ROOT] + list(a), capture_output=True, text=True)


def attrs(z, A, bv):
    """per-state attributes of states z in D (vectorised, integers only)."""
    x = unrank_vec(z // K_C); C = z % K_C + 1
    m = phi_m(x, C).astype(np.int64)
    tight = (m @ A.T) == bv
    return dict(z=z, m7=m[:, :7], cf=np.packbits(tight, axis=1), f=np.array([build_M.fibre_size(list(map(int, r))) for r in m]),
                j=(x < C[:, None]).sum(1), om=C <= x[:, 3])


def compile_struct(S):
    day, tgt, src = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
    kw = lambda lab: "face" if "face" in lab else ("cell" if "cell" in lab else "fibre")
    for label, it, ecl in S["excl"]:
        d = day if label in ("carrier face", "cell j", "fibre size f") else (src if label.startswith("source") else tgt)
        if kw(label) == "face":
            t = np.zeros(128, dtype=bool); t[list(it)] = True; it = np.packbits(t)
        d[ecl].append((kw(label), it))
    return dict(day=day, tgt=tgt, src=src, cones=S["cones"], step=S["step_seps"], dayseps=S["day_seps"], wseps=S["w_seps"])


def admit(K, n, TC, phi, w, m_src, Za, hist):
    """bool per state of Za: is the state in Pi_n ?"""
    c = TC[n]; g1 = int(phi[n + 1]); cn = TC[n + 1] if n + 1 < len(TC) else None
    ok = Za["om"].copy(); M7 = Za["m7"]
    for kind, it in K["day"].get(g1, []) + K["tgt"].get(c, []) + (K["src"].get(cn, []) if cn is not None else []):
        if kind == "face": ok &= ~(Za["cf"] == it).all(1)
        elif kind == "fibre": ok &= Za["f"] != it
        else: ok &= Za["j"] != it
    dotm = lambda a: int(np.dot(m_src, np.array(a, dtype=np.int64)))
    if c in K["cones"]:
        R, E = K["cones"][c]
        for r in R: ok &= M7 @ np.array(r, dtype=np.int64) >= dotm(r)
        for e in E: ok &= M7 @ np.array(e, dtype=np.int64) == dotm(e)
    for a, b, sA, sB, _ in K["step"]:
        if c in sA: ok &= M7 @ np.array(a, dtype=np.int64) < b + dotm(a)
        if c in sB: ok &= M7 @ np.array(a, dtype=np.int64) > b + dotm(a)
    for a, b, _ in K["wseps"]:
        if int(w[n]) >= 1: ok &= M7 @ np.array(a, dtype=np.int64) < b + dotm(a)
        else: ok &= M7 @ np.array(a, dtype=np.int64) > b + dotm(a)
    for a, b, sA, sB, _ in K["dayseps"]:
        if g1 in sA: ok &= M7 @ np.array(a, dtype=np.int64) < b
        if g1 in sB: ok &= M7 @ np.array(a, dtype=np.int64) > b
    ok &= ~np.isin(Za["z"], hist)
    return ok


def evaluate(order):
    """order: permutation of record positions -> outcomes. Returns the statistic and its parts for this ordering."""
    t, X0, C0, T = G["t"], G["X"], G["C"], G["T"]
    X = X0[order]; C = C0[order]
    model = build_M.build(t[: T + 1], X[: T + 1], C[: T + 1], G["A"], G["bv"], G["NS"], G["NT"])
    K = compile_struct(model["STRUCT"])
    phi = t % 7; h = np.diff(t); w = h // 7
    TC = [(int(phi[i]), int(phi[i + 1]), int(w[i])) for i in range(len(t) - 1)]
    z = K_C * rank_vec(X) + C - 1
    Zr = attrs(z, G["A"], G["bv"])
    block = G["block"]
    hits = 0; fsum = 0
    for n in range(T, len(t) - 1):
        hist = z[: n + 1][block[: n + 1] == block[n]]
        m_src = Zr["m7"][n]
        one = {k: v[n + 1: n + 2] for k, v in Zr.items()}
        hits += int(admit(K, n, TC, phi, w, m_src, one, hist)[0])
        fsum += int(admit(K, n, TC, phi, w, m_src, G["Za"], hist).sum())
    nS = len(G["Za"]["z"])
    from fractions import Fraction as Fq
    excess = Fq(hits) - Fq(fsum, nS)
    return dict(hits=hits, frac_sum_num=fsum, sample=nS, excess=excess, items=len(model["FINAL"]),
                by_type=dict(collections.Counter(r[0] for r in model["FINAL"])))


def init(shared):
    G.update(shared)


def main():
    T0 = time.time(); os.makedirs(OUT, exist_ok=True)
    pr = json.load(open(os.path.join(HERE, "prereg.json")))
    R = Report(os.path.join(OUT, "run_report.txt"))
    R.section("provenance")
    head = git("rev-parse", "HEAD").stdout.strip()
    tracked = all(git("ls-files", "--error-unmatch", f).returncode == 0 for f in FROZEN)
    clean = git("diff", "--quiet", "HEAD", "--", *FROZEN).returncode == 0
    R.ok("P0", tracked and clean, "pre-registered files %s committed and unchanged from HEAD %s" % (FROZEN, head))
    R.info("P1", "commit time of the pre-registration: %s" % git("log", "-1", "--format=%cI", "--", "perm_order_test/prereg.json").stdout.strip())
    prov = dict(git_head=head, utc=datetime.datetime.utcnow().isoformat() + "Z", python=sys.version, platform=platform.platform(),
                numpy=np.__version__, pycddlib=im.version("pycddlib"), openpyxl=im.version("openpyxl"),
                arithmetic="statistic and p-value in Python int / Fraction (exact) ; separations and cones by cddlib-GMP (pycddlib cdd.gmp), verified in integers ; no floating point in any decision")
    files = {f: sha256_file(os.path.join(ROOT, f)) for f in FROZEN}
    for f in ("common.py", "theta_verified.py", "space_check.py", "time_layer_check.py"): files["kim3_verified/" + f] = sha256_file(os.path.join(KV, f))
    for f in ("stage2_colex_formal.csv", "certificate_convS_v2_run2.json", "theta_final_v6.txt", "config_v6_batch9.json"): files["kim3_verified/inputs/" + f] = sha256_file(inp(f))
    cfg = json.load(open(inp("config_v6_batch9.json")))
    xpath, O = load_xlsx_S11(cfg["section_1"]); files[os.path.relpath(xpath, ROOT)] = sha256_file(xpath)
    prov["sha256"] = files
    for k, v in files.items(): R.info("IN", "%s sha256 %s" % (k, v))
    R.info("ENV", json.dumps({k: v for k, v in prov.items() if k != "sha256"}))

    R.section("data")
    P = path_S11(); N = len(P["z"]); T = pr["split"]["train_transitions"]
    R.ok("D0", files[os.path.relpath(xpath, ROOT)].startswith(pr["data"]["xlsx_sha256_prefix"]) and len(O) == N == pr["data"]["records"]
         and all(str(O[n][0]) == datetime.date.fromordinal(int(P["t"][n])).isoformat() and tuple(O[n][1]) == tuple(P["X"][n]) and O[n][2] == P["C"][n] for n in range(N)),
         "xlsx = stage2_colex_formal.csv on S11: %d records, same (date, x, C), same order" % N)
    R.ok("D1", N - 1 - T == pr["split"]["test_transitions"] and list(np.nonzero(P["reset"])[0]) == RESET_N,
         "train: records 0..%d ; test: transitions %d..%d (%d) ; dates, weekdays, gaps and the 7 reset transitions are fixed in every ordering" % (T, T, N - 2, N - 1 - T))
    cert, V, H, E, TRI = load_cert()
    A = np.array([a for a, b in H], dtype=np.int64); bv = np.array([b for a, b in H], dtype=np.int64)
    NS, NT = cfg["section_4_v6"]["min_points_separation"], cfg["section_4_v6"]["min_vectors_cone"]

    R.section("the builder (checked on the whole real series)")
    t_ = time.time()
    full = build_M.build(P["t"], P["X"], P["C"], A, bv, NS, NT)
    norm = lambda rows: [(a, b, c, int(d), e, f) for a, b, c, d, e, f in rows]
    mine = [(typ, fam, lab, n_, kind, desc) for typ, fam, lab, n_, desc, kind in full["FINAL"]]
    ref = parse_final(inp("theta_final_v6.txt"))
    R.ok("S1", len(ref) == 223 and norm(ref) == norm(mine), "build_M on all 1749 real records = theta_final_v6.txt item by item (223) (%.0fs)" % (time.time() - t_))

    R.section("orderings")
    rng = np.random.default_rng(pr["test"]["seed"])
    Zs = np.sort(rng.choice(ND, size=pr["test"]["sample_size"], replace=False)).astype(np.int64)
    Za = attrs(Zs, A, bv)
    R.info("Z", "fixed random sample of D: %d states (seed %d), sha256 of the index list %s ; %d of them in Omega"
           % (len(Zs), pr["test"]["seed"], hashlib.sha256(Zs.tobytes()).hexdigest(), int(Za["om"].sum())))
    nP = pr["test"]["shuffles_per_type"]
    orders = [("real", np.arange(N))]
    orders += [("full_%02d" % i, rng.permutation(N)) for i in range(nP)]
    wd = P["t"] % 7
    for i in range(nP):
        o = np.arange(N)
        for g in range(7):
            pos = np.nonzero(wd == g)[0]; o[pos] = pos[rng.permutation(len(pos))]
        orders.append(("weekday_%02d" % i, o))
    with open(os.path.join(OUT, "orderings.json"), "w") as fh:
        json.dump({k: v.tolist() for k, v in orders}, fh)
    shared = dict(t=P["t"], X=P["X"], C=P["C"], T=T, A=A, bv=bv, NS=NS, NT=NT, block=P["block"], Za=Za)
    res = {}
    with mp.get_context("fork").Pool(pr["test"]["workers"], initializer=init, initargs=(shared,)) as pool:
        for (name, _), r in zip(orders, pool.imap(evaluate, [o for _, o in orders])):
            res[name] = r
            R.line("[ORD] %-11s hits %3d / %d ; frac_sum %d / %d ; EXCESS %+.4f ; FINAL items %d %s  (%.0fs)"
                   % (name, r["hits"], N - 1 - T, r["frac_sum_num"], r["sample"], float(r["excess"]), r["items"], r["by_type"], time.time() - T0))
    real = res["real"]["excess"]
    out = {}
    for typ in ("full", "weekday"):
        xs = [res[k]["excess"] for k in res if k.startswith(typ + "_")]
        ge = sum(1 for x in xs if x >= real)
        out[typ] = dict(shuffles=len(xs), at_least_real=ge, p_value="%d/%d" % (1 + ge, 1 + len(xs)))
    R.info("RES", "real EXCESS = %s (= %+.4f) ; primary (full shuffle): p = %s ; secondary (within weekday): p = %s"
           % (real, float(real), out["full"]["p_value"], out["weekday"]["p_value"]))
    alpha = pr["decision"]["alpha"]
    from fractions import Fraction as Fq
    p1 = Fq(1 + out["full"]["at_least_real"], 1 + out["full"]["shuffles"])
    verdict = ("the real order gives FINAL predictive power that shuffled orders do not give (p = %s <= %s)" % (p1, alpha)) if p1 <= Fq(alpha) else \
              ("no evidence that the real order gives FINAL more predictive power than shuffled orders (p = %s > %s)" % (p1, alpha))
    R.info("VERDICT", verdict)
    cert_ = dict(question=pr["question"], prereg=pr, provenance=prov, verdict=verdict, p_values=out,
                 per_ordering={k: dict(v, excess=str(v["excess"])) for k, v in res.items()}, runtime_s=round(time.time() - T0))
    json.dump(cert_, open(os.path.join(OUT, "CERTIFICATE.json"), "w"), indent=1, default=str)
    R.info("OUT", "output sha256: %s" % {f: sha256_file(os.path.join(OUT, f)) for f in ("CERTIFICATE.json", "orderings.json")})
    R.line("perm_test: done in %.0fs" % (time.time() - T0))


if __name__ == "__main__":
    main()
