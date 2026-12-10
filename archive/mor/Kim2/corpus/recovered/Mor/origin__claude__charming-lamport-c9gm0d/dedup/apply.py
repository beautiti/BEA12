"""apply.py - executes DEDUP_MAP.tsv on the working tree (run from repo root).
DELETE      -> the copy is replaced by a relative symlink to the original (no content stored twice;
               every existing path reference in reports/scripts/manifests keeps resolving).
EXTRACT     -> zip member whose content exists nowhere else in the tree is written to <zip-without-.zip>/<member>.
DELETE_ZIP  -> the zip is removed after all its members are EXTRACTed or bit-identical to a kept file.
TIE_KEEP / KEEP_EMPTY / ZIP_MEMBER_DUP -> nothing written."""
import csv, os, zipfile, subprocess
M = list(csv.DictReader(open("dedup/DEDUP_MAP.tsv"), delimiter="\t"))
for r in M:
    a, p, m, c = r["action"], r["path"], r["zip_member"], r["canonical_or_dest"]
    if a == "DELETE":
        os.remove(p)
        os.symlink(os.path.relpath(c, os.path.dirname(p) or "."), p)
    elif a in ("EXTRACT", "EXTRACT_EMPTY"):
        os.makedirs(os.path.dirname(c), exist_ok=True)
        with zipfile.ZipFile(p) as z, open(c, "wb") as f: f.write(z.read(m))
for r in M:
    if r["action"] == "DELETE_ZIP": subprocess.check_call(["git", "rm", "-q", "--", r["path"]])
subprocess.check_call(["git", "add", "-A", "-f", "--"] + sorted({r["canonical_or_dest"] for r in M if r["action"] in ("EXTRACT", "EXTRACT_EMPTY")}) + [r["path"] for r in M if r["action"] == "DELETE"])
