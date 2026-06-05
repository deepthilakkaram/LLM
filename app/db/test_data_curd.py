from app.db.database import SessionLocal
from app.db.models import Tenant

db = SessionLocal()

try:
    tenants = db.query(Tenant).all()

    for tenant in tenants:
        print(
            tenant.id,
            tenant.name,
            tenant.budget,
            tenant.spent
        )
finally:
    db.close()

# from crud import get_tenant

# tenant = get_tenant(1)

# print(tenant.name)
# print(tenant.budget)
# print(tenant.spent)

