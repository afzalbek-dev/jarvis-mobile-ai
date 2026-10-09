"""Command-line interface for Jarvis Mobile AI."""

import asyncio
import click
import uvicorn

from jarvis.config import get_settings
from jarvis.hardware.bridge import AndroidBridge
from jarvis.brain.core import JarvisBrain
from jarvis.models.device import NotificationPayload


@click.group()
def cli():
    """Jarvis Mobile AI - Personal Android & Termux Assistant."""
    pass


@cli.command()
@click.argument("query", required=False)
def chat(query: str = None):
    """Chat with Jarvis or execute assistant commands."""
    settings = get_settings()
    bridge = AndroidBridge()
    brain = JarvisBrain(settings, bridge)

    if query:
        res = asyncio.run(brain.process_command(query))
        click.echo(f"\n🤖 Jarvis: {res.response_text}\n")
        return

    click.echo("\n🤖 Jarvis Interactive Terminal (Type 'exit' to quit)")
    click.echo("---------------------------------------------------")
    while True:
        try:
            user_input = click.prompt("You", type=str)
            if user_input.strip().lower() in ("exit", "quit", "q"):
                click.echo("Jarvis: Goodbye, Sir.")
                break
            res = asyncio.run(brain.process_command(user_input))
            click.echo(f"\n🤖 Jarvis: {res.response_text}\n")
        except (KeyboardInterrupt, EOFError):
            click.echo("\nJarvis: Session terminated.")
            break


@cli.command()
def status():
    """Check device battery and hardware telemetry."""
    bridge = AndroidBridge()
    battery = bridge.get_battery()
    sys_stat = bridge.get_system_status()

    click.echo("\n📱 [JARVIS DEVICE TELEMETRY]")
    click.echo(f"• Battery: {battery.percentage}% ({battery.status}, Health: {battery.health}, Temp: {battery.temperature}°C)")
    click.echo(f"• RAM: {sys_stat.memory_free_mb} MB free / {sys_stat.memory_total_mb} MB total")
    click.echo(f"• Storage: {sys_stat.storage_free_gb} GB free")
    click.echo(f"• OS: {sys_stat.os}")
    click.echo(f"• CPU Cores: {sys_stat.cpu_count}\n")


@cli.command()
@click.argument("text")
@click.option("--lang", default="en", help="Speech synthesis language")
def speak(text: str, lang: str):
    """Speak text aloud using Android TTS engine."""
    bridge = AndroidBridge()
    bridge.speak(text, lang)
    click.echo(f"🔊 Spoken: '{text}'")


@cli.command()
@click.argument("content")
@click.option("--title", default="Jarvis Alert", help="Notification title")
def notify(content: str, title: str):
    """Send an Android system notification."""
    bridge = AndroidBridge()
    bridge.send_notification(NotificationPayload(title=title, content=content))
    click.echo(f"🔔 Notification sent: '{title}' - {content}")


@cli.command()
@click.option("--host", default=None, help="Host to bind")
@click.option("--port", default=None, type=int, help="Port to bind")
def serve(host: str = None, port: int = None):
    """Start local Jarvis API server."""
    settings = get_settings()
    h = host or settings.host
    p = port or settings.port
    click.echo(f"🚀 Starting Jarvis Mobile AI Server on http://{h}:{p}")
    uvicorn.run("jarvis.api.app:create_app", factory=True, host=h, port=p)


main = cli

if __name__ == "__main__":
    main()
