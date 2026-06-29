"""
Pharmacy Management System - Setup Script
This script:
1. Tests database connection
2. Creates database if needed
3. Creates all tables
4. Runs seeder to populate roles & permissions
"""

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
import sys

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print(f"[DB] Database URL: {DATABASE_URL}")

# Test basic connection
base_url = "mysql+pymysql://root:@localhost:3306"
db_name = "pharmacy_db"

try:
    print("\n[1/4] Testing MySQL connection...")
    engine = create_engine(base_url)
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
        print("[OK] MySQL is accessible!")
except OperationalError as e:
    print(f"[ERROR] Cannot connect to MySQL: {e}")
    print("\n[WARN] Make sure Laragon is running with MySQL started!")
    sys.exit(1)

# Create database if it doesn't exist
try:
    print(f"\n[2/4] Creating database '{db_name}' if not exists...")
    with engine.connect() as conn:
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name};"))
        conn.commit()
        print(f"[OK] Database '{db_name}' ready!")
except Exception as e:
    print(f"[ERROR] Error creating database: {e}")
    sys.exit(1)

# Create tables
try:
    print("\n[3/4] Creating database tables...")
    from app.database import Base, engine
    Base.metadata.create_all(engine)
    print("[OK] All tables created successfully!")
except Exception as e:
    print(f"[ERROR] Error creating tables: {e}")
    sys.exit(1)

# Run seeder
try:
    print("\n[4/4] Seeding roles and permissions...")
    from seeder import seed
    seed()
    print("[OK] Seeder completed successfully!")
except Exception as e:
    print(f"[ERROR] Error running seeder: {e}")
    sys.exit(1)

print("\n" + "="*60)
print("[SUCCESS] SETUP COMPLETE!")
print("="*60)
print("\nTo start the FastAPI server, run:")
print("   uvicorn main:app --reload --host 0.0.0.0 --port 8000")
print("\nAPI Documentation will be available at:")
print("   http://localhost:8000/docs")
print("\n")
