"""Define constants used in the project."""

from pathlib import Path

PARENT_DIR = Path(__file__).parent.parent
ENV_FILE = PARENT_DIR / ".env"

SPOTIFY_API_BASE_URL = "https://api.spotify.com/v1/"
SPOTIFY_API_TOKEN_URL = "https://accounts.spotify.com/api/token"
API_MAX_LIMIT = 50

WEEKDAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]
MAX_DAY_LENGTH = max(len(day) for day in WEEKDAYS)

LINE_LENGTH = 50
