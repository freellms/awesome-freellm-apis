# commit-msg

Draft a git commit message from your **staged** diff with a free LLM endpoint, following Conventional Commits.

## Setup

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_..."          # https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"
pip install -r requirements.txt
```

## Use

```bash
git add -p
python commit_msg.py                 # prints the drafted message
python commit_msg.py --commit        # commits with the drafted message
python commit_msg.py --style plain   # plain subject line, no type(scope) prefix
```

## Options

| Flag | Default | Meaning |
|:---|:---|:---|
| `--commit` | off | Run `git commit -m <message>` after printing it. |
| `--style` | `conventional` | `conventional` gives `type(scope): summary`; `plain` gives a bare subject. |
| `--model` | `$OPENAI_MODEL` | Model ID from [`../../data/models.json`](../../data/models.json). |
| `--max-diff` | `30000` | Character budget for the diff; longer diffs are truncated with a marker. |

## What leaves your machine

Only the staged diff (up to `--max-diff` characters) is sent to `OPENAI_BASE_URL`. Unstaged changes, untracked files and git history are not sent.

## Notes

- If the draft is not perfect, edit it: `git commit --amend` or commit again with a corrected message.
- Works with any provider in [`../../data/providers.json`](../../data/providers.json) — change the three environment variables.

Back to [starter apps](../README.md).