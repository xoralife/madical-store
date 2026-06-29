"""
Simple script to run the pharmacy FastAPI server
Bypasses venv issues by using system Python
"""
import sys
import os

# Remove venv from path to use system Python
sys.path = [p for p in sys.path if '.venv' not in p]

print("[CHECK] Verifying dependencies...")
try:
    import pymysql
    import fastapi
    import uvicorn
    print("[OK] All dependencies available!\n")
except ImportError as e:
    print(f"[ERROR] Missing dependency: {e}")
    print("Installing now...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    print()

print("[START] Starting Pharmacy Management System API Server\n")
print("=" * 60)
print("FastAPI Server Starting...")
print("=" * 60)
print("\nAPI Documentation: http://localhost:8000/docs")
print("API Root: http://localhost:8000/")
print("\nPress Ctrl+C to stop the server\n")

# Import and run the app
import uvicorn
uvicorn.run(
    "main:app",
    host="0.0.0.0",
    port=8000,
    reload=True,
    log_level="info"
)
