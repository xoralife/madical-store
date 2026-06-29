"""
Simple setup script to initialize pharmacy database
"""
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

# MySQL connection
mysql_url = "mysql+pymysql://root:@localhost:3306"
db_name = "pharmacy_db"

print("[TEST] Connecting to MySQL...")
try:
    engine = create_engine(mysql_url)
    with engine.connect() as conn:
        # Create database
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name}"))
        conn.commit()
        print(f"[OK] Database '{db_name}' created")
except Exception as e:
    print(f"[ERROR] {e}")
    exit(1)

# Now connect to the database and create tables
print(f"[TEST] Connecting to {db_name}...")
db_url = f"mysql+pymysql://root:@localhost:3306/{db_name}"
engine = create_engine(db_url)

try:
    # Import all models
    from app.database import Base
    import app.models.role
    import app.models.user
    import app.models.medicine
    import app.models.sale
    import app.models.activity_log

    # Create all tables
    Base.metadata.create_all(engine)
    print("[OK] All tables created successfully!")

    # Seed data
    print("[TEST] Seeding roles and permissions...")
    from seeder import seed
    seed()
    print("[OK] Seeding completed!")

    print("\n" + "="*50)
    print("SUCCESS! Database is ready")
    print("="*50)
    print("\nStart server with:")
    print("  uvicorn main:app --reload --host 0.0.0.0 --port 8000")
    print("\nAPI Docs: http://localhost:8000/docs")

except Exception as e:
    print(f"[ERROR] {e}")
    import traceback
    traceback.print_exc()
    exit(1)
