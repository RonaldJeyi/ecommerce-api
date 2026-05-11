from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from passlib.context import CryptContext
from app.logs import log_request

router = APIRouter()

security = HTTPBasic()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

USERS = {
    "ronald": pwd_context.hash("secret"),
    "ania": pwd_context.hash("haslo123")
}

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

@router.get("/me")
def login(credentials: HTTPBasicCredentials = Depends(security)):
    user_password = USERS.get(credentials.username)

    if not user_password or not verify_password(credentials.password, user_password):
        raise HTTPException(status_code=401, detail="Unauthorized")

    log_request("/me", 200)
    return {"logged_in_as": credentials.username}
