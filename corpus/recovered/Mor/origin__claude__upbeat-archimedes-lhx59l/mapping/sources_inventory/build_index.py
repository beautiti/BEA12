"""Fresh index of every file in every remote branch of Mor and mor99, including ZIP members.
Writes index.tsv (repo, branch, commit, path, zip_member, blob, size) and extracts each unique text blob once to <out>/<blob>.<ext>.
Excluded: path prefix 'mapping/' on branch claude/upbeat-archimedes-lhx59l (my own outputs in this session)."""
import subprocess, zipfile, io, hashlib, sys, csv, os, collections
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
TEXT = ('.md', '.txt', '.tex', '.html', '.htm', '.out', '.log', '.rst', '.py', '.json', '.tsv', '.csv', '.yaml', '.yml', '.sh', '.ipynb')
def sha(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
rows, seen = [], set()
def keep(path, data, h):
    ext = os.path.splitext(path.lower())[1]
    if ext in TEXT and h not in seen:
        seen.add(h); open(os.path.join(out, h + ext), 'wb').write(data)
for repo in ['/home/user/Mor', '/home/user/mor99']:
    rn = os.path.basename(repo)
    refs = [l.split() for l in subprocess.check_output(['git', '-C', repo, 'for-each-ref', '--format=%(refname:short) %(objectname)', 'refs/remotes/origin']).decode().splitlines()]
    for ref, commit in refs:
        if ref == 'origin' or ref.endswith('/HEAD'): continue
        br = ref.split('/', 1)[1]
        for l in subprocess.check_output(['git', '-C', repo, 'ls-tree', '-r', '-l', ref]).decode('utf-8', 'surrogateescape').splitlines():
            meta, path = l.split('\t', 1); m, t, h, sz = meta.split()
            if t != 'blob': continue
            if br == 'claude/upbeat-archimedes-lhx59l' and path.startswith('mapping/'): continue
            rows.append((rn, br, commit[:7], path, '', h, sz))
            ext = os.path.splitext(path.lower())[1]
            if ext in TEXT or ext == '.zip':
                data = subprocess.check_output(['git', '-C', repo, 'cat-file', 'blob', h])
                if ext == '.zip':
                    try:
                        zf = zipfile.ZipFile(io.BytesIO(data))
                        for i in zf.infolist():
                            if i.is_dir(): continue
                            d = zf.read(i); hh = sha(d); rows.append((rn, br, commit[:7], path, i.filename, hh, len(d))); keep(i.filename, d, hh)
                    except Exception as e: print('BADZIP', rn, br, path, e, file=sys.stderr)
                else: keep(path, data, h)
with open('index.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['repo', 'branch', 'commit', 'path', 'zip_member', 'blob', 'size']); w.writerows(rows)
print('entries', len(rows), 'unique blobs', len({r[5] for r in rows}), 'unique text blobs extracted', len(seen))
