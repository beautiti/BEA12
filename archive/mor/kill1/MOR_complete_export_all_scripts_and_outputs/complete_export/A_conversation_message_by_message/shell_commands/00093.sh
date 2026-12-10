# Rerun with outputs saved to results
# timestamp: 2026-11-13T22:50:28.766Z
rm structures.json && (python3 -I i5_structures.py results results/structures.json > results/structures_output.txt 2>&1 &) ; sleep 1; echo started
