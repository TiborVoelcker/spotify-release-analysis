"""Analyze the release dates of a show and print the results."""

import click
import humanize
import pandas as pd

from . import const


def _print_section(
    heading: str,
    items: str | list[str],
    item_labels: list[str] | None = None,
) -> None:
    if isinstance(items, str):
        items = [items]

    if not item_labels:
        item_labels = [""] * len(items)
    else:
        item_labels = [label + ": " for label in item_labels]

    click.secho(heading, bold=True)

    for label, item in zip(item_labels, items, strict=False):
        click.echo(
            " {label:{longest_item_label}}{item}".format(
                label=label,
                longest_item_label=max(len(label) for label in item_labels),
                item=item,
            ),
        )

    click.echo("")


def basic_stats(episode_info: pd.DataFrame) -> None:
    """Print basic stats about the releases."""
    total_episodes = episode_info.attrs.get("total_episodes") or len(episode_info)

    _print_section(
        "Total episodes",
        str(total_episodes)
        + (
            click.style(f" (only retrieved last {len(episode_info)})", dim=True)
            if total_episodes != len(episode_info)
            else ""
        ),
    )

    _print_section(
        "Retrieved episodes",
        [
            humanize.naturaldate(episode_info["release_date"].iloc[0]),
            humanize.naturaldate(episode_info["release_date"].iloc[-1]),
        ],
        ["First", "Last"],
    )

    _print_section(
        "Avg. duration",
        humanize.precisedelta(episode_info["duration"].mean()),
    )


def avg_interval(episode_info: pd.DataFrame) -> None:
    """Print the average days between releases."""
    _print_section(
        "Avg. interval",
        humanize.precisedelta(episode_info["release_date"].diff().mean()),
    )


def weekday_histogram(episode_info: pd.DataFrame) -> None:
    """Show stats on which weekday new episodes are released."""
    release_dates = episode_info["release_date"]
    weekdays = release_dates.groupby(release_dates.dt.weekday).nunique()

    items = []
    for count in weekdays.sort_index():
        freq = count / weekdays.sum()
        max_freq = weekdays.max() / weekdays.sum()
        bar = "█" * round(freq / max_freq * const.LINE_LENGTH)

        max_count_len = len(str(weekdays.max()))
        items.append(
            f"{freq:5.1%} "
            + click.style(f"({count:{max_count_len}})", dim=True)
            + " │"
            + click.style(bar, fg="blue"),
        )

    _print_section("Release days", items, const.WEEKDAYS)
