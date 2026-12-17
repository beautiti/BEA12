# s01: reference-point checks of document_2 (layers: 1 Definition -> 2 Data -> 3 Identity -> 4 Structure)
# Input : outputs/s00_cells.tsv (lossless cell dump of jspreadsheet_3.xlsx made by s00) + the xlsx itself (independent re-read).
# Output: stdout (report), <outdir>/s01_results.json, <outdir>/s01_checklist.tsv
# Usage : python3 -I s01_checks.py <xlsx> <cells_tsv> <outdir>
# No probability model, no thresholds, no fitted parameters. Every number is computed from the raw file in this run.
import sys, csv, json, hashlib, datetime, itertools, zipfile
from math import comb, factorial
from collections import Counter, defaultdict

XLSX, TSV, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
RES = {}          # check_id -> dict
CHK = []          # checklist rows
def rec(cid, layer, refpoint, scope, value, verdict):
    RES[cid] = {"layer": layer, "reference_point": refpoint, "scope": scope, "value": value, "verdict": verdict}
    CHK.append((cid, layer, refpoint, scope, verdict))
    print(f"[{cid}] L{layer} | {refpoint} | scope={scope} | verdict={verdict}")
    print(f"    value = {json.dumps(value, ensure_ascii=False, default=str)}")

# ---------------------------------------------------------------- load raw cells
cells = defaultdict(dict)
for r in csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"):
    cells[int(r["row"])][r["col"]] = (r["type"], r["v"])
NROW = max(cells)
HDR = [cells[1][c][1] for c in "ABCDEFGHI"]
print("header_raw", HDR)

def parse_date(t, v):
    if t == "n":
        return datetime.date(1899, 12, 30) + datetime.timedelta(days=int(v)), "excel_serial"
    d, m, y = v.split("/")
    return datetime.date(int(y), int(m), int(d)), "dd/mm/yyyy"

ROWS = []   # in sheet order (row 2..NROW)
for i in range(2, NROW + 1):
    c = cells[i]
    dt, dfmt = parse_date(*c["B"])
    six_raw = [c[k][1] for k in "CDEFGH"]
    ROWS.append({"row": i, "id": int(c["A"][1]), "date": dt, "dfmt": dfmt,
                 "six_raw": six_raw, "six": [int(s) for s in six_raw],   # int('01') == 1 : leading-zero rule of document_2 item 1
                 "I_raw": c["I"][1], "I": int(c["I"][1]),
                 "types": tuple(c[k][0] for k in "ABCDEFGHI")})
# chronological index T: ascending date (sheet is newest-first)
CH = sorted(ROWS, key=lambda r: r["date"])

print("=" * 100)
print("LAYER 1 - DEFINITION")
print("=" * 100)
# D1.1 index vs timestamp unambiguity: row index <-> date strictly monotone (bijection)
dates_sheet = [r["date"] for r in ROWS]
viol = sum(1 for a, b in zip(dates_sheet, dates_sheet[1:]) if not a > b)
rec("D1.1", 1, "Well-definedness: row-index -> date is injective & order-reversing (index vs timestamp unambiguous)",
    "whole file", {"records": len(ROWS), "adjacent_pairs_not_strictly_decreasing": viol,
                   "distinct_dates": len(set(dates_sheet)), "first_date": str(CH[0]["date"]), "last_date": str(CH[-1]["date"])},
    "HOLDS" if viol == 0 and len(set(dates_sheet)) == len(ROWS) else "FAILS")

# D1.2 ID field: injectivity and encodings
ids = [r["id"] for r in CH]
id_inj = len(set(ids)) == len(ids)
steps = Counter(b - a for a, b in zip(ids, ids[1:]))
# encoding A: YYNN  (id//100 == year%100) ; encoding B: consecutive +1
encA = [r for r in CH if r["id"] // 100 == r["date"].year % 100]
encA_set = set(id(r) for r in encA)
# ordinal-in-year check for encoding A rows
ordA_bad = 0
by_year = defaultdict(list)
for r in CH:
    by_year[r["date"].year].append(r)
for y, lst in by_year.items():
    for k, r in enumerate(lst, 1):
        if id(r) in encA_set and r["id"] % 100 != k:
            ordA_bad += 1
seqB = [r for r in CH if id(r) not in encA_set]
seqB_ok = all(b["id"] - a["id"] == 1 for a, b in zip(seqB, seqB[1:]))
switch = None
for a, b in zip(CH, CH[1:]):
    if id(a) in encA_set and id(b) not in encA_set:
        switch = (a["row"], a["id"], str(a["date"]), b["row"], b["id"], str(b["date"]))
rec("D1.2", 1, "Well-definedness of ID field: injectivity and number of encodings (representation vs index)",
    "whole file", {"ids_injective": id_inj, "id_step_histogram_chronological": dict(sorted(steps.items())),
                   "rows_matching_YYNN(id//100==year%100)": len(encA), "YYNN_rows_whose_NN!=ordinal_in_year": ordA_bad,
                   "rows_not_YYNN": len(seqB), "non_YYNN_rows_consecutive_+1": seqB_ok,
                   "switch_last_YYNN_then_first_other(row,id,date,row,id,date)": switch},
    "HOLDS(two encodings, injective)" if id_inj else "FAILS(not injective)")

# D1.3 cell-type / representation regimes and leading-zero normalisation (document_2 item 1)
tsig = []
for r in ROWS:
    if not tsig or tsig[-1][0] != r["types"]:
        tsig.append([r["types"], r["row"], r["row"]])
    else:
        tsig[-1][2] = r["row"]
lz = Counter(); lz_cells = 0; rt_bad = 0
for r in ROWS:
    for j, s in enumerate(r["six_raw"] + [r["I_raw"]]):
        n = int(s)
        if s != str(n):
            lz_cells += 1; lz["CDEFGHI"[j]] += 1
            if s.lstrip("0") != str(n): rt_bad += 1
dfmt = Counter(r["dfmt"] for r in ROWS)
rec("D1.3", 1, "Encoding Phi of raw cells: type regimes; leading-zero normalisation int('0k')=k is a function and loses only the pad",
    "whole file", {"type_signature_runs(sheet rows)": [[list(a), b, c] for a, b, c in tsig],
                   "date_formats": dict(dfmt), "cells_with_explicit_leading_zero": lz_cells,
                   "leading_zero_cells_per_column": dict(sorted(lz.items())),
                   "cells_where_strip0_differs_from_int": rt_bad},
    "HOLDS" if rt_bad == 0 else "FAILS")

# ---- regime options (the folder declares no domain U; document_2: 'if missing compute all options')
# Option family: for every pair (M,K), the maximal contiguous run, ending at the latest record, of records that satisfy
#   six strictly increasing, 1<=x_i<=M, 1<=I<=K ; kept only if the run is tight (observed max six == M, observed max I == K).
def ok_row(r, M, K):
    x = r["six"]
    return all(a < b for a, b in zip(x, x[1:])) and x[0] >= 1 and x[-1] <= M and 1 <= r["I"] <= K
Ms = sorted({max(r["six"]) for r in ROWS}); Ks = sorted({r["I"] for r in ROWS})
OPTS = {}
for M in Ms:
    for K in Ks:
        run = []
        for r in reversed(CH):
            if ok_row(r, M, K): run.append(r)
            else: break
        run.reverse()
        if run and max(max(r["six"]) for r in run) == M and max(r["I"] for r in run) == K:
            OPTS[(M, K)] = run
opt_list = sorted(OPTS.items(), key=lambda kv: len(kv[1]))
print("regime options (M,K) -> length, first row/date, last row/date")
for (M, K), run in opt_list:
    print(f"   S(M={M},K={K}) n={len(run)} first=row{run[0]['row']}/{run[0]['date']} last=row{run[-1]['row']}/{run[-1]['date']}")
RES["REGIME_OPTIONS"] = {f"S({M},{K})": {"n": len(run), "first_row": run[0]["row"], "first_date": str(run[0]["date"]),
                                         "last_row": run[-1]["row"], "last_date": str(run[-1]["date"])} for (M, K), run in opt_list}
# primary block = the option whose size equals the count stated verbatim in document_2 ("1,749 records, 1,748 transitions");
# if no option matched, the script would stop (no other choice is made by this script).
DOC2_N = 1749
match = [k for k, run in opt_list if len(run) == DOC2_N]
print("options whose n equals document_2 count 1749:", match)
if len(match) != 1:
    print("STOP: primary block not uniquely identified"); sys.exit(2)
PM, PK = match[0]
P = OPTS[(PM, PK)]
L = PM - 6
print(f"primary block for detailed checks = option matching document_2 count S({PM},{PK}), n={len(P)}  (all options are also reported)")
RES["PRIMARY"] = {"M": PM, "K": PK, "n": len(P)}

# D1.4 SAT / refutation: Omega_def = {x in [1..M]^6 : x1<...<x6} vs empty and U=[1..M]^6, for every option M
sat = {}
for (M, K), run in opt_list:
    sat[f"S({M},{K})"] = {"|U|=M^6": M ** 6, "|Omega_def|=C(M,6)": comb(M, 6), "|U_I|=K": K,
                          "strict_cut": 0 < comb(M, 6) < M ** 6}
rec("D1.4", 1, "SAT/Refutation: empty != Omega_def != U (strict cut) for each declared-domain option", "all options",
    sat, "HOLDS" if all(v["strict_cut"] for v in sat.values()) else "FAILS")

# D1.5 colex rank (independent of M) / unrank: Phi^{-1} o Phi = id
def colex_rank(x):  # x strictly increasing, 1-based
    return sum(comb(v - 1, i + 1) for i, v in enumerate(x))
def colex_unrank(r, k=6):
    out = []
    for i in range(k, 0, -1):
        v = i - 1
        while comb(v + 1, i) <= r: v += 1
        r -= comb(v, i); out.append(v + 1)
    return out[::-1]
def lex_rank(x, M):
    r, prev = 0, 0
    for i, v in enumerate(x):
        for u in range(prev + 1, v):
            r += comb(M - u, 6 - i - 1)
        prev = v
    return r
N37 = comb(PM, 6)
seen = bytearray(N37); bad_rt = 0; bad_range = 0; cnt = 0; lexbad = 0
for k, c in enumerate(itertools.combinations(range(1, PM + 1), 6)):
    rk = colex_rank(c)
    if not (0 <= rk < N37): bad_range += 1; continue
    seen[rk] = 1; cnt += 1
    if list(c) != colex_unrank(rk): bad_rt += 1
    if lex_rank(c, PM) != k: lexbad += 1
surj = sum(seen)
obs_rt = sum(1 for r in P if colex_unrank(colex_rank(r["six"])) != r["six"])
rec("D1.5", 1, "Well-definedness & invertibility of the combinatorial ranking Phi (colex) on Omega_def; lex(M) checked as alternative",
    f"Omega_def(M={PM}) full enumeration + O=S({PM},{PK})",
    {"|Omega_def|": N37, "ranks_in_range": cnt, "distinct_ranks_hit(surjective onto [0,N))": surj, "out_of_range": bad_range,
     "unrank(rank(x))!=x on every x in Omega": bad_rt, "lex_rank!=lex_position on every x in Omega": lexbad,
     "unrank(rank(x))!=x on every record of block": obs_rt,
     "note": "colex rank sum C(x_i-1,i) uses no M; lex rank needs M (not declared in file)"},
    "HOLDS" if surj == N37 and bad_range == 0 and bad_rt == 0 and obs_rt == 0 and lexbad == 0 else "FAILS")

# D1.6 reparametrisation invariance x <-> slack s  (s0=x1-1, s_i=x_{i+1}-x_i-1, s6=M-x6)
def to_slack(x, M):
    return [x[0] - 1] + [x[i + 1] - x[i] - 1 for i in range(5)] + [M - x[5]]
def from_slack(s):
    out, cur = [], 0
    for i in range(6):
        cur += s[i] + 1; out.append(cur)
    return out
# count compositions of L into 7 nonnegative parts by DP (independent of the x-enumeration)
def count_comp(Lt, parts):
    dp = [1] * (Lt + 1)          # one part: exactly one way to reach each value (run2 bug: was [1]+[0]*Lt)
    for _ in range(parts - 1):
        nd = [0] * (Lt + 1); acc = 0
        for v in range(Lt + 1):
            acc += dp[v]; nd[v] = acc
        dp = nd
    return dp[Lt]
nsl = count_comp(L, 7)
inv_bad = sum(1 for r in P if from_slack(to_slack(r["six"], PM)) != r["six"])
img_x = {tuple(r["six"]) for r in P}
img_s_back = {tuple(from_slack(to_slack(list(x), PM))) for x in img_x}
rec("D1.6", 1, "Reparametrization invariance: |Omega| in x-form equals |Omega| in slack form; Im(O) identical after x->s->x",
    f"Omega(M={PM}) + block S({PM},{PK})",
    {"|Omega_x|=C(M,6)": comb(PM, 6), "|Omega_s| (DP count, 7 parts summing to L=M-6)": nsl, "L": L,
     "records_failing_x->s->x": inv_bad, "Im_x==Im_back": img_x == img_s_back},
    "HOLDS" if nsl == comb(PM, 6) and inv_bad == 0 and img_x == img_s_back else "FAILS")

print("=" * 100)
print("LAYER 2 - DATA")
print("=" * 100)
# D2.0 independent second read (openpyxl) vs XML dump: round-trip integrity of RAW read
try:
    import openpyxl
    wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=False)
    ws = wb[wb.sheetnames[0]]
    n_cmp = n_diff = 0; nrows2 = 0
    for i, row in enumerate(ws.iter_rows(min_row=1, max_col=9, values_only=True), 1):
        nrows2 += 1
        for j, v in enumerate(row):
            col = "ABCDEFGHI"[j]
            if col not in cells[i]: continue
            t, raw = cells[i][col]
            n_cmp += 1
            if t == "n":
                same = (v is not None) and (float(v) == float(raw) if not isinstance(v, datetime.datetime) else
                        (v.date() - datetime.date(1899, 12, 30)).days == int(raw))
            else:
                same = (str(v) == raw)
            if not same: n_diff += 1
    rec("D2.0", 2, "Lossless read of RAW: two independent parsers (stdlib XML vs openpyxl) agree cell-by-cell", "whole file",
        {"rows_xml": NROW, "rows_openpyxl": nrows2, "cells_compared": n_cmp, "cells_differing": n_diff},
        "HOLDS" if n_diff == 0 and nrows2 == NROW else "FAILS")
except Exception as e:
    rec("D2.0", 2, "Lossless read of RAW: two independent parsers", "whole file", {"error": repr(e)}, "NOT_RUN")

def block_data(run, M, K, tag):
    n = len(run)
    xs = [tuple(r["six"]) for r in run]
    full = [(tuple(r["six"]), r["I"]) for r in run]
    im = Counter(xs); imf = Counter(full)
    mult = Counter(im.values())
    outside = sum(1 for r in run if not ok_row(r, M, K))
    pos_min = [min(x[i] for x in xs) for i in range(6)]
    pos_max = [max(x[i] for x in xs) for i in range(6)]
    vals = Counter(v for x in xs for v in x)
    Ivals = Counter(r["I"] for r in run)
    return {"n=|T|": n, "|Im(O)| six-sets": len(im), "duplicates n-|Im|": n - len(im),
            "|Im| (six,I) records": len(imf), "duplicates (six,I)": n - len(imf),
            "multiplicity_histogram m(u)->#u": dict(sorted(mult.items())),
            "records_outside_Omega_valid": outside,
            "coverage |Im|/|Omega|": f"{len(im)}/{comb(M,6)}", "unobserved |Omega\\Im|": comb(M, 6) - len(im),
            "transitions (b=1 block)": n - 1,
            "per_position_min_obs": pos_min, "per_position_inf_axiomatic": [i + 1 for i in range(6)],
            "per_position_max_obs": pos_max, "per_position_sup_axiomatic": [M - 6 + i + 1 for i in range(6)],
            "value_support |Im(values)|": len(vals), "values_never_observed": [v for v in range(1, M + 1) if v not in vals],
            "I_support": sorted(Ivals), "I_values_never_observed_in_1..K": [v for v in range(1, K + 1) if v not in Ivals],
            "I_in_six_count": sum(1 for r in run if r["I"] in r["six"])}
rec("D2.1", 2, "Containment O ⊆ Omega_valid ⊆ U, counting |T|, |Im(O)|, multiplicity, coverage, observed vs axiomatic bounds",
    f"S({PM},{PK})", block_data(P, PM, PK, "P"), "HOLDS" if block_data(P, PM, PK, "P")["records_outside_Omega_valid"] == 0 else "FAILS")
allopt = {}
for (M, K), run in opt_list:
    b = block_data(run, M, K, "")
    allopt[f"S({M},{K})"] = {k: b[k] for k in ["n=|T|", "|Im(O)| six-sets", "duplicates n-|Im|", "duplicates (six,I)",
                                               "records_outside_Omega_valid", "coverage |Im|/|Omega|", "transitions (b=1 block)",
                                               "values_never_observed", "I_values_never_observed_in_1..K"]}
rec("D2.2", 2, "Same counts for every regime option (all options, since no domain is declared)", "all options", allopt, "COMPUTED")
# whole file containment w.r.t. its own observed envelope
whole_bad = [(r["row"], r["six"]) for r in ROWS if not all(a < b for a, b in zip(r["six"], r["six"][1:]))]
whole_rep = Counter(tuple(r["six"]) for r in ROWS)
rec("D2.3", 2, "Whole-file containment in 'strictly increasing six distinct integers'; whole-file |T|, |Im|",
    "whole file", {"n": len(ROWS), "rows_not_strictly_increasing(row,six)": whole_bad,
                   "|Im| six-sets": len(whole_rep), "duplicates": len(ROWS) - len(whole_rep),
                   "duplicated six-sets (set: count, rows)": [[list(k), v, [r["row"] for r in ROWS if tuple(r["six"]) == k]]
                                                              for k, v in whole_rep.items() if v > 1],
                   "observed_min": min(min(r["six"]) for r in ROWS), "observed_max": max(max(r["six"]) for r in ROWS),
                   "I_min": min(r["I"] for r in ROWS), "I_max": max(r["I"] for r in ROWS)},
    "HOLDS" if not whole_bad else f"FAILS({len(whole_bad)} row)")
# per-year observed envelope (regime-local support, no inference)
env = {}
for y, lst in sorted(by_year.items()):
    env[y] = {"n": len(lst), "six_min": min(min(r["six"]) for r in lst), "six_max": max(max(r["six"]) for r in lst),
              "I_min": min(r["I"] for r in lst), "I_max": max(r["I"] for r in lst)}
rec("D2.4", 2, "Observed extrema per calendar year (local vs global support)", "whole file by year", env, "COMPUTED")
# date gaps
gaps = Counter((b["date"] - a["date"]).days for a, b in zip(CH, CH[1:]))
gapsP = Counter((b["date"] - a["date"]).days for a, b in zip(P, P[1:]))
rec("D2.5", 2, "Index spacing: day-gap histogram between consecutive records", "whole file + primary block",
    {"whole": dict(sorted(gaps.items())), f"S({PM},{PK})": dict(sorted(gapsP.items()))}, "COMPUTED")

print("=" * 100)
print("LAYER 3 - IDENTITY")
print("=" * 100)
def resid_count(run, M):
    a = b = c = d = 0
    for r in run:
        x = r["six"]; s = to_slack(x, M)
        if min(s) < 0: NEG[0] += 1
        if sum(s) - (M - 6) != 0: a += 1
        g = [x[i + 1] - x[i] for i in range(5)]
        if sum(g) - (x[5] - x[0]) != 0: b += 1
        if any(x[i] - (i + 1 + sum(s[:i + 1])) != 0 for i in range(6)): c += 1
        if (sum(x) - sum(1 for v in x if v % 2)) % 2 != 0: d += 1
    return a, b, c, d
NEG = [0]
IDTYPE = "conservation/telescoping/reconstruction/parity are algebraic consequences of the slack definition: they hold for ANY integer 6-tuple (tautological on U); the data-dependent content is non-negativity of slacks (records_with_negative_slack)"
for (M, K), run in opt_list:
    NEG[0] = 0
    a, b, c, d = resid_count(run, M)
    rec(f"I3.1[S({M},{K})]", 3, "Zero residual: slack conservation sum s_i = M-6 ; telescoping sum g_i = x6-x1 ; x_i = i+sum_{j<=i} s_j ; parity sum x ≡ #odd (mod 2)",
        f"O=S({M},{K}) (finite-observational)", {"n": len(run), "conservation_counterexamples": a, "telescoping_counterexamples": b,
                                               "reconstruction_counterexamples": c, "parity_counterexamples": d,
                                               "records_with_negative_slack": NEG[0], "identity_type": IDTYPE},
        "HOLDS" if a == b == c == d == NEG[0] == 0 else "FAILS")
# whole file conservation using each row's own sup is undefined -> report with M = global max
gM = max(max(r["six"]) for r in ROWS)
NEG[0] = 0
a, b, c, d = resid_count(ROWS, gM)
rec("I3.2", 3, "Same identities on whole file with M = global observed max (cross-regime)", "whole file",
    {"M": gM, "conservation_counterexamples": a, "telescoping_counterexamples": b, "reconstruction_counterexamples": c,
     "parity_counterexamples": d, "records_with_negative_slack": NEG[0], "identity_type": IDTYPE},
    "HOLDS" if a == b == c == d == NEG[0] == 0 else "FAILS(non-negativity)")
# Vandermonde (universal, exact integer arithmetic for this M) + observed split counts
vd = {}
for a_ in range(0, PM + 1):
    vd[a_] = sum(comb(a_, k) * comb(PM - a_, 6 - k) for k in range(7)) - comb(PM, 6)
vd_bad = sum(1 for v in vd.values() if v != 0)
rec("I3.3", 3, "Vandermonde: sum_k C(a,k)C(M-a,6-k) - C(M,6) = 0 for every split a in 0..M (Omega-level, deductive/exact)",
    f"Omega(M={PM})", {"splits_checked": len(vd), "nonzero_residuals": vd_bad}, "HOLDS" if vd_bad == 0 else "FAILS")
# Mobius on Boolean lattice B_6: sum_{A<=C<=B} mu(A,C) zeta(C,B) = delta(A,B)
md_bad = 0
for A in range(64):
    for B in range(64):
        if A & ~B & 63: continue
        s = 0
        Cm = B & ~A
        sub = Cm
        while True:
            Cc = A | sub
            s += (-1) ** bin(Cc & ~A).count("1")
            if sub == 0: break
            sub = (sub - 1) & Cm
        if s != (1 if A == B else 0): md_bad += 1
rec("I3.4", 3, "Mobius inversion on B_6: mu*zeta = delta for all comparable pairs (A ⊆ B ⊆ [6])", "B_6 (universal, finite)",
    {"pairs_checked": 3 ** 6, "nonzero_residuals": md_bad}, "HOLDS" if md_bad == 0 else "FAILS")
# Data-level inclusion-exclusion (Mobius on Boolean lattice of [M]) : #records avoiding A = sum_{B ⊆ A} (-1)^|B| N_contain(B)
sets = [frozenset(r["six"]) for r in P]
Nc = Counter()
for s in sets:
    for k in range(0, 4):
        for B in itertools.combinations(sorted(s), k):
            Nc[B] += 1
ie_bad = ie_cnt = 0
for k in range(1, 4):
    for A in itertools.combinations(range(1, PM + 1), k):
        direct = sum(1 for s in sets if not (s & set(A)))
        ie = sum((-1) ** j * Nc.get(B, 0) for j in range(0, k + 1) for B in itertools.combinations(A, j))
        ie_cnt += 1
        if ie != direct: ie_bad += 1
rec("I3.5", 3, "Inclusion-exclusion (Mobius on Boolean lattice of values) on data: avoid(A) = sum_{B⊆A}(-1)^|B| contain(B), all |A|<=3",
    f"O=S({PM},{PK})", {"sets_A_checked": ie_cnt, "counterexamples": ie_bad}, "HOLDS" if ie_bad == 0 else "FAILS")

print("=" * 100)
print("LAYER 4 - STRUCTURE")
print("=" * 100)
# S4.1 Ehrhart / simplex: lattice points of L*Delta_6 = C(L+6,6) ; cube vs simplex ; faces of observed points
ehr = comb(L + 6, 6)
face = Counter(sum(1 for v in to_slack(r["six"], PM) if v > 0) - 1 for r in P)
zero_slack_pos = Counter(i for r in P for i, v in enumerate(to_slack(r["six"], PM)) if v == 0)
interior = sum(1 for r in P if all(v > 0 for v in to_slack(r["six"], PM)))
rec("S4.1", 4, "Geometry: Omega ≅ lattice points of simplex Delta_6(L); Ehrhart C(L+6,6); cube [0,L]^6 vs simplex volume 1/6!; face of each observed point",
    f"Omega(M={PM}) + O=S({PM},{PK})",
    {"L": L, "Ehrhart C(L+6,6)": ehr, "C(M,6)": comb(PM, 6), "equal": ehr == comb(PM, 6),
     "lattice points of cube {0..L}^6 (free, no coupling)": (L + 1) ** 6, "volume ratio simplex/cube": f"1/{factorial(6)}",
     "observed points strictly interior (all 7 slacks>0)": interior,
     "observed face dimension histogram (#positive slacks - 1 -> count)": dict(sorted(face.items())),
     "zero-slack count per slack coordinate s0..s6": [zero_slack_pos.get(i, 0) for i in range(7)]},
    "HOLDS" if ehr == comb(PM, 6) else "FAILS")

# S4.2 group actions and Lagrange / orbit-stabilizer
ImP = frozenset(frozenset(r["six"]) for r in P)
def stab_orbit(gens_iter, act):
    stab = 0; orbit = set(); G = 0
    for g in gens_iter:
        G += 1
        img = frozenset(act(g, u) for u in ImP)
        orbit.add(img)
        if img == ImP: stab += 1
    return G, stab, len(orbit)
# (a) reflection Z2: v -> M+1-v
G2, st2, orb2 = stab_orbit([0, 1], lambda g, u: u if g == 0 else frozenset(PM + 1 - v for v in u))
inter2 = len(ImP & frozenset(frozenset(PM + 1 - v for v in u) for u in ImP))
# (b) AGL(1,M) on Z_M (only a group of affine bijections when M prime); value v <-> v mod M
def isprime(n): return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))
agl = {}
if isprime(PM):
    elems = [(a_, b_) for a_ in range(1, PM) for b_ in range(PM)]
    def act_aff(g, u):
        a_, b_ = g
        return frozenset(((a_ * (v % PM) + b_) % PM) or PM for v in u)
    G, st, orb = stab_orbit(elems, act_aff)
    best = max(len(ImP & frozenset(act_aff(g, u) for u in ImP)) for g in elems if g != (1, 0))
    agl = {"|G|": G, "|Stab(Im O)|": st, "|Orbit(Im O)|": orb, "Lagrange |Stab| divides |G|": G % st == 0,
           "orbit-stabilizer |G|/|Stab| == |Orbit|": G // st == orb, "max |Im ∩ g·Im| over g != e": best}
# (c) S_7 permuting slack coordinates (maps Delta_6(L) onto itself)
perms = list(itertools.permutations(range(7)))
def act_perm(p, u):
    s = to_slack(sorted(u), PM)
    return frozenset(from_slack([s[p[i]] for i in range(7)]))
G7, st7, orb7 = stab_orbit(perms, act_perm)
rec("S4.2", 4, "Symmetry: stabilizer of Im(O) under Z2 reflection, AGL(1,M), S_7 on slacks; Lagrange & orbit-stabilizer",
    f"O=S({PM},{PK}), |Im|={len(ImP)}",
    {"Z2": {"|G|": G2, "|Stab|": st2, "|Orbit|": orb2, "|Im ∩ reflect(Im)|": inter2},
     f"AGL(1,{PM})": agl or "not a field (M not prime)",
     "S_7(slacks)": {"|G|": G7, "|Stab(Im O)|": st7, "|Orbit|": orb7, "Lagrange": G7 % st7 == 0,
                     "orbit-stabilizer": G7 // st7 == orb7}},
    "COMPUTED (trivial stabilizer)" if st2 == 1 and st7 == 1 and (not agl or agl["|Stab(Im O)|"] == 1) else "COMPUTED (non-trivial stabilizer)")

# S4.3 minimality of the constraint set C defining Omega_def = {x in Z^6: 1<=x1, x_i<x_{i+1}, x6<=M}
def count_chain(M, drop):
    # dp over positions, values 1..M; relation between i and i+1 is '<' unless dropped (then free)
    dp = [1] * (M + 1); dp[0] = 0
    for i in range(5):
        nd = [0] * (M + 1)
        pref = [0] * (M + 2)
        for v in range(1, M + 1): pref[v] = pref[v - 1] + dp[v]
        tot = pref[M]
        for v in range(1, M + 1):
            nd[v] = tot if drop == i else pref[v - 1]
        dp = nd
    return sum(dp)
base = count_chain(PM, None)
mins = {f"drop x{i+1}<x{i+2}": count_chain(PM, i) for i in range(5)}
rec("S4.3", 4, "Minimality/irreducibility: removing any single order constraint strictly enlarges Omega (bounds: removing gives infinite set in Z)",
    f"Omega(M={PM})", {"|Omega(C)|": base, **mins, "all_strictly_larger": all(v > base for v in mins.values()),
                       "drop 1<=x1 or x6<=M": "unbounded in Z^6 (infinite) - deductive"},
    "HOLDS" if all(v > base for v in mins.values()) and base == comb(PM, 6) else "FAILS")

# S4.4 Markov-m functional determinism (Myhill-Nerode style): classes, contradictory classes; within block vs across blocks
def markov(seq, m):
    nxt = defaultdict(set)
    for t in range(m, len(seq)):
        nxt[tuple(seq[t - m:t])].add(seq[t])
    return len(nxt), sum(1 for v in nxt.values() if len(v) > 1)
def markov_profile(seq, mmax):
    out = {}
    first_det = None
    for m in range(0, mmax + 1):
        cl, contra = markov(seq, m)
        out[m] = {"classes": cl, "contradictory": contra}
        if contra == 0 and first_det is None: first_det = m
    return out, first_det
feats = {"I": lambda r: r["I"], "six": lambda r: tuple(r["six"])}
for i in range(6): feats[f"x{i+1}"] = (lambda i: lambda r: r["six"][i])(i)
mk = {}
for name, f in feats.items():
    seqP = [f(r) for r in P]
    prof, m_star = markov_profile(seqP, 6)
    seqW = [f(r) for r in CH]
    profW, m_starW = markov_profile(seqW, 6)
    mk[name] = {"block": {"min_m_no_contradiction(<=6)": m_star,
                          "m*-1 contradictions": (prof[m_star - 1]["contradictory"] if m_star else None),
                          "profile": prof},
                "whole_file_cross_block": {"min_m_no_contradiction(<=6)": m_starW,
                                           "profile": profW}}
rec("S4.4", 4, "Markov-m transition function: #history classes, #contradictory classes (same window -> >1 continuation), minimal m and irreducibility m*-1",
    f"O=S({PM},{PK}) vs whole file (cross-block)", mk, "COMPUTED")

# S4.5 transition digraph (SCC) for I and for each x_i in the block, vs complete digraph with loops and vs isolated vertices
def scc_count(V, E):
    idx = {}; low = {}; st = []; on = set(); res = [0]; c = [0]
    adj = defaultdict(list)
    for a, b in E: adj[a].append(b)
    sys.setrecursionlimit(10000)
    def sc(v):
        idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
        for w in adj[v]:
            if w not in idx: sc(w); low[v] = min(low[v], low[w])
            elif w in on: low[v] = min(low[v], idx[w])
        if low[v] == idx[v]:
            while True:
                w = st.pop(); on.discard(w)
                if w == v: break
            res[0] += 1
    for v in V:
        if v not in idx: sc(v)
    return res[0]
dg = {}
for name in ["I"] + [f"x{i+1}" for i in range(6)]:
    seq = [feats[name](r) for r in P]
    V = sorted(set(seq)); E = set(zip(seq, seq[1:]))
    dg[name] = {"|V|": len(V), "|E| observed arcs": len(E), "|E| complete digraph with loops |V|^2": len(V) ** 2,
                "#SCC": scc_count(V, E), "missing arcs": len(V) ** 2 - len(E)}
rec("S4.5", 4, "Transition digraph: #SCC (1 = strongly connected) and arc coverage vs complete digraph K_|V| with loops",
    f"O=S({PM},{PK})", dg, "COMPUTED")

# S4.6 block-boundary preservation: windows that straddle the boundary between primary block and the preceding record
bidx = CH.index(P[0])
rec("S4.6", 4, "Block boundary: transitions inside block = n-1; the transition crossing into the block is excluded from block statistics",
    f"S({PM},{PK})", {"block_first_row": P[0]["row"], "previous_record_row": CH[bidx - 1]["row"] if bidx else None,
                      "previous_record (six,I)": [CH[bidx - 1]["six"], CH[bidx - 1]["I"]] if bidx else None,
                      "transitions_inside": len(P) - 1, "transitions_whole_file": len(CH) - 1},
    "HOLDS")

# S4.7 order under encodings: lex(M) order vs colex order on Im(O) - number of discordant pairs
imx = sorted(set(tuple(r["six"]) for r in P))
lexr = [lex_rank(x, PM) for x in imx]; colr = [colex_rank(x) for x in imx]
disc = 0
pairs = 0
for i in range(len(imx)):
    for j in range(i + 1, len(imx)):
        pairs += 1
        if (lexr[i] - lexr[j]) * (colr[i] - colr[j]) < 0: disc += 1
rec("S4.7", 4, "Order preservation under encodings: discordant pairs between lex(M) rank and colex rank on Im(O)",
    f"O=S({PM},{PK})", {"pairs": pairs, "discordant": disc, "concordant": pairs - disc}, "COMPUTED")

# S4.8 consecutive-record overlap |X_t ∩ X_{t+1}| and AllDifferent (local/global)
ov = Counter(len(set(a["six"]) & set(b["six"])) for a, b in zip(P, P[1:]))
loc = sum(1 for r in P if len(set(r["six"])) != 6)
rec("S4.8", 4, "Sequential: overlap histogram |X_t ∩ X_{t+1}|; AllDifferent local (within record) and global (across records)",
    f"O=S({PM},{PK})", {"overlap_hist": dict(sorted(ov.items())), "records_with_repeated_value": loc,
                        "global_repeated_six_sets": len(P) - len(set(tuple(r["six"]) for r in P))}, "COMPUTED")

# S4.9 forbidden/allowed words of length m+1 for the I sequence (alphabet observed in block)
words = {}
for m in range(0, 6):
    w = set(tuple(P[t + j]["I"] for j in range(m + 1)) for t in range(len(P) - m))
    words[m + 1] = {"observed_words": len(w), "possible K^(m+1)": PK ** (m + 1), "absent": PK ** (m + 1) - len(w)}
rec("S4.9", 4, "Allowed/absent words of length m+1 in I sequence (exact counts, no probability)", f"O=S({PM},{PK})", words, "COMPUTED")

# S4.10 lattice extremes: inclusion order on Im(O) inside the Boolean lattice B_M  (chain <-> antichain)
imsets = sorted({frozenset(r["six"]) for r in P}, key=sorted)
comparable = sum(1 for u, v in itertools.combinations(imsets, 2) if u <= v or v <= u)
sizes = Counter(len(u) for u in imsets)
rec("S4.10", 4, "Lattice extremes: Im(O) under inclusion inside free Boolean lattice B_M - comparable pairs (chain needs all, antichain none); rank sizes",
    f"O=S({PM},{PK})", {"|Im|": len(imsets), "pairs": len(imsets) * (len(imsets) - 1) // 2, "comparable_pairs": comparable,
                        "rank(level) sizes": dict(sizes), "|B_M| = 2^M": 2 ** PM, "level-6 size C(M,6)": comb(PM, 6)},
    "ANTICHAIN" if comparable == 0 else ("CHAIN" if comparable == len(imsets) * (len(imsets) - 1) // 2 else "NEITHER"))

# global vs local: which predicates hold on every option
gl = {}
for (M, K), run in opt_list:
    NEG[0] = 0
    a, b, c, d = resid_count(run, M)
    gl[f"S({M},{K})"] = {"conservation": a == 0, "nonneg_slacks": NEG[0] == 0, "strictly_increasing": all(ok_row(r, M, K) for r in run),
                         "six-set duplicates": len(run) - len(set(tuple(r["six"]) for r in run))}
rec("R5.1", 2, "Global vs regime-local: identities/containment evaluated on each option", "all options", gl, "COMPUTED")

json.dump({"input_sha256": hashlib.sha256(open(XLSX, "rb").read()).hexdigest(), "results": RES},
          open(f"{OUT}/s01_results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
with open(f"{OUT}/s01_checklist.tsv", "w", encoding="utf-8") as f:
    f.write("check_id\tlayer\treference_point\tscope\tverdict\tmark\n")
    for row in CHK:
        f.write("\t".join(map(str, row)) + "\t" + ("✅NRP" if row[4] != "NOT_RUN" else "⬜") + "\n")
print("checks_recorded", len(CHK))
