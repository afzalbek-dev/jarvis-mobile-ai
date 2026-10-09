"""Pytest fixtures for Jarvis Mobile AI."""

import pytest
from starlette.testclient import TestClient

from jarvis.config import Settings
from jarvis.hardware.bridge import AndroidBridge
from jarvis.brain.core import JarvisBrain
from jarvis.api.app import create_app


@pytest.fixture
def test_settings() -> Settings:
    return Settings(
        app_env="testing",
        language="uz",
        log_level="DEBUG",
        gemini_api_key=None,  # Offline deterministic engine for testing
        voice_enabled=True,
    )


@pytest.fixture
def test_bridge() -> AndroidBridge:
    return AndroidBridge()


@pytest.fixture
def test_brain(test_settings: Settings, test_bridge: AndroidBridge) -> JarvisBrain:
    return JarvisBrain(test_settings, test_bridge)


@pytest.fixture
def test_app(test_settings: Settings, test_brain: JarvisBrain, test_bridge: AndroidBridge):
    return create_app(test_settings, test_brain, test_bridge)


@pytest.fixture
def client(test_app) -> TestClient:
    with TestClient(test_app) as c:
        yield c
