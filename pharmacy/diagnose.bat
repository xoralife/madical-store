@echo off
echo ========================================
echo Pharmacy System - Server Diagnostics
echo ========================================
echo.

echo [1] Checking Python...
C:\Python314\python.exe --version
echo.

echo [2] Checking pymysql...
C:\Python314\python.exe -c "import pymysql; print('[OK] pymysql installed')" || (echo [ERROR] pymysql not found && pause && exit /b 1)
echo.

echo [3] Checking if Laragon MySQL is running...
C:\Python314\python.exe -c "import pymysql; conn = pymysql.connect(host='localhost', user='root'); print('[OK] MySQL is running'); conn.close()" || (echo [ERROR] MySQL is NOT running - Start Laragon first! && pause && exit /b 1)
echo.

echo [4] Checking pharmacy_db database...
C:\Python314\python.exe -c "import pymysql; conn = pymysql.connect(host='localhost', user='root', database='pharmacy_db'); print('[OK] pharmacy_db database exists'); conn.close()" || (echo [ERROR] Database pharmacy_db not found && pause && exit /b 1)
echo.

echo [5] Testing FastAPI app import...
C:\Python314\python.exe -c "from main import app; print('[OK] FastAPI app imported successfully')" || (echo [ERROR] Cannot import FastAPI app && pause && exit /b 1)
echo.

echo ========================================
echo All checks passed! Starting server...
echo ========================================
echo.

C:\Python314\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause
