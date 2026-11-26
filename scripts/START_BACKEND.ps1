$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $root 'backend')
if (!(Test-Path '.venv\Scripts\python.exe')) { py -3.11 -m venv .venv; if ($LASTEXITCODE -ne 0) {throw 'Python 3.11 required'} }
$py = '.\.venv\Scripts\python.exe'
& $py -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {throw 'pip install failed'}
& $py -m uvicorn app.main:app --host 127.0.0.1 --port 8000
