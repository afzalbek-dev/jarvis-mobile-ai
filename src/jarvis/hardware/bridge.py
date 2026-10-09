"""Android and Termux hardware bridge with safe headless fallback."""

import json
import logging
import os
import shutil
import socket
import subprocess
from typing import Optional

from jarvis.models.device import BatteryStatus, SystemStatus, NotificationPayload

logger = logging.getLogger(__name__)


class AndroidBridge:
    """Interface connecting Jarvis to Android device capabilities and Termux API."""

    def __init__(self):
        self._clipboard_buffer = ""

    def _command_exists(self, cmd: str) -> bool:
        """Check if a system or Termux binary exists in PATH."""
        return shutil.which(cmd) is not None

    def get_battery(self) -> BatteryStatus:
        """Retrieve real or fallback battery telemetry."""
        if self._command_exists("termux-battery-status"):
            try:
                res = subprocess.run(
                    ["termux-battery-status"],
                    capture_output=True,
                    text=True,
                    timeout=3,
                )
                if res.returncode == 0:
                    data = json.loads(res.stdout)
                    return BatteryStatus(
                        percentage=int(data.get("percentage", 85)),
                        health=str(data.get("health", "GOOD")),
                        plugged=str(data.get("plugged", "UNPLUGGED")),
                        status=str(data.get("status", "DISCHARGING")),
                        temperature=float(data.get("temperature", 28.5)),
                        current_ma=int(data.get("current", 0)),
                    )
            except Exception as e:
                logger.warning(f"termux-battery-status error ({e}), reading system fallback.")

        # Check /sys/class/power_supply
        try:
            capacity_path = "/sys/class/power_supply/battery/capacity"
            if os.path.exists(capacity_path):
                with open(capacity_path, "r") as f:
                    pct = int(f.read().strip())
                return BatteryStatus(percentage=pct, health="GOOD", status="DISCHARGING")
        except Exception:
            pass

        # Headless container default
        return BatteryStatus(percentage=82, health="GOOD", plugged="UNPLUGGED", status="DISCHARGING", temperature=29.0)

    def send_notification(self, payload: NotificationPayload) -> bool:
        """Dispatch system notification via Termux API or system log."""
        if self._command_exists("termux-notification"):
            try:
                cmd = ["termux-notification", "--title", payload.title, "--content", payload.content]
                if payload.priority == "high":
                    cmd.extend(["--priority", "high"])
                subprocess.run(cmd, timeout=3)
                logger.info(f"Dispatched Termux notification: {payload.title}")
                return True
            except Exception as e:
                logger.warning(f"termux-notification failed ({e})")

        logger.info(f"[SIMULATED NOTIFICATION] '{payload.title}': {payload.content}")
        return True

    def speak(self, text: str, language: str = "en") -> bool:
        """Synthesize voice output via Termux TTS or system log."""
        if self._command_exists("termux-tts-speak"):
            try:
                subprocess.run(["termux-tts-speak", text], timeout=10)
                logger.info(f"Synthesized TTS output: '{text[:40]}...'")
                return True
            except Exception as e:
                logger.warning(f"termux-tts-speak failed ({e})")

        logger.info(f"[VOICE SYNTHESIS] Jarvis spoke: '{text}'")
        return True

    def get_clipboard(self) -> str:
        """Read clipboard content."""
        if self._command_exists("termux-clipboard-get"):
            try:
                res = subprocess.run(["termux-clipboard-get"], capture_output=True, text=True, timeout=3)
                if res.returncode == 0:
                    return res.stdout.strip()
            except Exception as e:
                logger.warning(f"termux-clipboard-get failed ({e})")

        return self._clipboard_buffer

    def set_clipboard(self, text: str) -> bool:
        """Write content to clipboard."""
        self._clipboard_buffer = text
        if self._command_exists("termux-clipboard-set"):
            try:
                subprocess.run(["termux-clipboard-set", text], timeout=3)
                logger.info("Updated device clipboard via Termux")
                return True
            except Exception as e:
                logger.warning(f"termux-clipboard-set failed ({e})")

        return True

    def get_system_status(self) -> SystemStatus:
        """Gather host device telemetry (CPU, RAM, Disk, Uptime)."""
        hostname = socket.gethostname()
        cpus = os.cpu_count() or 4

        # Memory calculation via /proc/meminfo
        total_mem = 4096
        free_mem = 2048
        try:
            if os.path.exists("/proc/meminfo"):
                mem = {}
                with open("/proc/meminfo", "r") as f:
                    for line in f:
                        parts = line.split(":")
                        if len(parts) == 2:
                            mem[parts[0].strip()] = parts[1].strip()
                if "MemTotal" in mem:
                    total_mem = int(mem["MemTotal"].split()[0]) // 1024
                if "MemAvailable" in mem:
                    free_mem = int(mem["MemAvailable"].split()[0]) // 1024
        except Exception:
            pass

        # Storage
        free_gb = 32.0
        try:
            usage = shutil.disk_usage("/")
            free_gb = round(usage.free / (1024**3), 2)
        except Exception:
            pass

        # Uptime
        uptime = 3600
        try:
            if os.path.exists("/proc/uptime"):
                with open("/proc/uptime", "r") as f:
                    uptime = int(float(f.read().split()[0]))
        except Exception:
            pass

        return SystemStatus(
            os="Linux / Android (Termux Runtime)",
            hostname=hostname,
            cpu_count=cpus,
            memory_total_mb=total_mem,
            memory_free_mb=free_mem,
            storage_free_gb=free_gb,
            uptime_seconds=uptime,
        )
