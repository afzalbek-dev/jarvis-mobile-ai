"""Intent and Command execution models."""

from enum import Enum
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class IntentType(str, Enum):
    BATTERY = "battery"
    SYSTEM_INFO = "system_info"
    NOTIFY = "notify"
    SPEAK = "speak"
    CLIPBOARD = "clipboard"
    PLAN = "plan"
    SUMMARIZE = "summarize"
    CHAT = "chat"


class JarvisCommand(BaseModel):
    raw_text: str = Field(min_length=1)
    intent: IntentType = IntentType.CHAT
    language: str = "uz"
    parameters: Dict[str, Any] = Field(default_factory=dict)


class CommandResult(BaseModel):
    success: bool = True
    intent: IntentType
    response_text: str
    data: Dict[str, Any] = Field(default_factory=dict)
    action_executed: bool = False
