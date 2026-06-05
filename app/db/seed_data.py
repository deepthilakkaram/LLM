# from database import SessionLocal
# from models import Tenant

# db = SessionLocal()

# tenant = Tenant(
#     name="Deepthi",
#     budget=100,
#     spent=0
# )

# db.add(tenant)
# db.commit()

# print("Tenant Added")

# db.close()

from app.db.database import SessionLocal
from app.db.models import Tenant
from app.auth.password_utility import hash_password
import secrets


DEFAULT_TENANTS = [
    {
        "name": "Admin",
        "username": "admin",
        "password": "admin123",
        "role": "admin",
        "budget": 999.0,
    },
    {
        "name": "Deepthi",
        "username": "deepthi",
        "password": "demo123",
        "role": "user",
        "budget": 10.0,
    },
]


def seed_default_tenants():
    db = SessionLocal()
    try:
        for data in DEFAULT_TENANTS:
            tenant = (
                db.query(Tenant)
                .filter(Tenant.username == data["username"])
                .first()
            )

            if tenant:
                tenant.name = data["name"]
                tenant.password_hash = hash_password(data["password"])
                tenant.role = data["role"]
                tenant.budget = data["budget"]
                tenant.is_active = True
                if not tenant.api_key:
                    tenant.api_key = f"lgw-{secrets.token_urlsafe(24)}"
            else:
                tenant = Tenant(
                    name=data["name"],
                    username=data["username"],
                    password_hash=hash_password(data["password"]),
                    role=data["role"],
                    budget=data["budget"],
                    api_key=f"lgw-{secrets.token_urlsafe(24)}",
                )
                db.add(tenant)

        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed_default_tenants()
    print("Seeded: admin / admin123 and deepthi / demo123")