"""Tests for configuration settings."""

from jarvis.config import Settings, get_settings


def test_settings_defaults():
    s = Settings()
    assert s.app_env in ("development", "production", "testing")
    assert s.port > 0
    assert s.language in ("uz", "en", "ru")
    assert s.low_battery_threshold > 0


def test_custom_settings():
    s = Settings(language="ru", port=9090, voice_enabled=False)
    assert s.language == "ru"
    assert s.port == 9090
    assert s.voice_enabled is False


def test_cached_settings():
    s1 = get_settings()
    s2 = get_settings()
    assert s1 is s2
