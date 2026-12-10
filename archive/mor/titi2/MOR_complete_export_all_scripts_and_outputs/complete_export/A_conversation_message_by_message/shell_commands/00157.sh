# Wait for validation part 1
# timestamp: 2026-11-14T07:08:57.663Z
until ! pgrep -f "t_validate.py results P_tent_z" >/dev/null; do sleep 15; done; cut -c1-220 results/S11_validation_output_part1.txt | tail -21
