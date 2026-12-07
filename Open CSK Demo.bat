@echo off
setlocal
if not exist "%~dp0index.html" (
    echo Could not find index.html in this folder.
    pause
    exit /b 1
)
start "" "%~dp0index.html"
