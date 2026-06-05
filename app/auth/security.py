from fastapi.security import OAuth2PasswordBearer

# This enables Swagger Authorize button
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")