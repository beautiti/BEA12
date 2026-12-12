# Deep-open binaries listed in out/binaries.tsv: PDF text (pdftotext) + topic regexes,
# full DRAT line count and last lemma, CNF header and comment lines, npy value statistics.
# Usage: python3 -I open_binaries.py MOR MOR99 OUTDIR
import sys, os, re, csv, gzip, io, subprocess, tempfile, collections
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'scan.py'), encoding='utf-8').read()
ns = {}; exec(src.split('ANY =')[0].split('import sys')[0] + 'import re\n' + src[src.index('T = {'):src.index('ANY =')], ns)
T = {k: re.compile(v, re.I) for k, v in ns['T'].items()}
repos = {'Mor': sys.argv[1], 'Mor99': sys.argv[2]}; out = sys.argv[3]
csv.field_size_limit(10**9)
rows = list(csv.reader(open(os.path.join(out, 'binaries.tsv'), encoding='utf-8'), delimiter='\t'))[1:]
seen = set(); deep = []; ph = []
def blob(repo, b): return subprocess.run(['git', '-C', repos[repo], 'cat-file', 'blob', b], capture_output=True).stdout
for r in rows:
    repo, b, path = r[0], r[1], r[2]
    if r[3]: continue
    key = (b, path.rsplit('.', 2)[-1])
    if b in seen: continue
    if path.endswith('.pdf'):
        seen.add(b); data = blob(repo, b)
        with tempfile.NamedTemporaryFile(suffix='.pdf') as f:
            f.write(data); f.flush()
            txt = subprocess.run(['pdftotext', '-layout', f.name, '-'], capture_output=True).stdout.decode('utf-8', 'replace')
        lines = txt.splitlines(); n = collections.Counter()
        for i, ln in enumerate(lines, 1):
            for k, rx in T.items():
                if rx.search(ln) and n[k] < 8:
                    n[k] += 1; ph.append([k, repo, b, path, str(i), ln.strip()[:400]])
        deep.append([repo, b, path, 'pdf', f'{len(lines)} text lines; topic hits {dict(n)}'])
    elif path.endswith('.drat.gz'):
        seen.add(b); data = blob(repo, b)
        nl = 0; nd = 0; last = b''
        note = ''; first = b''
        try:
            with gzip.GzipFile(fileobj=io.BytesIO(data)) as g:
                for ln in g:
                    if nl == 0: first = ln[:40]
                    nl += 1
                    if ln.startswith(b'd '): nd += 1
                    last = ln
        except EOFError:
            note = ' (gzip stream truncated in this blob)'
        fmt = 'text' if first[:1] in b'-0123456789d ' else 'binary-DRAT?'
        deep.append([repo, b, path, 'drat', f'format {fmt}; {nl} proof lines, {nd} deletions, {nl-nd} lemmas; last line {last.strip()[:60]!r}{note}'])
    elif path.endswith('.cnf.gz'):
        seen.add(b); data = blob(repo, b)
        hdr = ''; com = []
        try:
          with gzip.GzipFile(fileobj=io.BytesIO(data)) as g:
            for ln in g:
                if ln.startswith(b'c'):
                    if len(com) < 5: com.append(ln.decode('utf-8', 'replace').strip()[:150])
                elif ln.startswith(b'p'):
                    hdr = ln.decode().strip(); break
        except EOFError:
            com.append('gzip stream truncated in this blob')
        deep.append([repo, b, path, 'cnf', f'header {hdr!r}; comments {com}'])
    elif path.endswith('.npy'):
        seen.add(b); data = blob(repo, b)
        try:
            import numpy as np
            a = np.load(io.BytesIO(data), allow_pickle=False)
            v, c = np.unique(a, return_counts=True)
            deep.append([repo, b, path, 'npy', f'shape {a.shape} dtype {a.dtype} min {a.min()} max {a.max()} distinct {len(v)} top {list(zip(v[:8].tolist(), c[:8].tolist()))}'])
        except Exception as e:
            deep.append([repo, b, path, 'npy', f'error {e}'])
with open(os.path.join(out, 'binaries_deep.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['repo', 'blob', 'path', 'kind', 'content']); w.writerows(deep)
with open(os.path.join(out, 'pdf_hits.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['topic', 'repo', 'blob', 'path', 'line', 'text']); w.writerows(ph)
print('deep', collections.Counter(d[3] for d in deep), 'pdf hits', collections.Counter(p[0] for p in ph))
