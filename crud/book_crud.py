from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from db.database import get_session
from models.book import Book

# 👉 services
from services.book_services import (
    ajout_livre,
    get_livres,
    get_livre,
    update_livre,
    delete_livre
)

router = APIRouter(prefix="/books", tags=["Books"])


# =========================================================
# ➕ CREATE
# =========================================================
@router.post("/", response_model=Book)
async def add_book(
    data: dict,
    session: AsyncSession = Depends(get_session)
):
    return await ajout_livre(session, data)


# =========================================================
# 📚 READ ALL
# =========================================================
@router.get("/", response_model=List[Book])
async def get_all_books(
    session: AsyncSession = Depends(get_session)
):
    return await get_livres(session)


# =========================================================
# 🔍 READ ONE
# =========================================================
@router.get("/{book_id}", response_model=Book)
async def get_one_book(
    book_id: int,
    session: AsyncSession = Depends(get_session)
):
    book = await get_livre(session, book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé")

    return book


# =========================================================
# ✏️ UPDATE
# =========================================================
@router.put("/{book_id}", response_model=Book)
async def update_book(
    book_id: int,
    data: dict,
    session: AsyncSession = Depends(get_session)
):
    book = await update_livre(session, book_id, data)

    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé")

    return book


# =========================================================
# ❌ DELETE
# =========================================================
@router.delete("/{book_id}")
async def delete_book(
    book_id: int,
    session: AsyncSession = Depends(get_session)
):
    book = await delete_livre(session, book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Livre non trouvé")

    return {"message": "Livre supprimé avec succès"}