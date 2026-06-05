# from passlib.context import CryptContext

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# #  convert password → hashed password
# def hash_password(password: str):
#     return pwd_context.hash(password)


# #  check password during login
# def verify_password(plain_password, hashed_password):
#     return pwd_context.verify(plain_password, hashed_password)




from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# def hash_password(password: str):
#     # 🔥 safety fix for bcrypt limit
#     password = password[:72]
#     return pwd_context.hash(password)


# def verify_password(plain_password, hashed_password):
#     plain_password = plain_password[:72]
#     try:
#         return pwd_context.verify(plain_password, hashed_password)
#     except Exception:
#         return False
    
    
    
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)