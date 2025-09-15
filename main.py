# main.py
import typer
from pathlib import Path
from typing import List
from typer import BadParameter
from dotenv import load_dotenv
load_dotenv()

from src.providers import get_provider, list_providers
from src.csv_writer import write_csv, write_xlsx

app = typer.Typer(help="API → CSV/Excel exporter")


def _ensure_provider(name: str) -> None:
    names: List[str] = list_providers()
    if name not in names:
        raise BadParameter(f"Unknown provider: {name}. Available: {', '.join(names)}")


@app.command(help="Fetch data from a provider and export to CSV/Excel.")
def fetch(
        provider: str = typer.Option(..., help="Provider name (e.g. open_meteo, coingecko)"),
        out: str = typer.Option("data/output.csv", help="Output path (.csv or .xlsx)"),
        xlsx: bool = typer.Option(False, help="Write Excel (.xlsx) instead of CSV"),
):
    _ensure_provider(provider)
    p = get_provider(provider)
    rows = p.fetch()
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    if xlsx or out.lower().endswith(".xlsx"):
        write_xlsx(rows, out)
    else:
        write_csv(rows, out)
    typer.echo(f"Saved {out} (rows={len(rows)})")


@app.command(help="List available providers.")
def providers():
    typer.echo(", ".join(list_providers()))


if __name__ == "__main__":
    app()
