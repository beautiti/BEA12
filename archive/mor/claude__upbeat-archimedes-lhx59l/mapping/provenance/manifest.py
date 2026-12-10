#!/usr/bin/env python3
"""Cryptographic provenance manifest (sha256) from the raw file to every verified input.
Each row: role | repo@commit:path | git blob | sha256 | bytes | derived_from (sha256) | by script (sha256) | how verified.
The manifest root = sha256 of the concatenated row hashes, so any change to any listed file changes the root."""
import subprocess, hashlib
def g(repo, *a): return subprocess.run(['git','-C',repo,*a],capture_output=True).stdout
M, Q = '/home/user/Mor', '/home/user/mor99'
def ent(repo, ref, path):
    b = g(repo,'show',f'{ref}:{path}'); blob = g(repo,'rev-parse',f'{ref}:{path}').decode().strip()
    return dict(loc=f"{repo.split('/')[-1]}@{ref}:{path}", blob=blob, sha=hashlib.sha256(b).hexdigest(), size=len(b))
RAW = ent(M,'e7abe80','analysis_scripts/raw/jspreadsheet.xlsx')
S1P = ent(M,'7680b01','analysis_scripts/stage1_sec2/stage1_sec2_params.py');  S1 = ent(M,'7680b01','analysis_scripts/stage1_sec2/stage1_sec2_params.csv')
SBP = ent(M,'7680b01','analysis_scripts/structural_breaks/structural_breaks.py'); SB = ent(M,'7680b01','analysis_scripts/structural_breaks/structural_breaks_results.json')
S2P = ent(M,'7680b01','analysis_scripts/stage2_formal/stage2_colex_formal.py');  S2 = ent(M,'7680b01','analysis_scripts/stage2_formal/stage2_colex_formal.csv')
ST = ent(Q,'4b6ac4e^','investigation8_v4/out/01_states.csv'); J1 = ent(M,'f60ba15^','step1749_rebuild/s11.json')
REC = ent(Q,'4470898^','angel33/claude/out/records.csv')
rows = [('RAW (earliest raw file in the repo, first commit e7abe80 2026-11-10)', RAW, '', '', 'origin: no earlier copy found in any ref of Mor or Mor99'),
 ('stage1_sec2_params.csv', S1, RAW['sha'], S1P['sha'], 'rerun from RAW: byte-identical'),
 ('structural_breaks_results.json (regime boundaries, N_A, K)', SB, S1['sha'], SBP['sha'], 'rerun: byte-identical; N_A = max(Q..y) and K = max(Abc) per segment checked against RAW'),
 ('stage2_colex_formal.csv (= "RAW" of 06 §2 and of verify.py)', S2, S1['sha']+'+'+SB['sha'], S2P['sha'], 'rerun: byte-identical; independent field check vs RAW: date, id, x, Abc 0 mismatches; segment 4558/4558; rank, z 0 mismatches'),
 ('01_states.csv (input of §11.1 A1, D1, D2)', ST, '', '', 'independent check vs RAW: (date, id, x, C) 0 mismatches / 1749'),
 ('s11.json (input of §11.1 D4, A6b)', J1, '', '', 'independent check vs RAW: 0 mismatches / 1749'),
 ('records.csv titi2 = robot/inputs/records_titi2.csv (input of §11.1 B)', REC, '', '', 'independent check vs RAW: (date, id, x, C) 0 mismatches / 4558; sha256 equals verify.py SHA[REC]')]
hs = []
with open('MANIFEST.tsv','w',encoding='utf-8') as f:
    f.write('role\tlocation\tgit_blob\tsha256\tbytes\tderived_from_sha256\tscript_sha256\tverification\n')
    for role, e, df, sc, how in rows:
        line = f"{role}\t{e['loc']}\t{e['blob']}\t{e['sha']}\t{e['size']}\t{df}\t{sc}\t{how}"
        f.write(line+'\n'); hs.append(hashlib.sha256(line.encode()).hexdigest())
root = hashlib.sha256(''.join(hs).encode()).hexdigest()
open('MANIFEST.root','w').write(root+'\n'); print('rows', len(rows), 'root', root)
# every place the RAW blob exists (all refs, both repos)
for repo in (M, Q):
    refs = g(repo,'for-each-ref','--format=%(refname:short)','refs/remotes').decode().split()
    locs = sorted({l.split('\t')[1] for r in refs for l in g(repo,'ls-tree','-r',r).decode().splitlines() if l.split()[2] == RAW['blob']})
    print(repo.split('/')[-1], 'paths holding the RAW blob in any branch tip:', locs)
