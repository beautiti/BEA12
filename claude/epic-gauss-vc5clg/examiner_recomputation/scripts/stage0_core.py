#!/usr/bin/env python3
"""Stage 0 (model-free S11, date format) + core layer Delta. Exact integer / Fraction arithmetic only.
Usage: python3 -I stage0_core.py <jspreadsheet.xlsx>"""
import sys, datetime, itertools, json
from math import comb, factorial
from fractions import Fraction as Fr
from decimal import Decimal, getcontext, ROUND_DOWN
import numpy as np
import openpyxl

getcontext().prec = 120
def d50(fr):
    v = Decimal(fr.numerator) / Decimal(fr.denominator)
    return str(v.quantize(Decimal(1).scaleb(-50), rounding=ROUND_DOWN))

OUT = {}
def put(k, v): OUT[k] = v; print(f"{k} = {v}")

# ======================= STAGE 0 =======================
print("=" * 70, "\nSTAGE 0a: raw file and date format\n" + "=" * 70)
wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
ws = wb.worksheets[0]
allrows = list(ws.iter_rows(values_only=True))
header = allrows[0][:9]
put("header", [str(h).strip() for h in header])
raw = [r for r in allrows[1:] if any(v is not None for v in r)]
put("n_rows_total", len(raw))
trailing_nonempty = sum(1 for r in raw if any(v is not None for v in r[9:]))
put("rows_with_nonempty_trailing_cells", trailing_nonempty)

def as_int(v):
    if isinstance(v, bool): raise ValueError(v)
    if isinstance(v, int): return v
    if isinstance(v, float):
        if v != int(v): raise ValueError(v)
        return int(v)
    s = str(v).strip()
    if not s.lstrip("+-").isdigit(): raise ValueError(v)
    return int(s)

date_dt, date_str = [], []
for i, r in enumerate(raw):
    (date_dt if isinstance(r[1], (datetime.datetime, datetime.date)) else date_str).append(i)
put("date_cells_datetime", len(date_dt))
put("date_cells_string", len(date_str))
fmt_ok = 0; yr4 = 0; f1_gt12 = 0; f2_gt12 = 0; both_le12 = 0
parts = {}
for i in date_str:
    s = str(raw[i][1]).strip()
    p = s.split("/")
    ok = len(p) == 3 and all(t.isdigit() for t in p)
    if not ok: continue
    fmt_ok += 1
    a, b, y = map(int, p); parts[i] = (a, b, y)
    yr4 += (len(p[2]) == 4)
    f1_gt12 += a > 12; f2_gt12 += b > 12; both_le12 += (a <= 12 and b <= 12)
put("string_dates_matching_n/n/n", fmt_ok)
put("string_dates_with_4digit_year", yr4)
put("string_dates_first_field_gt12", f1_gt12)
put("string_dates_second_field_gt12", f2_gt12)
put("string_dates_both_fields_le12_(ambiguous_alone)", both_le12)

def mkdate(y, m, d):
    try: return datetime.date(y, m, d)
    except ValueError: return None
valid_ddmm = sum(1 for (a, b, y) in parts.values() if mkdate(y, b, a))
valid_mmdd = sum(1 for (a, b, y) in parts.values() if mkdate(y, a, b))
put("string_dates_valid_as_dd/mm/yyyy", valid_ddmm)
put("string_dates_valid_as_mm/dd/yyyy", valid_mmdd)

ids = [as_int(r[0]) for r in raw]
def build_dates(reading):
    ds = []
    for i, r in enumerate(raw):
        if i in parts:
            a, b, y = parts[i]
            ds.append(mkdate(y, b, a) if reading == "ddmm" else mkdate(y, a, b))
        else:
            v = r[1]; ds.append(v.date() if isinstance(v, datetime.datetime) else v)
    return ds
for reading in ("ddmm", "mmdd"):
    ds = build_dates(reading)
    order = sorted(range(len(raw)), key=lambda i: ids[i])
    inv = 0; undefined = 0
    for a_, b_ in zip(order, order[1:]):
        if ds[a_] is None or ds[b_] is None: undefined += 1; continue
        if not ds[a_] < ds[b_]: inv += 1
    put(f"id-consecutive pairs with non-increasing date [{reading}]", inv)
    put(f"id-consecutive pairs with an invalid date [{reading}]", undefined)
dates = build_dates("ddmm")
order = sorted(range(len(raw)), key=lambda i: ids[i])
breaks = [(ids[a_], str(dates[a_]), ids[b_], str(dates[b_])) for a_, b_ in zip(order, order[1:]) if not dates[a_] < dates[b_]]
put("ddmm_non_increasing_pairs_detail", breaks)
put("duplicate_ids", len(ids) - len(set(ids)))
put("duplicate_dates", len(dates) - len(set(dates)))

rows = []
for i, r in enumerate(raw):
    rows.append(dict(id=ids[i], date=dates[i], x=[as_int(v) for v in r[2:8]], abc=as_int(r[8])))
chron = sorted(rows, key=lambda r: (r["date"], r["id"]))
put("first_date", str(chron[0]["date"])); put("last_date", str(chron[-1]["date"]))

print("=" * 70, "\nSTAGE 0b: S11 defined without any model\n" + "=" * 70)
print("Definition: S11 = the maximal terminal run (in chronological order) of rows with Abc <= 7.")
last_gt7 = max(t for t, r in enumerate(chron) if r["abc"] > 7)
r = chron[last_gt7]
put("last_row_with_Abc_gt_7", dict(index=last_gt7, id=r["id"], date=str(r["date"]), x=r["x"], Abc=r["abc"]))
s11 = chron[last_gt7 + 1:]
put("S11_n", len(s11))
put("S11_first", dict(id=s11[0]["id"], date=str(s11[0]["date"])))
put("S11_last", dict(id=s11[-1]["id"], date=str(s11[-1]["date"])))
put("S11_max_Abc", max(r["abc"] for r in s11)); put("S11_min_Abc", min(r["abc"] for r in s11))
put("S11_max_of_six", max(max(r["x"]) for r in s11)); put("S11_min_of_six", min(min(r["x"]) for r in s11))
put("S11_Abc_values_observed", sorted({r["abc"] for r in s11}))
put("S11_rows_strictly_increasing", sum(1 for r in s11 if all(r["x"][k] < r["x"][k + 1] for k in range(5))))
put("S11_Abc_counts", {a: sum(1 for r in s11 if r["abc"] == a) for a in range(1, 8)})
seg_def = [r for r in chron if datetime.date(2011, 3, 5) <= r["date"] <= datetime.date(2026, 11, 7)]
put("S11_equals_rows_dated_2011-03-05..2026-11-07", [ (q["id"]) for q in seg_def] == [q["id"] for q in s11])

# ======================= CORE LAYER DELTA =======================
print("=" * 70, "\nCORE LAYER: Delta = {x in Z^6 : 1 <= x1 < ... < x6 <= 37}\n" + "=" * 70)
N = 37
it = itertools.chain.from_iterable(itertools.combinations(range(1, N + 1), 6))
D = np.fromiter(it, dtype=np.int64).reshape(-1, 6)
put("Delta_count_by_exhaustive_enumeration", len(D))
put("C(37,6)", comb(37, 6))
# every enumerated tuple satisfies the definition, and they are pairwise distinct
okdef = bool(((D[:, 0] >= 1) & (D[:, 5] <= N) & (np.diff(D, axis=1) >= 1).all(1)).all())
put("every_enumerated_tuple_satisfies_definition", okdef)
key = np.zeros(len(D), dtype=np.int64)
for k in range(6): key = key * 64 + D[:, k]
put("enumerated_tuples_pairwise_distinct", int(len(np.unique(key))) == len(D))
# independent count: compositions s in Z^7_{>=0} with sum 31 (slack map), counted by DP
ways = [1] + [0] * 31
for _ in range(7):
    new = [0] * 32
    for t in range(32): new[t] = sum(ways[: t + 1])
    ways = new
put("count_of_s_in_Z7_nonneg_sum_31_by_DP", ways[31])
S = np.column_stack([D[:, 0] - 1] + [D[:, k] - D[:, k - 1] - 1 for k in range(1, 6)] + [N - D[:, 5]])
put("slack_map: all s >= 0", bool((S >= 0).all())); put("slack_map: all sum(s)==31", bool((S.sum(1) == 31).all()))
skey = np.zeros(len(S), dtype=np.int64)
for k in range(7): skey = skey * 32 + S[:, k]
put("slack_map: injective on Delta", int(len(np.unique(skey))) == len(D))

print("--- geometry: P = {x in R^6 : x1>=1, x_{k+1}-x_k>=1 (k=1..5), x6<=37}")
# inequality rows a.x >= b
A = [[1, 0, 0, 0, 0, 0]] + [[(-1 if j == k else (1 if j == k + 1 else 0)) for j in range(6)] for k in range(5)] + [[0, 0, 0, 0, 0, -1]]
b = [1, 1, 1, 1, 1, 1, -37]
def solve(M, v):
    n = len(M); M = [[Fr(c) for c in row] + [Fr(vv)] for row, vv in zip(M, v)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]
V = []
for j in range(7):
    idx = [i for i in range(7) if i != j]
    v = solve([A[i] for i in idx], [b[i] for i in idx])
    slack_j = sum(Fr(A[j][c]) * v[c] for c in range(6)) - b[j]
    V.append(v)
    print(f"vertex V{j} (inequality {j} dropped) = {[str(c) for c in v]} ; slack of dropped inequality = {slack_j}")
put("all_vertices_integer", all(c.denominator == 1 for v in V for c in v))
Vint = [[int(c) for c in v] for v in V]
put("vertices", Vint)
put("all_vertices_in_Delta", all(v[0] >= 1 and v[5] <= N and all(v[k] < v[k + 1] for k in range(5)) for v in Vint))
def det_frac(M):
    M = [[Fr(c) for c in row] for row in M]; n = len(M); d = Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return Fr(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d
E = [[Vint[j][c] - Vint[0][c] for c in range(6)] for j in range(1, 7)]
dt = det_frac(E)
put("det(V1-V0,...,V6-V0)", str(dt))
put("affinely_independent_(det!=0)", dt != 0)
vol = abs(dt) / factorial(6)
put("Vol(P)_exact", str(vol)); put("Vol(P)_decimal_50_truncated", d50(vol))
put("31^6", 31 ** 6); put("Vol(P)==31^6/6!", vol == Fr(31 ** 6, 720))
# constructive barycentric check: x = sum_j (s_j/31) * V_j, where s is the slack vector, for EVERY x in Delta
# vertex V_j has slack 31*e_j ; verify on all of Delta exactly in integers: 31*x == S @ Vmat
Vmat = np.array(Vint, dtype=np.int64)  # 7x6 ; row j = V_j ; need slack of V_j equals 31 e_j
Sv = np.array([[v[0] - 1] + [v[k] - v[k - 1] - 1 for k in range(1, 6)] + [N - v[5]] for v in Vint])
put("slack_of_vertices_equals_31*identity", bool((Sv == 31 * np.eye(7, dtype=np.int64)).all()))
put("31*x == sum_j s_j(x) V_j for all x in Delta", bool((31 * D == S @ Vmat).all()))
print("--- bounds")
for k in range(6): put(f"Delta_x{k+1}_min_max", [int(D[:, k].min()), int(D[:, k].max())])
put("Delta_inside_cube_[1,37]^6", bool((D >= 1).all() and (D <= 37).all()))
put("Delta_inside_box_prod[k,31+k]", bool(all(((D[:, k] >= k + 1) & (D[:, k] <= 31 + k + 1)).all() for k in range(6))))
put("Delta_rowsum_min_max", [int(D.sum(1).min()), int(D.sum(1).max())])
put("lattice_points_of_box_prod[k,31+k] (=32^6)", 32 ** 6)

json.dump(OUT, open(sys.argv[2] if len(sys.argv) > 2 else "stage0_core.json", "w"), ensure_ascii=False, indent=1, default=str)
