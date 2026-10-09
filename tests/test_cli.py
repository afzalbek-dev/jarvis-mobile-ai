"""Tests for Jarvis Command Line Interface."""

from click.testing import CliRunner
from jarvis.cli import cli


def test_cli_status():
    runner = CliRunner()
    result = runner.invoke(cli, ["status"])
    assert result.exit_code == 0
    assert "DEVICE TELEMETRY" in result.output
    assert "Battery:" in result.output


def test_cli_speak():
    runner = CliRunner()
    result = runner.invoke(cli, ["speak", "Testing audio"])
    assert result.exit_code == 0
    assert "Spoken:" in result.output


def test_cli_notify():
    runner = CliRunner()
    result = runner.invoke(cli, ["notify", "Important message", "--title", "Urgent"])
    assert result.exit_code == 0
    assert "Notification sent:" in result.output
    assert "Urgent" in result.output


def test_cli_chat_oneshot():
    runner = CliRunner()
    result = runner.invoke(cli, ["chat", "batareya quvvati"])
    assert result.exit_code == 0
    assert "Jarvis:" in result.output
