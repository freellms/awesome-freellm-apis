# rss-digest

Fetch a list of RSS 2.0 / Atom feeds, keep the most recent entries, and write a themed digest with a free LLM endpoint.

## Setup

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_..."          # https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"
pip install -r requirements.txt
```

Edit `feeds.txt` (one URL per line, `#` for comments) or pass `--feeds path/to/file`.

## Use

```bash
python digest.py --hours 48 --out digest.md
python digest.py --feeds my-feeds.txt --per-feed 8 --hours 72
```

## How it works

1. Downloads each feed with `urllib` (no extra dependency), parses RSS `<item>` and Atom `<entry>` with `xml.etree`.
2. Keeps entries published within `--hours`, sorts newest first, and caps the list sent to the model.
3. Asks the model for a digest grouped under 3–5 themes, one line per item with its source and link, using only the supplied headlines.

## Options

| Flag | Default | Meaning |
|:---|:---|:---|
| `--feeds FILE` | `feeds.txt` | Feed list, one URL per line. |
| `--hours N` | `24` | Only entries newer than N hours. |
| `--per-feed N` | `5` | Max entries taken from each feed. |
| `--max-items N` | `60` | Cap on total entries sent to the model. |
| `--out FILE` | — | Save the Markdown digest. |
| `--model NAME` | `$OPENAI_MODEL` | Model override. |

## What leaves your machine

Titles, links and short summaries of the feed entries you selected. Each feed is fetched directly from its own URL.

Back to [starter apps](../README.md).