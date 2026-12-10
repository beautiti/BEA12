"""prose_law_units.tsv: paragraphs that OPEN with a law-word (bold or plain, Hebrew or English), which extract_units.py
(table rows / headings / id-bullets) did not capture. One unit = the opening line plus following lines up to a blank line
(max 12). Status = [..] tags in the unit, verbatim. Population = S-ranges / record counts written in the unit.
Rule of what counts as 'opens with a law-word' is mine; the word list is the one the documents use in their own headings."""
import csv, re, glob, os, collections as co
csv.field_size_limit(10**9)
C = '/tmp/claude-0/s/773924516103/scratchpad/corpus2'
W = r'(?:חוק|הגדרה|משפט|למה|אקסיומה|אילוץ|טענה|עובדה|עיקרון|מנגנון|כלל|מסקנה|קורולרי|Law|Definition|Theorem|Lemma|Axiom|Constraint|Corollary|Proposition)'
OPEN = re.compile(r'^\s*(?:[-*]\s+)?(?:\*\*|__)?\s*' + W + r'(?:\s+[\w.\-–₀-₉′]+)?\s*(?:\([^)]{0,80}\))?\s*[.:]?\s*(?:\*\*|__)')
TAG = re.compile(r'\[[^\[\]]{1,60}\]')
POP = re.compile(r'\bS(?:1[01]|[1-9])(?:\s*[–-]\s*S?(?:1[01]|[1-9]))?\b|\b(?:4,?558|4,?557|1,?749|1,?748|1,?741|3,?404|328)\b')
idx = co.defaultdict(list)
for r in csv.DictReader(open('index.tsv'), delimiter='\t'): idx[r['blob']].append(r)
cls = {r['family']: r['class_by_title'] for r in csv.DictReader(open('family_classes.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)}
have = {(r['blob'], r['line']) for r in csv.DictReader(open('registry.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE)}
out = open('prose_law_units.tsv', 'w'); out.write('family\tfamily_class\tblob\tline\tstatus_tags\tpopulation_written\ttext\tn_paths\n')
seen = set(); n = co.Counter()
for f in sorted(glob.glob(C + '/*.md')):
    b = os.path.basename(f).split('.')[0]; p = idx[b][0] if idx[b] else None
    if not p: continue
    fam = os.path.splitext(os.path.basename(p['zip_member'] or p['path']))[0]
    L = open(f, errors='replace').read().split('\n')
    for i, t in enumerate(L):
        if not OPEN.match(t) or (b[:12], str(i + 1)) in have: continue
        u = [t.strip()]; k = i + 1
        while k < len(L) and L[k].strip() and not OPEN.match(L[k]) and not L[k].startswith('#') and k < i + 12: u.append(L[k].strip()); k += 1
        txt = ' ⏎ '.join(u); key = (fam, re.sub(r'\s+', ' ', txt))
        if key in seen: continue
        seen.add(key); n[cls.get(fam, '?')] += 1
        out.write(f"{fam}\t{cls.get(fam,'?')}\t{b[:12]}\t{i+1}\t{' '.join(TAG.findall(txt))}\t{','.join(dict.fromkeys(POP.findall(txt)))}\t{txt[:1500]}\t{len(idx[b])}\n")
out.close(); print(dict(n), sum(n.values()))
