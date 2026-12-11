"""Find documents whose CONTENT states laws/automata but whose NAME the filename inventory would miss.
usage: python3 -I content_search.py <Mor> <Mor99> <inventory.tsv> <tree_nodes.tsv> <out.tsv>"""
import sys, subprocess, re, csv
MOR, M99, INV, TREE, OUT = sys.argv[1:6]
NAME = re.compile(r'law|חוק|rule|automat|definition|system_map|tokens|locked_rule', re.I)
PAT = r'Mealy|automaton|automata|אוטומט|transducer|מתמר|δ_A|λ_A|DFA|חוק [A-Z]|חוק Θ|AP1|DN1|Θ\(H_n'
inv = set(); tree = set()
for r in csv.DictReader(open(INV), delimiter='\t'): inv.add(r['path'].split('::')[0].split('/')[-1])
for r in csv.DictReader(open(TREE), delimiter='\t'): tree.add(r['path'].split('/')[-1])
rows = {}
for repo, d in [('Mor', MOR), ('Mor99', M99)]:
    refs = subprocess.run(['git', '-C', d, 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin'], capture_output=True, text=True).stdout.split()
    for ref in refs:
        out = subprocess.run(['git', '-C', d, 'grep', '-c', '-I', '-E', PAT, ref, '--', '*.md', '*.txt', '*.out', '*.json', '*.tsv'], capture_output=True, text=True).stdout
        for line in out.splitlines():
            m = re.match(r'([^:]+):(.+):(\d+)$', line)
            if not m: continue
            path, cnt = m.group(2), int(m.group(3))
            if path.startswith(('Kiki2/', 'archive/')): continue
            base = path.split('/')[-1]
            if NAME.search(base) or base in inv or base in tree: continue
            blob = subprocess.run(['git', '-C', d, 'rev-parse', f'{ref}:{path}'], capture_output=True, text=True).stdout.strip()
            key = (repo, blob)
            if key not in rows or cnt > rows[key][3]:
                rows[key] = (repo, ref.split('/', 3)[3], path, cnt, blob)
with open(OUT, 'w') as f:
    f.write('repo\tref\tpath\thits\tblob\n')
    for r in sorted(rows.values(), key=lambda r: -r[3]): f.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'unique blobs')
