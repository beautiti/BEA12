# Launch remaining validation and FULL stages 4-7
# timestamp: 2026-11-14T07:31:20.666Z
(python3 -I t_validate.py results P_periodic_c1 P_periodic_c2 P_periodic_c3 P_poly_c1 P_toeplitz_c1 P_rotation_c4 P_automatic_c2 P_mealy P_calendar_c5 P_regimes P_h7_share P_h3_abc P_skew_abc P_memory2_x1 P_h3_agl > results/S11_validation_output_part3.txt 2>&1 &); (python3 -I t_stage67.py FULL results/FULL_stage01.json results/FULL_stage67.json > results/FULL_stage67_output.txt 2>&1; python3 -I t_stage45.py FULL results/FULL_stage45.json > results/FULL_stage45_output.txt 2>&1) & echo ok
