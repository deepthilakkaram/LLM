from fastapi import APIRouter, Depends
from app.auth.auth_dependency import get_current_user
from app.services.llm_router import route_llm_request

router = APIRouter()

@router.post("/generate")
def generate(prompt: str, provider: str, user=Depends(get_current_user)):

    return route_llm_request(provider, prompt)