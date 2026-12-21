# code-review

Ask a free LLM endpoint to review a git diff for defects that matter — logic bugs, security holes, data loss, bad error paths — and print them as Markdown with file and line references.

## Setup

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_..."          # https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"
pip install -r requirements.txt
```

## Use

```bash
python review.py --staged                  # review staged changes
python review.py                           # review working tree vs HEAD
python review.py --base main               # review this branch against main
python review.py --staged --out review.md  # also save Markdown
```

Each finding comes back as `**severity: file:line — title**` with a short "why" and a concrete fix. Severities are `blocker`, `major`, `minor`. If nothing is wrong the answer is a single line: `No blocking issues found.`

## Options

| Flag | Default | Meaning |
|:---|:---|:---|
| `--staged` | off | Diff only the index (`git diff --cached`). |
| `--base REF` | — | Diff the current branch against `REF` (`git diff REF...HEAD`). |
| `--out FILE` | — | Write the Markdown review to a file as well as stdout. |
| `--model` | `$OPENAI_MODEL` | Model ID from [`../../data/models.json`](../../data/models.json). |
| `--max-diff` | `40000` | Character budget for the diff. |

## What leaves your machine

The diff text (truncated to `--max-diff` characters) and its label. Nothing else is uploaded.

## Notes

- Reviewers on small free models are best used as a second pair of eyes, not as your only gate.
- Very large diffs get truncated; review big changes in pieces with `--base` or commit ranges.

Back to [starter apps](../README.md).