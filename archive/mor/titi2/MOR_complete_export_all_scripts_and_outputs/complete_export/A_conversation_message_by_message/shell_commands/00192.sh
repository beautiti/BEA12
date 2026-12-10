# Find validation errors
# timestamp: 2026-11-14T07:45:48.290Z
grep -B2 -A12 "^P_poly_c1_q075" results/S11_validation_output_part3.txt | grep -E "Error|error" | head; grep -E "^P_[a-z0-9_]+_q[0-9]+ " results/S11_validation_output_part3.txt | grep -v "'job'" | awk '{print $1}'
