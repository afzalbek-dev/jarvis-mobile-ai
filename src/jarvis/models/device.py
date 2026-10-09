"""Hardware and System Status models."""

from typing import Optional
from pydantic import BaseModel, Field


class BatteryStatus(BaseModel):
    percentage: int = Field(ge=0, le=100)
    health: str = "GOOD"
    plugged: str = "UNPLUGGED"
    status: str = "DISCHARGING"
    temperature: float = 28.5
    current_ma: Optional[int] = 0


class SystemStatus(BaseModel):
    os: str = "Linux / Android"
    hostname: str = "localhost"
    cpu_count: int = 4
    memory_total_mb: int = 4096
    memory_free_mb: int = 2048
    storage_free_gb: float = 32.0
    uptime_seconds: int = 3600


class NotificationPayload(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1, max_length=500)
    priority: str = "default"  # default, high, max
