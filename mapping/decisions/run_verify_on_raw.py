"""Run verify.py (unchanged logic) on an input CSV built from the raw xlsx.
Only two things are changed in memory, nothing on disk: the RAW path, and the expected sha256 of RAW (set to the hash of the given file).
Top-level statements are executed one at a time; a statement that raises is recorded, and the run continues.
Usage: run_verify_on_raw.py <robot_dir> <input.csv> <out.tsv>"""
import ast, sys, os, io, contextlib, hashlib, re
robot, inp, out = sys.argv[1], os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3])
src = open(os.path.join(robot, 'verify.py')).read()
old = "RAW = '../discrete_combinatorial_system/sources/stage2_colex_formal/stage2_colex_formal.csv'"
assert src.count(old) == 1
h = hashlib.sha256(open(inp, 'rb').read()).hexdigest()
src = src.replace(old, f"RAW = {inp!r}").replace("'fd6e00da249cae3b6180d43fc2f699ec4bda6b2554977912154485831871eb7e'", repr(h))
os.chdir(robot)
tree = ast.parse(src); g = {'__name__': 'verify_raw'}
buf = io.StringIO(); errors = []
for st in tree.body:
    mod = ast.Module(body=[st], type_ignores=[])
    try:
        with contextlib.redirect_stdout(buf): exec(compile(mod, 'verify.py', 'exec'), g)
    except SystemExit as e: errors.append((st.lineno, f'SystemExit {e}')); break
    except Exception as e: errors.append((st.lineno, f'{type(e).__name__}: {e}'))
res = {}
for line in buf.getvalue().splitlines():
    m = re.match(r'(V\d+[a-z]?) \| (.*) \| (.*) \| (.*) \| (PASS|FAIL)$', line)
    if m: res[m.group(1)] = (m.group(5), m.group(3), m.group(4))
allv = sorted(set(re.findall(r"\bV\('(V\d+[a-z]?)'", open('verify.py').read())) | set(re.findall(r"V\(f?'(V\d+[a-z]?)", open('verify.py').read())))
with open(out, 'w') as f:
    f.write('V\tresult\tcomputed\texpected\n')
    for v in allv:
        r = res.get(v)
        f.write(f'{v}\t{r[0] if r else "NOT_RUN"}\t{r[1] if r else ""}\t{r[2] if r else ""}\n')
    for ln, e in errors: f.write(f'#ERROR\tline {ln}\t{e[:200]}\t\n')
print(out, 'input sha256', h, '| PASS', sum(1 for r in res.values() if r[0]=='PASS'), 'FAIL', sum(1 for r in res.values() if r[0]=='FAIL'),
      'NOT_RUN', len(allv) - len(res), 'statement errors', len(errors))
