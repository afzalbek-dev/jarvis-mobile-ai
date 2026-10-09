"""Deterministic Jarvis persona offline intelligence engine."""

from typing import Dict
from jarvis.models.device import BatteryStatus, SystemStatus


class OfflineBrain:
    """Provides instant, localized natural language responses for Jarvis."""

    @staticmethod
    def get_greeting(lang: str) -> str:
        if lang == "uz":
            return "Salom, Janob! Men Jarvis — sizning shaxsiy AI yordamchingizman. Qanday yordam bera olaman?"
        elif lang == "ru":
            return "Здравствуйте, сэр! Я Джарвис — ваш персональный ИИ-ассистент. Чем могу помочь?"
        return "Hello, Sir! I am Jarvis, your personal AI assistant. How may I assist you today?"

    @staticmethod
    def format_battery(b: BatteryStatus, lang: str) -> str:
        if lang == "uz":
            status_uz = "quvvatlanmoqda" if "CHARGING" in b.status else "sarflanmoqda"
            return (
                f"🔋 Janob, qurilma quvvati: {b.percentage}%. "
                f"Holati: {status_uz}. Harorat: {b.temperature}°C. Salomatlik: {b.health}."
            )
        elif lang == "ru":
            status_ru = "заряжается" if "CHARGING" in b.status else "разряжается"
            return (
                f"🔋 Сэр, уровень заряда батареи: {b.percentage}%. "
                f"Статус: {status_ru}. Температура: {b.temperature}°C. Состояние: {b.health}."
            )
        return (
            f"🔋 Sir, battery level is at {b.percentage}%. "
            f"Status: {b.status.lower()}. Temperature: {b.temperature}°C. Health: {b.health}."
        )

    @staticmethod
    def format_system(s: SystemStatus, lang: str) -> str:
        uptime_m = s.uptime_seconds // 60
        if lang == "uz":
            return (
                f"🖥️ Tizim diagnostikasi:\n"
                f"• OS: {s.os}\n"
                f"• RAM: {s.memory_free_mb} MB bo'sh / {s.memory_total_mb} MB jami\n"
                f"• Disk: {s.storage_free_gb} GB bo'sh joy\n"
                f"• CPU yadrolari: {s.cpu_count} ta\n"
                f"• Ishlash vaqti: {uptime_m} daqiqa"
            )
        elif lang == "ru":
            return (
                f"🖥️ Системная диагностика:\n"
                f"• ОС: {s.os}\n"
                f"• Память: {s.memory_free_mb} МБ свободно из {s.memory_total_mb} МБ\n"
                f"• Накопитель: {s.storage_free_gb} ГБ доступно\n"
                f"• Ядер CPU: {s.cpu_count}\n"
                f"• Время работы: {uptime_m} мин"
            )
        return (
            f"🖥️ System Diagnostics:\n"
            f"• OS: {s.os}\n"
            f"• RAM: {s.memory_free_mb} MB free of {s.memory_total_mb} MB\n"
            f"• Storage: {s.storage_free_gb} GB available\n"
            f"• CPU cores: {s.cpu_count}\n"
            f"• Uptime: {uptime_m} minutes"
        )

    @staticmethod
    def format_plan(goal: str, lang: str) -> str:
        if lang == "uz":
            return (
                f"📋 '{goal}' bo'yicha tuzilgan harakatlar rejasi:\n"
                f"1. Asosiy maqsad va resurslarni aniqlash\n"
                f"2. Birinchi minimal ishchi versiyani (MVP) amalga oshirish\n"
                f"3. Xatoliklar va sifatni avtomatlashtirilgan testlar bilan tekshirish\n"
                f"4. Natijani yakunlash va production muhitiga chiqarish"
            )
        elif lang == "ru":
            return (
                f"📋 План действий для '{goal}':\n"
                f"1. Определение ключевых требований и ресурсов\n"
                f"2. Реализация базовой рабочей версии (MVP)\n"
                f"3. Проверка надежности и запуск автотестов\n"
                f"4. Финализация и развертывание в продакшн"
            )
        return (
            f"📋 Strategic Roadmap for '{goal}':\n"
            f"1. Define core requirements and resource boundaries\n"
            f"2. Implement baseline functional MVP\n"
            f"3. Verify edge cases and run automated test suites\n"
            f"4. Finalize deliverable and deploy to production"
        )

    @staticmethod
    def format_summary(text: str, lang: str) -> str:
        words = text.split()
        sample = " ".join(words[:15]) + ("..." if len(words) > 15 else "")
        if lang == "uz":
            return f"📑 Qisqa xulosa: '{sample}'\n• Asosiy mazmun: Mazkur matn amaliy tavsiyalar va xulosalarni o'z ichiga oladi."
        elif lang == "ru":
            return f"📑 Краткое резюме: '{sample}'\n• Главная суть: Текст содержит ключевые практические рекомендации."
        return f"📑 Summary: '{sample}'\n• Key Takeaway: The passage provides structured actionable guidance."
