# Lance le scan des photos sur les drives locaux
$env:Path = "C:\Users\marie\.local\bin;$env:Path"
Set-Location $PSScriptRoot
Write-Host "=== Scan des photos ===" -ForegroundColor Cyan
.\.venv\Scripts\python.exe scan.py
