# Build manifest and full handoff zip
# timestamp: 2026-11-14T11:47:18.070Z
S=/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/handoff && rm -rf $S && mkdir -p $S/inputs/investigation2_original && git archive origin/claude/nice-pasteur-w3a30u examiner_recomputation | tar -x -C $S/inputs/investigation2_original && python3 - <<'EOF'
import subprocess, os
S = "/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/handoff"
files = subprocess.check_output(["git", "diff", "--name-only", "486eda0", "HEAD"], text=True).split()
files = [f for f in files if f != "investigation7_interim.zip" and os.path.exists(f)]
lines = ["# all files created in this conversation (path | last commit | commit subject)"]
for f in files:
    c = subprocess.check_output(["git", "log", "-1", "--format=%h %ad %s", "--date=short", "--", f], text=True).strip()
    lines.append(f"{f} | {c}")
lines.append("")
lines.append("# inputs/investigation2_original: copied unchanged from branch claude/nice-pasteur-w3a30u (examiner_recomputation/)")
open("MANIFEST.txt", "w").write("\n".join(lines) + "\n")
print(len(files))
EOF
rm -f MOR_handoff_all_scripts_and_outputs.zip && python3 - <<'EOF'
import zipfile, subprocess, os, glob
S = "/tmp/claude-0/-home-user-Mor/5ad5a64f-59f8-56b9-a22f-af48f45465ac/scratchpad/handoff"
files = [f for f in subprocess.check_output(["git", "diff", "--name-only", "486eda0", "HEAD"], text=True).split() if f != "investigation7_interim.zip" and os.path.exists(f)]
with zipfile.ZipFile("MOR_handoff_all_scripts_and_outputs.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in files: z.write(f)
    z.write("HANDOFF.md"); z.write("MANIFEST.txt")
    for f in glob.glob(f"{S}/inputs/**/*", recursive=True):
        if os.path.isfile(f): z.write(f, os.path.relpath(f, S))
print(os.path.getsize("MOR_handoff_all_scripts_and_outputs.zip"))
EOF
unzip -l MOR_handoff_all_scripts_and_outputs.zip | tail -1; unzip -l MOR_handoff_all_scripts_and_outputs.zip | awk '{print $4}' | awk -F/ 'NF>1{print $1}' | sort | uniq -c
