# Run validation for stages 4-7 plants
# timestamp: 2026-11-14T07:06:42.725Z
(python3 -I t_validate.py results P_tent_z P_forbidden_11_b7 P_step_agl P_ca_shift P_fca_thu7 P_lattice_windows P_same_week_share > results/S11_validation_output_part1.txt 2>&1 &); sleep 120; cat results/S11_validation_output_part1.txt | cut -c1-250
