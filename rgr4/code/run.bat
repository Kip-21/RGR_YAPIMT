@echo off
setlocal
cd /d "%~dp0"
call build.bat
if errorlevel 1 goto failed
build\lab4.exe
set "LAB4_EXIT=%ERRORLEVEL%"
echo.
echo Program exit code: %LAB4_EXIT%
pause
exit /b %LAB4_EXIT%

:failed
echo Build failed.
pause
exit /b 1