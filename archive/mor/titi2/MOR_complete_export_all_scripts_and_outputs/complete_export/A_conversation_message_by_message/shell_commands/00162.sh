# Fix stage 6-7 section dependency, rerun that validation
# timestamp: 2026-11-14T07:19:33.432Z
python3 - <<'EOF'
p='t_stage67.py'; s=open(p).read()
s=s.replace("Bm = membership(X, N)\n","Bm = membership(X, N)\nslot = C[\"c3_slot\"]; gap = C[\"gap_before\"]; month = C[\"month\"]\n",1)
open(p,'w').write(s)
EOF
grep -E "P_fca|P_lattice|P_ca_shift|P_step_agl_q010" results/S11_validation_output_part1.txt | cut -c1-220; (python3 -I t_validate.py results P_same_week_share > results/S11_validation_output_part2.txt 2>&1 &) ; echo relaunched
