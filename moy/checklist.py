# checklist.py -- builds the checklist from the owner's text (document_2.txt) verbatim,
# and marks every reference point that has output lines in results.txt of this run.
# Mark: [V moy-R1] = re-executed in run R1 of moy against the reference points of SOURCES.md@569caa3 / document_2.
import sys, re, hashlib
doc = open('document_2.txt', encoding='utf8').read().split('\n')
res = open(sys.argv[1] if len(sys.argv) > 1 else 'out/results.txt', encoding='utf8').read().split('\n')
KEYS = [('P1', 20), ('P2', 21), ('P3', 22), ('D1', 44), ('D2', 45), ('D3', 46), ('D4', 47),
        ('I1', 27), ('I2', 28), ('I3', 29), ('S1', 35), ('S1', 36), ('S1', 37), ('S2', 38), ('S3', 39)]
DP = [('DP-domain', 9), ('DP-card', 10), ('DP-order', 11), ('DP-intra', 12), ('DP-seq', 13), ('DP-geom', 14), ('DP-repr', 15)]
DPMAP = {'DP-domain': ['D1', 'D3'], 'DP-card': ['D2'], 'DP-order': ['DP-order'], 'DP-intra': ['DP-intra', 'I1'],
         'DP-seq': ['DP-seq', 'S2'], 'DP-geom': ['S1', 'D3'], 'DP-repr': ['D4']}
print('# checklist. source text: document_2.txt sha256', hashlib.sha256(open('document_2.txt', 'rb').read()).hexdigest())
print('# results file sha256', hashlib.sha256(open(sys.argv[1] if len(sys.argv) > 1 else 'out/results.txt', 'rb').read()).hexdigest())
print('# order: layer 1 definition -> 2 data -> 3 identity -> 4 structure (document_2 section 4)')
def tags(key):
    c = {}
    for l in res:
        m = re.match(r'\[(\w+)\] (\S+) ', l)
        if m and m.group(2) == key: c[m.group(1)] = c.get(m.group(1), 0) + 1
    return c
for key, ln in KEYS:
    t = tags(key)
    mark = '[V moy-R1]' if t else '[ ]'
    print(f'{mark} {key} | doc2 line {ln} | output lines by kind {sorted(t.items())}')
    print('    ' + doc[ln-1].strip())
print('# data-property classes (document_2 section 2)')
for key, ln in DP:
    t = {}
    for k in DPMAP[key]:
        for a, b in tags(k).items(): t[a] = t.get(a, 0) + b
    mark = '[V moy-R1]' if t else '[ ]'
    print(f'{mark} {key} | doc2 line {ln} | output keys {DPMAP[key]} | lines by kind {sorted(t.items())}')
    print('    ' + doc[ln-1].strip())
