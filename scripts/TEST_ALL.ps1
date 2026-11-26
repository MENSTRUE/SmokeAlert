$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $root 'backend')
$py = '.\.venv\Scripts\python.exe'
if (!(Test-Path $py)) {throw 'Run scripts/START_BACKEND.ps1 first to create .venv'}
& $py -m pytest -q
if ($LASTEXITCODE -ne 0) {throw 'Backend tests failed'}
Set-Location (Join-Path $root 'frontend')
npm.cmd run build
if ($LASTEXITCODE -ne 0) {throw 'Frontend build failed'}
Write-Host 'TEST SUITE AND FRONTEND BUILD PASS' -ForegroundColor Green
