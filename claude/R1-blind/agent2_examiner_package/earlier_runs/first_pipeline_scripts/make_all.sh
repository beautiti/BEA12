#!/bin/bash
set -e
B=/tmp/claude-0/-home-user-Mor/bcb01e18-3506-5c4b-8b59-e4da180a1fae/scratchpad; S=$B/scripts; R=$B/results; X=$B/rerun/data
python3 -I -W ignore $S/c1_space.py $X/jspreadsheet.xlsx $X/segments.csv $R/c1.json > $R/c1_output.txt
python3 -I -W ignore $S/c2_sample.py $X/jspreadsheet.xlsx $R/c2.json > $R/c2_output.txt
python3 -I -W ignore $S/c3_structure.py $X/jspreadsheet.xlsx $R/c3.json > $R/c3_output.txt
python3 -I $S/c4_info.py $R/c4.json > $R/c4_output.txt
python3 -I $S/crosscheck.py $R $B/audit_src/blind_audit/agent_workspace/outputs $B/stage0_core.json
python3 -I $S/c5_derived.py $R > $R/c5_output.txt
python3 -I - <<PY
import json
s=json.load(open("$R/sources.json"))
for k,v in json.load(open("$R/c5.json")).items(): assert k not in s; s[k]=v
x=json.load(open("$R/crosscheck.json"))
s["crosscheck_n"]=dict(value=x["n"],kind="PROOF",how="crosscheck.py"); s["crosscheck_mismatches"]=dict(value=len(x["mismatches"]),kind="PROOF",how="crosscheck.py")
json.dump(s,open("$R/sources.json","w"),ensure_ascii=False,indent=1); print("sources keys:",len(s))
PY
python3 -I $S/render.py $R/sources.json $R/report_marked.md --mark
python3 -I $S/check_report.py $R/sources.json $R/report_marked.md $B/audit_src/blind_audit/submitted_findings/SUBMITTED_FINDINGS.txt /root/.claude/uploads/bcb01e18-3506-5c4b-8b59-e4da180a1fae/4ac870d2-REPORT.md
python3 -I $S/render.py $R/sources.json $R/REPORT_corrected_research.md
