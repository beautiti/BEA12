#!/usr/bin/env python3
"""Protocol stage 3: dynamics in time (the past and the clock together).
3.1 per day-difference h: structure of all pairs (d, d+h) against the same structure over all pairs (time-free)
3.2 per h and projection: deterministic consistency / conditional code of pi(d+h) given pi(d)
3.3 autonomous transition laws per h: affine over GF(p) (exact consistency) and AGL(1,37) actions (N = 37 only)
3.4 composition F_7 = F_4 o F_3 (only meaningful if F_3 and F_4 exist)
3.5 non-autonomous (skew product): pi(next) given (pi(prev), clock coordinate); affine laws per step type
3.6 hidden state: memory k on the event clock, same slot in previous weeks on the schedule clock
3.7 recurrence plot in day coordinates (diagnostic image only)
Usage: python3 -I t_stage3.py <S11|FULL> <stage01.json> <out.json> <plot.png>"""
import sys, os, collections, zlib, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t_lib import *

DS, S01, OUT, PNG = sys.argv[1:5]
data = load(DS); C = clocks(data); PRJ = projections(data); s01 = json.load(open(S01))
d = data["d"]; n = data["n"]; X = data["X"]; Abc = data["Abc"]; N = space_N(X); out = {}
P = lambda k, v: put(out, k, v)
def want(sec):
    s = os.environ.get("T_SECTIONS")
    return (not s) or sec in s.split(",")
B = membership(X, N).astype(np.float32)

# regimes of the space (FULL): pairs are compared only inside one regime
reg = np.zeros(n, dtype=np.int64)
if "S1_6_space_regimes" in s01:
    dates = [str(x) for x in data["dates"]]
    for r, sg in enumerate(s01["S1_6_space_regimes"]): reg[dates.index(sg["first_date"]):] = r
P("S3_dataset", DS); P("S3_space_regimes_used", int(reg.max()) + 1)

# ================= 3.1 all pairs by day difference =================
I, J = np.triu_indices(n, 1); same = reg[I] == reg[J]; I, J = I[same], J[same]
H = (d[J] - d[I]).astype(np.int64)
inter = np.einsum("ij,ij->i", B[I], B[J]).astype(np.int64)
abc_eq = (Abc[I] == Abc[J]).astype(np.int64)
metrics = {"johnson_intersection": (inter, 7), "abc_equal": (abc_eq, 2)}
if DS == "S11":
    MU = np.zeros_like(B); MU[:, :] = B[:, ::-1]                       # membership of mu(x) = 38 - x
    metrics["mu_intersection"] = (np.einsum("ij,ij->i", MU[I], B[J]).astype(np.int64), 7)
order = np.argsort(H, kind="stable"); Hs = H[order]; hs, starts = np.unique(Hs, return_index=True); ends = np.r_[starts[1:], len(Hs)]
r31 = {}; tried31 = 0
NREG = int(reg.max()) + 1; preg = reg[I][order]                       # regime of each pair (both records in it)
for mname, (vals, A_) in (metrics.items() if want("3.1") else []):
    vs = vals[order]; pool = np.bincount(vals, minlength=A_).astype(float)
    regpool = np.zeros((NREG, A_))
    np.add.at(regpool, (reg[I], vals), 1)
    nlr = -np.log2(np.where(regpool > 0, regpool / np.maximum(regpool.sum(1, keepdims=True), 1), 1.0))
    nl = nlr[0]
    best = None; gains = []
    for h, a, b in zip(hs.tolist(), starts.tolist(), ends.tolist()):
        seg = vs[a:b]; rg = preg[a:b]; cntr = np.zeros((NREG, A_), dtype=np.int64); np.add.at(cntr, (rg, seg), 1)
        cnt = cntr.sum(0)
        Lpool = float((cntr * nlr).sum()); Lemp = sum(L_free_counts(cntr[r_], A_) for r_ in range(NREG) if cntr[r_].sum()); g = Lpool - Lemp; tried31 += 1
        gains.append(g)
        if best is None or g > best[0]: best = (g, h, int(b - a), cnt.tolist())
    gains = np.array(gains)
    r31[mname] = dict(pooled_distribution=pool.astype(int).tolist(), differences_tested=len(hs),
                      best_h=best[1], best_h_pairs=best[2], best_h_counts=best[3], best_raw_gain_3dp=f3(best[0]),
                      best_raw_gain=best[0], differences_with_positive_raw_gain=int((gains > 0).sum()),
                      sum_of_positive_raw_gains_3dp=f3(float(gains[gains > 0].sum())))
    if mname == "johnson_intersection":
        sp = np.array([comb(6, k) * comb(N - 6, 6 - k) for k in range(7)], dtype=float); sp /= sp.sum()
        r31[mname]["content_reference_space_minus_pooled_bits_3dp"] = f3(float((pool * -np.log2(sp)).sum() - (pool * nl).sum()))
P("S3_1_pairs_total", int(len(H))); P("S3_1_by_difference", r31); P("S3_1_rules_tried", tried31)

# ================= 3.2 conditional code of pi(d+h) given pi(d), every h =================
r32 = {}; tried32 = 0
for pname, (v, A_) in (PRJ.items() if want("3.2") else []):
    v = v.astype(np.int64); vi = v[I][order]; vj = v[J][order]; best = None; pos = 0; conf = contra = 0
    for h, a, b in zip(hs.tolist(), starts.tolist(), ends.tolist()):
        if b - a < 2: continue
        ctx = vi[a:b]; tgt = vj[a:b]; tried32 += 1
        if NREG > 1:
            rg = preg[a:b]; Lc0, Le0 = code_lengths(tgt, rg, A_); g, Lr, Lb = rule_gain(tgt, ctx * NREG + rg, A_, base=min(Lc0, Le0))
        else: g, Lr, Lb = rule_gain(tgt, ctx, A_)
        uc, inv = np.unique(ctx, return_inverse=True); cnt = np.bincount(inv * A_ + tgt, minlength=len(uc) * A_).reshape(len(uc), A_)
        mg = cnt.sum(1); conf += int((cnt * (cnt - 1) // 2).sum()); contra += int(((mg * (mg - 1)) // 2).sum() - (cnt * (cnt - 1) // 2).sum())
        if g > 0: pos += 1
        if best is None or g > best[0]: best = (g, h, int(b - a))
    r32[pname] = dict(best_h=best[1], best_h_pairs=best[2], best_raw_gain_3dp=f3(best[0]), best_raw_gain=best[0],
                      differences_with_positive_raw_gain=pos, confirming_pairs_of_pairs=conf, contradicting_pairs_of_pairs=contra)
P("S3_2_by_projection", r32); P("S3_2_rules_tried", tried32)
if r32: P("S3_2_projections_with_zero_contradictions", [k for k, v in r32.items() if v["contradicting_pairs_of_pairs"] == 0])

# ================= 3.3 autonomous affine laws per h, exact =================
def gf2_inconsistent(Dm, Y):
    """rows: design bits (high part) and outputs (low part); returns mask of outputs with an inconsistent system"""
    k = Y.shape[1]; basis = {}; bad = 0
    for drow, yrow in zip(Dm.tolist(), Y.tolist()):
        r = (int("".join(map(str, drow)), 2) << k) | int("".join(map(str, yrow)), 2)
        while r:
            hb = r.bit_length() - 1
            if hb < k: bad |= r; break
            if hb in basis: r ^= basis[hb]
            else: basis[hb] = r; break
    return bad
def gfp_consistent_outputs(Dm, Y, p):
    r0 = rank_mod(Dm, p); return sum(1 for j in range(Y.shape[1]) if rank_mod(np.hstack([Dm, Y[:, j:j + 1]]), p) == r0)
r33 = {}
if DS == "S11" and want("3.3"):
    Xb = membership(X, N); Sg = np.array([gaps_S_N(x, N) for x in X])
    fam = {"b_GF2": (Xb, 2), "x_GF37": (X, 37), "S_GF2": (Sg, 2), "S_GF3": (Sg, 3), "S_GF5": (Sg, 5), "S_GF7": (Sg, 7)}
    for fname, (V, p) in fam.items():
        unknown = V.shape[1] + 1; tested = 0; hits = []
        for h, a, b in zip(hs.tolist(), starts.tolist(), ends.tolist()):
            if b - a < 2 * unknown: continue
            ii = I[order][a:b]; jj = J[order][a:b]
            Dm = np.hstack([V[ii] % p, np.ones((len(ii), 1), dtype=np.int64)]); Y = V[jj] % p; tested += 1
            if p == 2:
                bad = gf2_inconsistent(Dm, Y); ok = sum(1 for j in range(Y.shape[1]) if not (bad >> (Y.shape[1] - 1 - j)) & 1)
            else: ok = gfp_consistent_outputs(Dm, Y, p)
            if ok: hits.append(dict(h=h, pairs=int(b - a), consistent_outputs=ok))
        r33[fname] = dict(differences_tested=tested, unknowns_per_output=unknown, differences_with_a_consistent_output=len(hits), hits=hits[:50])
    # AGL(1,37) actions g(v) = a(v-1)+b mod 37 (+1), on selected differences; reference = pooled over all pairs for that g
    HSEL = sorted(set(range(1, 36)) | set(range(42, 365, 7)))
    sel = np.isin(H, HSEL); Is, Js, Hsel = I[sel], J[sel], H[sel]
    Bf = membership(X, N).astype(np.float32); best = None; triedg = 0; n_exact = 0
    hidx = {h: k for k, h in enumerate(HSEL)}; hk = np.array([hidx[h] for h in Hsel.tolist()])
    for a_ in range(1, 37):
        for b_ in range(37):
            perm = (a_ * np.arange(37) + b_) % 37                     # number v (index v-1) -> index perm[v-1]
            Bg = np.zeros_like(Bf); Bg[:, perm] = Bf
            full = (Bg @ Bf.T).astype(np.int64)
            pool = np.bincount(full[np.triu_indices(n, 1)], minlength=7).astype(float); pp = pool / pool.sum()
            nl = -np.log2(np.where(pp > 0, pp, 1.0))
            vals = full[Is, Js]; n_exact += int((vals == 6).sum())
            cnt = np.zeros((len(HSEL), 7), dtype=np.int64); np.add.at(cnt, (hk, vals), 1)
            for k, h in enumerate(HSEL):
                c = cnt[k]
                if c.sum() == 0: continue
                g = float((c * nl).sum()) - L_free_counts(c, 7); triedg += 1
                if best is None or g > best[0]: best = (g, a_, b_, h, c.tolist())
    r33["AGL_1_37_actions"] = dict(group_elements=36 * 37, differences=len(HSEL), rules_tried=triedg,
                                   pairs_with_exact_image=n_exact, best_raw_gain_3dp=f3(best[0]), best_raw_gain=best[0],
                                   best_a=best[1], best_b=best[2], best_h=best[3], best_counts=best[4])
P("S3_3_autonomous_laws", r33)

# ================= 3.4 composition =================
f3h = [x for fam_ in r33.values() if isinstance(fam_, dict) and "hits" in fam_ for x in fam_["hits"] if x["h"] in (3, 4)]
P("S3_4_composition", "not applicable: no consistent law for h = 3 or h = 4 was found in 3.3" if not f3h else f"laws found for h in (3,4): {f3h}")

# ================= 3.5 skew product and 3.6 hidden state (event steps) =================
slot = C["c3_slot"]; gap = C["gap_before"]; dd = C["c1_day"]
r35 = {}; tried35 = 0
PRJ35 = PRJ if want("3.5") else {}
def ctxs_for(v, A_):
    prev = np.r_[0, v[:-1]]; prev2 = np.r_[0, 0, v[:-2]]
    c = {"memory1": prev, "memory2": prev2 * A_ + prev}
    prev3 = np.r_[0, 0, 0, v[:-3]]; c["memory3"] = (prev3 * A_ + prev2) * A_ + prev
    prev4 = np.r_[0, 0, 0, 0, v[:-4]]; c["memory4"] = ((prev4 * A_ + prev3) * A_ + prev2) * A_ + prev
    c["memory1_x_slotpair"] = prev * 49 + np.r_[0, slot[:-1]] * 7 + slot
    c["memory1_x_gap"] = prev * 64 + np.minimum(gap, 63)
    c["memory1_x_slot"] = prev * 7 + slot
    for m in range(2, 15): c[f"memory1_x_daymod{m}"] = prev * m + dd % m
    # schedule clock: value at the same weekday one / two weeks earlier (A_ = absent)
    pos = {int(x): i for i, x in enumerate(d.tolist())}
    w1 = np.array([v[pos[x - 7]] if (x - 7) in pos else A_ for x in d.tolist()])
    w2 = np.array([v[pos[x - 14]] if (x - 14) in pos else A_ for x in d.tolist()])
    c["same_slot_week_minus1"] = w1; c["same_slot_weeks_minus1_2"] = w1 * (A_ + 1) + w2
    c["same_slot_week_minus1_x_slot"] = w1 * 7 + slot
    return c
warm = {"memory1": 1, "memory2": 2, "memory3": 3, "memory4": 4}
for pname, (v, A_) in PRJ35.items():
    v = v.astype(np.int64); res = {}
    if NREG > 1: Lc0, Le0 = code_lengths(v, reg, A_); base = min(Lc0, Le0)
    else: base = baseline(v, A_)
    for cname, ctx in ctxs_for(v, A_).items():
        ctx = np.asarray(ctx, dtype=np.int64); w = warm.get(cname, 1 if cname.startswith("memory1") else 0)
        if NREG > 1: ctx = ctx * NREG + reg
        g, Lr, Lb = rule_gain(v, ctx, A_, warm=w, base=base); tried35 += 1
        res[cname] = f3(g)
    bestc = max(res, key=lambda k: float(res[k]))
    r35[pname] = dict(best_context=bestc, best_raw_gain_3dp=res[bestc], best_raw_gain=float(res[bestc]),
                      memory1_raw_gain_3dp=res["memory1"], all_raw_gains_3dp=res)
P("S3_5_6_skew_and_hidden_state", r35); P("S3_5_6_rules_tried", tried35)
if DS == "S11" and want("3.5"):
    steps = {}
    sp = list(zip(slot[:-1].tolist(), slot[1:].tolist()))
    for key in sorted(set(sp), key=lambda k: -sp.count(k)):
        idx = np.array([t for t, k in enumerate(sp) if k == key])
        if len(idx) < 80: continue
        Xb = membership(X, N); Dm = np.hstack([Xb[idx], np.ones((len(idx), 1), dtype=np.int64)]); Y = Xb[idx + 1]
        bad = gf2_inconsistent(Dm, Y); okb = sum(1 for j in range(37) if not (bad >> (36 - j)) & 1)
        Dx = np.hstack([X[idx] % 37, np.ones((len(idx), 1), dtype=np.int64)]); okx = gfp_consistent_outputs(Dx, X[idx + 1] % 37, 37)
        steps[f"{SLOT_NAMES[key[0]]}->{SLOT_NAMES[key[1]]}"] = dict(steps=int(len(idx)), b_GF2_consistent_outputs=okb, x_GF37_consistent_outputs=okx)
    P("S3_5_affine_laws_per_step_type", steps)

# ================= 3.7 recurrence plot (diagnostic) =================
if DS == "S11" and want("3.7"):
    bins = 7; Wd = int(dd[-1]) // bins + 1
    img = np.full((Wd, Wd), 255, dtype=np.uint8)
    full = (B @ B.T).astype(np.int64); bi = dd // bins
    for i in range(n):
        np.minimum.at(img, (np.full(n, bi[i]), bi), (255 - full[i] * 42).astype(np.uint8))
    raw = b"".join(b"\x00" + img[r].tobytes() for r in range(Wd))
    def chunk(t, dat): return struct.pack(">I", len(dat)) + t + dat + struct.pack(">I", zlib.crc32(t + dat) & 0xffffffff)
    open(PNG, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", Wd, Wd, 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    P("S3_7_plot", dict(file=os.path.basename(PNG), pixels=Wd, days_per_pixel=bins, encoding="darker = more shared numbers (white: no pair)"))
save(OUT, out)
