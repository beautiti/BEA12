#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tarfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path.cwd().resolve()
EXTENSIONS = {".py": "python", ".sh": "shell", ".bash": "shell", ".ps1": "powershell", ".c": "c"}
TEST_ID = re.compile(r"^review_state\.tests\.test_[A-Za-z0-9_]+(?:\.[A-Za-z][A-Za-z0-9_]*)*$")
SCHEMA = ROOT / "review_state" / "script-audit-schema.sql"


def run(command, timeout=30, env=None):
    try:
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True,
                                timeout=timeout, env=env, check=False)
        detail = (result.stdout + result.stderr).strip()[-4000:]
        return result.returncode == 0, detail or f"exit={result.returncode}"
    except FileNotFoundError:
        return None, f"missing tool: {command[0]}"
    except subprocess.TimeoutExpired:
        return False, f"timed out after {timeout}s"


def tracked_scripts():
    result = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True)
    paths = [os.fsdecode(value) for value in result.stdout.split(b"\0") if value]
    return sorted(path for path in paths if Path(path).suffix.lower() in EXTENSIONS)


def static_check(path, language):
    source = ROOT / path
    if source.is_symlink():
        return "needs_review", "symlink target requires explicit review"
    try:
        data = source.read_bytes()
    except OSError as exc:
        return "failed", f"cannot read: {exc}"

    if language == "python":
        try:
            compile(data, path, "exec")
            return "passed", "Python syntax parsed; source was not executed"
        except (SyntaxError, UnicodeError, ValueError) as exc:
            return "failed", f"{type(exc).__name__}: {exc}"

    if language == "shell":
        first = data.splitlines()[0].decode("utf-8", "replace") if data.splitlines() else ""
        interpreter = "bash" if "bash" in first else "sh"
        ok, detail = run([interpreter, "-n", str(source)])
        if ok is None:
            return "tool_missing", detail
        if not ok:
            return "failed", detail
        if shutil.which("shellcheck") is None:
            return "partial", f"{interpreter} syntax passed; ShellCheck unavailable"
        lint_ok, lint_detail = run(["shellcheck", "--severity=warning", str(source)])
        return ("passed", f"{interpreter} syntax and ShellCheck passed") if lint_ok else ("failed", lint_detail)

    if language == "powershell":
        ps_command = ("$p=$env:SCRIPT_PATH; $t=$null; $e=$null; "
                      "[System.Management.Automation.Language.Parser]::ParseFile($p,[ref]$t,[ref]$e) | Out-Null; "
                      "if($e.Count){$e | ForEach-Object { Write-Error $_ }; exit 1}")
        env = os.environ.copy()
        env["SCRIPT_PATH"] = str(source)
        ok, detail = run(["pwsh", "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", ps_command], env=env)
        if ok is None:
            return "tool_missing", detail
        return ("passed", "PowerShell parser passed") if ok else ("failed", detail)

    if language == "c":
        ok, detail = run(["cc", "-fsyntax-only", "-x", "c", str(source)], timeout=60)
        if ok is None:
            return "tool_missing", detail
        return ("passed", "C syntax check passed") if ok else ("failed", detail)

    return "unsupported", f"no checker for {language}"


def test_modules(path, config, tracked):
    modules = config.get("scripts", {}).get(path, [])
    if not isinstance(modules, list) or not all(isinstance(item, str) and TEST_ID.fullmatch(item) for item in modules):
        return None, "invalid test mapping"
    if not modules:
        return [], "no per-script test configured"
    for module in modules:
        parts = module.split(".")
        test_path = "/".join(parts[:3]) + ".py"
        if test_path not in tracked or not test_path.startswith("review_state/tests/"):
            return None, f"test is not a tracked review_state/tests module: {module}"
    return modules, "configured isolated unit test"


def run_isolated_tests(modules):
    if shutil.which("docker") is None:
        return "not_run", "Docker unavailable; tests were not run"
    result = subprocess.run(["docker", "info"], cwd=ROOT, capture_output=True, text=True, timeout=30)
    if result.returncode:
        return "not_run", "Docker daemon unavailable; tests were not run"
    command = ["docker", "run", "--rm", "--pull=missing", "--network=none", "--read-only",
               "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=128m", "--cap-drop=ALL",
               "--security-opt=no-new-privileges", "--pids-limit=64", "--memory=512m",
               "--cpus=1", "--user=65534:65534", "-e", "PYTHONDONTWRITEBYTECODE=1",
               "-v", f"{ROOT}:/repo:ro", "-w", "/repo", "python:3.12-slim",
               "python", "-m", "unittest", "-v", *modules]
    ok, detail = run(command, timeout=300)
    if ok is None:
        return "not_run", detail
    return ("passed", detail) if ok else ("failed", detail)


def scan(output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = tracked_scripts()
    tracked = set(paths)
    config_path = ROOT / "review_state" / "script-tests.json"
    config = json.loads(config_path.read_text()) if config_path.exists() else {"scripts": {}}
    records = []
    for path in paths:
        source = ROOT / path
        try:
            raw = os.fsencode(os.readlink(source)) if source.is_symlink() else source.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
        except OSError as exc:
            digest = hashlib.sha256(b"").hexdigest()
            static_status, static_detail = "failed", f"cannot hash: {exc}"
        else:
            static_status, static_detail = static_check(path, EXTENSIONS[Path(path).suffix.lower()])
        modules, map_detail = test_modules(path, config, tracked)
        if modules is None:
            test_status, test_detail = "invalid_mapping", map_detail
        elif not modules:
            test_status, test_detail = "not_configured", map_detail
        else:
            test_status, test_detail = run_isolated_tests(modules)
        records.append({"path": path, "sha256": digest,
                        "language": EXTENSIONS[Path(path).suffix.lower()],
                        "static_status": static_status, "static_detail": static_detail,
                        "test_status": test_status, "test_detail": test_detail,
                        "test_modules": modules or []})

    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
                            text=True, capture_output=True).stdout.strip()
    report = {"schema_version": 1, "commit_sha": commit,
              "generated_at": datetime.now(timezone.utc).isoformat(), "scripts": records}
    (output_dir / "script-report.json").write_text(json.dumps(report, indent=2) + "\n")
    with (output_dir / "script-sha256.txt").open("w") as checksums:
        for record in records:
            checksums.write(f"{record['sha256']}  {record['path']}\n")
    with tarfile.open(output_dir / "scripts-bundle.tar.gz", "w:gz") as archive:
        for path in paths:
            archive.add(ROOT / path, arcname=path, recursive=False)


def disposition(static_status, test_status, codeql_clean, bundle_attested):
    return "proved" if (static_status == "passed" and test_status == "passed"
                        and codeql_clean and bundle_attested) else "needs_proof"


def classify(output_dir, codeql_clean, bundle_attested):
    report = json.loads((output_dir / "script-report.json").read_text())
    schema = SCHEMA.read_text()
    for name in ("proved.db", "needs_proof.db"):
        db_path = output_dir / name
        if db_path.exists():
            db_path.unlink()
        conn = sqlite3.connect(db_path)
        conn.executescript(schema)
        conn.close()
    proved = sqlite3.connect(output_dir / "proved.db")
    needs = sqlite3.connect(output_dir / "needs_proof.db")
    now = datetime.now(timezone.utc).isoformat()
    for record in report["scripts"]:
        record.update({"codeql_clean": bool(codeql_clean), "bundle_attested": bool(bundle_attested),
                       "disposition": disposition(record["static_status"], record["test_status"],
                                                  codeql_clean, bundle_attested)})
        conn = proved if record["disposition"] == "proved" else needs
        conn.execute("""INSERT INTO scripts
          (path, sha256, language, static_status, static_detail, test_status, test_detail,
           codeql_clean, bundle_attested, disposition, commit_sha, updated_at)
          VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
          (record["path"], record["sha256"], record["language"], record["static_status"],
           record["static_detail"], record["test_status"], record["test_detail"],
           int(codeql_clean), int(bundle_attested), record["disposition"], report["commit_sha"], now))
    proved.commit(); needs.commit()
    proved.close(); needs.close()
    (output_dir / "script-report.json").write_text(json.dumps(report, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    scan_cmd = sub.add_parser("scan")
    scan_cmd.add_argument("--output-dir", type=Path, required=True)
    classify_cmd = sub.add_parser("classify")
    classify_cmd.add_argument("--output-dir", type=Path, required=True)
    classify_cmd.add_argument("--codeql-clean", choices=("true", "false"), required=True)
    classify_cmd.add_argument("--bundle-attested", choices=("true", "false"), required=True)
    args = parser.parse_args()
    if args.command == "scan":
        scan(args.output_dir)
    else:
        classify(args.output_dir, args.codeql_clean == "true", args.bundle_attested == "true")


if __name__ == "__main__":
    main()
