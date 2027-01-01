"""Classify the 905 files removed by commit bf868e2 (PR #12) into computational groups.
Usage: python3 -I classify.py <dir with extracted files> <parent_tree.tsv> <out.tsv>
Rules are ordered; first match wins. Each group = (id, category, claim tested, object of the claim)."""
import os, re, sys, collections
ROOT, TREE, OUT = sys.argv[1:4]
R = [
 ('VAL',   r'(selftest|/validation/|_selftest|i3_selftest|/tests\.py$|investigation7/s8\.py|t_validate|_control\.|t4_control|CONTROL)'),
 ('DATA',  r'(\.xlsx$|jspreadsheet|/uploads/|/raw/|table7_sorted|combinations_QWERTY|stage2_colex_formal\.csv|records\.csv|s11\.json$|seq\.json$|/data\.json$)'),
 ('INFRA', r'(render|check_report|check_coverage|/check\.py$|t_check|i3_check|check2|check_review|mark\.py|coverage\.py|crosscheck|make_all|run_all|run\.sh|run13|REGISTRY|CHECKLIST|MANIFEST|HANDOFF|SHA256|\.sha256$|\.gitignore|FILE_INVENTORY|\.zip$|\.tar\.gz$|PASS\.md|FAIL\.md|DOMAINS\.md|GAPS\.md|README|marked\.md$|check_output|report\.py$|build_doc|build_xlsx|build_report|build_final|build_math|build_axioms|build_constraints|build10|build07|build08|xcommon|common\.py$|common_ext|solvers\.py|i3_lib|t_lib|s_lib|i2_lib|lib\.py$|t_cost|agg\.py|t_aggregate|_selection_co|run\.py$|s10\.py|AGENT_INSTRUCTIONS|test_specification|submitted_findings)'),
 ('AUTO',  r'(T4_rerun/(t4|log_v|log_k13|checker|.*\.cnf|.*\.drat)|t4_cal13|08_T4|07_T4|10_REPEATS|REPEATS/|k13|rupcheck|mealy)'),
 ('SEL',   r'(t1b|T1B|p2fiber|p2_locked|p1cycle|p1_locked|cones|hidden|exact_spec_p2p1|06_GAP_INDEX)'),
 ('GEN',   r'(p3ext|p3e13|p3e2|exact_spec\.py|complete_spec|11_EXT|12_EXACT|14_LOCKED|15_FULL|LOCKED/|EXT/|analysis_scripts/generator/(analyze_generator|GENERATOR_REPORT|generator_results)|cal_fd|CAL_params)'),
 ('BLINDREP', r'(unified_units/BLIND/|16_BLIND|17_CRITIC)'),
 ('ENC',   r'(colex|stage2/|stage2_formal|signature|codec|verify_answers|T12_bijection|space_check|09_SPACES|STAGE2)'),
 ('SEG',   r'(structural_breaks|stage1_sec2|segments_checks|SEGMENTS|relations|full_4558/pasted_(piecewise|4558_regimes|KEY)|T03_rowcounts|T04_segment)'),
 ('TIME',  r'(stage1_time|abc_clock|investigation6/|investigation7/|inv3_time|inv7_interim|WORK_PROTOCOL_TIME|TIME_IN_DISCRETE|i4_|i5_|report4|report5|investigation4|investigation5|full_4558/pasted_full_stats)'),
 ('TRANS', r'(lattice_path|investigation3/|inv2/|examiner_review/|T10_transfer|T13_transitions|T15_entropy|T07_gap|c2_sample|c4_info|z_dz|momentum|AUDIT_REPORT|REPORT_investigation2|KNOWLEDGE_MAP|blind_audit/agent_workspace/outputs/T1[035])'),
 ('SPACE', r'(math_axioms|math_structure|chi_D|constraints|structure_log|structure_tests|recheck_table|verify_structure|facts4q|answer4q|why_329|filter_enum|matrix_350|verify_claims|math_compute|math_corrected|discrete_combinatorial_system/|c1_space|c3_structure|c5_derived|c6_completion|c7_claims|stage0_core|REPORT_corrected|examiner_recomputation/|blind_audit/|defs\.py|expected_logs|SYNTHESIS|CONVERSIONS|FINDINGS|FRAMEWORK)'),
 ('STAT',  r'(full_4558/)'),
 ('SYNTH', r'(unified_units/0[1-5]_|unified_units/1[38]_|unified_units/)'),
]
tree = dict(l.rstrip('\n').split('\t')[::-1] for l in open(TREE))
files = []
for root, _, fs in os.walk(ROOT):
    for f in fs: files.append(os.path.relpath(os.path.join(root, f), ROOT))
blobcount = collections.Counter(tree[p] for p in files)
out = open(OUT, 'w'); cnt = collections.Counter(); un = []
out.write('path\tgroup\tkind\tblob\tcopies_in_set\n')
for p in sorted(files):
    g = next((gid for gid, rx in R if re.search(rx, p)), 'OTHER')
    ext = p.rsplit('.', 1)[-1] if '.' in os.path.basename(p) else ''
    kind = 'script' if ext in ('py', 'sh', 'c') else 'report' if ext in ('md', 'html', 'docx') else 'output' if ext in ('txt', 'json', 'csv', 'out', 'log', 'tsv') else 'binary/other'
    cnt[g] += 1
    if g == 'OTHER': un.append(p)
    out.write(f'{p}\t{g}\t{kind}\t{tree[p]}\t{blobcount[tree[p]]}\n')
print(dict(cnt)); print('distinct contents:', len(blobcount))
for p in un: print('  OTHER', p)
