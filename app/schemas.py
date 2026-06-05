# from pydantic import BaseModel

# class ChatRequest(BaseModel):
#     tenant_id: int
#     prompt: str
    



from pydantic import BaseModel
from typing import Optional


class LoginRequest(BaseModel):
    username: str
    password: str
    preferred_provider: Optional[str] = None

class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class ChatRequest(BaseModel):
    tenant_id: int
    prompt: str
    preferred_provider: Optional[str] = None   # "groq" | "together" | "huggingface" | "ollama"


class ChatResponse(BaseModel):
    provider: str
    model: str
    response: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    cost_usd: float
    latency_ms: int
    pii_redacted: bool


class TenantCreate(BaseModel):
    name: str
    username: str
    password: str
    role: str = "user"
    budget: float = 10.0


class TenantResponse(BaseModel):
    id: int
    name: str
    username: str
    role: str
    budget: float
    spent: float
    is_active: bool

    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    total_requests: int
    total_cost_usd: float
    active_tenants: int