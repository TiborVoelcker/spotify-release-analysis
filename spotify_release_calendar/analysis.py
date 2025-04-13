"""Analyze the release dates of a show and print the results."""

import click
import pandas as pd

from . import const


def avg_interval(release_dates: pd.Series) -> None:
    """Print the average days between releases."""
    interval_days = release_dates.diff().dt.days
    click.echo(f"Avg. interval: {interval_days.mean():.2f} days")


def weekdays(release_dates: pd.Series) -> None:
    """Show stats on which weekday new episodes are released."""
    weekdays = release_dates.groupby(release_dates.dt.weekday).nunique()
    weekdays = weekdays / weekdays.sum()

    click.echo("Release days:")
    for day, freq in weekdays.sort_index().items():
        day_name = const.WEEKDAYS[day] + ":"
        bar = "█" * round(freq / weekdays.max() * const.LINE_LENGTH)

        click.echo(
            f" {day_name:{const.MAX_DAY_LENGTH + 1}} "
            f"{bar:{const.LINE_LENGTH}} {freq:5.1%}",
        )
