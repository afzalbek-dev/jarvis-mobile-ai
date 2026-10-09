"""Tests for Android and Termux hardware bridge."""

from jarvis.hardware.bridge import AndroidBridge
from jarvis.models.device import NotificationPayload


def test_battery_telemetry():
    bridge = AndroidBridge()
    battery = bridge.get_battery()
    assert 0 <= battery.percentage <= 100
    assert battery.health != ""
    assert battery.status != ""
    assert battery.temperature > 0


def test_system_telemetry():
    bridge = AndroidBridge()
    sys_stat = bridge.get_system_status()
    assert sys_stat.cpu_count >= 1
    assert sys_stat.memory_total_mb > 0
    assert sys_stat.memory_free_mb >= 0
    assert sys_stat.storage_free_gb >= 0
    assert sys_stat.uptime_seconds >= 0


def test_notifications():
    bridge = AndroidBridge()
    payload = NotificationPayload(title="Test Alert", content="Verification notification")
    res = bridge.send_notification(payload)
    assert res is True


def test_speech_synthesis():
    bridge = AndroidBridge()
    res = bridge.speak("Hello, Sir. Jarvis is online.")
    assert res is True


def test_clipboard_operations():
    bridge = AndroidBridge()
    sample = "Secret Token 12345"
    bridge.set_clipboard(sample)
    assert bridge.get_clipboard() == sample
