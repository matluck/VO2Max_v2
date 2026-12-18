@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  set "PYTHON=python"
) else (
  set "PYTHON=py -3"
)
%PYTHON% --version
if errorlevel 1 goto missing
%PYTHON% -m unittest discover -s tests -v
if errorlevel 1 goto failed
%PYTHON% -m openvo2.cli demo --out demo-output
if errorlevel 1 goto failed
echo.
echo Fertig. Die simulierten CSV-Dateien befinden sich in demo-output.
pause
exit /b 0
:missing
echo Python 3.10 oder neuer installieren: https://www.python.org/downloads/windows/
pause
exit /b 1
:failed
echo Fehler. Bitte die Meldung kopieren und zurueckmelden.
pause
exit /b 1
