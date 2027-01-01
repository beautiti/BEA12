"""Round 3: the evidence tree of machine-state findings (follower agent, built independently).
Every node is a file read from git (both repos, every ref incl. refs/pull, refs/agentsha, Kiki2/restore and the
regenerated k13 proofs). For each node the script:
  * reads the blob at (repo, commit, path) [and decompresses .gz, partially if truncated],
  * checks that the quoted key line occurs verbatim in it (the build fails otherwise),
  * computes sha256 and looks it up in every documentary hash list (✍️),
  * classifies provenance from the server branch tips: ORIGINAL / COPY-ONLY / DELETED-RESTORED / DELETED-REACHABLE /
    REGENERATED / MISSING (never committed).
usage: python3 -I build_tree.py <Mor> <Mor99> <ag_checksums.tsv> <out_dir>"""
import sys, os, re, gzip, zlib, hashlib, subprocess, urllib.parse, json

MOR, MOR99, CHECKS, OUT = sys.argv[1:5]
REPO = {'Mor': MOR, 'Mor99': MOR99}
def git(r, *a, inp=None, text=True):
    return subprocess.run(['git', '-C', REPO[r], '-c', 'core.quotePath=false', *a], input=inp, capture_output=True, text=text).stdout
def full(r, c): return git(r, 'rev-parse', c).strip()

# ---------- documentary hashes: round-1 table + every SHA256SUMS/MANIFEST/*.sha256 now on origin/Kim ----------
SIGNED = {}
for line in open(CHECKS, encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    if len(p) == 2 and re.fullmatch(r'[0-9a-f]{64}', p[0]): SIGNED[p[0]] = p[1].split(' ; ')[0]
for path in git('Mor', 'ls-tree', '-r', '--name-only', 'origin/Kim', 'Kiki2/restore').split('\n'):
    if re.search(r'(SHA256SUMS|MANIFEST|\.sha256)', path):
        for l in git('Mor', 'show', f'origin/Kim:{path}').splitlines():
            m = re.match(r'([0-9a-f]{64})\s', l)
            if m: SIGNED.setdefault(m[1], f'Mor:{path}')

# ---------- every blob at every server branch tip ----------
TIP = {}
for r in REPO:
    for ref in git(r, 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin/').split():
        if ref.endswith('/HEAD'): continue
        for row in git(r, 'ls-tree', '-r', ref).splitlines():
            meta, path = row.split('\t', 1)
            if path.startswith(('Kiki2/tree/', 'Kiki2/agent/tree/')): continue   # the two trees themselves are not evidence
            TIP.setdefault(meta.split()[2], []).append((r + ':' + ref.split('/', 3)[3], r, path))

def content(r, c, path):
    raw = subprocess.run(['git', '-C', REPO[r], 'show', f'{c}:{path}'], capture_output=True).stdout
    data, trunc = raw, False
    if path.endswith('.gz'):
        d = zlib.decompressobj(31)
        try: data = d.decompress(raw) + d.flush()
        except zlib.error: data = d.decompress(raw[:-8]) if False else b''
        trunc = not d.eof
    return raw, data, trunc

def link(r, c, path):
    return f'https://github.com/beautiti/{r}/blob/{full(r, c)}/' + urllib.parse.quote(path, safe='/')

NODES = {}
def N(id, r, c, path, key=None, kind='out', note='', regen=False):
    NODES[id] = dict(id=id, repo=r, commit=c, path=path, key=key, kind=kind, note=note, regen=regen)
def MISSING(id, text, ref): NODES[id] = dict(id=id, missing=True, text=text, ref=ref, kind='missing')

RA, RE = '030e52a', 'efff515'          # deleted Mor branch Titi (robot/automata)
CAL, T4 = 'unified_units/CAL_params/', 'unified_units/T4_rerun/'
SB = 'step1749_rebuild/'
LIM = 'angel33/limit/computations/'
T1P, T2P = 'angel/Tomi1/computations/', 'angel/Tomi2/computations/'
# ---- inputs
N('in_records', 'Mor99', 'a22d6f7', 'angel33/claude/out/records.csv', 'date', 'input', 'titi2 canonical records (cls canonical); README of robot/automata pins origin/titi2')
N('in_06', 'Mor', 'be6f3f9', 'unified_units/06_records_full.csv', 'date', 'input', 'unified records used by Tomi2, T4, CAL and a2 (same blob 2808e574 in Mor99 d4b43e2)')
N('in_06t', 'Mor', 'be6f3f9', 'unified_units/06_transitions_full.csv', None, 'input')
N('in_heb', 'Mor', 'eb413ad', SB + 'hebrew_timeline_S11.csv', None, 'input', 'Hebrew calendar parameters of S11 (CAL inputs)')
N('in_s11', 'Mor', '322fa01', SB + 's11.json', None, 'input', 'T4 input, pinned in step1749_rebuild/inputs.sha256')
N('in_stage2', 'Mor99', 'a22d6f7', 'angel33/data/stage2_colex_formal.csv', None, 'input', 'angel33 data (all 4558 records); sha256 fd6e00da pinned by kim2_code tests')
# ---- A: reset to q0
N('t1_reset_py', 'Mor99', 'aefd341', T1P + 'c8_reset_first_steps.py', None, 'script')
N('t1_reset_out', 'Mor', '2da89f4', 'branch_docs/Mor99/Titi/' + T1P + 'c8_reset_first_steps_out.txt', "block start 2025-06-28 first input ('Sat', 3) first output C = 6")
N('t2_reset_py', 'Mor99', '32415f7', T2P + 't2_c1_mealy_reset.py', None, 'script')
N('t2_c1_out', 'Mor99', '55b1c36', T2P + 't2_c1_c1b_out.txt', 'reset_v0 K=13 sb=on constr=off: blocks=8 block_starts=[0, 1001, 1002, 1050, 1395, 1586, 1587, 1669] constrained_steps=1741 symbols=16 vars=49634 clauses=565235 -> UNSAT in 0s')
N('t2_c1c_py', 'Mor99', '32415f7', T2P + 't2_c1c_mealy_all.py', None, 'script')
N('t2_c1c_out', 'Mor99', '32415f7', T2P + 't2_c1c_out.txt', 'v0 K=30 reset=q0 gaps(h>=7) sb=on planted=False: blocks=8 steps=1741 symbols=16 clauses=2809643 -> UNSAT (1s)')
N('a3_py', 'Mor', RA, 'robot/automata/code/a3_checks.py', None, 'script')
N('a3_out', 'Mor', RA, 'robot/automata/out/a3_checks_out.txt', "conflicting pairs with identical (weekday_beg, C_beg, first input): [('2011-03-05', '2025-06-28')] -> NO reset machine of any size")
N('ain_py', 'Mor', RA, 'robot/automata/code/a_inputs.py', None, 'script')
N('ain_out', 'Mor', RA, 'robot/automata/out/a_inputs_out.txt', 'conflicting pairs (same first input, different first output): 5')
N('hid_py', 'Mor99', '65761ee', 'angel33/limit/run2/computations/06_hidden_state.py', None, 'script')
N('hid_out', 'Mor99', '65761ee', 'angel33/limit/run2/computations/06_hidden_state.out', 'reset-at-each-block variant: incompatible pairs among the 25 block starts = 21 -> NO machine of ANY size with this input resets at every block')
N('lim_py', 'Mor99', '2216871', LIM + '05_mealy.py', 'cl.append([S(r,0,0)])                       # reset to q0 at block start', 'script')
for s, key in [('S2', 'RESULT S2: minimal k = 2  (output steps 2)'), ('S3', 'RESULT S3: no machine with k <= 20 states (all UNSAT, solver)'),
               ('S4', 'RESULT S4: no machine with k <= 20 states (all UNSAT, solver)'), ('S5', 'RESULT S5: no machine with k <= 20 states (all UNSAT, solver)'),
               ('S6', 'RESULT S6: no machine with k <= 20 states (all UNSAT, solver)'), ('S11', 'RESULT S11: no machine with k <= 20 states (all UNSAT, solver)'),
               ('S1', '  k=14: UNSAT  vars=3094 clauses=61973  time=698.8s'), ('S7', '  k=13: UNSAT  vars=12623 clauses=254257  time=186.2s'),
               ('S8', '  k=11: UNSAT  vars=10362 clauses=186636  time=363.4s'), ('S9', '  k=12: UNSAT  vars=9984 clauses=138801  time=235.3s'),
               ('S10', '  k=13: UNSAT  vars=5044 clauses=68380  time=700.8s')]:
    N('lim_' + s, 'Mor99', '2216871', LIM + f'05_mealy_{s}.out', key)
for s in ['S7', 'S8', 'S9', 'S10']:
    N('limx_' + s, 'Mor99', '2216871', LIM + f'05b_mealy_ext_{s}.out', 'INTERRUPTED: ')
N('lim_runs', 'Mor99', '2216871', LIM + 'runs.log', '05b_mealy_ext_S7 START 2026-12-01T20:19:47Z (k=21..60)')
N('lim07_py', 'Mor99', '2216871', LIM + '07_reset_conflict.py', None, 'script')
N('lim07_out', 'Mor99', '2216871', LIM + '07_reset_conflict.out', '  S11: blocks 8; pairs of blocks with same input prefix but different output: 6')
# ---- controls
N('t1_ctl_py', 'Mor99', 'aefd341', T1P + 'c8_control.py', None, 'script')
N('t1_ctl_out', 'Mor', '2da89f4', 'branch_docs/Mor99/Titi/' + T1P + 'c8_control_out.txt', 'S11_free planted (block-dependent start): k = 3 SAT (1741, 1741, 3)')
N('t2_ctl', 'Mor99', '32415f7', T2P + 't2_c1c_out.txt', 'v0 K=3 reset=free gaps(h>=7) sb=on planted=True: blocks=8 steps=1741 symbols=16 clauses=48373 -> SAT (0s)')
# ---- B: free start
N('a4_py', 'Mor', RE, 'robot/automata/code/a4_clique.py', None, 'script')
N('a4_out', 'Mor', RA, 'robot/automata/out/a4_clique_out.txt', 'v0 (phi_n,h_{n+1}): positions 1741, incompatible pairs 421488, clique lower bound on k = 411 (verified=True)')
N('a4_out_v2', 'Mor', RA, 'robot/automata/out/a4_clique_out.txt', 'v2 canonical cls: positions 1741, incompatible pairs 419702, clique lower bound on k = 408 (verified=True)')
N('a4_ctl', 'Mor', RA, 'robot/automata/out/a4_clique_out.txt', 'CONTROL planted 3-state, start=free: positions 1741, incompatible pairs 280288, clique lower bound on k = 3 (verified=True)')
N('a4_mdl', 'Mor', RA, 'robot/automata/out/a4_clique_out.txt', 'machine with k=411, |Sigma|=16 needs 75,561 bits (L_max 2,000; S11 in-block data 41,706)')
N('cl_v0', 'Mor', RA, 'robot/automata/out/clique_v0_411.json', None, 'cert')
N('cl_v2c', 'Mor', RA, 'robot/automata/out/clique_v2_411.json', None, 'cert', 'v2 comp1; byte-identical to clique_v0_411.json')
N('cl_v2', 'Mor', RA, 'robot/automata/out/clique_v2_408.json', None, 'cert')
N('a4v_py', 'Mor', RA, 'robot/automata/code/a4_verify.py', None, 'script')
N('a4v_out', 'Mor', RA, 'robot/automata/out/a4_clique_out.txt', 'clique size 411 pairs 84255 failed 0')
N('a2_py', 'Mor', RA, 'robot/automata/code/a2_mealy.py', "import os,gzip; PR=os.environ.get('PROOF')", 'script')
N('a2_k13', 'Mor', RA, 'robot/automata/out/a2_k13_proof.txt', 'v0 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=16 clauses=565228 -> UNSAT (12s)')
N('a2_k13_v2', 'Mor', RA, 'robot/automata/out/a2_k13_proof.txt', 'v2 cls=canon K=13 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=566541 -> UNSAT (18s)')
N('a2_k13_rup', 'Mor', RA, 'robot/automata/out/a2_k13_proof.txt', 'lemmas checked (RUP): 330518')
MISSING('k13_orig', 'k13_v0_free_canon.cnf/.drat and k13_v2_free_canon.cnf/.drat (originals): written only to /tmp/claude-0/-home-user/e40220be-2ce4-58c2-9d5e-a4445ab45b32/scratchpad/auto/proof/; never committed; no copy in any object or archive of either repo (Kiki2/agent/round2/K13_FREE_CANON_SEARCH.md)', 'a2_k13')
RG = 'Kiki2/restore/k13_free_canon_REGENERATED/'
for v, hdr in [('v0', 'p cnf 49634 565228'), ('v2', 'p cnf 49894 566541')]:
    N(f'rg_{v}_cnf', 'Mor', '5e49652', RG + f'k13_{v}_free_canon.cnf.gz', hdr, 'cnf', 'regenerated by the coordinator; byte-identical to the follower agent\'s independent regeneration', regen=True)
    N(f'rg_{v}_drat', 'Mor', '5e49652', RG + f'k13_{v}_free_canon.drat.gz', None, 'drat', '', regen=True)
N('rg_rup', 'Mor', '5e49652', RG + 'rup.log', 'lemmas checked (RUP): 330518', 'check', 'RUP check of the regenerated proofs (coordinator)', regen=True)
N('rg_rup_ag', 'Mor', '5ed0afa', 'Kiki2/agent/round2/out/k13_regenerated/rupcheck_out_regenerated.txt', 'lemmas checked (RUP): 330518', 'check', 'RUP check of the follower agent\'s own regeneration', regen=True)
N('c8rup_v2', 'Mor99', '84893db', T1P + 'c8_rupcheck.c', '(v2: lemmas that are unit at top level are propagated)', 'checker')
N('c8rup_v1', 'Mor99', 'aefd341', T1P + 'c8_rupcheck.c', '/* tomi1 c8_rupcheck.c: independent DRUP checker', 'checker', 'superseded by v2 on the same branch')
N('t2_free_py', 'Mor99', '32415f7', T2P + 't2_c1b_mealy_freestart.py', None, 'script', 'writes no CNF/DRAT (no proof/drat/write in the code)')
N('t2_free13', 'Mor99', '55b1c36', T2P + 't2_c1_c1b_out.txt', 'freestart_v0 K=13 sb=on constr=off: blocks=8 constrained_steps=1741 symbols=16 vars=49634 clauses=565228 -> UNSAT in 11s')
N('t2_free13_sboff', 'Mor99', '55b1c36', T2P + 't2_c1_c1b_out.txt', 'freestart_v0 K=13 sb=off constr=off: blocks=8 constrained_steps=1741 symbols=16 vars=26897 clauses=476042 -> UNSAT in 75s')
N('t2_c1d', 'Mor99', 'e49e517', T2P + 't2_c1d_out_k14_17.txt', 'v0 K=16 reset=free gaps(h>=7) sb=on planted=False: blocks=8 steps=1741 symbols=16 clauses=831961 -> UNSAT (339s)')
N('t2_c1d_17v2', 'Mor99', 'e49e517', T2P + 't2_c1d_out_k14_17.txt', 'v2 K=17 reset=free gaps(h>=7) sb=on planted=False: blocks=8 steps=1741 symbols=17 clauses=935477 -> UNSAT (1163s)')
N('t2_c1d_17v0', 'Mor99', 'e49e517', T2P + 't2_c1d_out_k14_17.txt', 'v0 K=17 reset=free gaps(h>=7): TIMEOUT 1200s (undecided)')
N('t2_c1e', 'Mor99', 'acf7a10', T2P + 't2_c1e_out_k17_v0_notimeout.txt', 'התחלה: 2026-12-01 16:17:26 UTC', 'out', 'only the start line; no result line in any version')
N('a2_v2free', 'Mor', RA, 'robot/automata/out/a2_v2_canon_free.txt', 'v2 cls=canon K=15 reset=free AP1(h>=7): blocks=8 steps=1741 symbols=17 clauses=739051 -> UNSAT (131s)')
N('a2_v2stop', 'Mor', RA, 'robot/automata/out/a2_v2_canon_free.txt', 'K=16,17: stopped by hand after a4_clique proved k >= 408 (canonical v2); no result')
N('a2_v0k17', 'Mor', RA, 'robot/automata/out/a2_v0_k17_free.txt', '(stopped by hand after a4_clique proved k >= 411 > 17; no result)')
N('t2_gap5', 'Mor99', '32415f7', T2P + 't2_c1c_out.txt', 'v0 K=13 reset=free gaps(h>7) sb=on planted=False: blocks=6 steps=1743 symbols=17 clauses=566905 -> UNSAT (12s)')
N('a5_py', 'Mor', RE, 'robot/automata/code/a5_open.py', None, 'script')
N('a5_out', 'Mor', RA, 'robot/automata/out/a5_open_out.txt', 'v2+B_leap: positions 1741, incompatible pairs 221079, clique lower bound on k = 258 (verified=True)')
N('a5_lmax', 'Mor', RA, 'robot/automata/out/a5_open_out.txt', 'B_leap                     |Sigma|=  31  admissible k <= 10')
for nm in ['B_leap_258', 'B_year_kind_211', 'B_rosh_hashana_weekday_190', 'B_year_length_145', 'B_heb_month_no(Nisan=1)_45', 'B_metonic_year_48', 'B_heb_day_31']:
    N('cl_' + nm, 'Mor', RE, f'robot/automata/out/clique_v2+{nm}.json', None, 'cert', 'empty (0 bytes) in 030e52a; filled in efff515')
N('a6_py', 'Mor', RE, 'robot/automata/code/a6_verify_cal.py', None, 'script')
N('a6_out', 'Mor', RE, 'robot/automata/out/a6_verify_cal_out.txt', 'B_heb_day                  clique  31 (distinct 31)  pairs    465  failed 0')
N('a3_mdl', 'Mor', RA, 'robot/automata/out/a3_checks_out.txt', '|Sigma|=16 (Tomi2 v0 AP1): k=13: 1354 / free 1380')
N('reg', 'Mor', RE, 'robot/automata/code/a_registry.py', "Run interrupted, no output", 'script', 'audit registry of the 77 automata files (TA1-TA9 codes)')
N('t1_mealy_py', 'Mor99', 'aefd341', T1P + 'c8_mealy.py', 'f.write(f"p cnf {nvars} {len(cls)}\\n")', 'script', 'can write CNF+DRAT; the run was interrupted, no output (a_registry.py)')
# ---- C: no reset (T4)
N('t4_py', 'Mor', '1302f63', SB + 'T4_mealy.py', None, 'script')
N('t4_out', 'Mor', 'e3b589d', SB + 'out_T4_mealy.txt', 'k = 13 undecided within the time limit; search stops here (minimum not established)')
N('t4_out12', 'Mor', 'e3b589d', SB + 'out_T4_mealy.txt', 'k = 12: unsat    (323s)  machine bits 1848')
N('t4_ctl', 'Mor', '1302f63', SB + 'out_T4_control.txt', 'minimal consistent machine: k = 3; compression: True')
N('repro', 'Mor', '02e7b49', SB + 'reproduce_fast.sh', 'run out_T4_control.txt     T4_mealy.py --control', 'script')
N('sb_py', 'Mor', 'dd49ded', T4 + 't4_sb.py', None, 'script')
N('ctl_py', 'Mor', 'dd49ded', T4 + 't4_control.py', None, 'script')
N('v0full', 'Mor', 'ba594f4', T4 + 'log_v0_full.txt', 'variant=v0 K=17 split=False symbols=22 steps_constrained=1748 vars=68442 clauses=951134 result=UNSAT time=2191s')
N('v0split', 'Mor', 'd47abe2', T4 + 'log_v0_split.txt', 'variant=v0 K=17 split=True symbols=22 steps_constrained=1400 vars=68442 clauses=945218 result=UNSAT time=2177s')
N('v2split', 'Mor', 'ba594f4', T4 + 'log_v2_split.txt', 'variant=v2 K=17 split=True symbols=23 steps_constrained=1400 vars=68850 clauses=947921 result=UNSAT time=2185s')
N('v2full', 'Mor', 'ba594f4', T4 + 'log_v2_full.txt', 'variant=v2 K=17 flag=full result=UNKNOWN (timeout 2400s)')
N('v2full16', 'Mor', 'ba594f4', T4 + 'log_v2_full.txt', 'variant=v2 K=16 split=False symbols=23 steps_constrained=1748 vars=64432 clauses=849881 result=UNSAT time=535s')
N('run13', 'Mor', '08457b3', T4 + 'run13.sh', 'timeout 3600 python3 t4_exact13.py $args >> log_k13_exact.txt', 'script')
N('ex13_py', 'Mor', '08457b3', T4 + 't4_exact13.py', None, 'script')
N('ex13_log', 'Mor', '6ff98ac', T4 + 'log_k13_exact.txt', 'k13_v2_full_constr-on_sb-on_cadical153: symbols=23 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=51454 clauses=578839 -> UNSAT in 17s')
T4S = [('k13_v2_full_constr-on_sb-on_cadical153', 'p cnf 51454 578839'), ('k13_v2_split_constr-on_sb-on_cadical153', 'p cnf 51454 574315'),
       ('k13_v0_split_constr-off_sb-on_cadical153', 'p cnf 51194 569856'), ('k13_v0_split_constr-off_sb-off_cadical153', 'p cnf 28457 480670')]
for t, hdr in T4S:
    N(t + '_cnf', 'Mor', '6ff98ac', T4 + t + '.cnf.gz', hdr, 'cnf')
    N(t + '_drat', 'Mor', '6ff98ac', T4 + t + '.drat.gz', None, 'drat')
N('chk13', 'Mor', 'ba594f4', T4 + 'checker/out_check_k13.txt', 'lemmas checked (RUP): 1339911, deletions skipped: 1416211', 'check')
N('chk13_old', 'Mor', '6ff98ac', T4 + 'checker/out_check_k13.txt', '== k13_v0_split_constr-off_sb-off_cadical153', 'check', 'interim: sb-off block has a header and no result ("no-SB check pending")')
N('rupc', 'Mor', '6ff98ac', T4 + 'checker/rupcheck.c', 'Independent forward RUP checker', 'checker')
N('t1cnf', 'Mor', '6ff98ac', T4 + 'checker/t1.cnf', 'p cnf', 'checker', 'checker self-test formula')
N('t2cnf', 'Mor', '6ff98ac', T4 + 'checker/t2.cnf', 'p cnf', 'checker', 'checker self-test formula')
N('runcal', 'Mor', '1c8db36', CAL + 'runcal.sh', 'timeout 2400 python3 t4_cal13.py v2 full on on cadical153 "$p" proof', 'script')
N('cal_py', 'Mor', '1c8db36', CAL + 't4_cal13.py', None, 'script')
N('cal_log', 'Mor', '10daf30', CAL + 'log_cal13.txt', 'k13_B_heb_day_v2_full_constr-on_sb-on_cadical153: symbols=196 constrained_steps=1748 excluded(step,value)=10 freeze_steps=232 vars=96434 clauses=805988 -> UNSAT in 108s')
CALS = [('B_leap', '2807920', '2807920', 'p cnf 55094 597221'), ('B_year_kind', '1a3a033', '547b082', 'p cnf 57694 610351'),
        ('B_rosh_hashana_weekday', '547b082', '547b082', 'p cnf 60814 626107'), ('B_year_length', '547b082', '547b082', 'p cnf 65494 649741'),
        ('B_heb_month_no(Nisan=1)', '547b082', '547b082', 'p cnf 71734 681253'), ('B_metonic_year', '5989940', '5989940', 'p cnf 82654 736399'),
        ('B_heb_day', 'b402a7a', 'b402a7a', 'p cnf 96434 805988')]
for p, cc, cd, hdr in CALS:
    t = f'k13_{p}_v2_full_constr-on_sb-on_cadical153'
    N(f'cal_{p}_cnf', 'Mor', cc, CAL + t + '.cnf.gz', hdr, 'cnf')
    N(f'cal_{p}_drat', 'Mor', cd, CAL + t + '.drat.gz', None, 'drat')
N('cal_trunc_cnf', 'Mor', '547b082', CAL + 'k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz', 'p cnf 82654 736399', 'cnf', 'TRUNCATED snapshot (mid-write); the full blob ad6ccd0f follows 22 s later in 5989940')
N('cal_trunc_drat', 'Mor', '1a3a033', CAL + 'k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz', None, 'drat', 'TRUNCATED snapshot (mid-write); the full blob f136295c follows in 547b082')
N('cal_chk', 'Mor', '10daf30', CAL + 'out_check.txt', 'lemmas checked (RUP): 3260885, deletions skipped: 3437714', 'check')
# ---- D: per-segment bounds without solver
N('b13', 'Mor99', '3750fcb', 'angel33/limit/maps3/out/items/B13.json', '"after": "מצבים: חסם תחתון 7, עליון 1748"')
N('b13_s1', 'Mor99', '3750fcb', 'angel33/limit/maps3/out/items/B13.json', '"status": "[מוכח] מינימום מדויק 168 מצבים לסדרה של 169 פלטים"')
N('b13_py', 'Mor99', '3750fcb', 'angel33/limit/maps3/code/b_maps.py', '# ---- B13/B14/B15 automata', 'script')
N('mt_py', 'Mor', '2560803', 'kim2_code/mealy_test.py', None, 'script')
N('mt_py1', 'Mor', '525fdeb', 'kim2_code/mealy_test.py', None, 'script', 'v1, superseded by 2560803 on Kim')
N('mt_out', 'Mor', '2560803', 'kim2_code/mealy_test.out', 'B13 bounds the minimal Mealy state count for S11 between 7 and 1748, both finite. So "Q is not finite" was WRONG.')
N('mt_cex', 'Mor', '2560803', 'kim2_code/mealy_test.out', "M301 | REPORT | but |Q| for S3 | 520 distinct states for 521 records - memorization, not a finite-state machine")
N('hid_all', 'Mor99', '65761ee', 'angel33/limit/run2/computations/06_hidden_state.out', 'clique lower bound on #states = 760 (verified=True) | upper bound = 4557 (counter)')
N('reg_py', 'Mor', 'e30db8e', 'kim2_code/regularity_test.py', None, 'script')
N('reg_q1', 'Mor', 'e30db8e', 'kim2_code/regularity_test.out', "R122 | REPORT | bound on the number of summary states for S11 | |Omega_S11| * 7 = 113,479,786 - large, and finite")
N('yn_py', 'Mor', '4f713ae', 'kim2_code/yes_no_verify.py', None, 'script')
N('yn_q1', 'Mor', '4f713ae', 'kim2_code/yes_no_verify.out', 'PASS Q1.40 reader-states-used : 4556')
# ---- E: candidate state variables refuted
N('t2_c3c', 'Mor', '2da89f4', 'branch_docs/Mor99/Titi/' + T2P + 't2_c3c_out.txt', "(4, 7, 19, 28, 31, 32) [('1981-12-22', 'S3', 18), ('1981-12-29', 'S3', 18)] successors [(4, 7, 19, 28, 31, 32), (4, 7, 12, 15, 27, 29)] contradiction True")
N('mt_m202', 'Mor', '2560803', 'kim2_code/mealy_test.out', 'M202 | PASS | S3 i=517,518 different successor')
N('a5_sh2', 'Mor', RA, 'robot/automata/out/a5_open_out.txt', '  counters                 -> C_{n+1} : contexts 209, repeated 205, contradictory 201')
N('a6_sh2', 'Mor', RE, 'robot/automata/out/a6_verify_cal_out.txt', "  key (counters, C_n, class, cls) -> C_(n+1): contexts 1307, repeated 245, contradictory 223")
N('t4_hidden', 'Mor', 'dd49ded', T4 + 'out_hidden.txt', '| מונים (a,r) | C_{n+1} | 233 | 229 | 225 |')
N('t4_hidden_py', 'Mor', 'dd49ded', T4 + 'hidden.py', None, 'script')
# ---- F: K = automaton base (mixed; not a state count of the C-machine)
N('reg_q2', 'Mor', 'e30db8e', 'kim2_code/regularity_test.out', 'R250 | REPORT | ANSWER Q2 | NO for A1a: not computable by any automaton reading t in any base')
N('yn_q2', 'Mor', '4f713ae', 'kim2_code/yes_no_verify.out', 'PASS Q2.21 dfa-states : 173')
# ---- G: tool validation
N('kim3_sat', 'Mor', 'da02014', 'kim3/sat.py', None, 'script')
N('kim3_test', 'Mor', 'da02014', 'kim3/tests/test_sat.py', 'def test_minimal_states_unsat_then_sat', 'script')
N('kim3_res', 'Mor', '38d7b1f', 'kim3/tests/RESULTS.txt', 'kim3/tests/test_sat.py::test_minimal_states_unsat_then_sat PASSED')
N('kim3_res1', 'Mor', 'da02014', 'kim3/tests/RESULTS.txt', '34 passed in 1.90s', 'out', 'earlier version (superseded on Kim3)')
# ---- H: other hypotheses on the same data (refutations and partial positives; not K)
N('garp_py', 'Mor', '1302f63', SB + 'T1_garp.py', None, 'script')
N('garp_out', 'Mor', '1302f63', SB + 'out_T1_garp.txt', 'reading: a class with a cycle cannot be explained by ANY objective f(., c), linear or not;')
N('garp_ctl', 'Mor', '1302f63', SB + 'out_T1_garp.txt', 'planted optimiser over N_J2 (one class, 300 steps): cycles 0')
N('t1b_py', 'Mor', '4121443', SB + 'T1b_lp.py', 'w is solved in exact rational arithmetic (z3)', 'script')
N('t1b_out', 'Mor', 'ee82322', SB + 'out_T1b_lp.txt', "{'feasible': 1} ; test steps predicted 1, correct 0")
N('t1b_ctl', 'Mor', 'ee82322', SB + 'out_T1b_lp.txt', 'exit=124')
N('t1b_old', 'Mor', 'f67ab3d', SB + 'out_T1b_lp.txt', 'N_J1', 'out', 'first version; superseded after the mask fix (4121443 "Fix: T3 and T1b indexed the x bitmask by lexicographic row instead of colex rank")')
N('t1bB_py', 'Mor', 'dd49ded', T4 + 't1b_B.py', None, 'script')
N('t1bB', 'Mor', 'dd49ded', T4 + 'log_t1b_B.txt', 'class nominal Sat→Tue              steps  501  revealed-preference cycles: 1 (SCC sizes [501])  -> no utility of any form rationalises this class (stage A)')
N('cones_py', 'Mor', 'dd49ded', T4 + 'cones.py', None, 'script')
N('cones', 'Mor', 'dd49ded', T4 + 'out_cones.txt', '| נומינלי Tue→Sat (h=4) מול נומינלי Sat→Tue (h=3) | לא |')
N('deg_py', 'Mor', 'c42d15f', 'simplx/deg23/deg23_Q.py', None, 'script')
N('deg_dec', 'Mor', 'c42d15f', 'simplx/deg23/outputs/deg23_Q.txt', 'NO exact polynomial law of')
N('deg_cert', 'Mor', 'c42d15f', 'simplx/deg23/outputs/deg23_Q.txt', '[R5] Bareiss certificates computed: 126 (= 2 degrees x 7 shifts x 9 targets); all determinants nonzero: True')
N('deg_best', 'Mor', 'c42d15f', 'simplx/deg23/outputs/deg23_Q.txt', '[R8] best ANY function g: weekday -> weekday (labelling-free): 1503 of 1748')
N('deg_poly', 'Mor', 'c42d15f', 'simplx/deg23/outputs/deg23_Q.txt', '[R10] d=3: best univariate counts over shifts [1472, 1472, 1472, 1472, 1472, 1472, 1472]')
N('deg_x', 'Mor', 'b2f7772', 'simplx/deg23/outputs/x_check.txt', "exact law: ['NO', 'NO', 'NO', 'NO', 'NO', 'NO', 'NO', 'NO']")

# ---- DEF: machine definitions (Mor99 titi2 formal map)
FM = 'angel33/formal_map/SYSTEM_MAP_FORMAL.md'
N('def_theta', 'Mor99', '33479fe', FM, '**חוק המעבר הלא-ידוע** `s_{n+1} = Θ(H_n, t_{n+1})` (חוק DN1)', 'def')
N('def_dl', 'Mor99', '33479fe', FM, 'כלל המעבר ופונקציית הפלט של האוטומט, ‏`q_{n+1} = δ_A(q_n, σ^A_n)` ו-`s_{n+1} = λ_A(q_n, σ^A_n)`. יחד הם הפירוק של Θ', 'def')
N('def_ap1', 'Mor99', '33479fe', FM, '**חוק AP1 (רק הזמן מאפס את המערכת).**', 'def')
N('def_91', 'Mor99', '33479fe', FM, '**הגדרה 9.1 (היסטוריה).** ‏`H_n = (ρ_{beg(n)}, …, ρ_n)`', 'def')
N('def_dn1', 'Mor99', '33479fe', FM, '**חוק DN1 (תלות במסלול).**', 'def')
# ---- memory depth k* and state-function checks
N('maps_py', 'Mor99', '2216871', LIM + '04_maps.py', None, 'script')
N('maps_k', 'Mor99', '2216871', LIM + '04_maps.out', 'S11 C only: k*=8, contexts=1699, repeated contexts=0|with calendar: k*=8, contexts=1699, repeated contexts=0')
N('maps_x', 'Mor99', '2216871', LIM + '04_maps.out', "state (X_n,C_n,day_{n+1},h_{n+1})      in-block  : distinct keys 4529, contradictions 1")
N('dyn_d0', 'Mor', '4df4eac', 'geometric_study/5_dynamics_checks.txt', '[D0] states 1749, distinct 1749 ; every state occurs exactly once: True')
N('dyn_d1', 'Mor', '4df4eac', 'geometric_study/5_dynamics_checks.txt', '-> determinism at level m is neither confirmed nor refuted by one non-recurrent orbit')
N('dyn_d2', 'Mor', '4df4eac', 'geometric_study/5_dynamics_checks.txt', '[D2] state (face, j, f)   input time class (phi_n, phi_n+1, floor(h/7))  : states occurring >= 2 times  173 ; with a unique successor    0 ; transition relation is a function: False')
# ---- linear machine (LFSR length) and affine law mod K (K = C range, fiber meaning)
N('lin_L', 'Mor99', '65761ee', 'angel33/limit/run2/computations/07_C_alone_and_reset.out', 'p=7: S1:85/170 S2:3/3 S3:261/521')
N('lin_aff', 'Mor99', '65761ee', 'angel33/limit/run2/computations/07_C_alone_and_reset.out', '  S11 (K=7, transitions 1748): solutions over whole regime = 0')
N('lin_py', 'Mor99', '65761ee', 'angel33/limit/run2/computations/07_C_alone_and_reset.py', None, 'script')
# ---- K = automaton base: investigation6 (selection over rule classes) and investigation7 (62 base-k automata units)
I6, I7 = 'investigation6/results/', 'investigation7/'
N('i6_agg', 'Mor', 'a6756b0', I6 + 'aggregate_output.txt', "S11_undecided_test_names = ['2.7_automatic_c1']")
N('i6_none', 'Mor', 'a6756b0', I6 + 'aggregate_output.txt', 'C9_note = no rule passed the decision threshold, so there is nothing to confirm')
N('i6_val', 'Mor', 'a6756b0', I6 + 'aggregate_output.txt', 'V_jobs_never_detected = []')
N('i6_s2', 'Mor', 'a6756b0', I6 + 'S11_stage2_output.txt', 'x1: best class 2.7_automatic_c1 rule base_4 raw gain 5191.491')
N('i7_spec', 'Mor', 'a6756b0', I7 + 'spec_frozen.json', None, 'def', 'frozen spec; its sha256 is in investigation7/spec_frozen.sha256')
N('i7_log', 'Mor', 'a6756b0', I7 + 'outputs_subset150_log.txt', '2_automata C1_base2_s5: 160,675 automata, 6 s')
N('i7_logm', 'Mor', 'a6756b0', I7 + 'outputs_subset150_log.txt', '2_mealy slot_s3: 243,000 machines, 15 s')
N('i7_run', 'Mor', 'a6756b0', I7 + 'run.py', None, 'script')
I7U = [l.split('/')[-1][:-5] for l in git('Mor', 'ls-tree', '-r', '--name-only', 'a6756b0', I7 + 'outputs/S11_subset150').split('\n')
       if re.search(r'/2_(automata|mealy)__', l)]
for u in I7U:
    N('i7_' + u, 'Mor', 'a6756b0', I7 + 'outputs/S11_subset150/' + u + '.json', '"rules_tried"', 'unit')


# ======================================================================================================
# ---- EV (round 5): evidence nodes. Every node quotes the exact line (with its number) of a saved output.
# ======================================================================================================
def LAST(r, ref, path):
    c = git(r, 'log', '-1', '--format=%h', ref, '--', path).strip()
    if not c: raise SystemExit(f'no commit for {r}:{ref}:{path}')
    return c
def NK(id, r, path, key, note='', ref='origin/Kim', kind='ev'):
    N(id, r, LAST(r, ref, path), path, key, kind, note)
def LOCAL(id, path, key, note=''):
    NODES[id] = dict(id=id, local=True, path=path, key=key, kind='ev', note=note)
VO = 'robot/verify_out.txt'
SA = 'branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_analysis/'
JC = 'branch_docs/Mor/simplx/simplx/joint/outputs/joint_check.txt'
HULL = 'branch_docs/Mor/determined-hamilton-qg6l05/research_mapping/verification/hull_convS_rerun_output.txt'
SC = 'branch_docs/Mor/admiring-babbage-6frgmj/master_synthesis/outputs/space_closure_output.txt'
TL6 = 'branch_docs/Mor99/Titi/comparison_v6/other/4_time_layer_v6.txt'
CONES = 'branch_docs/Mor/serene-meitner-ufbwlj/unified_units/T4_rerun/out_cones.txt'
SPEC = 'branch_docs/Mor/dazzling-edison-5c0ijv/simplx/spec/outputs/spec_numbers.txt'
ID10 = 'branch_docs/Mor/upbeat-brown-osjnq5/system_identity/package/outputs/10_identity.txt'
A7 = 'branch_docs/Mor/festive-brown-05zgwx/s11_alphabet/A7_skew_product_output.txt'
X1 = 'branch_docs/Mor/dazzling-edison-5c0ijv/simplx/unified/outputs/X1_unified.txt'
BG = 'robot/out/blockgraphs_out.txt'
TRU, RSW = 'kim2_code/the_rule.out', 'kim2_code/reset_switch_rule.out'
R5 = 'out/r5_checks_out.txt'
# EV-A machine states, determinism, no splits
NK('ev_v001', 'Mor', VO, 'V001 | records in RAW | 4558 | 4558 | PASS')
NK('ev_jc1', 'Mor', JC, 'J1. joint states x_t = (s0..s6, C, phi, Delta) for t = 2..1749: 1748 ; distinct: 1748')
NK('ev_jc2', 'Mor', JC, 'J2. directed transition graph on joint states: vertices 1748 ; edges 1747 ; max out-degree 1 ; max in-degree 1 ; simple directed path: True ; b0 = 1 ; b1 = 0')
NK('ev_spec8', 'Mor', SPEC, '[N8] distinct states (x,C,w): 1749; distinct x: 1749; distinct (x,C): 1749')
NK('ev_t11', 'Mor', SA + 'out_11_transducer.txt', '(x_n, phi_n, Delta)                       1498              0             0             0',
   'context (x_n, phi_n, Delta): 1498 contexts, 0 contradictory')
NK('ev_tr200', 'Mor', TRU, 'PASS T200 functional-on-time : 1 | 67 מחלקות קלט-זמן, בכל אחת פלט יחיד')
NK('ev_tr223', 'Mor', TRU, 'PASS T223 distinct-states : 4557 | זוגות (x,C) שונים מתוך 4558')
NK('ev_id10', 'Mor', ID10, 'distinct (s,C) over 4,558: 4557', 'the one repeated (x,C) is ids 8151/8152 (S3), listed in the same file')
LOCAL('ev_r5_ann', R5, 'S3 records 521 ; id == 100*yy + ord : 521 of 521', 'rerun here: code/r5_checks.py on stage2_colex_formal.csv (sha256 fd6e00da...)')
LOCAL('ev_r5_a', R5, 'transition id 8151 -> id 8152 : h=7 weekday Tue->Tue Jan-1 event (A1b counter reset)=False ; ord 51 -> 52', 'rerun here')
LOCAL('ev_r5_b', R5, 'transition id 8152 -> id 8201 : h=7 weekday Tue->Tue Jan-1 event (A1b counter reset)=True ; ord 52 -> 1', 'rerun here')
LOCAL('ev_r5_full', R5, 'repeated full states (x, C, counter) in all records: 0', 'rerun here')
LOCAL('ev_r5_det', R5, '(x,C)+input contexts 4547 ; contexts with more than one successor (splits): 0', 'rerun here: input = (weekday, h, Jan-1 flag)')
NK('ev_a3free', 'Mor', 'robot/automata/out/a3_checks_out.txt', 'reading the full rho_beg (x_beg,C_beg): all 1,749 states are distinct, so any start state is realisable = free start', ref=RE)
NK('ev_v110', 'Mor', VO, 'V110 | S11 all pairs: count, expansions (|dy|_1 > |dx|_1+|dC|) | (1528626, 0) | (1528626, 0) | PASS')
NK('ev_v111', 'Mor', VO, 'V111 | S11 all pairs with same j: count, isometric | (721354, 721354) | (721354, 721354) | PASS')
NK('ev_v112', 'Mor', VO, 'V112 | S11 consecutive pairs with same j: count, isometric | (829, 829) | (829, 829) | PASS')
# EV-B graph identification
NK('ev_bg_j', 'Mor', BG, 'j            vertices   4  edges all-1748  15  edges in-block-1741  15')
NK('ev_bg_c', 'Mor', BG, 'C            vertices   7  edges all-1748  49  edges in-block-1741  49')
NK('ev_v115', 'Mor', VO, 'V115 | j-graph: edge 3->3 present | False | False | PASS')
NK('ev_v060', 'Mor', VO, 'V060 | beta_0 of S11 path cut at breaks = number of blocks | 8 | 8 | PASS')
NK('ev_a7reg', 'Mor', A7, 'directed path homology (GLMY, over Q) of the regime digraph: (dim H0, dim H1) = (1, 0)')
NK('ev_a7base', 'Mor', A7, 'directed path homology of the base digraph on the 22 occupied base points: (dim H0, dim H1) = (1, 15)')
NK('ev_a7sft', 'Mor', A7, 'topological entropy log2(lambda_max) = 1.584963 (lambda_max = 3.000000)')
# EV-C time layer
NK('ev_v014', 'Mor', VO, 'V014 | Z1: phi_{n+1} == phi_n + h_n (mod 7), consecutive records | 4557 | 4557 | PASS')
NK('ev_v020', 'Mor', VO, 'V020 | nominal / shifted transitions, all regimes | (3775, 772) | (3775, 772) | PASS')
NK('ev_v021', 'Mor', VO, 'V021 | nominal / shifted transitions, S11 | (1283, 465) | (1283, 465) | PASS')
NK('ev_v027', 'Mor', VO, 'V027 | Z3: records in S6-S11 / records on a festival (version B, pyluach 2.3.0) | (3404, 0) | (3404, 0) | PASS')
NK('ev_v030', 'Mor', VO, 'V030 | S11 Hebrew weeks: total, sizes | (806, {1: 7, 2: 655, 3: 144}) | (806, {1: 7, 2: 655, 3: 144}) | PASS')
NK('ev_v034', 'Mor', VO, 'V034 | canonical class regular/replaced/added, S11 | (1517, 82, 150) | (1517, 82, 150) | PASS')
NK('ev_v025', 'Mor', VO, 'V025 | S11 step lengths {2,3,4,5,>=7} | {2: 346, 3: 737, 4: 594, 5: 64, 7: 7}')
NK('ev_spec5', 'Mor', SPEC, '[N5] calendar identity w_(t+1) = w_t + (day gap) mod 7 holds on every S11 transition: True')
NK('ev_rs120', 'Mor', RSW, "S120 | PASS | threshold = 2 * 7 / (slots per week), for all 11 | got {'S1': 14, 'S2': 14, 'S3': 14, 'S4': 14, 'S5': 14, 'S6': 14, 'S7': 14, 'S8': 7, 'S9': 7, 'S10': 7, 'S11': 7}")
# EV-D AP1 / A1a / A1b
NK('ev_tr100', 'Mor', TRU, 'PASS T100 theta : [14, 14, 14, 14, 14, 14, 14, 7, 7, 7, 7] | theta(r) = 2*7/|Slot(r)|')
NK('ev_tr210', 'Mor', TRU, 'PASS T210 blocks-from-time-only : 26 | הכלל קורא רק (t_n,t_{n+1},r) ומייצר 26 בלוקים')
NK('ev_tr211', 'Mor', TRU, 'PASS T211 S11-blocks : [1001, 1, 48, 345, 191, 1, 82, 80] | מול הקורפוס מילה במילה')
NK('ev_tr300', 'Mor', TRU, 'PASS T300 A1b-mod7 : True')
NK('ev_rs200', 'Mor', RSW, 'S200 | PASS | regime changes | got 10 | want 10')
NK('ev_v052', 'Mor', VO, 'V052 | breaks (h>=14 S1-S7, h>=7 S8-S11, inside regime) | 15 | 15 | PASS')
NK('ev_v054', 'Mor', VO, 'V054 | combined segments (regime change or break) = 10+15+1 | 26 | 26 | PASS')
NK('ev_v056', 'Mor', VO, 'V056 | S11 break transitions (index inside S11) and h | [(1000, 39), (1001, 7), (1049, 33), (1394, 21), (1585, 9), (1586, 7), (1668, 11)]')
NK('ev_v058', 'Mor', VO, 'V058 | S11 transitions inside block / crossing | (1741, 7) | (1741, 7) | PASS')
NK('ev_v050', 'Mor', VO, 'V050 | Jan-1 events (year change between consecutive annual-period records) | 31 | 31 | PASS')
LOCAL('ev_r5_jan1', R5, 'Jan-1 events between consecutive annual-period records: 31', 'rerun here; equals V050')
# EV-E counter and counting
NK('ev_v047', 'Mor', VO, 'V047 | counter period: id == n - 575 | 2948 | 2948 | PASS')
NK('ev_v048', 'Mor', VO, "V048 | annual period: id == 100*(yy)+ord: matches of 1610; mismatching ids (first,last,count) | (1598, ((9541, '1995-10-12'), (9552, '1995-12-26'), 12))")
NK('ev_v049', 'Mor', VO, 'V049 | annual period: within-year id gaps (id 9540 missing) | [(9539, 9541)] | [(9539, 9541)] | PASS')
NK('ev_v081', 'Mor', VO, 'V081 | |D_S11| = 7*binom(37,6) | 16273488 | 16273488 | PASS')
NK('ev_v082', 'Mor', VO, 'V082 | |D_S11 after M4| | 16263286 | 16263286 | PASS')
NK('ev_v084', 'Mor', VO, 'V084 | |Omega_S11| (M1-M4, x6 holes {12,14}) | 16211398 | 16211398 | PASS')
NK('ev_v088', 'Mor', VO, 'V088 | |ImPhi| = binom(37,7)-binom(30,7)+|D_dup| (before M4) | 10898616 | 10898616 | PASS')
NK('ev_v125', 'Mor', VO, 'V125 | Ehrhart L(t)=binom(t+6,6): L(31) | 2324784 | 2324784 | PASS')
NK('ev_sc19', 'Mor', SC, '[I19] Ehrhart: interior lattice points of P_128 = (-1)^7 L(-1) = h*_7: 4688720 = 4688720 : PASS')
NK('ev_sc20', 'Mor', SC, '[I20] Ehrhart: sum h* = normalized volume: 33693524850 = 33693524850 : PASS')
# EV-F conservation laws
NK('ev_v101', 'Mor', VO, 'V101 | S1: sum g = N_A-6, all records | 4558 | 4558 | PASS')
NK('ev_v102', 'Mor', VO, 'V102 | S2: sum m = N_A-1, all records | 4558 | 4558 | PASS')
NK('ev_v103', 'Mor', VO, 'V103 | S3: sum dg = 0 and sum dm = 0, transitions inside regimes | 4547 | 4547 | PASS')
NK('ev_v104', 'Mor', VO, 'V104 | S4: z mod K == C-1, all records | 4558 | 4558 | PASS')
NK('ev_v105', 'Mor', VO, 'V105 | S4: dC == dz (mod K), transitions inside regimes | 4547 | 4547 | PASS')
NK('ev_inv_dz', 'Mor', SA + 'out_01_invariants.txt', 'dz = dC (mod 7) on every step : True')
NK('ev_inv_l3', 'Mor', SA + 'out_01_invariants.txt', 'L3: of them, exact equality      : 829 of 829')
NK('ev_snf', 'Mor', SA + 'out_09_congruence.txt', 'Smith invariant factors of the difference lattice: [1, 1, 1, 1, 1, 1, 1]')
# EV-G vertices, faces, cones, separations, exclusions
NK('ev_hull_v', 'Mor', HULL, '[V1] vertices of conv(S): 79 (of 79 candidates)')
NK('ev_hull_f', 'Mor', HULL, '[H1] PASS facets (distinct exact hyperplanes): 128')
NK('ev_hull_s', 'Mor', HULL, '[H2] PASS every point of S (all 10898616) satisfies every facet inequality exactly')
NK('ev_sc_fv', 'Mor', SC, '[I01] f-vector recomputed = certificate f-vector: [79, 465, 1224, 1775, 1476, 665, 128] = [79, 465, 1224, 1775, 1476, 665, 128] : PASS')
NK('ev_v092', 'Mor', VO, 'V092 | f-vector Euler characteristic 79-465+1224-1775+1476-665+128 | 2 | 2 | PASS')
NK('ev_v093', 'Mor', VO, 'V093 | Fac1..Fac7 sizes sum 8+1+50+31+7+19+12 | 128 | 128 | PASS')
NK('ev_sc_car', 'Mor', SC, '[D4] carrier faces of S (faces of P_128 whose relative interior contains >= 1 point of S, incl. P_128 itself): 954')
NK('ev_sc_dup', 'Mor', SC, '[I17] S_dup ∩ int(P_128) = ∅ (every m in S_dup lies on a facet): points of S_dup with no tight facet: 0 = 0 : PASS')
NK('ev_p128_act', 'Mor', SA + 'out_02_p128_active.txt', 'facets ever active : 77 of 128')
NK('ev_p128_int', 'Mor', SA + 'out_02_p128_active.txt', 'states strictly interior     : 820 of 1749')
NK('ev_cone_ms', 'Mor', TL6, '[4.8] cone of steps Mon->Sat,w=0     M=   9 affdim 7 : proper (20 inequalities, 0 equations)')
NK('ev_cone_tt', 'Mor', TL6, '[4.8] cone of steps Thu->Tue,w=0     M=   9 affdim 7 : proper (28 inequalities, 0 equations)')
NK('ev_cone_sm', 'Mor', TL6, '[4.8] cone of steps Sat->Mon,w=0     M=   9 affdim 7 : proper (7 inequalities, 0 equations)')
NK('ev_cone_st', 'Mor', TL6, '[4.8] cone of steps Sat->Thu,w=0     M=  12 affdim 7 : proper (7 inequalities, 0 equations)')
NK('ev_cone_tab', 'Mor', CONES, '| מחלקה Sat→Thu | 12 | כן |')
NK('ev_sep_fri', 'Mor', TL6, '[4.7] states: bipartitions     {Fri} | rest                                 n =    1 + 1748 (M = 1749): separable True')
NK('ev_v078', 'Mor', VO, 'V078 | type I regimes: records with C in x | 0 | 0 | PASS')
NK('ev_v076', 'Mor', VO, "V076 | smallest k with C <= x_k in every record (S2,S9,S10,S11) | {'S2': 2, 'S9': 5, 'S10': 4, 'S11': 4}")
NK('ev_v080', 'Mor', VO, 'V080 | S11: j distribution; records with C == x4 | ({0: 1073, 1: 526, 2: 126, 3: 24}, 2)')
NK('ev_v070', 'Mor', VO, 'V070 | M1: k <= x_k <= N_A-6+k, all records | 4558 | 4558 | PASS')
NK('ev_v071', 'Mor', VO, 'V071 | M3: 1 <= C <= K, all records | 4558 | 4558 | PASS')
NK('ev_v107', 'Mor', VO, 'V107 | Y2: first record of each new regime satisfies M1, M3, M4 of the new regime | 10 | 10 | PASS')
# EV-H certificates (in addition to branch 2 certificates a2_k13*, a4v_out, cl_*, deg_cert)
NK('ev_tl6_cert', 'Mor', TL6, 'certificate geometric_study/1_hull_certificate.json sha256 955447d6546d6f0d91fe473a7fd27b26e2d39708f5ce89bd14c3355d530c48d8')
NK('ev_sc_tri', 'Mor', SC, '[I22] triangulation: sum of |det| over 2,915 simplices = normalized volume: 33693524850 = 33693524850 : PASS')
NK('ev_a2_ver', 'Mor', 'robot/automata/out/a2_k13_proof.txt', 'VERIFIED: top-level conflict -> UNSATISFIABLE', ref=RE)
# EV-I degrees of freedom
NK('ev_spec11', 'Mor', SPEC, '[N11] skew product per C-fibre: affine map in 6 free gap coordinates per target = 7 unknowns')
NK('ev_spec12', 'Mor', SPEC, '[N12] an affine map on an 8-dimensional affine space is fixed by 8+1 = 9 affinely independent points')
NK('ev_spec15', 'Mor', SPEC, '[N15] degree 3: rank over F_37 of the degree-<=d design on the 1749 S11 states, dropping s0..s6 in turn: [165, 165, 165, 165, 165, 165, 165]; identical: True')
NK('ev_spec17', 'Mor', SPEC, '[N17] affine (H2/H4): parameters m=9; windows W=1740; longest span S=10; guaranteed recovery of a law with at most 173 exceptions')
NK('ev_inv_rank', 'Mor', SA + 'out_01_invariants.txt', 'affine rank in V_0 : 7 of 7')
NK('ev_hull_dim', 'Mor', HULL, '[H3] PASS every facet contains 7 affinely independent points of S (is 6-dimensional)')
NK('ev_spec13', 'Mor', SPEC, '[N13] S11 states with at least one gap s_i = 0 (on the boundary of the simplex): 1304 of 1749')
# EV-J words, forbidden words, empty words
NK('ev_a7forb', 'Mor', A7, "forbidden 2-words: [] ; forbidden 3-words: 6 of 27 [('r1', 'r2', 'r1'), ('r1', 'r2', 'r3'), ('r1', 'r3', 'r1'), ('r2', 'r1', 'r2'), ('r3', 'r2', 'r1'), ('r3', 'r2', 'r3')]")
NK('ev_x1sup', 'Mor', X1, 'C3 supports observed: [(), (0,), (0, 2), (0, 2, 4), (0, 2, 5), (0, 3), (0, 4), (0, 4, 6), (0, 5), (1, 4), (1, 4, 6), (2, 4), (4,)]')
NK('ev_x1empty', 'Mor', X1, 'proper non-empty subsets of observed supports that are NOT observed: [(0, 6), (1,), (1, 6), (2,), (2, 5), (3,), (4, 6), (5,), (6,)]')
NK('ev_x1cells', 'Mor', X1, 'cells (C,h,p) observed: 89 for 1749 events')
NK('ev_jc4', 'Mor', JC, 'J4. distinct weekly support sets (offsets from Tuesday) that occur: 12')
NK('ev_v022', 'Mor', VO, "V022 | nominal (wd_n, wd_n+1, h) triples | [(1, 1, 7, 'S1-7'), (1, 5, 4, 'S8-11'), (5, 1, 3, 'S8-11')]")
# EV-K "over 200 automata": candidates found in the outputs (not pinned to one)
N('ev_200_s10', 'Mor99', '6dd4220', 'angel33/limit/computations/07_reset_conflict.out', 'S10: single block, 220 outputs; exact minimal autonomous machine size = 218', 'ev')
N('ev_200_s1', 'Mor99', '6dd4220', 'angel33/limit/computations/07_reset_conflict.out', 'S1: single block, 169 outputs; exact minimal autonomous machine size = 168', 'ev')
NK('ev_200_aud', 'Mor', 'robot/audit77/AUDIT_77.md', '**הקבצים:** ‏73 בקטגוריה B01 ו-4 בקטגוריה B02 (11_transducer).', 'audit of 77 automata files (doc, not a computation output)', kind='doc')
NK('ev_200_reg', 'Mor', 'robot/automata/registry_automata.tsv', '#\tunit\tfile\tstatus\tcodes\tnote', 'registry of 77 automata files (78 lines incl. header)', ref=RE)

# ---------- resolve every node ----------
def reach(r, c):
    refs = git(r, 'for-each-ref', '--contains', c, '--format=%(refname)').split()
    return refs
rows = []
for id, n in NODES.items():
    if n.get('missing'):
        n.update(status='MISSING', signed='—'); continue
    if n.get('local'):
        lp = os.path.join(os.path.dirname(os.path.abspath(OUT)), n['path'])
        raw = open(lp, 'rb').read()
        if n['key'].encode() not in raw: raise SystemExit(f'{id}: key line not found verbatim in local {lp}')
        sha = hashlib.sha256(raw).hexdigest()
        n.update(repo='local', commit='—', blob='', sha=sha, size=len(raw), trunc=False, status='RERUN-HERE', at_orig=[], restored=[],
                 other=[], via='', link=n['path'], signed=('✍️ ' + SIGNED[sha]) if sha in SIGNED else 'לא', lines=raw.count(b'\n'))
        continue
    r, c, path = n['repo'], n['commit'], n['path']
    blob = git(r, 'rev-parse', f'{c}:{path}').strip()
    if not re.fullmatch(r'[0-9a-f]{40}', blob): raise SystemExit(f'{id}: no blob at {r}:{c}:{path}')
    raw, data, trunc = content(r, c, path)
    if n['key'] is not None and n['key'].encode() not in data:
        raise SystemExit(f'{id}: key line not found verbatim in {r}:{c}:{path}')
    sha = hashlib.sha256(raw).hexdigest()
    tips = TIP.get(blob, [])
    at_orig = sorted({ref for ref, rr, p in tips if p == path and rr == r})
    restored = sorted({f'{ref}:{p}' for ref, rr, p in tips if p.startswith('Kiki2/restore/') and not n['regen']})
    other = sorted({f'{ref}:{p}' for ref, rr, p in tips if not (p == path and rr == r)})
    if n['regen']: st = 'REGENERATED'
    elif at_orig: st = 'ORIGINAL'
    elif restored: st = 'DELETED-RESTORED'
    elif other: st = 'COPY-ONLY'
    else: st = 'DELETED-REACHABLE'
    via = ''
    if st == 'DELETED-REACHABLE':
        rr = reach(r, c); via = ', '.join(x.replace('refs/remotes/origin/', 'origin/') for x in rr[:3]) or 'commit object only'
    n.update(blob=blob, sha=sha, size=len(raw), trunc=trunc, status=st, at_orig=at_orig, restored=restored, other=other, via=via,
             link=link(r, c, path), signed=('✍️ ' + SIGNED[sha]) if sha in SIGNED else 'לא',
             lines=(data.count(b'\n') if not path.endswith('.drat.gz') else None))
json.dump(NODES, open(os.path.join(OUT, 'tree_nodes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(OUT, 'tree_nodes.tsv'), 'w', encoding='utf-8') as f:
    f.write('id\trepo\tcommit\tpath\tstatus\tsigned\tsha256\tblob\ttruncated\tat_original_path_on\tcopies\tkey\n')
    for id, n in NODES.items():
        if n.get('missing'): f.write(f"{id}\t\t\t\tMISSING\t—\t\t\t\t\t\t{n['text']}\n"); continue
        f.write('\t'.join(map(str, [id, n['repo'], n['commit'], n['path'], n['status'], n['signed'], n['sha'], n['blob'], n['trunc'],
                                    ';'.join(n['at_orig']), ';'.join(n['other'][:3]), (n['key'] or '').replace('\t', ' ')])) + '\n')
from collections import Counter
print('nodes', len(NODES), Counter(n['status'] for n in NODES.values()), 'signed', sum(1 for n in NODES.values() if n['signed'].startswith('✍️')))
