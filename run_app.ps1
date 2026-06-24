# Lance l'application Flask (ouvre http://localhost:5000)
$env:Path = "C:\Users\marie\.local\bin;$env:Path"
Set-Location $PSScriptRoot
Write-Host "=== Démarrage de l'application ===" -ForegroundColor Cyan
Write-Host "Ouvrez http://localhost:5000 dans votre navigateur" -ForegroundColor Green
Start-Process "http://localhost:5000"
.\.venv\Scripts\python.exe app.py
