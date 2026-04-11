# mcp/router.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_session
from backend.mcp.tools_book import *

router = APIRouter()

TOOLS = {
    "create_book": tool_create_book,
    "get_books": tool_get_books,
    "get_book": tool_get_book,
    "delete_book": tool_delete_book,
}

@router.post("/mcp")
async def mcp_endpoint(payload: dict, session: AsyncSession = Depends(get_session)):
    method = payload.get("method")
    params = payload.get("params", {})
    request_id = payload.get("id")

    if method not in TOOLS:
        return {
            "jsonrpc": "2.0",
            "error": {"message": f"Unknown method: {method}"},
            "id": request_id
        }

    try:
        result = await TOOLS[method](session, params)

        return {
            "jsonrpc": "2.0",
            "result": result,
            "id": request_id
        }

    except Exception as e:
        return {
            "jsonrpc": "2.0",
            "error": {"message": str(e)},
            "id": request_id
        }