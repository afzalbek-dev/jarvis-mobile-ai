# 🤖 Jarvis Mobile AI

Android qurilmalar va Termux muhiti uchun ixtisoslashgan shaxsiy sun'iy intellekt yordamchisi (Gemini API + Termux Hardware Bridge + Ovozli sintez + FastAPI Local Gateway).

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Tests](https://img.shields.io/badge/tests-27%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[English](README.en.md) | [Русский](README.ru.md) | [O'zbekcha](README.md)

---

## 🌟 Imkoniyatlar va Arxitektura

Jarvis Mobile AI — Android smartfoni va Termux terminalida bevosita ishlaydigan aqlli yordamchi bo'lib, apparat imkoniyatlarini tabiiy til intellekti bilan birlashtiradi:

- 🔋 **Apparat Telemetriyasi va Batareya Diagnostikasi**: `termux-battery-status` va `/sys/class/power_supply` orqali quvvat foizi, zaryad holati, harorat va sog'lomlik darajasini tabiiy tilda tushuntirib beradi.
- 🔔 **Tizim Bildirishnomalari (Notifications)**: Muhim eslatmalar, taymerlar va voqealarni to'g'ridan-to'g'ri Android bildirishnoma paneliga yuboradi.
- 🗣️ **Ovozli Muloqot va TTS**: `termux-tts-speak` orqali matnlarni baland ovozda o'qib eshittiradi (O'zbek, Rus va Ingliz tillarida).
- 📋 **Bufer (Clipboard) Boshqaruvi**: Telefon clipboardidagi ma'lumotlarni o'qiydi, xulosalaydi yoki yangi matnlarni nusxalaydi.
- 🖥️ **Tizim Monitoringi**: RAM, diskdagi bo'sh joy, CPU yadrolari va qurilmaning uzluksiz ishlash vaqtini tahlil qiladi.
- 🧠 **Ikki Bosqichli Intellekt**:
  - Google Gemini API orqali keng qamrovli savol-javob va vazifalarni rejalashtirish.
  - Gemini kaliti bo'lmaganda yoki offline rejimda ishlaydigan deterministik aqlli Jarvis shaxsiyati (offline persona).
- 🌐 **Lokal FastAPI Gateway**: Android vidjetlari, Tasker, Macrodroid yoki Termux:Widget tugmalari orqali bir bosishda buyruq berish uchun HTTP API (`http://localhost:8080/api/command`).
- 💻 **Interaktiv CLI**: Terminal orqali bir martalik yoki to'liq interaktiv muloqot rejimi (`jarvis chat`).

---

## 🏗️ Arxitektura tuzilishi

```
src/jarvis/
├── __init__.py
├── config.py              # Pydantic v2 sozlamalari va muhit parametrlari
├── cli.py                 # Click CLI (chat, status, speak, notify, serve)
├── models/
│   ├── device.py          # BatteryStatus, SystemStatus, NotificationPayload
│   └── intent.py          # IntentType, JarvisCommand, CommandResult
├── hardware/
│   └── bridge.py          # Android & Termux Hardware Bridge (fallback bilan)
├── brain/
│   ├── core.py            # JarvisBrain (intentlarni tasniflash va marshrutlash)
│   └── offline_brain.py   # Deterministik offline intellekt va tillar
└── api/
    ├── dependencies.py    # FastAPI dependency providers
    ├── routes.py          # /command, /device/battery, /device/notify, /device/speak
    └── app.py             # FastAPI ilova fabrikasi
```

---

## 🚀 O'rnatish va Ishga Tushirish

### 1. Termux yoki Linux talablari
```bash
pkg update && pkg upgrade -y
pkg install python git termux-api -y
```

### 2. O'rnatish
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

### 3. Konfiguratsiya
```bash
cp .env.example .env
```

Parametrlar tavsifi:
```env
JARVIS_ENV=development
JARVIS_LANG=uz                # Asosiy til: uz, en, ru
HOST=0.0.0.0
PORT=8080
GEMINI_API_KEY=               # Ixtiyoriy: kiritilmasa offline intellekt ishlaydi
VOICE_ENABLED=true            # Ovozli sintez
LOW_BATTERY_ALERT_THRESHOLD=20
```

---

## 💻 CLI Buyruqlari

```bash
# Interaktiv suhbat rejimi
jarvis chat

# Bir martalik tezkor buyruq
jarvis chat "Batareya quvvati necha foiz?"
jarvis chat "Tizim holatini ko'rsat"
jarvis chat "Reja: mobil ilova yaratish"

# Telemetriya tekshiruvi
jarvis status

# Ovozli gapirtirish (TTS)
jarvis speak "Janob, barcha tizimlar to'liq quvvatda ishlamoqda" --lang uz

# Android bildirishnomasi yuborish
jarvis notify "Soat 15:00 da muhim uchrashuv" --title "Eslatma"

# Lokal API serverni ishga tushirish
jarvis serve --port 8080
```

---

## 📡 Lokal REST API (Mobile Integratsiyalar)

| Metod | Yo'l | Tavsif |
|---|---|---|
| `GET` | `/health` | Jarvis holati va ovoz holati |
| `POST` | `/api/command` | Tabiiy tildagi buyruqni bajarish |
| `GET` | `/api/device/battery` | Batareya telemetriyasi |
| `GET` | `/api/device/system` | RAM, Disk, CPU va Uptime |
| `POST` | `/api/device/notify` | Android paneliga bildirishnoma yuborish |
| `POST` | `/api/device/speak` | TTS orqali ovoz chiqarish |
| `GET/POST`| `/api/device/clipboard` | Buferni o'qish / o'zgartirish |

### Tasker / Curl orqali buyruq yuborish:
```bash
curl -X POST "http://localhost:8080/api/command" \
  -H "Content-Type: application/json" \
  -d '{"text": "Batareya quvvatini tekshir"}'
```

---

## 🧪 Avtomatlashtirilgan Testlar

Loyiha to'liq Pytest orqali qamrab olingan:

```bash
PYTHONPATH=src pytest -v tests/
```

- `tests/test_config.py` — Sozlamalar va til konfiguratsiyasi
- `tests/test_hardware.py` — Apparat telemetriyasi, bildirishnoma, ovoz, bufer
- `tests/test_brain.py` — Intentlarni aniqlash, tillar va buyruqlarni ijro etish
- `tests/test_offline_persona.py` — 3 tildagi deterministik formatlash
- `tests/test_api.py` — Lokal REST API integratsion testlari
- `tests/test_cli.py` — Click buyruqlar satri interfeysi testlari

---

## 📄 Litsenziya

MIT License © 2026 [Afzalbek](https://github.com/afzalbek-dev).
