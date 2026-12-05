"""Add to the graph the 06 rows that carry a source label (definition number, table number, or law/lemma token) and had no node.
Which rows: listed explicitly in ROWS with their 06 line; nothing is inferred. Title = the row's first cells as written.
Edges: only where the row text itself names the parent (QUOTE = the exact substring found on the line). Checks: V ids written on the line.
Usage: add_source_rows.py <06 path>"""
import sys, re, csv
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
ROWS = [  # (new id, 06 line, section)
 ('Def2.3@3.5', 281, '3.5'), ('σ@3.6', 298, '3.6'), ('hd_n@3.7', 305, '3.7'), ('festival@3.7', 306, '3.7'),
 *[(f'6.{k}@6', 547 + k, '6') for k in range(1, 15)],
 ('L1@10.3', 662, '10.3'), ('L4@10.3', 665, '10.3'), ('ΔC≡Δz@10.3', 666, '10.3'), ('static@10.3', 669, '10.3'),
 *[(f'T11.{i}@11', ln, '11') for i, ln in enumerate(range(779, 793), 1)],
]
# parent tokens: (regex on the row text, parent node id). Each is a token that names a node, as it appears in 06.
PARENTS = [(r'\bZ3\b', 'Z3'), (r'hd_n|hd\)', 'hd_n@3.7'), (r'festival', 'festival@3.7'), (r'\bS2[–-]S3\b', 'SB2'), (r'\bS2[–-]S3\b', 'SB3'),
 (r'(?<![A-Z\d])S4(?![\d])\s*\|', 'SB4'), (r'משפט 3\.8', '6.10@6'), (r'\bM4\b', 'M4'), (r'\bΦ\b', '6.3@6'), (r'Φ\(', '6.3@6'),
 (r'\brank\b', '6.7@6'), (r'P₁₂₈|P_r', '6.14@6'), (r'ImΦ', '6.3@6'), (r'\bφ\b', 'φ@3.2'), (r'Ω_r', 'Ω_r@5.6'), (r'A₇', 'L1@10.3'),
 (r'\bμ\b', '6.13@6'), (r'\bN_A\b', 'r@4'), (r'\bK\b', 'r@4'), (r'\bh\b|\(4 ↔ 3\)', 'Def2.2@3.5'), (r'רשומות חמישי', 'Def2.3@3.5')]
nodes, edges = [], []
for nid, ln, sec in ROWS:
    t = L[ln - 1]
    cells = [c.strip() for c in t.strip().strip('|').split('|')] if t.lstrip().startswith('|') else [t.strip()]
    title = ' | '.join(cells[:2])[:120]
    tags = ' '.join(re.findall(r'\[[^\]]*(?:נקבע|מחושב|הוכח|הכרעת|נגזר|פתוח|שגוי|חושב)[^\]]*\]', t))
    checks = ','.join(sorted(set(re.findall(r'\bV\d{3}[a-z]?\b', t))))
    nodes.append(dict(id=nid, line=ln, section=sec, title=title, tags_line=tags, checks=checks, text=t.strip()[:300]))
for n in nodes:
    seen = set()
    for rx, p in PARENTS:
        m = re.search(rx, n['text'])
        if m and p != n['id'] and p not in seen:
            seen.add(p); edges.append(dict(src=p, dst=n['id'], quote=m.group(0), line=n['line']))
for fn, rows in (('nodes_added.tsv', nodes), ('edges_added.tsv', edges)):
    with open(fn, 'w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), delimiter='\t'); w.writeheader(); w.writerows(rows)
print(len(nodes), 'nodes,', len(edges), 'edges')
for n in nodes: print(n['id'], n['line'], '|', n['title'][:70], '|', n['tags_line'], '|', n['checks'])
