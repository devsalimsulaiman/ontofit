@echo off
setlocal EnableExtensions
title ontofit - install
rem Double-click once to set up ontofit and its point-and-click app.
rem Creates a private Python environment in the .venv folder next to this file.
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"

echo.
echo  ontofit setup
echo  =============
echo.

if not exist "pyproject.toml" (
  echo  This file has to stay inside the ontofit folder.
  echo  If you opened it straight from the zip, first right-click the zip,
  echo  choose "Extract All...", then double-click 1_install.bat in the extracted folder.
  goto :fail
)

rem Find Python 3.10 or newer: the "py" launcher first, then "python".
set "PY="
py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1 && set "PY=py -3"
if not defined PY (
  python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>&1 && set "PY=python"
)
if not defined PY (
  echo  Python 3.10 or newer was not found.
  echo  1. Install it from https://www.python.org/downloads/
  echo  2. On the installer's first screen, tick "Add python.exe to PATH".
  echo  3. Then double-click 1_install.bat again.
  goto :fail
)
echo  Using:
%PY% --version
echo.

if exist ".venv\Scripts\python.exe" (
  echo  [1/3] Private environment already exists in .venv - reusing it.
) else (
  echo  [1/3] Creating a private environment in .venv ...
  %PY% -m venv .venv
  if errorlevel 1 goto :fail
)

echo  [2/3] Updating pip ...
".venv\Scripts\python.exe" -m pip install --upgrade pip --quiet
if errorlevel 1 goto :fail

echo  [3/3] Installing ontofit and the app. This can take a few minutes ...
".venv\Scripts\python.exe" -m pip install -e ".[gui]"
if errorlevel 1 goto :fail

".venv\Scripts\python.exe" -c "import ontofit, streamlit" >nul 2>&1
if errorlevel 1 goto :fail

echo.
echo  Done. To open the app, double-click 2_start_app.bat
echo.
pause
exit /b 0

:fail
echo.
echo  Setup did not finish. Read the message above, fix it, and run 1_install.bat again.
echo  If you are stuck, see RUNNING.md (Troubleshooting).
echo.
pause
exit /b 1
