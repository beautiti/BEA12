"""Re-indexes Kiki2/tree/out/tree.json FROM Kiki2/tree/TREE.md.

Why this exists: build_tree.py GENERATES TREE.md from node texts embedded in that
script, so rerunning it overwrites anything added to the markdown by hand. Roots
S1 and S3-S7 and branch YB were added to TREE.md directly, from the shadow store
Kiki2/'החרגות לא ברור'/. This script parses the markdown instead of generating it,
so tree.json stays in sync with whatever TREE.md actually contains.

Read-only on everything except tree/out/tree.json. Run: python3 -I <this file>
"""
import json, re, io, os

K2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
MD = os.path.normpath(os.path.join(K2, 'tree', 'TREE.md'))
OUT = os.path.normpath(os.path.join(K2, 'tree', 'out', 'tree.json'))

TAG = {'📐': 'D', '🟢': 'P', '🔴': 'R', '🟠': 'B', '⚪': 'U', '⚫': 'I',
       '🔵': 'C', '✅': 'V', '🧰': 'T'}
LABEL = {'D': '📐 הגדרה', 'P': '🟢 ממצא חיובי', 'R': '🔴 הפרכה', 'B': '🟠 חסם',
         'U': '⚪ לא הוכרע', 'I': '⚫ נקטע, אין תוצאה', 'C': '🔵 בקרה',
         'V': '✅ אימות', 'T': '🧰 כלי'}

ITEM = re.compile(r'^(\s*)- (.*)$')
LINK = re.compile(r'\[([^\]]+)\]\((https://github\.com/beautiti/[^)]+)\)')

nodes, cur = [], None
for raw in io.open(MD, encoding='utf-8').read().split('\n'):
    m = ITEM.match(raw)
    if not m:
        continue
    indent, body = len(m.group(1)) // 2, m.group(2)
    icon = body.split(' ', 1)[0]
    if body.startswith('**') and body.rstrip().endswith('**'):
        cur = {'depth': indent, 'tag': '', 'text': body.strip('*').strip(), 'evidence': []}
        nodes.append(cur)
    elif icon in TAG:
        tag = TAG[icon]
        text = body[len(LABEL[tag]):].lstrip(': ').strip() if body.startswith(LABEL[tag]) else body
        cur = {'depth': indent, 'tag': tag, 'text': text, 'evidence': []}
        nodes.append(cur)
    elif body.lstrip().startswith('[') and cur is not None:
        links, attrs = (body.split(' — ', 1) + [''])[:2]
        refs = [{'repo': a.split(':', 1)[0], 'path': a.split(':', 1)[1] if ':' in a else a, 'url': u}
                for a, u in LINK.findall(links)]
        cur['evidence'].append({'ref': [[r['repo'], r['path']] for r in refs],
                                'links': links.strip(), 'attrs': attrs.strip(),
                                'urls': [r['url'] for r in refs]})

json.dump(nodes, io.open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
roots = [n for n in nodes if n['depth'] == 0 and n['text'].startswith('ש')]
print('TREE.md  ->', OUT)
print('nodes            :', len(nodes))
print('evidence entries :', sum(len(n['evidence']) for n in nodes))
print('roots            :', len(roots))
for r in roots:
    print('   ', r['text'][:88])
