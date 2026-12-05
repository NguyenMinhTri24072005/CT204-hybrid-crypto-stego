@echo off
rem ===========================================================================
rem  Stage PF (Plans/06_PAPER/00_SPEC_LECTURER_FEEDBACK.md): run every benchmark
rem  needed for the report, one after another (~5 h of machine time).
rem
rem  Usage:   double-click, or from any folder:
rem             scripts\paper\run_all_pf.bat          run everything
rem             scripts\paper\run_all_pf.bat dry      only print the commands
rem
rem  - Steps whose output already exists are SKIPPED, so the file can be run
rem    again after an interruption; run_ablation also resumes a half-done run.
rem  - Steps run sequentially on purpose: the CSVs record encryption and
rem    compression times, so do not run other heavy work meanwhile.
rem  - A step log is written to results\paper\feedback\logs\.
rem ===========================================================================
setlocal EnableExtensions
chcp 65001 >nul
set "PYTHONIOENCODING=utf-8"

rem SOURCES\ = two levels above this file (scripts\paper\)
cd /d "%~dp0..\.."

set "PY=.venv\Scripts\python.exe"
set "FB=results\paper\feedback"
set "RUN="
rem Parallel processes. AB-B keeps 1 so its encryption/compression times are clean
rem (they are compared with the paper); the two extra runs use 3 (~1.4x faster on a
rem 2-core/4-thread CPU, other columns identical). Set both to 1 for clean times everywhere.
set "WORKERS_MAIN=1"
set "WORKERS_EXTRA=3"
if /i "%~1"=="dry" set "RUN=echo [dry]"

if not exist "%PY%" goto :novenv
if not exist "data\linnaeus5" goto :nodata
if not exist "data\sample\secret_matlab_coins.png" goto :nocoins

if not exist "%FB%\logs" mkdir "%FB%\logs"
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmmss"') do set "TS=%%i"
set "LOG=%FB%\logs\run_all_pf_%TS%.log"
set "FAILED=0"
echo Stage PF benchmark - started %date% %time% > "%LOG%"
echo Log: %CD%\%LOG%
echo.

rem ---------------------------------------------------------------- 1
set "STEP=01 secret_provenance"
if exist "%FB%\secret_provenance.json" goto :skip01
call :begin
%RUN% "%PY%" -m scripts.paper.secret_provenance
call :end
goto :step02
:skip01
call :skip

rem ---------------------------------------------------------------- 2
:step02
set "STEP=02 run_ablation AB-A1 (scenario A, sample cover)"
if exist "%FB%\AB-A1\ablation_results.csv" goto :skip02
call :begin
%RUN% "%PY%" -m scripts.paper.run_ablation --run-name AB-A1 --cover data/sample/cover.jpg --codecs none zlib lzma png --cache-chaotic-mask
call :end
goto :step03
:skip02
call :skip

rem ---------------------------------------------------------------- 3
:step03
set "STEP=03 run_ablation AB-B (scenario B, 8000 covers, ~1.7 h)"
if exist "%FB%\AB-B\ablation_results.csv" goto :skip03
call :begin
%RUN% "%PY%" -m scripts.paper.run_ablation --run-name AB-B --secret-size 156 156 --cache-chaotic-mask --workers %WORKERS_MAIN%
call :end
goto :step04
:skip03
call :skip

rem ---------------------------------------------------------------- 4
:step04
set "STEP=04 build_ablation_tables B (~10 min)"
if exist "%FB%\ablation_B.csv" goto :skip04
call :begin
%RUN% "%PY%" -m scripts.paper.build_ablation_tables --run-dir %FB%/AB-B --tag B
call :end
goto :step05
:skip04
call :skip

rem ---------------------------------------------------------------- 5
:step05
set "STEP=05 build_ablation_tables A"
if exist "%FB%\ablation_A.csv" goto :skip05
call :begin
%RUN% "%PY%" -m scripts.paper.build_ablation_tables --run-dir %FB%/AB-A1 --tag A
call :end
goto :step06
:skip05
call :skip

rem ---------------------------------------------------------------- 6
:step06
set "STEP=06 run_improvements_single MATLAB coins, scenario A (figures)"
if exist "%FB%\single_A" goto :skip06
call :begin
%RUN% "%PY%" -m scripts.run_improvements_single --secret data/sample/secret_matlab_coins.png --cache-chaotic-mask --out-dir %FB%/single_A
call :end
goto :step07
:skip06
call :skip

rem ---------------------------------------------------------------- 7
:step07
set "STEP=07 run_improvements_single MATLAB coins, scenario B 156x156 (figures)"
if exist "%FB%\single_B" goto :skip07
call :begin
%RUN% "%PY%" -m scripts.run_improvements_single --secret data/sample/secret_matlab_coins.png --secret-size 156 156 --cache-chaotic-mask --out-dir %FB%/single_B
call :end
goto :step08
:skip07
call :skip

rem ---------------------------------------------------------------- 8
:step08
set "STEP=08 run_ablation AB-Bold (old coins, 8000 covers, ~1.2 h)"
if exist "%FB%\AB-Bold\ablation_results.csv" goto :skip08
call :begin
%RUN% "%PY%" -m scripts.paper.run_ablation --run-name AB-Bold --secret data/sample/secret.png --secret-size 156 156 --cache-chaotic-mask --workers %WORKERS_EXTRA%
call :end
goto :step09
:skip08
call :skip

rem ---------------------------------------------------------------- 9
:step09
set "STEP=09 check_regression AB-Bold vs Phase 5/7 CSVs (8000 covers)"
if exist "%FB%\AB-Bold\regression_check.txt" goto :skip09
call :begin
if defined RUN goto :dry09
if not exist "%FB%\AB-Bold\ablation_results.csv" goto :miss09
"%PY%" -m scripts.paper.check_regression %FB%/AB-Bold/ablation_results.csv > "%FB%\AB-Bold\regression_check.txt" 2>&1
set "RC=%ERRORLEVEL%"
type "%FB%\AB-Bold\regression_check.txt"
cmd /c exit %RC%
call :end
goto :step10
:miss09
echo  Chua co %FB%\AB-Bold\ablation_results.csv - buoc 08 chua xong.
cmd /c exit 1
call :end
goto :step10
:dry09
echo [dry] "%PY%" -m scripts.paper.check_regression %FB%/AB-Bold/ablation_results.csv
call :end
goto :step10
:skip09
call :skip

rem ---------------------------------------------------------------- 10
:step10
set "STEP=10 build_ablation_tables Bold (~10 min)"
if exist "%FB%\ablation_Bold.csv" goto :skip10
call :begin
%RUN% "%PY%" -m scripts.paper.build_ablation_tables --run-dir %FB%/AB-Bold --tag Bold
call :end
goto :step11
:skip10
call :skip

rem ---------------------------------------------------------------- 11
:step11
set "STEP=11 run_ablation AB-A8000 (scenario A, 8000 covers, ~1.7 h)"
if exist "%FB%\AB-A8000\ablation_results.csv" goto :skip11
call :begin
%RUN% "%PY%" -m scripts.paper.run_ablation --run-name AB-A8000 --cache-chaotic-mask --workers %WORKERS_EXTRA%
call :end
goto :step12
:skip11
call :skip

rem ---------------------------------------------------------------- 12
:step12
set "STEP=12 build_ablation_tables A8000 (~10 min)"
if exist "%FB%\ablation_A8000.csv" goto :skip12
call :begin
%RUN% "%PY%" -m scripts.paper.build_ablation_tables --run-dir %FB%/AB-A8000 --tag A8000
call :end
goto :done
:skip12
call :skip

rem ---------------------------------------------------------------- end
:done
echo.
echo ===========================================================================
if "%FAILED%"=="0" echo  XONG: tat ca cac buoc deu thanh cong.
if not "%FAILED%"=="0" echo  XONG, nhung co %FAILED% buoc loi - xem log: %LOG%
echo  Ket qua: %CD%\%FB%
echo ===========================================================================
echo Finished %date% %time%, failed steps: %FAILED% >> "%LOG%"
type "%LOG%"
pause
endlocal
exit /b %FAILED%

rem ================================================================ helpers
:begin
echo.
echo ===========================================================================
echo  [%time%] BUOC %STEP%
echo ===========================================================================
echo [%date% %time%] START %STEP% >> "%LOG%"
exit /b 0

:end
set "RC=%ERRORLEVEL%"
if "%RC%"=="0" echo [%date% %time%] OK    %STEP% >> "%LOG%"
if not "%RC%"=="0" echo [%date% %time%] FAIL  %STEP% - exit code %RC% >> "%LOG%"
if not "%RC%"=="0" echo  !!! Buoc %STEP% loi, exit code %RC%. Van chay tiep cac buoc sau.
if not "%RC%"=="0" set /a FAILED+=1
exit /b 0

:skip
echo  [bo qua] %STEP% - da co ket qua
echo [%date% %time%] SKIP  %STEP% - output exists >> "%LOG%"
exit /b 0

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
