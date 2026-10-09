"""Jarvis Core Brain for intent classification and command dispatching."""

import logging
from typing import Optional
import httpx

from jarvis.config import Settings
from jarvis.models.device import NotificationPayload
from jarvis.models.intent import IntentType, JarvisCommand, CommandResult
from jarvis.hardware.bridge import AndroidBridge
from jarvis.brain.offline_brain import OfflineBrain

logger = logging.getLogger(__name__)


class JarvisBrain:
    """Central intelligent dispatch unit for Jarvis Mobile AI."""

    def __init__(self, settings: Settings, bridge: Optional[AndroidBridge] = None):
        self.settings = settings
        self.bridge = bridge or AndroidBridge()

    def detect_language(self, text: str) -> str:
        """Detect language or fall back to user preference."""
        lower = text.lower()
        # Russian markers
        if any(c in lower for c in "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"):
            return "ru"
        # Uzbek specific markers
        if any(w in lower for w in ["quvvat", "batareya", "tizim", "qanday", "yordam", "salom", "ishla", "reja", "xulosa"]):
            return "uz"
        return self.settings.language

    def classify_intent(self, text: str) -> IntentType:
        """Categorize natural language input into executable actions."""
        lower = text.lower()

        # Battery check
        if any(k in lower for k in ["battery", "quvvat", "batareya", "заряд", "батаре"]):
            return IntentType.BATTERY

        # System telemetry
        if any(k in lower for k in ["system", "tizim", "ram", "xotira", "памят", "систем", "cpu", "uptime"]):
            return IntentType.SYSTEM_INFO

        # Notifications
        if any(k in lower for k in ["notify", "notification", "eslat", "bildir", "напомн", "уведом"]):
            return IntentType.NOTIFY

        # Voice output / TTS
        if any(k in lower for k in ["speak", "tts", "gapir", "ayt", "скажи", "озвуч"]):
            return IntentType.SPEAK

        # Clipboard
        if any(k in lower for k in ["clipboard", "bufer", "nusxa", "буфер"]):
            return IntentType.CLIPBOARD

        # Planning
        if any(k in lower for k in ["plan", "roadmap", "reja", "план"]):
            return IntentType.PLAN

        # Summarization
        if any(k in lower for k in ["summarize", "summary", "xulosa", "qisqa", "резюме", "кратко"]):
            return IntentType.SUMMARIZE

        return IntentType.CHAT

    async def _query_gemini(self, prompt: str, system_prompt: str) -> str:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/{self.settings.gemini_model}:generateContent"
            f"?key={self.settings.gemini_api_key}"
        )
        payload = {
            "contents": [{"parts": [{"text": f"{system_prompt}\n\nUser: {prompt}"}]}],
            "generationConfig": {"temperature": 0.6, "maxOutputTokens": 1000},
        }
        async with httpx.AsyncClient(timeout=25.0) as client:
            resp = await client.post(url, json=payload)
            if resp.status_code == 200:
                data = resp.json()
                return data["candidates"][0]["content"]["parts"][0]["text"].strip()
            raise RuntimeError(f"Gemini API returned {resp.status_code}: {resp.text}")

    async def process_command(
        self, text: str, override_intent: Optional[IntentType] = None
    ) -> CommandResult:
        """Route natural language or structured command to execution handler."""
        lang = self.detect_language(text)
        intent = override_intent or self.classify_intent(text)

        logger.info(f"Processing command '{text[:40]}' with intent {intent.value} in {lang}")

        if intent == IntentType.BATTERY:
            battery = self.bridge.get_battery()
            response_text = OfflineBrain.format_battery(battery, lang)
            return CommandResult(
                intent=intent,
                response_text=response_text,
                data=battery.model_dump(),
                action_executed=True,
            )

        elif intent == IntentType.SYSTEM_INFO:
            sys_stat = self.bridge.get_system_status()
            response_text = OfflineBrain.format_system(sys_stat, lang)
            return CommandResult(
                intent=intent,
                response_text=response_text,
                data=sys_stat.model_dump(),
                action_executed=True,
            )

        elif intent == IntentType.NOTIFY:
            content = text
            self.bridge.send_notification(
                NotificationPayload(title="Jarvis Mobile Assistant", content=content, priority="high")
            )
            msg = (
                f"Janob, bildirishnoma yuborildi: '{content}'"
                if lang == "uz"
                else f"Notification dispatched: '{content}'"
            )
            return CommandResult(
                intent=intent,
                response_text=msg,
                data={"dispatched": True},
                action_executed=True,
            )

        elif intent == IntentType.SPEAK:
            clean_speech = text.replace("speak", "").replace("gapir", "").replace("скажи", "").strip() or "Sir, all systems operational."
            self.bridge.speak(clean_speech, lang)
            return CommandResult(
                intent=intent,
                response_text=f"Spoke aloud: '{clean_speech}'",
                data={"speech": clean_speech},
                action_executed=True,
            )

        elif intent == IntentType.CLIPBOARD:
            curr = self.bridge.get_clipboard()
            res_msg = f"Clipboard content: '{curr}'" if curr else "Clipboard is currently empty."
            return CommandResult(
                intent=intent,
                response_text=res_msg,
                data={"clipboard": curr},
                action_executed=True,
            )

        elif intent == IntentType.PLAN:
            goal = text.replace("reja", "").replace("plan", "").replace("план", "").strip() or text
            plan_text = OfflineBrain.format_plan(goal, lang)
            return CommandResult(
                intent=intent,
                response_text=plan_text,
                data={"goal": goal},
                action_executed=False,
            )

        elif intent == IntentType.SUMMARIZE:
            summary_text = OfflineBrain.format_summary(text, lang)
            return CommandResult(
                intent=intent,
                response_text=summary_text,
                data={},
                action_executed=False,
            )

        # Conversational Chat
        if self.settings.gemini_api_key:
            try:
                sys_prompt = (
                    "You are Jarvis, an elite, polite, highly capable AI assistant on an Android mobile device. "
                    "Respond concisely, smartly, and address the user politely as Sir / Janob."
                )
                answer = await self._query_gemini(text, sys_prompt)
                return CommandResult(
                    intent=intent,
                    response_text=answer,
                    data={"model": self.settings.gemini_model},
                    action_executed=False,
                )
            except Exception as e:
                logger.warning(f"Gemini API chat error ({e}), reverting to offline response.")

        # Offline fallback chat
        answer = OfflineBrain.get_greeting(lang)
        return CommandResult(
            intent=intent,
            response_text=answer,
            data={"engine": "deterministic-offline"},
            action_executed=False,
        )
