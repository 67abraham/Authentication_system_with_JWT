from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv


load_dotenv()
database_url = os.environ.get("DATABASE_URL")
engine = create_engine(
    database_url, 
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20,
    )

sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def getDB():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()