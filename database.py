

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-35e47b317ac14dd0a467fbb73ae623cb-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc4MDg0NTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRlZGE0LTA1MDEtNzNmMC04N2U1LTU5MmYxZjY1OTMzMyJdfSwicnciOnsibnMiOlsiMDE5ZGVkYTQtMDUwMS03M2YwLTg3ZTUtNTkyZjFmNjU5MzMzIl19fSwicmlkIjoiZWM4MGZiNTgtNzI4My00MzM5LWJlZDQtOWI0N2VhYTI4Mjg0In0.kgUts8LIImtd9Zk8R3dORNi-4fe-myZDtrpZNAISteZ8Z4VtVxiMueHAtbdDybRVH6W2KLgjeIo1ZihHG_0iBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

