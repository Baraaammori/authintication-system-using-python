from contextlib import asynccontextmanager

from fastapi import FastAPI

from db import Base, engine
from models import User  # noqa: F401
from routes.auth import router as auth_router
from routes.stats import router as stats_router
from routes.users import router as users_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    # Creates tables on startup for quick bootstrap in local/dev environments.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="FastAPI Authentication System",
    version="1.0.0",
    description="Production-ready authentication system with JWT, RBAC, and user statistics.",
    lifespan=lifespan,
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(stats_router)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
