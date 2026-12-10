"""check_complete.py -- fails (exit 1) unless all 41 items (A1-A6, B7-B21, Q1-Q20) are in ANSWERS_CHECKLIST.md with an existing file
whose SHA-256 matches, a non-empty status, and (for Q items) a non-empty answer."""
import os, sys, hashlib, json, re
BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
want = ['A%d' % i for i in range(1, 7)] + ['B%d' % i for i in range(7, 22)] + ['Q%d' % i for i in range(1, 21)]
rows = {}
for line in open(os.path.join(BASE, 'ANSWERS_CHECKLIST.md')):
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) == 5 and re.fullmatch(r'[ABQ]\d+', c[0]):
        rows[c[0]] = c
bad = []
for k in want:
    if k not in rows:
        bad.append('%s missing' % k); continue
    _, sec, f, h, st = rows[k]
    p = os.path.join(BASE, f)
    if not (sec and st):
        bad.append('%s empty cell' % k)
    if not os.path.exists(p):
        bad.append('%s file missing %s' % (k, f)); continue
    if hashlib.sha256(open(p, 'rb').read()).hexdigest() != h:
        bad.append('%s SHA mismatch' % k)
    if k.startswith('Q') and not json.load(open(p)).get('answer'):
        bad.append('%s empty answer' % k)
print('items checked: %d, problems: %d' % (len(want), len(bad)))
for b in bad:
    print('  ' + b)
print('CHECK_COMPLETE: ' + ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
