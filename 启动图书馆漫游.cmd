@echo off
setlocal
cd /d "%~dp0"
if not defined BLENDER_HOME set "BLENDER_HOME=D:\Blender"
set "PY=%BLENDER_HOME%\5.3\python\bin\python.exe"
if not exist "%PY%" (
    echo Blender Python not found. Set BLENDER_HOME or check D:\Blender.
    pause
    exit /b 1
)
if not exist "build\HHUC.blend" goto missing
if not exist "build\library-web\geometry.js" goto missing
if not exist "build\library-web\index.html" goto missing
if not exist "build\library-stills" mkdir "build\library-stills"
set "TEMP=%CD%\build\library-stills"
set "TMP=%TEMP%"
set "PYTHONDONTWRITEBYTECODE=1"
echo HHUC Library - http://127.0.0.1:18763/
echo Leave this window open while using the viewer. Press Ctrl+C to stop.
"%PY%" -X utf8 -u demo\explore\serve.py --open --blender "%BLENDER_HOME%\blender.exe"
if errorlevel 1 pause
exit /b
:missing
echo Missing model or viewer. See demo\explore\README.md.
pause
exit /b 1
