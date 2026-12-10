# Fix alphabet and rerun cost estimate
# timestamp: 2026-11-14T08:47:29.784Z
sed -i 's/(C\["c1_day"\] % 97)\[:270\], 7), 31)/(C["c1_day"] % 97)[:270], PRJ["Abc"][1]), 31)/' t_cost.py && timeout 1500 python3 -I t_cost.py cost_estimate.json 2>&1 | grep -v "rules 0 " | tail -45
