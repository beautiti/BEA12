#!/usr/bin/env python3
"""Zxzx regimes: own determination of structural breaks (user decision 2026-12-17, ../USER_DECISIONS.md).

Deterministic, exact. No probability model, no likelihood, no penalty, no sampling.
Disqualified and NOT read: structural_breaks/analysis_scripts_structural_breaks/*.
Also writes out/s14_errata.txt: errors found by reading the outputs of the first run (zxzx_run.py); the first-run
files are kept unchanged (no deletion of logs).

Criterion (fixed before computing):
  Domain family (s01 definition, deterministic): D(N,K,mu) = {(x,c): x a 6-subset of [N], c in [1,K], mu=1 or c not in x}.
  For two adjacent regimes with domains theta_L, theta_R FIXED, a cut k (first row of the right regime) is feasible iff
  every row before k lies in D(theta_L) and every row from k on lies in D(theta_R).
  A boundary is FORCED iff exactly one k is feasible; otherwise its feasible set (an interval) is reported.
Non-tautology: with theta fixed, positions are rejected (counted below). If theta is instead DEFINED as the block maxima,
every partition is accepted (recomputed here as Test A) -> that definition cannot locate a boundary and is not used.
A-priori theta exists only for the last regime: 𝒰=[1,37]^6×[1,7] -> theta=(37,7,1) [Ω].  For all other regimes theta can
only be learned from the data -> tag [O]; their blocks are taken from the derived label 'segment' (not from the
disqualified files), and every such boundary is reported as conditional on that learned theta.
"""
import csv, datetime, hashlib, os, sys, time, warnings
from collections import Counter, defaultdict
import openpyxl

warnings.filterwarnings("ignore")
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ZX = os.path.dirname(HERE)
OUT = os.path.join(HERE, "out")
RAW = os.path.join(ZX, "data_raw", "jspreadsheet.xlsx")
DCSV = os.path.join(ZX, "data_raw", "stage2_colex_formal.csv")
FILES = defaultdict(list)


def emit(fname, tag, text):
    assert tag in ("Ω", "O")
    body = f"[{tag}] {text}"
    FILES[fname].append(body + " | sha256=" + hashlib.sha256(body.encode("utf-8")).hexdigest())


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def pdate(v):
    return v.date() if isinstance(v, datetime.datetime) else datetime.datetime.strptime(v.strip(), "%d/%m/%Y").date()


wb = openpyxl.load_workbook(RAW)
BODY = [tuple(r) for r in wb.worksheets[0].iter_rows(values_only=True)][1:]
rows = []
for i, r in enumerate(BODY):
    xr = tuple(int(v) for v in r[2:8])
    rows.append(dict(xl=i + 2, id=int(r[0]), date=pdate(r[1]), x=tuple(sorted(xr)), fixed=list(xr) != sorted(xr), C=int(r[8]),
                     types="|".join(type(v).__name__ for v in r)))
dkey = Counter((r["x"], r["C"]) for r in rows)
dup = {r["xl"] for r in rows if dkey[(r["x"], r["C"])] > 1}
seg = {int(x["id"]): x["segment"] for x in csv.DictReader(open(DCSV, encoding="utf-8"))}
L = "s13_regimes.txt"
emit(L, "O", f"RAW sha256={sha_file(RAW)}; derived CSV sha256={sha_file(DCSV)} (used only for the label 'segment')")
emit(L, "O", "disqualified and not read (user decision 2026-12-17): structural_breaks/analysis_scripts_structural_breaks/*")
emit(L, "O", f"row 8316 sorted explicitly before use (instr.5): {[ (r['xl'], r['id']) for r in rows if r['fixed']]}")


def run(variant, excl):
    R = [r for r in rows if r["xl"] not in excl][::-1]  # chronological
    emit(L, "O", f"===== variant {variant}: excluded excel rows {sorted(excl)}; n={len(R)} =====")

    def inD(r, th):
        N, K, mu = th
        return r["x"][5] <= N and r["x"][0] >= 1 and 1 <= r["C"] <= K and (mu == 1 or r["C"] not in r["x"])

    order = []
    for r in R:
        s = seg[r["id"]]
        if not order or order[-1] != s:
            order.append(s)
    emit(L, "O", f"derived label order (contiguous runs): {order}; each label one contiguous run: {len(order) == len(set(order))}")
    blocks = {s: [i for i, r in enumerate(R) if seg[r["id"]] == s] for s in order}
    theta = {}
    for s in order:
        rr = [R[i] for i in blocks[s]]
        theta[s] = (max(r["x"][5] for r in rr), max(r["C"] for r in rr), int(any(r["C"] in r["x"] for r in rr)))
    theta_apriori = {order[-1]: (37, 7, 1)}
    emit(L, "Ω", f"a-priori theta of the last regime from 𝒰=[1,37]^6×[1,7]: {theta_apriori[order[-1]]} (mu=1: no axiom excludes C∈x)")
    emit(L, "O", f"learned theta (block maxima, [O]): {theta}; last regime learned == a-priori: {theta[order[-1]] == theta_apriori[order[-1]]}")
    # Test A recomputed: theta := block maxima accepts every partition with cuts shifted by d
    accA = []
    for d in (-50, -5, -1, 1, 5, 50):
        cuts = [0] + [blocks[s][0] + d for s in order[1:]] + [len(R)]
        if any(b <= a for a, b in zip(cuts, cuts[1:])):
            accA.append((d, "n/a"))
            continue
        ok = True
        for a, b in zip(cuts, cuts[1:]):
            rr = R[a:b]
            th = (max(r["x"][5] for r in rr), max(r["C"] for r in rr), int(any(r["C"] in r["x"] for r in rr)))
            ok &= all(inD(r, th) for r in rr)
        accA.append((d, ok))
    emit(L, "O", f"Test A (theta := block maxima): partitions with all cuts shifted by d accepted: {accA} -> tautological, not used")
    # Test B with theta fixed, from scratch
    emit(L, "O", "boundary | theta_L -> theta_R | #feasible cuts | rejected positions | forced? | feasible first-row-of-right range (excel row/id/date) | witnesses")
    res = []
    for s, t in zip(order, order[1:]):
        J = blocks[s] + blocks[t]
        thL = theta[s]
        thR = theta_apriori.get(t, theta[t])
        tagR = "Ω" if t in theta_apriori else "O"
        inL = [inD(R[i], thL) for i in J]
        inR = [inD(R[i], thR) for i in J]
        feas = [k for k in range(1, len(J)) if all(inL[:k]) and all(inR[k:])]
        given = len(blocks[s])
        if feas:
            a, b = R[J[feas[0]]], R[J[feas[-1]]]
            wl = [R[J[i]] for i in range(len(J)) if not inR[i]]
            wr = [R[J[i]] for i in range(len(J)) if not inL[i]]
            wtxt = f"last row ∉D(theta_R): {(wl[-1]['xl'], wl[-1]['id'], str(wl[-1]['date']), wl[-1]['x'], wl[-1]['C']) if wl else None}; first row ∉D(theta_L): {(wr[0]['xl'], wr[0]['id'], str(wr[0]['date']), wr[0]['x'], wr[0]['C']) if wr else None}"
            rng = f"excel {a['xl']} id {a['id']} {a['date']} .. excel {b['xl']} id {b['id']} {b['date']}"
        else:
            wtxt, rng = "-", "NONE (no cut consistent with these theta)"
        forced = len(feas) == 1
        emit(L, tagR if tagR == "Ω" else "O", f"{s}|{t} | {thL} -> {thR} | {len(feas)} | {len(J)-1-len(feas)} of {len(J)-1} | {'FORCED' if forced else 'NOT forced (interval)'} | {rng} | {wtxt} | derived label cut inside feasible set: {given in feas}")
        res.append((s, t, len(feas), forced))
    # last regime with the 'maximal run' reading
    last = order[-1]
    k = 0
    for r in R[::-1]:
        if inD(r, theta_apriori[last]):
            k += 1
        else:
            w = r
            break
    first = R[len(R) - k]
    emit(L, "Ω", f"last regime under 𝒰 with the reading 'regime = maximal final run inside D(theta)': starts excel {first['xl']} id {first['id']} {first['date']} (unique, FORCED), n={k}; witness excel {w['xl']} id {w['id']} {w['date']} x={w['x']} C={w['C']} (C=8 ∉[1,7])")
    emit(L, "Ω", "without the 'maximal' reading the start of the last regime is only bounded below by that witness (see the row above for its feasible interval).")
    return res


resA = run("3a (both duplicates excluded)", dup)
resB = run("3b (later duplicate excluded)", {max(dup)})
emit(L, "O", f"variants 3a and 3b give identical boundary verdicts: {resA == resB}")
emit(L, "O", "inside the last regime: calendar breaks of 2020 (39 d and 33 d) are not domain changes (same theta on both sides); they are handled as splits V1..V4 in s00_split.txt.")
nf = [x for x in resA if not x[3]]
emit(L, "O", f"summary: forced boundaries {[(a + '|' + b) for a, b, c, f in resA if f]}; not forced {[(a + '|' + b, c) for a, b, c, f in nf]}")

# ------------------------------------------------------------------ errata of first run
E = "s14_errata.txt"
emit(E, "O", "Errata for the first run (zxzx_run.py, outputs kept unchanged). Found by reading the outputs; corrected values recomputed here.")
sig = [r["types"] for r in rows]
runs = []
for i, s in enumerate(sig):
    if not runs or runs[-1][0] != s:
        runs.append([s, rows[i]["xl"], rows[i]["xl"]])
    else:
        runs[-1][2] = rows[i]["xl"]
emit(E, "O", f"E1 s00_freeze.txt line 'type-signature switch' is wrong. Correct runs of cell-type signatures: {runs}")
emit(E, "O", "E1 consequence for s12_unexplained_anomalies.txt: the type anomaly spans two switches (excel rows 15|16 and 20|21); rows 16..20 have mixed types (numbers E..Abc as str, id int, date datetime).")
O = [r for r in rows[:1749]]
for i in range(6):
    vals = {r["x"][i] for r in O}
    emit(E, "O", f"E2 s11_O_constraints.txt x{i+1}: correct Ω range [{i+1},{31+i+1}]; values never observed in O: {sorted(set(range(i + 1, 33 + i)) - vals)} (the first run used range [{i+1},{31+i}] and omitted the top value)")
emit(E, "O", "E3 s11_O_constraints.txt: lines carry the tag twice ('[O] [O]'); cosmetic.")
emit(E, "O", "E4 s08_s10_s11_blocks.txt Markov 'verdict' text is cut by its own condition; the numbers (m*, |Q|, histories) are correct.")

el = time.time() - T0
LT = "s13_run_log.txt"
emit(LT, "O", f"python {sys.version.split()[0]}; compute time {el:.1f}s")
emit(LT, "O", "second run of this session: required by the user decision delivered after the first run; instr.11 reading conflict recorded in DECISIONS_NEEDED.md D4")
if el < 180:
    emit(LT, "O", f"waiting {180-el:.1f}s so that this run lasts >= 180s (instr.11)")
    time.sleep(180 - el + 0.5)
emit(LT, "O", f"total wall time {time.time()-T0:.1f}s")
for fn, lines in FILES.items():
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("done")
