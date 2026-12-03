"""plan.py - builds DEDUP_MAP.tsv for the current tree (run from repo root, full history required).
Identity criterion: bit-for-bit (git blob SHA-1 of the full content). Names and similarity are ignored.
Original = the path whose (path, content) pair appears first in git history (commit time).
  If two or more paths first appear in the same commit, no original can be identified -> TIE_KEEP (nothing deleted).
Empty files are never treated as copies (KEEP_EMPTY / EXTRACT_EMPTY).
Zips: every member is hashed; a member identical to a kept file -> ZIP_MEMBER_DUP; a member whose content
exists nowhere else -> EXTRACT to <zip path without .zip>/<member>; the zip itself -> DELETE_ZIP."""
import subprocess, collections, zipfile, hashlib, csv, os, sys
def git(*a): return subprocess.check_output(["git", "-c", "core.quotePath=false", *a])
def blob(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
cur, size = {}, {}
for l in git("ls-tree", "-r", "-l", "-z", "HEAD").decode().split("\0"):
    if not l: continue
    meta, p = l.split("\t", 1); m, t, h, s = meta.split()
    if t == "blob" and m != "120000": cur[p] = h; size[p] = int(s)
seen = {}; c = ct = None
for l in git("log", "--reverse", "--format=C %H %ct", "--raw", "--no-abbrev", "--no-renames", "HEAD").decode().splitlines():
    if l.startswith("C "): _, c, ct = l.split(); continue
    if l.startswith(":"):
        meta, p = l.split("\t", 1); f = meta.split()
        if f[4] != "D" and (p, f[3]) not in seen: seen[(p, f[3])] = (int(ct), c[:10])
def first(p, h): return seen.get((p, h), (10**12, "?"))
groups = collections.defaultdict(list)
for p, h in cur.items(): groups[h].append(p)
plan, canon_of = [], {}
for h, ps in groups.items():
    if len(ps) < 2: continue
    if size[ps[0]] == 0:
        plan += [("KEEP_EMPTY", p, "", "", h, "empty file; an empty file is not a copy of another") for p in ps]; continue
    ps = sorted(ps, key=lambda p: (first(p, h), len(p), p)); o = ps[0]; canon_of[h] = o
    same = [p for p in ps if first(p, h)[1] == first(o, h)[1]]
    if len(same) > 1:
        plan += [("TIE_KEEP", p, "", "", h, "first appeared in the same commit %s as %s; no earlier original identifiable; kept"
                  % (first(p, h)[1], ", ".join(q for q in same if q != p))) for p in same]
        plan += [("DELETE", p, "", o, h, "bit-identical copy of tie-group file; copy first appeared commit %s" % first(p, h)[1]) for p in ps if p not in same]
        continue
    plan += [("DELETE", p, "", o, h, "bit-identical copy; original first appeared commit %s, copy commit %s" % (first(o, h)[1], first(p, h)[1])) for p in ps[1:]]
for p, h in cur.items(): canon_of.setdefault(h, p)
deleted = {r[1] for r in plan if r[0] == "DELETE"}
plain = set(cur.values()); extracted = {}
for z in sorted([p for p in cur if p.lower().endswith(".zip") and p not in deleted], key=lambda p: (first(p, cur[p]), p)):
    zf = zipfile.ZipFile(z); stem = z[:-4]
    for i in zf.infolist():
        if i.is_dir(): continue
        d = zf.read(i); h = blob(d)
        dest = stem + "/" + "/".join("__parent__" if s == ".." else s for s in i.filename.lstrip("/").split("/"))  # never write outside the zip's folder
        if not d: plan.append(("EXTRACT_EMPTY", z, i.filename, dest, h, "empty member extracted")); continue
        if h in plain: plan.append(("ZIP_MEMBER_DUP", z, i.filename, canon_of[h], h, "bit-identical to kept file")); continue
        if h in extracted: plan.append(("ZIP_MEMBER_DUP", z, i.filename, extracted[h], h, "bit-identical to member extracted from an earlier zip")); continue
        if dest in cur: sys.exit("destination exists " + dest)
        extracted[h] = dest; plan.append(("EXTRACT", z, i.filename, dest, h, "content exists only inside zip"))
    plan.append(("DELETE_ZIP", z, "", "", cur[z], "all members extracted or bit-identical to kept files"))
with open("dedup/DEDUP_MAP.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t"); w.writerow(["action", "path", "zip_member", "canonical_or_dest", "blob", "reason"]); w.writerows(plan)
print(collections.Counter(r[0] for r in plan))
