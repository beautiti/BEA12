"""Find every section in the text corpus whose HEADING says the content is the owner's own text
(markers below, taken from the headings the documents themselves use), and split each such section into paragraph units
(one non-empty line = one unit; table rows kept as one unit each). Output owner_section_units.tsv.
Status/population are NOT assigned here; the unit text is kept verbatim with file:line."""
import csv, re, os, glob, collections as co
csv.field_size_limit(10**9)
C = '/tmp/claude-0/s/773924516103/scratchpad/corpus2'
MARK = re.compile(r'ממצאי המשתמשת|נוסח הבעלים|נוסח המשתמשת|מילה במילה|כפי שהוא|הכרעת (?:ה)?בעלים|הגדרת המשתמש|\[עובדה, משתמשת\]|מקור ההגדרה: המשתמשת|owner.?s? (?:text|wording|verbatim)|verbatim', re.I)
idx = co.defaultdict(list)
for r in csv.DictReader(open('index.tsv'), delimiter='\t'): idx[r['blob']].append(r)
out = open('owner_section_units.tsv', 'w'); out.write('blob\tfamily\tsection_line\tsection_heading\tline\ttext\tn_paths\tfirst_path\towner_voice_by_heading\n')
OWN = re.compile(r'ממצאי המשתמשת|נוסח הבעלים|הכרעת בעלים|\[עובדה, משתמשת\]|כתבו המשתמשת|הנחיית המשתמשת|ההנחיה של המשתמשת|מסגרת המערכת — הגדרה מחייבת|הודעת הבעלים|טקסט שהודבק|המידע הכי חשוב|^# Full Chronological|הגדרת המשתמש')
nsec = co.Counter(); seen = set()
for f in sorted(glob.glob(C + '/*.md')) + sorted(glob.glob(C + '/*.txt')):
    b = os.path.basename(f).split('.')[0]
    L = open(f, errors='replace').read().split('\n')
    p = idx[b][0] if idx[b] else {'path': '?', 'zip_member': ''}
    fam = os.path.splitext(os.path.basename(p['zip_member'] or p['path']))[0]
    head_lv, cur = None, None
    whole = bool(L and MARK.search(' '.join(L[:3])))   # file-level marker in first lines (pasted texts)
    if whole: cur = (1, L[0][:150]); head_lv = 0
    for i, t in enumerate(L, 1):
        m = re.match(r'^(#{1,6})\s', t)
        if m:
            lv = len(m.group(1))
            if cur and not whole and lv <= head_lv: cur = None
            if MARK.search(t) and not whole: cur, head_lv = (i, t[:150]), lv; nsec[b] += 1; continue
        if cur and t.strip() and not re.fullmatch(r'\|?[\s:|-]+\|?', t.strip()):
            key = (fam, t.strip())
            if key in seen: continue
            seen.add(key)
            out.write(f"{b[:10]}\t{fam}\t{cur[0]}\t{cur[1]}\t{i}\t{t.strip()}\t{len(idx[b])}\t{p['path']}{('::'+p['zip_member']) if p['zip_member'] else ''}\t{'yes' if (OWN.search(cur[1]) or fam.startswith('pasted_')) else 'no'}\n")
out.close()
import subprocess
print(subprocess.run("cut -f2,9 owner_section_units.tsv | sort | uniq -c | sort -rn | head -40; wc -l owner_section_units.tsv", shell=True, capture_output=True, text=True).stdout)
