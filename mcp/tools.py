# mcp/tools.py
from crud.book_crud import *
from models.book import Book
from sqlalchemy.ext.asyncio import AsyncSession

async def tool_create_book(session: AsyncSession, params: dict):
    book = Book(**params)
    return await create_book(session, book)

async def tool_get_books(session: AsyncSession, params: dict):
    return await get_books(session)

async def tool_get_book(session: AsyncSession, params: dict):
    return await get_book(session, params["id"])

async def tool_delete_book(session: AsyncSession, params: dict):
    return await delete_book(session, params["id"])