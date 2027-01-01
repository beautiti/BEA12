"""For each law token family that the SOURCES themselves declare equivalent (06 §1.1 and SYSTEM_MAP_FORMAL §0.1 א:
Z1–Z4 ≡ ZT1–ZT4, S1–S5 (conservation) ≡ SH1–SH5, Y1–Y2 ≡ YC1–YC2, A1 ≡ AP1, D1 ≡ DN1), list every marker line in the
whole corpus that names the law, by document family and population words on the line.
Bare S1–S5 / Y1 / D1 / A1 / Z1 are collision-prone (regimes, columns, other documents' ids): counted separately as 'bare'."""
import csv, re, collections as co, os
idx = co.defaultdict(list)
for r in csv.DictReader(open('index.tsv'), delimiter='\t'): idx[r['blob']].append(r)
fam = lambda b: os.path.splitext(os.path.basename(idx[b][0]['zip_member'] or idx[b][0]['path']))[0] if idx[b] else '?'
LAWS = {f'ZT{i}≡Z{i}': (rf'\bZT{i}\b', rf'\bZ{i}\b') for i in range(1, 5)}
LAWS.update({f'SH{i}≡S{i}(conservation)': (rf'\bSH{i}\b', None) for i in range(1, 6)})
LAWS.update({f'YC{i}≡Y{i}': (rf'\bYC{i}\b', rf'\bY{i}\b') for i in (1, 2)})
LAWS.update({'AP1≡A1': (r'\bAP_?1\b', r'\bA_?1\b'), 'DN1≡D1': (r'\bDN_?1\b', r'\bD_?1\b')})
LAWS.update({f'M{i}': (rf'\bM_?{i}\b', None) for i in range(1, 5)})
POP = re.compile(r'\bS(?:1[01]|[1-9])(?:\s*[–-]\s*S?(?:1[01]|[1-9]))?\b|\b(?:1,?749|1,?748|4,?558|4,?557|328)\b')
res = {k: dict(prefixed=co.Counter(), bare=co.Counter(), pops=co.Counter()) for k in LAWS}
for r in csv.DictReader(open('marker_lines.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE):
    t = r['text']; f = fam(r['blob'])
    for k, (pre, bare) in LAWS.items():
        if re.search(pre, t):
            res[k]['prefixed'][f] += 1
            for p in set(POP.findall(t)): res[k]['pops'][p] += 1
        elif bare and re.search(bare, t): res[k]['bare'][f] += 1
with open('law_mentions.tsv', 'w') as o:
    o.write('law\tdocs_prefixed\tlines_prefixed\tdocs_bare\tlines_bare\tpopulations_on_prefixed_lines\ttop_docs_prefixed\n')
    for k, v in res.items():
        o.write(f"{k}\t{len(v['prefixed'])}\t{sum(v['prefixed'].values())}\t{len(v['bare'])}\t{sum(v['bare'].values())}\t{dict(v['pops'].most_common(6))}\t{', '.join(f'{d}:{n}' for d, n in v['prefixed'].most_common(8))}\n")
print(open('law_mentions.tsv').read())
