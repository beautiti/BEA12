"""Corpus audit: rule-based scan of every text blob under archive/ in the committed tree.

Each rule R-E<k> targets one recurring error class listed by the owner (spec §12).  A hit is a CANDIDATE
(line + excerpt) for that class, not a verdict; verdicts are made only in spec/AUDIT_REPORT.md §3, where
every confirmed finding cites file:line and the source definition it violates.

Unique blobs are scanned once; hits are reported for every path carrying the blob.
Usage:  python3 -m kim3.audit.scan <git-dir> <treeish> <out_dir>
"""
from __future__ import annotations

import collections
import csv
import os
import re
import subprocess
import sys

TEXT_EXT = (".md", ".txt", ".py", ".tsv", ".json", ".sh", ".tex", ".yaml", ".yml", ".rst", ".patch")
MAX_BYTES = 3_000_000

N_D, N_OM, N_ER1, N_EOWN, N_E = "16273488", "16263286", "16242723", "16202683", "16211398"


def num(n):  # 16,273,488 / 16273488 / 16_273_488 / 16 273 488
    return n[:2] + r"[,_   ]?" + n[2:5] + r"[,_   ]?" + n[5:]


R = {
    "E01_sample_as_axiom": [
        re.compile(r"(D_eff|Δ_eff|Delta_eff|D_\{\\text\{eff\}\}|Effective_Legal)[^\n]{0,80}(legal|חוקי|אקסיומ|axiom|לגיטימ)", re.I),
        re.compile(r"(max|min)[^\n]{0,30}(observed|נצפה|נצפו)[^\n]{0,60}(חוק|law|axiom|אקסיומ|filter|מסנן)", re.I),
    ],
    "E02_three_spaces_one_name": [
        re.compile(r"(?<![_A-Za-z])(\|D\||\|D_?\{?S_?\{?11\}?\}?\||D_S11|D_\{S_\{11\}\})\s*[=:≈]\s*(" + "|".join(num(n) for n in (N_OM, N_ER1, N_EOWN, N_E)) + ")"),
        re.compile(r"(Ω|Omega|\\Omega)[^\n]{0,25}[=:]\s*(" + "|".join(num(n) for n in (N_D, N_ER1, N_EOWN, N_E)) + ")"),
        re.compile(r"(D_eff|Δ_eff|D_\{\\text\{eff\}\})[^\n]{0,25}[=:]\s*(" + "|".join(num(n) for n in (N_D, N_OM)) + ")"),
    ],
    "E03_domain_vs_image": [
        re.compile(r"(ביג׳קציה|ביג'קציה|bijection|bijective|חח\"ע ועל|חח״ע ועל|one-to-one and onto)[^\n]{0,60}(Ω|Omega|D_eff|im ?γ|im\\gamma)", re.I),
        re.compile(r"(Ω|Omega|D_eff)[^\n]{0,60}(ביג׳קציה|bijection|חח\"ע ועל|חח״ע ועל)", re.I),
    ],
    "E04_hidden_double_constraint": [
        re.compile(r"E2\s*(\.\.|…|–|-|עד|to|through)\s*E7"),
        re.compile(r"E2\s*[&∧]\s*E3"),
    ],
    "E05_ambiguous_token": [
        re.compile(r"ספי S1|S1 thresholds|thresholds? \(S1\)", re.I),
        re.compile(r"(?<![\w_])S(?![\w_])\s*=\s*Φ\("),
    ],
    "E06_invalid_injectivity": [
        re.compile(r"(sort\(x ?[∪U] ?\{C\}\)|Φ\(x, ?C\)|\bPhi\b)[^\n]{0,80}(חח\"ע|חח״ע|injective|bijection|ביג׳קציה|הפיך|invertible)", re.I),
    ],
    "E07_notation_collision": [
        re.compile(r"(שלישי|Tuesday|Tue)\s*=\s*0"),
        re.compile(r"(ΣG|sum\(G\)|Σ ?G)\s*(=|==)\s*(36|38)"),
        re.compile(r"\bM[1-4]\b[^\n]{0,80}(Morse|מורס)|(Morse|מורס)[^\n]{0,80}\bM[1-4]\b"),
    ],
    "E08_symbol_not_algorithm": [
        re.compile(r"(Ψ_Θ|Psi_Theta|Θ\(H_n|Theta\(H_n)[^\n]{0,100}(לא מכויל|uncalibrated|w_k|λ|lambda|TBD|placeholder|not defined|לא מוגדר)", re.I),
    ],
    "E09_regression_sort_union_C": [re.compile(r"sort\(x ?[∪U] ?\{C\}\)|sorted\(list\(x\) ?\+ ?\[C\]\)")],
    "E09_regression_C_determines_x": [re.compile(r"C קובע את x|C determines x|x is determined by C|C קובעת את x", re.I)],
    "E10_repository_as_derivation": [re.compile(r"\[נקבע\]|\[decided\]|\[DECIDED\]")],
    "E12_enumerative_model": [
        re.compile(r"combinations\(range\(1, ?(N_A|NA|N|37|39|40|42|45|49)"),
        re.compile(r"enum_delta\("),
    ],
    "B_misapplied": [re.compile(r"(Kruskal|Harris|random mapping|העתקה מקרית|פונקציה מקרית|Pollard)", re.I)],
}

LAYER_WORDS = re.compile(r"(שכבה|layer|\bL[0-7]\b|מדגם|sample|empirical|אמפירי)", re.I)
EFF = re.compile(r"(D_eff|Δ_eff|Delta_eff|\bE[4-7]\b)")


def main(gitdir, treeish, outdir):
    os.makedirs(outdir, exist_ok=True)
    ls = subprocess.run(["git", "-C", gitdir, "ls-tree", "-r", "-l", treeish, "archive/"],
                        capture_output=True, text=True, check=True).stdout.splitlines()
    by_blob = collections.defaultdict(list)
    size = {}
    for line in ls:
        meta, path = line.split("\t", 1)
        mode, typ, sha, sz = meta.split()
        if typ != "blob" or mode == "120000" or not path.lower().endswith(TEXT_EXT):
            continue
        if sz == "-" or int(sz) > MAX_BYTES:
            continue
        by_blob[sha].append(path)
        size[sha] = int(sz)
    p = subprocess.Popen(["git", "-C", gitdir, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    hits = []          # (rule, sha, lineno, excerpt)
    nolayer = []
    for sha in by_blob:
        p.stdin.write((sha + "\n").encode()); p.stdin.flush()
        hdr = p.stdout.readline().split()
        n = int(hdr[2])
        body = p.stdout.read(n); p.stdout.read(1)
        text = body.decode("utf-8", "replace")
        for i, ln in enumerate(text.splitlines(), 1):
            for rule, pats in R.items():
                if any(pt.search(ln) for pt in pats):
                    hits.append((rule, sha, i, ln.strip()[:220]))
        if EFF.search(text) and not LAYER_WORDS.search(text):
            nolayer.append(sha)
    p.stdin.close(); p.wait()

    with open(os.path.join(outdir, "candidates.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["rule", "n_paths", "first_path", "line", "excerpt"])
        for rule, sha, i, ex in sorted(hits, key=lambda h: (h[0], by_blob[h[1]][0], h[2])):
            w.writerow([rule, len(by_blob[sha]), by_blob[sha][0], i, ex])
    with open(os.path.join(outdir, "E11_no_layer_words.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["n_paths", "first_path"])
        for sha in sorted(nolayer, key=lambda s: by_blob[s][0]):
            w.writerow([len(by_blob[sha]), by_blob[sha][0]])

    summ = collections.OrderedDict()
    for rule in list(R) + ["E11_missing_layer_separation"]:
        if rule == "E11_missing_layer_separation":
            blobs = set(nolayer); lines = len(nolayer)
        else:
            hs = [h for h in hits if h[0] == rule]
            blobs = {h[1] for h in hs}; lines = len(hs)
        summ[rule] = (len(blobs), sum(len(by_blob[b]) for b in blobs), lines)
    with open(os.path.join(outdir, "summary.tsv"), "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["rule", "unique_blobs", "paths", "candidate_lines"])
        for k, v in summ.items():
            w.writerow([k, *v])
    print("scanned unique text blobs:", len(by_blob), " paths:", sum(len(v) for v in by_blob.values()))
    for k, v in summ.items():
        print(f"{k:34s} blobs={v[0]:6d} paths={v[1]:7d} lines={v[2]:7d}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
