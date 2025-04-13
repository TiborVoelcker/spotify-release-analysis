"""Defines the main CLI application."""

import click
import questionary

from spotify_release_calendar.analysis import (
    avg_interval,
    basic_stats,
    weekday_histogram,
)
from spotify_release_calendar.api import get_show_release_dates, search_show


@click.command()
@click.option("--last_n", help="Only consider the last N episodes.", type=int)
@click.argument("query", required=False, nargs=-1)
def cli(last_n: int, query: str) -> None:
    """Analyze the release dates of a Spotify show."""
    query = " ".join(query)

    if not query:
        query = questionary.text("Name of the show:").ask()

    shows = search_show(query)

    show_id = questionary.select(
        "Select the show:",
        choices=shows.to_dict("records"),
        wrap_lines=False,
    ).ask()

    release_dates = get_show_release_dates(show_id, last_n=last_n)

    basic_stats(release_dates)
    avg_interval(release_dates)
    weekday_histogram(release_dates)


if __name__ == "__main__":
    cli()
