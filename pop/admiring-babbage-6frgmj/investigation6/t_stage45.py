#!/usr/bin/env python3
"""Protocol stages 4 and 5.
4.1 forbidden ordinal patterns (Bandt-Pompe; Amigo: deterministic maps leave forbidden patterns), on the event clock and
    on the schedule clock (same weekday, exactly 7 days apart)
4.2 forbidden words in projections, Rauzy graphs
5.1 AGL(1,37) actions on consecutive records, per step type (autonomous and slot-dependent); mu = (a,b) = (36,36)
5.2 cellular automata on the membership vector (radius 1..3, linear and circular neighbourhoods, with/without clock input)
Usage: python3 -I t_stage45.py <S11|FULL> <out.json>"""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *
from math import factorial

DS, OUT = sys.argv[1], sys.argv[2]
S01 = sys.argv[3] if len(sys.argv) > 3 else None
data = load(DS); C = clocks(data); PRJ = projections(data)
d = data["d"]; n = data["n"]; X = data["X"]; N = space_N(X); out = {}
P = lambda k, v: put(out, k, v)
P("S45_dataset", DS)
reg = np.zeros(n, dtype=np.int64)
if S01:
    s01 = json.load(open(S01))
    if "S1_6_space_regimes" in s01:
        dates_ = [str(x) for x in data["dates"]]
        for r_, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates_.index(sg["first_date"]):] = r_
NREG = int(reg.max()) + 1
def want(sec):
    s = os.environ.get("T_SECTIONS")
    return (not s) or sec in s.split(",")

def ordinal_patterns(series, k):
    s = np.asarray(series); w = np.lib.stride_tricks.sliding_window_view(s, k)
    ranks = np.argsort(np.argsort(w, axis=1, kind="stable"), axis=1, kind="stable")
    code = (ranks * (k ** np.arange(k))).sum(1)
    return code
def forbidden(series_list, k):
    codes = np.concatenate([ordinal_patterns(s, k) for s in series_list if len(s) >= k]) if any(len(s) >= k for s in series_list) else np.array([], dtype=np.int64)
    win = len(codes); seen = len(set(codes.tolist())); kf = factorial(k); miss = kf - seen
    forced = max(0, kf - win)
    gain = (win * lg(kf / (kf - miss)) - lcomb(kf, miss)) if 0 < miss < kf else 0.0
    return dict(windows=win, patterns=kf, observed=seen, missing=miss, forced_missing=forced,
                raw_gain_3dp=f3(gain), raw_gain=gain)
Z = np.array([colex(x) for x in X], dtype=np.int64); RK = X.sum(1) - 21 + np.arange(n) * 1e-6   # ties broken by time
def weekly_runs(vals):
    pos = {int(x): i for i, x in enumerate(d.tolist())}; runs = []; seenset = set()
    for i, x in enumerate(d.tolist()):
        if i in seenset or (x - 7) in pos: continue
        run = []; y = x
        while y in pos: run.append(vals[pos[y]]); seenset.add(pos[y]); y += 7
        runs.append(np.array(run))
    return runs
r41 = {}
for sname, series in [] if not want("4.1") else (("z_event_clock", [Z]), ("rank_event_clock", [RK]),
                      ("z_same_weekday_7_days", weekly_runs(Z)), ("rank_same_weekday_7_days", weekly_runs(RK))):
    r41[sname] = {f"k{k}": forbidden(series, k) for k in (3, 4, 5, 6)}
P("S4_1_ordinal_patterns", r41)

r42 = {}
for pname, (v, A_) in (PRJ.items() if want("4.2") else []):
    va = v.astype(np.int64); v = va.tolist(); res = {}
    if NREG > 1: Lc0, Le0 = code_lengths(va, reg, A_); base = min(Lc0, Le0)      # FULL: reference inside each space regime
    else: base = baseline(va, A_)
    for k in range(1, 12):
        if A_ ** k > 4 * n: break
        words = collections.Counter(tuple(v[i:i + k]) for i in range(n - k + 1)); win = n - k + 1
        miss = A_ ** k - len(words); forced = max(0, A_ ** k - win)
        edges = len(set(tuple(v[i:i + k + 1]) for i in range(n - k)))
        # a forbidden word w = (u, a) means symbol a never follows context u: the memory-(k-1) conditional code
        # exploits exactly this, against the time-free code of the same values (content-aware reference)
        if k >= 2:
            ctx = np.zeros(n, dtype=np.int64)
            for j in range(1, k): ctx = ctx * A_ + np.r_[[0] * j, va[:-j]]
            g = rule_gain(va, ctx * NREG + reg if NREG > 1 else ctx, A_, warm=k - 1, base=base)[0]
        else: g = 0.0
        res[f"k{k}"] = dict(possible=A_ ** k, observed=len(words), missing=miss, forced_missing=forced,
                            rauzy_vertices=len(words), rauzy_edges=edges, raw_gain_3dp=f3(g), raw_gain=g)
    if res: r42[pname] = res
P("S4_2_forbidden_words", r42)

if N == 37 and want("5.1"):
    # ================= 5.1 AGL(1,37) on consecutive records =================
    slot = C["c3_slot"]; sp = [f"{SLOT_NAMES[a]}->{SLOT_NAMES[b]}" for a, b in zip(slot[:-1].tolist(), slot[1:].tolist())]
    types = {"all_steps": np.arange(n - 1)}
    for key, c in collections.Counter(sp).items():
        if c >= 80: types[key] = np.array([t for t, k in enumerate(sp) if k == key])
    Bf = membership(X, N).astype(np.float32); res = {}; tried = 0; iu = np.triu_indices(n, 1)
    for a_ in range(1, 37):
        for b_ in range(37):
            perm = (a_ * np.arange(37) + b_) % 37; Bg = np.zeros_like(Bf); Bg[:, perm] = Bf
            full = (Bg @ Bf.T).astype(np.int64)
            pool = np.bincount(full[iu], minlength=7).astype(float); nl = -np.log2(np.where(pool > 0, pool / pool.sum(), 1.0))
            for tname, idx in types.items():
                vals = full[idx, idx + 1]; c = np.bincount(vals, minlength=7); tried += 1
                g = float((c * nl).sum()) - L_free_counts(c, 7)
                b = res.get(tname)
                if b is None or g > b["raw_gain"]: res[tname] = dict(steps=int(len(idx)), a=a_, b=b_, raw_gain=g, raw_gain_3dp=f3(g), counts=c.tolist(), exact_images=int(c[6]))
    P("S5_1_group_actions", res); P("S5_1_rules_tried", tried)
if N == 37 and want("5.2"):
    # ================= 5.2 cellular automata =================
    slot = C["c3_slot"]
    Bm = membership(X, N); tgt = Bm[1:].reshape(-1); base = baseline(tgt, 2); r52 = {}; tried52 = 0
    cell = np.tile(np.arange(N), n - 1); slot_next = np.repeat(slot[1:], N)
    for r in (1, 2, 3):
        for bnd in ("linear", "circular"):
            if bnd == "circular": pad = np.concatenate([Bm[:, -r:], Bm, Bm[:, :r]], 1)
            else: pad = np.concatenate([np.zeros((n, r), dtype=np.int64), Bm, np.zeros((n, r), dtype=np.int64)], 1)
            nb = sum(pad[:-1, j:j + N] << (2 * r - j) for j in range(2 * r + 1)).reshape(-1)
            for variant, ctx in (("autonomous", nb), ("with_next_slot", nb * 7 + slot_next), ("cell_dependent", nb * N + cell)):
                if variant == "cell_dependent" and r > 1: continue
                g, Lr, Lb = rule_gain(tgt, ctx, 2, base=base); tried52 += 1
                r52[f"r{r}_{bnd}_{variant}"] = dict(raw_gain_3dp=f3(g), raw_gain=g, contexts=int(len(np.unique(ctx))))
    P("S5_2_cellular_automata", r52); P("S5_2_rules_tried", tried52)
if N != 37:
    P("S5_note", "stage 5 is defined on the 37-number space (AGL(1,37), membership vector of length 37); for FULL it is applied through S11 and the 37-number segment only")
save(OUT, out)
