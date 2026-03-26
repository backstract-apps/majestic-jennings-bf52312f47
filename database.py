

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c1f94a0e9e194fa88cc7ce94df887b31-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ0MzIyNTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyNDY3LTY3MDEtNzcxMy04OWQzLWJjZWNmYjY2ODI3NCJdfSwicnciOnsibnMiOlsiMDE5ZDI0NjctNjcwMS03NzEzLTg5ZDMtYmNlY2ZiNjY4Mjc0Il19fSwicmlkIjoiYWZiZWFmYTEtOTUyMS00YjEyLWEzNWMtOGU2YTZhNzNjODBiIn0.FRNLFwykhMGY6qjp5I2uxtY1gbLMwpUuM6GT_JBsVU8GFATtnUFV0KXRfMkYxzHgQTsOsbiMfWVRRfzxNzgxDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

