#!/usr/bin/env python3
"""03_group.py  (auditor script)
Group definitional occurrences (raw/defs.tsv) of each string into candidate meanings.

Grouping rule (mine, auditor): two glosses of the same string belong to the same
candidate meaning when the Jaccard similarity of their content-word sets is >= SIM
under average linkage (agglomerative clustering, precomputed Jaccard distance).
Content words: Hebrew/Latin words of >=2 letters, lower-cased, stop-words removed,
Hebrew one-letter proclitics (ו ה ב ל מ ש כ) also stripped as an extra feature;
math symbols kept as features. Table headers are prefixed 'H:' and down-weighted
by being kept only once. This is a heuristic; curated overrides live in 04.

Outputs:
  raw/auto_meanings.tsv : kind,string,cluster,n_files,n_glosses,strength,top_words,rep_gloss,rep_loc
  raw/auto_quotes.tsv   : kind,string,cluster,gloss,pattern,quote,location,date,sessions,voice,n_files
  raw/auto_multiplicity.tsv : kind,string,multiplicity_all,multiplicity_strong,files_with_defs
"""
import os, re, sys, csv, collections
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import squareform
csv.field_size_limit(10**9)
D = sys.argv[1]
SIM = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
HEB = '֐-׿'
STOP = set('''של את על עם הוא היא הם הן זה זו זאת לא כל או גם אם רק יש אין בין כמו מה אחד אחת שני שתי כי אבל
כאשר כש לפי עד מן אל אך יותר פחות מתוך בתוך כלומר למשל הזה הזו האלה אלה כן בלי ללא כך אז עוד שלא כדי כבר
the a an of and or to in on for is are be by with as at from that this it its which not no all any each into
than then there their these those was were has have had but if so we our you your i see also only per via vs'''.split())
WORD = re.compile(r'[A-Za-z' + HEB + r']{2,}|[Α-Ωα-ω𝒜-𝟿∑Σ∈≤≥]')

def feats(g):
    out = set()
    for part in g.split(' | '):
        hdr = None
        if ': ' in part[:30]:
            hdr, part = part.split(': ', 1)
        for w in WORD.findall(part.lower()):
            if w in STOP: continue
            out.add(w)
            if re.match('[' + HEB + ']', w) and len(w) > 3 and w[0] in 'והבלמשכ':
                out.add(w[1:])
        if hdr:
            for w in WORD.findall(hdr.lower()):
                if w not in STOP: out.add('H:' + w)
    return out

def gnorm(g):
    g = re.sub(r'\d+(?:[.,]\d+)*', '#', g)          # mine: numbers do not change meaning
    return re.sub(r'\s+', ' ', re.sub(r'[*`"\'‏]', '', g)).strip().lower()

# ---- location metadata ----
meta = collections.defaultdict(lambda: {'locs': [], 'dates': set(), 'sess': set(), 'voice': set(), 'branches': set()})
with open(os.path.join(D, 'blob_index.tsv')) as f:
    r = csv.DictReader(f, delimiter='\t')
    for row in r:
        m = meta[row['corpus_id']]
        p = row['path'] + ((' :: ' + row['zip_member']) if row['zip_member'] else '')
        br = row['branches_at_tip'].split(';')[0] if row['branches_at_tip'] else ''
        loc = f"{row['repo']}:{br or ('@' + row['first_commit'])}:{p}"
        m['locs'].append((0 if br else 1, row['first_date'] or '9', loc))
        if row['first_date']: m['dates'].add(row['first_date'][:10])
        if row['last_date']: m['dates'].add(row['last_date'][:10])
        for s in row['sessions'].split(';'):
            if s: m['sess'].add(s)
        for b in row['branches_at_tip'].split(';'):
            if b: m['branches'].add(row['repo'] + ':' + b)
        full = (row['path'] + '/' + row['zip_member'])
        if 'user_messages/' in full or re.search(r'(^|/)pasted_', full):
            m['voice'].add('owner')
        else:
            m['voice'].add('claude')

EXT = {}
for cid, m in meta.items():
    e = set()
    for _, _, loc in m['locs']:
        b = loc.split(' :: ')[-1].rsplit('/', 1)[-1]
        e.add(b.rsplit('.', 1)[-1].lower() if '.' in b else '')
    EXT[cid] = e
CODE_EXT = {'py', 'sh', 'js', 'ipynb', 'r', 'sql'}
DATA_EXT = {'json', 'jsonl', 'csv', 'tsv', 'out', 'log'}
def admissible(d):
    # mine (auditor): drop code-variable assignments and data-record values
    cid, line, src, pat, gloss, text = d
    e = EXT.get(cid, set())
    p0 = pat.split(':')[0]
    if 'dot' in e or (pat in ('head:->', 'head:→') and re.search(r'style=|\[label=|color=', gloss + text)):
        return False
    if e and e <= CODE_EXT and pat in ('head:=', 'head::', 'head:->', 'head:→', 'head:is', 'head:—', 'head:–'):
        return False
    if e and e <= (DATA_EXT | CODE_EXT) and p0 in ('dict', 'head') and len(LETTERS3.findall(gloss)) < 3:
        return False
    return True
LETTERS3 = re.compile(r'[A-Za-z\u0590-\u05FF]{3,}')

def loc_of(cid):
    m = meta.get(cid)
    if not m or not m['locs']: return ('?', '', '', '', 0)
    best = sorted(m['locs'])[0][2]
    d = sorted(m['dates'])
    return (best, (d[0] + '..' + d[-1]) if d else '', ';'.join(sorted(m['sess'])), '+'.join(sorted(m['voice'])), len(m['locs']))

# ---- read defs ----
defs = collections.defaultdict(list)
with open(os.path.join(D, 'raw', 'defs.tsv')) as f:
    next(f)
    for ln in f:
        p = ln.rstrip('\n').split('\t')
        if len(p) < 8: continue
        cid, line, kind, s, src, pat, gloss, text = p[:8]
        defs[(kind, s)].append((cid, int(line), src, pat, gloss, text))

STRONG = ('head', 'verb', 'prefix', 'table', 'bold', 'dict', 'pyassign')
outm = open(os.path.join(D, 'raw', 'auto_meanings.tsv'), 'w')
outq = open(os.path.join(D, 'raw', 'auto_quotes.tsv'), 'w')
outc = open(os.path.join(D, 'raw', 'auto_multiplicity.tsv'), 'w')
outm.write('kind\tstring\tcluster\tn_files\tn_glosses\tstrength\ttop_words\trep_gloss\trep_loc\n')
outq.write('kind\tstring\tcluster\tgloss\tpattern\tquote\tlocation\tline\tdates\tsessions\tvoice\tn_paths\n')
outc.write('kind\tstring\tmult_all\tmult_strong\tfiles_with_defs\tunique_glosses\n')
CAP = 600
outs = open(os.path.join(D, 'raw', 'strong_defs.tsv'), 'w')
outs.write('kind\tstring\tpattern\tgloss\tquote\tcorpus_id\tline\tlocation\tdates\tsessions\tvoice\tn_paths\n')
outw = open(os.path.join(D, 'raw', 'weak_usage.tsv'), 'w')
outw.write('kind\tstring\tgloss\tpattern\tquote\tlocation\tline\tn_files\n')
for (kind, s), allst in sorted(defs.items()):
    lst = [d for d in allst if d[3].split(':')[0] in STRONG and admissible(d)]
    weak = [d for d in allst if d[3].split(':')[0] not in STRONG]
    wg = collections.OrderedDict()
    for d in weak: wg.setdefault(gnorm(d[4]), []).append(d)
    for k in sorted(wg, key=lambda k: -len(set(x[0] for x in wg[k])))[:15]:
        d = wg[k][0]; L = loc_of(d[0])
        outw.write('\t'.join(map(str, [kind, s, d[4][:160], d[3], d[5][:250], L[0], d[1], len(set(x[0] for x in wg[k]))])) + '\n')
    for d in lst:
        L = loc_of(d[0])
        outs.write('\t'.join(map(str, [kind, s, d[3], d[4][:220], d[5][:400], d[0], d[1], L[0], L[1], L[2], L[3], L[4]])) + '\n')
    if not lst:
        outc.write(f'{kind}\t{s}\t0\t0\t0\t0\n'); continue
    # unique glosses
    ug = collections.OrderedDict()
    for d in lst:
        k = gnorm(d[4])
        ug.setdefault(k, []).append(d)
    keys = list(ug)
    files_all = set(d[0] for d in lst)
    if len(keys) == 1:
        labels = [1]
    else:
        keys.sort(key=lambda k: -len(set(x[0] for x in ug[k])))
        head = keys[:CAP]
        F = [feats(k) for k in head]
        n = len(head)
        M = np.zeros((n, n))
        for i in range(n):
            for j in range(i + 1, n):
                a, b = F[i], F[j]
                u = len(a | b)
                M[i, j] = M[j, i] = 1 - (len(a & b) / u if u else 0)
        Z = linkage(squareform(M, checks=False), 'average')
        labels = list(fcluster(Z, t=1 - SIM, criterion='distance'))
        for k in keys[CAP:]:  # attach remainder to nearest
            f2 = feats(k); best, bl = -1, 0
            for i in range(n):
                u = len(f2 | F[i]); j = len(f2 & F[i]) / u if u else 0
                if j > best: best, bl = j, labels[i]
            labels.append(bl)
    cl = collections.defaultdict(list)
    for k, lab in zip(keys, labels):
        cl[lab].append(k)
    order = sorted(cl, key=lambda c: -len(set(d[0] for k in cl[c] for d in ug[k])))
    strong = 0
    for ci, c in enumerate(order, 1):
        ds = [d for k in cl[c] for d in ug[k]]
        files = set(d[0] for d in ds)
        st = any(d[3].split(':')[0] in STRONG for d in ds)
        strong += st
        wc = collections.Counter(w for k in cl[c] for w in feats(k) if not w.startswith('H:'))
        rep = max(cl[c], key=lambda k: len(set(x[0] for x in ug[k])))
        rd = ug[rep][0]
        L = loc_of(rd[0])
        outm.write('\t'.join(map(str, [kind, s, ci, len(files), len(cl[c]), 'strong' if st else 'weak',
                   ' '.join(w for w, _ in wc.most_common(6)), rep[:160], f'{L[0]}:{rd[1]}'])) + '\n')
        for k in cl[c][:40]:
            d = ug[k][0]
            L = loc_of(d[0])
            outq.write('\t'.join(map(str, [kind, s, ci, d[4][:200], d[3], d[5][:300], L[0], d[1], L[1], L[2][:400], L[3],
                       len(set(x[0] for x in ug[k]))])) + '\n')
    outc.write(f'{kind}\t{s}\t{len(order)}\t{strong}\t{len(files_all)}\t{len(keys)}\n')
print('strings with defs', len(defs))
