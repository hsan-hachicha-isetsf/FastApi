from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlmodel import SQLModel
from db.database import engine
from models import *
from mcp.router import router as mcp_router

# 🔴 lifespan remplace on_event
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 🔵 startup
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield

    # 🔵 shutdown (optionnel)
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(mcp_router)

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}