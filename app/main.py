from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from app.metrics import COST_USAGE, ERROR_COUNT, REQUEST_COUNT, TOKEN_USAGE
try:
    from prometheus_client import generate_latest
except ModuleNotFoundError:
    def generate_latest():
        return b""

from app.db.database import engine
from app.db.models import Base
from app.db.seed_data import seed_default_tenants
from app.db import crud

from app.auth.auth_router import router as auth_router
from app.auth.auth_dependency import get_current_user

from app.routes.dashboard import router as dashboard_router
from app.routes.health import router as health_router

from app.schemas import ChatRequest, ChatResponse
from app.services.router_service import get_ai_response
from app.services.rate_limit import check_rate_limit
from app.services.pii import redact_pii
from app.services.cost_tracker import calculate_cost

app = FastAPI(title="LLM Gateway", version="1.0")

# ---------------- DB INIT ----------------
Base.metadata.create_all(bind=engine)
seed_default_tenants()

# ---------------- MIDDLEWARE ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- ROUTERS ----------------
app.include_router(auth_router)
app.include_router(dashboard_router)
app.include_router(health_router)


# ---------------- CHAT API ----------------
@app.post("/v1/chat", response_model=ChatResponse)
def chat(req: ChatRequest, user=Depends(get_current_user)):

    # ✅ Prometheus FIX (safe + correct labels)
    REQUEST_COUNT.labels(
        tenant_id=str(req.tenant_id),
        endpoint="/v1/chat"
    ).inc()

    # ---------------- Tenant check ----------------
    tenant = crud.get_tenant(req.tenant_id)

    if not tenant or not tenant.is_active:
        raise HTTPException(
            status_code=404,
            detail="Tenant not found"
        )

    # ---------------- Rate limit ----------------
    if not check_rate_limit(req.tenant_id):
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded"
        )

    # ---------------- PII redaction ----------------
    clean_prompt = redact_pii(req.prompt)
    pii_found = clean_prompt != req.prompt

    # ---------------- Provider selection ----------------
    allowed = None
    if req.preferred_provider:
        allowed = [req.preferred_provider]

    print("Selected Provider =", allowed)

    # ---------------- AI routing ----------------
    result = get_ai_response(
        clean_prompt,
        allowed_providers=allowed
    )

    if not result or "error" in result:
        ERROR_COUNT.labels(
            provider=req.preferred_provider or "unknown"
        ).inc()
        raise HTTPException(
            status_code=503,
            detail=result.get("error", "LLM provider failed")
        )

    # ---------------- Cost calculation ----------------
    cost = calculate_cost(result["total_tokens"])
    COST_USAGE.labels(
        tenant_id=str(req.tenant_id)
    ).inc(cost)
    TOKEN_USAGE.labels(
        tenant_id=str(req.tenant_id)
    ).inc(result["total_tokens"])

    crud.update_spent(req.tenant_id, cost)

    # ---------------- Logging ----------------
    crud.log_request(
        tenant_id=req.tenant_id,
        provider=result["provider"],
        model=result["model"],
        prompt_tokens=result["prompt_tokens"],
        completion_tokens=result["completion_tokens"],
        cost=cost,
        latency_ms=result["latency_ms"],
        pii_redacted=pii_found
    )

    # ---------------- Response ----------------
    return ChatResponse(
        provider=result["provider"],
        model=result["model"],
        response=result["response"],
        prompt_tokens=result["prompt_tokens"],
        completion_tokens=result["completion_tokens"],
        total_tokens=result["total_tokens"],
        cost_usd=cost,
        latency_ms=result["latency_ms"],
        pii_redacted=pii_found
    )


# ---------------- METRICS ----------------
@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type="text/plain"
    )
    
    
    
    
    
# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from app.metrics import REQUEST_COUNT
# from prometheus_client import generate_latest
# from fastapi.responses import Response



# from app.db.database import engine
# from app.db.models import Base
# from app.db.seed_data import seed_default_tenants
# from app.db import crud

# from app.auth.auth_router import router as auth_router
# from app.auth.auth_dependency import get_current_user

# from app.routes.dashboard import router as dashboard_router
# from app.routes.health import router as health_router

# from app.schemas import ChatRequest, ChatResponse
# from app.services.router_service import get_ai_response
# from app.services.rate_limit import check_rate_limit
# from app.services.pii import redact_pii
# from app.services.cost_tracker import calculate_cost

# app = FastAPI(title="LLM Gateway", version="1.0")

# Base.metadata.create_all(bind=engine)
# seed_default_tenants()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173", "http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.include_router(auth_router)
# app.include_router(dashboard_router)
# app.include_router(health_router)


# # ---------------- CHAT API ----------------
# @app.post("/v1/chat", response_model=ChatResponse)
# def chat(req: ChatRequest, user=Depends(get_current_user)):
#     REQUEST_COUNT.labels(
#         tenant_id=str(req.tenant_id),
#         endpoint="/v1/chat"
#     ).inc()
#     # Get tenant
#     tenant = crud.get_tenant(req.tenant_id)

#     if not tenant or not tenant.is_active:
#         raise HTTPException(
#             status_code=404,
#             detail="Tenant not found"
#         )

#     # Rate limit
#     if not check_rate_limit(req.tenant_id):
#         raise HTTPException(
#             status_code=429,
#             detail="Rate limit exceeded"
#         )

#     # PII redaction
#     clean_prompt = redact_pii(req.prompt)
#     pii_found = clean_prompt != req.prompt

#     # Provider selection
#     allowed = None

#     if req.preferred_provider:
#         allowed = [req.preferred_provider]

#     print("Selected Provider =", allowed)

#     # Route request
#     result = get_ai_response(
#         clean_prompt,
#         allowed_providers=allowed
#     )

#     if "error" in result:
#         raise HTTPException(
#             status_code=503,
#             detail=result["error"]
#         )

#     # Cost calculation
#     cost = calculate_cost(
#         result["total_tokens"]
#     )

#     crud.update_spent(
#         req.tenant_id,
#         cost
#     )

#     # Log request
#     crud.log_request(
#         tenant_id=req.tenant_id,
#         provider=result["provider"],
#         model=result["model"],
#         prompt_tokens=result["prompt_tokens"],
#         completion_tokens=result["completion_tokens"],
#         cost=cost,
#         latency_ms=result["latency_ms"],
#         pii_redacted=pii_found
#     )

#     return ChatResponse(
#         provider=result["provider"],
#         model=result["model"],
#         response=result["response"],
#         prompt_tokens=result["prompt_tokens"],
#         completion_tokens=result["completion_tokens"],
#         total_tokens=result["total_tokens"],
#         cost_usd=cost,
#         latency_ms=result["latency_ms"],
#         pii_redacted=pii_found
#     )
# @app.get("/metrics")
# def metrics():
#     return Response(
#         generate_latest(),
#         media_type="text/plain"
#     )


































# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.middleware.cors import CORSMiddleware

# from app.db.database import engine
# from app.db.models import Base
# from app.db.seed_data import seed_default_tenants
# from app.db import crud

# from app.auth.auth_router import router as auth_router
# from app.auth.auth_dependency import get_current_user

# from app.routes.dashboard import router as dashboard_router
# from app.routes.health import router as health_router

# from app.schemas import ChatRequest, ChatResponse
# from app.services.router_service import get_ai_response
# from app.services.rate_limit import check_rate_limit
# from app.services.pii import redact_pii
# from app.services.cost_tracker import calculate_cost

# app = FastAPI(title="LLM Gateway", version="1.0")

# Base.metadata.create_all(bind=engine)
# seed_default_tenants()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173", "http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# app.include_router(auth_router)
# app.include_router(dashboard_router)
# app.include_router(health_router)

# # ---------------- CHAT API ----------------
# @app.post("/v1/chat", response_model=ChatResponse)
# def chat(req: ChatRequest, user=Depends(get_current_user)):

#     tenant = crud.get_tenant(req.tenant_id)

#     if not tenant or not tenant.is_active:
#         raise HTTPException(status_code=404, detail="Tenant not found")

#     if not check_rate_limit(req.tenant_id):
#         raise HTTPException(status_code=429, detail="Rate limit exceeded")

#     clean_prompt = redact_pii(req.prompt)
#     pii_found = clean_prompt != req.prompt

#     result = get_ai_response(clean_prompt)
    

#     if "error" in result:
#         raise HTTPException(status_code=503, detail=result["error"])

#     cost = calculate_cost(result["total_tokens"])
#     crud.update_spent(req.tenant_id, cost)

#     crud.log_request(
#         tenant_id=req.tenant_id,
#         provider=result["provider"],
#         model=result["model"],
#         prompt_tokens=result["prompt_tokens"],
#         completion_tokens=result["completion_tokens"],
#         cost=cost,
#         latency_ms=result["latency_ms"],
#         pii_redacted=pii_found
#     )

#     return ChatResponse(
#         provider=result["provider"],
#         model=result["model"],
#         response=result["response"],
#         prompt_tokens=result["prompt_tokens"],
#         completion_tokens=result["completion_tokens"],
#         total_tokens=result["total_tokens"],
#         cost_usd=cost,
#         latency_ms=result["latency_ms"],
#         pii_redacted=pii_found
#     )























# from fastapi import FastAPI, Depends, HTTPException
# from fastapi.middleware.cors import CORSMiddleware
# from app.db.models import Base
# from app.db.database import engine
# from app.db.seed_data import seed_default_tenants


# from fastapi import Depends
# from app.services.pii import redact_pii

# from app.auth.auth_router import router as auth_router
# from app.auth.auth_dependency import get_current_user
# from app.schemas import ChatRequest, ChatResponse, TenantCreate, TenantResponse
# from app.services.router_service import get_ai_response
# from app.services.rate_limit import check_rate_limit
# from app.services.pii import redact_pii
# from app.services.cost_tracker import calculate_cost
# from app.db import crud
# from app.routes.dashboard import router as dashboard_router
# from app.routes.health import router as health_router

# app = FastAPI(title="LLM Gateway", version="1.0.0")


# Base.metadata.create_all(bind=engine)
# seed_default_tenants()

# # ── CORS: allow React frontend ──────────────────────────────────────────────
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173", "http://localhost:3000"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # ── Routers ─────────────────────────────────────────────────────────────────
# app.include_router(auth_router)
# app.include_router(health_router)
# app.include_router(dashboard_router)


# # ── Chat endpoint (OpenAI-compatible) ───────────────────────────────────────
# @app.post("/v1/chat", response_model=ChatResponse)
# def chat(req: ChatRequest, user=Depends(get_current_user)):

#     # 1. Load tenant
#     tenant = crud.get_tenant(req.tenant_id)
#     if not tenant or not tenant.is_active:
#         raise HTTPException(status_code=404, detail="Tenant not found")

#     # 2. Rate limit check
#     if not check_rate_limit(req.tenant_id):
#         raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again in 60s.")

#     # 3. Budget check
#     estimated_cost = calculate_cost(500)   # rough pre-check with 500 token estimate
#     if (tenant.spent + estimated_cost) > tenant.budget:
#         raise HTTPException(status_code=402, detail="Monthly budget exceeded")

#     # 4. PII redaction


#     clean_prompt = redact_pii(req.prompt)
#     pii_found = clean_prompt != req.prompt

#     # 5. Route to LLM
#     result = get_ai_response(clean_prompt, allowed_providers=None)

#     if "error" in result:
#         raise HTTPException(status_code=503, detail=result["error"])

#     # 6. Calculate real cost & update DB
#     actual_cost = calculate_cost(result["total_tokens"])
#     crud.update_spent(req.tenant_id, actual_cost)
#     crud.log_request(
#         tenant_id=req.tenant_id,
#         provider=result["provider"],
#         model=result["model"],
#         prompt_tokens=result["prompt_tokens"],
#         completion_tokens=result["completion_tokens"],
#         cost=actual_cost,
#         latency_ms=result["latency_ms"],
#         pii_redacted=pii_found,
#     )

#     return ChatResponse(
#         provider=result["provider"],
#         model=result["model"],
#         response=result["response"],
#         prompt_tokens=result["prompt_tokens"],
#         completion_tokens=result["completion_tokens"],
#         total_tokens=result["total_tokens"],
#         cost_usd=actual_cost,
#         latency_ms=result["latency_ms"],
#         pii_redacted=pii_found,
#     )




# def redact_pii_with_flag(text: str):
#     """Returns (clean_text, was_pii_found)"""
#     clean = redact_pii(text)
#     return clean, (clean != text)


# # ── Admin endpoints ──────────────────────────────────────────────────────────
# @app.get("/admin/tenants")
# def list_tenants(user=Depends(get_current_user)):
#     if user.get("role") != "admin":
#         raise HTTPException(status_code=403, detail="Admin only")
#     return crud.get_all_tenants()


# @app.post("/admin/tenants")
# def create_tenant_endpoint(data: TenantCreate, user=Depends(get_current_user)):
#     if user.get("role") != "admin":
#         raise HTTPException(status_code=403, detail="Admin only")
#     from app.auth.password_utility import hash_password
#     import secrets
#     return crud.create_tenant(
#         name=data.name,
#         username=data.username,
#         password_hash=hash_password(data.password),
#         role=data.role,
#         budget=data.budget,
#         api_key=f"lgw-{secrets.token_urlsafe(24)}",
#     )
    
    
    
# @app.get("/health")
# def health(token: str = Depends(get_current_user)):
#     return {"status": "ok"}
