<p align="center">
  <a href="https://scrapfly.io/scrapers/youtube"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-orbweb-night.svg">
    <img src="./assets/cover-orbweb-day.svg" alt="YouTube Scraper for Python. Videos, channels and transcripts." width="100%">
  </picture></a>
</p>

# YouTube Scraper for Python

Use `scrape_channel_videos` for a channel's uploads. For a video you already know, pass its ID to `scrape_comments` or include it in the list for `scrape_transcript`.

[Extracted fields](#extracted-fields) · [Guide](https://scrapfly.io/blog/posts/how-to-scrape-youtube) · [Python SDK](https://github.com/scrapfly/python-scrapfly) · [Live tests](https://github.com/scrapfly/scrapfly-scrapers/blob/ci-status/status/youtube-scraper.md)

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

## Extracted fields

Each JSON Schema lists common fields. A page may omit some of them.

### `scrape_channel_videos`

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "videoId": {"type": "string"},
      "title": {"type": "string"},
      "publishedTime": {"type": ["string", "null"]},
      "lengthText": {"type": "string"},
      "viewCount": {"type": "string"},
      "thumbnails": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "url": {"type": "string"},
            "width": {"type": "integer"},
            "height": {"type": "integer"}
          }
        }
      },
      "url": {"type": "string"}
    }
  }
}
```

<details>
<summary><code>scrape_channel</code> · description, url, subscriberCount, videoCount</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "description": {"type": "string"},
      "url": {"type": "string"},
      "subscriberCount": {"type": "string"},
      "videoCount": {"type": "string"},
      "viewCount": {"type": "string"},
      "joinedDate": {"type": "string"},
      "country": {"type": "string"},
      "links": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "title": {"type": "string"},
            "url": {"type": "string"},
            "favicon": {
              "type": "object",
              "properties": {"sources": {"type": "array"}}
            }
          }
        }
      }
    }
  }
}
```

</details>

<details>
<summary><code>scrape_comments</code> · comment, author, stats</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "comment": {
        "type": "object",
        "properties": {
          "id": {"type": "string"},
          "text": {"type": "string"},
          "publishedTime": {"type": ["string", "null"]}
        }
      },
      "author": {
        "type": "object",
        "properties": {
          "id": {"type": "string"},
          "displayName": {"type": "string"},
          "avatarThumbnail": {"type": "string"},
          "isVerified": {"type": "boolean"},
          "isCurrentUser": {"type": "boolean"},
          "isCreator": {"type": "boolean"}
        }
      },
      "stats": {
        "type": "object",
        "properties": {"likeCount": {"type": "string"}, "replyCount": {"type": "string"}}
      }
    }
  }
}
```

</details>

<details>
<summary><code>scrape_search</code> · id, title, description, publishedTime</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "id": {"type": "string"},
      "title": {"type": "string"},
      "description": {"type": ["string", "null"]},
      "publishedTime": {"type": ["string", "null"]},
      "videoLength": {"type": ["string", "null"]},
      "viewCount": {"type": ["string", "null"]},
      "videoBadges": {"type": ["array", "null"], "items": {"type": ["string", "null"]}},
      "channelBadges": {"type": ["array", "null"], "items": {"type": ["string", "null"]}},
      "videoThumbnails": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "url": {"type": "string"},
            "width": {"type": "integer"},
            "height": {"type": "integer"}
          }
        }
      },
      "channelThumbnails": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "url": {"type": "string"},
            "width": {"type": "integer"},
            "height": {"type": "integer"}
          }
        }
      },
      "url": {"type": "string"}
    }
  }
}
```

</details>

<details>
<summary><code>scrape_shorts</code> · videoId, title, lengthSeconds, keywords</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "videoId": {"type": "string"},
      "title": {"type": "string"},
      "lengthSeconds": {"type": "string"},
      "keywords": {"type": "array", "items": {"type": "string"}},
      "channelId": {"type": "string"},
      "isOwnerViewing": {"type": "boolean"},
      "shortDescription": {"type": "string"},
      "isCrawlable": {"type": "boolean"},
      "thumbnail": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "url": {"type": "string"},
            "width": {"type": "integer"},
            "height": {"type": "integer"}
          }
        }
      },
      "allowRatings": {"type": "boolean"},
      "viewCount": {"type": "string"},
      "author": {"type": "string"},
      "isPrivate": {"type": "boolean"},
      "isUnpluggedCorpus": {"type": "boolean"},
      "isLiveContent": {"type": "boolean"}
    }
  }
}
```

</details>

<details>
<summary><code>scrape_transcript</code> · videoId, startMs, endMs, text</summary>

Start and end times are in milliseconds.

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "videoId": {"type": "string"},
      "startMs": {"type": "integer"},
      "endMs": {"type": "integer"},
      "text": {"type": "string"}
    }
  }
}
```

</details>

<details>
<summary><code>scrape_video</code> · video, channel, commentContinuationToken</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "video": {
        "type": "object",
        "properties": {
          "videoId": {"type": ["string", "null"]},
          "title": {"type": ["string", "null"]},
          "publishingDate": {"type": "string"},
          "lengthSeconds": {"type": "integer"},
          "keywords": {"type": ["array", "null"], "items": {"type": ["string", "null"]}},
          "description": {"type": ["string", "null"]},
          "thumbnail": {
            "type": ["array", "null"],
            "items": {
              "type": "object",
              "properties": {
                "url": {"type": "string"},
                "width": {"type": "integer"},
                "height": {"type": "integer"}
              }
            }
          },
          "stats": {
            "type": "object",
            "properties": {
              "viewCount": {"type": "integer"},
              "likeCount": {"type": ["integer", "null"]},
              "commentCount": {"type": ["integer", "null"]}
            }
          }
        }
      },
      "channel": {
        "type": "object",
        "properties": {
          "name": {"type": ["string", "null"]},
          "identifierId": {"type": ["string", "null"]},
          "id": {"type": ["string", "null"]},
          "verified": {"type": "boolean"},
          "channelUrl": {"type": ["string", "null"]},
          "subscriberCount": {"type": "string"},
          "thumbnails": {
            "type": "array",
            "items": {
              "type": "object",
              "properties": {"url": {"type": "string"}}
            }
          }
        }
      },
      "commentContinuationToken": {"type": "string"}
    }
  }
}
```

</details>

## Source

The scraper lives in [the Python collection](https://github.com/scrapfly/scrapfly-scrapers/tree/main/youtube-scraper). This repository adds a single-function launcher and offline tests. [UPSTREAM](UPSTREAM) records the source revision.

[Report a parser issue](https://github.com/scrapfly/scrapfly-scrapers/issues/new) · [License](LICENSE)
