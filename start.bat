@echo off
cd /d "%~dp0"

start "SmartCare API" cmd /k "python run.py"
start "SmartCare Web" cmd /k "npm run dev -- --open"

exit