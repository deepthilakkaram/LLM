$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot

$Python = Join-Path $ProjectRoot "venv\Scripts\python.exe"

if (-not (Test-Path $Python)) {
  $Python = Join-Path $ProjectRoot "env\Scripts\python.exe"
}

if (-not (Test-Path $Python)) {
  $Python = "python"
}

& $Python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
