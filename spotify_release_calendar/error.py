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
            message = error.get("message", message)

        super().__init__(message)

    def format_message(self) -> str:
        """Format the error message."""
        return click.style(self.message, fg="red")
