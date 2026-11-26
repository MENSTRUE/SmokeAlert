param([string]$ImagePath)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$ready = Invoke-RestMethod 'http://127.0.0.1:8000/api/v1/ready'
if (!$ready.ready) {throw "Model not ready: $($ready.error)"}
if (!$ImagePath) {Write-Host 'Model loaded; supply -ImagePath to test prediction'; return}
if (!(Test-Path -LiteralPath $ImagePath)) {throw "Missing image: $ImagePath"}
$py = Join-Path $root 'backend\.venv\Scripts\python.exe'
& $py -c 'import sys,requests,json; p=sys.argv[1]; r=requests.post("http://127.0.0.1:8000/api/v1/predict",files={"file":open(p,"rb")},timeout=180); print(r.status_code,json.dumps(r.json(),indent=2)); r.raise_for_status()' $ImagePath
if ($LASTEXITCODE -ne 0) {throw 'Real inference smoke test FAILED'}
