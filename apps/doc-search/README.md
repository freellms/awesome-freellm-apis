# doc-search

Ask a question and get an answer grounded in your local Markdown / text files. A small keyword retriever picks the best passages, then a free LLM endpoint answers using only those passages and cites them.

## Setup

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_..."          # https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"
pip install -r requirements.txt
```

## Use

```bash
python ask.py "how do I rotate an API key?" --dir sample-docs
python ask.py "what happens when I hit the rate limit?" --dir ./docs --top 6
```

Example output:

```
Rotate a key by creating a replacement in the console, switching your clients
to it, and revoking the old key once traffic has drained [rotating-keys.md#1].
Keys that never appear in logs are easiest to revoke safely [rotating-keys.md#2].

Excerpts used:
  sample-docs/rotating-keys.md (chunk 1, score 0.42)
  sample-docs/rotating-keys.md (chunk 2, score 0.31)
```

## How it works

1. Walks `--dir`, reads files with the given extensions (default `.md,.txt,.rst`), skipping hidden folders and files over 200 KB.
2. Splits each file into ~1200-character windows at paragraph boundaries, with 200 characters of overlap.
3. Scores windows by how many query words they contain, normalised by length, with a penalty for picking several windows from the same file.
4. Sends the top passages to the model with instructions to answer only from them and cite each claim as `[filename#chunk]`.

## Options

| Flag | Default | Meaning |
|:---|:---|:---|
| `--dir DIR` | `.` | Folder to search. |
| `--ext` | `.md,.txt,.rst` | Comma-separated extensions. |
| `--top N` | `4` | Number of passages sent to the model. |
| `--window N` | `1200` | Approximate characters per passage. |
| `--model NAME` | `$OPENAI_MODEL` | Model override. |

## What leaves your machine

The question and the top `--top` passages only — not the whole folder.

Back to [starter apps](../README.md).