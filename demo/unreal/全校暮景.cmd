@echo off
setlocal
powershell.exe -NoProfile -File "%~dp0Launch.ps1" -Campus -Mode Evening
if errorlevel 1 pause
