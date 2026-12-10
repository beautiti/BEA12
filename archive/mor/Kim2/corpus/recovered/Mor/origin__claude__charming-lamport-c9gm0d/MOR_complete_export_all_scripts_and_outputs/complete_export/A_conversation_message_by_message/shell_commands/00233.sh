# Fix test data and rerun
# timestamp: 2026-11-14T09:22:38.993Z
sed -i 's/fake(\[0, 3, 6, 10, 14, 17\])/fake([1000, 1003, 1006, 1010, 1014, 1017])/' tests.py && timeout 1500 python3 -I tests.py 2>&1 | tail -40
