#!/usr/bin/env python3
"""Checker: every marked number must equal the JSON value it cites; no digit may appear outside a marker,
except inside test/metric labels (a digit glued to a Latin letter) and the definitional constants inside code spans.
Usage: python3 -I i3_check.py <results_dir> <marked.md>"""
import sys, os, re, json
R, md = sys.argv[1], open(sys.argv[2]).read()
J = {f: json.load(open(os.path.join(R, f))) for f in ["data.json", "metrics.json", "order.json", "selftest.json", "order2.json", "selftest2.json", "space.json", "selftest3.json", "rules.json", "structures.json"]}
sys.argv = [sys.argv[0], R, "/dev/null"]
def get(f, path):
    v = J[f]
    for p in path.split("."): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def show(v):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t) if not isinstance(t, int) else str(t) for t in v) + "]"
    return str(v)
errs = []; marks = re.findall(r"⟦([^|⟧]+)\|([^|⟧]+)\|([^⟧]*)⟧", md)
for f, path, shown in marks:
    try:
        if show(get(f, path)) != shown: errs.append(f"value mismatch {f}:{path}: report={shown!r}")
    except Exception as e: errs.append(f"unresolvable {f}:{path} ({e})")
rest = re.sub(r"⟦[^⟧]*⟧", " ", md)
CONST = {"0", "1", "2", "3", "6", "7", "31", "37"}
for ln in rest.split("\n"):
    for code in re.findall(r"`([^`]*)`", ln):
        for tok in re.findall(r"(?<![A-Za-z_\d])\d+", code):
            if tok not in CONST: errs.append(f"non-constant number in code span: {tok} in `{code}`")
    ln2 = re.sub(r"`[^`]*`", " ", ln)
    ln2 = re.sub(r"חקירה \d+", " ", ln2)                                  # references to investigations 1, 2, 3 (labels)
    for tok in re.findall(r"(?<![A-Za-z_\d.א-ת])\d+(?:[.,/]\d+)*", ln2):                # a digit glued to a letter is a label (A1, ג1)
        errs.append(f"number without source: {tok} | {ln2.strip()[:90]}")
print(f"marked numbers checked: {len(marks)}"); print(f"errors: {len(errs)}")
for e in errs: print("  ", e)
sys.exit(1 if errs else 0)
