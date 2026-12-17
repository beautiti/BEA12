# Coverage — blind audit of reference points P1–P3, I1–I3, S1–S3, D1–D4

Auditor: independent subagent. I did not read /tmp/claude-0. Neither repo was checked out, modified or committed to, and I ran no code from either repo. My own read-only scripts are in `work/scripts/`.

## What was enumerated
| repo | remote refs (`git for-each-ref refs/remotes`) | commits (`git rev-list --all`) | unique blobs (all history) | blobs at some remote tip | history-only blobs (deleted or only on non-remote refs) |
|---|---|---|---|---|---|
| /home/user/Mor | 43 (incl. Kim, Kim2, Kim3, titi*, pr1–5, kill1, pop1, limor, simplx, 30 claude/*) | 773 | 8,729 | 8,527 | 202 |
| /home/user/mor99 | 8 (HEAD, Titi, titi2, copies, pm8w4q, 3 claude/*) | 155 | 2,965 | 2,755 | 210 |

I read every blob reachable from any ref (`rev-list --objects --all`), not only blobs at branch tips. That includes deleted files and the non-remote refs `refs/agentpull/*`, `refs/agentsha/*` (Mor) and `refs/heads/claude/fervent-bell-fnpcy4` (mor99). I read each blob through `git cat-file --batch`.

## Files searched, by extraction type and extension (unique blobs)
**Mor:** text md 1446, txt 1443, py 1418, json 1303, tsv 617, patch 483, sh 316, csv 182, sha256 84, html 72, out 50, log 34, svg 32, dot 32, jsonl 7, err 2, other/no-ext ~50; gz→decompressed csv 716, cnf 14, drat 13, tsv 7, tar 3; zip 86 (all members recursively, depth ≤3); docx 36 (XML stripped); xlsx 7 (XML stripped); pdf 37 (pdftotext -layout); npz 3 (member names/text only).
**mor99:** json 779, gz→csv 706, md 419, py 344, txt 298, tsv 129, out 50, html 42, pdf 35, csv 33, log 17, zip 16, docx 13, sh 11, gz drat 11, gz cnf 11, jsonl 6, sha256 5, xlsx 3, c 3, tsv.gz 3, npz 1, other ~20.
I also unpacked the 3 `.tar.gz` blobs in Mor with tarfile: blind_audit (a duplicate of the analysis_scripts/blind_audit tree, which was already scanned), and the Beni1 and formulas14 bundles (label and quote registries). I scanned them with the key regexes and classified them as meta, not as checks.

## Search method
1. I extracted the text of every blob into a store keyed by blob SHA (5.3 GB of text, deleted after the search; blob indexes are kept in work/keep/).
2. I wrote one broad regex per key in `work/keys.tsv`, in English and Hebrew. The regexes cover concepts, column names and numeric anchors such as 1,749, 1,748, 4,558, 2,324,784, sha256, round trip, UNSAT, SCC, Ehrhart and facets. I ran ripgrep with up to 5 matching lines per file per key; the raw hits are in `work/rg/`.
3. An automatic classifier sorted each hit:
   - **mention:** code files, code-like lines, or prose with no result token.
   - **check_candidate_unverified:** an output-type file (.out, .txt, .log, .json, .tsv, .csv) or a line with a result token (PASS/FAIL/True/False/= n/got-want).
   - **meta (excluded):** prior-audit and registry files that quote other files. These are Kiki2/agent2 hits*, Kiki/out/selection_search*, inventory*, REFERENCE_POINTS_AUDIT.md, DATA_PROPERTIES_robot_vs_Kiki.md, registry_*.tsv, Kiki2/tree/out/content, agent transcripts, ALL_TOKENS and similar. I excluded them so they are not double-counted and so I did not lean on another audit's conclusions.
4. **Manual verification.** I read the output files in full or in the relevant section, then followed key-specific searches: well-defined function, two encodings, falsifiable/vacuous/whole space, memory k / conflicting keys, theoretical min/max, raw→csv, in-block vs cross-block, and others. Only lines I read myself are marked `check` in hits.tsv: 99 rows, all checks, from 50 distinct blobs. Each of those rows gives repo, ref (first tip ref that contains the blob, plus how many others), path at that ref, blob SHA, the commit that introduced the blob (with its original path), line number and a verbatim excerpt.

## Output files
- `hits.tsv`: 99 verified `check` rows, plus 10,360 automatically classified `mention` rows.
- `hits_auto_check_candidates.tsv`: 14,728 unverified candidate lines. They are **not** claimed as checks.
- `hits_excluded_meta.tsv`: 2,385 meta-audit hits that were excluded.
- `per_key_summary.tsv`: n_check_files counts only verified files. Candidate counts are given in brackets in the evidence column.

## What I did NOT search, and why
- **Binary blobs:** 182 `.sig`, 12 png, 6 bin, 5 pyc, 2 npy, 1 pkl, and a few without extensions. They contain no text output.
- **Unreadable blobs:** 4 xlsx and 1 drat.gz in Mor were truncated or not real zip/gz files (tiny LFS-like stubs), so extraction failed.
- **Size and depth limits:** text was capped at 8 MB per blob, and archives were opened to a depth of 3. Nested `.gz` inside the tar bundles was not decompressed.
- **Match limit:** ripgrep kept at most 5 matching lines per file per key. A file can contain more evidence than is listed.
- **Unverified candidates:** I did not read all 14.7k candidate lines. Additional checks very likely exist among them, so the counts are lower bounds.
- **Not executed:** no repo code was run, so no result was re-computed. "Check" means an output line recorded in the repo, not a re-run by me.
- **Excluded prior audits:** I did not use the earlier audit commit 09f5cfb (REFERENCE_POINTS_AUDIT.md, DATA_PROPERTIES_robot_vs_Kiki.md, on origin/claude/github-system-documentation-28133z) or the Kiki2 prior-audit outputs as evidence. This keeps my audit independent.
- **Ref attribution:** the "ref" column names a tip ref that contains the blob. For history-only blobs it says history-only, and the introducing commit is given instead. I did not compute the last-touching commit per ref.
