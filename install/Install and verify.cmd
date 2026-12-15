@echo off
setlocal
pushd "%~dp0" || exit /b 1
where py.exe >nul 2>&1
if errorlevel 1 goto python
py -3 -I -B setup_playbook.py
goto done
:python
python -I -B setup_playbook.py
:done
set "result=%errorlevel%"
if not "%result%"=="0" echo Installation or verification incomplete. See the messages above. Python 3.8+ is required.
popd
pause
exit /b %result%
