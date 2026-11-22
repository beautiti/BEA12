# -*- coding: utf-8 -*-
"""Checker for MASTER_SYNTHESIS.md: every number (>= 10, or with a decimal point) on a line that carries source tags
must occur in the cited source lines. Lines with such numbers and no tag are listed for review. Values written as «...» are excluded from the check and listed as UNSOURCED-BY-DESIGN.
Tag syntax: ⟦SRC:key⟧ ; key '*' = whole file ; otherwise all lines that start with '[key]' plus their indented continuation lines.
Output: master_synthesis/outputs/check_master_output.txt ; exit code 1 on any failure.
"""
import os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SIM = "origin/claude/simplex-merge-identity-iilny6"
SRC = {
    "RS": ("local", "master_synthesis/outputs/recompute_S11_output.txt"),
    "SC": ("local", "master_synthesis/outputs/space_closure_output.txt"),
    "CA": ("local", "master_synthesis/outputs/cells_affine_output.txt"),
    "AU": ("local", "master_synthesis/outputs/aut_p128_output.txt"),
    "REG": ("local", "master_synthesis/outputs/registry_stats.txt"),
    "GS2": (SIM, "geometric_study/2_verify_certificate.txt"),
    "GS3": (SIM, "geometric_study/3_space_identity.txt"),
    "V6": (SIM, "geometric_study/4_time_layer_v6.txt"),
    "DC": (SIM, "geometric_study/5_dynamics_checks.txt"),
    "V36": (SIM, "archive_superseded/simplex_identity/verify_36D7_output.txt"),
    "VC": (SIM, "archive_superseded/simplex_identity/claims_check/verify_claims_output.txt"),
    "V2": (SIM, "archive_superseded/simplex_identity/time_layer_v2/report.txt"),
    "V3": (SIM, "archive_superseded/simplex_identity/time_layer_v3/report.txt"),
    "V4": (SIM, "archive_superseded/simplex_identity/time_layer_v4/report.txt"),
    "V5": (SIM, "archive_superseded/simplex_identity/time_layer_v5/report.txt"),
    "I8": ("origin/claude/mathematical-spaces-dynamics-22ca8g", "investigation8_time_coupling/outputs/results.json"),
    "DEG": ("origin/claude/dazzling-edison-5c0ijv", "simplx/deg23/REPORT_deg23.md"),
    "SI": ("origin/claude/upbeat-brown-osjnq5", "system_identity/REPORT.md"),
    "SYM": ("origin/claude/branch2-scientific-protocol-6m3gms", "s11_questions/facts_symmetry_operators_output.txt"),
    "TOP": ("origin/claude/determined-hamilton-qg6l05", "research_mapping/topology/TOPOLOGY_REPORT.md"),
    "HULL": ("origin/claude/determined-hamilton-qg6l05", "research_mapping/verification/HULL_CONVS_REVIEW.md"),
    "SPX": ("origin/claude/dazzling-edison-5c0ijv", "simplx/REPORT.md"),
    "STC": ("origin/simplx", "simplx/structure_Ch/STRUCTURE_C_h.md"),
    "TE": ("origin/claude/youthful-lamport-vkt3vv", "investigation8_time_element/REPORT.md"),
    "PRE": ("origin/claude/epic-gauss-vc5clg", "prereg/PREREGISTRATION.md"),
    "BMR": ("origin/claude/blissful-gauss-a9wsla", "branch_mapping_report/00_INDEX.md"),
    "BRK": ("origin/claude/R1-blind", "breaks_dependence/REPORT.md"),
    "R1E": ("origin/claude/R1-blind", "R1/outputs/02.9.txt"),
    "T05": ("origin/claude/brave-brown-zobtpd", "analysis_scripts/blind_audit/agent_workspace/outputs/T05.txt"),
    "VRC": ("origin/claude/branch2-scientific-protocol-6m3gms", "branch2_protocol_review/verify_report_claims_output.txt"),
    "A1": ("origin/claude/festive-brown-05zgwx", "s11_alphabet/A1_joint_state_output.txt"),
    "A6B": ("origin/claude/festive-brown-05zgwx", "s11_alphabet/A6b_degree3_relations_output.txt"),
    "D10": ("origin/claude/dazzling-edison-5c0ijv", "simplx/decisions/outputs/d10_law_with_exceptions.txt"),
    "R148": ("origin/claude/R1-blind", "R1/outputs/14.8.txt"),
    "SPN": ("origin/claude/dazzling-edison-5c0ijv", "simplx/spec/outputs/spec_numbers.txt"),
    "FID": ("origin/claude/branch2-scientific-protocol-6m3gms", "branch2_direction_report/facts_identifiability_output.txt"),
}
cache = {}
def text(src):
    if src not in cache:
        ref, path = SRC[src]
        cache[src] = open(os.path.join(R, path), encoding="utf-8").read() if ref == "local" else \
            subprocess.run(["git", "-C", R, "show", f"{ref}:{path}"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    return cache[src]
def lines_for(src, key):
    t = text(src)
    if key == "*": return t
    out = []; take = False
    for l in t.splitlines():
        if l.startswith(f"[{key}]"): take = True; out.append(l); continue
        if take and (l.startswith(" ") or l.startswith("\t")): out.append(l); continue
        take = False
    return "\n".join(out)
def norm(s): return re.sub(r"(?<=\d),(?=\d{3})", "", s)
TAG = re.compile(r"⟦([A-Z0-9]+):([^⟧]+)⟧")
LABEL = re.compile(r"(?<![\w.])(?:[A-Za-z]+[.\-]?\d+(?:[.\-]\d+)*[a-z]?|[A-Za-z]\d*_\{?\w+\}?)(?![\w])")
HEX = re.compile(r"`?[0-9a-f]{8,64}(?:…[0-9a-f]{4})?`?")
NUM = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?![\w])")
doc = open(os.path.join(R, "master_synthesis/MASTER_SYNTHESIS.md"), encoding="utf-8").read().splitlines()
unsourced = []; fails = []; checked_lines = 0; checked_nums = 0; untagged = []; badtags = []
for i, l in enumerate(doc, 1):
    if l.startswith("#"): continue
    tags = TAG.findall(l)
    for q in re.findall(r"«([^»]+)»", l): unsourced.append((i, q))
    body = re.sub(r"«[^»]+»", " ", l)
    body = re.sub(r"§\s*[\d.\-–]+", " ", body)
    body = re.sub(r"^\|\s*[A-Z]{0,3}\.?[\d.\-–]+\s*\|", "| |", body)
    body = TAG.sub(" ", body); body = HEX.sub(" ", body); body = norm(body); body = LABEL.sub(" ", body)
    nums = [n for n in NUM.findall(body) if ("." in n) or abs(float(n)) >= 10]
    if not nums: continue
    if not tags: untagged.append((i, nums, l[:120])); continue
    srctxt = ""
    for s, k in tags:
        if s not in SRC: badtags.append((i, s)); continue
        part = lines_for(s, k.strip())
        if not part: badtags.append((i, f"{s}:{k} (no lines)"))
        srctxt += "\n" + f"[{k}] " + part
    srcnums = set(NUM.findall(norm(srctxt))) | set(re.findall(r"\d+(?:\.\d+)?", norm(srctxt)))
    checked_lines += 1
    for n in nums:
        checked_nums += 1
        m = n.lstrip("-")
        if m not in srcnums: fails.append((i, n, [f"{s}:{k}" for s, k in tags]))
rep = [f"tagged lines checked: {checked_lines} ; numbers checked: {checked_nums} ; numbers not found in the cited sources: {len(fails)} ; unknown or empty tags: {len(badtags)}"]
rep += [f"FAIL line {i}: number {n} not in {t}" for i, n, t in fails]
rep += [f"BADTAG line {i}: {t}" for i, t in badtags]
rep += [f"UNSOURCED-BY-DESIGN line {i}: «{q}» (value or label that exists only in REPORT.pdf, or arithmetic derived in the text; not verified against a repository file)" for i, q in unsourced]
rep += [f"UNTAGGED line {i}: numbers {n} :: {s}" for i, n, s in untagged]
open(os.path.join(R, "master_synthesis/outputs/check_master_output.txt"), "w").write("\n".join(rep) + "\n")
print("\n".join(rep))
sys.exit(1 if fails or badtags else 0)
