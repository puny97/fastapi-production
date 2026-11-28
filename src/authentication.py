from pydantic import BaseModel

from main import app


class LoginRequest(BaseModel):
    username: str
    password: str


@app.post("/api/v1/auth/login")
def login(login_data: LoginRequest):
    return {"username": login_data.username}
