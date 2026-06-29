import psycopg

conn = psycopg.connect(
    "postgresql://postgres:123456@localhost:5432/postgres",
    autocommit=True,
)
cur = conn.cursor()

# 1. Saari connections terminate karein jo "pharmacy_db " use kar rahi hain
cur.execute("""
    SELECT pg_terminate_backend(pid)
    FROM pg_stat_activity
    WHERE datname = 'pharmacy_db ' AND pid <> pg_backend_pid();
""")

print("Old connections terminated.")

# 2. Ab rename karein
cur.execute('ALTER DATABASE "pharmacy_db " RENAME TO pharmacy_db;')
print("Renamed successfully!")

conn.close()