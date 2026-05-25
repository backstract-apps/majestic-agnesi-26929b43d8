

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8e15e822181d4e9f94137c866dc8d47c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzk2ODk5NTIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU1ZGM5LThjMDEtNzc2Yi04MzJmLWIzMzE1ZGE1ZDUyNSJdfSwicnciOnsibnMiOlsiMDE5ZTVkYzktOGMwMS03NzZiLTgzMmYtYjMzMTVkYTVkNTI1Il19fSwicmlkIjoiNmU2YTk4M2UtNmY5YS00NTMwLWE2NGMtM2NhODRmYmY1ZjEzIn0.2epZlXdsl7ld0TShhKFK9ndMi8Tm9FEVAxjQWShgXE6_R6FKotyoSI_dy5Hfut4FrLWTlZXeNqKYgLilqLjbDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

