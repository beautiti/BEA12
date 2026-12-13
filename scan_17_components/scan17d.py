#!/usr/bin/env python3
"""
Phase 2b: same ripgrep match, but counted TWICE --
  (a) over everything exported, and
  (b) over the owner's corpus only, with the two files THIS SESSION authored
      (machine_core_17/INDEX.md and restored_from_titi3/MANIFEST.md) removed.
Phase 2a found six patterns whose only hit in 20,013 files was my own INDEX.md.
Any count that does not separate the two is measuring my own writing.
"""
import csv, json, os, re, subprocess, sys, collections
EXPORT = "/home/user/scan/export"
MINE = {l.strip() for l in open("/home/user/scan/mine.txt") if l.strip()}
ns = {}
exec(compile(open("/home/user/scan/scan17.py").read().split("hits = collections.defaultdict")[0],
             "patterns", "exec"), ns)
PATTERNS = ns["PATTERNS"]
meta = {}
with open(os.path.join(EXPORT, "INDEX.tsv"), newline="") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        meta[row["export_file"]] = row
mine_files = {p for p, m in meta.items() if m["oid"] in MINE}
print("files excluded as mine: %d" % len(mine_files), file=sys.stderr, flush=True)

out = {}
for item in sorted(PATTERNS):
    title, pats = PATTERNS[item]
    out[item] = {"title": title, "patterns": {}}
    for pname, rx in pats:
        p = subprocess.run(["rg", "-i", "-a", "--no-messages", "--count-matches",
                            "--no-heading", "-e", rx.pattern, "."],
                           cwd=EXPORT, capture_output=True, text=True,
                           errors="replace", check=False)
        allb, ownb, own_m, own_paths = set(), set(), 0, collections.Counter()
        for line in p.stdout.splitlines():
            path, _, cnt = line.rpartition(":")
            path = path[2:] if path.startswith("./") else path
            if path not in meta: continue
            try: c = int(cnt)
            except ValueError: continue
            m = meta[path]
            allb.add((m["repo"], m["oid"]))
            if path in mine_files: continue
            ownb.add((m["repo"], m["oid"])); own_m += c
            kp = m["known_path"] or "(no path)"
            own_paths[m["repo"] + ":" + kp + (("!" + m["member"]) if m["member"] else "")] += c
        out[item]["patterns"][pname] = {
            "blobs_all": len(allb), "blobs_owner_only": len(ownb),
            "matches_owner_only": own_m,
            "ONLY_MINE": len(allb) > 0 and len(ownb) == 0,
            "top_paths": own_paths.most_common(6)}
        flag = "  <<< ONLY IN MY OWN FILE" if (len(allb) > 0 and len(ownb) == 0) else ""
        print("  [%2d] %-22s owner_blobs=%-6d owner_matches=%-8d%s"
              % (item, pname, len(ownb), own_m, flag), file=sys.stderr, flush=True)
json.dump(out, open("/home/user/scan/match_owner.json", "w"), indent=1, ensure_ascii=False)
print("wrote /home/user/scan/match_owner.json", file=sys.stderr, flush=True)
