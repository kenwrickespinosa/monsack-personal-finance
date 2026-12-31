from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine
from .config import get_settings
from functools import lru_cache


class Base(DeclarativeBase):
    pass


engine = create_engine(get_settings().DATABASE_URL)

sessionLocal = sessionmaker(engine)


def get_db():
    with sessionLocal() as db:
        yield db
