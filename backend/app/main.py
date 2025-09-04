# backend/app/main.py
import uvicorn
from fastapi import FastAPI
from .api import chat, ingest, tools
from .config import settings

app = FastAPI(title="VirtualPortfolio Backend")

app.include_router(chat.router, prefix="/api")
app.include_router(ingest.router, prefix="/api")
app.include_router(tools.router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host=settings.HOST, port=settings.PORT, reload=settings.DEBUG)
