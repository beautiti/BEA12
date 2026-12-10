"""Investigation 8 v3 runner (pure geometry).  Usage:
    python3 -I run3.py --subset 150      # first run, small part of the data
    python3 -I run3.py                   # full S11
Deterministic decision rule of SPEC_v3.md. Writes outputs/<tag>/results.json. Any error stops the run."""
import sys, os, json, time, hashlib, pathlib, argparse, platform, subprocess
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import numpy as np, scipy
from multiprocessing import Pool
import lib, geo

ap = argparse.ArgumentParser(); ap.add_argument("--subset", type=int, default=0); args = ap.parse_args()
os.chdir(HERE.parent)                                    # paths in config.json are relative to investigation8_time_coupling/
cfg = lib.load_cfg("config.json")
B, SEED, NW = 999, 20261121, 4
T0 = time.time()
def log(*a): print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)

D = lib.load_data(cfg); X, C, t = D["X"], D["C"], D["t"]
if args.subset: X, C, t = X[:args.subset], C[:args.subset], t[:args.subset]
N = len(t); half = N // 2
P = lib.load_P(cfg); GV = lib.graph_apsp(len(P["V"]), P["E"])
tag = f"subset{args.subset}" if args.subset else "FULL"
out_dir = HERE / "outputs" / tag; out_dir.mkdir(parents=True, exist_ok=True)

DATA = {"full": geo.build(X, C, t, P, GV, cfg),
        "half1": geo.build(X[:half], C[:half], t[:half], P, GV, cfg),
        "half2": geo.build(X[half:], C[half:], t[half:], P, GV, cfg)}
PERMS = {}
for k, O in DATA.items():
    rng = np.random.default_rng(SEED if k == "full" else SEED + 1)
    PERMS[k] = np.stack([rng.permutation(O["n"]) for _ in range(B)])
log("objects built", {k: O["n"] for k, O in DATA.items()})


def _work(args_):
    k, idx = args_
    O = DATA[k]
    return [geo.quantities(O, PERMS[k][i]) for i in idx]


def evaluate(k):
    O = DATA[k]
    q0, c0 = geo.quantities(O, np.arange(O["n"]))
    jobs = [(k, ch) for ch in np.array_split(np.arange(B), NW * 8)]
    with Pool(NW) as pool:
        rows = [x for r in pool.map(_work, jobs) for x in r]
    res = {}
    for name, (comp, val) in q0.items():
        nullv = np.array([r[0][name][1] if name in r[0] else np.nan for r in rows], dtype=float)
        if np.isnan(nullv).any(): raise SystemExit(f"quantity {name} missing in a permutation")
        lo, hi = float(nullv.min()), float(nullv.max())
        if lo == hi == float(val): st = "degenerate"
        elif val > hi: st = "above"
        elif val < lo: st = "below"
        else: st = "inside"
        res[name] = dict(component=comp, observed=val, min=lo, max=hi,
                         rank_from_below=int((nullv < val).sum()), ties=int((nullv == val).sum()), status=st)
    curves = {}
    for cname, obs in c0.items():
        A_ = np.array([r[1][cname] for r in rows], dtype=float)
        lo, hi = A_.min(0), A_.max(0)
        st = np.where((lo == hi) & (hi == obs), "degenerate", np.where(obs > hi, "above", np.where(obs < lo, "below", "inside")))
        curves[cname] = dict(component=cname.split(":")[0], observed=np.asarray(obs, float).tolist(),
                             min=lo.tolist(), max=hi.tolist(), status=st.tolist())
    return res, curves


R = {}
for k in DATA:
    R[k] = evaluate(k); log(f"{k} done")

# ---------------- decision (SPEC_v3 section 'כלל ההכרעה')
def consistent(name, curve_idx=None):
    def st(k):
        if curve_idx is None:
            x = R[k][0].get(name); return None if x is None else x["status"]
        c = R[k][1].get(name)
        return None if c is None or curve_idx >= len(c["status"]) else c["status"][curve_idx]
    s0 = st("full")
    return s0 in ("above", "below") and st("half1") == s0 and st("half2") == s0


comps = sorted({v["component"] for v in R["full"][0].values()} | {"H", "TRANS"})
CONS = {c: [] for c in comps}
for name, v in R["full"][0].items():
    if consistent(name): CONS[v["component"]].append(name)
for cname, c in R["full"][1].items():
    # curve points are matched by their axis value (dt or k) between full and halves
    axis_full = DATA["full"]["dtkeep" if "D1(dt)" in cname else "dtkeepv"] if "(dt)" in cname else np.arange(1, len(c["status"]) + 1)
    for i, s0 in enumerate(c["status"]):
        if s0 not in ("above", "below"): continue
        okh = True
        for hk in ("half1", "half2"):
            ax = DATA[hk]["dtkeep" if "D1(dt)" in cname else "dtkeepv"] if "(dt)" in cname else np.arange(1, len(R[hk][1][cname]["status"]) + 1)
            pos = np.where(ax == axis_full[i])[0]
            if len(pos) == 0 or R[hk][1][cname]["status"][pos[0]] != s0: okh = False
        if okh: CONS[c["component"]].append(f"{cname} @ {int(axis_full[i])}")
coupled = {c: bool(CONS[c]) for c in CONS}
attrib = []
if coupled.get("PHI") or coupled.get("PHI_HULL"):
    attrib.append("modulation / rotation in phi" if coupled.get("PHI_IN_H2") else "phi/h confounded (phi x h table): not decidable")
if coupled.get("H"):
    attrib.append("interval-dependent dynamics in V_0" if coupled.get("H_IN_PHI5") else "phi/h confounded (phi x h table): not decidable")
if coupled.get("TRANS"): attrib.append("transition constraint in the cells of the map (operator F)")
if coupled.get("THETA"): attrib.append("support restriction of Theta")
verdict = "A" if not any(coupled.values()) else "not A: " + "; ".join(dict.fromkeys(attrib))

def count(k):
    s = [v["status"] for v in R[k][0].values()]
    cs = [x for c in R[k][1].values() for x in c["status"]]
    return {st: s.count(st) for st in ("inside", "above", "below", "degenerate")} | \
           {"curve_points_" + st: cs.count(st) for st in ("inside", "above", "below", "degenerate")}
COUNTS = {k: count(k) for k in R}
log("verdict:", verdict); log("counts:", COUNTS)

CHECK = {}

# ---------------- descriptive (observed, exact)
O = DATA["full"]
desc = dict(phi_x_h=[[int(((O["phi"][:-1] == a) & (O["h"] == b)).sum()) for b in sorted(set(O["h"].tolist()))] for a in range(7)],
            h_values=sorted(set(O["h"].tolist())), f1_C_in_x=[int(((O["f"] == 1) & (O["inner"] == 1)).sum()), int(O["inner"].sum())],
            facet_tight_counts=O["cT"].tolist(), dP_dist=np.bincount(O["Dp"][np.arange(N - 1), np.arange(1, N)]).tolist(),
            dT_dist=np.bincount(O["Dt"][np.arange(N - 1), np.arange(1, N)]).tolist(),
            face_dim_dist=np.bincount(O["d"], minlength=8).tolist(), dt_axis=O["dtkeep"].tolist(), dtv_axis=O["dtkeepv"].tolist())

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def git():
    try: return subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    except Exception: return None
out = dict(meta=dict(tag=tag, N=N, half=half, B=B, seed=SEED, spec_sha256=sha(HERE / "SPEC_v3.md"), geo_sha256=sha(HERE / "geo.py"),
                     data_csv_sha256=D["csv_sha256"], perms_sha256={k: hashlib.sha256(v.astype(np.int32).tobytes()).hexdigest() for k, v in PERMS.items()},
                     git_head=git(), python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                     runtime_s=time.time() - T0),
           verdict=verdict, coupled=coupled, consistent_deviations=CONS, counts=COUNTS, pipeline_check=CHECK,
           results={k: dict(quantities=R[k][0], curves=R[k][1]) for k in R}, descriptive=desc)
json.dump(out, open(out_dir / "results.json", "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
log("written", out_dir / "results.json")
