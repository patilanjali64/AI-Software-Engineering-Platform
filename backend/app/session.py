
from sqlalchemy.orm import sessionmaker

from backend.app.database import engine

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)
