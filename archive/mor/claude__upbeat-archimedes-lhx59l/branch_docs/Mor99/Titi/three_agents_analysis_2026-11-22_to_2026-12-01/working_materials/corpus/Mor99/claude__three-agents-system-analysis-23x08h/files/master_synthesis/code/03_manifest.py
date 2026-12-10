# 03_manifest.py - unified provenance manifest: SHA-256 of every file in the repository (except .git), its role (code / output / report /
# config / log / data), its folder, plus library versions and seeds used anywhere in the work. Output: master_synthesis/out/03_MANIFEST.json
import os, hashlib, json, platform, re, sys
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
def role(p):
    e = os.path.splitext(p)[1]
    if e == ".py": return "code"
    if p.endswith("LOG.md"): return "log"
    if e in (".md", ".html", ".pdf"): return "report"
    if "config" in os.path.basename(p): return "config"
    if e in (".json", ".csv", ".txt", ".npz", ".sha256"): return "output/data"
    return "other"
files = []
for r, ds, fs in os.walk(ROOT):
    ds[:] = [d for d in ds if d not in (".git", "__pycache__")]
    for f in sorted(fs):
        p = os.path.join(r, f); rel = os.path.relpath(p, ROOT)
        if rel.startswith("master_synthesis/out/03_MANIFEST"): continue
        b = open(p, "rb").read(); files.append(dict(path=rel, folder=rel.split("/")[0], role=role(rel), bytes=len(b), sha256=hashlib.sha256(b).hexdigest()))
vers = dict(python=platform.python_version(), numpy=np.__version__)
for mod in ("scipy", "cdd"):
    try: m = __import__(mod); vers[mod] = getattr(m, "__version__", "installed")
    except Exception: vers[mod] = "not installed"
seeds = {"Sigma_N (v4/v5)": "B = 999, seed 20261121, blocks seed+1+i (investigation8_v5_audit/agent_code/config_v5.json)",
         "v6, master_synthesis, system_report": "no random numbers (exact enumeration / exact LP)"}
delivered = {"geometric_study (owner's runs)": "Python 3.13.18, numpy 2.5.3 (3_space_identity.txt line 1); lrs, cddlib-GMP, Normaliz (2_verify_certificate.txt)",
             "raw data R1/data/jspreadsheet.xlsx": "sha256 92ef2eb42de4452b2d7c820d5cfc43b9dfbfdc67d068a8ec71a5e854cfba4c3a (quoted in outputs 2, 3, 4); FILE NOT IN REPOSITORY"}
json.dump(dict(n_files=len(files), environment_this_session=vers, seeds=seeds, delivered_environments=delivered, files=files),
          open(os.path.join(ROOT, "master_synthesis/out/03_MANIFEST.json"), "w"), indent=1)
import collections
print(len(files), vers, collections.Counter(f["folder"] for f in files))
