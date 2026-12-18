import jwt
from datetime import datetime, timedelta
from src.model.userLogin import UserLogin
import os
from fastapi import HTTPException


def generate_jwt(payload: UserLogin, secret: str, algorithm: str = "HS256") -> str:
    exp = datetime.utcnow() + timedelta(minutes=15)
    # Never put the password in the token: only the username goes in
    token = jwt.encode({"sub": payload.username, "exp": exp}, secret, algorithm=algorithm)
    return token

def verify_token(token: str, secret: str | None = None, algorithms: list = ["HS256"]) -> dict:
    # Read the secret when called, not once at import time
    secret = secret or os.environ.get("JWT_SECRET")
    try:
        payload = jwt.decode(token, secret, algorithms=algorithms)
        print(payload)
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=400, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=400,detail="Invalid token")