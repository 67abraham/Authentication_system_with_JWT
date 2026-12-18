from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from src.security.jwt import verify_token
from src.model.userModel import User

def getUserProfile(cred: HTTPAuthorizationCredentials, db: Session):
    getUserName: dict = verify_token(cred.credentials)
    checkExistingUser: User = db.query(User).filter_by(username=getUserName["sub"]).first()
    if not checkExistingUser:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return f"User:{checkExistingUser.username}\n Post: 0 \n Comment: 0 \n Happy Profile"
