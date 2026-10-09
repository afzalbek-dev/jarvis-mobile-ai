"""Integration tests for Jarvis FastAPI gateway."""

from starlette.testclient import TestClient


def test_health_and_root(client: TestClient):
    r_root = client.get("/")
    assert r_root.status_code == 200
    assert r_root.json()["name"] == "Jarvis Mobile AI"
    assert r_root.json()["status"] == "online"

    r_health = client.get("/health")
    assert r_health.status_code == 200
    assert r_health.json()["status"] == "healthy"


def test_api_command(client: TestClient):
    # Natural language battery command
    r = client.post("/api/command", json={"text": "Quvvat darajasi qancha?"})
    assert r.status_code == 200
    data = r.json()
    assert data["intent"] == "battery"
    assert data["action_executed"] is True
    assert "quvvati" in data["response_text"] or "battery" in data["response_text"].lower()

    # Chat greeting
    r_chat = client.post("/api/command", json={"text": "Salom Jarvis"})
    assert r_chat.status_code == 200
    assert r_chat.json()["intent"] == "chat"


def test_api_device_endpoints(client: TestClient):
    # Battery
    r_bat = client.get("/api/device/battery")
    assert r_bat.status_code == 200
    assert 0 <= r_bat.json()["percentage"] <= 100

    # System
    r_sys = client.get("/api/device/system")
    assert r_sys.status_code == 200
    assert r_sys.json()["cpu_count"] > 0

    # Notification
    r_notif = client.post("/api/device/notify", json={"title": "Test Alert", "content": "Hello via API"})
    assert r_notif.status_code == 200
    assert r_notif.json()["status"] == "dispatched"

    # Speak
    r_spk = client.post("/api/device/speak", json={"text": "System operational", "language": "en"})
    assert r_spk.status_code == 200
    assert r_spk.json()["status"] == "spoken"

    # Clipboard set & get
    r_set = client.post("/api/device/clipboard", json={"text": "New clipboard value"})
    assert r_set.status_code == 200
    r_get = client.get("/api/device/clipboard")
    assert r_get.status_code == 200
    assert r_get.json()["clipboard"] == "New clipboard value"
