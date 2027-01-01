"""Registry of the 77 automata files (73 B01 + 4 B02) with links and audit codes.
args: b01.txt (77 paths) mor_original_paths.txt (lines 'branch<TAB>path' that exist in Mor) -> ../registry_automata.tsv"""
import sys,os
MOR99='https://github.com/beautiti/Mor99/blob/6f40dd074dc4cd52670694df0fbe33e1d2ce601c/'
MOR={'claude__fix-dynamic-system-state-1749-lbkkhg':'6e02a9d2ad0f612035bcbda3e3ef1ac0afb207e9',
     'claude__serene-meitner-ufbwlj':'95715cf79714a16504b1f7d2ded5cb95cff3faa5',
     'claude__github-documentation-system-pm8w4q':'014263ef60abaf68c608f3d0f5b9742c9d646562'}
exist=set(l.rstrip('\n') for l in open(sys.argv[2]))
# audit codes (see 10_CORE_ERRORS_AUTOMATA.md): TA1 no AP1 reset / cross-block steps; TA2 wrong block rule; TA3 comp1 class (not canonical);
# TA4 reset q0 ignores rho_beg (refuted at every k); TA5 description bound not titi2 L_max; TA6 split not by blocks;
# TA7 memory pooled across histories (GARP / cumulative counters); TA8 vacuous key (all states distinct); TA9 certificate covers a non-AP1 formula
RULES=[  # (substring, unit, status, codes, note)
 ('Tomi1/computations/c8_mealy.py','U1 Tomi1 c8','ERR-partial','TA2,TA3,TA4','modes S11_free + v0 correct (AP1); per_segment_reset=TA2; global=TA1; v2 cls from T6 = comp1 (TA3); S11_reset = TA4. Run interrupted, no output'),
 ('Tomi1/computations/c8_control','U1 Tomi1 c8','OK','—','planted 3-state control: UNSAT k=2, SAT k=3 in S11, S11_reset, S11_free'),
 ('Tomi1/computations/c8_reset_first_steps','U1 Tomi1 c8','OK','TA4 (shown)','shows the block-start conflict: (Sat,3) -> C=3,1,6,6; refutes reset-q0 at any k'),
 ('Tomi1/computations/c8_rupcheck','U1 Tomi1 c8','OK','—','independent RUP checker (deletions ignored: sound). Recompiled and used here for the AP1 certificates'),
 ('Tomi2/computations/t2_c1_mealy_reset','U2 Tomi2 C1','OK-refuted','TA3,TA4','reset q0 + AP1 8 blocks: UNSAT is forced by block-start conflict (not by k)'),
 ('Tomi2/computations/t2_c1b_mealy_freestart','U2 Tomi2 C1','OK','TA3 (v2 only)','AP1 8 blocks, free start = the Def 9.1 reading. v0 correct; v2 uses comp1 class'),
 ('Tomi2/computations/t2_c1_c1b_out','U2 Tomi2 C1','OK','TA3 (v2 rows)','K=13: reset UNSAT 0s; free UNSAT 11-77s'),
 ('Tomi2/computations/t2_c1c_mealy_all','U2 Tomi2 C1','OK-partial','TA2 (GAPS=5),TA3 (v2)','GAPS=7 = AP1 (correct); GAPS=5 (h>7, 6 blocks) merges across the two h=7 breaks'),
 ('Tomi2/computations/t2_c1c_out','U2 Tomi2 C1','OK-partial','TA2 (h>7 rows),TA3 (v2)','planted controls OK; K=30 q0 UNSAT (TA4)'),
 ('Tomi2/computations/t2_c1d_out','U2 Tomi2 C1','OK','TA3 (v2)','free AP1: v0 UNSAT K=14,15,16; v0 K=17 TIMEOUT; v2 UNSAT K<=17 (comp1)'),
 ('Tomi2/computations/t2_c1e_out','U2 Tomi2 C1','OPEN','—','v0 K=17 rerun without timeout: header only, no result'),
 ('step1749_rebuild/T4_mealy.py','U3 T4 (Z3)','ERR','TA1,TA5,TA6','one path over 1,748 steps (7 cross-block); MDL k*|S|*(ceil log2 k+3) instead of L_max; split 1400 not by blocks'),
 ('step1749_rebuild/out_T4_mealy','U3 T4 (Z3)','ERR','TA1','k<=12 UNSAT, k=13 unknown (no reset)'),
 ('step1749_rebuild/out_T4_control','U3 T4 (Z3)','OK-misread','TA6','planted control OK; "forced 0/348" misread (corrected in 07 §0.3)'),
 ('unified_units/07_T4_T1B','U4 T4 rerun','ERR-partial','TA1,TA3,TA7','report: T4 full/split without reset; T1B GARP pooled across histories; hidden counters cumulative; §3.1 vacuity stated correctly'),
 ('unified_units/08_T4_k13','U4 T4 rerun','ERR-partial','TA1,TA3,TA9','DRAT-certified k=13 UNSAT, but for the no-reset formula'),
 ('CAL_params/cal_fd.py','U5 CAL','ERR-partial','TA1,TA3','functional dependency of calendar-B parameters, all consecutive steps pooled'),
 ('CAL_params/k13_B_','U5 CAL','ERR-partial','TA1,TA3,TA9','CNF/DRAT for k=13 with calendar parameter added to input; no reset'),
 ('CAL_params/log_cal13','U5 CAL','ERR-partial','TA1,TA3','7 calendar parameters: all UNSAT at k=13 (no reset)'),
 ('CAL_params/out_cal_fd','U5 CAL','ERR-partial','TA1,TA3','FD tables'),
 ('CAL_params/out_check','U5 CAL','OK','TA9','RUP check VERIFIED for the CAL certificates'),
 ('CAL_params/runcal','U5 CAL','ERR-partial','TA1','driver'),
 ('CAL_params/t4_cal13','U5 CAL','ERR-partial','TA1,TA3','t4_exact13 + one Hebrew parameter of date n+1'),
 ('T4_rerun/checker/out_check_k13','U4 T4 rerun','OK','TA9','4 certificates VERIFIED (formula = no reset)'),
 ('T4_rerun/checker/rupcheck','U4 T4 rerun','OK','—','RUP checker (same design as Tomi1 c8_rupcheck)'),
 ('T4_rerun/checker/t','U4 T4 rerun','OK','—','checker self-tests'),
 ('T4_rerun/cones.py','U4 T4 rerun','ERR-partial','TA1,TA3','cones of v_n=m_{n+1}-m_n over all 1,748 steps; classes comp1'),
 ('T4_rerun/out_cones','U4 T4 rerun','ERR-partial','TA1,TA3','—'),
 ('T4_rerun/control_records','U4 T4 rerun','OK','—','control data: C replaced in 1,473/1,749 rows, x and dates unchanged'),
 ('T4_rerun/hidden.py','U4 T4 rerun','ERR','TA3,TA7','counters added/replaced cumulative over all S11 (not reset at AP1); comp1 class'),
 ('T4_rerun/out_hidden','U4 T4 rerun','ERR','TA3,TA7','—'),
 ('T4_rerun/k13_','U4 T4 rerun','ERR-partial','TA1,TA9','CNF/DRAT, no-reset formula (valid certificate of a non-AP1 question)'),
 ('T4_rerun/log_k13_exact','U4 T4 rerun','ERR-partial','TA1','—'),
 ('T4_rerun/log_t1b_B','U4 T4 rerun','ERR','TA1,TA3,TA7','GARP cycles per class, pooled across blocks and histories'),
 ('T4_rerun/log_v','U4 T4 rerun','ERR-partial','TA1,TA3 (v2)','no reset: v0 full/split UNSAT K<=17; v2 full K=17 unknown; v2 split UNSAT K<=17'),
 ('T4_rerun/out_space_check','U4 T4 rerun','OK','—','colex rank, z = 7*colex+C-1, |D|, |Phi(D)|: static identities, consistent with titi2'),
 ('T4_rerun/run','U4 T4 rerun','ERR-partial','TA1','drivers'),
 ('T4_rerun/space_check.py','U4 T4 rerun','OK','—','static checks'),
 ('T4_rerun/t1b_B.py','U4 T4 rerun','ERR','TA1,TA3,TA7','argmax over N_J1 with one utility per class (pooled across H_n)'),
 ('T4_rerun/t4_control.py','U4 T4 rerun','OK','—','planted control for the new encoding'),
 ('T4_rerun/t4_exact13.py','U4 T4 rerun','ERR-partial','TA1,TA3 (v2)','k=13 only, no reset; Adm = M4 (C<=x4), freeze redundant'),
 ('T4_rerun/t4_sb.py','U4 T4 rerun','ERR-partial','TA1,TA3 (v2)','no reset (X(0,0) only)'),
 ('step1749_analysis/11_transducer.py','U6 11_transducer','ERR','TA1,TA6,TA8','3-step window crosses AP1 in 17 windows; split 1500 not by blocks; keys with x_n vacuous (all states distinct)'),
 ('step1749_analysis/out_11_transducer','U6 11_transducer','ERR','TA1,TA8','—'),
]
out=['#\tunit\tfile\tstatus\tcodes\tnote\tlink_Mor99_Titi\tlink_original_Mor']
for i,p in enumerate([l.strip() for l in open(sys.argv[1]) if l.strip()],1):
    rule=next((r for r in RULES if r[0] in p),None); assert rule,p
    orig=''
    for b,sha in MOR.items():
        if '/'+b+'/files/' in p:
            sub=p.split('/files/',1)[1]; br=b.replace('__','/')
            if br+'\t'+sub in exist: orig=f'https://github.com/beautiti/Mor/blob/{sha}/{sub}'
    out.append('\t'.join([str(i),rule[1],p,rule[2],rule[3],rule[4],MOR99+p.replace('(','%28').replace(')','%29'),orig]))
open('../registry_automata.tsv','w').write('\n'.join(out)+'\n'); print(len(out)-1,'rows')
