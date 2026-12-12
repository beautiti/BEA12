"""Collect every included machine-state content (Claude INCLUDE + agent INCLUDE), one row per distinct sha256,
with all locations, and dump its full text to tree/out/content/<sha12>.txt for reading."""
import csv, subprocess, io, gzip, tarfile, zipfile, zlib, os, collections, json
csv.field_size_limit(10**9)
K2 = '/home/user/Mor/Kiki2'; OUT = f'{K2}/tree/out'; os.makedirs(f'{OUT}/content', exist_ok=True)
REP = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
rows = collections.defaultdict(list)
for src, f in (('C', f'{K2}/out/ms_classified.tsv'), ('A', f'{K2}/agent/out/ag_classified.tsv')):
    for r in csv.DictReader(open(f), delimiter='\t'):
        if r['decision'] == 'INCLUDE' and r['sha256']:
            r['_src'] = src; rows[r['sha256']].append(r)
def blob(repo, h): return subprocess.run(['git', '-C', REP[repo], 'cat-file', 'blob', h], capture_output=True).stdout
def gun(b):
    d = zlib.decompressobj(16 + zlib.MAX_WBITS)
    try: return d.decompress(b)
    except Exception: return b''
def inner(data, member):
    for p in [x for x in member.split('!') if x]:
        if data[:2] == b'\x1f\x8b':
            u = gun(data)
            if u[257:262] == b'ustar':
                t = tarfile.open(fileobj=io.BytesIO(u))
                m = [m for m in t.getmembers() if m.name.lstrip('./') == p.lstrip('/').lstrip('./')]
                data = t.extractfile(m[0]).read() if m else b''
            else: data = u
        elif data[:2] == b'PK':
            try: data = zipfile.ZipFile(io.BytesIO(data)).read(p)
            except Exception: data = zipfile.ZipFile(io.BytesIO(data)).read(p.lstrip('/'))
        elif p == 'gz': data = gun(data)
    if data[:2] == b'\x1f\x8b': data = gun(data)
    return data
idx = []
for sh, L in rows.items():
    r = L[0]
    d = blob(r['repo'], r['blob'])
    if r['member']: d = inner(d, r['member'])
    ext = os.path.splitext((r['member'] or r['path']).split('!')[-1])[1].lower()
    if ext not in ('.cnf', '.drat') and not (r['member'] or r['path']).endswith(('.cnf.gz', '.drat.gz')):
        open(f'{OUT}/content/{sh[:12]}.txt', 'wb').write(d)
    locs = sorted({(x['repo'], x['path'] + ('!' + x['member'] if x['member'] else ''), x['link'], x['deleted_everywhere'], x['signed']) for x in L})
    idx.append({'sha12': sh[:12], 'by': ''.join(sorted({x['_src'] for x in L})), 'cat': sorted({x['category'] for x in L}),
                'name': os.path.basename((r['member'] or r['path']).split('!')[-1]), 'ext': ext, 'size': len(d), 'locs': locs})
json.dump(idx, open(f'{OUT}/included_index.json', 'w'), ensure_ascii=False, indent=0)
print(len(idx), 'distinct included contents;', collections.Counter(x['by'] for x in idx))
