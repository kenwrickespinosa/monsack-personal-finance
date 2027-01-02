from .core.db import Base

import uuid
from datetime import datetime

from sqlalchemy import ForeignKey, UniqueConstraint, String, func, TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column, relationship


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())
    deleted_at: Mapped[datetime | None] = mapped_column(
        TIMESTAMP(timezone=True))


class User(TimestampMixin, Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    fullname: Mapped[str] = mapped_column(String(120))

    categories: Mapped[list["Category"]] = relationship(
        back_populates="creator")

    def __repr__(self):
        return f'User({self.id}, "{self.fullname}")'


class Category(TimestampMixin, Base):
    __tablename__ = "categories"
    __table_args__ = (UniqueConstraint("user_id", "name"),)

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id"))
    name: Mapped[str] = mapped_column(String(60))

    creator: Mapped["User"] = relationship(back_populates="categories")
    subcategories: Mapped[list["SubCategory"]
                          ] = relationship(back_populates="category")


class SubCategory(TimestampMixin, Base):
    __tablename__ = "subcategories"
    __table_args__ = (UniqueConstraint("category_id", "name"),)

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(60))
    category_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("categories.id"))

    category: Mapped["Category"] = relationship(back_populates="subcategories")
