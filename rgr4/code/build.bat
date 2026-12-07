@echo off
setlocal
cd /d "%~dp0"
set "VSWHERE=%ProgramFiles(x86)%\Microsoft Visual Studio\Installer\vswhere.exe"
if not exist "%VSWHERE%" goto noTools
set "LAB4_VS="
for /f "usebackq delims=" %%I in (`"%VSWHERE%" -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath`) do set "LAB4_VS=%%I"
if not defined LAB4_VS goto noTools
call "%LAB4_VS%\VC\Auxiliary\Build\vcvars32.bat"
if errorlevel 1 exit /b 1
if not exist build mkdir build
ml /nologo /c /coff /Fo"build\evaluate.obj" evaluate.asm
if errorlevel 1 exit /b 1
cl /nologo /W4 /EHsc /utf-8 /std:c++17 /fp:precise /Fo"build\main.obj" /Fe"build\lab4.exe" main.cpp build\evaluate.obj /link /MACHINE:X86 /INCREMENTAL:NO
if errorlevel 1 exit /b 1
echo Built build\lab4.exe
exit /b 0

:noTools
echo Install Visual Studio or Build Tools with Desktop development with C++.
exit /b 1