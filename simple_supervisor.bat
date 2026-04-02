@echo off
chcp 65001 >nul
echo ========================================
echo        Agent Supervisor System
echo ========================================
echo.

set TARGET_AGENT=agent:main:main
set LOG_DIR=C:\Users\Administrator\.openclaw\workspace\supervisor_logs
set LOG_FILE=%LOG_DIR%\supervisor_%date:~0,4%%date:~5,2%%date:~8,2%.log
set CHECK_INTERVAL=30

REM Create log directory
if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo [%date% %time%] Supervisor started >> "%LOG_FILE%"
echo [%date% %time%] Target agent: %TARGET_AGENT% >> "%LOG_FILE%"
echo [%date% %time%] Check interval: %CHECK_INTERVAL% minutes >> "%LOG_FILE%"

echo Checking agent: %TARGET_AGENT%
echo.

REM Get session list
echo Getting session list...
openclaw sessions > "%TEMP%\sessions.txt" 2>&1

REM Check if target agent is in the list
findstr /C:"%TARGET_AGENT%" "%TEMP%\sessions.txt" >nul
if %errorlevel% equ 0 (
    echo [%date% %time%] Agent found and active >> "%LOG_FILE%"
    echo ✓ Agent is active
    
    REM Get detailed info
    for /f "tokens=1-6" %%a in ('findstr /C:"%TARGET_AGENT%" "%TEMP%\sessions.txt"') do (
        echo Session: %%a
        echo Kind: %%b
        echo Age: %%c
        echo Model: %%d
        echo Tokens: %%e
        echo Flags: %%f
        
        echo [%date% %time%] Session details: Kind=%%b, Age=%%c, Model=%%d, Tokens=%%e >> "%LOG_FILE%"
    )
) else (
    echo [%date% %time%] Agent not found or inactive >> "%LOG_FILE%"
    echo ✗ Agent not found or inactive
)

echo.
echo Generating report...

REM Create report
set REPORT_FILE=%LOG_DIR%\report_%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%.txt

(
echo ================================
echo     Agent Supervisor Report
echo ================================
echo.
echo Report Time: %date% %time%
echo Target Agent: %TARGET_AGENT%
echo Check Interval: %CHECK_INTERVAL% minutes
echo.
echo === Latest Log Entries ===
type "%LOG_FILE%" | tail -5
echo.
echo === Recommendations ===
echo 1. Monitor token usage regularly
echo 2. Check session activity every %CHECK_INTERVAL% minutes
echo 3. Review logs in: %LOG_DIR%
echo ================================
) > "%REPORT_FILE%"

echo Report saved to: %REPORT_FILE%
echo [%date% %time%] Report generated: %REPORT_FILE% >> "%LOG_FILE%"

echo.
echo ========================================
echo Supervisor check completed successfully
echo Next check in %CHECK_INTERVAL% minutes
echo ========================================

REM Cleanup
del "%TEMP%\sessions.txt" >nul 2>&1