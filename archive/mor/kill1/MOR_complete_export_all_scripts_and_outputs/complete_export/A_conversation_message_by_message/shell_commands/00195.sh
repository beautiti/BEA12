# Chain validation rerun and S11 stage 2 rerun
# timestamp: 2026-11-14T07:46:17.101Z
nohup bash -c 'while pgrep -f "t_validate.py results P_periodic_c1" >/dev/null; do sleep 20; done; python3 -I t_validate.py results P_poly_c1 P_toeplitz_c1 P_rotation_c4 P_automatic_c2 P_mealy P_calendar_c5 P_regimes > results/S11_validation_output_part4.txt 2>&1; (time python3 -I t_stage2.py S11 results/S11_stage01.json results/S11_stage2.json > results/S11_stage2_output.txt 2>&1) 2> results/S11_stage2_time.txt; echo CHAIN_DONE > results/chain_done.txt' > /dev/null 2>&1 &
echo chained
