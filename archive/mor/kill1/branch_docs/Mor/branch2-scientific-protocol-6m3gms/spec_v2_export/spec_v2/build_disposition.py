"""Map each of the 2,287 branch-2 checks (ledger) to its disposition and target check id in spec v2.
Usage: python3 -I build_disposition.py <ledger.csv>  -> disposition_2287.csv
"""
import sys, csv, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
def kw(t, pairs, default):
    tl = t.lower()
    for keys, target in pairs:
        if any(k in tl for k in keys): return target
    return default
STAT_BY_SOURCE = {"relations": "L3.2/L2.4", "lattice_path": "L3.9/L3.4", "abc_clock": "L3.2/L3.10",
                  "stage1_time": "L3.2", "structural_breaks": "L0.7", "generator": "L0.7 (uniformity question dropped)"}
def dispose(r):
    cat, src, txt, scope = r["קטגוריה"], r["מקור"], r["הבדיקה"], r["היקף"]
    note = " Scope was W328: rerun on S11 only." if scope.startswith("W328") else ""
    if cat == "V-SPACE":
        t = kw(txt, [(["mobius", "möbius", "mu("], "L1.4"), (["aut", "automorph"], "L1.5"), (["ehrhart", "volume"], "L1.6"),
                     (["colex", "lex", "bijection", "rank", "gap map", "incidence"], "L1.2"), (["lattice", "distributive", "meet", "join"], "L1.3")], "L1.1")
        return "KEEP: theorem/enumeration in layer 1 (not a data finding)", t
    if cat == "V-DATA":
        t = kw(txt, [(["duplicate", "repeat", "distinct"], "L2.2"), (["s_7", "s7", "stabil", "symmetr"], "L2.7")], "L2.1")
        return "RERUN on S11 as a fact" + note, t
    if cat == "DESC":  return "KEEP as description, no PASS" + note, ("L3.1" if "stage1_time" in src else "L2.9")
    if cat == "ARITH": return "KEEP as arithmetic appendix", "appendix-arith"
    if cat == "CATCH": return "KEEP in the single corrections register", "L5.4"
    if cat == "IMPL":  return "MOVE to CI (unit test, not a finding)", "L5.2"
    if cat == "TAUT":  return "MOVE to identity appendix with proof (N_viol = 0)", "L1.8"
    if cat == "SORT":  return "REPLACE: measure against exact counting marginals", "L2.4"
    if cat == "ENC":   return "REPLACE: encoding-free metrics", "L3.9"
    if cat == "REV":   return "RERUN chronologically on S11", "L3.4/L3.9"
    if cat == "STAT":
        t = next((v for k, v in STAT_BY_SOURCE.items() if k in src), "L2.4/L3.4")
        return "REPLACE probabilistic test by code-length decision (G6)", t
    if cat == "SAMPLE": return "REPLACE sampling by proof or full enumeration (G4)", kw(txt, [(["mobius", "möbius"], "L1.4")], "L1.7/L2.3")
    if cat == "POOL":  return "DROP: pooled across regimes; questions rerun inside regimes", "L4.4 -> L4.1/L2/L3"
    if cat in ("HARD", "BUG"): return "FIX code (no literal / non-empty test with failing mutant), then rerun", kw(txt, [(["e1"], "L2.2"), (["mu", "commut"], "L1.5")], "L5.2")
    if cat == "FALSE": return "DROP claim; record refutation in corrections register", "L5.4"
    return "UNMAPPED", "?"
out = csv.writer(open("disposition_2287.csv", "w", encoding="utf-8-sig", newline=""))
out.writerow(["#", "source", "old_id", "check", "old_scope", "old_category", "disposition", "spec_v2_target"])
cnt = collections.Counter()
for r in rows:
    dsp, tgt = dispose(r); cnt[dsp.split(":")[0].split(" ")[0]] += 1
    out.writerow([r["﻿#"] if "﻿#" in r else r["#"], r["מקור"], r["מזהה"], r["הבדיקה"], r["היקף"], r["קטגוריה"], dsp, tgt])
print("rows:", len(rows), dict(cnt)); assert "UNMAPPED" not in cnt
