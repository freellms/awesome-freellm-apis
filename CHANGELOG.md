# Changelog

Notable changes to this repository. Dates are in UTC. The live catalogue at [freellms.org](https://www.freellms.org) is refreshed separately and can be newer than the files here.

## 2026-12-21

### Added

- `data/providers.json` — 23 providers with base URL, key page, credit-card and phone requirements, tier, verified protocols and model counts.
- `data/models.json` — 350 models with context size, output cap, modalities, free-tier listing, verification flag, score and limits.
- `docs/compatibility.md` — protocol matrix (OpenAI Chat Completions, OpenAI Responses, Gemini native, Cloudflare run) built from the recorded protocol evidence.
- `skills/freellms/SKILL.md` — an agent skill that teaches assistants to answer free-LLM questions from the files in this repository instead of guessing.
- `code-examples/frameworks/` — nine framework starters: LangChain (Python and JS), LlamaIndex, LiteLLM, Pydantic AI, OpenAI Agents SDK, Vercel AI SDK, CrewAI and smolagents.
- `apps/` — six self-contained starter apps: `commit-msg`, `code-review`, `release-notes`, `json-extract`, `rss-digest`, `doc-search`. Each ships a README, a `requirements.txt` and works with any OpenAI-compatible free endpoint.
- `scripts/validate_repo.py` — checks JSON shape, provider/model cross-references, relative links and the README language switcher.
- `CHANGELOG.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, and a rewritten `CONTRIBUTING.md`.

### Changed

- All seven READMEs gain a "Toolkit in this repository" section and an updated repository tree covering `data/`, `docs/`, `skills/`, `code-examples/frameworks/` and `apps/`.

### Fixed

- Removed `freellms.org` links that pointed at pages which do not exist and corrected tool-config links to their real anchors.
- Repaired malformed model URLs and dropped trailing slashes from freellms.org model and provider links, which the site serves without them.

## 2026-12-20

- Refreshed the free model catalogue, provider tables and usage rankings.

## 2026-09-28

- Added an FAQ section and synced the repository structure tree.
- Added a weekly link-check workflow for READMEs and code examples.

## 2026-05-11

- Added translated READMEs (zh-CN, zh-TW, ja, ko) and a language switcher.

## 2026-05-10

- Initial public release of the list.