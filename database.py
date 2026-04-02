

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-afcc1b4fd6894005a15c087aa71ae094-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMDkyMTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0Y2MwLWY4MDEtNzMxMy05ZWM1LTg3MmMxNTY5ZmJhNyJdfSwicnciOnsibnMiOlsiMDE5ZDRjYzAtZjgwMS03MzEzLTllYzUtODcyYzE1NjlmYmE3Il19fSwicmlkIjoiNGU5MTBiYjctMTczYy00NGE4LTk5NWQtNWQ5ZDNiZDQzODAxIn0.LeecNfrb4Z2aArs9T5L3YUzo6kfQM-2nJvo4fKs27A3tWrjOicb-80tt-9zGjDSC7stxBdqfBwFEb6Lz3EmIAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

