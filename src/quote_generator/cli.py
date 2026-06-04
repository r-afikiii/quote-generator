import logging
import typer
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from rich import box

from .api import fetch_quote
from .cache import load_cache, save_cache
from .storage import save_favorite, get_favorites, init_db
from .utils import setup_logging

app = typer.Typer()
console = Console()
logger = logging.getLogger(__name__)


def show_header():
    console.print(Rule("[bold magenta]Quote Generator[/bold magenta]"))


def show_quote(quote: dict) -> None:
    content = (
        f"[bold cyan]{quote['content']}[/bold cyan]\n\n"
        f"[dim]— {quote['author']}[/dim]"
    )

    console.print(
        Panel.fit(
            content,
            border_style="bright_blue",
            box=box.ROUNDED,
            padding=(1, 2),
        )
    )


@app.command()
def random():
    show_header()
    quote = fetch_quote()

    if quote:
        show_quote(quote)
        cache = load_cache()
        cache.append(quote)
        save_cache(cache)
        logger.info("Quote saved to cache.")
    else:
        cache = load_cache()
        if cache:
            show_quote(cache[-1])
            logger.info("Displayed quote from cache.")
        else:
            console.print("[yellow]No cache available.[/yellow]")
            logger.warning("No quote available and cache is empty.")


@app.command()
def favorite():
    show_header()
    cache = load_cache()

    if not cache:
        console.print("[yellow]No cache available.[/yellow]")
        logger.warning("Favorite requested but cache is empty.")
        return

    quote = cache[-1]
    save_favorite(quote)
    console.print("[green]Saved to favorites.[/green]")
    logger.info("Quote saved to favorites.")


@app.command(name="list")
def list_favorites(limit: int = 10):
    show_header()
    rows = get_favorites(limit)

    if not rows:
        console.print("[yellow]No favorites yet.[/yellow]")
        return

    table = Table(title="Favorites", box=box.ROUNDED, header_style="bold magenta")
    table.add_column("#", style="dim", width=4)
    table.add_column("Quote", style="cyan")
    table.add_column("Author", style="green", no_wrap=True)

    for i, (content, author) in enumerate(rows, start=1):
        table.add_row(str(i), content, author)

    console.print(table)


def main():
    setup_logging()
    init_db()
    app()


if __name__ == "__main__":
    main()