$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location (Join-Path $root 'frontend')
npm.cmd install
if ($LASTEXITCODE -ne 0) {throw 'npm install failed'}
npm.cmd run dev -- --host 127.0.0.1 --port 5173
