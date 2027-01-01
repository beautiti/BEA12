"""Second stage of scan2.py for the expanded archive members (allblobs/x): grep -P prefilter with the union of the
same 15 topic patterns, then the same per-topic classification.  Usage: python3 -I scan2x.py <allblobs_dir> <out_tsv>"""
import os, re, subprocess, sys, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'scan2.py'), encoding='utf-8').read()
T = eval(src[src.index('T={'):src.index('}\nC=') + 1].split('=', 1)[1])
C = {k: re.compile(v, re.I) for k, v in T.items()}
union = '|'.join('(?:%s)' % v for v in T.values())
base = sys.argv[1]; out = open(sys.argv[2], 'w', encoding='utf-8')
p = subprocess.run(['grep', '-rnIiP', '--', union, os.path.join(base, 'x')], capture_output=True)
for raw in p.stdout.decode('utf-8', 'replace').split('\n'):
    if not raw: continue
    fp, ln, line = raw.split(':', 2) if raw.count(':') >= 2 else (raw, '0', '')
    f = os.path.basename(fp); repo, rest = f.split('_', 1); sha, _, member = rest.partition('__')
    line = line[:4000]
    for k, c in C.items():
        if c.search(line): out.write('\t'.join([k, repo + '!x', sha[:12], member, ln, line.strip().replace('\t', ' ')[:300]]) + '\n')
out.close(); print('grep exit', p.returncode, 'stderr', p.stderr[:200])
