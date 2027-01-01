# Create report checker from the earlier checker
# timestamp: 2026-11-14T09:32:24.244Z
sed -e 's#Usage: python3 -I t_check.py <results_dir> <marked.md>#Usage: python3 -I check.py <marked.md>   (markers are relative to investigation7/outputs)#' -e 's#^R, md = sys.argv\[1\], open(sys.argv\[2\]).read()#R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs"); md = open(sys.argv[1]).read()#' ../investigation6/t_check.py > check.py && grep -n "^R = \|Usage" check.py
