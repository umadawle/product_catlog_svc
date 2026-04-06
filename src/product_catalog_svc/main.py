from contextlib import asynccontextmanager
from fastapi import FastAPI

from .core.config import settings
from .db.session import engine
from .db.models import Base
from .router import product, category


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.include_router(product.router, prefix="/api/v1")
app.include_router(category.router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "service": settings.APP_NAME}
