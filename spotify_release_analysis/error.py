"""Defines exceptions used in the project."""

import contextlib

import click
import httpx


class ApiError(click.ClickException):
    """Error with the API."""

    def __init__(self, response: httpx.Response) -> None:
        """Initialize the exception with a response."""
        message = "Error when accessing the API."

        with contextlib.suppress(ValueError):
            resp_data = response.json()
            error = resp_data.get("error", {})
            if isinstance(error, str):
                message = error
            elif isinstance(error, dict):
                message = error.get("message", message)

        super().__init__(message)

    def format_message(self) -> str:
        """Format the error message."""
        return click.style(self.message, fg="red")


class CredentialsMissingError(click.ClickException):
    """Error raised when required credentials are missing."""

    def __init__(self, missing_key: str) -> None:
        """Initialize the exception with a missing key."""
        message = (
            f"Missing environment variable: {missing_key}\n"
            "Please provide an .env file with the Spotify API credentials"
            "(API_CLIENT_ID and API_SECRET)."
        )

        super().__init__(message)

    def format_message(self) -> str:
        """Format the error message."""
        return click.style(self.message, fg="red")
