<p align="center">
  <a href="https://scrapfly.io/scrapers/youtube"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-orbweb-night.svg">
    <img src="./assets/cover-orbweb-day.svg" alt="YouTube Scraper for Python. Videos, channels and transcripts." width="100%">
  </picture></a>
</p>

# YouTube Scraper for Python

Use `scrape_channel_videos` for a channel's uploads. For a video you already know, pass its ID to `scrape_comments` or include it in the list for `scrape_transcript`.

[Guide](https://scrapfly.io/blog/posts/how-to-scrape-youtube) · [Python SDK](https://github.com/scrapfly/python-scrapfly) · [Live tests](https://github.com/scrapfly/scrapfly-scrapers/blob/ci-status/status/youtube-scraper.md)

## Choose a function

With Python 3.12 or later, run `python preview.py` to list the inputs without an API key. See [youtube.py](youtube.py) for types and default values.

| Function | Required inputs | Optional inputs |
|---|---|---|
| `scrape_channel` | `channel_ids` | None |
| `scrape_channel_videos` | `channel_id` | `sort_by`, `max_scrape_pages` |
| `scrape_comments` | `video_id` | `max_scrape_pages` |
| `scrape_search` | `search_query` | `max_scrape_pages`, `search_params` |
| `scrape_shorts` | `ids` | None |
| `scrape_transcript` | `video_ids` | None |
| `scrape_video` | `ids` | None |

## Run a request

Install [Poetry](https://python-poetry.org/) and set `SCRAPFLY_KEY` in your shell using your [dashboard key](https://scrapfly.io/dashboard). Replace the uppercase values with your own inputs. The last argument is a JSON object.

```sh
poetry install --no-root
poetry run python run.py scrape_channel_videos '{"channel_id": "CHANNEL_ID", "max_scrape_pages": 1}'
```

The command prints JSON to standard output. Add `> result.json` to save it. A single call can fetch multiple pages and use [API credits](https://scrapfly.io/pricing). Only request data you have permission to access.

If the command reports a missing argument, check the required inputs above. To test the launcher without sending requests, run `python -m unittest -v test_preview`.

## Source

The scraper lives in [the Python collection](https://github.com/scrapfly/scrapfly-scrapers/tree/main/youtube-scraper). This repository adds a single-function launcher and offline tests. [UPSTREAM](UPSTREAM) records the source revision.

[Report a parser issue](https://github.com/scrapfly/scrapfly-scrapers/issues/new) · [License](LICENSE)
