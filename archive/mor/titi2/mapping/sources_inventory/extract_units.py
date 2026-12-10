"""Extract law/definition/constraint UNITS from the md/txt/out/log/tex corpus (html skipped only when an identical-text md exists? no: html kept, flagged).
A unit is one of (the patterns are mine, listed here in full):
  T  table row whose first non-empty cell is an identifier: letters+digits (G1, ZT3, M4, SH2, I.1, III.5, V023, E10, P9, L1, N17, D-1, chk-[I5], Fac4 ...)
     or a section-style number (6.10, 3.2)
  H  heading (#...) or bold lead (**...**) containing a definition/law/theorem/lemma/axiom/constraint word with a number or a token
  B  bullet/line starting with an identifier followed by ':' or '—'
For each unit: source (blob, all paths), line, id, text, status words found on the line ([...] tags), population words found (S1..S11, 1,749, 4,558, all regimes, S11 ...)."""
import os, re, csv, sys, collections as co
C = sys.argv[1]
ID = r'(?:chk-\[[A-Z0-9]+\]|[A-Z][A-Za-z]{0,3}[-_]?\d+[a-z′\']?(?:[.–-]\d+)?|[IVX]{1,4}\.\d+[a-z]?|\d{1,2}\.\d{1,2}[a-zא-ת]?|[A-Z]{1,3}\d?_[a-z]+)'
RT = re.compile(r'^\s*\|\s*\**‏?(' + ID + r')\**\s*\|')
WORD = r'(?:חוק|הגדרה|משפט|למה|אקסיומ|אילוץ|כלל|Law|Definition|Theorem|Lemma|Axiom|Constraint|Corollary|Proposition)'
RH = re.compile(r'^\s*(?:#{1,6}\s*|\*\*|-\s*\*\*)(.{0,40}?' + WORD + r'[^|]{0,120})')
RB = re.compile(r'^\s*[-*]?\s*\**‏?(' + ID + r')\**\s*[:—]\s')
TAG = re.compile(r'\[[^\]\n]{1,80}\]')
POP = re.compile(r'\bS(?:1[01]|[1-9])(?:\s*[–-]\s*S?(?:1[01]|[1-9]))?\b|\b(?:1,?749|1,?748|4,?558|4,?557|4,?547|3,?404)\b|כל המשטרים|כל הרשומות|all regimes|all records')
idx = co.defaultdict(list)
for r in csv.DictReader(open('index.tsv'), delimiter='\t'): idx[r['blob']].append(f"{r['repo']}:{r['branch']}:{r['path']}" + (f"!{r['zip_member']}" if r['zip_member'] else ''))
units = []
for fn in sorted(os.listdir(C)):
    b, ext = fn.split('.', 1)
    if ext not in ('md', 'txt', 'out', 'log', 'tex', 'html'): continue
    txt = open(os.path.join(C, fn), encoding='utf-8', errors='replace').read()
    if ext == 'html': txt = re.sub(r'<tr[^>]*>', '\n|', re.sub(r'</t[dh]>', '|', txt)); txt = re.sub(r'<[^>]+>', '', txt)
    for i, t in enumerate(txt.split('\n'), 1):
        kind = uid = None
        m = RT.match(t)
        if m: kind, uid = 'T', m.group(1)
        else:
            m = RH.match(t)
            if m: kind, uid = 'H', ''
            else:
                m = RB.match(t)
                if m: kind, uid = 'B', m.group(1)
        if not kind: continue
        units.append(dict(blob=b, ext=ext, line=i, kind=kind, id=uid, tags=' '.join(TAG.findall(t))[:200],
                          population=' '.join(sorted(set(POP.findall(t))))[:120], text=t.strip()[:500].replace('\t', ' '),
                          n_paths=len(idx[b]), paths=' ; '.join(idx[b][:4]) + (' ; …' if len(idx[b]) > 4 else '')))
with open('units.tsv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(units[0]), delimiter='\t'); w.writeheader(); w.writerows(units)
print('units', len(units), co.Counter(u['kind'] for u in units), 'files', len({u['blob'] for u in units}))
norm = lambda t: re.sub(r'[\s‏‎*`|]+', ' ', t).strip()
print('unique unit texts', len({norm(u['text']) for u in units}))
print('top ids', co.Counter(u['id'] for u in units if u['id']).most_common(40))
