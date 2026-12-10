# Package scripts and outputs into an interim zip
# timestamp: 2026-11-14T11:23:50.285Z
OUT=/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad && rm -f investigation7_interim.zip && python3 - <<'EOF'
import zipfile, os, glob
root = "investigation7"; out = "investigation7_interim.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(glob.glob(f"{root}/**/*", recursive=True)):
        if os.path.isfile(f) and "__pycache__" not in f and not f.endswith(".tmp"): z.write(f)
    z.write("examiner_review/WORK_PROTOCOL_TIME.md")
    z.writestr("README_INTERIM.txt", "Interim package (not final).\n- Scripts: investigation7/*.py (s_lib, s01, s2, s37, run, coverage, s8, s9, agg, s10, check, tests, t_cost)\n- Approved spec: investigation7/spec_frozen.json + spec_frozen.sha256 (signature)\n- Spec proposal / mapping: spec_v1.json, SPEC_AND_MAPPING.md\n- Cost estimate: cost_estimate.json\n- Outputs so far: investigation7/outputs/S11_subset150/ (first small run: 150 records; still running)\n- Run log: investigation7/outputs_subset150_log.txt\n- No full-data run yet; no report yet.\n")
print(os.path.getsize(out))
EOF
unzip -l investigation7_interim.zip | tail -3
