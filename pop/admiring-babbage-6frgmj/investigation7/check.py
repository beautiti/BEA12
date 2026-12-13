#!/usr/bin/env python3
"""Checker: every marked number in the report must equal the value it cites in the JSON produced by the code
(marker: ⟦file§path§shown⟧, path components separated by §). No digit may appear outside a marker, except:
labels (a digit glued to a letter, or a word inside a code span that contains a Latin letter), references to
stages/parts ("שלב 2", "חלק ב"), and the definitional constants inside code spans.
Usage: python3 -I check.py <marked.md>   (markers are relative to investigation7/outputs)"""
import sys, os, re, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs"); md = open(sys.argv[1]).read()
cache = {}
def get(f, path):
    if f not in cache: cache[f] = json.load(open(os.path.join(R, f)))
    v = cache[f]
    for p in path.split("§"): v = v[int(p)] if isinstance(v, list) else v[p]
    return v
def show(v):
    if isinstance(v, bool): return "אמת" if v else "שקר"
    if isinstance(v, int): return f"{v:,}"
    if v is None: return "אין"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(show(t) if not isinstance(t, int) else str(t) for t in v) + "]"
    return str(v)
errs = []; marks = re.findall(r"⟦([^§⟧]+)§([^⟧]+)§([^⟧]*)⟧", md)
for f, path, shown in marks:
    try:
        if show(get(f, path)) != shown: errs.append(f"value mismatch {f}:{path}: report={shown!r} json={show(get(f, path))!r}")
    except Exception as e: errs.append(f"unresolvable {f}:{path} ({e!r})")
rest = re.sub(r"⟦[^⟧]*⟧", " ", md)
CONST = {"0", "1", "2", "3", "6", "7", "31", "37"}
for ln in rest.split("\n"):
    for code in re.findall(r"`([^`]*)`", ln):
        if re.search(r"[A-Za-z]", code): continue                                  # identifiers and labels
        if re.fullmatch(r"\d{1,2}\.\d{1,2}([–-]\d{1,2}\.\d{1,2})?", code.strip()): continue   # protocol section labels
        for tok in re.findall(r"\d+", code):
            if tok not in CONST: errs.append(f"non-constant number in code span: {tok} in `{code}`")
    ln2 = re.sub(r"`[^`]*`", " ", ln)
    ln2 = re.sub(r"^\s*\d+\. ", " ", ln2)                                                # list numbering
    ln2 = re.sub(r"(חקירה|שלב|שלבים|סבב|סעיף|חקירות) \d+(\.\d+)?(–\d+(\.\d+)?)?", " ", ln2)
    for tok in re.findall(r"(?<![A-Za-z_\d.א-ת])\d+(?:[.,/]\d+)*", ln2):
        errs.append(f"number without source: {tok} | {ln2.strip()[:100]}")
print(f"marked numbers checked: {len(marks)}"); print(f"errors: {len(errs)}")
for e in errs[:200]: print("  ", e)
sys.exit(1 if errs else 0)
