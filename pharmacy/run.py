#!/usr/bin/env python3
"""
Pharmacy Management System - Reliable Server Startup Script
Bypasses all venv issues by using system Python directly
"""
import subprocess
import sys
import os
import time

def main():
    print("=" * 70)
    print("PHARMACY MANAGEMENT SYSTEM - FastAPI Server")
    print("=" * 70)
    print()

    # Use system Python explicitly
    python_exe = r"C:\Python314\python.exe"

    # Verify it exists
    if not os.path.exists(python_exe):
        print(f"ERROR: Python not found at {python_exe}")
        print("Please install Python 3.14 or update the path in this script")
        sys.exit(1)

    print(f"Using Python: {python_exe}")
    print()
    print("Starting FastAPI server on http://0.0.0.0:8000")
    print("API Documentation: http://localhost:8000/docs")
    print()
    print("=" * 70)
    print()

    # Start the server
    try:
        subprocess.run([
            python_exe,
            "-m", "uvicorn",
            "main:app",
            "--reload",
            "--host", "0.0.0.0",
            "--port", "8000"
        ])
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
