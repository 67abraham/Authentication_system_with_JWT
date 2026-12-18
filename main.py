from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from src.model.userLogin import UserLogin
from src.model.userModel import User  # noqa: F401  (registers the table on Base)
from src.service.AuthLogin import loginUser, register as registerUser
from src.returnDto.useDTO import userReturnDTO
from src.database.database import Base, engine, getDB
from src.service.userProfile import getUserProfile


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create the tables if they don't exist yet
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)
tokenSecurity = HTTPBearer()


@app.get("/")
def serverStatus():
    return {"Http": "1.0", "status": "Ok |200"}


@app.post("/user", status_code=200)
def login(user: UserLogin, db: Session = Depends(getDB)) -> userReturnDTO:
    return loginUser(user, db)


@app.post("/user/register", status_code=201)
def register(user: UserLogin, db: Session = Depends(getDB)) -> userReturnDTO:
    return registerUser(user, db)


@app.get("/user/profile", status_code=200)
def get_profile(credential: HTTPAuthorizationCredentials = Depends(tokenSecurity), db: Session =Depends(getDB)) -> str:
    return getUserProfile(credential, db)
    


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True, port=8080)
