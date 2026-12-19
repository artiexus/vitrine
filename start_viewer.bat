@echo off
rem Starts a small local web server for the viewer (a browser will not read the FBX files from a page opened straight from disk).
cd /d "%~dp0"
set PORT=8765
start "" http://localhost:%PORT%/viewer.html
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 -m http.server %PORT% --bind 127.0.0.1
  goto :eof
)
python -m http.server %PORT% --bind 127.0.0.1
