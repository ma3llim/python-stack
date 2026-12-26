from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from src.database import get_session
from src.models.book import Book, BookCreate, BookRead, BookUpdate
from src.middleware.auth import verify_api_key
from typing import Optional

router = APIRouter(prefix="/api/v1/books", tags=["books"])

@router.get("/", response_model=list[BookRead])
def get_books(
    title: Optional[str] = Query(default=None),
    author: Optional[str] = Query(default=None),
    session: Session = Depends(get_session)
):
    query = select(Book).where(
        Book.is_sold == False
    )

    if title:
        query = query.where(Book.title.__contains__(title))

    if author:
        query = query.where(Book.author.__contains__(author))

    books = session.exec(query).all()

    return books

@router.post("/", response_model=BookRead)
def create_book(
    book: BookCreate,
    session: Session = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    book = Book.model_validate(**book)

    session.add(book)
    session.commit()
    session.refresh(book)
    
    return book

@router.patch("/{book_id}", response_model=BookRead)
def update_book(
    book_id: int,
    update: BookUpdate,
    session: Session = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    update_data = update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(book, key, value)

    session.add(book)
    session.commit()
    session.refresh(book)

    return book

@router.patch("/{book_id}/mark_sold", response_model=BookRead)
def mark_book_as_sold(
    book_id: int,
    session: Session = Depends(get_session),
    api_key: str = Depends(verify_api_key)
):
    book = session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    book.is_sold = True
    session.add(book)
    session.commit()
    session.refresh(book)

    return book