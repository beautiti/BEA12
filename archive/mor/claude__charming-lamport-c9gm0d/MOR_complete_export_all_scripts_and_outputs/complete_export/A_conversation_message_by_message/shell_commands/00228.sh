# Run unit tests and brute-force comparisons
# timestamp: 2026-11-14T09:21:43.699Z
timeout 1200 python3 -I tests.py 2>&1 | tail -40
