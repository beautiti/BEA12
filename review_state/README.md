# Review state databases

This pipeline creates two SQLite databases without merging or rewriting history:

- `proved.db`: commits whose CI and CodeQL checks passed and whose scripts/artifacts have attestation evidence.
- `needs_proof.db`: commits missing CI, CodeQL, script review, or attestation.

The data is derived from Git refs and GitHub Actions workflow runs. Every commit and branch remains unchanged; database updates are generated on the pull-request branch.

Useful queries:

```sql
SELECT commit_sha, subject, branch, attested
FROM records
WHERE status = 'proved';
```

```sql
SELECT commit_sha, subject, script_path, evidence
FROM records
WHERE status = 'needs_proof';
```
