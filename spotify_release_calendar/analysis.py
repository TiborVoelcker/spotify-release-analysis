"""Analyze the release dates of a show and print the results."""

import click
import pandas as pd

from . import const


def basic_stats(release_dates: pd.Series) -> None:
    """Print basic stats about the releases."""
    total_episodes = release_dates.attrs.get("total_episodes") or len(release_dates)
    if total_episodes == len(release_dates):
        click.echo(f"Total episodes: {total_episodes}")
    else:
        click.echo(
            f"Total episodes: {total_episodes} "
            f"(only retrieved last {len(release_dates)})",
        )

    click.echo(f"First retrieved episode:  {release_dates.iloc[0]:%x}")
    click.echo(f"Last retrieved episodee:  {release_dates.iloc[-1]:%x}")

    click.echo("")


def avg_interval(release_dates: pd.Series) -> None:
    """Print the average days between releases."""
    interval_days = release_dates.diff().dt.days
    click.echo(f"Avg. interval: {interval_days.mean():.2f} days")

    click.echo("")


def weekday_histogram(release_dates: pd.Series) -> None:
    """Show stats on which weekday new episodes are released."""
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
