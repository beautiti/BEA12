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

# ---- round 2 ----
put('round2/DISPUTED_36.md', M, 'round2/code/disputed_doc.py', REG)
put('round2/RESTORE.md', M, 'round2/code/restore_doc.py', REG)
put('round2/out/orphan_table.tsv round2/out/run_cores.txt', M, 'קוד python שהורץ בשורת הפקודה (heredoc), על פלט orphan.py', LOG + '. הקוד נמצא ביומן שלי')
put('round2/out/orphan_hits.tsv.gz', M, 'round2/code/orphan.py (דחוס ב-gzip -n)', LOG)
put('round2/out/cnf_headers.tsv', M, 'round2/code/cnfhdr.py', LOG)
put('round2/out_provenance.tsv round2/PROVENANCE.md', M, 'round2/code/provenance.py', 'נוצר בהרצה האחרונה של הסקריפט; טבלת ההחלטות (put) בתוך הסקריפט נכתבה ביד')
put('round2/K13_FREE_CANON.md round2/JOURNAL_ROUND2.md round2/ANSWERS_ROUND2.md', H, 'Claude (Write)', 'נכתב ביד')
put('round2/code/provenance.py round2/code/disputed_doc.py round2/code/restore_doc.py round2/code/orphan.py round2/code/cnfhdr.py', G, 'Claude', 'orphan.py נערך אחרי ההרצה רק בנתיב קובצי הקלט/פלט (sed), כדי שירוץ מתוך round2')
for d in ('Titi_efff515', 'Titi_030e52a_superseded'):
    for root, _, fs in os.walk(f'{K2}/restore/{d}'):
        for f in fs:
            rel = os.path.relpath(os.path.join(root, f), K2)
            P[rel] = ('שוחזר ביט-בביט מקומיט מקור', 'git cat-file blob (efff515 / 030e52a)', 'git hash-object == ה-blob המקורי (נבדק בכל קובץ, round2/code/restore_doc.py)')
KR = 'restore/k13_free_canon_REGENERATED/'
put(' '.join(KR + x for x in ('k13_v0_free_canon.cnf.gz', 'k13_v0_free_canon.drat.gz', 'k13_v2_free_canon.cnf.gz', 'k13_v2_free_canon.drat.gz')), 'יצא ישר מהמכונה, נוצר מחדש (REGENERATED), לא המקור', 'a2_mealy.py המקורי + gzip -n -9', 'כל מספר שנרשם במקור תואם; זהות ביט-בביט למקור לא ניתנת להוכחה (אין hash מקורי)')
put(' '.join(KR + x for x in ('regen.log', 'rup.log', 'SHA256SUMS_uncompressed.txt', 'SHA256SUMS_gz.txt', 'ENV.txt')), M, 'a2_mealy.py / c8_rupcheck / sha256sum / pysat+gcc --version', 'פלט ישיר שהופנה לקובץ')
put(KR + 'inputs/06_records_full.csv ' + KR + 'inputs/records.csv', 'עותק ביט-בביט של קלט מקורי', 'git show 3da600b^ / 4470898^ ב-Mor99', 'זהה לעותק בענף copies (cmp)')
put(KR + 'code/a2_mealy.py ' + KR + 'code/c8_rupcheck.c', 'עותק ביט-בביט של קוד מקורי', 'git show 030e52a / c8bf8af', 'blob זהה (75f9568b, bbf52fa)')
put('agent/round2/COMPLEMENT_55_DETAILED.md', M, 'agent/round2/code/detailed_doc.py (עם הערות שנכתבו ביד בתוך הסקריפט)', REG)
put('agent/round2/out/adds_facts.txt agent/round2/out/k13_hits.tsv agent/round2/out/k13_dimacs_headers.tsv', M, 'קוד python שהסוכן הריץ בשורת הפקודה (heredoc), או k13_search.py', LOG + '. הקוד ביומן הסוכן')
put('agent/round2/out/k13_shard0.log agent/round2/out/k13_shard1.log agent/round2/out/k13_shard2.log agent/round2/out/k13_shard3.log', M, 'agent/round2/code/k13_search.py (stdout)', LOG)
put('agent/round2/out/gh_search.txt', M, 'gh api search (לולאת shell)', LOG)
put('agent/round2/out/k13_regenerated/SHA256SUMS_uncompressed agent/round2/out/k13_regenerated/rupcheck_out_regenerated.txt', M, 'sha256sum / c8_rupcheck על השחזור העצמאי של הסוכן', LOG)
put('agent/round2/ROUND2_ANSWERS.md agent/round2/K13_FREE_CANON_SEARCH.md agent/round2/ROUND2_JOURNAL.md', H, 'הסוכן (Write, ואחר כך sed)', 'נכתב ביד')
put('agent/round2/code/detailed_doc.py agent/round2/code/k13_search.py', G, 'הסוכן', 'נכתב ביד ונערך לפני ההרצה האחרונה')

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

L = ['# מקור כל קובץ ב-Kiki2: יצא ישר מהמכונה, או נכתב/נערך ביד', '',
     '**איך נקבע:**',
     '1. **יומני הכלים** של שני הסשנים (Claude והסוכן): כל Write, ‏Edit, ‏`sed -i`, ‏heredoc או `>>` שנגעו בקובץ.',
     '2. **הרצה חוזרת** של המחוללים הדטרמיניסטיים והשוואה ביט-בביט לקובץ שבקומיט (J-R2-03).', '',
     '**המצבים:**',
     f'- **{M}:** נוצר בהרצת קוד, ושום פעולה ידנית לא נגעה בו אחר כך.',
     f'- **{H}:** טקסט שכתב Claude או הסוכן.',
     f'- **{G}:** הקוד עצמו.',
     '- **שוחזר / עותק / נוצר מחדש:** קבצים שהגיעו מקומיט מקור או מהרצה מחדש של קוד מקורי.', '',
     '**הסתייגות שחלה על כל מסמך שמחולל מפיק:** הטקסט העברי הקבוע בתוכו כתוב בתוך הסקריפט, כלומר נכתב ביד. מה שיצא מהמכונה הוא הקובץ כולו כפי שהסקריפט הדפיס, בלי עריכה אחרי ההדפסה.', '',
     '**הייצוא:** `EXPORT_Kiki2_all_files.zip` בתיקייה הזו. הוא מכיל את כל הקבצים כפי שהם בקומיט, ואין בו את ה-zip עצמו.', '',
     '| # | קובץ | גודל | sha256 | מצב | מי הפיק | ראיה |', '|---|---|---|---|---|---|---|']
for i, r in enumerate(rows, 1):
    L.append(f'| {i} | `{r[0]}` | {r[1]} | `{r[2][:16]}…` | **{r[3]}** | {r[4]} | {r[5]} |')
c = {}
for r in rows: c[r[3]] = c.get(r[3], 0) + 1
L += ['', '**סיכום:** ' + '; '.join(f'{k}: {v}' for k, v in c.items())]
open(f'{K2}/round2/PROVENANCE.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')

print(len(rows), 'files;', sum(1 for r in rows if r[3] == '—'), 'unclassified')
