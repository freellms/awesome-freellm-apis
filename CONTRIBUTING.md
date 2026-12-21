# Contributing to freellms

Thanks for wanting to make this list better. This repository is the data and toolkit half of [freellms.org](https://www.freellms.org) — a catalogue of LLM APIs that offer a real free tier for developers. Every entry here should help someone ship something without a credit card.

Read the section that matches what you want to change, then open a pull request.

## What belongs here

- API providers with a **genuine, usable free tier** (permanent free models, or recurring free quota that does not need a paid plan).
- Corrections to model names, context sizes, rate limits, base URLs, key pages or protocol support.
- New starter examples, framework guides, apps, docs or skills that run on a free endpoint listed in this repository.
- Broken links in any README or document.

## What gets declined

- Paid-only services, "free trial with card on file only" offers, or affiliate funnels.
- Entries without a source for the free-tier claim (limits page, pricing page or dashboard screenshot).
- Promotional copy written for the vendor; describe limits in neutral numbers instead.
- Rewritten copies of another project's text, logo or links. Write the example yourself and point at this repository's data files.

## Ways to contribute

### 1. Fix or add a provider or model

The machine-readable catalogue lives in two files:

- [`data/providers.json`](data/providers.json) — one object per provider: `slug`, `name`, `base_url`, `key_url`, `openai_compatible`, `credit_card_required`, `phone_required`, `tier`, `verified_protocols`, `models_count`.
- [`data/models.json`](data/models.json) — one object per model: `name`, `provider_slug`, `model_id`, `context_tokens`, `max_output`, `modalities`, `free_tier_listing`, `verified`, `score`, `rate_limit`, `page`.

The README tables and [`docs/compatibility.md`](docs/compatibility.md) are generated from those files, so change the JSON first and say in the PR description which rows moved. Update the matching section heading in `README.md` if you are also editing the rendered table by hand.

Include a link that proves the new number — the provider's pricing page or limits documentation. Unsourced changes to limits are usually sent back.

### 2. Add a framework guide

Each file in [`code-examples/frameworks/`](code-examples/frameworks/) is one self-contained Markdown page: install command, environment variable, a minimal working script, notes about the footguns, and a final line linking back to the index. Use `GROQ_API_KEY` and `https://api.groq.com/openai/v1` as the default example endpoint, and add the row to the table in `code-examples/frameworks/README.md`.

### 3. Add a starter app

Apps live in `apps/<name>/` and follow the layout described in [`apps/README.md`](apps/README.md): one Python file, `README.md`, `requirements.txt`, standard library first, `openai` as the only third-party package. Every app reads `OPENAI_BASE_URL`, `OPENAI_API_KEY` and `OPENAI_MODEL` and states in its README what leaves the machine.

### 4. Improve docs

`docs/` holds the protocol compatibility matrix and longer explanations. `skills/freellms/SKILL.md` is the agent skill — edit the facts in the tables, not the instructions, unless the instructions are wrong.

### 5. Add or fix a configuration snippet

Tool configs (Claude Code, Cursor, Codex, …) live in `code-examples/` as one Markdown file each. Include the exact `baseURL`, real model IDs from `data/models.json`, and the environment variables the tool expects. For pages on freellms.org that exist, link with the form the site serves without a trailing slash (for example `https://www.freellms.org/models/groq/llama-3-3-70b-versatile`).

## Formatting your change

- One logical change per pull request; keep unrelated reformatting out.
- Match the surrounding Markdown: tables use pipes with a dashed separator row, code blocks carry a language tag.
- Keep line length reasonable and avoid trailing whitespace.
- Run the repository checks before you push:

```bash
python scripts/validate_repo.py
```

The script validates JSON shape, cross-references between providers and models, that every relative link in docs resolves, and that the README language switcher lists all seven translations.

## Working with the translations

The project publishes READMEs in seven languages: `README.md` (English), `README.zh-CN.md`, `README.zh-TW.md`, `README.ja.md`, `README.ko.md`, `README.es.md` and `README.la.md`.

- Always update `README.md` first.
- Add the same change to the translations you can write accurately; leave the rest for a follow-up.
- Do not change the `<!-- BEGIN_* -->` / `<!-- END_* -->` comment markers — automation depends on them.
- Keep the language switcher line identical across all seven files.

## Submitting

1. Fork the repository and create a branch (`git checkout -b fix/provider-limits`).
2. Make your change and run `python scripts/validate_repo.py`.
3. Commit with a clear message (`fix: correct Groq rate-limit row`, `feat: add xAI provider entry`).
4. Push the branch and open a pull request; fill in the template checklist.
5. A maintainer reviews for accuracy and attribution. Expect questions about where your numbers come from.

## Reporting problems

- **Wrong data about a provider**: open an issue with the current value, the proposed value and the source.
- **Security or abuse**: do not open a public issue — see [`SECURITY.md`](SECURITY.md).
- **Community expectations**: see [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

Thank you for keeping the list useful.