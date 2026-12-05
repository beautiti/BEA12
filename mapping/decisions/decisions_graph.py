"""Recolor graph_variants.dot (same nodes, same edges) by decision_code from decisions.tsv."""
import csv, re
D = {r['id']: r for r in csv.DictReader(open('decisions.tsv'), delimiter='\t')}
COL = {'RAW_BOTH': '#1B9E77', 'RAW_S_ONLY': '#9CEC8B', 'NO_DATA': '#C9C9C9', 'REFUTED': '#F05A5A', 'NO_CHECK': '#FFFFFF', 'S_FAIL': '#7B3294'}
SHORT = {'RAW_BOTH': 'גולמי: S וגם R', 'RAW_S_ONLY': 'גולמי: S בלבד', 'NO_DATA': 'בדיקה ללא נתונים', 'REFUTED': 'מופרך על הגולמי', 'NO_CHECK': 'אין בדיקה'}
out = []
for line in open('../depgraph/v2/graph_variants.dot'):
    m = re.match(r'\s*"([^"]+)" \[label="', line)
    if m and m.group(1) in D:
        d = D[m.group(1)]; k = d['decision_code']
        lab = f'{m.group(1)}\\n{SHORT[k]}' + (f'\\nתג: {d["source_tags"][:28]}' if k == 'NO_CHECK' and d['source_tags'] else '')
        line = re.sub(r'label="[^"]*"', f'label="{lab}"', line)
        line = re.sub(r'fillcolor="[^"]*"', f'fillcolor="{COL[k]}"', line)
    out.append(line)
open('graph_decisions.dot', 'w').writelines(out)
