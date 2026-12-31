from importlib.metadata import version
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from app.config import Settings


class Health(BaseModel):
    status: Literal["ok"] = "ok"
    version: str


def create_app(settings: Settings) -> FastAPI:
    docs_enabled = settings.app_env != "production"
    app = FastAPI(
        title="AI Assistant Demo API",
        version=version("assistant-demo-api"),
        docs_url="/api/docs" if docs_enabled else None,
        redoc_url=None,
        openapi_url="/api/openapi.json" if docs_enabled else None,
        swagger_ui_oauth2_redirect_url=None,
    )

    @app.get("/api/health")
    def health() -> Health:
        return Health(version=app.version)

    return app


app = create_app(Settings())
