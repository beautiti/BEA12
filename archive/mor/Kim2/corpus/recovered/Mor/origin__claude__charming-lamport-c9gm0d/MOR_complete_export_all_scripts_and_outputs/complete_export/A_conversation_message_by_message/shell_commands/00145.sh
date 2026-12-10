# Check stage 2 and syntax
# timestamp: 2026-11-14T07:02:33.745Z
wc -l < results/S11_stage2_output.txt; cat results/S11_stage2_time.txt; python3 -c "import ast;ast.parse(open('t_validate.py').read());print('ok')"
