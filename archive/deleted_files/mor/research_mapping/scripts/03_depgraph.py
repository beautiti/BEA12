#!/usr/bin/env python3
"""Stage 1c: dependency graph per branch.

Edges (per branch):
  import  : python file -> local python module it imports (resolved by module name,
            preferring the same directory, then nearest directory).
  ref     : code/doc file -> file whose name appears in a string literal / text
            (scripts reading inputs or writing outputs; reports citing scripts).
Module graph: edges aggregated to directory level (depth 2).

Also derives per file:
  executed_evidence : code file that has at least one output/log artifact linked to it
                      (referenced by it, referencing it, or sharing its stem with an output).
  cited_by_report   : file referenced by a report/readme/theory document.

Outputs: data/edges.csv, data/module_edges.csv, data/file_graph_flags.csv
"""
import csv, json, os, subprocess
from collections import defaultdict
import pandas as pd

ROOT = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
D = os.path.join(ROOT, "research_mapping", "data")

files = pd.read_csv(os.path.join(D, "files.csv"))
blobs = {}
with open(os.path.join(D, "blobs.jsonl")) as f:
    for line in f:
        o = json.loads(line)
        blobs[o["blob"][:12]] = o

STDLIB_LIKE = set()  # resolution only succeeds for names that exist as local files anyway


def nearest(cands, src_dir):
    """choose the candidate path closest to src_dir (longest common dir prefix)."""
    def score(p):
        a, b = src_dir.split("/"), os.path.dirname(p).split("/")
        k = 0
        while k < min(len(a), len(b)) and a[k] == b[k]:
            k += 1
        return (k, -abs(len(a) - len(b)))
    return max(cands, key=score)


edges, flags = [], []
for br, g in files.groupby("branch"):
    by_base = defaultdict(list)
    by_mod = defaultdict(list)
    for p in g.path:
        by_base[os.path.basename(p)].append(p)
        if p.endswith(".py"):
            by_mod[os.path.basename(p)[:-3]].append(p)
    role = dict(zip(g.path, g.role))
    out_e = set()
    for p, b in zip(g.path, g.blob):
        info = blobs[b]
        sd = os.path.dirname(p)
        for m in info.get("imports", []):
            if m in by_mod:
                tgt = nearest(by_mod[m], sd)
                if tgt != p:
                    out_e.add((p, tgt, "import"))
        if role[p] in ("archive", "meta"):
            continue
        for r in info.get("file_refs", []):
            base = os.path.basename(r)
            if base in by_base:
                tgt = nearest(by_base[base], sd)
                if tgt != p:
                    out_e.add((p, tgt, "ref"))
    for s, t, k in out_e:
        edges.append(dict(branch=br, src=s, dst=t, kind=k, src_role=role[s], dst_role=role[t]))

    # flags
    OUTROLES = {"output-data", "output-log", "figure"}
    DOCROLES = {"report", "readme", "theory-spec"}
    linked_out = defaultdict(int)
    cited = defaultdict(int)
    for s, t, k in out_e:
        if role[s].startswith("code") and role[t] in OUTROLES:
            linked_out[s] += 1
        if role[t].startswith("code") and role[s] in OUTROLES:
            linked_out[t] += 1
        if role[s] in DOCROLES:
            cited[t] += 1
    stems_out = defaultdict(int)
    for p in g.path:
        if role[p] in OUTROLES:
            st = os.path.splitext(os.path.basename(p))[0]
            for suf in ("_output", "_log", "_out", "_result", "_results", "_summary"):
                if st.endswith(suf):
                    st = st[: -len(suf)]
            stems_out[(os.path.dirname(p).split("/")[0], st)] += 1
    for p in g.path:
        st = os.path.splitext(os.path.basename(p))[0]
        ev = linked_out[p] + stems_out.get((p.split("/")[0], st), 0)
        flags.append(dict(branch=br, path=p, executed_evidence=int(ev > 0) if role[p].startswith("code") else "",
                          n_linked_outputs=ev, cited_by_doc=cited[p]))

pd.DataFrame(edges).to_csv(os.path.join(D, "edges.csv"), index=False)
pd.DataFrame(flags).to_csv(os.path.join(D, "file_graph_flags.csv"), index=False)

E = pd.DataFrame(edges)
mod = lambda p: "/".join(p.split("/")[:2]) if "/" in p else "(root)"
E["src_mod"], E["dst_mod"] = E.src.map(lambda p: mod(os.path.dirname(p) + "/x")), E.dst.map(lambda p: mod(os.path.dirname(p) + "/x"))
M = E[E.src_mod != E.dst_mod].groupby(["branch", "src_mod", "dst_mod", "kind"]).size().reset_index(name="n")
M.to_csv(os.path.join(D, "module_edges.csv"), index=False)
print(E.groupby(["branch", "kind"]).size().unstack(fill_value=0))
print("cross-module edges:", len(M))
