from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import secrets

app = FastAPI()

FIXED_EMAIL = "user@example.com"
FIXED_PASSWORD = "senha123"


class LoginRequest(BaseModel):
    email: str
    password: str


@app.post("/login")
def login(credentials: LoginRequest):
    email_ok = secrets.compare_digest(credentials.email, FIXED_EMAIL)
    password_ok = secrets.compare_digest(credentials.password, FIXED_PASSWORD)
    if not (email_ok and password_ok):
        raise HTTPException(status_code=401, detail="Credenciais invalidas")
    return {"access_token": "fake-token-123", "token_type": "bearer"}
