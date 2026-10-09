"""Tests for deterministic offline persona engine."""

from jarvis.models.device import BatteryStatus, SystemStatus
from jarvis.brain.offline_brain import OfflineBrain


def test_offline_greetings():
    assert "Janob" in OfflineBrain.get_greeting("uz")
    assert "Джарвис" in OfflineBrain.get_greeting("ru")
    assert "Sir" in OfflineBrain.get_greeting("en")


def test_offline_battery_formatting():
    b = BatteryStatus(percentage=90, health="GOOD", status="CHARGING", temperature=27.0)
    uz_txt = OfflineBrain.format_battery(b, "uz")
    assert "90%" in uz_txt
    assert "quvvatlanmoqda" in uz_txt

    ru_txt = OfflineBrain.format_battery(b, "ru")
    assert "90%" in ru_txt
    assert "заряжается" in ru_txt

    en_txt = OfflineBrain.format_battery(b, "en")
    assert "90%" in en_txt
    assert "charging" in en_txt


def test_offline_system_formatting():
    s = SystemStatus(memory_total_mb=8192, memory_free_mb=4096, storage_free_gb=64.0, uptime_seconds=7200)
    uz_txt = OfflineBrain.format_system(s, "uz")
    assert "8192 MB" in uz_txt
    assert "64.0 GB" in uz_txt

    en_txt = OfflineBrain.format_system(s, "en")
    assert "RAM" in en_txt
    assert "Storage" in en_txt


def test_offline_plan_and_summary():
    plan_uz = OfflineBrain.format_plan("AI Bot", "uz")
    assert "MVP" in plan_uz or "harakatlar rejasi" in plan_uz

    sum_uz = OfflineBrain.format_summary("Python is an interpreted high-level language with dynamic semantics", "uz")
    assert "Qisqa xulosa" in sum_uz
