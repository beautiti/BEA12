"""Provenance of every file under Kiki2/ (and the export zip of the round-1 files).
For each file: sha256, size, who produced it, and whether it left the machine unedited.
Evidence used: (1) the tool-call logs of the two sessions (main + agent): every Write/Edit/sed/heredoc/>> that touched the file;
(2) re-running the deterministic generators and comparing bytes with the committed file (round 2, J-R2-03)."""
import hashlib, os, subprocess, zipfile, io
K2 = '/home/user/Mor/Kiki2'
M = 'יצא ישר מהמכונה'          # produced by running code, never edited afterwards
H = 'נכתב ביד (Claude) / נערך אחרי יציאה'  # authored or edited by hand (by Claude or the agent)
G = 'קוד מקור שנכתב ביד'
P = {}
def put(paths, status, producer, evidence):
    for p in paths.split():
        P[p] = (status, producer, evidence)
REG = 'אומת: הרצה חוזרת של המחולל ב-2026-12-11 נתנה קובץ זהה ביט-בביט'
LOG = 'לפי יומן הכלים: נוצר רק בהרצת הסקריפט, ואף פעולת כתיבה ידנית לא נגעה בו אחר כך. לא הורץ מחדש (סריקה מלאה שתלויה ב-refs שהשתנו מאז)'
put('MACHINE_STATES_LIST.md out/ms_classified.tsv', M, 'code/ms_classify.py', REG + '. הטקסט העברי הקבוע בתוך המסמך כתוב בתוך הסקריפט')
put('EXCLUSIONS.md out/archive_member_names.tsv out/referenced_missing.tsv', M, 'code/ms_exclusions.py', REG + '. הטקסט העברי הקבוע בתוך המסמך כתוב בתוך הסקריפט')
put('out/ms_candidates.tsv out/manifests.tsv out/archive_errors.tsv out/ms_scan.out out/refs.tsv', M, 'code/ms_scan.py', LOG)
put('out/run.log', M, 'code/ms_scan.py (stdout/stderr)', LOG)
put('JOURNAL.md README.md', H, 'Claude (Write)', 'נכתב ביד בכלי Write ב-12:09')
put('code/ms_scan.py code/ms_classify.py code/ms_exclusions.py', G, 'Claude (Write + Edit/sed/python)', 'נכתב ביד ונערך כמה פעמים; כל העריכות נעשו לפני ההרצה האחרונה')
put('agent/AGENT_COMPLEMENT_LIST.md agent/AGENT_EXCLUSIONS.md', M, 'agent/code/agent_docs.py', REG + '. הטקסט העברי הקבוע כתוב בתוך הסקריפט')
put('agent/out/ag_classified.tsv agent/out/ag_delta.tsv', M, 'agent/code/agent_classify.py (+ ההחלטות הידניות ב-review.tsv, extra.tsv)', REG)
put('agent/out/ag_candidates.tsv agent/out/ag_archive_members.tsv agent/out/ag_archive_errors.tsv agent/out/ag_checksums.tsv agent/out/ag_scan.out agent/out/ag_refs.tsv', M, 'agent/code/agent_scan.py + agent_merge.py', LOG)
put('agent/out/ag_run.log agent/out/shard0.log agent/out/shard1.log agent/out/shard2.log agent/out/shard3.log', M, 'agent_scan.py / agent_merge.py (stdout)', LOG)
put('agent/out/ag_referenced_missing.tsv', M, 'agent/code/agent_refcheck.py', LOG)
put('agent/out/ag_linkcheck.tsv', M, 'agent/code/agent_linkcheck.py', LOG)
put('agent/out/ag_archive_signed.tsv', M, 'קוד python שהורץ ישירות בשורת הפקודה (heredoc) ולא נשמר כקובץ', LOG + '. הקוד שהפיק אותו נמצא רק ביומן הסוכן')
put('agent/out/ag_run_history.txt', H, 'הסוכן (echo >>)', 'הערות שהסוכן הוסיף ביד בין ההרצות')
put('agent/AGENT_JOURNAL.md', H, 'הסוכן (Write + cat >>)', 'נכתב ביד')
put('agent/code/review.tsv agent/code/extra.tsv', H, 'הסוכן (printf / python)', 'החלטות ידניות של הסוכן, קלט למסווג')
put('agent/code/agent_scan.py agent/code/agent_merge.py agent/code/agent_classify.py agent/code/agent_refcheck.py agent/code/agent_linkcheck.py agent/code/agent_docs.py', G, 'הסוכן', 'נכתב ביד ונערך לפני ההרצה האחרונה')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
rows = []
for root, _, fs in os.walk(K2):
    for f in fs:
        full = os.path.join(root, f); rel = os.path.relpath(full, K2)
        if rel.startswith('round2/EXPORT'): continue
        rows.append((rel, os.path.getsize(full), sha(full), *P.get(rel, ('—', '—', 'לא סווג'))))
rows.sort()
import sys
open(f'{K2}/round2/out_provenance.tsv', 'w').write('\n'.join('\t'.join(map(str, r)) for r in rows) + '\n')
print(len(rows), 'files;', sum(1 for r in rows if r[3] == '—'), 'unclassified')
