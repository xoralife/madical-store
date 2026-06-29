@echo off
echo ========================================
echo Pharmacy Management System - Start Server
echo ========================================
echo.
echo Checking if server is starting...
echo.

C:\Python314\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause
