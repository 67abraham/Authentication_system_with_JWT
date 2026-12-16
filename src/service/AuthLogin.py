from pwdlib import PasswordHash
import os
from src.model.userLogin import UserLogin
from src.returnDto.useDTO import userReturnDTO
from src.database.database import getDB
from src.model.userModel import User
from src.security.jwt import generate_jwt


def loginUser (user:UserLogin) -> userReturnDTO:
    db = getDB()
    if not user.username or not user.password:
        raise ValueError("Username and password are required")
    
    getExistUser:User= db.query(User).filter_by(username=user.username).first()
    if not getExistUser:
        raise ValueError("User does not exist")
    hashPassword = PasswordHash()
    if getExistUser.password != hashPassword.hash(user.password):
        raise ValueError("Invalid username or password")
    
    get_Token = generate_jwt(user, os.environ.get("JWT_SECRET"))

    return userReturnDTO(email=user.username, status="success", token=get_Token)
    