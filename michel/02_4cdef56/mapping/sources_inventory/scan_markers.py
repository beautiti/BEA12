"""Mark every line in the unique text corpus that uses a word that names a law, definition or constraint.
The marker list is mine (MARKERS below); each line is reported with the marker that matched, so another list can be substituted.
Output: marker_lines.tsv (blob, ext, line, marker, text) and files_by_markers.tsv (blob, ext, n_lines per marker, total, paths)."""
import os, re, csv, sys, collections as co
C = sys.argv[1]
MARKERS = {
 'he_law': r'חוק|חוקי', 'he_def': r'הגדרה|הגדרות|מוגדר', 'he_constraint': r'אילוץ|אילוצי|אילוצים', 'he_theorem': r'משפט\s*\d|משפט:|\*\*משפט',
 'he_lemma': r'למה\s*\d|למה:', 'he_axiom': r'אקסיומ', 'he_rule': r'\bכלל\b|כללי',
 'en_law': r'\b[Ll]aws?\b', 'en_def': r'\b[Dd]efinitions?\b|\bdefined as\b', 'en_constraint': r'\b[Cc]onstraints?\b', 'en_theorem': r'\b[Tt]heorem\b',
 'en_lemma': r'\b[Ll]emma\b', 'en_axiom': r'\b[Aa]xiom', 'en_invariant': r'\b[Ii]nvariant',
 'token': r'\b(?:ZT[1-4]|Z[1-4]|M[1-4]|SH[1-5]|YC[12]|AP1|DN1|A1[ab]?|Y[12])\b',
}
RX = {k: re.compile(v) for k, v in MARKERS.items()}
idx = co.defaultdict(list)
for r in csv.DictReader(open('index.tsv'), delimiter='\t'): idx[r['blob']].append(f"{r['repo']}:{r['branch']}:{r['path']}" + (f"!{r['zip_member']}" if r['zip_member'] else ''))
ml = open('marker_lines.tsv', 'w'); ml.write('blob\text\tline\tmarkers\ttext\n'); files = []
for fn in sorted(os.listdir(C)):
    b, ext = fn.split('.', 1)
    try: lines = open(os.path.join(C, fn), encoding='utf-8').read().split('\n')
    except UnicodeDecodeError: lines = open(os.path.join(C, fn), encoding='latin-1').read().split('\n')
    cnt = co.Counter()
    for i, t in enumerate(lines, 1):
        hit = [k for k, rx in RX.items() if rx.search(t)]
        if hit:
            for k in hit: cnt[k] += 1
            cnt['_lines'] += 1
            ml.write(f"{b}\t{ext}\t{i}\t{','.join(hit)}\t{t.strip()[:400].replace(chr(9), ' ')}\n")
    files.append(dict(blob=b, ext=ext, n_lines=len(lines), marker_lines=cnt['_lines'], **{k: cnt[k] for k in MARKERS}, n_paths=len(idx[b]), first_path=idx[b][0] if idx[b] else ''))
files.sort(key=lambda d: -d['marker_lines'])
with open('files_by_markers.tsv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(files[0]), delimiter='\t'); w.writeheader(); w.writerows(files)
tot = co.Counter(d['ext'] for d in files if d['marker_lines'])
print('files with >=1 marker line:', sum(1 for d in files if d['marker_lines']), 'of', len(files), dict(tot))
print('marker lines total:', sum(d['marker_lines'] for d in files))
for th in (1, 5, 20, 50):
    print(f'>= {th}:', co.Counter(d['ext'] for d in files if d['marker_lines'] >= th))
