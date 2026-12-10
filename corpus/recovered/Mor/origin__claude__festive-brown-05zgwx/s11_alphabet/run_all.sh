#!/usr/bin/env bash
# Runs every analysis script from the repository root; each script writes exactly one output <name>_output.txt.
# Stops at the first error. The checker runs last and writes its own output.
set -euo pipefail
cd "$(dirname "$0")/.."
for f in A0_alphabet A1_joint_state A2_where A3_one_vector_law A4_mod_L31 A5_which_mod A6_identity A6b_degree3_relations \
         A6c_week_wraps A7_skew_product A8a_cloud_4558 A8b_cloud_31Delta6 A8c_cloud_31Delta6_C7 A9_identity_points_transitions V1_verdicts V2_audit_pasted_answer V3_joint_facts V4_check_three_component_premise V5_element_components V7_merge_C_check V8_sum36_question V9_append_C_question V11_space_change_question V12_merge_geometry V13_which_step_is_affine V14_m_cloud_in_36D7 V15_ambient_invariants V16_identity_36D7 V17_36D7_criteria V18_m_with_time V19_dynamics_in_36D7 V20_fibre_36D7_laws V21_time_dynamics_S11 V22_state_S_n_S11; do
  echo "running $f"
  python3 -I "s11_alphabet/$f.py" > "s11_alphabet/${f}_output.txt" 2>&1
done
python3 -I s11_alphabet/check_1to1.py > s11_alphabet/check_1to1_output.txt 2>&1
cat s11_alphabet/check_1to1_output.txt
