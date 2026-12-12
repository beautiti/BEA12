"""Round 7: scan every blob in the full history of both repos (all refs + reflog), including inside binary
containers (zip/xlsx/docx, gz, tar, sqlite, pickle via pickletools disassembly only - never unpickled, npy header,
png text chunks), for 17 Mealy-transducer topics. Content-based, not filename-based.
usage: python3 -I scan.py <Mor> <Mor99> <out_dir>"""
import sys, os, re, io, zlib, gzip, zipfile, tarfile, sqlite3, tempfile, pickletools, subprocess, collections, json, struct
MOR, M99, OUT = sys.argv[1:4]
SKIP = ('Kiki2/tree/', 'Kiki2/tree_compare/', 'Kiki2/laws_review/main/', 'Kiki2/החרגות', 'Kiki2/out/', 'Kiki2/agent/mealy17/')
T = {
 '01_graph': r'state diagram|state graph|transition graph|transition diagram|גרף (ה)?מעברים|גרף (ה)?מצבים|דיאגרמת (ה)?מצבים|graphviz|digraph \w* *\{',
 '02_detector': r'sequence detector|\bdetector\b|גלאי|recogni[sz]er',
 '03_transition_table': r'transition table|state table|next[ -]state table|טבלת (ה)?מעברים|טבלת (ה)?מצבים|transition matrix',
 '04_transformation': r'moore.{0,40}mealy|mealy.{0,40}moore|מור.{0,20}מילי|מילי.{0,20}מור|טרנספורמציה',
 '05_optimization': r'minimi[sz]ation|minimal (dfa|automaton|machine|mealy)|hopcroft|myhill|brzozowski|מזעור|מינימיזציה|אופטימיזציה|minimum (number of )?states',
 '06_output_dependence': r'output function|פונקציית (ה)?פלט|תלות (ה)?פלט|output depends|λ_A|lambda_A|w\[q,a,y\]|δ_A/λ_A',
 '07_logic_circuit': r'flip[- ]?flop|logic circuit|logic gate|combinational|sequential circuit|מעגל לוגי|\bhardware\b|חומרה|\bFPGA\b|\bverilog\b|\bVHDL\b',
 '08_states_Q': r'\bQ\s*=\s*\{|set of states|קבוצת (ה)?מצבים|מצבים \(Q\)|states \(Q\)|\|Q\|',
 '09_language_equivalence': r'language equivalen|equivalent (machines|automata|transducers)|שקילות (של )?(שפות|תרגומים)|translation equivalen|trace equivalen|bisimul',
 '10_q0': r'\bq0\b|q₀|q_0\b|q_\{0\}|initial state|start state|מצב (ה)?התחלה|מצב התחלתי',
 '11_lambda_hat': r'λ̂|\\hat\{?\\lambda|lambda_hat|extended output|output string|מחרוזת (ה)?פלט|\|w\|\s*=\s*n',
 '12_edge_label_a_b': r'\ba\s*/\s*b\b|input\s*/\s*output label|תווית .{0,20}קשת|edge label|arc label|\b\w\s*/\s*\w\s*->',
 '13_equivalence_P0': r'\bP₀|\bP_0\b|\bP0\b.{0,30}(partition|חלוק)|0-equivalen|equivalent states|state equivalen|מצבים שקולים|שקילות מצבים',
 '14_k_equivalence': r'k-equivalen|\bP_k\b|P_\{k\}|Pₖ|k-שקילות|partition refinement|moore.{0,10}(algorithm|partition)',
 '15_state_assignment': r'state assignment|state encoding|one[- ]hot|gray code|הקצאת (ה)?מצבים|קידוד (ה)?מצבים|encode (the )?states',
 '16_sync_faults': r'glitch|hazard|race condition|metastab|synchronous fault|תקל(ה|ות) סי?נכרוני|clock skew|setup time|hold time',
 '17_response_delay': r'propagation delay|response delay|response time|\blatency\b|השהי(י)?ה|השהיות|one[- ]step delay|delayed output|unit delay',
}
RX = {k: re.compile(v, re.I) for k, v in T.items()}
ANY = re.compile('|'.join(f'(?:{v})' for v in T.values()), re.I)
COUNT = [0]
hits = collections.defaultdict(list); binlog = []; seen = set()
def scan_text(repo, blob, path, member, data):
    try: txt = data.decode('utf-8')
    except UnicodeDecodeError: txt = data.decode('latin-1')
    if not ANY.search(txt): return
    lines = [l[:5000] for l in txt.splitlines() if ANY.search(l[:5000])] if len(txt) < 200_000 else None
    if lines is None:
        idx = [(i, l[:5000]) for i, l in enumerate(txt.splitlines(), 1) if ANY.search(l[:5000])]
    else:
        idx = [(i, l[:5000]) for i, l in enumerate(txt.splitlines(), 1) if ANY.search(l[:5000])]
    for k, rx in RX.items():
        n = 0
        for i, l in idx:
            if rx.search(l):
                hits[k].append((repo, blob, path, member, i, l.strip()[:300])); n += 1
                if n >= 8: break
def istext(b): return b[:4096].count(b'\0') == 0
def container(repo, blob, path, data, member='', depth=0):
    if depth > 3: return
    kind = None
    try:
        if data[:4] == b'PK\x03\x04':
            kind = 'zip'; z = zipfile.ZipFile(io.BytesIO(data)); names = z.namelist()
            binlog.append((repo, blob, path, member, kind, f'{len(names)} members: ' + '; '.join(names[:12])))
            for nm in names:
                if nm.endswith('/'): continue
                info = z.getinfo(nm)
                if info.file_size > 60_000_000: continue
                d = z.read(nm); handle(repo, blob, path, d, (member + '!' if member else '') + nm, depth + 1)
        elif data[:2] == b'\x1f\x8b':
            kind = 'gz'; d = zlib.decompressobj(31); out = d.decompress(data, 80_000_000) if not path.endswith('.drat.gz') else d.decompress(data, 1000)
            binlog.append((repo, blob, path, member, kind, f'{len(out)} bytes decompressed{" (partial)" if not d.eof else ""}'))
            if path.endswith('.drat.gz'): return
            handle(repo, blob, path, out, (member + '!' if member else '') + '[gunzip]', depth + 1)
        elif data[:16] == b'SQLite format 3\x00':
            kind = 'sqlite'
            with tempfile.NamedTemporaryFile(suffix='.sqlite', delete=False) as f: f.write(data); fn = f.name
            con = sqlite3.connect(f'file:{fn}?mode=ro', uri=True); tabs = [r[0] for r in con.execute("select name from sqlite_master where type='table'")]
            buf = []
            for t in tabs:
                rows = con.execute(f'select * from "{t}"').fetchall(); buf.append(f'## table {t}: {len(rows)} rows')
                buf += ['\t'.join(map(str, r)) for r in rows[:200000]]
            con.close(); os.unlink(fn)
            binlog.append((repo, blob, path, member, kind, f'tables: {tabs}'))
            scan_text(repo, blob, path, member + '[sqlite]', '\n'.join(buf).encode())
        elif path.endswith(('.pkl', '.pickle')) or data[:2] in (b'\x80\x04', b'\x80\x05', b'\x80\x03'):
            kind = 'pickle'; s = io.StringIO()
            try: pickletools.dis(data, out=s)
            except Exception as e: s.write(f'(dis error {e})')
            strs = re.findall(r"(?:BINUNICODE|SHORT_BINUNICODE|UNICODE|SHORT_BINSTRING)\s+'(.*)'", s.getvalue())
            binlog.append((repo, blob, path, member, kind, f'{len(data)} bytes; {len(strs)} strings; first: ' + ', '.join(strs[:10])))
            scan_text(repo, blob, path, member + '[pickletools]', '\n'.join(strs).encode())
        elif data[:6] == b'\x93NUMPY':
            kind = 'npy'; hl = struct.unpack('<H', data[8:10])[0]; hdr = data[10:10 + hl].decode('latin-1').strip()
            binlog.append((repo, blob, path, member, kind, hdr))
        elif data[:8] == b'\x89PNG\r\n\x1a\n':
            kind = 'png'; w, h = struct.unpack('>II', data[16:24]); texts = []; i = 8
            while i < len(data):
                ln = struct.unpack('>I', data[i:i + 4])[0]; ct = data[i + 4:i + 8]
                if ct in (b'tEXt', b'iTXt', b'zTXt'): texts.append(data[i + 8:i + 8 + ln][:200].decode('latin-1'))
                i += 12 + ln
            binlog.append((repo, blob, path, member, kind, f'{w}x{h}; text chunks: {texts[:3]}'))
            if texts: scan_text(repo, blob, path, member + '[png-text]', '\n'.join(texts).encode())
        elif path.endswith('.tar') or data[257:262] == b'ustar':
            kind = 'tar'; tf = tarfile.open(fileobj=io.BytesIO(data)); ms = [m for m in tf.getmembers() if m.isfile()]
            binlog.append((repo, blob, path, member, kind, f'{len(ms)} members'))
            for m in ms: handle(repo, blob, path, tf.extractfile(m).read(), (member + '!' if member else '') + m.name, depth + 1)
    except Exception as e:
        binlog.append((repo, blob, path, member, kind or '?', f'ERROR {type(e).__name__}: {e}'[:200]))
    return kind
def handle(repo, blob, path, data, member='', depth=0):
    if container(repo, blob, path, data, member, depth): return
    nm = (member or path).lower()
    if istext(data): scan_text(repo, blob, path, member, data[:30_000_000])
    else:
        binlog.append((repo, blob, path, member, 'binary-other', f'{len(data)} bytes, magic {data[:8]!r}'))
for repo, d in [('Mor', MOR), ('Mor99', M99)]:
    objs = subprocess.run(['git', '-C', d, '-c', 'core.quotePath=false', 'rev-list', '--all', '--reflog', '--objects'], capture_output=True, text=True).stdout.splitlines()
    first = {}
    for l in objs:
        p = l.split(' ', 1)
        if len(p) == 2 and p[0] not in first: first[p[0]] = p[1]
    shas = list(first)
    chk = subprocess.run(['git', '-C', d, 'cat-file', '--batch-check'], input='\n'.join(shas), capture_output=True, text=True).stdout.splitlines()
    blobs = [l.split()[0] for l in chk if l.split()[1] == 'blob']
    blobs = [b for b in blobs if not first[b].startswith(SKIP)]
    print(repo, 'blobs', len(blobs), flush=True)
    proc = subprocess.Popen(['git', '-C', d, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for b in blobs:
        proc.stdin.write((b + '\n').encode()); proc.stdin.flush()
        hdr = proc.stdout.readline().split(); size = int(hdr[2]); data = proc.stdout.read(size); proc.stdout.read(1)
        handle(repo, b, first[b], data)
        COUNT[0] += 1
        if COUNT[0] % 500 == 0: print(repo, COUNT[0], first[b][:80], flush=True)
    proc.stdin.close(); proc.wait()
with open(os.path.join(OUT, 'hits.tsv'), 'w', encoding='utf-8') as f:
    f.write('topic\trepo\tblob\tfirst_path\tmember\tline\ttext\n')
    for k in sorted(hits):
        for r in hits[k]: f.write(k + '\t' + '\t'.join(str(x).replace('\t', ' ') for x in r) + '\n')
with open(os.path.join(OUT, 'binaries.tsv'), 'w', encoding='utf-8') as f:
    f.write('repo\tblob\tfirst_path\tmember\tkind\tcontent\n')
    for r in binlog: f.write('\t'.join(str(x).replace('\t', ' ').replace('\n', ' ') for x in r) + '\n')
print({k: (len(v), len({x[1] for x in v})) for k, v in sorted(hits.items())})
print('binary entries', len(binlog), collections.Counter(r[4] for r in binlog))
