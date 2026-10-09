# 🤖 Jarvis Mobile AI

Персональный мобильный ИИ-ассистент для Android и Termux с поддержкой Google Gemini, аппаратных интеграций Termux API, синтеза речи и локального шлюза FastAPI.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/tests-27%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[English](README.en.md) | [Русский](README.ru.md) | [O'zbekcha](README.md)

---

## 🌟 Возможности и Архитектура

Jarvis Mobile AI — это персональный ассистент, оптимизированный для работы на Android-устройствах через Termux, объединяющий голосовой интерфейс, диалоговый ИИ и аппаратную автоматизацию смартфона:

- 🔋 **Телеметрия батареи и диагностика**: Опрашивает `termux-battery-status` и `/sys/class/power_supply`, информируя об уровне заряда, температуре и состоянии батареи естественным языком.
- 🔔 **Системные уведомления Android**: Отправляет напоминания и системные алерты прямо в шторку уведомлений Android через `termux-notification`.
- 🗣️ **Синтез речи (TTS)**: Озвучивает ответы голосом с помощью `termux-tts-speak` на русском, узбекском и английском языках.
- 📋 **Управление буфером обмена**: Читает и обновляет данные в буфере обмена смартфона.
- 🖥️ **Мониторинг ресурсов**: Отслеживает доступную оперативную память (RAM), свободное место на накопителе, ядра процессора и аптайм.
- 🧠 **Двухуровневый интеллект**:
  - Облачная модель Google Gemini API для глубокого анализа и ведения диалога.
  - Встроенный детерминированный офлайн-движок личности Jarvis для быстрых ответов без подключения к интернету и API ключей.
- 🌐 **Локальный шлюз FastAPI**: Предоставляет HTTP API (`http://localhost:8080/api/command`) для интеграции с виджетами рабочего стола Android, Tasker, Macrodroid и Termux:Widget.
- 💻 **Интерактивный CLI**: Быстрая консольная утилита с поддержкой разовых команд и режима непрерывного диалога (`jarvis chat`).

---

## 🏗️ Структура Проекта

```
src/jarvis/
├── __init__.py
├── config.py              # Настройки Pydantic v2 и переменные окружения
├── cli.py                 # Интерфейс командной строки Click (chat, status, speak, notify, serve)
├── models/
│   ├── device.py          # Схемы BatteryStatus, SystemStatus, NotificationPayload
│   └── intent.py          # Схемы IntentType, JarvisCommand, CommandResult
├── hardware/
│   └── bridge.py          # Мост к аппаратным возможностям Android и Termux API
├── brain/
│   ├── core.py            # JarvisBrain (распознавание намерений и диспетчеризация)
│   └── offline_brain.py   # Офлайн-движок личности Jarvis на 3 языках
└── api/
    ├── dependencies.py    # Провайдеры зависимостей FastAPI
    ├── routes.py          # Эндпоинты /command, /device/battery, /device/speak
    └── app.py             # Фабрика приложения FastAPI
```

---

## 🚀 Быстрый Старт

### 1. Требования (Android / Termux / Linux)
```bash
pkg update && pkg upgrade -y
pkg install python git termux-api -y
```

### 2. Установка
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

### 3. Настройка окружения
```bash
cp .env.example .env
```

Параметры:
```env
JARVIS_ENV=development
JARVIS_LANG=ru                # Предпочитаемый язык: ru, uz, en
HOST=0.0.0.0
PORT=8080
GEMINI_API_KEY=               # Опционально: без ключа работает офлайн-интеллект
VOICE_ENABLED=true            # Синтез речи
LOW_BATTERY_ALERT_THRESHOLD=20
```

---

## 💻 Использование CLI

```bash
# Интерактивный диалог
jarvis chat

# Быстрая разовая команда
jarvis chat "Сколько процентов заряда батареи?"
jarvis chat "Покажи состояние системы"
jarvis chat "Составь план запуска продукта"

# Просмотр аппаратного статуса
jarvis status

# Озвучивание текста (TTS)
jarvis speak "Сэр, все системы функционируют в штатном режиме." --lang ru

# Отправка системного уведомления
jarvis notify "Совещание через 15 минут" --title "Напоминание"

# Запуск локального API-шлюза
jarvis serve --port 8080
```

---

## 📡 Локальный REST API

| Метод | Путь | Описание |
|---|---|---|
| `GET` | `/health` | Статус сервиса и готовность голосового движка |
| `POST` | `/api/command` | Выполнить команду на естественном языке |
| `GET` | `/api/device/battery` | Телеметрия заряда батареи |
| `GET` | `/api/device/system` | ОЗУ, свободное место, процессор и аптайм |
| `POST` | `/api/device/notify` | Отправить уведомление на телефон |
| `POST` | `/api/device/speak` | Озвучить текст через TTS |
| `GET/POST`| `/api/device/clipboard`| Прочитать или записать в буфер обмена |

---

## 🧪 Тестирование

Автоматизированный набор тестов Pytest:

```bash
PYTHONPATH=src pytest -v tests/
```

- `tests/test_config.py` — Валидация параметров и настроек языка
- `tests/test_hardware.py` — Аппаратные метрики, уведомления, речь, буфер обмена
- `tests/test_brain.py` — Классификация намерений и диспетчеризация команд
- `tests/test_offline_persona.py` — Трехъязычное детерминированное форматирование
- `tests/test_api.py` — Интеграционные тесты локального REST API
- `tests/test_cli.py` — Тестирование интерфейса командной строки

---

## 📄 Лицензия

MIT License © 2026 [Afzalbek](https://github.com/afzalbek-dev).
