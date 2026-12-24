@echo off
setlocal
powershell.exe -NoProfile -File "%~dp0demo\unreal\Launch.ps1" -Campus -Mode Day
if errorlevel 1 pause
