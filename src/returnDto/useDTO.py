from pydantic import BaseModel
class userReturnDTO(BaseModel):
    email:str
    status:str
    token:str