"""Spec items 3.1-3.7, 4.1-4.2, 5.1-5.2, 6.1-6.2, 7.1-7.3. Every function returns (result, rules_tried)."""
import itertools, math, collections, zlib, struct
import numpy as np
from math import comb, factorial
from s_lib import *

# ------------------------------------------------------------------ exact space distributions (ordered pairs of k-subsets of [N])
def space_intersection(N, k=6): return np.array([comb(k, j) * comb(N - k, k - j) for j in range(k + 1)], dtype=object)
def space_pair_stat(N, k, stat):
    """exact counts over all ordered pairs (x, y) of increasing k-tuples in 1..N of
    stat = 'L1' (sum |x_i - y_i|), 'meet' (rank of componentwise min), 'join' (rank of componentwise max)"""
    smax = k * (N - k) + 1 if stat != "L1" else k * (N - 1) + 1
    cnt = np.zeros((N + 1, N + 1, smax), dtype=np.int64)
    def f(x, y, j):
        if stat == "L1": return abs(x - y)
        if stat == "meet": return min(x, y) - j
        return max(x, y) - j
    for x in range(1, N + 1):
        for y in range(1, N + 1):
            cnt[x, y, f(x, y, 1)] += 1
    for j in range(2, k + 1):
        P = np.zeros_like(cnt)
        cs = np.cumsum(np.cumsum(cnt, axis=0), axis=1)                 # inclusive prefix over x and y
        P[1:, 1:, :] = cs[:-1, :-1, :]                                 # strictly smaller x and y
        new = np.zeros_like(cnt)
        for x in range(1, N + 1):
            for y in range(1, N + 1):
                sh = f(x, y, j)
                if sh < 0: continue
                if sh: new[x, y, sh:] += P[x, y, :-sh]
                else: new[x, y, :] += P[x, y, :]
        cnt = new
    return cnt.sum(axis=(0, 1))
def code_vs_space(cnt_rows, space_counts):
    """rows of observed counts against the exact space distribution: L_space - L_enumerative (bits), vectorised"""
    sp = np.array([float(c) for c in space_counts]); p = sp / sp.sum()
    with np.errstate(divide="ignore"): nl = np.where(p > 0, -np.log2(p), np.inf)
    A = len(sp); cnt_rows = np.atleast_2d(cnt_rows); m = cnt_rows.sum(1)
    Lsp = (cnt_rows * np.where(cnt_rows > 0, nl, 0)).sum(1)
    Lemp = LF(m + A - 1) - LF(np.full(len(m), A - 1)) - LF(m) + LF(m) - LF(cnt_rows).sum(1)
    return Lsp - Lemp

def all_pairs(d):
    n = len(d); I, J = np.triu_indices(n, 1); H = (d[J] - d[I]).astype(np.int64)
    o = np.argsort(H, kind="stable"); I, J, H = I[o], J[o], H[o]
    hs, st = np.unique(H, return_index=True); en = np.r_[st[1:], len(H)]
    return I, J, H, hs, st, en

# ------------------------------------------------------------------ 3.1
def i3_1(data):
    X, A, N = data["X"], data["Abc"], data["N"]; I, J, H, hs, st, en = all_pairs(data["d"]); B = membership(X, N)
    MU = B[:, ::-1]
    meas = {"intersection": ((B[I] * B[J]).sum(1), space_intersection(N)),
            "mu_intersection": ((MU[I] * B[J]).sum(1), space_intersection(N)),
            "lattice_distance": (np.abs(X[I] - X[J]).sum(1), space_pair_stat(N, 6, "L1")),
            "meet_rank": (np.minimum(X[I], X[J]).sum(1) - 21, space_pair_stat(N, 6, "meet")),
            "join_rank": (np.maximum(X[I], X[J]).sum(1) - 21, space_pair_stat(N, 6, "join")),
            "abc_equal": ((A[I] == A[J]).astype(np.int64), np.array([data["Amax"] - 1, 1], dtype=object))}
    out = {}; tried = 0
    for m, (vals, sp) in meas.items():
        K = len(sp); hidx = np.repeat(np.arange(len(hs)), en - st)
        cnt = np.zeros((len(hs), K), dtype=np.int64); np.add.at(cnt, (hidx, vals), 1)
        g = code_vs_space(cnt, sp); tried += len(hs); j = int(np.argmax(g))
        out[m] = dict(space_distribution=[int(c) for c in sp], differences=len(hs), best_h=int(hs[j]), best_h_pairs=int(en[j] - st[j]),
                      best_raw_gain=float(g[j]), best_raw_gain_3dp=f3(g[j]), differences_with_positive_raw_gain=int((g > 0).sum()),
                      min_raw_gain_3dp=f3(g.min()), median_raw_gain_3dp=f3(float(np.median(g))), raw_gain_by_h={str(int(h)): f3(x) for h, x in zip(hs, g)})
    return dict(pairs=int(len(H)), measures=out), tried

# ------------------------------------------------------------------ 3.2
def i3_2(data):
    P = projections(data); I, J, H, hs, st, en = all_pairs(data["d"]); out = {}; tried = 0
    for nm, (v, a) in P.items():
        vi, vj = v[I], v[J]; best = (-1e18, None, 0); conf = contra = 0; pos = 0
        for h, s, e in zip(hs.tolist(), st.tolist(), en.tolist()):
            if e - s < 2: continue
            c, t = vi[s:e], vj[s:e]; g = rule_gain(t, c, a); tried += 1
            key = c.astype(np.int64) * a + t if a < 10 ** 12 else None
            uc, ic = np.unique(c, return_inverse=True); mg = np.bincount(ic)
            if key is not None:
                uk, kc = np.unique(c * a + t, return_counts=True)
            else:
                uk, kc = np.unique(np.stack([c, t], 1), axis=0, return_counts=True)
            same = int((kc * (kc - 1) // 2).sum()); allp = int((mg * (mg - 1) // 2).sum()); conf += same; contra += allp - same
            if g > 0: pos += 1
            if g > best[0]: best = (g, h, e - s)
        out[nm] = dict(best_h=best[1], best_h_pairs=best[2], best_raw_gain=float(best[0]), best_raw_gain_3dp=f3(best[0]),
                       differences_with_positive_raw_gain=pos, confirming_pairs_of_pairs=conf, contradicting_pairs_of_pairs=contra)
    return dict(by_projection=out, projections_without_contradiction=[k for k, v in out.items() if v["contradicting_pairs_of_pairs"] == 0]), tried

# ------------------------------------------------------------------ 3.3
def gf2_bad_outputs(Dm, Y):
    k = Y.shape[1]; basis = {}; bad = 0
    Dw = [int("".join(map(str, r)), 2) for r in Dm.tolist()]; Yw = [int("".join(map(str, r)), 2) for r in Y.tolist()]
    for dr, yr in zip(Dw, Yw):
        r = (dr << k) | yr
        while r:
            hb = r.bit_length() - 1
            if hb < k: bad |= r; break
            if hb in basis: r ^= basis[hb]
            else: basis[hb] = r; break
    return [(bad >> (k - 1 - j)) & 1 == 1 for j in range(k)]
def i3_3a(data):
    X, N = data["X"], data["N"]; I, J, H, hs, st, en = all_pairs(data["d"]); B = membership(X, N); S = gaps(X, N)
    fams = {"b_GF2": (B, 2), "x_GF37": (X, 37), "S_GF2": (S, 2), "S_GF3": (S, 3), "S_GF5": (S, 5), "S_GF7": (S, 7)}
    out = {}; tried = 0
    for nm, (V, p) in fams.items():
        unk = V.shape[1] + 1; tested = 0; hits = []
        for h, s, e in zip(hs.tolist(), st.tolist(), en.tolist()):
            if e - s < 2 * unk: continue
            ii, jj = I[s:e], J[s:e]; Dm = np.hstack([V[ii] % p, np.ones((e - s, 1), dtype=np.int64)]); Y = V[jj] % p
            ok = [not b for b in gf2_bad_outputs(Dm, Y)] if p == 2 else consistent_outputs(Dm, Y, p)
            tested += 1; tried += 1
            if any(ok): hits.append(dict(h=h, pairs=e - s, consistent_outputs=int(sum(ok))))
        out[nm] = dict(differences_tested=tested, unknowns_per_output=unk, differences_with_a_consistent_output=len(hits), hits=hits)
    return out, tried
def agl_perm(a, b, N=37): return (a * np.arange(N) + b) % N
def i3_3b(data):
    X, N = data["X"], data["N"]; I, J, H, hs, st, en = all_pairs(data["d"]); B = membership(X, N).astype(np.float32)
    sp = space_intersection(N); hidx = np.repeat(np.arange(len(hs)), en - st); best = None; tried = 0; per_g = {}
    for a in range(1, N):
        for b in range(N):
            Bg = np.zeros_like(B); Bg[:, agl_perm(a, b, N)] = B
            full = np.rint(Bg @ B.T).astype(np.int64); vals = full[I, J]
            cnt = np.zeros((len(hs), 7), dtype=np.int64); np.add.at(cnt, (hidx, vals), 1)
            g = code_vs_space(cnt, sp); tried += len(hs); j = int(np.argmax(g))
            per_g[f"{a},{b}"] = dict(best_h=int(hs[j]), best_raw_gain_3dp=f3(g[j]), exact_images=int((vals == 6).sum()))
            if best is None or g[j] > best[0]: best = (float(g[j]), a, b, int(hs[j]), cnt[j].tolist())
    return dict(group_elements=(N - 1) * N, differences=len(hs), best_raw_gain=best[0], best_raw_gain_3dp=f3(best[0]),
                best_a=best[1], best_b=best[2], best_h=best[3], best_counts=best[4], by_element=per_g), tried
def lattice_law(xs, ys, N, op):
    """is there c (increasing 6-tuple in 1..N) with y = x join c (op='join') / y = x meet c (op='meet') for all pairs?"""
    k = xs.shape[1]; fixed = [None] * k; lo = [1] * k; hi = [N] * k; feasible_pairs = 0; ok = True
    for x, y in zip(xs.tolist(), ys.tolist()):
        good = True
        for i in range(k):
            if op == "join":
                if y[i] < x[i]: good = False
            else:
                if y[i] > x[i]: good = False
        if good: feasible_pairs += 1
        else: ok = False; continue
        for i in range(k):
            if op == "join":
                if y[i] > x[i]:
                    if fixed[i] is not None and fixed[i] != y[i]: ok = False
                    fixed[i] = y[i]
                else: hi[i] = min(hi[i], x[i])
            else:
                if y[i] < x[i]:
                    if fixed[i] is not None and fixed[i] != y[i]: ok = False
                    fixed[i] = y[i]
                else: lo[i] = max(lo[i], x[i])
    if ok:
        prev = 0
        for i in range(k):
            lo_i = max(lo[i], prev + 1, i + 1); hi_i = min(hi[i], N - (k - 1 - i))
            if fixed[i] is not None:
                if not (lo_i <= fixed[i] <= hi_i): ok = False; break
                prev = fixed[i]
            else:
                if lo_i > hi_i: ok = False; break
                prev = lo_i
    return ok, feasible_pairs
def i3_3c(data):
    X, N = data["X"], data["N"]; I, J, H, hs, st, en = all_pairs(data["d"]); out = {}; tried = 0
    for op in ("join", "meet"):
        laws = []; maxfeas = (0, None)
        for h, s, e in zip(hs.tolist(), st.tolist(), en.tolist()):
            ok, fp = lattice_law(X[I[s:e]], X[J[s:e]], N, op); tried += 1
            if ok: laws.append(dict(h=h, pairs=e - s))
            if fp / (e - s) > maxfeas[0]: maxfeas = (fp / (e - s), h)
        out[op] = dict(differences=len(hs), differences_with_a_law=len(laws), laws=laws, max_share_of_pairs_individually_compatible_6dp=f"{maxfeas[0]:.6f}", at_h=maxfeas[1])
    return out, tried
def i3_4(r3a, r3b, r3c):
    laws = {3: [], 4: [], 7: []}
    for fam, v in r3a.items():
        for hit in v["hits"]:
            if hit["h"] in laws: laws[hit["h"]].append(f"affine {fam}")
    for op, v in r3c.items():
        for L in v["laws"]:
            if L["h"] in laws: laws[L["h"]].append(f"lattice {op}")
    applicable = bool(laws[3]) and bool(laws[4])
    return dict(laws_found_at_h={str(k): v for k, v in laws.items()}, applicable=applicable,
                statement="not applicable: no consistent law for both h = 3 and h = 4" if not applicable else "laws exist for h = 3 and 4; composition must be checked"), 1

# ------------------------------------------------------------------ 3.5, 3.6
def i3_5(data):
    P = projections(data); C = clocks(data); d = data["d"]; span = int(C["C1"][-1]); n = data["n"]; out = {}; tried = 0
    for nm, (v, a) in P.items():
        base = baseline(v[1:], a); prev = v[:-1]; cur = v[1:]
        g_prev = base - min(code_lengths(cur, prev, a)); res = {"prev_only": g_prev}; tried += 1
        for cname, c in (("slot", C["C3_slot"][1:]), ("gap", np.minimum(C["gap"][1:], 10 ** 6))):
            res[cname] = base - min(code_lengths(cur, prev * (int(c.max()) + 1) + c, a)) if a < 10 ** 12 else base - min(code_lengths(cur, np.unique(np.stack([prev, c], 1), axis=0, return_inverse=True)[1].ravel(), a)); tried += 1
        bm = None
        for m in range(2, span // 2 + 1):
            c = d[1:] % m
            key = prev * m + c if a * m < 2 ** 62 else np.unique(np.stack([prev, c], 1), axis=0, return_inverse=True)[1].ravel()
            g = base - min(code_lengths(cur, key, a)); tried += 1
            if bm is None or g > bm[0]: bm = (g, m)
        res[f"day_mod{bm[1]}"] = bm[0]
        k = max(res, key=lambda q: res[q])
        out[nm] = dict(best_context=k, best_raw_gain=float(res[k]), best_raw_gain_3dp=f3(res[k]), prev_only_raw_gain_3dp=f3(g_prev),
                       best_over_prev_only_3dp=f3(res[k] - g_prev), all_3dp={q: f3(x) for q, x in res.items()})
    steps = {}
    X, N = data["X"], data["N"]; slot = C["C3_slot"]; B = membership(X, N)
    sp = [f"{SLOTS[a]}->{SLOTS[b]}" for a, b in zip(slot[:-1].tolist(), slot[1:].tolist())]
    for key in sorted(set(sp)):
        idx = np.array([t for t, k in enumerate(sp) if k == key])
        r = dict(steps=int(len(idx)))
        if len(idx) >= 2 * (N + 1):
            r["b_GF2_consistent_outputs"] = int(sum(not b for b in gf2_bad_outputs(np.hstack([B[idx], np.ones((len(idx), 1), dtype=np.int64)]), B[idx + 1])))
            tried += 1
        if N == 37 and len(idx) >= 14:
            r["x_GF37_consistent_outputs"] = int(sum(consistent_outputs(np.hstack([X[idx] % 37, np.ones((len(idx), 1), dtype=np.int64)]), X[idx + 1] % 37, 37)))
            tried += 1
        steps[key] = r
    return dict(by_projection=out, affine_laws_per_step_type=steps), tried
def i3_6(data):
    P = projections(data); C = clocks(data); d = data["d"]; n = data["n"]; out = {}; tried = 0
    pos = {int(x): i for i, x in enumerate(d.tolist())}
    Hc = np.bincount((d[None, :] - d[:, None])[np.triu_indices(n, 1)]); Hc[0] = 0; top = np.argsort(-Hc, kind="stable")[:4].tolist()
    for nm, (v, a) in P.items():
        base = baseline(v, a); res = {}
        def key_of(cols):
            M = np.stack(cols, 1); return np.unique(M, axis=0, return_inverse=True)[1].ravel()
        for k in range(1, 5):
            cols = [np.r_[[a] * j, v[:-j]] for j in range(1, k + 1)]
            res[f"C2_k{k}"] = base - min(code_lengths(v, key_of(cols), a, warm=0)); tried += 1
            cols = [np.array([v[pos[x - 7 * j]] if (x - 7 * j) in pos else a for x in d.tolist()]) for j in range(1, k + 1)]
            res[f"C3_k{k}"] = base - min(code_lengths(v, key_of(cols), a)); tried += 1
            cols = [np.array([v[pos[x - h]] if (x - h) in pos else a for x in d.tolist()]) for h in top[:k]]
            res[f"C1_k{k}"] = base - min(code_lengths(v, key_of(cols), a)); tried += 1
        kb = max(res, key=lambda q: res[q])
        out[nm] = dict(best=kb, best_raw_gain=float(res[kb]), best_raw_gain_3dp=f3(res[kb]), all_3dp={q: f3(x) for q, x in res.items()})
    return dict(C1_differences_used=top, by_projection=out), tried
def i3_7(data, png):
    d = data["d"]; X, N = data["X"], data["N"]; B = membership(X, N).astype(np.float32); bins = 7
    c1 = d - d[0]; Wd = int(c1[-1]) // bins + 1; img = np.full((Wd, Wd), 255, dtype=np.uint8); full = np.rint(B @ B.T).astype(np.int64); bi = c1 // bins
    for i in range(len(d)): np.minimum.at(img, (np.full(len(d), bi[i]), bi), (255 - full[i] * 42).astype(np.uint8))
    raw = b"".join(b"\x00" + img[r].tobytes() for r in range(Wd))
    def chunk(t, dat): return struct.pack(">I", len(dat)) + t + dat + struct.pack(">I", zlib.crc32(t + dat) & 0xffffffff)
    open(png, "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", Wd, Wd, 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    return dict(file=os.path.basename(png), pixels=Wd, days_per_pixel=bins, diagnostic_only=True), 1

# ------------------------------------------------------------------ 4.1, 4.2
def ordinal_codes(s, k):
    w = np.lib.stride_tricks.sliding_window_view(np.asarray(s, dtype=float), k)
    r = np.argsort(np.argsort(w, axis=1, kind="stable"), axis=1, kind="stable"); return (r * (k ** np.arange(k))).sum(1)
def i4_1(data):
    X = data["X"]; n = data["n"]; Z = np.array([colex(x) for x in X], dtype=float); RK = X.sum(1) - 21 + np.arange(n) * 1e-7
    out = {}; tried = 0
    for clk in ("C1", "C2"):                       # both clocks order the records identically
        for sn, s in (("z", Z), ("rank", RK)):
            for k in range(3, 7):
                codes = ordinal_codes(s, k); win = len(codes); kf = factorial(k); seen = len(set(codes.tolist())); miss = kf - seen
                forced = max(0, kf - win); g = (win * lg(kf / (kf - miss)) - lcomb(kf, miss)) if 0 < miss < kf else 0.0; tried += 1
                out[f"{clk}_{sn}_k{k}"] = dict(windows=win, patterns=kf, observed=seen, missing=miss, forced_missing=forced, raw_gain=float(g), raw_gain_3dp=f3(g))
    return out, tried
def i4_2(data):
    P = projections(data); n = data["n"]; out = {}; tried = 0
    for nm, (v, a) in P.items():
        vl = v.tolist(); res = {}; k = 1
        while a ** k <= n - k + 1:
            words = collections.Counter(tuple(vl[i:i + k]) for i in range(n - k + 1)); win = n - k + 1; poss = a ** k
            miss = poss - len(words); forced = max(0, poss - win); edges = len(set(tuple(vl[i:i + k + 1]) for i in range(n - k)))
            g = (win * lg(poss / (poss - miss)) - lcomb(poss, miss)) if 0 < miss < poss else 0.0; tried += 1
            res[f"k{k}"] = dict(possible=poss, observed=len(words), missing=miss, forced_missing=forced, rauzy_vertices=len(words), rauzy_edges=edges, raw_gain=float(g), raw_gain_3dp=f3(g))
            k += 1
        if res: out[nm] = res
    return out, tried

# ------------------------------------------------------------------ 5.1, 5.2
def i5_1(data):
    X, N = data["X"], data["N"]; C = clocks(data); n = data["n"]; B = membership(X, N).astype(np.float32); sp = space_intersection(N)
    slot = C["C3_slot"]; gap = C["gap"]
    types = {"all_steps": np.arange(n - 1)}
    for a_, b_ in sorted(set(zip(slot[:-1].tolist(), slot[1:].tolist()))):
        types[f"slots_{SLOTS[a_]}->{SLOTS[b_]}"] = np.array([t for t in range(n - 1) if slot[t] == a_ and slot[t + 1] == b_])
    for gv in sorted(set(gap[1:].tolist())): types[f"gap_{gv}"] = np.array([t for t in range(n - 1) if gap[t + 1] == gv])
    res = {}; tried = 0
    for a in range(1, N):
        for b in range(N):
            Bg = np.zeros_like(B); Bg[:, agl_perm(a, b, N)] = B; full = np.rint(Bg @ B.T).astype(np.int64)
            for tn, idx in types.items():
                vals = full[idx, idx + 1]; c = np.bincount(vals, minlength=7); g = float(code_vs_space(c, sp)[0]); tried += 1
                r = res.get(tn)
                if r is None or g > r["raw_gain"]: res[tn] = dict(steps=int(len(idx)), a=a, b=b, raw_gain=g, raw_gain_3dp=f3(g), counts=c.tolist(), exact_images=int(c[6]))
    return res, tried
def i5_2(data):
    X, N = data["X"], data["N"]; n = data["n"]; Bm = membership(X, N); tgt = Bm[1:].reshape(-1); base = baseline(tgt, 2); out = {}
    for r in (1, 2, 3):
        pad = np.concatenate([np.zeros((n, r), dtype=np.int64), Bm, np.zeros((n, r), dtype=np.int64)], 1)
        nb = sum(pad[:-1, j:j + N] << (2 * r - j) for j in range(2 * r + 1)).reshape(-1)
        g = rule_gain(tgt, nb, 2, base=base); out[f"r{r}"] = dict(raw_gain=float(g), raw_gain_3dp=f3(g), contexts=int(len(np.unique(nb))))
    return out, 3

# ------------------------------------------------------------------ 6.1 FCA (closed sets of time attributes, support >= 2)
def time_attributes(data):
    C = clocks(data); att = {}
    for s in range(7): att[f"slot={SLOTS[s]}"] = C["C3_slot"] == s
    for gv in sorted(set(C["gap"].tolist())): att[f"gap={gv}"] = C["gap"] == gv
    for m in range(2, 15):
        for r in range(m):
            att[f"day_mod{m}={r}"] = (C["C1"] % m) == r; att[f"index_mod{m}={r}"] = (C["C2"] % m) == r; att[f"week_mod{m}={r}"] = (C["C3_week"] % m) == r
    for y in sorted(set(C["year"].tolist())): att[f"year={y}"] = C["year"] == y
    for mo in range(1, 13): att[f"month={mo}"] = C["month"] == mo
    for dm in range(1, 32): att[f"day_of_month={dm}"] = C["dom"] == dm
    for dy in sorted(set(C["doy"].tolist())): att[f"day_of_year={dy}"] = C["doy"] == dy
    for i in range(8):
        for dg in range(10): att[f"digit{i+1}={dg}"] = C["digits"][:, i] == dg
    return {k: v for k, v in att.items() if v.any()}
def record_attributes(data):
    X, A, N = data["X"], data["Abc"], data["N"]; B = membership(X, N); att = {}
    for v in range(1, N + 1): att[f"{v} in x"] = B[:, v - 1] == 1; att[f"{v} not in x"] = B[:, v - 1] == 0
    for a in range(1, data["Amax"] + 1): att[f"Abc={a}"] = A == a
    return {k: v for k, v in att.items() if v.any()}
def bits(mask): return int("".join("1" if b else "0" for b in mask[::-1]), 2)
def closed_sets(attr_bits, n_objects, minsup=2, count_only=False, limit=None):
    """LCM (prefix-preserving closure extension, Uno-Kiyomi-Arimura 2004): every closed attribute set whose extent
    has at least minsup objects; yields (attribute index tuple, extent bitset)"""
    M = len(attr_bits); ALL = (1 << n_objects) - 1
    def closure(E): return tuple(i for i in range(M) if attr_bits[i] & E == E)
    root_E = ALL; root = closure(root_E); stack = [(root, root_E, -1)]; cnt = 0
    while stack:
        Pset, E, core = stack.pop(); cnt += 1
        if not count_only: yield Pset, E
        if limit and cnt >= limit: return
        Ps = set(Pset)
        for a in range(M - 1, core, -1):
            if a in Ps: continue
            E2 = E & attr_bits[a]
            if bin(E2).count("1") < minsup: continue
            P2 = closure(E2)
            if any(b < a and b not in Ps for b in P2): continue          # prefix-preservation test
            if any(b < a and b in Ps and b not in P2 for b in Pset): continue
            stack.append((P2, E2, a))
    if count_only: yield cnt, None
def i6_1_count(data):
    TA = time_attributes(data); tb = [bits(v) for v in TA.values()]
    (cnt, _), = list(closed_sets(tb, data["n"], count_only=True))
    return dict(time_attributes=len(TA), closed_sets_with_support_ge_2=cnt), 1
def i6_1(data):
    TA = time_attributes(data); RA = record_attributes(data); tn = list(TA); tb = [bits(TA[k]) for k in tn]
    rn = list(RA); rb = [bits(RA[k]) for k in rn]; freq = np.array([RA[k].mean() for k in rn]); cost = -np.log2(freq)
    impl = []; tried = 0; ncl = 0
    for Pset, E in closed_sets(tb, data["n"]):
        ncl += 1; sup = bin(E).count("1")
        for j, b in enumerate(rb):
            tried += 1
            if b & E == E: impl.append(dict(premise=[tn[i] for i in Pset], conclusion=rn[j], support=sup, raw_gain=float(sup * cost[j])))
    impl.sort(key=lambda r: -r["raw_gain"])
    for r in impl: r["raw_gain_3dp"] = f3(r["raw_gain"])
    return dict(time_attributes=len(tn), record_attributes=len(rn), closed_sets=ncl, exact_implications=len(impl), top=impl[:50],
                max_raw_gain=impl[0]["raw_gain"] if impl else 0.0, max_raw_gain_3dp=f3(impl[0]["raw_gain"]) if impl else "0.000"), tried

# ------------------------------------------------------------------ 6.2 Dilworth / Mirsky, linear extensions
def hopcroft_karp(adj, n):
    INF = 1 << 30; mu = [-1] * n; mv = [-1] * n
    from collections import deque
    def bfs():
        dist = [INF] * n; q = deque()
        for u in range(n):
            if mu[u] == -1: dist[u] = 0; q.append(u)
        found = False
        while q:
            u = q.popleft()
            for v in adj[u]:
                w = mv[v]
                if w == -1: found = True
                elif dist[w] == INF: dist[w] = dist[u] + 1; q.append(w)
        return found, dist
    res = 0
    while True:
        found, dist = bfs()
        if not found: break
        for u in range(n):
            if mu[u] != -1: continue
            stack = [(u, iter(adj[u]))]; path = []
            while stack:
                x, it = stack[-1]; adv = False
                for v in it:
                    w = mv[v]
                    if w == -1:
                        path = [s[0] for s in stack]; vs = [v]
                        # augment along the stack: reconstruct by walking back
                        cur_v = v
                        for node in reversed(path):
                            nxt = mu[node]; mu[node] = cur_v; mv[cur_v] = node; cur_v = nxt
                        res += 1; stack = []; adv = True; break
                    if dist[w] == dist[x] + 1: stack.append((w, iter(adj[w]))); adv = True; break
                if not adv and stack: dist[x] = INF; stack.pop()
    return res
def linear_extensions(pred):
    """exact number of linear extensions; pred[e] = bitmask of elements that must precede e"""
    W = len(pred); dp = np.zeros(1 << W, dtype=np.int64); dp[0] = 1
    pc = np.array([bin(s).count("1") for s in range(1 << W)])
    for L in range(W):
        S = np.nonzero((pc == L) & (dp > 0))[0]
        for e in range(W):
            ok = S[((S >> e) & 1 == 0) & ((S & pred[e]) == pred[e])]
            if len(ok): np.add.at(dp, ok | (1 << e), dp[ok])
    return int(dp[(1 << W) - 1])
def i6_2(data):
    X = data["X"]; n = data["n"]
    LE = np.all(X[:, None, :] <= X[None, :, :], axis=2); np.fill_diagonal(LE, False); REL = np.triu(LE, 1)
    h = np.ones(n, dtype=np.int64)
    for j in range(n):
        p = np.nonzero(REL[:, j])[0]
        if len(p): h[j] = h[p].max() + 1
    adj = [np.nonzero(REL[i])[0].tolist() for i in range(n)]; width = n - hopcroft_karp(adj, n)
    W = 16; wins = []; saved = 0.0; k_ext = 0
    for s in range(0, n - W + 1, W):
        idx = list(range(s, s + W)); pred = []
        for e in range(W):
            m = 0
            for f in range(W):
                if f != e and np.all(X[idx[f]] <= X[idx[e]]) and not np.array_equal(X[idx[f]], X[idx[e]]): m |= 1 << f
            pred.append(m)
        e_cnt = linear_extensions(pred)
        is_ext = all(not (pred[a] >> b) & 1 for a in range(W) for b in range(a + 1, W))   # no later record below an earlier one
        wins.append(dict(start=s, linear_extensions=e_cnt, time_order_is_extension=is_ext))
        if is_ext: saved += lg(factorial(W)) - lg(e_cnt); k_ext += 1
    nw = len(wins); gain = saved - (lg(nw + 1) + lcomb(nw, k_ext))
    return dict(comparable_pairs=int(REL.sum()), height=int(h.max()), width=int(width), height_times_width_ge_n=bool(h.max() * width >= n),
                window_size=W, windows=nw, windows_where_time_order_is_extension=k_ext, raw_gain=float(gain), raw_gain_3dp=f3(gain), window_results=wins), 1 + nw

# ------------------------------------------------------------------ 7.1-7.3
def i7_1(data):
    X, N = data["X"], data["N"]; C = clocks(data); w = C["C3_week"]; slot = C["C3_slot"]; B = membership(X, N); sp = space_intersection(N)
    n = data["n"]; groups = collections.defaultdict(list)
    for i in range(n):
        for j in range(i + 1, n):
            if w[j] - w[i] > 1: break
            kind = "same_week" if w[j] == w[i] else "adjacent_weeks"
            groups[f"{kind}:{SLOTS[slot[i]]}-{SLOTS[slot[j]]}"].append(int((B[i] * B[j]).sum()))
            groups[f"{kind}:all"].append(int((B[i] * B[j]).sum()))
    out = {}
    for k, vals in sorted(groups.items()):
        c = np.bincount(np.array(vals), minlength=7); g = float(code_vs_space(c, sp)[0])
        out[k] = dict(pairs=len(vals), counts=c.tolist(), raw_gain=g, raw_gain_3dp=f3(g))
    return out, len(out)
def i7_2(data):
    X, N = data["X"], data["N"]; C = clocks(data); w = C["C3_week"]; slot = C["C3_slot"]; n = data["n"]; B = membership(X, N)
    wk = collections.defaultdict(list)
    for i, wi in enumerate(w.tolist()): wk[wi].append(i)
    multi = [g for g in wk.values() if len(g) >= 2]
    disj = sum(1 for g in multi if all((B[a] * B[b]).sum() == 0 for a, b in itertools.combinations(g, 2)))
    def first_repeat(idx):
        seen = set()
        for t, i in enumerate(idx, 1):
            ps = set(itertools.combinations(X[i].tolist(), 2))
            if seen & ps: return t
            seen |= ps
        return None
    per_slot = {}
    for s in range(7):
        idx = [i for i in range(n) if slot[i] == s]
        if idx: per_slot[SLOTS[s]] = dict(records=len(idx), first_prefix_with_repeated_pair=first_repeat(idx))
    jb = (N * ((N - 1) // 5)) // 6
    return dict(weeks_with_two_or_more_records=len(multi), weeks_pairwise_disjoint=disj, first_prefix_with_repeated_pair=first_repeat(list(range(n))),
                johnson_bound_pair_packing=jb, per_slot=per_slot), len(wk) + 7 + 1
def kk_min_shadow(m, k, t):
    res = 0; kk = k; rem = m
    while rem > 0 and kk >= 1:
        a = kk
        while comb(a + 1, kk) <= rem: a += 1
        rem -= comb(a, kk); res += comb(a, kk - (k - t)) if kk - (k - t) >= 0 else 0; kk -= 1
    return res
def schonheim(v, k, t): return 1 if t == 0 else -(-v * schonheim(v - 1, k - 1, t - 1) // k)
def i7_3(data):
    X, N = data["X"], data["N"]; n = data["n"]; out = {}; tried = 0
    for t in (2, 3, 4, 5):
        seen = set(); first = None; sh = []; kk = []; mx = []
        for m, x in enumerate(X.tolist(), 1):
            seen.update(itertools.combinations(x, t)); sh.append(len(seen)); kk.append(kk_min_shadow(m, 6, t)); mx.append(min(comb(N, t), m * comb(6, t))); tried += 1
            if first is None and len(seen) == comb(N, t): first = m
        out[f"t{t}"] = dict(t_subsets=comb(N, t), schonheim_lower_bound=schonheim(N, 6, t), first_prefix_covering_all=first, shadow=sh, kruskal_katona_minimum=kk, maximum=mx)
    return out, tried
