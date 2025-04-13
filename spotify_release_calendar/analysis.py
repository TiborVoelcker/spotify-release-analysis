"""Analyze the release dates of a show and print the results."""

import click
import humanize
import pandas as pd

from . import const


def basic_stats(episode_info: pd.DataFrame) -> None:
    """Print basic stats about the releases."""
    total_episodes = episode_info.attrs.get("total_episodes") or len(episode_info)
    if total_episodes == len(episode_info):
        click.echo(f"Total episodes: {total_episodes}")
    else:
        click.echo(
            f"Total episodes: {total_episodes} "
            f"(only retrieved last {len(episode_info)})",
        )

    first_episode_str = humanize.naturaldate(episode_info["release_date"].iloc[0])
    click.echo("First retrieved episode: " + first_episode_str)

    last_episode_str = humanize.naturaldate(episode_info["release_date"].iloc[-1])
    click.echo("Last retrieved episodee: " + last_episode_str)

    duration_str = humanize.precisedelta(episode_info["duration"].mean())
    click.echo("Avg. duration: " + duration_str)

    click.echo("")


def avg_interval(episode_info: pd.DataFrame) -> None:
    """Print the average days between releases."""
    interval_days = episode_info["release_date"].diff().dt.days
    click.echo(f"Avg. interval: {interval_days.mean():.2f} days")

    click.echo("")


def weekday_histogram(episode_info: pd.DataFrame) -> None:
    """Show stats on which weekday new episodes are released."""
    release_dates = episode_info["release_date"]
    weekdays = release_dates.groupby(release_dates.dt.weekday).nunique()

    click.echo("Release days:")
    for day, count in weekdays.sort_index().items():
        day_name = const.WEEKDAYS[day] + ":"
        freq = count / weekdays.sum()
        max_freq = weekdays.max() / weekdays.sum()
        bar = "█" * round(freq / max_freq * const.LINE_LENGTH)

        max_count_len = len(str(weekdays.max()))
        click.echo(
            f" {day_name:{const.MAX_DAY_LENGTH + 1}} "
            f"{bar:{const.LINE_LENGTH}} "
            f"{freq:5.1%} ({count:{max_count_len}})",
        )

    click.echo("")
