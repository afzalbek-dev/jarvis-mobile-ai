"""FastAPI application factory for Jarvis Mobile AI."""

from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from jarvis.config import Settings, get_settings
from jarvis.hardware.bridge import AndroidBridge
from jarvis.brain.core import JarvisBrain
from jarvis.api.routes import router


def create_app(
    settings: Optional[Settings] = None,
    brain: Optional[JarvisBrain] = None,
    bridge: Optional[AndroidBridge] = None,
) -> FastAPI:
    """Create and configure FastAPI application."""
    app_settings = settings or get_settings()
    app_bridge = bridge or AndroidBridge()
    app_brain = brain or JarvisBrain(app_settings, app_bridge)

    app = FastAPI(
        title="Jarvis Mobile AI API",
        description="Local Android & Termux Automation Gateway and Voice Assistant",
        version="1.0.0",
    )

    # State injection
    app.state.settings = app_settings
    app.state.bridge = app_bridge
    app.state.brain = app_brain

    # Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router)

    @app.get("/", tags=["Health"])
    async def root():
        return {
            "name": "Jarvis Mobile AI",
            "version": "1.0.0",
            "status": "online",
            "language": app_settings.language,
        }

    @app.get("/health", tags=["Health"])
    async def health_check():
        return {"status": "healthy", "voice_enabled": app_settings.voice_enabled}

    return app
