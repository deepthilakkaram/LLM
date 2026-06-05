from fastapi import APIRouter, HTTPException, Request
from urllib.parse import parse_qs

from app.db.crud import authenticate_tenant
from app.db.seed_data import seed_default_tenants
from app.auth.jwt_handler import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login")
async def login_user(request: Request):

    content_type = request.headers.get("content-type", "")

    if "application/json" in content_type:
        body = await request.json()
        username = body.get("username", "")
        password = body.get("password", "")
    else:
        body = (await request.body()).decode()
        form = parse_qs(body)
        username = form.get("username", [""])[0]
        password = form.get("password", [""])[0]

    tenant = authenticate_tenant(username, password)

    if not tenant:
        seed_default_tenants()
        tenant = authenticate_tenant(username, password)

    if not tenant:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "tenant_id": tenant.id,
        "name": tenant.name,
        "role": tenant.role
    })

    return {"access_token": token, "token_type": "bearer"}





# from fastapi import APIRouter, HTTPException, Request
# from app.db.crud import authenticate_tenant
# from app.db.seed_data import seed_default_tenants
# from app.auth.jwt_handler import create_access_token
# from urllib.parse import parse_qs

# router = APIRouter(prefix="/auth", tags=["auth"])

# @router.post("/login")
# async def login_user(request: Request):
#     content_type = request.headers.get("content-type", "")

#     if "application/json" in content_type:
#         body = await request.json()
#         username = body.get("username", "")
#         password = body.get("password", "")
#     else:
#         body = (await request.body()).decode()
#         form_data = parse_qs(body)
#         username = form_data.get("username", [""])[0]
#         password = form_data.get("password", [""])[0]

#     tenant = authenticate_tenant(username, password)

#     if not tenant:
#         seed_default_tenants()
#         tenant = authenticate_tenant(username, password)

#     if not tenant:
#         raise HTTPException(status_code=401, detail="Invalid username or password")

#     token = create_access_token({
#         "tenant_id": tenant.id,
#         "name": tenant.name,
#         "role": tenant.role
#     })

#     return {
#         "access_token": token,
#         "token_type": "bearer"
#     }
