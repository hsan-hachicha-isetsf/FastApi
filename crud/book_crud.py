# crud/book_crud.py
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.book import Book

async def create_book(session: AsyncSession, book: Book):
    session.add(book)
    await session.commit()
    await session.refresh(book)
    return book

async def get_books(session: AsyncSession):
    result = await session.exec(select(Book))
    return result.all()

async def get_book(session: AsyncSession, book_id: int):
    result = await session.exec(select(Book).where(Book.id == book_id))
    return result.first()

async def delete_book(session: AsyncSession, book_id: int):
    result = await session.exec(select(Book).where(Book.id == book_id))
    book = result.first()

    if not book:
        return None

    await session.delete(book)
    await session.commit()
    return book