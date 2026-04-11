import httpx

BASE_URL = "http://127.0.0.1:8000/books"


def register_tools(mcp):
    # =========================================================
    # ➕ CREATE
    # =========================================================
    @mcp.tool()
    async def create_book(data: dict):
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{BASE_URL}/", json=data)
            return response.json()

    # =========================================================
    # 📚 READ ALL
    # =========================================================
    @mcp.tool()
    async def get_books():
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}/")
            return response.json()

    # =========================================================
    # 🔍 READ ONE
    # =========================================================
    @mcp.tool()
    async def get_book_by_id(book_id: int):
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}/{book_id}")
            return response.json()

    # =========================================================
    # ✏️ UPDATE
    # =========================================================
    @mcp.tool()
    async def update_book_by_id(book_id: int, data: dict):
        async with httpx.AsyncClient() as client:
            response = await client.put(f"{BASE_URL}/{book_id}", json=data)
            return response.json()

    # =========================================================
    # ❌ DELETE
    # =========================================================
    @mcp.tool()
    async def delete_book_by_id(book_id: int):
        async with httpx.AsyncClient() as client:
            response = await client.delete(f"{BASE_URL}/{book_id}")
            return response.json()