from fastapi import Depends
from config import settings
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from sqlalchemy import create_engine
from typing import Annotated

Base = declarative_base()

DB_URL = settings.DB_URL

engine = create_engine(DB_URL)

session = sessionmaker(bind=engine)

def get_db():
    db = session()
    try: 
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]

