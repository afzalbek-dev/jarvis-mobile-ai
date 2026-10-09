"""Jarvis local API routes for mobile shortcuts, widgets, and webhook automation."""

from typing import Optional
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from jarvis.models.device import BatteryStatus, SystemStatus, NotificationPayload
from jarvis.models.intent import IntentType, CommandResult
from jarvis.brain.core import JarvisBrain
from jarvis.hardware.bridge import AndroidBridge
from jarvis.api.dependencies import get_brain, get_bridge

router = APIRouter(prefix="/api", tags=["Jarvis API"])


class CommandInput(BaseModel):
    text: str
    override_intent: Optional[IntentType] = None


class SpeakInput(BaseModel):
    text: str
    language: Optional[str] = "en"


class ClipboardInput(BaseModel):
    text: str


@router.post("/command", response_model=CommandResult)
async def execute_command(payload: CommandInput, brain: JarvisBrain = Depends(get_brain)):
    """Execute natural language or direct intent command."""
    return await brain.process_command(payload.text, payload.override_intent)


@router.get("/device/battery", response_model=BatteryStatus)
async def get_battery_status(bridge: AndroidBridge = Depends(get_bridge)):
    """Retrieve device battery telemetry."""
    return bridge.get_battery()


@router.get("/device/system", response_model=SystemStatus)
async def get_system_telemetry(bridge: AndroidBridge = Depends(get_bridge)):
    """Retrieve host memory, disk, CPU, and uptime status."""
    return bridge.get_system_status()


@router.post("/device/notify")
async def send_device_notification(payload: NotificationPayload, bridge: AndroidBridge = Depends(get_bridge)):
    """Trigger Android device notification."""
    success = bridge.send_notification(payload)
    return {"status": "dispatched" if success else "failed", "title": payload.title}


@router.post("/device/speak")
async def trigger_voice_synthesis(payload: SpeakInput, bridge: AndroidBridge = Depends(get_bridge)):
    """Trigger Android Text-to-Speech voice synthesis."""
    success = bridge.speak(payload.text, payload.language or "en")
    return {"status": "spoken" if success else "failed", "text": payload.text}


@router.get("/device/clipboard")
async def get_device_clipboard(bridge: AndroidBridge = Depends(get_bridge)):
    """Read device clipboard."""
    return {"clipboard": bridge.get_clipboard()}


@router.post("/device/clipboard")
async def set_device_clipboard(payload: ClipboardInput, bridge: AndroidBridge = Depends(get_bridge)):
    """Set device clipboard."""
    success = bridge.set_clipboard(payload.text)
    return {"status": "updated" if success else "failed"}
