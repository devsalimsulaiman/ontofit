@echo off
setlocal EnableExtensions
title ontofit app - keep this window open while you use the app
rem Double-click to open the ontofit app in your web browser.
cd /d "%~dp0"
set "PYTHONUTF8=1"

if not exist ".venv\Scripts\python.exe" (
  echo.
  echo  ontofit is not installed yet. Double-click 1_install.bat first, then run this file again.
  echo.
  pause
  exit /b 1
)

echo.
echo  Starting the ontofit app. Your browser will open at http://localhost:8501
echo  Keep this window open while you use the app.
echo  To stop the app, close this window (or press Ctrl + C here).
echo.
".venv\Scripts\python.exe" -m ontofit gui %*
if errorlevel 1 (
  echo.
  echo  The app stopped with an error. Read the message above.
  echo  If it says the app is missing, run 1_install.bat again.
  echo  If port 8501 is in use, another app window is still open: close it and try again.
  echo.
  pause
)
