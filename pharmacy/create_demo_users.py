"""
Create demo users for testing
"""
from app.database import SessionLocal
from app.models.user import User
from app.models.role import Role
from app.auth import make_hash

db = SessionLocal()

try:
    # Create demo users
    demo_users = [
        {
            "username": "admin",
            "email": "admin@pharmacy.com",
            "password": "admin123",
            "role": "admin"
        },
        {
            "username": "pharmacist",
            "email": "pharmacist@pharmacy.com",
            "password": "pharmacist123",
            "role": "pharmacist"
        },
        {
            "username": "cashier",
            "email": "cashier@pharmacy.com",
            "password": "cashier123",
            "role": "cashier"
        }
    ]

    for user_data in demo_users:
        # Check if user exists
        existing = db.query(User).filter(User.email == user_data["email"]).first()
        if existing:
            print(f"User {user_data['email']} already exists, skipping...")
            continue

        # Get role
        role = db.query(Role).filter(Role.name == user_data["role"]).first()
        if not role:
            print(f"Role {user_data['role']} not found!")
            continue

        # Create user
        hashed_pwd = make_hash(user_data["password"])
        new_user = User(
            username=user_data["username"],
            email=user_data["email"],
            password=hashed_pwd
        )
        new_user.roles.append(role)
        db.add(new_user)
        db.commit()
        print(f"Created user: {user_data['email']}")

    print("\nDemo users created successfully!")

except Exception as e:
    print(f"Error: {e}")
    db.rollback()
finally:
    db.close()
