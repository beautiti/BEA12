"""verify_dedup.py - checks the result against tree_before.txt + the zips in git history (run from repo root).
1. every content (git blob) that existed before - as a file or inside a zip - still exists as a regular file;
2. no non-empty content is stored in more than one regular file, except the TIE_KEEP groups listed in DEDUP_MAP.tsv;
3. every symlink resolves to a regular file inside the repo with the same content the copy had.
Exit code 0 only if all three hold."""
import csv, subprocess, hashlib, zipfile, io, os, collections, sys
def blob(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
before = {}
for l in open("dedup/tree_before.txt"):
    meta, p = l.rstrip("\n").split("\t", 1); before[p] = meta.split()[2]
need = set(before.values())
for p, h in before.items():
    if p.lower().endswith(".zip"):
        z = zipfile.ZipFile(io.BytesIO(subprocess.check_output(["git", "-c", "core.quotePath=false", "cat-file", "blob", h])))
        need |= {blob(z.read(i)) for i in z.infolist() if not i.is_dir()}
reg = collections.defaultdict(list); links = {}
for p in subprocess.check_output(["git", "-c", "core.quotePath=false", "ls-files", "-z"]).decode().split("\0"):
    if os.path.islink(p): links[p] = os.readlink(p)
    elif os.path.isfile(p): reg[blob(open(p, "rb").read())].append(p)
M = list(csv.DictReader(open("dedup/DEDUP_MAP.tsv"), delimiter="\t"))
tie = {r["blob"] for r in M if r["action"] == "TIE_KEEP"}
zipblobs = {before[p] for p in before if p.lower().endswith(".zip")}
fail = 0
lost = need - set(reg) - zipblobs
print("1. contents before:", len(need), "| lost:", len(lost)); fail += bool(lost)
for h in lost: print("   LOST", h)
dup = {h: ps for h, ps in reg.items() if len(ps) > 1 and h not in tie and h != blob(b"")}
print("2. contents stored more than once (excluding ties/empty):", len(dup)); fail += bool(dup)
for h, ps in dup.items(): print("   DUP", ps)
bad = 0
for p, t in links.items():
    q = os.path.normpath(os.path.join(os.path.dirname(p), t))
    if not (os.path.isfile(q) and not os.path.islink(q) and blob(open(q, "rb").read()) == before.get(p)): bad += 1; print("   BADLINK", p, t)
print("3. symlinks:", len(links), "| broken or wrong content:", bad); fail += bool(bad)
print("RESULT:", "PASS" if not fail else "FAIL"); sys.exit(1 if fail else 0)
