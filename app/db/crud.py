
# from app.db.database import SessionLocal
# from app.db.models import Tenant



# def get_tenant(tenant_id):
#     db = SessionLocal()

#     tenant = (
#         db.query(Tenant)
#         .filter(Tenant.id == tenant_id)
#         .first()
#     )

#     db.close()

#     return tenant


# def update_spent(tenant_id, cost):
#     db = SessionLocal()

#     tenant = (
#         db.query(Tenant)
#         .filter(Tenant.id == tenant_id)
#         .first()
#     )

#     if tenant:
#         tenant.spent += cost
#         db.commit()

#     db.close()
    
    
    

# from app.db.database import SessionLocal
# from app.db.models import Tenant, RequestLog


# def get_tenant(tenant_id):
#     db = SessionLocal()

#     tenant = (
#         db.query(Tenant)
#         .filter(Tenant.id == tenant_id)
#         .first()
#     )

#     db.close()

#     return tenant


# def update_spent(tenant_id, cost):
#     db = SessionLocal()

#     tenant = (
#         db.query(Tenant)
#         .filter(Tenant.id == tenant_id)
#         .first()
#     )

#     if tenant:
#         tenant.spent += cost
#         db.commit()

#     db.close()


# def log_request(
#     tenant_id,
#     provider,
#     model,
#     prompt_tokens,
#     completion_tokens,
#     cost
# ):
#     db = SessionLocal()

#     try:
#         log = RequestLog(
#             tenant_id=tenant_id,
#             provider=provider,
#             model=model,
#             prompt_tokens=prompt_tokens,
#             completion_tokens=completion_tokens,
#             cost=cost
#         )

#         db.add(log)
#         db.commit()

#     finally:
#         db.close()





from app.db.database import SessionLocal
from app.db.models import Tenant, RequestLog
from app.auth.password_utility import verify_password


def get_tenant(tenant_id: int):
    db = SessionLocal()
    try:
        return db.query(Tenant).filter(Tenant.id == tenant_id).first()
    finally:
        db.close()


def get_tenant_by_username(username: str):
    db = SessionLocal()
    try:
        return db.query(Tenant).filter(Tenant.username == username.strip().lower()).first()
    finally:
        db.close()


def get_all_tenants():
    db = SessionLocal()
    try:
        return db.query(Tenant).filter(Tenant.is_active == True).all()
    finally:
        db.close()


def authenticate_tenant(username: str, password: str):
    username = username.strip().lower()
    password = password.strip()

    tenant = get_tenant_by_username(username)
    if not tenant:
        return None
    if not verify_password(password, tenant.password_hash):
        return None
    return tenant


def create_tenant(name: str, username: str, password_hash: str,
                  role: str = "user", budget: float = 10.0, api_key: str = None):
    db = SessionLocal()
    try:
        t = Tenant(name=name, username=username, password_hash=password_hash,
                   role=role, budget=budget, api_key=api_key)
        db.add(t)
        db.commit()
        db.refresh(t)
        return t
    finally:
        db.close()


def update_spent(tenant_id: int, cost: float):
    db = SessionLocal()
    try:
        t = db.query(Tenant).filter(Tenant.id == tenant_id).first()
        if t:
            t.spent += cost
            db.commit()
    finally:
        db.close()


def log_request(tenant_id: int, provider: str, model: str,
                prompt_tokens: int, completion_tokens: int,
                cost: float, latency_ms: int = 0, pii_redacted: bool = False):
    db = SessionLocal()
    try:
        log = RequestLog(
            tenant_id=tenant_id, provider=provider, model=model,
            prompt_tokens=prompt_tokens, completion_tokens=completion_tokens,
            cost=cost, latency_ms=latency_ms, pii_redacted=pii_redacted
        )
        db.add(log)
        db.commit()
    finally:
        db.close()


def get_recent_logs(limit: int = 50):
    db = SessionLocal()
    try:
        return (
            db.query(RequestLog)
            .order_by(RequestLog.created_at.desc())
            .limit(limit)
            .all()
        )
    finally:
        db.close()


def get_dashboard_stats():
    db = SessionLocal()
    try:
        total_requests = db.query(RequestLog).count()
        total_cost = db.query(RequestLog).with_entities(
            __import__("sqlalchemy").func.sum(RequestLog.cost)
        ).scalar() or 0.0
        active_tenants = db.query(Tenant).filter(Tenant.is_active == True).count()
        return {
            "total_requests": total_requests,
            "total_cost_usd": round(float(total_cost), 6),
            "active_tenants": active_tenants,
        }
    finally:
        db.close()
