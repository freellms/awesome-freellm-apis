# Claude Code (cc) — Free LLMs API Config

Use Claude Code with a free LLM backend via an Anthropic-compatible endpoint.

## How It Works

Claude Code reads `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN` from the environment and talks to the **Anthropic Messages API** — not the OpenAI Chat Completions API. That means an OpenAI-only free provider (Groq, NVIDIA NIM, Cloudflare Workers AI, SiliconFlow, …) will **not** work by simply pasting its OpenAI base URL here: the request formats don't match.

To get Claude Code onto a free backend you need either:

1. **An Anthropic-compatible endpoint** — OpenRouter exposes one natively (recommended, config below), or
2. **A local translation proxy** — run an Anthropic→OpenAI proxy on your machine and point Claude Code at that instead.

## Quick Config

### OpenRouter (recommended — native Anthropic-compatible endpoint, 26 free models)

```bash
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your_openrouter_key"
export ANTHROPIC_API_KEY=""   # must be empty — otherwise it overrides the token above
```

Get your key at [openrouter.ai/keys](https://openrouter.ai/workspaces/default/keys).

- **Billing note:** OpenRouter's Anthropic-compatible endpoint requires a **one-time $10 top-up** on your account. After that, `:free` models on the free tier allow **1K RPD**.
- **Free models to try** (from the [Best Free Models](../README.md#best-free-models-by-provider) table): `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3-super-120b-a12b:free`, `poolside/laguna-m.1:free`.

### OpenAI-only free providers (Groq, NVIDIA NIM, Cloudflare Workers AI, SiliconFlow, …)

These providers don't expose an Anthropic-compatible endpoint, so they can't be used by Claude Code directly. If you want to route Claude Code through one of them, put a local Anthropic→OpenAI translation proxy in front of it (for example LiteLLM or claude-code-router), then point Claude Code at the proxy:

```bash
# Example: point Claude Code at a local proxy that translates Anthropic → OpenAI
export ANTHROPIC_BASE_URL="http://127.0.0.1:4000"
export ANTHROPIC_AUTH_TOKEN="proxy-key"
export ANTHROPIC_API_KEY=""
```

The proxy itself is configured with the provider's OpenAI-compatible base URL and API key (e.g. Groq `https://api.groq.com/openai/v1`, key from [console.groq.com/keys](https://console.groq.com/keys)).

## Persistent Config

Add to your shell profile (`~/.zshrc` or `~/.bashrc`):

```bash
# Free LLM backend for Claude Code — OpenRouter Anthropic-compatible endpoint
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your_key_here"
export ANTHROPIC_API_KEY=""
```

## Caveats

- Claude Code expects the **Anthropic Messages API**; only Anthropic-compatible endpoints (or a translation proxy) work.
- The "Claude" model name shown in Claude Code is cosmetic — requests go to whichever backend you configure.
- Free tiers have rate limits: OpenRouter's free tier after the one-time $10 top-up is **1K RPD**; free `:free` models can be throttled or queued at peak times.
- Pick a model with solid tool-calling support. See the [Best Free Models by Provider](../README.md#best-free-models-by-provider) table in the main README for up-to-date picks.

## More Configs

Visit [freellms.org/config/#claude-code](https://freellms.org/config/#claude-code) for the interactive config generator with all 426 free models.