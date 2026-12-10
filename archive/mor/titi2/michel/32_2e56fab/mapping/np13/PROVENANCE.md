# Provenance of the counter files (from git: the commit where each blob first appears)
| file (copy here) | original path | commit | time UTC | author | Claude-Session |
|---|---|---|---|---|---|
| source_id_component.py, source_out_id_component.txt | statistical-order-file-y5yu17/id_component/ | cd86103 | 2026-11-30 15:06:15 | Claude | session_01UxBFa1h4WqXJRG8n22xRzr |
| source_id_days.py, source_out_id_days.txt | same | 47273cb | 2026-11-30 15:15:59 | Claude | same |
| source_id_forms.py | same | f19d4cb | 2026-11-30 15:37:27 | Claude | same |
| source_out_F4.txt, source_FORM_4.md | same | 468c62b | 2026-11-30 15:38:15 | Claude | same |
| source_hidden.py, source_out_hidden.txt, source_build07.py, source_07_T4_T1B_RERUN_AND_CHECKS.md | serene-meitner-ufbwlj/unified_units/T4_rerun/ | dd49ded | 2026-11-30 23:02:22 | Claude | session_01UxBFa34sTGJMRoDcYZ75YA |
Copies are byte-identical to the repo files. Run order (statistical-order): id_component.py -> id_days.py -> id_forms.py <form>.
usage as written in the sources: python3 -I id_component/id_forms.py <form 1..6> <xlsx> <cert.json> <hebrew_timeline_S11.csv> <hebrew_holidays_verified.csv>

## Input files (located by the sha256 printed in the source outputs; all four match exactly)
| input (as named in source output) | sha256 (source output) | located at (repo) | copy |
|---|---|---|---|
| R1/data/jspreadsheet.xlsx | 92ef2eb4…4c3a | R1/data/jspreadsheet.xlsx | inputs/jspreadsheet.xlsx |
| /home/user/Mor99/geometric_study/1_hull_certificate.json | 955447d6…48d8 | branch_docs/Mor/simplex-merge-identity-iilny6/geometric_study/ | inputs/1_hull_certificate.json |
| id_component/hebrew_timeline_S11.csv | 11f08c88…7bf0 | branch_docs/Mor/fix-dynamic-system-state-1749-lbkkhg/step1749_rebuild/ | inputs/hebrew_timeline_S11.csv |
| id_component/hebrew_holidays_verified.csv | 01870c1c…7e9e | same | inputs/hebrew_holidays_verified.csv |
