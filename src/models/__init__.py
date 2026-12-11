import pymysql
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base

DATABASE_URL = (
    "mysql+pymysql://root@localhost:3306/facturapp_25t4?charset=utf8mb4"
)

engine = create_engine(DATABASE_URL, echo=True)
Base = declarative_base()

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
session = scoped_session(SessionLocal) 