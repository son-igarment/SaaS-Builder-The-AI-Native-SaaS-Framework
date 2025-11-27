"""
Phạm Lê Ngọc Sơn CLI - Generate full-stack applications with AI.
"""
import typer
from rich import print
from rich.console import Console
from rich.panel import Panel

from gocodeo_cli.commands import build

# CLI metadata
APP_DISPLAY_NAME = "Phạm Lê Ngọc Sơn"
CLI_COMMAND = "phamlengocson"
CLI_VERSION = "0.8"

# Initialize Typer app
app = typer.Typer(
    name=CLI_COMMAND,
    help="AI-powered CLI by Phạm Lê Ngọc Sơn for generating full-stack applications",
    add_completion=False,
)

# Create console for rich output
console = Console()

def version_callback(value: bool):
    """Print version information."""
    if value:
        print(Panel.fit(
            f"[bold blue]{APP_DISPLAY_NAME}[/bold blue] [yellow]v{CLI_VERSION}[/yellow]",
            title="Version",
            border_style="blue",
        ))
        raise typer.Exit()

@app.callback()
def main(
    version: bool = typer.Option(
        None,
        "--version",
        "-v",
        help="Show version information.",
        callback=version_callback,
        is_eager=True,
    ),
):
    """
    Phạm Lê Ngọc Sơn CLI - Generate full-stack applications with AI.
    """
    pass

app.command()(build.init)

if __name__ == "__main__":
    app()
