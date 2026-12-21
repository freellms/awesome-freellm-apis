# Starter apps on free LLM APIs

Six small programs that run entirely on a free-tier endpoint. Each app is a single file you can read in a few minutes, talks to an OpenAI-compatible API, and needs nothing more than Python 3.9+ and the `openai` package.

| App | What it does | Run it |
|:---|:---|:---|
| [commit-msg](commit-msg/) | Reads your staged diff and writes a Conventional Commits message; `--commit` commits it. | `python commit_msg.py` |
| [code-review](code-review/) | Reviews a git diff for real defects (logic, security, data loss) and prints fixes as Markdown. | `python review.py --staged` |
| [release-notes](release-notes/) | Turns the git log between two refs into a grouped Markdown release note. | `python release_notes.py --from v1.0 --to HEAD` |
| [json-extract](json-extract/) | Extracts structured JSON from messy text (invoices, emails, tickets) and checks it against a schema. | `python extract.py sample-invoice.txt --schema schemas/invoice.json` |
| [rss-digest](rss-digest/) | Fetches your RSS/Atom feeds and writes a themed digest of the latest entries. | `python digest.py --hours 24` |
| [doc-search](doc-search/) | Answers a question from your local Markdown/text files with keyword retrieval and inline citations. | `python ask.py "how do I rotate keys?" --dir ./docs` |

## Shared settings

Every app reads the same three environment variables, so one export block configures all of them:

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"   # any base_url from ../data/providers.json
export OPENAI_API_KEY="gsk_..."                            # free key from https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"              # any model_id from ../data/models.json
```

- The defaults target **Groq** (no credit card, no phone check). Change the three values to move any app to another provider.
- Every script also takes `--model` if you want to override the model for a single run.
- None of the apps sends your key anywhere except to `OPENAI_BASE_URL`.

## Install and run

```bash
cd apps/commit-msg
pip install -r requirements.txt
git add -p
python commit_msg.py
```

## Rules for adding an app

- One folder, one Python file, one `README.md`, one `requirements.txt`.
- Standard library first; `openai` is the only third-party package unless the README explains why.
- No paid keys, no scraping paywalled services, no secrets in code.
- Explain what leaves your machine in the README.