"""Configuration settings for Jarvis Mobile AI."""

import os
from functools import lru_cache
from typing import Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class Settings(BaseModel):
    """Jarvis assistant settings."""

    app_env: str = Field(default_factory=lambda: os.getenv("JARVIS_ENV", "development"))
    language: str = Field(default_factory=lambda: os.getenv("JARVIS_LANG", "uz").lower())
    log_level: str = Field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    host: str = Field(default_factory=lambda: os.getenv("HOST", "0.0.0.0"))
    port: int = Field(default_factory=lambda: int(os.getenv("PORT", "8080")))

    # AI Configuration
    gemini_api_key: Optional[str] = Field(default_factory=lambda: os.getenv("GEMINI_API_KEY") or None)
    gemini_model: str = Field(default_factory=lambda: os.getenv("GEMINI_MODEL", "gemini-2.5-flash"))

    # Automation & Device features
    voice_enabled: bool = Field(
        default_factory=lambda: os.getenv("VOICE_ENABLED", "true").lower() in ("1", "true", "yes")
    )
    low_battery_threshold: int = Field(
        default_factory=lambda: int(os.getenv("LOW_BATTERY_ALERT_THRESHOLD", "20"))
    )
    safe_mode: bool = Field(
        default_factory=lambda: os.getenv("SAFE_MODE", "true").lower() in ("1", "true", "yes")
    )


@lru_cache()
def get_settings() -> Settings:
    """Retrieve cached instance of application settings."""
    return Settings()
