from datetime import datetime

from sqlalchemy import Integer, Text, ForeignKey,String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class Quote(Base):
    __tablename__ = "quotes"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True)
    content: Mapped[str] = mapped_column(
        Text, nullable=False)
    user_id: Mapped[int] = mapped_column(
        Integer, 
        ForeignKey("users.id"), 
        nullable=False)
    anime_id: Mapped[int] = mapped_column(
        Integer, 
        nullable=False)
    character_name: Mapped[str | None] = mapped_column(
        String(100), 
        nullable=True)
    episode_number: Mapped[int | None] = mapped_column(
        Integer, 
        nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now(), 
        nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False)

    user = relationship("User", back_populates="quotes")
