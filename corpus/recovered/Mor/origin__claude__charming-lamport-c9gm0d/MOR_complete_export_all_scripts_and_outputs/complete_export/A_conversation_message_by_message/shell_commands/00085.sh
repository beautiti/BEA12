# Inspect checker and marker helper
# timestamp: 2026-11-13T22:11:48.300Z
sed -n 1,80p i3_check.py; grep -n "def M\|def mk\|⟦" i3_render.py | head -20
