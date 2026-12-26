from sqlmodel import SQLModel, Field, Relationship
from typing import Optional


class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    author: str = Field(index=True)
    price: float
    is_sold: bool = Field(default=False)

    # Foreign key to the User table
    user_id: int = Field(default=None, foreign_key="user.id")
    # Relationship to the User table
    owner: Optional["User"] = Relationship(back_populates="books")


# Request body for creating a new book
class BookCreate(SQLModel):
    title: str
    author: str
    price: float
    user_id: int


# Response Body
class BookRead(SQLModel):
    id: int
    title: str
    author: str
    price: float
    is_sold: bool
    user_id: int

class BookUpdate(SQLModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    is_sold: Optional[bool] = None


# Avoid Circular import
from .user import User

Book.model_rebuild()
