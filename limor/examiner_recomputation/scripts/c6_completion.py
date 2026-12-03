#!/usr/bin/env python3
"""Closes the open checklist items of families F0-F9 (see CHECKLIST.md).
Usage: python3 -I c6_completion.py <xlsx> <segments.csv> <results_dir>"""
import sys, os, csv, datetime, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xcommon import *
from collections import Counter

xlsx, segcsv, res = sys.argv[1:4]
st = Store(os.path.join(res, "c6.json")); P = st.put
wb = openpyxl.load_workbook(xlsx, data_only=True)
raw = [r for r in list(wb.worksheets[0].iter_rows(values_only=True))[1:] if any(v is not None for v in r)]
rows, chron, s11, w328 = load(xlsx)

# ---------- F0.2 cell types per column ----------
cols = ["id", "date", "Q", "W", "E", "R", "T", "y", "Abc"]
P("F0.2_cell_types_per_column", {c: dict(Counter(type(r[j]).__name__ for r in raw)) for j, c in enumerate(cols)}, "EMP")
P("F0.2_row_type_patterns", {" ".join(k): v for k, v in Counter(tuple(type(v).__name__ for v in r[:9]) for r in raw).items()}, "EMP")

# ---------- F0.3 id sequence ----------
ids = sorted(as_int(r[0]) for r in raw)
jumps = [[a, b] for a, b in zip(ids, ids[1:]) if b != a + 1]
P("F0.3_id_min_max", [ids[0], ids[-1]], "EMP"); P("F0.3_id_jumps_count", len(jumps), "EMP"); P("F0.3_id_jumps", jumps, "EMP")
P("F0.3_ids_missing_inside_range", (ids[-1] - ids[0] + 1) - len(ids), "EMP")

# ---------- F0.8 row-by-row date proof ----------
# Assumption used (stated in report): within a block of consecutive ids, true dates strictly increase with id.
# Anchors = rows whose date is unambiguous: datetime cells, strings with first field > 12, strings with equal fields.
recs = []
for r in raw:
    rid = as_int(r[0]); v = r[1]
    if isinstance(v, (datetime.datetime, datetime.date)):
        recs.append(dict(id=rid, src=str(v), kind="cell", ddmm=v.date() if isinstance(v, datetime.datetime) else v, alt=None))
    else:
        s = str(v).strip(); a, b, y = map(int, s.split("/"))
        dd = datetime.date(y, b, a)
        try: alt = datetime.date(y, a, b)
        except ValueError: alt = None
        kind = "unambiguous" if (a > 12 or a == b) else "ambiguous"
        recs.append(dict(id=rid, src=s, kind=kind, ddmm=dd, alt=alt if kind == "ambiguous" else None))
recs.sort(key=lambda t: t["id"])
blocks = []; cur = [recs[0]]
for t in recs[1:]:
    if t["id"] == cur[-1]["id"] + 1: cur.append(t)
    else: blocks.append(cur); cur = [t]
blocks.append(cur)
decided = 0; undecided = []; amb_total = 0; amb_equal_fields = 0
for blk in blocks:
    anch = [i for i, t in enumerate(blk) if t["kind"] != "ambiguous"]
    for i, t in enumerate(blk):
        if t["kind"] != "ambiguous": continue
        amb_total += 1
        lo = max((j for j in anch if j < i), default=None); hi = min((j for j in anch if j > i), default=None)
        lo_d = blk[lo]["ddmm"] if lo is not None else datetime.date.min
        hi_d = blk[hi]["ddmm"] if hi is not None else datetime.date.max
        ok_dd = lo_d < t["ddmm"] < hi_d
        ok_alt = t["alt"] is not None and lo_d < t["alt"] < hi_d
        if ok_dd and not ok_alt: decided += 1
        else: undecided.append(dict(id=t["id"], src=t["src"], ddmm_ok=ok_dd, mmdd_ok=ok_alt))
P("F0.8_anchor_rows", sum(1 for t in recs if t["kind"] != "ambiguous"), "EMP")
P("F0.8_anchor_rows_equal_fields", sum(1 for t in recs if t["kind"] == "unambiguous" and int(t["src"].split("/")[0]) == int(t["src"].split("/")[1])), "EMP")
P("F0.8_ambiguous_rows", amb_total, "EMP")
P("F0.8_ambiguous_decided_ddmm_only", decided, "EMP")
P("F0.8_ambiguous_undecided", undecided, "EMP")
P("F0.8_anchor_sequence_strictly_increasing_within_blocks", all(
    all(blk[a]["ddmm"] < blk[b]["ddmm"] for a, b in zip([i for i, t in enumerate(blk) if t["kind"] != "ambiguous"], [i for i, t in enumerate(blk) if t["kind"] != "ambiguous"][1:]))
    for blk in blocks), "EMP")
P("F0.8_id_blocks", len(blocks), "EMP")

# ---------- F2.6-F2.8 whole-file encode/decode with segment parameters (CONDITIONAL on segments.csv) ----------
segs = [dict(seg=s["segment"], a=datetime.date.fromisoformat(s["start_date"]), b=datetime.date.fromisoformat(s["end_date"]), NA=int(s["N_A"]), K=int(s["K"])) for s in csv.DictReader(open(segcsv))]
def unrank_k(z, Kk):
    abc = z % Kk + 1; rem = z // Kk; xs = [0] * 6
    for k in range(6, 0, -1):
        c = k - 1
        while comb(c + 1, k) <= rem: c += 1
        xs[k - 1] = c + 1; rem -= comb(c, k)
    return xs, abc, rem
mz = mr = ma = mxg = mxs = 0; errrows = []; nrows = 0; rem_nonzero = 0
for r in rows:
    sg = [s for s in segs if s["a"] <= r["date"] <= s["b"]][0]; Kk = sg["K"]
    rk = colex(r["x"]); z = Kk * rk + r["abc"] - 1
    xd, ad, remd = unrank_k(z, Kk); rem_nonzero += (remd != 0)
    ez = abs(Kk * colex(xd) + ad - 1 - z); er = abs(colex(xd) - rk); ea = abs(ad - r["abc"])
    eg = max(abs(p - q) for p, q in zip(xd, r["x"])); es = max(abs(p - q) for p, q in zip(xd, sorted(r["x"])))
    mz, mr, ma, mxg, mxs = max(mz, ez), max(mr, er), max(ma, ea), max(mxg, eg), max(mxs, es); nrows += 1
    if ez or er or ea or eg or es: errrows.append(dict(id=r["id"], date=str(r["date"]), seg=sg["seg"], K=Kk, x=r["x"], Abc=r["abc"], z=z, decoded_x=xd, decoded_Abc=ad, err_x_given=eg, err_x_sorted=es))
P("F2.6_rows_encoded_decoded", nrows, "EMP")
P("F2.7_max_err_z", mz, "EMP"); P("F2.7_max_err_rank", mr, "EMP"); P("F2.7_max_err_Abc", ma, "EMP")
P("F2.8_max_err_x_vs_given", mxg, "EMP"); P("F2.8_max_err_x_vs_sorted", mxs, "EMP")
P("F2.8_rows_with_any_error", errrows, "EMP"); P("F2.6_unrank_remainder_nonzero", rem_nonzero, "EMP")

# ---------- F3.1 / F6.1 matrices ----------
P("F3.1_A_gap", A_GAP.tolist(), "DEF"); P("F3.1_b_gap", B_GAP.tolist(), "DEF"); P("F3.1_b_slack", B_SLACK.tolist(), "DEF")
P("F6.1_J_rev", np.fliplr(np.eye(6, dtype=int)).tolist(), "DEF"); P("F6.1_J_rev_7", np.fliplr(np.eye(7, dtype=int)).tolist(), "DEF")

# ---------- F3.4 per-row G and S for S11 ----------
X = np.array([r["x"] for r in s11], dtype=np.int64); A = np.array([r["abc"] for r in s11], dtype=np.int64)
G = G_np(X); S = S_np(X)
path = os.path.join(res, "S11_G_S_per_row.csv")
with open(path, "w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["idx", "date", "id", "Q", "W", "E", "R", "T", "y", "Abc"] + [f"g{j}" for j in range(1, 8)] + [f"s{j}" for j in range(1, 8)])
    for i, r in enumerate(s11): wr.writerow([i, str(r["date"]), r["id"]] + r["x"] + [r["abc"]] + G[i].tolist() + S[i].tolist())
P("F3.4_file", "results/S11_G_S_per_row.csv", "DEF"); P("F3.4_rows_written", len(s11), "EMP")
P("F3.4_file_sha256", hashlib.sha256(open(path, "rb").read()).hexdigest(), "EMP")
P("F3.4_first_row", dict(date=str(s11[0]["date"]), x=s11[0]["x"], G=G[0].tolist(), S=S[0].tolist()), "EMP")
P("F3.4_last_row", dict(date=str(s11[-1]["date"]), x=s11[-1]["x"], G=G[-1].tolist(), S=S[-1].tolist()), "EMP")
P("F3.4_G_column_min", G.min(0).tolist(), "EMP"); P("F3.4_S_column_min", S.min(0).tolist(), "EMP")
P("F3.4_G_column_max", G.max(0).tolist(), "EMP")

# ---------- F4.15 ratios as percentages ----------
n11 = len(s11)
src = json.load(open(os.path.join(res, "c1.json")))
deff = src["D_eff"]["value"]
P("F4.15_pct_nS11_over_D", fstr(Fr(100 * n11, ND)), "EMP"); P("F4.15_pct_nS11_over_D_50", d50(Fr(100 * n11, ND)), "EMP")
P("F4.15_pct_nS11_over_Deff", fstr(Fr(100 * n11, deff)), "EMP"); P("F4.15_pct_nS11_over_Deff_50", d50(Fr(100 * n11, deff)), "EMP")

# ---------- F5.6 first 10 Mobius disagreements (claimed formula) ----------
def ind(w): return w[0] >= 1 and w[5] <= N and all(w[i] < w[i + 1] for i in range(5))
def mob(x, y):
    el = [w for w in itertools.product(*[range(x[k], y[k] + 1) for k in range(6)]) if ind(w)]
    el.sort(key=sum); mu = {}
    for w in el: mu[w] = 1 if w == x else -sum(m for u, m in mu.items() if all(u[k] <= w[k] for k in range(6)))
    return mu[y]
bases = [(1, 2, 3, 4, 5, 6), (5, 6, 7, 8, 9, 10), (3, 4, 10, 11, 20, 21), (1, 4, 7, 10, 13, 16), (2, 17, 19, 21, 26, 31), (10, 11, 12, 20, 25, 30), (30, 31, 32, 33, 34, 35)]
dis = []
for x in bases:
    for d in itertools.product((0, 1, 2), repeat=6):
        y = tuple(x[k] + d[k] for k in range(6))
        if not ind(y): continue
        claim = (-1) ** sum(d) if all(t in (0, 1) for t in d) else 0
        if len(dis) < 10:
            m = mob(x, y)
            if m != claim:
                Sset = [k for k in range(6) if d[k] == 1]
                okc = all(t in (0, 1) for t in d) and all(ind(tuple(x[j] + (j == k) for j in range(6))) for k in Sset)
                dis.append(dict(x=list(x), y=list(y), mu_recursion=m, mu_claimed=claim, mu_corrected=((-1) ** len(Sset) if okc else 0)))
P("F5.6_first10_disagreements", dis, "ENUM")
P("F5.2_replacement_note", "T17(b) random sampling replaced by full proof (claim 14.1) covering all pairs", "DEF")

# ---------- F6.8 multiplication table by literal composition on all of D ----------
D = enum_delta()
def act(name, Xa, a):
    if name in ("mux", "mux*muK"): Xa = 38 - Xa[:, ::-1]
    if name in ("muK", "mux*muK"): a = 8 - a
    return Xa, a
names = ["id", "mux", "muK", "mux*muK"]
table = {}
for g in names:
    row = {}
    for h in names:
        found = []
        for cand in names:
            ok = True
            for a in range(1, 8):
                Xh, ah = act(h, D, np.full(len(D), a)); Xgh, agh = act(g, Xh, ah)
                Xc, ac = act(cand, D, np.full(len(D), a))
                if not (np.array_equal(Xgh, Xc) and np.array_equal(agh, ac)): ok = False; break
            if ok: found.append(cand)
        assert len(found) == 1
        row[h] = found[0]
    table[g] = row
P("F6.8_multiplication_table_g_after_h", table, "ENUM", "entry [g][h] = the unique element equal to g∘h on every state of D")
orders = {}
for g in names:
    k = 1; cur = g
    while cur != "id": cur = table[cur][g]; k += 1
    orders[g] = k
P("F6.8_element_orders", orders, "ENUM")

# ---------- F7.2 distinct ranks among distinct x in S11 ----------
dx = {tuple(r["x"]) for r in s11}
P("F7.2_distinct_x_in_S11", len(dx), "EMP"); P("F7.2_distinct_rank_among_them", len({colex(x) for x in dx}), "EMP")

# ---------- F8.3-F8.5 per segment minima and violations (CONDITIONAL on segments.csv) ----------
tab = []
for s in segs:
    rr = [r for r in rows if s["a"] <= r["date"] <= s["b"]]
    tab.append(dict(seg=s["seg"], min_six=min(min(r["x"]) for r in rr), max_six=max(max(r["x"]) for r in rr),
                    min_abc=min(r["abc"] for r in rr), max_abc=max(r["abc"] for r in rr),
                    rows_value_gt_NA=sum(1 for r in rr if max(r["x"]) > s["NA"]), rows_abc_gt_K=sum(1 for r in rr if r["abc"] > s["K"]),
                    rows_any_violation=sum(1 for r in rr if max(r["x"]) > s["NA"] or r["abc"] > s["K"]), rows_value_lt1=sum(1 for r in rr if min(r["x"]) < 1)))
P("F8.3-5_segment_min_max_violations", tab, "EMP")

# ---------- F8.11 parity by 1-based index, computed explicitly ----------
rk = [colex(r["x"]) for r in s11]; z = [7 * a + b - 1 for a, b in zip(rk, A.tolist())]
for nm, sel in [("parity1_even", [i for i in range(n11) if (i + 1) % 2 == 0]), ("parity1_odd", [i for i in range(n11) if (i + 1) % 2 == 1])]:
    zz = [z[i] for i in sel]
    P(f"tr_{nm}_n", len(sel), "EMP"); P(f"tr_{nm}_mean_z50", d50(mean(zz)), "EMP")
    P(f"tr_{nm}_std0_z50", d50(dsqrt(var(zz, 0))), "EMP"); P(f"tr_{nm}_std1_z50", d50(dsqrt(var(zz, 1))), "EMP")
    P(f"tr_{nm}_mean_rowsum50", d50(mean([int(X[i].sum()) for i in sel])), "EMP"); P(f"tr_{nm}_mean_rank50", d50(mean([rk[i] for i in sel])), "EMP")
    P(f"tr_{nm}_sumG_set", sorted({int(G[i].sum()) for i in sel}), "EMP"); P(f"tr_{nm}_sumS_set", sorted({int(S[i].sum()) for i in sel}), "EMP")

# ---------- F8.15 coordinate means over all of Delta (spec: theoretical means k*38/7) ----------
setm = []
for k in range(6):
    m = Fr(int(D[:, k].sum()), len(D)); setm.append(m)
    P(f"F8.15_Delta_mean_x{k+1}", fstr(m), "ENUM"); P(f"F8.15_Delta_mean_x{k+1}_50", d50(m), "ENUM")
    P(f"F8.15_equals_k*38/7_x{k+1}", m == Fr(38 * (k + 1), 7), "ENUM")
    emp = mean([r["x"][k] for r in s11]); diff = emp - m
    P(f"F8.15_S11_minus_Delta_mean_x{k+1}", fstr(diff), "EMP"); P(f"F8.15_S11_minus_Delta_mean_x{k+1}_50", d50(diff), "EMP")

# ---------- F9.3 float determinant as cross-check ----------
M7 = np.array([r["x"] + [r["abc"]] for r in s11[:7]], dtype=float)
fdet = float(np.linalg.det(M7))
exact = json.load(open(os.path.join(res, "c2.json")))["Xcoord_det_first7_exact"]["value"]
P("F9.3_det_float64", repr(fdet), "PROOF"); P("F9.3_abs_gap_float_vs_exact", repr(abs(fdet - exact)), "PROOF")
st.save()
