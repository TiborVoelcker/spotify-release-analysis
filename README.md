# spotify-release-analysis

Find out when your favorite podcast normally releases new episodes.

## Example

![Example](example/spotify-release-analysis.gif)

## Installation and Execution

To install, make sure you have poetry installed. Then, run 
```
poetry install
```

To run the script, run
```
poetry run spotify-release-analysis
```

To show all options of the CLI, run
```
> poetry run spotify-release-analysis --help
Usage: spotify-release-analysis [OPTIONS] [QUERY]...

  Analyze the release dates of a Spotify show.

  [QUERY] is the search query to search for a show.

Options:
  --last_n INTEGER  Only consider the last N episodes.
  --help            Show this message and exit.
```