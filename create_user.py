from app.db.database import SessionLocal
from app.db.models import Tenant
from app.auth.password_utility import hash_password
import secrets

db = SessionLocal()

admin = db.query(Tenant).filter(Tenant.username == "admin").first()

if admin:
    admin.name = "Admin"
    admin.role = "admin"
    admin.password_hash = hash_password("admin123")
    admin.is_active = True
    if not admin.api_key:
        admin.api_key = f"lgw-{secrets.token_urlsafe(24)}"
else:
    admin = Tenant(
        name="Admin",
        username="admin",
        role="admin",
        password_hash=hash_password("admin123"),
        budget=999.0,
        api_key=f"lgw-{secrets.token_urlsafe(24)}",
    )
    db.add(admin)

db.commit()
db.close()

print("Admin user ready: admin / admin123")
