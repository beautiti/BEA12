# Package: every script and output from the system-identity work (1:1)

- `code/NN_*.py`: 13 scripts. Each one was run by `run_all.sh`.
- `outputs/NN_*.txt`: 13 outputs, one per script. The last line of each output is the run's exit code.
- `R1/data/`: copy of the input files.
- `work/m.pkl`: intermediate file written by scripts 03, 05 and 07 (07 runs last and writes the final version). It is read by 08 and 09.
- `system_identity/identity_summary.json`: side file written by script 10.

Run (from this directory): `bash run_all.sh`

Path-only changes against the code as it ran in the conversation:
the pickle path (`work/m.pkl` instead of the scratchpad directory), and in 11 the path to 10 (`code/10_identity.py`).
The rerun of 10 is byte-identical to `../identity_log.txt`.

Validity of each output (details in `../META_COGNITION.md`, section 9):
- Valid: 01, 02, 06, 07, 08, 09, 10.
- Not valid: 03 (day/month swapped in date parsing), 05 (merge returned 19 rows).
- Partial: 04 (exit 1, KeyError).
- 11 is a reduced test run: its section 2 is not valid; its section 7 is valid.
- 12 (joint geometry on all components): valid. The permutation count was corrected before the final run so that fixed points σ(p) = p are excluded; the output in `outputs/12_joint_geometry.txt` is from the corrected code.
- 13 (exact integer verification of the facts map): valid.
