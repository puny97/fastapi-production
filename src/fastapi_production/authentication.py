from fastapi import APIRouter, HTTPException, status
from pwdlib import PasswordHash
from pydantic import BaseModel

router = APIRouter()


class LoginRequest(BaseModel):
    username: str
    password: str


password_hash = PasswordHash.recommended()

hashed_password = password_hash.hash("password123")

test_user = {"username": "puny", "password": hashed_password}


@router.post("/api/v1/auth/login")
def login(login_data: LoginRequest):
    is_password_valid = password_hash.verify(login_data.password, hashed_password)

    if login_data.username == test_user["username"] and is_password_valid:
        return {
            "success": True,
            "username": login_data.username,
        }
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, detail="Enter valid credentials"
    )
