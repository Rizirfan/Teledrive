from fastapi import FastAPI

from src.routers.health import router as health_router
from src.routers.auth import router as auth_router
from src.routers.profile import router as profile_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="TeleDrive API",
        version="0.1.0",
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
    )

    app.include_router(health_router, prefix="/api", tags=["health"])
    app.include_router(auth_router, prefix="/api/auth", tags=["auth"])
    app.include_router(profile_router, prefix="/api", tags=["profile"])

    return app


app = create_app()

