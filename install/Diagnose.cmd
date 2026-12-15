@echo off
setlocal
pushd "%~dp0" || exit /b 1
where py.exe >nul 2>&1
if errorlevel 1 goto python
py -3 -B install.py --diagnose --keep-config
goto done
:python
python -B install.py --diagnose --keep-config
:done
set "result=%errorlevel%"
if not "%result%"=="0" echo Windows CLI readiness unverified. See the messages above.
popd
pause
exit /b %result%
