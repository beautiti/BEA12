#!/usr/bin/env python3
import json
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path

REPO = "beautiti/BEA12"
BASE = "titi3"
ROOT = Path.cwd()
OUT = ROOT / "review_state" / "databases"


def git(*args):
    return subprocess.run(["git", *args], check=True, text=True,
                          capture_output=True).stdout.strip()


def gh(*args):
    return subprocess.run(["gh", *args], check=True, text=True,
                          capture_output=True).stdout.strip()


def init_db(path):
    conn = sqlite3.connect(path)
    conn.executescript((ROOT / "review_state" / "schema.sql").read_text())
    return conn


def add_record(conn, record):
    conn.execute("""
        INSERT OR REPLACE INTO records
        (id, kind, subject, status, branch, commit_sha, script_path,
         run_id, run_conclusion, attested, evidence, updated_at)
        VALUES (:id, :kind, :subject, :status, :branch, :commit_sha,
                :script_path, :run_id, :run_conclusion, :attested,
                :evidence, :updated_at)
    """, record)


now = datetime.now(timezone.utc).isoformat()
OUT.mkdir(parents=True, exist_ok=True)
proved = init_db(OUT / "proved.db")
needs = init_db(OUT / "needs_proof.db")

runs = json.loads(gh("api", f"repos/{REPO}/actions/runs", "--jq", ".workflow_runs"))
runs_by_sha = {}
for run in runs:
    runs_by_sha.setdefault(run.get("head_sha"), []).append(run)

branches = git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin").splitlines()
branches = [b for b in branches if b and b != "origin/HEAD"]

inventory = {}
for branch_ref in branches:
    for sha in git("rev-list", branch_ref).splitlines():
        inventory.setdefault(sha, set()).add(branch_ref)

base_sha = git("rev-parse", f"origin/{BASE}")
for sha in git("rev-list", "--all").splitlines():
    if sha not in git("rev-list", f"{base_sha}").splitlines():
        inventory.setdefault(sha, set()).add("unmerged_or_unreachable-history")

for line in git("fsck", "--unreachable", "--no-reflogs").splitlines():
    fields = line.split()
    if len(fields) >= 3 and fields[0] == "unreachable" and fields[1] == "commit":
        inventory.setdefault(fields[2], set()).add("deleted-or-unreachable-history")

for sha, branch_set in inventory.items():
    branch = sorted(branch_set)[0]
    short = sha[:12]
    runs_for_commit = runs_by_sha.get(sha, [])
    ci_ok = any(r.get("name") == "CI" and r.get("conclusion") == "success" for r in runs_for_commit)
    codeql_ok = any(r.get("name") == "CodeQL" and r.get("conclusion") == "success" for r in runs_for_commit)
    attested = any(r.get("name") == "Build and attest outputs" and r.get("conclusion") == "success" for r in runs_for_commit)

    changed = git("diff-tree", "--no-commit-id", "--name-only", "-r", sha).splitlines()
    scripts = [p for p in changed if p.endswith((".sh", ".ps1", ".py", ".js", ".ts"))]

    subject = "commit " + short
    status = "proved" if ci_ok and codeql_ok and (attested or not scripts) else "needs_proof"
    evidence = json.dumps({
        "ci": ci_ok,
        "codeql": codeql_ok,
        "attestation": attested,
        "scripts": scripts,
        "branches": sorted(branch_set)
    }, sort_keys=True)

    record = {
        "id": sha,
        "kind": "commit",
        "subject": subject,
        "status": status,
        "branch": branch,
        "commit_sha": sha,
        "script_path": ";".join(scripts) or None,
        "run_id": str(runs_for_commit[0].get("id", "")) if runs_for_commit else None,
        "run_conclusion": runs_for_commit[0].get("conclusion") if runs_for_commit else None,
        "attested": int(attested),
        "evidence": evidence,
        "updated_at": now,
    }

    target = proved if status == "proved" else needs
    add_record(target, record)
    target.execute("INSERT OR REPLACE INTO classifications(record_id, category, reason) VALUES (?, ?, ?)",
                   (sha, status,
                    "CI, CodeQL, and attestation requirements were satisfied"
                    if status == "proved"
                    else "One or more CI, CodeQL, script, or attestation checks are missing or failed"))

proved.commit(); proved.close()
needs.commit(); needs.close()
