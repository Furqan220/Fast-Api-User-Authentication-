from app.core.database import dbEngine, Base
from app.db.model import user


def create_db_tables():
    Base.metadata.create_all(bind=dbEngine)
