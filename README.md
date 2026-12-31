# BEA12

Repository initialized with automated CI and security checks.

## Local hooks

On Linux or macOS:

```sh
sh scripts/setup-githooks.sh
```

On Windows PowerShell:

```powershell
./scripts/setup-githooks.ps1
```

The pre-commit hook warns about common private-key and credential patterns. GitHub Actions CI and CodeQL run automatically for pushes and pull requests.
