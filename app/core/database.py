from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base


Base = declarative_base()

dbUrl = "postgresql://postgres:admin@localhost:5432/test_database"

dbEngine = create_engine(dbUrl)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=dbEngine,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
