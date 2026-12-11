"""Round 2 (E): search for the K=13 free-start proof files k13_v0_free_canon.{cnf,drat} and k13_v2_free_canon.{cnf,drat}.

Known facts (robot/automata/out/a2_k13_proof.txt, commit 030e52a, deleted branch Mor:Titi):
  v0 cls=canon K=13 reset=free ... clauses=565228 -> UNSAT ; v2 ... clauses=566541 -> UNSAT
  written to /tmp/claude-0/-home-user/e40220be-.../scratchpad/auto/proof/k13_v{0,2}_free_canon.{cnf,drat}
  DIMACS header written by a2_mealy.py: "p cnf {P.top} {len(cl)}"  ->  p cnf <vars> 565228 / p cnf <vars> 566541
  RUP check (a5_open_out.txt): lemmas checked 330518 (v0) / 412002 (v2)

Scope: EVERY object in both object databases (git cat-file --batch-all-objects: reachable from any ref incl.
refs/pull, refs/agentpull, refs/agentsha, AND unreachable/dangling objects), every archive member recursively
(zip/tar/tgz/gz/bz2/xz, truncated gz decompressed as far as possible).
Per object / member it records:
  * any DIMACS header 'p cnf V C' (first 4 KiB) -> V, C, and whether C is 565228 or 566541
  * any of the byte strings: free_canon, e40220be, 565228, 566541, 330518, 412002, auto/proof
  * every path/member name containing free_canon / k13_v0 / k13_v2
Writes round2/out/k13_hits.tsv and round2/out/k13_dimacs_headers.tsv (every CNF header in both repos).
"""
import subprocess, sys, os, io, re, zipfile, tarfile, gzip, zlib, bz2, lzma, hashlib
OUT = '/home/user/Mor/Kiki2/agent/round2/out'
REPOS = {'Mor': '/home/user/Mor', 'Mor99': '/home/user/mor99'}
NEEDLES = [b'free_canon', b'e40220be', b'565228', b'566541', b'330518', b'412002', b'auto/proof']
HDR = re.compile(rb'^p\s+cnf\s+(\d+)\s+(\d+)', re.M | re.I)
SHARD, NSH = int(os.environ.get('SHARD', '0')), int(os.environ.get('NSHARD', '1'))

def gunz(d):
    try: return gzip.decompress(d), ''
    except Exception as e:
        o = zlib.decompressobj(16 + zlib.MAX_WBITS)
        try: return o.decompress(d), f'truncated({type(e).__name__})'
        except Exception: return b'', 'gz-error'

def members(name, data, depth=0):
    low = name.lower()
    try:
        if data[:4] == b'PK\x03\x04' and not low.endswith(('.docx', '.xlsx', '.pptx')):
            z = zipfile.ZipFile(io.BytesIO(data))
            for i in z.infolist():
                if i.is_dir(): continue
                b = z.read(i); yield i.filename, b, ''
                if depth < 6: yield from ((i.filename + '!/' + m, x, n) for m, x, n in members(i.filename, b, depth + 1))
        elif data[:2] == b'\x1f\x8b':
            b, note = gunz(data); inner = name.rsplit('/', 1)[-1]
            inner = inner[:-3] if inner.lower().endswith('.gz') else inner[:-4] if inner.lower().endswith('.tgz') else inner + '.ungz'
            try:
                t = tarfile.open(fileobj=io.BytesIO(b), mode='r:')
                for m in t.getmembers():
                    if m.isfile():
                        x = t.extractfile(m).read(); yield m.name, x, note
                        if depth < 6: yield from ((m.name + '!/' + mm, xx, nn) for mm, xx, nn in members(m.name, x, depth + 1))
                return
            except Exception:
                pass
            yield inner, b, note
            if depth < 6: yield from ((inner + '!/' + m, x, n) for m, x, n in members(inner, b, depth + 1))
        elif data[:3] == b'BZh':
            yield name + '.unbz2', bz2.decompress(data), ''
        elif data[:6] == b'\xfd7zXZ\x00':
            yield name + '.unxz', lzma.decompress(data), ''
        elif data[257:262] == b'ustar':
            t = tarfile.open(fileobj=io.BytesIO(data), mode='r:')
            for m in t.getmembers():
                if m.isfile(): yield m.name, t.extractfile(m).read(), ''
    except Exception as e:
        yield '__ERROR__', b'', f'{type(e).__name__}: {str(e)[:60]}'

def paths_of(repo):
    """blob sha -> set of paths, from rev-list --all --objects (reachable objects only)"""
    p = {}
    for l in subprocess.run(['git', '-c', 'core.quotePath=false', '-C', repo, 'rev-list', '--all', '--objects'], capture_output=True, text=True).stdout.splitlines():
        if ' ' in l:
            s, n = l.split(' ', 1); p.setdefault(s, set()).add(n)
    return p

hits, hdrs = [], []
def look(rn, sha, loc, data, note):
    h = HDR.search(data[:4096])
    if h:
        v, c = int(h.group(1)), int(h.group(2))
        hdrs.append((rn, sha, loc, str(v), str(c), str(len(data)), note, 'MATCH' if c in (565228, 566541) else ''))
    for n in NEEDLES:
        i = data.find(n)
        if i >= 0:
            ctx = data[max(0, i - 80):i + 80].decode('utf-8', 'replace').replace('\n', ' ').replace('\t', ' ')
            hits.append((rn, sha, loc, n.decode(), note, ctx))
    if re.search(r'free_canon|k13_v0|k13_v2', loc, re.I):
        hits.append((rn, sha, loc, 'NAME', note, ''))

for rn, repo in REPOS.items():
    P = paths_of(repo)
    objs = [l.split() for l in subprocess.run(['git', '-C', repo, 'cat-file', '--batch-all-objects', '--batch-check'], capture_output=True, text=True).stdout.splitlines()]
    blobs = [o[0] for o in objs if o[1] == 'blob' and int(o[0][:6], 16) % NSH == SHARD]
    cat = subprocess.Popen(['git', '-C', repo, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for k, sha in enumerate(blobs):
        cat.stdin.write(sha.encode() + b'\n'); cat.stdin.flush()
        hd = cat.stdout.readline().split(); data = cat.stdout.read(int(hd[2])); cat.stdout.read(1)
        names = sorted(P.get(sha, {'(UNREACHABLE: no path)'}))
        loc = names[0] + (f' (+{len(names)-1} paths)' if len(names) > 1 else '')
        look(rn, sha, loc, data, '')
        for mp, mb, note in members(names[0], data):
            look(rn, sha, loc + '!/' + mp, mb, note)
        if k % 1000 == 0: print(f'[{SHARD}] {rn} {k}/{len(blobs)}', flush=True)
import pickle
pickle.dump((hits, hdrs), open(f'{OUT}/k13_shard{SHARD}.pkl', 'wb'))
print(f'[{SHARD}] done', flush=True)
