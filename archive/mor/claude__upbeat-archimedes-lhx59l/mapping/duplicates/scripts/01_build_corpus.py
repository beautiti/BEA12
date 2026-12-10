#!/usr/bin/env python3
"""01_build_corpus.py  (auditor script)
Enumerate EVERY blob reachable from ANY ref (all branches, all history) in both repos,
record every (repo, commit, date, session, path) where it appears, extract text blobs
and text members of ZIP blobs into corpus/<sha>[__member-hash].txt.

Outputs (in OUT dir):
  blob_index.tsv  : repo, blob, path, zip_member, first_commit, first_date, last_date,
                    n_commits, sessions(;), branches_at_tip(;), corpus_file, size
Rules (mine, auditor):
  * text = extension in TEXT_EXT, or (no ext) and decodes as utf-8 without NUL.
  * ZIP members: same text rule; member id = sha1(blob+member).
  * Session = any 'claude.ai/code/session_XXXX' string in the commit message.
"""
import subprocess, os, sys, re, hashlib, zipfile, io, collections

REPOS = {'Mor': '/home/user/Mor', 'mor99': '/home/user/mor99'}
OUT = sys.argv[1]
CORPUS = os.path.join(OUT, 'corpus')
os.makedirs(CORPUS, exist_ok=True)
TEXT_EXT = {'md','txt','tex','html','htm','py','json','tsv','csv','out','log','ipynb',
            'yaml','yml','sh','js','css','svg','xml','r','sql','toml','ini','cfg','rst','sig','jsonl','dot','gp','mmd'}
SESS = re.compile(r'claude\.ai/code/(session_[A-Za-z0-9]+)')

def git(repo, *args, inp=None):
    return subprocess.run(['git', '-C', repo] + list(args), input=inp,
                          capture_output=True, check=True).stdout

def ext_of(p):
    b = os.path.basename(p)
    return b.rsplit('.', 1)[1].lower() if '.' in b else ''

def is_text(path, data):
    e = ext_of(path)
    if e in TEXT_EXT: return True
    if e == '' and b'\0' not in data[:4096]:
        try: data[:65536].decode('utf-8'); return True
        except UnicodeDecodeError: return False
    return False

rows = []
for rname, rpath in REPOS.items():
    # commit metadata
    meta = {}
    raw = git(rpath, 'log', '--all', '--format=%H%x1f%aI%x1f%B%x1e').decode('utf-8', 'replace')
    for rec in raw.split('\x1e'):
        rec = rec.strip('\n')
        if not rec: continue
        h, d, body = rec.split('\x1f', 2)
        meta[h] = (d, ';'.join(sorted(set(SESS.findall(body)))))
    # blob -> appearances (via raw diffs, all commits, merges with -m)
    app = collections.defaultdict(list)  # (blob,path) -> [commit]
    raw = git(rpath, 'log', '--all', '-m', '--raw', '--no-abbrev', '--no-renames',
              '--format=C %H').decode('utf-8', 'replace')
    cur = None
    for ln in raw.splitlines():
        if ln.startswith('C '): cur = ln[2:].strip(); continue
        if ln.startswith(':'):
            a, path = ln.split('\t', 1)
            parts = a.split()
            nb = parts[3]
            if set(nb) == {'0'}: continue
            app[(nb, path)].append(cur)
    # also every blob from rev-list --objects (catches root-commit blobs etc.)
    for ln in git(rpath, 'rev-list', '--all', '--objects').decode('utf-8', 'replace').splitlines():
        sp = ln.split(' ', 1)
        if len(sp) == 2 and (sp[0], sp[1]) not in app:
            app[(sp[0], sp[1])] = app.get((sp[0], sp[1]), [])
    # types
    keys = list(app.keys())
    shas = sorted(set(k[0] for k in keys))
    chk = git(rpath, 'cat-file', '--batch-check', inp=('\n'.join(shas) + '\n').encode()).decode().splitlines()
    typ = {l.split()[0]: (l.split()[1], int(l.split()[2])) for l in chk if len(l.split()) >= 3}
    # tip branches
    tips = collections.defaultdict(set)
    for ref in git(rpath, 'for-each-ref', '--format=%(refname:short)', 'refs/heads', 'refs/remotes/origin').decode().split():
        for ln in git(rpath, 'ls-tree', '-r', ref).decode('utf-8', 'replace').splitlines():
            m, t, s_p = ln.split(' ', 2)
            s, p = s_p.split('\t', 1)
            tips[(s, p)].add(ref)
    done = {}
    for (sha, path) in keys:
        if typ.get(sha, ('x',))[0] != 'blob': continue
        size = typ[sha][1]
        commits = app[(sha, path)]
        dates = sorted(meta[c][0] for c in commits if c in meta)
        sess = sorted(set(s for c in commits if c in meta for s in meta[c][1].split(';') if s))
        first_c = ''
        if commits:
            first_c = min(commits, key=lambda c: meta.get(c, ('9',))[0])
        br = ';'.join(sorted(tips.get((sha, path), [])))
        base = [rname, sha, path, '', first_c[:10], dates[0] if dates else '', dates[-1] if dates else '',
                str(len(set(commits))), ';'.join(sess), br]
        e = ext_of(path)
        if e == 'zip':
            if sha not in done:
                done[sha] = git(rpath, 'cat-file', 'blob', sha)
            try:
                z = zipfile.ZipFile(io.BytesIO(done[sha]))
            except Exception:
                continue
            for zi in z.infolist():
                if zi.is_dir(): continue
                d = z.read(zi)
                if not is_text(zi.filename, d): continue
                mid = hashlib.sha1(d).hexdigest()
                fn = os.path.join(CORPUS, mid + '.txt')
                if not os.path.exists(fn):
                    open(fn, 'wb').write(d)
                r = list(base); r[3] = zi.filename
                rows.append(r + [mid, str(len(d))])
            continue
        if size > 30_000_000: continue
        fn = os.path.join(CORPUS, sha + '.txt')
        if not os.path.exists(fn):
            d = git(rpath, 'cat-file', 'blob', sha)
            if not is_text(path, d): continue
            open(fn, 'wb').write(d)
        rows.append(base + [sha, str(size)])

with open(os.path.join(OUT, 'blob_index.tsv'), 'w') as f:
    f.write('repo\tblob\tpath\tzip_member\tfirst_commit\tfirst_date\tlast_date\tn_commits\tsessions\tbranches_at_tip\tcorpus_id\tsize\n')
    for r in rows:
        f.write('\t'.join(x.replace('\t', ' ').replace('\n', ' ') for x in r) + '\n')
print('rows', len(rows), 'unique corpus files', len(os.listdir(CORPUS)))
