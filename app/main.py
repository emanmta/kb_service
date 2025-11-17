from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
from app.server.logging import LoggingMiddleware
from app.api.v1.routers.memory import router as memory_router
# from app.api.v1.routers.mcp import router as mcp_router

app = FastAPI(
    title="Central Memory API and MCP Server",
    description="API for Memory Management of LLMs and Users Alike.",
)
app.add_middleware(LoggingMiddleware)
app.include_router(memory_router, prefix="/api")
# app.include_router(mcp_router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Service is running!"}


mcp = FastApiMCP(
    app,
)

mcp.mount_http()
mcp.mount_sse()
