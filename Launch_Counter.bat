@echo off
title AI Person Counter Background Engine
echo Booting App Engine Components...

:: Step 1: Jump directly into your project directory
cd /d "C:\PersonCounter"

:: Step 2: Launch python hidden in the background so it feels like a real app
start /b pythonw counter.py

exit