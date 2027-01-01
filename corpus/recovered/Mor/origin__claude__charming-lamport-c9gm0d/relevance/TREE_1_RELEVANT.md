# עץ 1: מידע רלוונטי ועדכני למערכת 𝓢

מקרא: py = קוד חישוב · out = פלט או רישום חישובי (txt/json/csv/tsv/out) · doc = מסמך · data = נתונים גולמיים · zip = ארכיון. המספר בסוגריים = מספר תכנים ייחודיים (ביט-בביט) בתיקייה. כל תוכן מופיע פעם אחת, במיקום הקנוני שלו: titi3 קודם, אחר כך ענף אחר ב-Mor, אחר כך ענף ב-Mor99, ואחר כך copies של Mor99. הרשימה המלאה, קובץ-קובץ עם סיבת הסיווג, נמצאת ב-RELEVANCE_MAP.tsv.

**כלל הסיווג:** רלוונטי הוא מה שמסמך החוקים `robot/06_LAWS_DEFINITIONS_S.md` (ענף titi3) נשען עליו: הסינתזה עצמה, המקורות שהוא מצטט, המקורות של המקורות (רמה 2), וחבילות החישוב של מקורות הליבה. קובץ שנבדק במסמכי robot ונמצא שגוי אינו נכנס לכאן, גם אם הוא מצוטט.

## A. ליבה: הסינתזה העדכנית, הנתונים הגולמיים והמקורות המפורשים (§16, §16.1)

כל קובץ ברשימה. אלה הקבצים שמהם המערכת מוגדרת ונבדקת היום (`verify.py`: 125 בדיקות, 0 כשלים).

**72 תכנים ייחודיים** (py 17, פלט/רישום 25, מסמך 27, נתונים 3, zip 0).

```
├── Mor · titi3/  [71: py:16 out:25 doc:27 data:3]
│   ├── analysis_scripts/  [1: data:1]
│   │   └── stage2_formal/  [1: data:1]
│   │       └── stage2_colex_formal.csv  (data)
│   ├── branch_docs/  [22: py:1 out:6 doc:13 data:2]
│   │   ├── Mor/  [4: out:2 doc:1 data:1]
│   │   │   ├── github-documentation-system-pm8w4q/  [1: doc:1]
│   │   │   │   └── domain_documentation_K7/  [1: doc:1]
│   │   │   │       └── interim_report/  [1: doc:1]
│   │   │   │           └── 02_PG.md  (doc)
│   │   │   ├── serene-meitner-ufbwlj/  [1: data:1]
│   │   │   │   └── unified_units/  [1: data:1]
│   │   │   │       └── 06_records_full.csv  (data)
│   │   │   └── simplex-merge-identity-iilny6/  [2: out:2]
│   │   │       └── geometric_study/  [2: out:2]
│   │   │           ├── 4_time_layer_v6.txt  (out)
│   │   │           └── config.json  (out)
│   │   └── Mor99/  [18: py:1 out:4 doc:12 data:1]
│   │       ├── Titi/  [9: py:1 out:2 doc:6]
│   │       │   ├── angel/  [3: doc:3]
│   │       │   │   ├── Tomi1/  [1: doc:1]
│   │       │   │   │   └── TOMI1_REPORT_POSITIVE.md  (doc)
│   │       │   │   └── Tomi2/  [2: doc:2]
│   │       │   │       ├── TOMI2_REPORT2_POSITIVE_ADDITIONS.md  (doc)
│   │       │   │       └── TOMI2_REPORT3_VERIFICATION_AND_HANDOFF.md  (doc)
│   │       │   ├── batch9_geometric_study/  [1: doc:1]
│   │       │   │   └── REPORT.md  (doc)
│   │       │   ├── comparison_v6/  [2: out:1 doc:1]
│   │       │   │   ├── other/  [1: out:1]
│   │       │   │   │   └── 4_time_layer_v6.txt  (out)
│   │       │   │   └── COMPARISON.md  (doc)
│   │       │   ├── exports/  [1: doc:1]
│   │       │   │   └── pdf/  [1: doc:1]
│   │       │   │       └── ALL_REPORTS.html  (doc)
│   │       │   ├── system_report/  [1: out:1]
│   │       │   │   └── out/  [1: out:1]
│   │       │   │       └── 03_S_strata.json  (out)
│   │       │   └── three_agents_analysis_2026-11-22_to_2026-12-01/  [1: py:1]
│   │       │       └── working_materials/  [1: py:1]
│   │       │           └── corpus/  [1: py:1]
│   │       │               └── Mor99/  [1: py:1]
│   │       │                   └── claude__three-agents-system-analysis-23x08h/  [1: py:1]
│   │       │                       └── files/  [1: py:1]
│   │       │                           └── comparison_v6/  [1: py:1]
│   │       │                               └── other/  [1: py:1]
│   │       │                                   └── 4_time_layer_v6.py  (py)
│   │       └── titi2/  [9: out:2 doc:6 data:1]
│   │           ├── angel33/  [7: out:2 doc:4 data:1]
│   │           │   ├── claude/  [1: data:1]
│   │           │   │   └── out/  [1: data:1]
│   │           │   │       └── records.csv  (data)
│   │           │   ├── formal_map/  [1: doc:1]
│   │           │   │   └── SYSTEM_MAP_FORMAL.md  (doc)
│   │           │   ├── limit/  [2: out:1 doc:1]
│   │           │   │   └── run2/  [2: out:1 doc:1]
│   │           │   │       ├── computations/  [1: out:1]
│   │           │   │       │   └── 06_hidden_state.out  (out)
│   │           │   │       └── LIMIT_RUN2_REPORT.md  (doc)
│   │           │   ├── reset/  [1: out:1]
│   │           │   │   └── computations/  [1: out:1]
│   │           │   │       └── r2b_reference_out.txt  (out)
│   │           │   ├── COMPARISON.md  (doc)
│   │           │   └── DEFINITIONS_AND_FORMULAS.md  (doc)
│   │           └── user_reviewer_reports/  [1: doc:1]
│   │               └── 03_RESET_REVIEW.md  (doc)
│   └── robot/  [48: py:15 out:19 doc:14]
│       ├── audit77/  [17: py:4 out:8 doc:5]
│       │   ├── code/  [6: py:4 doc:2]
│       │   │   ├── AUDIT_HEAD.md  (doc)
│       │   │   ├── AUDIT_TAIL.md  (doc)
│       │   │   ├── audit.py  (py)
│       │   │   ├── copies63.py  (py)
│       │   │   ├── extents.py  (py)
│       │   │   └── titi14.py  (py)
│       │   ├── out/  [1: out:1]
│       │   │   └── extents_out.txt  (out)
│       │   ├── AUDIT_77.md  (doc)
│       │   ├── COPIES63_CATEGORIES.md  (doc)
│       │   ├── TITI14_CATEGORIES.md  (doc)
│       │   ├── audit_findings.tsv  (out)
│       │   ├── audit_matrix.tsv  (out)
│       │   ├── copies63_categories.tsv  (out)
│       │   ├── copies63_categories.xlsx  (out)
│       │   ├── paths77.txt  (out)
│       │   ├── titi14_categories.tsv  (out)
│       │   └── titi14_categories.xlsx  (out)
│       ├── code/  [10: py:10]
│       │   ├── blockgraphs.py  (py)
│       │   ├── cls2.py  (py)
│       │   ├── d3.py  (py)
│       │   ├── iso.py  (py)
│       │   ├── parse19.py  (py)
│       │   ├── ref.py  (py)
│       │   ├── ref2.py  (py)
│       │   ├── registry.py  (py)
│       │   ├── resolve.py  (py)
│       │   └── scan.py  (py)
│       ├── out/  [9: out:9]
│       │   ├── blockgraphs_out.txt  (out)
│       │   ├── cls2_out.txt  (out)
│       │   ├── d3_out.txt  (out)
│       │   ├── iso_out.txt  (out)
│       │   ├── links.json  (out)
│       │   ├── ref2_out.txt  (out)
│       │   ├── ref_out.json  (out)
│       │   ├── registry.json  (out)
│       │   └── s19.json  (out)
│       ├── 00_INFRASTRUCTURE.md  (doc)
│       ├── 01_REGISTRY_GRAPH_FILES.md  (doc)
│       ├── 02_CORE_ERRORS_MINI.md  (doc)
│       ├── 03_SYNTHESIS_GRAPHS.md  (doc)
│       ├── 04_DECISIONS.md  (doc)
│       ├── 05_CORRECTIONS.md  (doc)
│       ├── 06_LAWS_DEFINITIONS_S.md  (doc)
│       ├── 06_LOG.md  (doc)
│       ├── README.md  (doc)
│       ├── registry.tsv  (out)
│       ├── verify.py  (py)
│       └── verify_out.txt  (out)
└── mor99 · titi2/  [1: py:1]
    └── angel33/  [1: py:1]
        └── claude/  [1: py:1]
            └── code/  [1: py:1]
                └── derive.py  (py)
```
## B. תומך: מצוטט ישירות או ברמה 2, או חלק מחבילת החישוב של מקור ליבה

חישובים ומסמכים שהליבה מפנה אליהם, ובדיקתם ב-robot לא מצאה שגיאה, או שלא נבדקו לעומק (מסומן ב-RELEVANCE_MAP.tsv).

**588 תכנים ייחודיים** (py 174, פלט/רישום 252, מסמך 160, נתונים 2, zip 0).

```
├── Mor · claude/branch2-scientific-protocol-6m3gms/  [3: py:3]
│   └── s11_questions/  [3: py:3]
├── Mor · claude/dazzling-edison-5c0ijv/  [3: py:3]
│   └── simplx/  [3: py:3]
│       ├── deg23/  [2: py:2]
│       └── structure2/  [1: py:1]
├── Mor · claude/festive-brown-05zgwx/  [13: py:13]
│   └── s11_alphabet/  [13: py:13]
├── Mor · claude/mathematical-spaces-dynamics-22ca8g/  [7: py:7]
│   └── investigation8_time_coupling/  [7: py:7]
│       └── v3_geometric/  [2: py:2]
├── Mor · claude/merge-combinatorial-topological-identities-9u7csw/  [2: py:2]
│   └── s11_merge_identities/  [2: py:2]
├── Mor · claude/simplex-merge-identity-iilny6/  [1: py:1]
│   └── archive_superseded/  [1: py:1]
│       └── simplex_identity/  [1: py:1]
│           └── session_scripts/  [1: py:1]
├── Mor · claude/upbeat-davinci-lmgylr/  [2: py:2]
│   └── simplx/  [2: py:2]
├── Mor · claude/youthful-lamport-vkt3vv/  [1: py:1]
│   └── investigation8_time_element/  [1: py:1]
├── Mor · titi3/  [479: py:66 out:251 doc:160 data:2]
│   ├── R1/  [1: doc:1]
│   ├── analysis_scripts/  [40: py:16 out:14 doc:9 data:1]
│   │   ├── blind_audit/  [2: out:1 doc:1]
│   │   │   ├── submitted_findings/  [1: out:1]
│   │   │   └── test_specification/  [1: doc:1]
│   │   ├── codec/  [1: py:1]
│   │   ├── expected_logs/  [4: out:4]
│   │   ├── full_4558/  [1: doc:1]
│   │   ├── generator/  [2: doc:2]
│   │   ├── math_compute/  [1: out:1]
│   │   ├── math_corrected/  [2: py:1 out:1]
│   │   ├── raw/  [1: data:1]
│   │   ├── uploads/  [6: out:6]
│   │   └── verify_claims/  [2: py:1 out:1]
│   ├── branch_docs/  [400: py:38 out:227 doc:134 data:1]
│   │   ├── Mor/  [227: py:15 out:109 doc:102 data:1]
│   │   │   ├── R1-blind/  [20: py:8 out:7 doc:5]
│   │   │   │   ├── R1/  [13: py:6 out:7]
│   │   │   │   └── agent2_examiner_package/  [5: py:2 doc:3]
│   │   │   ├── admiring-babbage-6frgmj/  [9: out:4 doc:5]
│   │   │   │   └── master_synthesis/  [9: out:4 doc:5]
│   │   │   ├── blissful-gauss-a9wsla/  [1: doc:1]
│   │   │   │   └── branch_mapping_report/  [1: doc:1]
│   │   │   ├── branch2-scientific-protocol-6m3gms/  [10: out:6 doc:4]
│   │   │   │   ├── branch2_direction_report/  [3: out:2 doc:1]
│   │   │   │   ├── branch2_protocol_review/  [2: out:1 doc:1]
│   │   │   │   ├── s11_questions/  [2: out:2]
│   │   │   │   └── spec_v2/  [3: out:1 doc:2]
│   │   │   ├── dazzling-edison-5c0ijv/  [17: out:15 doc:2]
│   │   │   │   └── simplx/  [17: out:15 doc:2]
│   │   │   ├── determined-hamilton-qg6l05/  [49: py:7 out:13 doc:29]
│   │   │   │   └── research_mapping/  [49: py:7 out:13 doc:29]
│   │   │   ├── epic-gauss-vc5clg/  [1: doc:1]
│   │   │   │   └── prereg/  [1: doc:1]
│   │   │   ├── festive-brown-05zgwx/  [29: out:14 doc:15]
│   │   │   │   └── s11_alphabet/  [29: out:14 doc:15]
│   │   │   ├── fix-dynamic-system-state-1749-lbkkhg/  [5: out:2 doc:3]
│   │   │   │   ├── step1749_analysis/  [1: out:1]
│   │   │   │   ├── step1749_rebuild/  [1: doc:1]
│   │   │   │   └── system_model/  [3: out:1 doc:2]
│   │   │   ├── github-documentation-system-29xco7/  [1: doc:1]
│   │   │   │   └── domain_filter_documentation/  [1: doc:1]
│   │   │   ├── github-documentation-system-pm8w4q/  [6: out:1 doc:5]
│   │   │   │   ├── deterministic_system_map/  [1: doc:1]
│   │   │   │   ├── domain_documentation_K7/  [4: out:1 doc:3]
│   │   │   │   └── formal_system_mapping/  [1: doc:1]
│   │   │   ├── hopeful-darwin-6rj5pd/  [2: doc:2]
│   │   │   │   └── analysis_scripts/  [2: doc:2]
│   │   │   ├── mathematical-spaces-dynamics-22ca8g/  [8: out:6 doc:2]
│   │   │   │   └── investigation8_time_coupling/  [8: out:6 doc:2]
│   │   │   ├── merge-combinatorial-topological-identities-9u7csw/  [3: out:2 doc:1]
│   │   │   │   └── s11_merge_identities/  [3: out:2 doc:1]
│   │   │   ├── serene-meitner-ufbwlj/  [11: out:4 doc:6 data:1]
│   │   │   │   └── unified_units/  [11: out:4 doc:6 data:1]
│   │   │   ├── simplex-merge-identity-iilny6/  [32: out:26 doc:6]
│   │   │   │   ├── archive_superseded/  [24: out:21 doc:3]
│   │   │   │   ├── geometric_study/  [5: out:5]
│   │   │   │   └── master_synthesis/  [3: doc:3]
│   │   │   ├── simplx/  [3: out:2 doc:1]
│   │   │   │   └── simplx/  [3: out:2 doc:1]
│   │   │   ├── statistical-order-file-y5yu17/  [2: doc:2]
│   │   │   ├── stoic-cannon-9xo0uh/  [9: out:4 doc:5]
│   │   │   │   ├── discrete_combinatorial_system/  [3: doc:3]
│   │   │   │   └── mapping/  [6: out:4 doc:2]
│   │   │   ├── upbeat-brown-osjnq5/  [3: doc:3]
│   │   │   │   └── system_identity/  [3: doc:3]
│   │   │   ├── upbeat-davinci-lmgylr/  [1: out:1]
│   │   │   │   └── simplx/  [1: out:1]
│   │   │   ├── vigilant-einstein-4kjf2y/  [1: doc:1]
│   │   │   │   └── examiner_review/  [1: doc:1]
│   │   │   └── youthful-lamport-vkt3vv/  [4: out:2 doc:2]
│   │   │       ├── investigation8_time_element/  [3: out:2 doc:1]
│   │   │       └── literature_review_time/  [1: doc:1]
│   │   └── Mor99/  [173: py:23 out:118 doc:32]
│   │       ├── Titi/  [93: py:23 out:48 doc:22]
│   │       │   ├── angel/  [24: out:18 doc:6]
│   │       │   ├── batch9_geometric_study/  [3: doc:3]
│   │       │   ├── comparison_v6/  [2: out:1 doc:1]
│   │       │   ├── final_decisions/  [4: out:3 doc:1]
│   │       │   ├── geometric_study/  [2: out:1 doc:1]
│   │       │   ├── investigation8_v4/  [2: out:2]
│   │       │   ├── investigation8_v5_audit/  [1: doc:1]
│   │       │   ├── investigation8_v6/  [16: out:14 doc:2]
│   │       │   ├── master_synthesis/  [2: out:1 doc:1]
│   │       │   ├── simplex_identity_review/  [1: doc:1]
│   │       │   ├── system_report/  [12: out:8 doc:4]
│   │       │   └── three_agents_analysis_2026-11-22_to_2026-12-01/  [24: py:23 doc:1]
│   │       ├── titi2/  [78: out:70 doc:8]
│   │       │   └── angel33/  [78: out:70 doc:8]
│   │       └── vigilant-einstein-4kjf2y/  [2: doc:2]
│   │           └── master_synthesis/  [2: doc:2]
│   ├── discrete_combinatorial_system/  [13: py:2 out:3 doc:8]
│   │   ├── sources/  [4: py:1 out:3]
│   │   │   ├── zip_A_scripts_14/  [3: out:3]
│   │   │   │   └── scripts_14/  [3: out:3]
│   │   │   └── zip_B_scripts_all/  [1: py:1]
│   │   │       └── scripts/  [1: py:1]
│   │   └── verification/  [1: py:1]
│   ├── examiner_recomputation/  [11: py:3 out:3 doc:5]
│   │   ├── inv2/  [2: py:1 doc:1]
│   │   │   └── results/  [1: doc:1]
│   │   ├── inv3_time/  [1: doc:1]
│   │   ├── results/  [4: out:3 doc:1]
│   │   └── scripts/  [2: py:2]
│   ├── examiner_review/  [2: out:1 doc:1]
│   ├── investigation3/  [1: py:1]
│   ├── investigation6/  [5: py:3 out:2]
│   │   └── results/  [2: out:2]
│   ├── investigation7/  [4: py:3 out:1]
│   │   └── outputs/  [1: out:1]
│   │       └── S11_subset150/  [1: out:1]
│   └── registry_Titi_titi2/  [1: doc:1]
├── mor99 · Titi/  [17: py:16 out:1]
│   └── angel/  [17: py:16 out:1]
│       ├── Tomi1/  [10: py:9 out:1]
│       │   └── computations/  [10: py:9 out:1]
│       └── Tomi2/  [7: py:7]
│           └── computations/  [7: py:7]
├── mor99 · copies:Titi/  [5: py:5]
│   ├── simplex_identity/  [1: py:1]
│   └── system_report/  [4: py:4]
│       └── code/  [4: py:4]
├── mor99 · copies:titi2/  [22: py:22]
│   └── angel33/  [22: py:22]
│       ├── claude_parallel_run3b/  [1: py:1]
│       │   └── computations/  [1: py:1]
│       ├── limit/  [15: py:15]
│       │   ├── computations/  [2: py:2]
│       │   └── run2/  [13: py:13]
│       │       └── computations/  [13: py:13]
│       ├── reset/  [4: py:4]
│       │   └── computations/  [4: py:4]
│       └── system_profile/  [2: py:2]
│           └── computations/  [2: py:2]
└── mor99 · titi2/  [33: py:33]
    └── angel33/  [33: py:33]
        ├── claude/  [13: py:13]
        │   └── code/  [13: py:13]
        ├── limit/  [18: py:18]
        │   ├── code/  [11: py:11]
        │   ├── maps2/  [2: py:2]
        │   │   └── code/  [2: py:2]
        │   ├── maps3/  [4: py:4]
        │   │   └── code/  [4: py:4]
        │   └── maps4/  [1: py:1]
        │       └── code/  [1: py:1]
        ├── s11_contract/  [1: py:1]
        └── s11_feasible/  [1: py:1]
            └── computations/  [1: py:1]
```
## B2. נקודת הייחוס titi2/angel33, לא מצוטט ישירות

חלק מנקודת הייחוס שכל robot נשען עליה, אבל מסמך החוקים לא מפנה לקבצים האלה. רובם פלטי QA של מחקר הגבול (`angel33/limit/out/qa/S1..S11`) ומפות 2–4. **דורש הכרעה שלך:** רלוונטי או אבן דרך.

**1456 תכנים ייחודיים** (py 42, פלט/רישום 1331, מסמך 82, נתונים 0, zip 1).

```
├── Mor · titi3/  [710: out:627 doc:82 zip:1]
│   ├── branch_docs/  [650: out:627 doc:22 zip:1]
│   │   ├── Mor/  [1: out:1]
│   │   │   └── fix-dynamic-system-state-1749-lbkkhg/  [1: out:1]
│   │   │       └── step1749_analysis/  [1: out:1]
│   │   └── Mor99/  [649: out:626 doc:22 zip:1]
│   │       └── titi2/  [649: out:626 doc:22 zip:1]
│   │           ├── angel33/  [647: out:626 doc:20 zip:1]
│   │           └── user_reviewer_reports/  [2: doc:2]
│   ├── computations_catalog/  [3: doc:3]
│   └── registry_Titi_titi2/  [57: doc:57]
│       ├── Titi/  [22: doc:22]
│       └── titi2/  [35: doc:35]
├── mor99 · copies:titi2/  [18: py:18]
│   └── angel33/  [18: py:18]
│       ├── claude_parallel/  [6: py:6]
│       │   └── computations/  [6: py:6]
│       ├── influence/  [1: py:1]
│       │   └── computations/  [1: py:1]
│       ├── laws_separation/  [1: py:1]
│       │   └── computations/  [1: py:1]
│       ├── limit/  [6: py:6]
│       │   └── computations/  [6: py:6]
│       ├── system_map/  [1: py:1]
│       │   └── computations/  [1: py:1]
│       ├── system_profile/  [2: py:2]
│       │   └── computations/  [2: py:2]
│       └── transfer/  [1: py:1]
│           └── computations/  [1: py:1]
└── mor99 · titi2/  [728: py:24 out:704]
    └── angel33/  [728: py:24 out:704]
        ├── limit/  [725: py:21 out:704]
        │   ├── code/  [2: py:2]
        │   ├── maps2/  [5: py:5]
        │   │   └── code/  [5: py:5]
        │   ├── maps3/  [4: py:4]
        │   │   └── code/  [4: py:4]
        │   ├── maps4/  [10: py:10]
        │   │   └── code/  [10: py:10]
        │   └── out/  [704: out:704]
        │       └── qa/  [704: out:704]
        ├── s11_contract/  [1: py:1]
        └── s11_feasible/  [2: py:2]
            └── computations/  [2: py:2]
```
