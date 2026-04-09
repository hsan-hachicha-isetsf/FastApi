from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlmodel import SQLModel

DATABASE_URL = "postgresql+asyncpg://postgres:mongodb2030@127.0.0.1:5432/mybooks"

# Engine async
engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

# Nouveau session maker (SQLAlchemy 2.x)
async_session = async_sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession
)

# Dépendance FastAPI
async def get_session():
    async with async_session() as session:
        yield session
