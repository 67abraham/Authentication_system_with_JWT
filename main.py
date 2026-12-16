from flask import Flask
from fastapi import FastAPI, Depends
from src.model.userLogin import UserLogin
from src.service.AuthLogin import loginUser
from src.returnDto.useDTO import userReturnDTO
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials



app =FastAPI()
tokenSecurity = HTTPBearer()


@app.get("/")
def serverStatus():
    return {"Http":"1.0","status": "Ok |200"}


@app.post("/user", status_code=200)
def login(user: UserLogin ) -> userReturnDTO:
    redata = loginUser(user)
    return redata

@app.post("/user/register", status_code=201)
def register(user: UserLogin) -> userReturnDTO:
    # Implementation for user registration
    pass

@app.get("/user/profile", status_code=200)
def get_profile(credential: HTTPAuthorizationCredentials =Depends(tokenSecurity)) -> str:
    # Implementation for fetching user profile
    pass




if __name__ == "__main__":
    app.run(debug=True, port=8080)