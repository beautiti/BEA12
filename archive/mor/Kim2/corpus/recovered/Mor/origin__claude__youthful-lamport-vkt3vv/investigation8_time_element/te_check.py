"""Check REPORT_marked.md against results/time_element.json.

1. Every marker ⟦text|path|kind⟧ must equal the JSON value at path, formatted.
2. Outside markers, no bare number may appear in the report body, except:
   identifiers that mix letters and digits (S11, x1, d_mod_5, log2, C1 ...),
   list numbering at line start, the reproduction block, and the sources list.
3. REPORT.md must equal REPORT_marked.md with the markers removed.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import te_render as TR  # noqa: E402  (re-renders; deterministic)

HERE = TR.HERE
marked = open(os.path.join(HERE, 'results', 'REPORT_marked.md'), encoding='utf-8').read()
clean = open(os.path.join(HERE, 'REPORT.md'), encoding='utf-8').read()
errors = []

for m in re.finditer(r'⟦([^|⟧]*)\|([^|⟧]*)\|([^⟧]*)⟧', marked):
    text, path, kind = m.groups()
    try:
        want = TR.fmt(TR.get(path), kind)
    except Exception as e:  # missing path
        errors.append('bad path %s (%s)' % (path, e))
        continue
    if want != text:
        errors.append('mismatch %s: report %s, json %s' % (path, text, want))

body = marked.split('## מקורות')[0]
body = re.sub(r'```.*?```', '', body, flags=re.S)
body = re.sub(r'⟦[^⟧]*⟧', ' ', body)
body = re.sub(r'`[^`]*`', ' ', body)
SECTION_REFS = re.compile(r'\b\d+\.\d+(?:[–-]\d+\.\d+)?\b')
for ln, line in enumerate(body.splitlines(), 1):
    line2 = re.sub(r'^#+\s*(\d+(\.\d+)*\.?)?', ' ', line)       # headings and their numbers
    line2 = re.sub(r'^\s*\d+\.\s', ' ', line2)                    # numbered list items
    line2 = re.sub(r'\*\*\(([\d.\s+]+)\)\*\*', ' ', line2)       # (3.6 + 3.7) cross references
    line2 = re.sub(r'\|\s*(\d+\.\d+(?:[–-]\d+\.\d+)?(?:,\s*)?)+\s*\|\s*$', '|', line2)  # last table column = section refs
    line2 = re.sub(r'\|\s*4\s*\|\s*$', '|', line2)
    line2 = re.sub(r'[A-Za-z_]+[A-Za-z_\d]*\d[A-Za-z_\d]*', ' ', line2)  # identifiers such as S11, x1, log2
    for num in re.findall(r'(?<![\w.])\d[\d,.]*', line2):
        errors.append('line %d: bare number %r in: %s' % (ln, num, line.strip()[:90]))

if re.sub(r'⟦([^|⟧]*)\|[^⟧]*⟧', r'\1', marked) != clean:
    errors.append('REPORT.md differs from the marked report without markers')

n_markers = marked.count('⟦')
print('markers checked:', n_markers)
print('errors:', len(errors))
for e in errors[:50]:
    print('  ' + e)
sys.exit(1 if errors else 0)
