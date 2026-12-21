---
name: freellms
description: Pick a free-tier LLM API endpoint and wire it into a project. The freellms.org directory tracks 23 providers and 350 model listings with base URLs, key pages, sign-up requirements, context windows and tested protocols. Use when the user wants a free OpenAI-compatible API or key, a free model for a coding agent (Claude Code, Codex, Cursor, Aider), or asks which free model to start with.
---

# freellms — free-tier LLM endpoints

This skill points at the data the [freellms.org](https://freellms.org) directory publishes in this repository. Use it to answer "which free API should I call, and how do I call it?" without guessing.

## Ground rules

- Prefer **ongoing free tiers without a credit card**. Say plainly when a provider asks for a phone number or a card.
- Quote limits from `data/models.json` or the provider page — never invent RPM/RPD numbers.
- Never suggest leaked keys, shared accounts, or scraped web sessions masquerading as APIs.
- Free tiers change. If a request fails with 401/403/429, check the provider page before recommending a workaround.

## Where the facts live

| Need | File / URL |
|:---|:---|
| Provider rows: base URL, key page, card/phone flags, capabilities | [`data/providers.json`](../../data/providers.json) |
| Every listing: model ID, context, free flag, score, rate-limit note | [`data/models.json`](../../data/models.json) |
| Which provider answered which protocol in live checks | [`docs/compatibility.md`](../../docs/compatibility.md) |
| Human pages | `https://freellms.org/providers/{slug}` · `https://freellms.org/models/{provider-slug}/{model-slug}` (no trailing slash) |
| Ready-made tool settings | `https://freellms.org/config` |
| Raw JSON over HTTPS | `https://raw.githubusercontent.com/freellms/awesome-freellm-apis/main/data/providers.json` (same path for `models.json`) |

A row's `page` field is `null` when freellms.org has no detail page for that listing; fall back to the provider page.

## Quick picks (start here)

| If the user needs… | Provider | Base URL | Sign-up |
|:---|:---|:---|:---|
| Fast general chat, Response API, no card | Groq | `https://api.groq.com/openai/v1` | email, no card, no phone |
| Large context and vision through the Gemini SDK | Google Gemini | `https://generativelanguage.googleapis.com/v1beta` | Google account, no card, no phone |
| The widest model menu behind one key | OpenRouter | `https://openrouter.ai/api/v1` | email, no card |
| Text + image + audio models on one free allowance | Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | Cloudflare account, no card |
| Big open-weight models (GLM, DeepSeek, Nemotron) | NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | email + phone verification |
| Very fast small models, no phone | Cerebras | `https://api.cerebras.ai/v1` | email, no card, no phone |
| Qwen / DeepSeek family at scale | ModelScope | `https://api-inference.modelscope.cn/v1` | phone verification |
| A hosted copy of open models such as MiniMax | Ollama Cloud | `https://ollama.com/v1` | email, no card, no phone |

Exact key pages and card/phone flags are in `data/providers.json` (`key_url`, `credit_card_required`, `phone_required`). Counts as published in this repository: 23 providers, 350 listings, 301 with a free allowance, 243 marked live-verified.

## First request

Start with any provider whose `openai_compatible` flag is `true` (16 of 23) — swap the base URL, key and model ID:

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",   # any base_url from data/providers.json
    api_key=os.environ["FREELMS_API_KEY"],        # from the row's key_url
)
reply = client.chat.completions.create(
    model="llama-3.3-70b-versatile",              # any model_id from data/models.json
    messages=[{"role": "user", "content": "Say hello in five words."}],
)
print(reply.choices[0].message.content)
```

To look up a model, filter `data/models.json` on `free_tier_listing == true`, `provider_slug`, `modalities`, or `context_tokens`; `score` is the directory's 0–100 usefulness score and `rate_limit` is the published note (may be an empty string).

## Protocol notes

- **Chat Completions** is the default everywhere. All 15 providers with a live check on record answered it; the other 8 are marked "not tested yet".
- **Responses** (`POST /responses`) is confirmed on OpenRouter, Groq, Hugging Face, Agnes AI and ModelScope — useful for the Codex CLI and the OpenAI Agents SDK.
- **Gemini native** is confirmed on Google Gemini; use `.../v1beta` with the Gemini SDK, or `.../v1beta/openai` for OpenAI-style SDKs (see `docs/compatibility.md`).
- **Anthropic Messages** (what Claude Code speaks) is not confirmed on any provider in the current checks. Point Claude Code at an Anthropic-compatible gateway (see `code-examples/claude-code.md`) or a local translating proxy instead of pasting an OpenAI-only base URL.

## Wiring tools

- `code-examples/` covers Claude Code, Cursor and Codex by hand.
- `code-examples/frameworks/` has copy-paste starters for LangChain, LlamaIndex, LiteLLM, Pydantic AI, OpenAI Agents SDK, Vercel AI SDK, CrewAI and smolagents.
- `apps/` holds small working programs (commit messages, code review, JSON extraction, RSS digests, doc search) that read `OPENAI_BASE_URL`, `OPENAI_API_KEY` and `OPENAI_MODEL`.
- `https://freellms.org/config` gives step-by-step settings per tool.

## Answering well

1. Ask what the workload is (chat, coding agent, vision, long context) and whether a phone number or card is acceptable.
2. Recommend one primary provider and one fallback; list the base URL, key page and a concrete `model_id`.
3. Show the smallest runnable snippet, then mention the published rate-limit note.
4. If the user hits 429, suggest a smaller model on the same provider or a different provider from the table — do not invent quotas.

## Keeping data fresh

`data/providers.json`, `data/models.json` and `docs/compatibility.md` are snapshots with a `generated_on` date. When the answer depends on today's limits, fetch the provider page on freellms.org and say that the local copy is a snapshot.