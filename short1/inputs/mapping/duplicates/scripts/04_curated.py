#!/usr/bin/env python3
"""04_curated.py  (auditor script)
Apply the curated meaning rules of spec.py to EVERY line of EVERY corpus file
(all historical blobs + ZIP members).  For each (string, meaning): count lines/files,
dates, sessions, voice, branches, and keep verbatim quotes with locations.
Residual buckets (*.other, *.tag, *.code, *.index) are NOT counted as meanings.
usage: 04_curated.py DUPDIR OUTDIR
"""
import os, re, sys, csv, collections, importlib.util
from multiprocessing import Pool
D, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
spec_mod = importlib.util.spec_from_file_location('spec', os.path.join(HERE, 'spec.py'))
S = importlib.util.module_from_spec(spec_mod); spec_mod.loader.exec_module(S)
ex_mod = importlib.util.spec_from_file_location('ex', os.path.join(HERE, '02_extract.py'))
src = open(os.path.join(HERE, '02_extract.py')).read().split("if __name__")[0]
NS = {'__name__': 'ex'}; sys.argv_backup = sys.argv; sys.argv = ['x', D]; exec(src, NS); sys.argv = sys.argv_backup
norm = NS['norm']
RESID = ('other', 'tag', 'code', 'index')
COMPILED = [(k, s, re.compile(f), [(mid, mhe, re.compile(rx)) for mid, mhe, rx in ms]) for k, s, f, ms in S.SPEC]
CORPUS = os.path.join(D, 'corpus')

EXCL_RX = re.compile(r'(^|/)mapping/tokens/|(^|/)mapping/duplicates/')   # mine: earlier token audits, not sources
EXCL = set()
def process(fn):
    cid = fn.rsplit('.', 1)[0]
    hits = []
    if cid in EXCL: return hits
    try:
        txt = open(os.path.join(CORPUS, fn), 'rb').read().decode('utf-8', 'replace')
    except Exception:
        return hits
    for ln, raw in enumerate(txt.splitlines(), 1):
        if len(raw) > 6000: raw = raw[:6000]
        line = norm(raw)
        for k, s, f, ms in COMPILED:
            mm = f.search(line)
            if not mm: continue
            a0 = max(0, mm.start() - 160); q0 = line[a0:mm.end() + 200].strip()
            qwin = ('…' if a0 > 0 else '') + q0 + ('…' if mm.end() + 200 < len(line) else '')
            for mid, mhe, rx in ms:
                if rx.search(line):
                    hits.append((k, s, mid, cid, ln, qwin))
                    break
            else:
                hits.append((k, s, '__unmatched', cid, ln, qwin))
    return hits

# metadata
meta = collections.defaultdict(lambda: {'locs': [], 'dates': [], 'sess': set(), 'voice': set(), 'br': set()})
for row in csv.DictReader(open(os.path.join(D, 'blob_index.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE):
    m = meta[row['corpus_id']]
    p = row['path'] + ((' :: ' + row['zip_member']) if row['zip_member'] else '')
    br = row['branches_at_tip'].split(';')[0] if row['branches_at_tip'] else ''
    m['locs'].append((0 if br else 1, row['first_date'] or '9', f"{row['repo']}:{br or ('commit ' + row['first_commit'])}:{p}"))
    if row['first_date']: m['dates'].append(row['first_date'][:10])
    if row['last_date']: m['dates'].append(row['last_date'][:10])
    m['sess'] |= set(x for x in row['sessions'].split(';') if x)
    m['br'] |= set(row['repo'] + ':' + b for b in row['branches_at_tip'].split(';') if b)
    full = row['path'] + '/' + row['zip_member']
    m['voice'].add('owner' if ('user_messages/' in full or re.search(r'(^|/)pasted_', full)) else 'claude')

for _cid, _m in meta.items():
    if _m['locs'] and all(EXCL_RX.search(l[2].split(':', 2)[2]) for l in _m['locs']):
        EXCL.add(_cid)

def loc(cid):
    m = meta[cid]
    return sorted(m['locs'])[0][2] if m['locs'] else '?'

if __name__ == '__main__':
    files = sorted(os.listdir(CORPUS))
    agg = collections.defaultdict(lambda: {'lines': 0, 'files': set(), 'quotes': {}})
    with Pool(4) as p:
        for hits in p.imap_unordered(process, files, chunksize=8):
            for k, s, mid, cid, ln, q in hits:
                a = agg[(k, s, mid)]
                a['lines'] += 1; a['files'].add(cid)
                key = re.sub(r'\s+', ' ', q)[:200]
                if key not in a['quotes']:
                    a['quotes'][key] = (cid, ln, q)
    names = {(k, s, mid): mhe for k, s, f, ms in S.SPEC for mid, mhe, rx in ms}
    os.makedirs(OUT, exist_ok=True)
    fq = open(os.path.join(OUT, 'curated_quotes.tsv'), 'w')
    fq.write('kind\tstring\tmeaning_id\tmeaning\tquote\tlocation\tline\tdates\tsessions\tvoice\tbranches_with_file\n')
    fm = open(os.path.join(OUT, 'curated_meanings.tsv'), 'w')
    fm.write('kind\tstring\tmeaning_id\tmeaning\tcounted\tn_lines\tn_files\tfirst_date\tlast_date\tn_sessions\tsessions\tvoice\tn_branches\tbranches\n')
    for (k, s, mid), a in sorted(agg.items(), key=lambda x: (x[0][0], x[0][1], -len(x[1]['files']))):
        dates = sorted(d for c in a['files'] for d in meta[c]['dates'])
        sess = sorted(set(x for c in a['files'] for x in meta[c]['sess']))
        voice = sorted(set(x for c in a['files'] for x in meta[c]['voice']))
        brs = sorted(set(x for c in a['files'] for x in meta[c]['br']))
        counted = 'no' if (mid == '__unmatched' or mid.split('.')[-1] in RESID) else 'yes'
        fm.write('\t'.join(map(str, [k, s, mid, names.get((k, s, mid), 'לא סווג (אין כלל תואם)'), counted, a['lines'], len(a['files']),
                 dates[0] if dates else '', dates[-1] if dates else '', len(sess), ';'.join(sess), '+'.join(voice), len(brs), ';'.join(brs)])) + '\n')
        # quotes: earliest file first, owner-voice first, then others; max 6
        def _bad(cid):
            return 1 if any(re.search(r'\.(?:jsonl|json|csv|tsv)(?:$| )', l[2]) for l in meta[cid]['locs']) else 0
        qs = sorted(a['quotes'].values(), key=lambda t: (0 if 'owner' in meta[t[0]]['voice'] else 1, _bad(t[0]),
                                                        min(meta[t[0]]['dates']) if meta[t[0]]['dates'] else '9'))
        for cid, ln, q in qs[:6 if counted == 'yes' else (60 if mid == '__unmatched' else 3)]:
            m = meta[cid]
            d = sorted(m['dates'])
            fq.write('\t'.join(map(lambda x: str(x).replace('\t', ' '), [k, s, mid, names.get((k, s, mid), ''), q, loc(cid), ln,
                     (d[0] + '..' + d[-1]) if d else '', ';'.join(sorted(m['sess'])), '+'.join(sorted(m['voice'])), ';'.join(sorted(m['br']))[:300]])) + '\n')
    print('done', len(agg))
