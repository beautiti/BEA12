#!/usr/bin/env python3
"""
End-to-end structural scan, phase 1: EXPORT.

Enumerates every object in each repository's object database via
`git cat-file --batch-all-objects` -- including objects reachable from no ref at
all -- streams each blob out through one persistent `git cat-file --batch` pipe,
and expands archive members (zip / gz / tar.gz / bz2 / xz) recursively.

Writes one file per blob and per archive member into EXPORT/, and a TSV index
recording, for each exported file: repo, object id, member label, byte size,
whether the object is REACHABLE from any ref, and one real path it is known by.

Phase 2 (match) runs ripgrep over EXPORT/ once per pattern. Python's regex engine
was abandoned here for speed only: it needed ~3 microseconds per character on a
70-alternation pattern, i.e. about 100 minutes for this 1.9 GB corpus.
"""
import io, os, sys, subprocess, zipfile, tarfile, gzip, bz2, lzma, csv, re

REPOS = {"Mor": "/home/user/Mor", "Mor99": "/home/user/mor99"}
EXPORT = "/home/user/scan/export"
MAX_BLOB = 96 * 1024 * 1024
MAX_MEMBER = 48 * 1024 * 1024
SAFE = re.compile(r"[^A-Za-z0-9._-]+")

def git(repo, args):
    return subprocess.run(["git", "-C", repo] + args, capture_output=True,
                          text=True, errors="replace", check=False).stdout

def oid_paths(repo):
    """oid -> a path it is known by, over ALL refs and ALL history."""
    m = {}
    for line in git(repo, ["rev-list", "--objects", "--all"]).splitlines():
        p = line.split(" ", 1)
        if len(p) == 2:
            m.setdefault(p[0], p[1])
    return m

def all_blobs(repo):
    out = git(repo, ["cat-file", "--batch-all-objects",
                     "--batch-check=%(objectname) %(objecttype) %(objectsize)"])
    for line in out.splitlines():
        f = line.split()
        if len(f) == 3 and f[1] == "blob":
            yield f[0], int(f[2])

def expand(label, data, depth=0):
    yield label, data
    if depth > 2 or len(data) > MAX_BLOB:
        return
    head = data[:6]
    try:
        if head[:2] == b"PK":
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for i in z.infolist():
                    if not i.is_dir() and i.file_size <= MAX_MEMBER:
                        yield from expand(label + "!" + i.filename, z.read(i), depth + 1)
        elif head[:2] == b"\x1f\x8b":
            raw = gzip.decompress(data)
            if raw[257:262] == b"ustar":
                with tarfile.open(fileobj=io.BytesIO(raw)) as t:
                    for mem in t.getmembers():
                        if mem.isfile() and mem.size <= MAX_MEMBER:
                            yield from expand(label + "!" + mem.name,
                                              t.extractfile(mem).read(), depth + 1)
            else:
                yield from expand(label + "!gunzip", raw, depth + 1)
        elif head[:3] == b"BZh":
            yield from expand(label + "!bunzip2", bz2.decompress(data), depth + 1)
        elif head[:6] == b"\xfd7zXZ\x00":
            yield from expand(label + "!unxz", lzma.decompress(data), depth + 1)
    except Exception:
        return

os.makedirs(EXPORT, exist_ok=True)
idx = open(os.path.join(EXPORT, "INDEX.tsv"), "w", newline="")
w = csv.writer(idx, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
w.writerow(["export_file", "repo", "oid", "member", "bytes", "reachable", "known_path"])

for repo_name, repo in REPOS.items():
    d = os.path.join(EXPORT, repo_name)
    os.makedirs(d, exist_ok=True)
    known = oid_paths(repo)
    blobs = list(all_blobs(repo))
    cf = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, bufsize=0)
    rd = cf.stdout

    def read_blob(oid):
        cf.stdin.write((oid + "\n").encode()); cf.stdin.flush()
        hdr = rd.readline()
        parts = hdr.decode(errors="replace").split()
        if len(parts) != 3:
            return b""
        n = int(parts[2]); buf = bytearray()
        while len(buf) < n:
            c = rd.read(n - len(buf))
            if not c: break
            buf += c
        rd.read(1)
        return bytes(buf)

    n_files = n_arch = 0
    for i, (oid, size) in enumerate(blobs, 1):
        if size > MAX_BLOB:
            continue
        data = read_blob(oid)
        members = list(expand(oid, data))
        if len(members) > 1:
            n_arch += 1
        for k, (label, blob) in enumerate(members):
            name = oid if k == 0 else "%s~%03d~%s" % (oid, k, SAFE.sub("_", label.split("!")[-1])[:60])
            with open(os.path.join(d, name), "wb") as fh:
                fh.write(blob)
            w.writerow([repo_name + "/" + name, repo_name, oid,
                        "" if k == 0 else label[len(oid) + 1:], len(blob),
                        "yes" if oid in known else "NO",
                        known.get(oid, "")])
            n_files += 1
        if i % 500 == 0:
            print("%s %d/%d  files=%d archives=%d" % (repo_name, i, len(blobs), n_files, n_arch),
                  file=sys.stderr, flush=True)
    cf.stdin.close(); cf.wait()
    unreach = sum(1 for o, _ in blobs if o not in known)
    print("DONE %s: blobs=%d exported_files=%d archives_expanded=%d unreachable_blobs=%d"
          % (repo_name, len(blobs), n_files, n_arch, unreach), flush=True)
idx.close()
print("index:", os.path.join(EXPORT, "INDEX.tsv"), flush=True)
