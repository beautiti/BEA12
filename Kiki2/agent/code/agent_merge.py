"""Merge the shard outputs of agent_scan.py (SHARD=0..N-1) and apply the signature (documentary hash) check globally."""
import pickle, glob, collections, sys, time
OUT = '/home/user/Mor/Kiki2/agent/out'
COLS_BASE = ['repo', 'blob', 'member', 'note', 'path', 'all_paths', 'commit', 'date', 'link', 'in_tips', 'deleted_everywhere']
rows, errs, member_names = [], [], []
checks, sigs, stats = collections.defaultdict(list), collections.defaultdict(list), collections.Counter()
t0 = time.time()
for f in sorted(glob.glob(f'{OUT}/shard*.pkl')):
    d = pickle.load(open(f, 'rb'))
    rows += d['rows']; errs += d['errs']; member_names += d['member_names']; stats.update(d['stats'])
    for h, w in d['checks'].items(): checks[h] += w
    for h, w in d['sigs'].items(): sigs[h] += w
    refrows, nblobs = d['refrows'], d['nblobs']
blob_occ = range(nblobs)
for x in rows:
    a = checks.get(x['sha256'], []); b = sigs.get(x['sha512'], [])
    x['signed'] = '+'.join(t for t, v in (('sha256', a), ('sig-sha512', b)) if v) or 'no'
    x['signed_by'] = ' ; '.join(a[:3] + b[:2])[:400]
cols = COLS_BASE + ['ext', 'size', 'sha256', 'signed', 'signed_by', 'dimacs', 'u_ms', 'u_ms_terms', 'u_fiber', 'u_base', 'ag', 'ag_terms',
                    'run2', 'run_sample', 'sstat', 'dratv', 'clique', 'py_solver', 'subproc_solver', 'writes_pcnf', 'shebang', 'note_text', 'truncated_scan']
with open(f'{OUT}/ag_candidates.tsv', 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for x in rows: f.write('\t'.join(str(x.get(c, '')).replace('\t', ' ').replace('\n', ' ') for c in cols) + '\n')
with open(f'{OUT}/ag_archive_members.tsv', 'w') as f:
    f.write('repo\tarchive\tmember\tsha256\n')
    for x in member_names: f.write('\t'.join(x) + '\n')
with open(f'{OUT}/ag_archive_errors.tsv', 'w') as f:
    f.write('repo\tarchive\tlink\terror\n')
    for x in errs: f.write('\t'.join(x) + '\n')
with open(f'{OUT}/ag_checksums.tsv', 'w') as f:
    f.write('sha256\tlisted_in\n')
    for h, w in checks.items(): f.write(f'{h}\t{" ; ".join(w[:5])}\n')
with open(f'{OUT}/ag_scan.out', 'w') as f:
    p = lambda *a: print(*a, file=f)
    p(f'refs scanned: {len(refrows)}  (Mor {sum(1 for x in refrows if x[0]=="Mor")}, Mor99 {sum(1 for x in refrows if x[0]=="Mor99")})')
    p(f'distinct (repo,blob), all history, excluding Kiki/ Kiki2/: {len(blob_occ)}')
    for k, v in sorted(stats.items()): p(f'  {k}: {v}')
    p(f'candidate locations: {len(rows)} (blobs {sum(1 for x in rows if not x["member"])}, archive members {sum(1 for x in rows if x["member"])})')
    p(f'distinct sha256 in checksum-like files: {len(checks)}; .sig sha512: {len(sigs)}; archive errors/notes: {len(errs)}')
    p(f'elapsed {time.time()-t0:.0f}s')
print(open(f'{OUT}/ag_scan.out').read())
