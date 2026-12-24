@echo off
setlocal
powershell.exe -NoProfile -File "%~dp0Launch.ps1" -Mode Night
if errorlevel 1 pause
