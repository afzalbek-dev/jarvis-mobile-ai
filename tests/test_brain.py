"""Tests for Jarvis Brain intent classification and command dispatching."""

import pytest
from jarvis.models.intent import IntentType
from jarvis.brain.core import JarvisBrain


def test_intent_classification(test_brain: JarvisBrain):
    assert test_brain.classify_intent("Batareya quvvati necha foiz?") == IntentType.BATTERY
    assert test_brain.classify_intent("How much battery is left?") == IntentType.BATTERY
    assert test_brain.classify_intent("Сколько процентов заряда батареи?") == IntentType.BATTERY

    assert test_brain.classify_intent("Tizim va RAM holatini tekshir") == IntentType.SYSTEM_INFO
    assert test_brain.classify_intent("Check system telemetry and cpu") == IntentType.SYSTEM_INFO

    assert test_brain.classify_intent("Eslatma: soat 18:00 da yig'ilish") == IntentType.NOTIFY
    assert test_brain.classify_intent("Send notification to phone") == IntentType.NOTIFY

    assert test_brain.classify_intent("Gapir: Xush kelibsiz, Janob") == IntentType.SPEAK
    assert test_brain.classify_intent("Speak aloud welcome") == IntentType.SPEAK

    assert test_brain.classify_intent("Clipboard nusxasini tekshir") == IntentType.CLIPBOARD
    assert test_brain.classify_intent("Reja: mobil ilova yaratish") == IntentType.PLAN
    assert test_brain.classify_intent("Xulosa ber: maqola matni") == IntentType.SUMMARIZE
    assert test_brain.classify_intent("Salom Jarvis, bugun qanaqa yangiliklar bor?") == IntentType.CHAT


def test_language_detection(test_brain: JarvisBrain):
    assert test_brain.detect_language("Salom Janob, qanday yordam kerak?") == "uz"
    assert test_brain.detect_language("Привет, как дела?") == "ru"
    assert test_brain.detect_language("Hello assistant, report status") == "uz"  # defaults to setting


@pytest.mark.asyncio
async def test_process_battery_command(test_brain: JarvisBrain):
    res = await test_brain.process_command("Batareya quvvatini ayt")
    assert res.intent == IntentType.BATTERY
    assert res.action_executed is True
    assert "quvvati" in res.response_text or "battery" in res.response_text.lower()
    assert "percentage" in res.data


@pytest.mark.asyncio
async def test_process_system_command(test_brain: JarvisBrain):
    res = await test_brain.process_command("Tizim holati")
    assert res.intent == IntentType.SYSTEM_INFO
    assert res.action_executed is True
    assert "RAM" in res.response_text
    assert "memory_total_mb" in res.data


@pytest.mark.asyncio
async def test_process_notify_command(test_brain: JarvisBrain):
    res = await test_brain.process_command("Eslatma: uchrashuv")
    assert res.intent == IntentType.NOTIFY
    assert res.action_executed is True
    assert res.data["dispatched"] is True


@pytest.mark.asyncio
async def test_process_speak_command(test_brain: JarvisBrain):
    res = await test_brain.process_command("speak Welcome back Sir")
    assert res.intent == IntentType.SPEAK
    assert res.action_executed is True
    assert "Welcome back Sir" in res.data["speech"]


@pytest.mark.asyncio
async def test_process_plan_command(test_brain: JarvisBrain):
    res = await test_brain.process_command("reja: yangi startap boshlash")
    assert res.intent == IntentType.PLAN
    assert "harakatlar rejasi" in res.response_text or "Roadmap" in res.response_text


@pytest.mark.asyncio
async def test_process_chat_fallback(test_brain: JarvisBrain):
    res = await test_brain.process_command("Salom!")
    assert res.intent == IntentType.CHAT
    assert "Jarvis" in res.response_text
