@echo off
rem ===========================================================================
rem  Stage PF (Plans/06_PAPER/00_SPEC_LECTURER_FEEDBACK.md): run every benchmark
rem  needed for the report, with a time estimate (ETA) per step and in total.
rem  The work is done by scripts\paper\run_all_pf.py (same runner as on Colab).
rem
rem  Usage:   double-click, or from any folder:
rem             scripts\paper\run_all_pf.bat              pilot + ETA, then run all
rem             scripts\paper\run_all_pf.bat --plan-only  pilot + ETA table only
rem             scripts\paper\run_all_pf.bat --dry        only print the commands
rem           Any option of run_all_pf.py can be passed, e.g. --workers-extra 3
rem
rem  - Steps whose output already exists are SKIPPED, so the file can be run
rem    again after an interruption; run_ablation also resumes a half-done run.
rem  - AB-B keeps 1 process so its encryption/compression times are clean
rem    (they are compared with the paper): do not run other heavy work meanwhile.
rem  - Logs: results\paper\feedback\logs\
rem ===========================================================================
setlocal EnableExtensions
chcp 65001 >nul
set "PYTHONIOENCODING=utf-8"

rem SOURCES\ = two levels above this file (scripts\paper\)
cd /d "%~dp0..\.."
set "PY=.venv\Scripts\python.exe"

if not exist "%PY%" goto :novenv
if not exist "data\linnaeus5" goto :nodata
if not exist "data\sample\secret_matlab_coins.png" goto :nocoins

"%PY%" -m scripts.paper.run_all_pf %*
set "RC=%ERRORLEVEL%"
echo.
if "%RC%"=="0" echo  XONG: tat ca cac buoc deu thanh cong.
if not "%RC%"=="0" echo  XONG, nhung co buoc loi (ma %RC%) - xem results\paper\feedback\logs\
pause
endlocal & exit /b %RC%

:novenv
echo Khong tim thay %CD%\%PY% - hay tao venv truoc.
pause
exit /b 1

:nodata
echo Khong tim thay %CD%\data\linnaeus5 - can bo du lieu Linnaeus 5.
pause
exit /b 1

:nocoins
echo Khong tim thay data\sample\secret_matlab_coins.png
pause
exit /b 1
