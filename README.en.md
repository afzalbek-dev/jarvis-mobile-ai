# 🤖 Jarvis Mobile AI

Android & Termux Personal AI Assistant combining Google Gemini intelligence, hardware automation bridges, voice synthesis, and local FastAPI automation gateway.

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/tests-27%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[English](README.en.md) | [Русский](README.ru.md) | [O'zbekcha](README.md)

---

## 🌟 Features & Architecture

Jarvis Mobile AI is a production-grade personal assistant designed to run directly on Android devices via Termux, bridging device hardware with conversational AI:

- 🔋 **Battery Telemetry & Health Diagnostics**: Queries `termux-battery-status` and `/sys/class/power_supply` to report percentage, health, charging state, and temperature in natural language.
- 🔔 **Android System Notifications**: Pushes native alerts and reminders directly to the Android notification shade via `termux-notification`.
- 🗣️ **Voice Interaction & Text-to-Speech (TTS)**: Reads answers aloud using `termux-tts-speak` in English, Uzbek, and Russian.
- 📋 **Clipboard Operations**: Reads, inspects, and modifies system clipboard content programmatically.
- 🖥️ **Host Telemetry**: Real-time monitoring of available RAM, disk capacity, CPU count, and uptime.
- 🧠 **Dual-Engine Intelligence**:
  - Cloud reasoning via Google Gemini API for complex planning and conversational depth.
  - Built-in deterministic offline persona engine delivering responsive localized answers without internet connectivity or API keys.
- 🌐 **Local Automation Gateway (FastAPI)**: Exposes a lightweight local HTTP API (`http://localhost:8080/api/command`) for integration with Android widgets, Tasker, Macrodroid, or Termux:Widget shortcuts.
- 💻 **Interactive CLI**: Fast command-line interface supporting one-shot queries and continuous multi-turn interactive conversation (`jarvis chat`).

---

## 🏗️ Project Architecture

```
src/jarvis/
├── __init__.py
├── config.py              # Pydantic v2 configuration & environment defaults
├── cli.py                 # Click CLI (chat, status, speak, notify, serve)
├── models/
│   ├── device.py          # BatteryStatus, SystemStatus, NotificationPayload
│   └── intent.py          # IntentType, JarvisCommand, CommandResult
├── hardware/
│   └── bridge.py          # Android & Termux Hardware Bridge with headless fallback
├── brain/
│   ├── core.py            # JarvisBrain (intent classification & dispatching)
│   └── offline_brain.py   # Localized deterministic persona engine
└── api/
    ├── dependencies.py    # FastAPI dependency injection
    ├── routes.py          # REST endpoints (/command, /device/battery, /device/speak)
    └── app.py             # FastAPI application factory
```

---

## 🚀 Quick Start

### 1. Requirements (Android / Termux / Linux)
```bash
pkg update && pkg upgrade -y
pkg install python git termux-api -y
```

### 2. Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

### 3. Configuration
```bash
cp .env.example .env
```

Configuration variables:
```env
JARVIS_ENV=development
JARVIS_LANG=en                # Preferred language: en, uz, ru
HOST=0.0.0.0
PORT=8080
GEMINI_API_KEY=               # Optional: Uses offline deterministic intelligence if omitted
VOICE_ENABLED=true            # Voice synthesis
LOW_BATTERY_ALERT_THRESHOLD=20
```

---

## 💻 CLI Usage

```bash
# Interactive conversation session
jarvis chat

# One-shot command execution
jarvis chat "Check battery level"
jarvis chat "Show system telemetry"
jarvis chat "Plan: launch mobile app"

# Device status overview
jarvis status

# Voice synthesis (TTS)
jarvis speak "Sir, all systems operational." --lang en

# Push Android notification
jarvis notify "Meeting scheduled in 10 minutes" --title "Calendar"

# Launch local API gateway
jarvis serve --port 8080
```

---

## 📡 Local REST API

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Service health status and voice readiness |
| `POST` | `/api/command` | Execute natural language or structured command |
| `GET` | `/api/device/battery` | Retrieve battery telemetry |
| `GET` | `/api/device/system` | Inspect RAM, disk, CPU, and uptime |
| `POST` | `/api/device/notify` | Dispatch Android system notification |
| `POST` | `/api/device/speak` | Synthesize speech aloud |
| `GET/POST`| `/api/device/clipboard`| Read or update device clipboard |

### Example Curl Request:
```bash
curl -X POST "http://localhost:8080/api/command" \
  -H "Content-Type: application/json" \
  -d '{"text": "How much battery is remaining?"}'
```

---

## 🧪 Testing

The platform features an automated test suite powered by Pytest:

```bash
PYTHONPATH=src pytest -v tests/
```

Test coverage includes:
- `tests/test_config.py` — Settings validation & language preferences
- `tests/test_hardware.py` — Battery, system status, notifications, TTS, clipboard
- `tests/test_brain.py` — Intent classification, language detection, execution dispatching
- `tests/test_offline_persona.py` — Trilingual deterministic formatting
- `tests/test_api.py` — Local FastAPI REST API contract
- `tests/test_cli.py` — Command-line interface execution

---

## 📄 License

MIT License © 2026 [Afzalbek](https://github.com/afzalbek-dev).
