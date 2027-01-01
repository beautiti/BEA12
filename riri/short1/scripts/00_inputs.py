"""Step 0: prove the 30 inputs are bit-identical to the git blobs at 27199f9 (29 files) and e7abe80 (xlsx).
Writes out/00_inputs_manifest.tsv. Exit code 1 on any mismatch or extra/missing file."""
import hashlib, os, sys
from common import INP, OUT, SPEC, read_tsv, write_tsv, corpus_files

exp = {r['path']: r for r in read_tsv(os.path.join(SPEC, 'inputs_expected.tsv'))}
have = dict(corpus_files())
rows, bad = [], 0
for p in sorted(set(exp) | set(have)):
    if p not in have or p not in exp:
        rows.append([p, '', '', exp.get(p, {}).get('git_blob_sha1', ''), 'MISSING' if p not in have else 'EXTRA']); bad += 1; continue
    data = open(have[p], 'rb').read()
    blob = hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()
    ok = blob == exp[p]['git_blob_sha1']
    bad += not ok
    rows.append([p, len(data), hashlib.sha256(data).hexdigest(), exp[p]['git_blob_sha1'] + '@' + exp[p]['source_commit'], 'OK' if ok else 'MISMATCH'])
write_tsv(os.path.join(OUT, '00_inputs_manifest.tsv'), ['path', 'bytes', 'sha256', 'expected_git_blob@commit', 'status'], rows)
print('inputs:', len(rows), 'bad:', bad)
sys.exit(1 if bad else 0)
