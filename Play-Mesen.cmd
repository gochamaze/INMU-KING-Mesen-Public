@echo off
setlocal DisableDelayedExpansion
set "ROM=%~dp0Super Mario Bros. (World).nes"
if not "%~1"=="" set "ROM=%~f1"
if not exist "%~dp0Mesen.exe" goto missing
if not exist "%~dp0play.lua" goto missing
if not exist "%ROM%" goto missing
start "" "%~dp0Mesen.exe" --doNotSaveSettings --nes.allowInvalidInput=true --nes.ramPowerOnState=AllZeros --nes.randomizeCpuPpuAlignment=false --nes.randomizeMapperPowerOnState=false --nes.consoleType=Nes001 --debug.scriptWindow.scriptTimeout=10 --debug.scriptWindow.autoStartScriptOnLoad=true "%ROM%" "%~dp0play.lua"
exit /b 0
:missing
echo Keep Mesen.exe and play.lua next to this launcher.
echo Drag your Super Mario Bros. World NES ROM onto Play-Mesen.cmd.
pause
exit /b 1
