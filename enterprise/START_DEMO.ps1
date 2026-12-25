$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (!(Test-Path '.venv_demo\Scripts\python.exe')) { python -m venv .venv_demo; if ($LASTEXITCODE -ne 0) { throw 'Virtual environment failed' } }
& .\.venv_demo\Scripts\python.exe -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
& .\.venv_demo\Scripts\python.exe -m uvicorn app:app --host 127.0.0.1 --port 8503
