from jwt import jwt
from datetime import datetime, timedelta
from src.model.userLogin import UserLogin


def generate_jwt(payload: UserLogin, secret: str, algorithm: str = "HS256") -> str:
    exp = datetime.utcnow() + timedelta(minutes=15)
    token = jwt.encode({**payload, "exp": exp}, secret, algorithm=algorithm)
    print(f"UserToken:{payload.username} -> {token}")
    return token

def verify_token(token: str, secret: str, algorithms: list = ["HS256"]) -> dict:
    try:
        payload = jwt.decode(token, secret, algorithms=algorithms)
        return payload
    except jwt.ExpiredSignatureError:
        raise ValueError("Token has expired")
    except jwt.InvalidTokenError:
        raise ValueError("Invalid token")