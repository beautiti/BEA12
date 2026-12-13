#!/usr/bin/env python3
"""
End-to-end structural scan, phase 2: MATCH.

Runs ripgrep over every file exported by phase 1 -- one pass per pattern -- and
attributes each hit back to its repository, git object id, archive member and
real path via EXPORT/INDEX.tsv.

Patterns describe the MATHEMATICAL FORM of each of the 17 components. The English
name of a component is only ever one alternative among several, never the only one.
"""
import csv, json, os, re, subprocess, sys, collections

EXPORT = "/home/user/scan/export"
sys.path.insert(0, "/home/user/scan")
ns = {}
exec(compile(open("/home/user/scan/scan17.py").read().split("hits = collections.defaultdict")[0],
             "patterns", "exec"), ns)
PATTERNS = ns["PATTERNS"]

meta = {}
with open(os.path.join(EXPORT, "INDEX.tsv"), newline="") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        meta[row["export_file"]] = row
print("indexed files: %d" % len(meta), file=sys.stderr, flush=True)

results = collections.defaultdict(dict)
for item in sorted(PATTERNS):
    title, pats = PATTERNS[item]
    for pname, rx in pats:
        p = subprocess.run(["rg", "-i", "-a", "--no-messages", "--count-matches",
                            "--no-heading", "-e", rx.pattern, "."],
                           cwd=EXPORT, capture_output=True, text=True,
                           errors="replace", check=False)
        files, total, oids, unreach = [], 0, set(), set()
        for line in p.stdout.splitlines():
            path, _, cnt = line.rpartition(":")
            path = path[2:] if path.startswith("./") else path
            if path == "INDEX.tsv" or path not in meta:
                continue
            try: c = int(cnt)
            except ValueError: continue
            files.append(path); total += c
            m = meta[path]; oids.add((m["repo"], m["oid"]))
            if m["reachable"] == "NO": unreach.add((m["repo"], m["oid"]))
        sample = None
        if files:
            s = subprocess.run(["rg", "-i", "-a", "--no-messages", "-m", "1", "-n",
                                "-e", rx.pattern, files[0]],
                               cwd=EXPORT, capture_output=True, text=True,
                               errors="replace", check=False)
            ln = s.stdout.splitlines()[0] if s.stdout.splitlines() else ""
            m = meta[files[0]]
            sample = {"repo": m["repo"], "oid": m["oid"][:12], "member": m["member"],
                      "known_path": m["known_path"], "line": ln.strip()[:220]}
        results[item][pname] = {"files": len(files), "matches": total,
                                "blobs": len(oids), "unreachable_blobs": len(unreach),
                                "sample": sample}
        print("  [%2d] %-22s files=%-6d matches=%-8d blobs=%-6d unreachable=%d"
              % (item, pname, len(files), total, len(oids), len(unreach)),
              file=sys.stderr, flush=True)

out = {"export_index": len(meta), "items": {}}
for item in sorted(PATTERNS):
    title, pats = PATTERNS[item]
    allb = set()
    out["items"][item] = {"title": title, "patterns": results[item]}
print(json.dumps(out, indent=1, ensure_ascii=False))
