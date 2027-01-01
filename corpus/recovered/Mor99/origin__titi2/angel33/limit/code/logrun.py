"""logrun.py SCRIPT [args...] -- run a unit, then append command/time/status/SHA-256 of each output to LOG.md.
Scripts print lines 'OUT: <path>' for every file they write. A non-zero exit stops (status FAIL logged)."""
import subprocess, sys, time, os, hashlib, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, '..', 'LOG.md')


def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()


cmd = [sys.executable, os.path.join(HERE, sys.argv[1])] + sys.argv[2:]
t0 = time.time(); start = datetime.datetime.now().isoformat(timespec='seconds')
p = subprocess.run(cmd, capture_output=True, text=True)
dt = time.time() - t0
outs = [l[5:].strip() for l in p.stdout.splitlines() if l.startswith('OUT: ')]
with open(LOG, 'a') as f:
    f.write('\n### %s `%s`\n- start %s, %.1f s, status **%s** (exit %d)\n' % (
        sys.argv[1], ' '.join(['python3', 'code/' + sys.argv[1]] + sys.argv[2:]), start, dt,
        'OK' if p.returncode == 0 else 'FAIL', p.returncode))
    for o in outs:
        f.write('- `%s` sha256 `%s`\n' % (os.path.relpath(o, os.path.join(HERE, '..')), sha(o)))
    if p.returncode != 0:
        f.write('```\n%s\n```\n' % p.stderr[-3000:])
sys.stdout.write(p.stdout[-6000:]); sys.stderr.write(p.stderr[-6000:])
sys.exit(p.returncode)
