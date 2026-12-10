"""registry_enriched.tsv: registry.tsv + where each unit's status and population come from in its own document.
Order (each kept separately, nothing merged or inferred):
  status_line       = [..] tags on the unit's line (as in registry)
  status_column     = cell of a table column whose header names a status (מעמד / סטטוס / status / סוג הטענה / מקור המעמד)
  status_heading    = [..] tags or 'מעמד:' text in the nearest enclosing heading(s)
  population_column = cell of a column whose header names the population (אוכלוסייה / population / בתוקף / תחום / משטר / משטרים / n)
  population_heading= S-ranges / record counts in the enclosing headings"""
import csv, re, glob, collections as co
csv.field_size_limit(10**9)
C = '/tmp/claude-0/s/773924516103/scratchpad/corpus2'
STH = re.compile(r'מעמד|סטטוס|status|סוג הטענה|אימות', re.I)
POH = re.compile(r'אוכלוסי|population|בתוקף|^תחום$|^משטר(?:ים)?$|^n$|^N$|רשומות', re.I)
TAG = re.compile(r'\[[^\[\]]{1,80}\]')
POP = re.compile(r'\bS(?:1[01]|[1-9])(?:\s*[–-]\s*S?(?:1[01]|[1-9]))?\b|\b(?:4,?558|4,?557|1,?749|1,?748|1,?741|3,?404|328)\b')
cache = {}
def lines(blob):
    if blob not in cache:
        f = glob.glob(f'{C}/{blob}*'); cache[blob] = open(f[0], errors='replace').read().split('\n') if f else []
    return cache[blob]
cells = lambda t: [c.strip() for c in t.strip().strip('|').split('|')]
rows = list(csv.DictReader(open('registry.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE))
out = []
for r in rows:
    L = lines(r['blob']); i = int(r['line']) - 1
    sc = pc = sh = ph = ''
    if 0 <= i < len(L):
        if L[i].lstrip().startswith('|'):
            j = i
            while j > 0 and L[j - 1].lstrip().startswith('|'): j -= 1
            hdr = cells(L[j]); row = cells(L[i])
            if j != i:
                for k, h in enumerate(hdr):
                    if k < len(row) and STH.search(h): sc += f'{h}={row[k]}; '
                    if k < len(row) and POH.search(h): pc += f'{h}={row[k]}; '
        hs, lv = [], 7
        for j in range(i, -1, -1):
            m = re.match(r'^(#{1,6})\s+(.*)', L[j])
            if m and len(m.group(1)) < lv:
                lv = len(m.group(1)); hs.append(m.group(2))
                if lv == 1: break
        for h in hs:
            t = TAG.findall(h) + re.findall(r'מעמד:\s*[^;\]\)]{1,40}', h)
            if t: sh += ' '.join(t) + ' @' + h[:60] + '; '
            p = POP.findall(h)
            if p: ph += ','.join(sorted(set(p))) + ' @' + h[:60] + '; '
    r.update(status_column=sc.strip('; '), status_heading=sh.strip('; '), population_column=pc.strip('; '), population_heading=ph.strip('; '))
    out.append(r)
w = csv.DictWriter(open('registry_enriched.tsv', 'w', newline=''), list(out[0]), delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'); w.writeheader(); w.writerows(out)
A = [r for r in out if r['family_class'] == 'A_formal_laws']
f = lambda k: sum(bool(r[k]) for r in A)
print('A units', len(A), {k: f(k) for k in ('status_as_written', 'status_column', 'status_heading', 'population_as_written', 'population_column', 'population_heading')})
print('A units with ANY status source:', sum(any(r[k] for k in ('status_as_written', 'status_column', 'status_heading')) for r in A))
print('A units with ANY population source:', sum(any(r[k] for k in ('population_as_written', 'population_column', 'population_heading')) for r in A))
