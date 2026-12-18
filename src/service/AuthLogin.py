import os
from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.model.userLogin import UserLogin
from src.returnDto.useDTO import userReturnDTO
from src.model.userModel import User
from src.security.jwt import generate_jwt
from src.security.PasswordHashed import hasher
from dotenv import load_dotenv

load_dotenv()


def loginUser(user: UserLogin, db: Session) -> userReturnDTO:
    if not user.username or not user.password:
        raise HTTPException(status_code=401, detail="Username and password are required")

    getExistUser = db.query(User).filter_by(username=user.username).first()
    if not getExistUser:
        raise HTTPException(status_code=401, detail="User does not exist")
    # Hashes are salted, so hashing again never matches: use verify()
    if not hasher.verify(user.password, getExistUser.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    get_Token = generate_jwt(user, os.environ.get("JWT_SECRET"))

    return userReturnDTO(email=user.username, status="success", token=get_Token)


def register(user: UserLogin, db: Session) -> userReturnDTO:
    if not user.username or not user.password:
        raise HTTPException(status_code=401, detail="All Field is Required")

    checkIfUserFound = db.query(User).filter_by(username=user.username).first()
    if checkIfUserFound:
        raise HTTPException(status_code=401, detail="User Already Exist")
    saveUserData = User(username=user.username, password=hasher.hash(user.password))
    db.add(saveUserData)
    db.commit()

    return userReturnDTO(email=user.username, status="success", token="Please Login to get Token")
