from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.book import Book


# ➕ CREATE
async def ajout_livre(session: AsyncSession, data: dict):
    book = Book.model_validate(data)

    session.add(book)
    await session.commit()
    await session.refresh(book)

    return book


# 📚 READ ALL
async def get_livres(session: AsyncSession):
    result = await session.execute(select(Book))
    return result.scalars().all()


# 🔍 READ ONE
async def get_livre(session: AsyncSession, book_id: int):
    result = await session.execute(
        select(Book).where(Book.id == book_id)
    )
    return result.scalars().first()


# ✏️ UPDATE
async def update_livre(session: AsyncSession, book_id: int, data: dict):
    book = await get_livre(session, book_id)

    if not book:
        return None

    update_data = data

    for key, value in update_data.items():
        setattr(book, key, value)

    session.add(book)
    await session.commit()
    await session.refresh(book)

    return book


# ❌ DELETE
async def delete_livre(session: AsyncSession, book_id: int):
    book = await get_livre(session, book_id)

    if not book:
        return None

    await session.delete(book)
    await session.commit()

    return book