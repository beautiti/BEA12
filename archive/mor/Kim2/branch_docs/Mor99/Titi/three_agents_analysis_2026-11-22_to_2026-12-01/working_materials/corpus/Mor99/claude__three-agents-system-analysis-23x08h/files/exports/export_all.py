# export_all.py - exports every report and log (all .md files of all folders, plus exports/RUNS_LEDGER.md) to HTML/PDF one by one,
# and one combined document ALL_REPORTS (with a table of contents), RTL. Tools: pandoc + Chromium (Playwright).
import os, subprocess, glob, html, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HEAD = sys.argv[1]
order = ["exports/RUNS_LEDGER.md", "master_synthesis/MASTER_SYNTHESIS.md", "master_synthesis/CHECKLIST.md", "master_synthesis/LOG.md",
         "comparison_v6/COMPARISON.md", "comparison_v6/LOG.md", "investigation8_v6/REPORT.md", "investigation8_v6/LOG.md",
         "investigation8_v5_audit/AUDIT.md", "investigation8_v5_audit/SPEC_CONFLICT.md", "investigation8_v5_audit/LOG.md",
         "system_report/REPORT.md", "system_report/LOG.md", "simplex_identity_review/SUMMARY.md", "simplex_identity_review/S11_REPORT.md",
         "simplex_identity_review/LOG.md", "simplex_identity/LOG.md", "investigation8_v4/SUMMARY.md", "investigation8_v4/LOG.md",
         "investigation8_v4/out/17_REPORT_v4.md", "geometric_study/SUMMARY.md", "geometric_study/LOG.md"]
allmd = sorted(os.path.relpath(p, R) for p in glob.glob(os.path.join(R, "**/*.md"), recursive=True) if "/.git/" not in p)
missing = [p for p in allmd if p not in order]; assert not missing, missing
html_files = []
for p in order:
    name = p.replace("/", "__").replace(".md", "")
    out = os.path.join(R, "exports/pdf", name + ".html")
    subprocess.run(["pandoc", os.path.join(R, p), "-s", "-o", out, "--metadata", "pagetitle=" + name, "-V", "dir=rtl", "-V", "lang=he", "-H", HEAD], check=True)
    html_files.append((p, out))
# combined
parts = []
for p, _ in html_files:
    body = subprocess.run(["pandoc", os.path.join(R, p), "-t", "html"], capture_output=True, text=True, check=True).stdout
    parts.append('<section style="page-break-before:always"><div class="src">קובץ: <code>%s</code></div>%s</section>' % (html.escape(p), body))
toc = "<h1>כל הדוחות ויומני הרישום</h1><ol>" + "".join("<li><code>%s</code></li>" % html.escape(p) for p, _ in html_files) + "</ol>"
open(os.path.join(R, "exports/pdf/ALL_REPORTS.html"), "w").write('<!doctype html><html dir="rtl" lang="he"><head><meta charset="utf-8"><title>All Reports</title>%s</head><body>%s%s</body></html>' % (open(HEAD).read(), toc, "".join(parts)))
print("\n".join(o for _, o in html_files))
