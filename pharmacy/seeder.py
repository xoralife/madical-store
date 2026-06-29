"""
Database seeder.

Run with:  python seeder.py

Database mein roles (admin, pharmacist, cashier) aur permissions daalta hai,
aur har role ko sahi permissions assign karta hai. Dobara chalana safe hai —
jo pehle se hai, woh dobara nahi banega.
"""

from app.database import Base, engine, SessionLocal
import app.models.role
import app.models.user
import app.models.medicine
import app.models.sale
from app.models.role import Role, Permission

PERMISSIONS = [
    "add medicine", "edit medicine", "delete medicine", "view medicine",
    "make sale", "view sales report",
]

ROLE_PERMISSIONS = {
    "admin": PERMISSIONS,
    "pharmacist": [
        "add medicine", "edit medicine", "view medicine",
        "make sale", "view sales report",
    ],
    "cashier": [
        "view medicine",
        "make sale",
    ],
}


def get_or_create_permission(db, name: str) -> Permission:
    permission = db.query(Permission).filter(Permission.name == name).first()
    if not permission:
        permission = Permission(name=name)
        db.add(permission)
        db.commit()
        db.refresh(permission)
    return permission


def get_or_create_role(db, name: str) -> Role:
    role = db.query(Role).filter(Role.name == name).first()
    if not role:
        role = Role(name=name)
        db.add(role)
        db.flush()
    return role


def seed():
    Base.metadata.create_all(engine)

    db = SessionLocal()
    try:
        permissions = {name: get_or_create_permission(db, name) for name in PERMISSIONS}

        for role_name, perm_names in ROLE_PERMISSIONS.items():
            role = get_or_create_role(db, role_name)

            existing = {p.name for p in role.permissions}
            for perm_name in perm_names:
                if perm_name not in existing:
                    role.permissions.append(permissions[perm_name])

        db.commit()
        print("Seeding completed successfully.")
        print(f"  Roles: {', '.join(ROLE_PERMISSIONS.keys())}")
        print(f"  Permissions: {len(PERMISSIONS)}")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()