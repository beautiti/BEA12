#!/usr/bin/env python3
"""06: external checker.  Validates outputs/truth.json against
schema/schema.json and against the inputs/outputs themselves.  It does not read
TRUTH.md and does not trust any narrative: a new label, a missing id, or a
[מחושב] law without a resolvable computational source is rejected.
`--selftest` additionally feeds three corrupted copies (new label, missing
token, computed law without source) and requires each to be rejected.
Output: outputs/06_checker_report.txt ; exit code 0 only if accepted."""
import copy, csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
csv.field_size_limit(1 << 30)

def resolve(obj, loc):
    for seg in loc.split("/"):
        if seg.startswith("@"):
            k, v = seg[1:].split("=", 1)
            obj = next((e for e in obj if isinstance(e, dict) and str(e.get(k)) == v), None)
        elif seg.startswith("#"):
            obj = obj.get(seg[1:]) if isinstance(obj, dict) else None
        else:
            obj = obj.get(seg) if isinstance(obj, dict) else None
        if obj is None:
            return None
    return obj

def check(T, S, inv, curated):
    E = []
    D = S["closed_dictionaries"]
    def enum(item, field, dic):
        if item.get(field) not in D[dic]:
            E.append("R1 %s: %s=%r not in closed dictionary %s" % (item.get("id"), field, item.get(field), dic))
    def need(item, fields, kind):
        for f in fields:
            if f not in item or item[f] is None:
                E.append("missing field %s.%s in %s" % (kind, f, item.get("id")))
    for f in T.get("formulas", []):
        need(f, S["required_fields"]["formula"], "formula"); enum(f, "presence", "presence"); enum(f, "inclusion", "inclusion")
        if f.get("presence") == "לא נמצא" and f.get("inclusion") != "לא נכלל":
            E.append("R8 %s" % f["id"])
    for a in T.get("atoms", []):
        need(a, S["required_fields"]["atom"], "atom"); enum(a, "presence", "presence"); enum(a, "inclusion", "inclusion")
        if a.get("presence") == "לא נמצא" and a.get("inclusion") != "לא נכלל":
            E.append("R8 %s" % a["id"])
    for t in T.get("tokens", []):
        need(t, S["required_fields"]["token"], "token"); enum(t, "token_status", "token_status"); enum(t, "inclusion", "inclusion")
        if t.get("token_status") == "לא מסווג" and (t.get("inclusion") != "לא נכלל" or t.get("meaning_ids")):
            E.append("R7 %s" % t["id"])
        for m in t.get("meaning_ids", []):
            if m not in curated:
                E.append("R5 %s cites unknown meaning_id %s" % (t["id"], m))
    # R2 id sets
    for kind, ids in [("formulas", S["required_ids"]["formulas"]), ("atoms", [a["id"] for a in inv["atoms"]]), ("tokens", [t["id"] for t in inv["tokens"]])]:
        got = [x.get("id") for x in T.get(kind, [])]
        miss, extra = sorted(set(ids) - set(got)), sorted(set(got) - set(ids))
        if miss or extra or len(got) != len(set(got)):
            E.append("R2 %s: missing %s extra %s duplicates %d" % (kind, miss, extra, len(got) - len(set(got))))
    lids = {l.get("id") for l in T.get("laws", [])}
    for x in S["required_ids"]["laws_formal"]:
        if x not in lids:
            E.append("R2 law %s missing" % x)
    for l in T.get("laws", []):
        need(l, S["required_fields"]["law"], "law")
        for fld, dic in [("law_kind", "law_kind"), ("verification", "verification"), ("inclusion", "inclusion"), ("population_code", "population_code"), ("section", "section")]:
            enum(l, fld, dic)
        if l.get("law_kind") == "[מחושב]":
            cs = l.get("computational_source")
            if not cs or any(not cs.get(k) for k in S["required_fields"]["computational_source"]):
                E.append("R3 %s: computed law without computational_source" % l.get("id")); continue
            sp, op = os.path.join(ROOT, cs["script"]), os.path.join(ROOT, cs["output_file"])
            if not os.path.isfile(sp) or not os.path.isfile(op):
                E.append("R3 %s: script/output missing" % l["id"]); continue
            v = resolve(json.load(open(op)), cs["locator"])
            if v is None or json.dumps(v, sort_keys=True, default=str) != json.dumps(l.get("value"), sort_keys=True, default=str):
                E.append("R3 %s: locator %s does not resolve to the stated value" % (l["id"], cs["locator"]))
            if l.get("verification") != "אומת" and l.get("inclusion") == "נכלל":
                E.append("R6 %s" % l["id"])
        elif l.get("law_kind") in ("[נקבע]", "[הגדרה]"):
            fs = l.get("formal_source")
            if not fs or any(k not in fs for k in S["required_fields"]["formal_source"]):
                E.append("R4 %s: formal law without formal_source" % l.get("id"))
            else:
                fp = os.path.join(ROOT, "inputs", fs["file"])
                import gzip
                data = (gzip.open(fp) if fp.endswith(".gz") else open(fp, "rb")).read().decode("utf-8", "replace").split("\n")
                if not (1 <= fs["line"] <= len(data)) or fs["quote"] not in data[fs["line"] - 1]:
                    E.append("R4 %s: quote not found at %s:%s" % (l["id"], fs["file"], fs["line"]))
        if l.get("population_code") == "UNSTATED" and l.get("inclusion") == "נכלל":
            E.append("R6 %s: UNSTATED population included" % l["id"])
        if l.get("section") == "not_requested" and l.get("inclusion") == "נכלל":
            E.append("R9 %s" % l["id"])
        for m in l.get("meaning_ids", []) or []:
            if m not in curated:
                E.append("R5 %s cites unknown meaning_id %s" % (l["id"], m))
    return E

def main():
    S = json.load(open(os.path.join(ROOT, "schema", "schema.json")))
    T = json.load(open(os.path.join(ROOT, "outputs", "truth.json")))
    inv = json.load(open(os.path.join(ROOT, "outputs", "01_inventory.json")))
    curated = set()
    with open(os.path.join(ROOT, "inputs", "mapping", "duplicates", "raw", "curated_meanings.tsv"), newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["counted"] == "yes":
                curated.add(r["meaning_id"])
    E = check(T, S, inv, curated)
    rep = ["truth.json: %s (%d errors)" % ("ACCEPTED" if not E else "REJECTED", len(E))] + E
    rep.append("counts: formulas %d, atoms %d, tokens %d, laws %d (included %d)" % (len(T["formulas"]), len(T["atoms"]), len(T["tokens"]), len(T["laws"]), sum(l["inclusion"] == "נכלל" for l in T["laws"])))
    ok = not E
    if "--selftest" in sys.argv:
        bad1 = copy.deepcopy(T); bad1["laws"][0]["verification"] = "כמעט אומת"
        bad2 = copy.deepcopy(T); bad2["tokens"].pop()
        bad3 = copy.deepcopy(T); next(l for l in bad3["laws"] if l["law_kind"] == "[מחושב]").pop("computational_source")
        for name, b in [("new label", bad1), ("missing token", bad2), ("computed law without source", bad3)]:
            e = check(b, S, inv, curated)
            rep.append("selftest %-28s -> %s (%s)" % (name, "REJECTED" if e else "ACCEPTED (checker failure)", e[0] if e else ""))
            ok &= bool(e)
    open(os.path.join(ROOT, "outputs", "06_checker_report.txt"), "w").write("\n".join(rep) + "\n")
    print("\n".join(rep))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
