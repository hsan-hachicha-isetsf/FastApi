from sqlmodel import Field, SQLModel
from typing import Optional
from datetime import datetime,timezone
class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(min_length=2, max_length=255, nullable=False)
    author: str = Field(min_length=2, max_length=150, nullable=False)
    year: Optional[int] = Field(nullable=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))