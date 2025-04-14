"""Defines the main CLI application."""

import click
import questionary

from spotify_release_calendar.analysis import (
    avg_interval,
    basic_stats,
    weekday_histogram,
)
from spotify_release_calendar.api import get_episode_info, search_show


@click.command()
@click.option("--last_n", help="Only consider the last N episodes.", type=int)
@click.argument("query", required=False, nargs=-1)
def cli(last_n: int, query: str) -> None:
    """Analyze the release dates of a Spotify show.

    [QUERY] is the search query to search for a show.
    """
    query = " ".join(query)

    if not query:
        query = questionary.text("Name of the show:").ask()

    shows = search_show(query)

    show_id = questionary.select(
        "Select the show:",
        choices=shows.to_dict("records"),
        wrap_lines=False,
    ).ask()

    episode_info = get_episode_info(show_id, last_n=last_n)

    basic_stats(episode_info)
    avg_interval(episode_info)
    weekday_histogram(episode_info)


if __name__ == "__main__":
    cli()
