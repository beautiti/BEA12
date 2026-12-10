# Tighten label rule; check progress
# timestamp: 2026-11-14T07:32:12.612Z
sed -i 's/if re.fullmatch(r"\\d{1,2}(\\.\\d{1,2})?(\[–-\]\\d{1,2}(\\.\\d{1,2})?)?", code.strip()): continue/if re.fullmatch(r"\\d{1,2}\\.\\d{1,2}([–-]\\d{1,2}\\.\\d{1,2})?", code.strip()): continue/' t_check.py && grep -n "fullmatch" t_check.py && python3 -I t_check.py results results/report_marked.md | head -3; wc -l < results/FULL_stage2_output.txt; cut -c1-160 results/S11_validation_output_part3.txt
