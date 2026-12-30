@echo off
setlocal
cd /d "%~dp0"

set "ROOT=%CD%"
set "PYTHONW=%ROOT%\.venv\Scripts\pythonw.exe"

if not exist "%PYTHONW%" (
    echo Erro: ambiente virtual nao encontrado.
    pause
    exit /b 1
)

powershell -NoProfile -Command ^
    "$ws = New-Object -ComObject WScript.Shell; " ^
    "$startup = [Environment]::GetFolderPath('Startup'); " ^
    "$shortcut = $ws.CreateShortcut((Join-Path $startup 'PhoneBridge.lnk')); " ^
    "$shortcut.TargetPath = $env:PYTHONW; " ^
    "$shortcut.Arguments = '-m phone_bridge.main'; " ^
    "$shortcut.WorkingDirectory = $env:ROOT; " ^
    "$shortcut.Save()"

if errorlevel 1 (
    echo Erro ao criar atalho.
    pause
    exit /b 1
)

echo PhoneBridge configurado para iniciar com o Windows!
pause