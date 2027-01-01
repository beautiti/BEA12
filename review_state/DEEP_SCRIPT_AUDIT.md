# Strict per-script audit

The `Deep script audit` workflow inventories tracked `.py`, `.sh`, `.bash`, `.ps1`, and `.c` files on every push and pull request. It records a SHA-256 digest and performs language-specific syntax checks without executing repository scripts.

Only tests explicitly allowlisted in `script-tests.json` run. Those tests run in a Docker container with no network, a read-only repository mount, dropped Linux capabilities, and resource limits. No repository secrets are passed to the container. A missing tool, unsafe symlink, missing test, failed test, or CodeQL alert keeps the script in `needs_proof.db`.

The workflow creates `script-report.json`, `scripts-bundle.tar.gz`, `proved.db`, and `needs_proof.db`. It attests the source bundle and resulting databases. `proved.db` is fail-closed: a script appears there only when its static check and allowlisted test pass, CodeQL reports no open alerts for the scanned ref, and GitHub attests the exact script bundle.

A successful workflow means the inventory and evidence pipeline completed. It does not mean every script is proved; inspect the database artifacts for the per-script outcome. Initially, only the audit tool has an explicit test. Other scripts remain in `needs_proof.db` until focused tests are reviewed and added to the allowlist.
