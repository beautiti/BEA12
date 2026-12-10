"""18: manifest: every code file in code/ paired with exactly one output in OUT (same numeric prefix), with SHA-256 of both.
Asserts #codes == #outputs. Output: 18_MANIFEST.json"""
import os, json, hashlib, glob
OUT = os.environ["OUT"]; CODE = os.path.dirname(os.path.abspath(__file__))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
codes = sorted(glob.glob(os.path.join(CODE, "[0-9][0-9]_*.py")))
outs = sorted(p for p in glob.glob(os.path.join(OUT, "[0-9][0-9]_*")) if not os.path.basename(p).startswith("18_"))
pairs = []
for c in codes:
    pre = os.path.basename(c)[:2]
    if pre == "18": continue
    o = [p for p in outs if os.path.basename(p)[:2] == pre]
    assert len(o) == 1, (c, o)
    pairs.append(dict(code=os.path.basename(c), code_sha256=sha(c), output=os.path.basename(o[0]), output_sha256=sha(o[0])))
assert len(pairs) == len(outs) == len(codes) - 1
pairs.append(dict(code="18_manifest.py", code_sha256=sha(os.path.join(CODE, "18_manifest.py")), output="18_MANIFEST.json", output_sha256="(this file)"))
data = os.path.join(CODE, "../../../R1/data/stage2_colex_formal.csv")
json.dump(dict(n_codes=len(codes), n_outputs=len(pairs), input_data=dict(file="R1/data/stage2_colex_formal.csv", sha256=sha(data)), pairs=pairs),
          open(os.path.join(OUT, "18_MANIFEST.json"), "w"), indent=1)
print("18 done", len(codes), len(pairs))
