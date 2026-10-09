"""FastAPI dependencies for Jarvis Mobile AI."""

from fastapi import Request
from jarvis.brain.core import JarvisBrain
from jarvis.hardware.bridge import AndroidBridge


def get_brain(request: Request) -> JarvisBrain:
    return request.app.state.brain


def get_bridge(request: Request) -> AndroidBridge:
    return request.app.state.bridge
