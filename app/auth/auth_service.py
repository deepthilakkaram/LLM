# from app.db.database import SessionLocal
# from app.db.models import Tenant
# from app.auth.jwt_handler import create_access_token


# def login(tenant_id: int):
#     db = SessionLocal()

#     tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()

#     db.close()

#     if not tenant:
#         return None

#     token = create_access_token(
#         data={"tenant_id": tenant.id, "name": tenant.name}
#     )

#     return token




from app.db.database import SessionLocal
from app.db.models import Tenant
from app.auth.jwt_handler import create_access_token


def login(tenant_id: int):
    db = SessionLocal()

    try:
        tenant = db.query(Tenant).filter(Tenant.id == tenant_id).first()

        if not tenant:
            return None

        token = create_access_token(
            data={
                "tenant_id": tenant.id,
                "name": tenant.name,
                "role": tenant.role   # ✅ IMPORTANT ADDITION
            }
        )

        return token

    finally:
        db.close()