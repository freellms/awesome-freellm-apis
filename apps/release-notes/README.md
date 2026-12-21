# release-notes

Turn the git log between two refs into grouped Markdown release notes (`Added`, `Fixed`, `Changed`, `Performance`, `Internal`) with a free LLM endpoint.

## Setup

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_..."          # https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"
pip install -r requirements.txt
```

## Use

```bash
python release_notes.py --from v1.2.0 --to HEAD --version v1.3.0
python release_notes.py --from v1.2.0 --to HEAD --out RELEASE_v1.3.0.md
python release_notes.py                  # auto: latest tag..HEAD, or HEAD~30 if no tags exist
```

## How it works

1. Reads `git log --no-merges --reverse --pretty=format:%h%x09%s` for the range.
2. Buckets commits locally by Conventional Commit prefix (`feat` → Added, `fix` → Fixed, `perf` → Performance, `refactor`/`docs`/`test`/`build`/`ci`/`chore` → Internal, everything else → Changed).
3. Asks the model to merge duplicates and rewrite the list as release notes, using only the commits it was given.

## Options

| Flag | Default | Meaning |
|:---|:---|:---|
| `--from REF` | latest tag, else `HEAD~30` | Exclusive start of the range. |
| `--to REF` | `HEAD` | Inclusive end of the range. |
| `--version` | — | Label for the `# Release notes —` heading. |
| `--out FILE` | — | Save the Markdown to a file. |
| `--model` | `$OPENAI_MODEL` | Model ID from [`../../data/models.json`](../../data/models.json). |

## What leaves your machine

Commit subjects (no diffs, no author emails) in the chosen range, plus the range string.

Back to [starter apps](../README.md).