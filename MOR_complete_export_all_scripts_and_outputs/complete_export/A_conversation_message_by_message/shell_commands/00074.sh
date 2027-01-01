# Show the map and decision sections
# timestamp: 2026-11-13T20:57:31.375Z
grep -n "^## ו" -A0 REPORT_investigation3_U1_U2.md; awk '/^### ו.2/,/^### ו.3/' REPORT_investigation3_U1_U2.md; awk '/^### ו.5/,0' REPORT_investigation3_U1_U2.md | head -40
