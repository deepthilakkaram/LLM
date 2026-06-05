# from fastapi import APIRouter

# router = APIRouter()

# @router.get("/dashboard")
# def dashboard():

#     return {
#         "requests":120,
#         "cost":"$1.23"
#     }




from fastapi import APIRouter, Depends
from app.db.crud import get_dashboard_stats, get_recent_logs
from app.auth.auth_dependency import get_current_user

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/stats")
def dashboard_stats(user=Depends(get_current_user)):
    return get_dashboard_stats()


@router.get("/requests")
def recent_requests(limit: int = 50, user=Depends(get_current_user)):
    logs = get_recent_logs(limit=limit)
    return [
        {
            "id": l.id,
            "tenant_id": l.tenant_id,
            "provider": l.provider,
            "model": l.model,
            "prompt_tokens": l.prompt_tokens,
            "completion_tokens": l.completion_tokens,
            "cost_usd": l.cost,
            "latency_ms": l.latency_ms,
            "pii_redacted": l.pii_redacted,
            "created_at": str(l.created_at),
        }
        for l in logs
    ]