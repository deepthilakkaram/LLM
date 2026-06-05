# from app.db.database import Base
# from sqlalchemy import (
#     Column,
#     Integer,
#     String,
#     Float,
#     ForeignKey,
#     TIMESTAMP,
#     text
# )

# # -------------------------
# # TENANT TABLE (FIXED)
# # -------------------------
# class Tenant(Base):
#     __tablename__ = "tenants"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String)

#     # authentication
#     role = Column(String)  # admin / user
#     password_hash = Column(String)

#     # billing
#     budget = Column(Float)
#     spent = Column(Float, default=0)


# # -------------------------
# # REQUEST LOG TABLE
# # -------------------------
# class RequestLog(Base):
#     __tablename__ = "request_logs"

#     id = Column(Integer, primary_key=True, index=True)
#     tenant_id = Column(Integer, ForeignKey("tenants.id"))
#     provider = Column(String)
#     model = Column(String)
#     prompt_tokens = Column(Integer)
#     completion_tokens = Column(Integer)
#     cost = Column(Float)
#     created_at = Column(
#         TIMESTAMP,
#         server_default=text("CURRENT_TIMESTAMP")
#     )
    
    
    
    
    
from app.db.database import Base
from sqlalchemy import Column, Integer, String, Float, ForeignKey, TIMESTAMP, Boolean, text

class Tenant(Base):
    __tablename__ = "tenants"

    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String, unique=True, nullable=False)
    username      = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    api_key       = Column(String, unique=True, nullable=True)
    role          = Column(String, default="user")   # "admin" or "user"

    # billing
    budget        = Column(Float, default=10.0)
    spent         = Column(Float, default=0.0)
    is_active     = Column(Boolean, default=True)

    created_at    = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))


class RequestLog(Base):
    __tablename__ = "request_logs"

    id                = Column(Integer, primary_key=True, index=True)
    tenant_id         = Column(Integer, ForeignKey("tenants.id"))
    provider          = Column(String)
    model             = Column(String)
    prompt_tokens     = Column(Integer, default=0)
    completion_tokens = Column(Integer, default=0)
    cost              = Column(Float, default=0.0)
    latency_ms        = Column(Integer, default=0)
    pii_redacted      = Column(Boolean, default=False)
    created_at        = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))