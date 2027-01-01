# עץ 2: אבני דרך בדרך לגילוי המערכת, לא רלוונטיים להמשך

מקרא: py = קוד חישוב · out = פלט או רישום חישובי (txt/json/csv/tsv/out) · doc = מסמך · data = נתונים גולמיים · zip = ארכיון. המספר בסוגריים = מספר תכנים ייחודיים (ביט-בביט) בתיקייה. כל תוכן מופיע פעם אחת, במיקום הקנוני שלו: titi3 קודם, אחר כך ענף אחר ב-Mor, אחר כך ענף ב-Mor99, ואחר כך copies של Mor99. הרשימה המלאה, קובץ-קובץ עם סיבת הסיווג, נמצאת ב-RELEVANCE_MAP.tsv.

## C. אבני דרך שנבדקו ונמצאו שגויות

נבדקו ב-`robot/registry.tsv` (קודי T1–T9: איפוס לא מיושם, בלוק שגוי, שבוע מעוגן לשלישי, ערבוב משטרים, הטלה לרכיב, זהות כממצא דינמי, מוסכמת φ) או ב-`robot/audit77` (פסול/חלקי). הקוד המדויק לכל קובץ ב-RELEVANCE_MAP.tsv.

**112 תכנים ייחודיים** (py 43, פלט/רישום 66, מסמך 3, נתונים 0, zip 0).

```
├── Mor · claude/dazzling-edison-5c0ijv/  [3: py:3]
│   └── simplx/  [3: py:3]
│       ├── structure/  [1: py:1]
│       │   └── G2_h_structure.py  (py)
│       ├── unified/  [1: py:1]
│       │   └── X1_unified.py  (py)
│       └── weighted/  [1: py:1]
│           └── W2_weighted.py  (py)
├── Mor · claude/festive-brown-05zgwx/  [5: py:5]
│   └── s11_alphabet/  [5: py:5]
│       ├── A1_joint_state.py  (py)
│       ├── A7_skew_product.py  (py)
│       ├── A8a_cloud_4558.py  (py)
│       ├── A8b_cloud_31Delta6.py  (py)
│       └── A8c_cloud_31Delta6_C7.py  (py)
├── Mor · claude/serene-meitner-ufbwlj/  [22: out:22]
│   └── unified_units/  [22: out:22]
│       ├── CAL_params/  [14: out:14]
│       │   ├── k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   ├── k13_B_heb_day_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       │   ├── k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   ├── k13_B_heb_month_no(Nisan=1)_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       │   ├── k13_B_leap_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   ├── k13_B_leap_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       │   ├── k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   ├── k13_B_metonic_year_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       │   ├── k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   ├── k13_B_rosh_hashana_weekday_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       │   ├── k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   ├── k13_B_year_kind_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       │   ├── k13_B_year_length_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│       │   └── k13_B_year_length_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│       └── T4_rerun/  [8: out:8]
│           ├── k13_v0_split_constr-off_sb-off_cadical153.cnf.gz  (out)
│           ├── k13_v0_split_constr-off_sb-off_cadical153.drat.gz  (out)
│           ├── k13_v0_split_constr-off_sb-on_cadical153.cnf.gz  (out)
│           ├── k13_v0_split_constr-off_sb-on_cadical153.drat.gz  (out)
│           ├── k13_v2_full_constr-on_sb-on_cadical153.cnf.gz  (out)
│           ├── k13_v2_full_constr-on_sb-on_cadical153.drat.gz  (out)
│           ├── k13_v2_split_constr-on_sb-on_cadical153.cnf.gz  (out)
│           └── k13_v2_split_constr-on_sb-on_cadical153.drat.gz  (out)
├── Mor · simplx/  [1: py:1]
│   └── simplx/  [1: py:1]
│       └── joint/  [1: py:1]
│           └── joint_check.py  (py)
├── Mor · titi3/  [68: py:21 out:44 doc:3]
│   ├── branch_docs/  [64: py:19 out:42 doc:3]
│   │   ├── Mor/  [27: out:24 doc:3]
│   │   │   ├── admiring-babbage-6frgmj/  [1: out:1]
│   │   │   │   └── master_synthesis/  [1: out:1]
│   │   │   │       └── outputs/  [1: out:1]
│   │   │   │           └── recompute_S11_output.txt  (out)
│   │   │   ├── dazzling-edison-5c0ijv/  [3: out:3]
│   │   │   │   └── simplx/  [3: out:3]
│   │   │   │       ├── structure/  [1: out:1]
│   │   │   │       │   └── outputs/  [1: out:1]
│   │   │   │       │       └── G2_h_structure.txt  (out)
│   │   │   │       ├── unified/  [1: out:1]
│   │   │   │       │   └── outputs/  [1: out:1]
│   │   │   │       │       └── X1_unified.txt  (out)
│   │   │   │       └── weighted/  [1: out:1]
│   │   │   │           └── outputs/  [1: out:1]
│   │   │   │               └── W2_weighted.txt  (out)
│   │   │   ├── festive-brown-05zgwx/  [3: out:3]
│   │   │   │   └── s11_alphabet/  [3: out:3]
│   │   │   │       ├── A1_joint_state_output.txt  (out)
│   │   │   │       ├── A7_skew_product_output.txt  (out)
│   │   │   │       └── A8a_cloud_4558_output.txt  (out)
│   │   │   ├── fix-dynamic-system-state-1749-lbkkhg/  [3: out:3]
│   │   │   │   ├── step1749_analysis/  [1: out:1]
│   │   │   │   │   └── out_11_transducer.txt  (out)
│   │   │   │   └── step1749_rebuild/  [2: out:2]
│   │   │   │       ├── out_T4_control.txt  (out)
│   │   │   │       └── out_T4_mealy.txt  (out)
│   │   │   ├── serene-meitner-ufbwlj/  [12: out:9 doc:3]
│   │   │   │   └── unified_units/  [12: out:9 doc:3]
│   │   │   │       ├── CAL_params/  [2: out:1 doc:1]
│   │   │   │       │   ├── log_cal13.txt  (out)
│   │   │   │       │   └── out_cal_fd.md  (doc)
│   │   │   │       ├── T4_rerun/  [8: out:8]
│   │   │   │       │   ├── log_k13_exact.txt  (out)
│   │   │   │       │   ├── log_t1b_B.txt  (out)
│   │   │   │       │   ├── log_v0_full.txt  (out)
│   │   │   │       │   ├── log_v0_split.txt  (out)
│   │   │   │       │   ├── log_v2_full.txt  (out)
│   │   │   │       │   ├── log_v2_split.txt  (out)
│   │   │   │       │   ├── out_cones.txt  (out)
│   │   │   │       │   └── out_hidden.txt  (out)
│   │   │   │       ├── 07_T4_T1B_RERUN_AND_CHECKS.md  (doc)
│   │   │   │       └── 08_T4_k13_EXACT_PROOF.md  (doc)
│   │   │   ├── simplex-merge-identity-iilny6/  [1: out:1]
│   │   │   │   └── geometric_study/  [1: out:1]
│   │   │   │       └── 5_dynamics_checks.txt  (out)
│   │   │   ├── simplx/  [2: out:2]
│   │   │   │   └── simplx/  [2: out:2]
│   │   │   │       └── joint/  [2: out:2]
│   │   │   │           └── outputs/  [2: out:2]
│   │   │   │               ├── joint_check.txt  (out)
│   │   │   │               └── joint_geometry.txt  (out)
│   │   │   └── upbeat-brown-osjnq5/  [2: out:2]
│   │   │       └── system_identity/  [2: out:2]
│   │   │           ├── package/  [1: out:1]
│   │   │           │   └── outputs/  [1: out:1]
│   │   │           │       └── 10_identity.txt  (out)
│   │   │           └── identity_log.txt  (out)
│   │   └── Mor99/  [37: py:19 out:18]
│   │       ├── Titi/  [27: py:19 out:8]
│   │       │   ├── angel/  [6: out:6]
│   │       │   │   ├── Tomi1/  [2: out:2]
│   │       │   │   │   └── computations/  [2: out:2]
│   │       │   │   │       ├── c8_control_out.txt  (out)
│   │       │   │   │       └── c8_reset_first_steps_out.txt  (out)
│   │       │   │   └── Tomi2/  [4: out:4]
│   │       │   │       └── computations/  [4: out:4]
│   │       │   │           ├── t2_c1_c1b_out.txt  (out)
│   │       │   │           ├── t2_c1c_out.txt  (out)
│   │       │   │           ├── t2_c1d_out_k14_17.txt  (out)
│   │       │   │           └── t2_c1e_out_k17_v0_notimeout.txt  (out)
│   │       │   ├── master_synthesis/  [1: out:1]
│   │       │   │   └── out/  [1: out:1]
│   │       │   │       └── 01_verify_S11_claims.json  (out)
│   │       │   ├── system_report/  [1: out:1]
│   │       │   │   └── out/  [1: out:1]
│   │       │   │       └── 04_data.json  (out)
│   │       │   └── three_agents_analysis_2026-11-22_to_2026-12-01/  [19: py:19]
│   │       │       └── working_materials/  [19: py:19]
│   │       │           ├── agent2_scratch/  [2: py:2]
│   │       │           │   └── geo/  [2: py:2]
│   │       │           │       └── geometric_study/  [2: py:2]
│   │       │           │           ├── 4_time_layer_v6.py  (py)
│   │       │           │           └── 5_dynamics_checks.py  (py)
│   │       │           └── corpus/  [17: py:17]
│   │       │               ├── Mor/  [15: py:15]
│   │       │               │   ├── claude__admiring-babbage-6frgmj/  [1: py:1]
│   │       │               │   │   └── files/  [1: py:1]
│   │       │               │   │       └── master_synthesis/  [1: py:1]
│   │       │               │   │           └── tools/  [1: py:1]
│   │       │               │   │               └── recompute_S11.py  (py)
│   │       │               │   ├── claude__fix-dynamic-system-state-1749-lbkkhg/  [2: py:2]
│   │       │               │   │   └── files/  [2: py:2]
│   │       │               │   │       ├── step1749_analysis/  [1: py:1]
│   │       │               │   │       │   └── 11_transducer.py  (py)
│   │       │               │   │       └── step1749_rebuild/  [1: py:1]
│   │       │               │   │           └── T4_mealy.py  (py)
│   │       │               │   ├── claude__serene-meitner-ufbwlj/  [11: py:11]
│   │       │               │   │   └── files/  [11: py:11]
│   │       │               │   │       └── unified_units/  [11: py:11]
│   │       │               │   │           ├── CAL_params/  [3: py:3]
│   │       │               │   │           │   ├── cal_fd.py  (py)
│   │       │               │   │           │   ├── runcal.sh  (py)
│   │       │               │   │           │   └── t4_cal13.py  (py)
│   │       │               │   │           └── T4_rerun/  [8: py:8]
│   │       │               │   │               ├── cones.py  (py)
│   │       │               │   │               ├── hidden.py  (py)
│   │       │               │   │               ├── run.sh  (py)
│   │       │               │   │               ├── run13.sh  (py)
│   │       │               │   │               ├── t1b_B.py  (py)
│   │       │               │   │               ├── t4_control.py  (py)
│   │       │               │   │               ├── t4_exact13.py  (py)
│   │       │               │   │               └── t4_sb.py  (py)
│   │       │               │   └── claude__simplex-merge-identity-iilny6/  [1: py:1]
│   │       │               │       └── files/  [1: py:1]
│   │       │               │           └── archive_superseded/  [1: py:1]
│   │       │               │               └── geometric_study_v5/  [1: py:1]
│   │       │               │                   └── 4_time_layer.py  (py)
│   │       │               └── Mor99/  [2: py:2]
│   │       │                   └── claude__three-agents-system-analysis-23x08h/  [2: py:2]
│   │       │                       └── files/  [2: py:2]
│   │       │                           ├── final_decisions/  [1: py:1]
│   │       │                           │   └── run/  [1: py:1]
│   │       │                           │       └── geometric_study/  [1: py:1]
│   │       │                           │           └── 4_time_layer_v6.patched.py  (py)
│   │       │                           └── master_synthesis/  [1: py:1]
│   │       │                               └── code/  [1: py:1]
│   │       │                                   └── 01_verify_S11_claims.py  (py)
│   │       └── titi2/  [10: out:10]
│   │           └── angel33/  [10: out:10]
│   │               ├── claude/  [1: out:1]
│   │               │   └── out/  [1: out:1]
│   │               │       └── transition_matrices.json  (out)
│   │               └── limit/  [9: out:9]
│   │                   ├── computations/  [6: out:6]
│   │                   │   ├── 04_maps.aborted_run1.out  (out)
│   │                   │   ├── 04_maps.crashed_run2.out  (out)
│   │                   │   ├── 04_maps.out  (out)
│   │                   │   ├── 05_mealy_S1.out  (out)
│   │                   │   ├── 05_mealy_S11.out  (out)
│   │                   │   └── 07_reset_conflict.out  (out)
│   │                   └── maps3/  [3: out:3]
│   │                       └── out/  [3: out:3]
│   │                           └── items/  [3: out:3]
│   │                               ├── B13.json  (out)
│   │                               ├── Q5.json  (out)
│   │                               └── Q9.json  (out)
│   ├── discrete_combinatorial_system/  [2: py:1 out:1]
│   │   └── verification/  [2: py:1 out:1]
│   │       ├── structural_checks.py  (py)
│   │       └── structural_checks_log.txt  (out)
│   └── investigation6/  [2: py:1 out:1]
│       ├── results/  [1: out:1]
│       │   └── FULL_stage3.json  (out)
│       └── t_stage45.py  (py)
├── mor99 · Titi/  [6: py:6]
│   └── angel/  [6: py:6]
│       ├── Tomi1/  [3: py:3]
│       │   └── computations/  [3: py:3]
│       │       ├── c8_control.py  (py)
│       │       ├── c8_mealy.py  (py)
│       │       └── c8_reset_first_steps.py  (py)
│       └── Tomi2/  [3: py:3]
│           └── computations/  [3: py:3]
│               ├── t2_c1_mealy_reset.py  (py)
│               ├── t2_c1b_mealy_freestart.py  (py)
│               └── t2_c1c_mealy_all.py  (py)
├── mor99 · copies:Titi/  [1: py:1]
│   └── system_report/  [1: py:1]
│       └── code/  [1: py:1]
│           └── 04_data.py  (py)
├── mor99 · copies:titi2/  [3: py:3]
│   └── angel33/  [3: py:3]
│       └── limit/  [3: py:3]
│           └── computations/  [3: py:3]
│               ├── 04_maps.py  (py)
│               ├── 05_mealy.py  (py)
│               └── 07_reset_conflict.py  (py)
└── mor99 · titi2/  [3: py:3]
    └── angel33/  [3: py:3]
        ├── claude/  [1: py:1]
        │   └── code/  [1: py:1]
        │       └── transition_matrices.py  (py)
        └── limit/  [2: py:2]
            ├── maps3/  [1: py:1]
            │   └── code/  [1: py:1]
            │       └── q_maps.py  (py)
            └── maps4/  [1: py:1]
                └── code/  [1: py:1]
                    └── q_maps.py  (py)
```
## D. אבני דרך שמסמך החוקים אינו נשען עליהן

החקירות הקודמות (investigation3/6/7, analysis_scripts, discrete_combinatorial_system, examiner_*, R1), דוחות ענפים ורשמי מיפוי, וייצואים. הם תיעדו את הדרך, אבל אף טענה במסמך החוקים אינה נשענת עליהם ישירות.

**2471 תכנים ייחודיים** (py 570, פלט/רישום 1296, מסמך 572, נתונים 2, zip 31).

```
├── Mor · claude/R1-blind/  [1: py:1]
│   └── breaks_dependence/  [1: py:1]
├── Mor · claude/branch2-scientific-protocol-6m3gms/  [3: py:3]
│   ├── s11_corrected/  [2: py:2]
│   │   └── facts/  [1: py:1]
│   └── s11_questions/  [1: py:1]
├── Mor · claude/dazzling-edison-5c0ijv/  [21: py:21]
│   └── simplx/  [21: py:21]
│       ├── coords/  [5: py:5]
│       ├── deg23/  [3: py:3]
│       ├── foundations/  [5: py:5]
│       ├── spec/  [1: py:1]
│       ├── structure/  [2: py:2]
│       ├── structure2/  [2: py:2]
│       ├── unified/  [1: py:1]
│       └── weighted/  [2: py:2]
├── Mor · claude/determined-hamilton-qg6l05/  [1: out:1]
│   └── research_mapping/  [1: out:1]
│       └── data/  [1: out:1]
├── Mor · claude/epic-gauss-vc5clg/  [3: py:3]
│   └── prereg/  [3: py:3]
├── Mor · claude/festive-brown-05zgwx/  [18: py:18]
│   └── s11_alphabet/  [18: py:18]
│       └── tests/  [1: py:1]
├── Mor · claude/github-documentation-system-pm8w4q/  [5: out:5]
│   └── domain_documentation_K7/  [5: out:5]
│       ├── inventory/  [1: out:1]
│       └── work_in_progress/  [4: out:4]
│           ├── round2/  [1: out:1]
│           ├── round3/  [2: out:2]
│           └── stage0/  [1: out:1]
├── Mor · claude/mathematical-spaces-dynamics-22ca8g/  [1: py:1]
│   └── investigation8_time_coupling/  [1: py:1]
│       └── v3_geometric/  [1: py:1]
├── Mor · claude/stoic-cannon-9xo0uh/  [6: out:6]
│   └── mapping/  [6: out:6]
│       └── recompute/  [6: out:6]
│           └── codec_out/  [6: out:6]
├── Mor · claude/upbeat-davinci-lmgylr/  [4: py:4]
│   └── simplx/  [4: py:4]
├── Mor · claude/youthful-lamport-vkt3vv/  [5: py:5]
│   └── investigation8_time_element/  [5: py:5]
├── Mor · limor/  [2: doc:2]
├── Mor · simplx/  [3: py:3]
│   └── simplx/  [3: py:3]
│       ├── joint/  [2: py:2]
│       └── joint2/  [1: py:1]
├── Mor · titi3/  [2378: py:493 out:1282 doc:570 data:2 zip:31]
│   ├── analysis_scripts/  [125: py:55 out:54 doc:14 data:2]
│   │   ├── abc_clock/  [2: py:1 out:1]
│   │   ├── blind_audit/  [63: py:40 out:22 doc:1]
│   │   │   ├── agent_workspace/  [61: py:40 out:21]
│   │   │   └── test_specification/  [1: out:1]
│   │   ├── full_4558/  [22: out:12 doc:10]
│   │   ├── generator/  [9: py:3 out:4 doc:1 data:1]
│   │   ├── lattice_path/  [2: py:1 out:1]
│   │   ├── math_compute/  [1: py:1]
│   │   ├── math_corrected/  [2: out:2]
│   │   ├── relations/  [2: py:1 out:1]
│   │   ├── signature/  [2: py:1 out:1]
│   │   ├── stage1_sec2/  [2: py:1 out:1]
│   │   ├── stage1_time/  [3: py:1 out:2]
│   │   ├── stage2/  [3: py:1 out:1 data:1]
│   │   ├── stage2_formal/  [3: py:1 out:2]
│   │   ├── structural_breaks/  [3: py:1 out:2]
│   │   └── verify_claims/  [2: py:1 out:1]
│   ├── branch_docs/  [1514: py:371 out:819 doc:296 zip:28]
│   │   ├── Mor/  [1223: py:286 out:691 doc:221 zip:25]
│   │   │   ├── R1-blind/  [429: py:213 out:210 doc:6]
│   │   │   ├── admiring-babbage-6frgmj/  [4: out:3 doc:1]
│   │   │   ├── blissful-gauss-a9wsla/  [42: py:9 out:12 doc:15 zip:6]
│   │   │   ├── branch2-scientific-protocol-6m3gms/  [16: out:8 doc:4 zip:4]
│   │   │   ├── dazzling-edison-5c0ijv/  [76: out:66 doc:6 zip:4]
│   │   │   ├── determined-hamilton-qg6l05/  [49: py:10 out:28 doc:11]
│   │   │   ├── epic-gauss-vc5clg/  [5: out:3 doc:2]
│   │   │   ├── festive-brown-05zgwx/  [45: out:28 doc:14 zip:3]
│   │   │   ├── fix-dynamic-system-state-1749-lbkkhg/  [64: out:57 doc:6 zip:1]
│   │   │   ├── github-documentation-system-29xco7/  [28: py:8 out:14 doc:6]
│   │   │   ├── github-documentation-system-pm8w4q/  [189: py:22 out:99 doc:65 zip:3]
│   │   │   ├── mathematical-spaces-dynamics-22ca8g/  [6: out:6]
│   │   │   ├── serene-meitner-ufbwlj/  [84: py:12 out:19 doc:53]
│   │   │   ├── simplex-merge-identity-iilny6/  [31: out:25 doc:4 zip:2]
│   │   │   ├── simplx/  [11: out:9 doc:1 zip:1]
│   │   │   ├── statistical-order-file-y5yu17/  [33: out:17 doc:16]
│   │   │   ├── stoic-cannon-9xo0uh/  [84: py:12 out:65 doc:7]
│   │   │   ├── upbeat-brown-osjnq5/  [19: out:16 doc:2 zip:1]
│   │   │   ├── upbeat-davinci-lmgylr/  [3: out:3]
│   │   │   └── youthful-lamport-vkt3vv/  [5: out:3 doc:2]
│   │   └── Mor99/  [291: py:85 out:128 doc:75 zip:3]
│   │       └── Titi/  [291: py:85 out:128 doc:75 zip:3]
│   ├── branch_reports/  [222: doc:222]
│   │   ├── 1_three-agents/  [62: doc:62]
│   │   │   └── files/  [57: doc:57]
│   │   ├── 2_Titi/  [68: doc:68]
│   │   │   └── files/  [63: doc:63]
│   │   └── 3_titi2/  [88: doc:88]
│   │       └── files/  [83: doc:83]
│   ├── dedup/  [1: out:1]
│   ├── discrete_combinatorial_system/  [23: py:11 out:10 doc:2]
│   │   ├── sources/  [21: py:11 out:9 doc:1]
│   │   │   ├── zip_A_scripts_14/  [9: out:9]
│   │   │   └── zip_B_scripts_all/  [12: py:11 doc:1]
│   │   └── verification/  [2: out:1 doc:1]
│   ├── docs_index/  [12: out:1 doc:11]
│   ├── examiner_recomputation/  [60: py:23 out:29 doc:8]
│   │   ├── inputs/  [1: doc:1]
│   │   ├── inv2/  [24: py:11 out:12 doc:1]
│   │   │   ├── results/  [9: out:9]
│   │   │   └── review/  [8: py:4 out:3 doc:1]
│   │   ├── inv7_interim_review/  [2: doc:2]
│   │   ├── results/  [17: out:17]
│   │   └── scripts/  [12: py:12]
│   ├── examiner_review/  [5: py:1 doc:4]
│   ├── investigation3/  [120: py:15 out:99 doc:6]
│   │   └── results/  [102: out:99 doc:3]
│   │       ├── selftest/  [12: out:12]
│   │       ├── selftest2/  [21: out:21]
│   │       └── selftest3/  [39: out:39]
│   ├── investigation6/  [136: py:7 out:128 doc:1]
│   │   └── results/  [129: out:128 doc:1]
│   │       └── validation/  [99: out:99]
│   ├── investigation7/  [148: py:10 out:137 doc:1]
│   │   └── outputs/  [132: out:132]
│   │       └── S11_subset150/  [132: out:132]
│   └── provenance/  [3: out:2 doc:1]
├── mor99 · Titi/  [18: py:17 out:1]
│   ├── final_decisions/  [1: out:1]
│   │   └── calibration/  [1: out:1]
│   ├── investigation8_v4/  [16: py:16]
│   │   └── code/  [16: py:16]
│   └── simplex_identity/  [1: py:1]
└── mor99 · copies:Titi/  [2: py:1 out:1]
    └── investigation8_v5_audit/  [2: py:1 out:1]
        ├── code/  [1: py:1]
        └── out/  [1: out:1]
```
