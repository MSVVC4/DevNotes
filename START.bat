@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
set PYTHONUTF8=1
where py >nul 2>nul
if errorlevel 1 goto python
py -3.12 -V >nul 2>&1
if errorlevel 1 goto py3
py -3.12 start.py %*
goto end
:py3
py -3 start.py %*
goto end
:python
python start.py %*
:end
if errorlevel 1 pause
