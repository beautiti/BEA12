#!/usr/bin/env python3
"""05_aliases.py  (auditor script)
Find explicit "one object, several names" statements in the whole corpus:
   A ≡ B,  A (≡B),  A ≡ B ≡ C,  table rows  | A | B | object |  under a header
   containing 'מקורי'/'מנורמל' (06 §1.1 style),  "X is the same as Y", "X זהה ל-Y",
   "X = Y (אותו ...)".
A and B must both be short name-like strings (<=24 chars, no spaces inside except
 within ranges like 'S1–S5').  Pairs are merged with union-find into alias groups.
Rule choices are mine (auditor).  Output: raw/alias_pairs.tsv, raw/alias_groups.tsv
"""
import os, re, sys, csv, collections
from multiprocessing import Pool
D = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '02_extract.py')).read().split("if __name__")[0]
NS = {'__name__': 'ex'}; sv = sys.argv; sys.argv = ['x', D]; exec(src, NS); sys.argv = sv
norm = NS['norm']
NAME = r'[A-Za-zͰ-Ͽ\U0001D400-\U0001D7FF𝒜-𝒵ℬℰℱℋℐℒℳℛ][A-Za-z0-9_Ͱ-Ͽ\-–.,{}\^′]{0,22}'
EQ = re.compile(r'(?<![A-Za-z0-9_])(' + NAME + r')\s*(?:\(\s*)?≡\s*(' + NAME + r')')
SAME = re.compile(r'(?<![A-Za-z0-9_])(' + NAME + r')\s+(?:is the same (?:object|thing) as|זהה ל[-־]?|הוא אותו (?:אובייקט|דבר) כמו|same as)\s*(' + NAME + r')')
BAD = re.compile(r'^(?:[0-9.,]+|mod|[a-z]{3,}|[A-Z][a-z]{3,})$')

def clean(x):
    return x.strip(' .,;:)(-–')

def process(fn):
    cid = fn.rsplit('.', 1)[0]; out = []
    try: txt = open(os.path.join(D, 'corpus', fn), 'rb').read().decode('utf-8', 'replace')
    except Exception: return out
    hdr = None
    lines = txt.splitlines()
    for ln, raw in enumerate(lines, 1):
        if '≡' not in raw and 'same as' not in raw and 'זהה ל' not in raw and 'אותו' not in raw and '|' not in raw: continue
        line = norm(raw[:4000])
        for rx, how in ((EQ, '≡'), (SAME, 'same')):
            for m in rx.finditer(line):
                a, b = clean(m.group(1)), clean(m.group(2))
                tail = line[m.end():m.end() + 25]
                if how == '≡' and re.search(r'mod|\(mod|\+|−|·', tail + m.group(2)):
                    continue   # mine: congruence, not an alias statement
                if a and b and a != b and not BAD.match(a) and not BAD.match(b):
                    out.append((a, b, how, cid, ln, raw.strip()[:300]))
        # 06 §1.1-style table: header has מקורי and מנורמל
        if line.lstrip().startswith('|'):
            cells = [c.strip(' *`') for c in line.strip().strip('|').split('|')]
            if any('מקורי' in c for c in cells) and any('מנורמל' in c for c in cells):
                hdr = cells; continue
            if hdr and len(cells) == len(hdr) and not set(''.join(cells)) <= set('-: '):
                io = [i for i, c in enumerate(hdr) if 'מקורי' in c][0]
                inn = [i for i, c in enumerate(hdr) if 'מנורמל' in c][0]
                a, b = cells[io], cells[inn]
                if a and b and a != b:
                    out.append((a, b, 'table06', cid, ln, raw.strip()[:300]))
        else:
            hdr = None
    return out

if __name__ == '__main__':
    pairs = []
    with Pool(4) as p:
        for o in p.imap_unordered(process, sorted(os.listdir(os.path.join(D, 'corpus'))), chunksize=8):
            pairs.extend(o)
    with open(os.path.join(D, 'raw', 'alias_pairs.tsv'), 'w') as f:
        f.write('a\tb\thow\tcorpus_id\tline\tquote\n')
        for r in pairs: f.write('\t'.join(map(str, r)).replace('\n', ' ') + '\n')
    # union find on pairs seen in >=1 file
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    cnt = collections.Counter((a, b) for a, b, *_ in pairs)
    for (a, b) in cnt: par[find(a)] = find(b)
    groups = collections.defaultdict(set)
    for x in list(par): groups[find(x)].add(x)
    with open(os.path.join(D, 'raw', 'alias_groups.tsv'), 'w') as f:
        f.write('group_size\tmembers\tn_pair_occurrences\n')
        for g in sorted(groups.values(), key=lambda g: -len(g)):
            n = sum(v for (a, b), v in cnt.items() if a in g)
            f.write(f"{len(g)}\t{' | '.join(sorted(g))}\t{n}\n")
    print('pairs', len(pairs), 'groups', len(groups))
