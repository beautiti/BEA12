#!/usr/bin/env python3
"""Compare every member of a zip/tar.gz to the files in the repository by SHA-256.
Prints: members, matched (identical copy exists somewhere in repo), unmatched list."""
import hashlib, json, os, sys, tarfile, zipfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
inv = json.load(open(os.path.join(ROOT, 'mapping', 'inventory.json'), encoding='utf-8'))
by_hash = {}
for r in inv:
    by_hash.setdefault(r['sha256'], []).append(r['path'])
arc = sys.argv[1]
out = {'archive': arc, 'members': 0, 'matched': [], 'unmatched': []}
def handle(name, data):
    out['members'] += 1
    h = hashlib.sha256(data).hexdigest()
    if h in by_hash:
        out['matched'].append([name, by_hash[h][0]])
    else:
        out['unmatched'].append([name, len(data), h])
if arc.endswith('.zip'):
    with zipfile.ZipFile(os.path.join(ROOT, arc)) as z:
        for i in z.infolist():
            if not i.is_dir():
                handle(i.filename, z.read(i))
else:
    with tarfile.open(os.path.join(ROOT, arc)) as t:
        for m in t.getmembers():
            if m.isfile():
                handle(m.name, t.extractfile(m).read())
dst = os.path.join(ROOT, 'mapping', 'archives', os.path.basename(arc) + '.json')
os.makedirs(os.path.dirname(dst), exist_ok=True)
json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"{out['members']} members, {len(out['matched'])} identical copy in repo, {len(out['unmatched'])} without copy -> {dst}")
