from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel

from db.database import engine
from fastapi.middleware.cors import CORSMiddleware

# 👉 importer uniquement les modèles utilisés
from models.book import Book

# 👉 router API (corrigé)
from crud.book_crud import router as book_router


# =========================================================
# LIFESPAN (startup / shutdown)
# =========================================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 🔵 STARTUP
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield

    # 🔵 SHUTDOWN
    await engine.dispose()


# =========================================================
# APP
# =========================================================
app = FastAPI(lifespan=lifespan)


# =========================================================
# CORS CONFIG
# =========================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# ROUTES
# =========================================================
app.include_router(book_router)


# =========================================================
# HOME
# =========================================================
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}