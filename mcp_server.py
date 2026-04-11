from fastmcp import FastMCP

mcp_server = FastMCP("Library MCP Server")

import mcp_app.tools_book as tools_books
tools_books.register_tools(mcp_server)

if __name__ == "__main__":
    mcp_server.run(
        transport="http",          # ← "http" au lieu de "streamable-http" en v3
        host="127.0.0.1",
        port=8002,
        path="/mcp"
    )