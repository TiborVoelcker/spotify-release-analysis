"""Handles interface to the Spotify API."""

import click
import dotenv
import httpx
import pandas as pd

from . import const
from .error import ApiError, CredentialsMissingError


def _get_client_secrets() -> tuple[str, str]:
    """Get client secrets from a .env file."""
    env_values = dotenv.dotenv_values(const.ENV_FILE, verbose=True)

    try:
        client_id = env_values["API_CLIENT_ID"]
        client_secret = env_values["API_SECRET"]
    except KeyError as e:
        raise CredentialsMissingError(e.args[0]) from e


    return client_id, client_secret


class BearerAuth(httpx.Auth):
    """A simple Bearer authentication."""

    def __init__(
        self,
        token: str,
        *,
        header_name: str = "Authorization",
        prefix: str | None = "Bearer ",
    ) -> None:
        """Initialize the auth with a token.

        Args:
            token: The token to use.
            header_name: The name of the authorization header.
                Defaults to "Authorization".
            prefix: Prefix of the authorization header.
                Defaults to "Bearer ".

        With the default options, the authentication will add following header:

            Authorization: Bearer <token>

        """
        if prefix is None:
            prefix = ""

        self.header_name = header_name
        self.header_value = prefix + token

    def auth_flow(self, request: httpx.Request) -> httpx.Request:
        """Update the request to include the authorization header."""
        request.headers[self.header_name] = self.header_value
        yield request


def _get_auth(client: httpx.Client) -> httpx.Auth:
    """Get httpx.Auth for the Spotify API."""
    client_id, client_secret = _get_client_secrets()

    auth = httpx.BasicAuth(client_id, client_secret)
    token = client.post(
        const.SPOTIFY_API_TOKEN_URL,
        auth=auth,
        data={"grant_type": "client_credentials"},
    )

    if not token.is_success:
        raise ApiError(token)

    return BearerAuth(token.json()["access_token"])


_api_client = httpx.Client(base_url=const.SPOTIFY_API_BASE_URL)

auth = _get_auth(_api_client)
_api_client.auth = auth


def search_show(query: str) -> pd.DataFrame:
    """Search for a show."""
    params = {
        "query": query,
        "type": "show",
    }
    response = _api_client.get("/search", params=params)
    if response.is_error:
        raise ApiError(response)

    resp_data = response.json()

    shows = [(show["name"], show["id"]) for show in resp_data["shows"]["items"]]
    return pd.DataFrame(shows, columns=["name", "value"])


def get_episode_info(show_id: str, *, last_n: int | None = None) -> pd.DataFrame:
    """Get infos about each episode for a show."""
    params = {"limit": const.API_MAX_LIMIT}
    resp_data = _api_client.get(f"/shows/{show_id}/episodes", params=params).json()

    total = resp_data["total"]

    episode_info = []
    with click.progressbar(
        length=last_n or total,
        label=click.style(". ", fg="blue") + "Retrieving episodes...",
        fill_char=click.style("█", fg="blue"),
        empty_char=" ",
        bar_template="%(label)s │%(bar)s│  %(info)s",
        width=const.LINE_LENGTH,
    ) as bar:
        while True:
            episode_info += [
                {
                    "release_date": episode["release_date"],
                    "duration": episode["duration_ms"],
                }
                for episode in resp_data["items"]
                if episode
            ]

            bar.update(len(episode_info))

            if not resp_data["next"] or (last_n and len(episode_info) >= last_n):
                episode_info = episode_info[:last_n]
                break

            resp_data = _api_client.get(resp_data["next"]).json()

    click.echo("")

    episode_info = pd.DataFrame(episode_info)
    episode_info["release_date"] = pd.to_datetime(episode_info["release_date"])
    episode_info["duration"] = pd.to_timedelta(episode_info["duration"], unit="ms")
    episode_info = episode_info.sort_values("release_date").reset_index(drop=True)

    episode_info.attrs.update(total_episodes=total)

    return episode_info
