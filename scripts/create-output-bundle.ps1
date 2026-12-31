param([string]$OutputDir = "dist")

if (Test-Path $OutputDir) { Remove-Item $OutputDir -Recurse -Force }
New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null

$tar = Join-Path $OutputDir "BEA12-outputs.tar.gz"
& tar -czf $tar (Get-ChildItem -File -Recurse | Where-Object { $_.FullName -notmatch "\\.git\\" } | ForEach-Object { $_.FullName })

$hash = (Get-FileHash $tar -Algorithm SHA256).Hash.ToLower()
"$hash  BEA12-outputs.tar.gz" | Set-Content -Encoding ascii (Join-Path $OutputDir "SHA256SUMS.txt")
Get-Content (Join-Path $OutputDir "SHA256SUMS.txt")
