"""
Simple test script to verify the pharmacy database setup
"""
from dotenv import load_dotenv
import os

load_dotenv()

print("[TEST] Pharmacy Management System - Database Verification\n")

# Test 1: Check database connection
print("[1/3] Testing database connection...")
try:
    import pymysql
    import sqlalchemy
    from app.database import SessionLocal

    db = SessionLocal()
    db.execute(sqlalchemy.text("SELECT 1"))
    db.close()
    print("[OK] Database connection successful!\n")
except Exception as e:
    print(f"[ERROR] Database connection failed: {e}\n")
    exit(1)

# Test 2: Check data in database
print("[2/3] Checking database tables and data...")
try:
    db = SessionLocal()

    # Check roles
    from app.models.role import Role
    roles = db.query(Role).all()
    print(f"  - Roles found: {len(roles)}")
    for role in roles:
        print(f"    * {role.name}")

    # Check permissions
    from app.models.role import Permission
    perms = db.query(Permission).all()
    print(f"  - Permissions found: {len(perms)}")

    print("[OK] All data verified!\n")
    db.close()
except Exception as e:
    print(f"[ERROR] Data verification failed: {e}\n")
    exit(1)

# Test 3: Try importing FastAPI app
print("[3/3] Testing FastAPI app import...")
try:
    from main import app
    print("[OK] FastAPI app imported successfully!\n")
except Exception as e:
    print(f"[ERROR] FastAPI app import failed: {e}\n")
    exit(1)

print("="*50)
print("SUCCESS! Everything is ready!")
print("="*50)
print("\nTo start the FastAPI server, run:")
print("  uvicorn main:app --reload --host 0.0.0.0 --port 8000")
print("\nAPI Docs: http://localhost:8000/docs")
print("ReDoc: http://localhost:8000/redoc")
