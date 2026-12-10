# Use longer blocks in segmentation test
# timestamp: 2026-11-14T09:22:50.197Z
sed -i 's/patl = \[0b1000100\] \* 6 + \[0b1010100\] \* 6; segs, b, one = s01.weekly_segmentation(patl, 12); check("1.6 two clean blocks -> boundary at week 6", segs == \[(0, 5), (6, 11)\])/patl = [0b1000100] * 30 + [0b1010100] * 30; segs, b, one = s01.weekly_segmentation(patl, 60); check("1.6 two clean blocks of 30 weeks -> boundary at week 30", segs == [(0, 29), (30, 59)])/' tests.py && timeout 1500 python3 -I tests.py 2>&1 | tail -40
