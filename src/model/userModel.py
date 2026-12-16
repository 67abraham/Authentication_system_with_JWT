
import datetime
from datetime import datetime
from src.database.database import Base
from sqlalchemy import Column, Integer, String, DateTime


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    dateCreated = Column(DateTime, default=datetime.utcnow)