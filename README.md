<p align="center">
  <h1 align="center">freellms</h1>
  <!-- AUTO_STATS -->
  <p align="center"><strong>330 free LLM APIs from 29 providers</strong> — find, compare & configure free models in seconds.</p>
<!-- END_AUTO_STATS -->
</p>

<p align="center">
  <a href="https://freellms.org" target="_blank" rel="noopener"><strong>🌐 Live at freellms.org</strong></a> —
  <a href="https://freellms.org/models" target="_blank" rel="noopener">Browse models</a> ·
  <a href="https://freellms.org/config" target="_blank" rel="noopener">Config generator</a> ·
  <a href="https://freellms.org/free-llm-api-keys" target="_blank" rel="noopener">API keys</a>
</p>

<p align="center">
  <img alt="Provider Logos" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

<!-- AUTO_UPDATE_BADGE -->
  <p align="center"><strong>🔄 Data refreshed daily from <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a></strong> — Last updated: 2026-12-20</p>
<!-- END_AUTO_UPDATE_BADGE -->

<p align="center">
  🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.es.md">Español</a> · <a href="README.la.md">Latine</a>
</p>

---

## Why This Exists

Finding a free LLMs API shouldn't mean hunting through a dozen GitHub READMEs, signing up for five different platforms, or guessing which models still have a free tier.

This repo is a **structured, machine-readable directory** of every free LLMs API — rate limits, context windows, one-click config snippets, and direct API key links. Updated daily.

**Why this repo + <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>:**

- ✅ **Always up-to-date** — data refreshed daily via automated monitoring, not a 2-year-old static list
- ✅ **Credit card transparency** — clearly shows which providers require a card, phone verification, or nothing at all
- ✅ **One-click configs** — ready-to-copy snippets for Claude Code, Cursor, Codex, Aider, and 10+ more tools
- ✅ **Side-by-side comparison** — compare context windows, rate limits, and modalities across providers instantly

---

## How to Use — 3 Steps

1. **Pick a provider** — see [Provider Directory](#provider-directory) below. Start with **Groq** (no credit card, 30 RPM free).
2. **Get your API key** — click any [Get Key →](#quick-reference--base-urls--api-keys) link below, sign up (most need just an email), and copy your key. Takes < 1 minute.
3. **Plug it in** — copy the base URL + model ID, paste into the [Quick Start](#quick-start--use-any-free-api-in-30-seconds) examples below.

Configuring a specific tool? <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Claude Code</a> · <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Cursor</a> · <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Codex</a> · <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">OpenHuman</a> · <a href="https://freellms.org/config/#opencode" target="_blank" rel="noopener">OpenCode</a> · <a href="https://freellms.org/config/#openclaw" target="_blank" rel="noopener">OpenClaw</a> — one-click configs at <a href="https://freellms.org/config" target="_blank" rel="noopener">freellms.org/config</a>.



## Quick Start — Use Any Free API in 30 Seconds

**Never used an API before?** Here's the simplest path: go to <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a>, sign up with just an email (no credit card), copy your free key, and paste it into any example below. You'll be running in under a minute.

All providers below expose an **OpenAI-compatible endpoint**. Any tool that accepts `baseURL` + `apiKey` works — just swap the base URL and key.

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # free, no credit card
    api_key="GROQ_API_KEY",                     # get at console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",            # see Best Models table below
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
# Groq free tier: 30 RPM, 14,400 RPD — generous for personal use
```

### Codex CLI

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="your-groq-key"          # get at console.groq.com/keys
codex --model "llama-3.3-70b-versatile"
```

### Cursor

```
Settings → Models → Add Model
  Model name: llama-3.3-70b-versatile
  Base URL: https://api.groq.com/openai/v1
  API key: your-groq-key                       # get at console.groq.com/keys
```

### Claude Code

```bash
# Claude Code needs an Anthropic-compatible API — use OpenRouter
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your-key"  # openrouter.ai/keys
export ANTHROPIC_API_KEY=""                       # must be empty
# Note: OpenRouter Anthropic models need $10 top-up (one-time)
```

### Using Other Tools?

Most AI dev tools accept custom API endpoints — just point them at any provider above. Grab your free key, then:

- **Claude Code** — set `ANTHROPIC_BASE_URL` + `ANTHROPIC_AUTH_TOKEN`. <a href="https://freellms.org/config/#claude-code" target="_blank" rel="noopener">Step-by-step →</a>
- **Cursor** — Settings → Models → Add Model. <a href="https://freellms.org/config/#cursor" target="_blank" rel="noopener">Step-by-step →</a>
- **Codex CLI** — set `OPENAI_BASE_URL` + `OPENAI_API_KEY`. <a href="https://freellms.org/config/#codex" target="_blank" rel="noopener">Step-by-step →</a>
- **OpenHuman** — edit `config.toml`. <a href="https://freellms.org/config/#openhuman" target="_blank" rel="noopener">Step-by-step →</a>
- **Aider** — edit `.aider.conf.yml`.
- **Cline** (VS Code) — API provider settings.
- **Open WebUI** — Settings → Connections.

More ready-to-copy configs at <a href="https://freellms.org/config" target="_blank" rel="noopener"><strong>freellms.org/config/</strong></a>.

> **All providers, base URLs, and API key links** are in the [Quick Reference](#quick-reference--base-urls--api-keys) below.


---

## Provider Directory

### ⚡ Permanent Free Tiers

These providers offer a **permanently free tier** — no credit card required for most.

<!-- BEGIN_PERMANENT_FREE -->
| Provider | Free Models | Credit Card? | Max Context | Modalities | Get API Key |
|---|---|---|---|---|---|
| NVIDIA NIM | 85 | Phone verification | 1M | audio, embedding, image, reasoning, rerank, text, video, vision | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
| ModelScope | 35 | Registration | 1M | audio, image, reasoning, text, video, vision | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">→</a> |
| Cloudflare Workers AI | 25 | No | 10M | code, image, reasoning, text, video | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">→</a> |
| Google Gemini | 15 | No | 1M | audio, image, pdf, reasoning, text, video, vision | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">→</a> |
| LLM7.io | 11 | No | 1M | audio, code, image, pdf, reasoning, text, video, vision | <a href="https://token.llm7.io" target="_blank" rel="noopener">→</a> |
| OVHcloud AI Endpoints | 8 | Registration | 262K | audio, code, image, reasoning, text, video | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">→</a> |
| Groq | 9 | No | 262K | image, reasoning, text | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">→</a> |
| Mistral AI | 10 | No | 256K | code, image, text | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">→</a> |
| Cohere | 10 | No | 436K | image, text | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">→</a> |
| Kilo Code | 16 | No | 1M | audio, code, image, reasoning, text, video | <a href="https://kilo.ai" target="_blank" rel="noopener">→</a> |
| Ollama Cloud | 2 | Registration | 1M | code, image, reasoning, text, video | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">→</a> |
| OpenCode Zen | 20 | Registration | 1M | audio, reasoning, vision | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">→</a> |
| Cerebras | 8 | No | 131K | image, reasoning, text | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">→</a> |
| Aion Labs | 4 | Registration | 131K | text | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">→</a> |
| Hugging Face | 7 | No | 131K | code, text | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">→</a> |
| Agnes AI | 6 | Registration | 256K | image, text, video, vision | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">→</a> |
| Alibaba Cloud Model Studio | 5 | Registration | 1M | code, image, text | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">→</a> |
| Gonka Broker | 4 | No | 400K | image, pdf, reasoning, text, video | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">→</a> |
| Z AI (Zhipu AI) | 4 | No | 200K | image, reasoning, text, video | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">→</a> |
| SambaNova | 4 | Registration | 128K | image, reasoning, text | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">→</a> |
| SiliconFlow | 2 | Registration | 131K | text | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">→</a> |
| xAI | 3 | Registration | 2M | text | <a href="https://console.x.ai" target="_blank" rel="noopener">→</a> |
| Chutes.ai | 2 | Registration | 131K | reasoning, text | <a href="https://chutes.ai/" target="_blank" rel="noopener">→</a> |
| Glhf.chat | 2 | Registration | 131K | text | <a href="https://glhf.chat/" target="_blank" rel="noopener">→</a> |
| AI21 Labs | 2 | Registration | 256K | text | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">→</a> |
| DeepSeek | 2 | Registration | 128K | text | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">→</a> |
| Nscale | 2 | Registration | 128K | text | <a href="https://console.nscale.com/" target="_blank" rel="noopener">→</a> |
| Nebius | 1 | Registration | 128K | text | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
<!-- END_PERMANENT_FREE -->

### 💰 Renewable Credits

Providers that periodically renew free credits.

<!-- BEGIN_RENEWABLE -->
| Provider | Free Models | Credit Model | Max Context | Modalities | Get API Key |
|---|---|---|---|---|---|
| OpenRouter | 26 | Free tier + $10 topup → 1K RPD | 1M | audio, code, embeddings, image, reasoning, rerank, speech, text, video | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">→</a> |
| X-APIKEY | 2 | Daily Free Token check-in (CAPTCHA): 100 requests/day + 3M tokens/model/day | 1M | image, reasoning, speech, text, vision | <a href="https://x-apikey.com/free-token" target="_blank" rel="noopener">→</a> |
<!-- END_RENEWABLE -->

## Quick Reference — Base URLs & API Keys

<!-- BEGIN_QUICK_REF -->
| Provider | Base URL | Get API Key | Credit Card? |
|---|---|---|---|
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Get Key →</a> | Phone verification |
| ModelScope | `https://api-inference.modelscope.cn/v1` | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Get Key →</a> | No |
| OpenRouter | `https://openrouter.ai/api/v1` | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Google Gemini | `https://generativelanguage.googleapis.com/v1beta` | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Get Key →</a> | No |
| LLM7.io | `https://api.llm7.io/v1` | <a href="https://token.llm7.io" target="_blank" rel="noopener">Get Key →</a> | No |
| OVHcloud AI Endpoints | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Groq | `https://api.groq.com/openai/v1` | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Mistral AI | `https://api.mistral.ai/v1` | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Cohere | `https://api.cohere.com/v2` | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Kilo Code | `https://api.kilo.ai/api/gateway` | <a href="https://kilo.ai" target="_blank" rel="noopener">Get Key →</a> | No |
| Ollama Cloud | `https://ollama.com/v1` | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| OpenCode Zen | `https://opencode.ai/zen/v1` | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Cerebras | `https://api.cerebras.ai/v1` | <a href="https://cloud.cerebras.ai/" target="_blank" rel="noopener">Get Key →</a> | No |
| Aion Labs | `https://api.aionlabs.ai/v1` | <a href="https://www.aionlabs.ai" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Hugging Face | `https://router.huggingface.co/v1` | <a href="https://huggingface.co/settings/tokens" target="_blank" rel="noopener">Get Key →</a> | No |
| Agnes AI | `https://apihub.agnes-ai.com/v1` | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Alibaba Cloud Model Studio | `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` | <a href="https://bailian.console.alibabacloud.com/?apiKey=1" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Gonka Broker | `https://proxy.gonkabroker.com/v1` | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Get Key →</a> | No |
| Z AI (Zhipu AI) | `https://open.bigmodel.cn/api/paas/v4` | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Get Key →</a> | No |
| SambaNova | `https://api.sambanova.ai/v1` | <a href="https://cloud.sambanova.ai/apis" target="_blank" rel="noopener">Get Key →</a> | Registration |
| SiliconFlow | `https://api.siliconflow.cn/v1` | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">Get Key →</a> | Registration |
| xAI | `https://api.x.ai/v1` | <a href="https://console.x.ai" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Chutes.ai | `https://llm.chutes.ai/v1` | <a href="https://chutes.ai/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Glhf.chat | `https://glhf.chat/api/openai/v1` | <a href="https://glhf.chat/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| AI21 Labs | `https://api.ai21.com/studio/v1` | <a href="https://studio.ai21.com/account/api-key" target="_blank" rel="noopener">Get Key →</a> | Registration |
| DeepSeek | `https://api.deepseek.com/v1` | <a href="https://platform.deepseek.com/api_keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Nscale | `https://inference.api.nscale.com/v1` | <a href="https://console.nscale.com/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Nebius | `https://api.studio.nebius.com/v1` | <a href="https://studio.nebius.com/settings/api-keys" target="_blank" rel="noopener">Get Key →</a> | Registration |
| X-APIKEY | `https://api.x-apikey.com/v1` | <a href="https://x-apikey.com/free-token" target="_blank" rel="noopener">Get Key →</a> | No |
<!-- END_QUICK_REF -->

## Best Free Models by Provider

<!-- BEGIN_BEST_MODELS -->
| Provider | Best Free Model | Model ID | Max Context | Rate Limit |
|---|---|---|---|---|
| NVIDIA NIM | z-ai/glm-5.3-flash | `z-ai/glm-5.3-flash` | 1M | Up to 40 RPM |
|  | moonshotai/kimi-k3.1-pro | `moonshotai/kimi-k3.1-pro` | 1M | Up to 40 RPM |
|  | deepseek-ai/deepseek-v4.1-flash | `deepseek-ai/deepseek-v4.1-flash` | 1M | Up to 40 RPM |
| ModelScope | Qwen/Qwen3.8-Flash-Next | `Qwen/Qwen3.8-Flash-Next` | 8K | 2,000 RPD total; <=500 RPD/model (dynamic) |
|  | deepseek-ai/DeepSeek-V4.1-Flash | `deepseek-ai/DeepSeek-V4.1-Flash` | 8K | 2,000 RPD total; <=500 RPD/model (dynamic) |
|  | Qwen/Qwen3.8-27B | `Qwen/Qwen3.8-27B` | 8K | 2,000 RPD total; <=500 RPD/model (dynamic) |
| Cloudflare Workers AI | @cf/deepseek-ai/deepseek-v4.1-flash-1214 | `@cf/deepseek-ai/deepseek-v4.1-flash-1214` | 8K | 10K neurons/day (shared) |
|  | @cf/qwen/qwen3.8-27b | `@cf/qwen/qwen3.8-27b` | 8K | 10K neurons/day (shared) |
|  | @cf/google/gemma-4-26b-a4b-it | `@cf/google/gemma-4-26b-a4b-it` | 256K | 10K neurons/day (shared) |
|  | @cf/openai/gpt-oss-120b | `@cf/openai/gpt-oss-120b` | 128K | 10K neurons/day (shared) |
| OpenRouter | Z.ai: GLM 5.3 (free) | `z-ai/glm-5.3:free` | 1M | 200 req/day (free tier) |
|  | Crouton Alpha | `stealth/crouton-alpha` | 1M | 200 req/day (free tier) |
|  | NVIDIA: Nemotron 3 Ultra (free) | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | 200 req/day (free tier) |
| Google Gemini | Gemini Helium | `gemini-helium` | 1M | Varies by model and account |
|  | Gemini 4 Hydrogen | `gemini-4-hydrogen` | 1M | Varies by model and account |
|  | Gemini 3.8 Flash | `gemini-3.8-flash` | 1M | See provider |
| LLM7.io | DeepSeek-V4-Flash-0731 | `DeepSeek-V4-Flash-0731` | 400K | 60 RPM, 250 req/hr (free token) |
|  | GLM-5.3-Flash | `glm-5.3-flash` | 1M | 60 RPM, 250 req/hr (free token) |
|  | GLM-5.2 | `glm-5.2` | 1M | 60 RPM, 250 req/hr (free token) |
| OVHcloud AI Endpoints | Qwen3.8-27B | `qwen3.8-27b` | 262K | 2 RPM (anonymous) |
|  | Qwen3.6-27B | `qwen3.6-27b` | 262K | 2 RPM (anonymous) |
|  | Qwen3.5-397B-A17B | `qwen3.5-397b-a17b` | 262K | 2 RPM (anonymous) |
| Groq | qwen/qwen3.8-27b | `qwen/qwen3.8-27b` | 131K | 10 RPM, 100 RPD, 8,000 TPM, 200,000 TPD |
|  | openai/gpt-oss-120b | `openai/gpt-oss-120b` | 131K | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
|  | openai/gpt-oss-20b | `openai/gpt-oss-20b` | 131K | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
| Mistral AI | Mistral Medium 3.5 (128B) | `mistral-medium-3-5-128b` | 256K | ~1 RPS, 500K TPM |
|  | Codestral | `codestral` | 128K | ~1 RPS, 500K TPM |
|  | Mistral Small 4 | `mistral-small-4` | 256K | ~1 RPS, 500K TPM |
| Cohere | Command R+ | `command-r` | 128K | 20 RPM |
|  | Command R7B | `command-r7b` | 128K | 20 RPM |
|  | Command A (111B) | `command-a-111b` | 256K | 20 RPM |
| Kilo Code | recursive/flint-v1.0:free | `recursive/flint-v1.0:free` | 262K | 200 req/hr |
|  | xingchen-agi/xing4.0-29b-a4b:free | `xingchen-agi/xing4.0-29b-a4b:free` | 262K | 200 req/hr |
|  | nvidia/nemotron-3-ultra-550b-a55b:free | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | 200 req/hr |
| Ollama Cloud | deepseek-v4-pro:0813 | `deepseek-v4-pro:0813` | 1M | Session/weekly limits (unpublished) |
|  | minimax-m3 | `minimax-m3` | 512K | Session/weekly limits (unpublished) |
| OpenCode Zen | glm-5.2 | `glm-5.2` | 1M | Varies |
|  | deepseek-v4-flash | `deepseek-v4-flash` | 1M | Varies |
|  | glm-5 | `glm-5` | 205K | Varies |
| Cerebras | <a href="https://freellms.org/models/cerebras/llama3-1-70b" target="_blank" rel="noopener">Llama 3.1 70B</a> | `llama3.1-70b` | 131K | See provider |
|  | <a href="https://freellms.org/models/cerebras/gpt-oss-120b" target="_blank" rel="noopener">gpt-oss-120b</a> | `gpt-oss-120b` | 131K | 5 RPM, 30K TPM, 1M TPD |
| Aion Labs | aion-labs-aion-3-0 | `aion-labs-aion-3-0` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-3-0-mini | `aion-labs-aion-3-0-mini` | 128K | 15 RPM, 20K TPD |
|  | aion-labs-aion-2-0 | `aion-labs-aion-2-0` | 128K | 15 RPM, 20K TPD |
| Hugging Face | <a href="https://freellms.org/models/hugging-face/meta-llama-3-1-8b-instruct" target="_blank" rel="noopener">Meta-Llama-3.1-8B-Instruct</a> | `meta-llama/Llama-3.1-8B-Instruct` | 128K | Credit-metered |
|  | <a href="https://freellms.org/models/hugging-face/gemma-3-4b-it" target="_blank" rel="noopener">gemma-3-4b-it</a> | `google/gemma-3-4b-it` | 131K | Credit-metered |
|  | <a href="https://freellms.org/models/hugging-face/qwen2-5-coder-7b-instruct" target="_blank" rel="noopener">Qwen2.5-Coder-7B-Instruct</a> | `Qwen/Qwen2.5-Coder-7B-Instruct` | 131K | Credit-metered |
| Agnes AI | agnes-3.0-flash | `agnes-3.0-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-2.5-flash | `agnes-2.5-flash` | 256K | Dynamic (30 RPM) |
|  | agnes-video-2.5-flash | `agnes-video-2.5-flash` | 4K | 2 RPM |
| Alibaba Cloud Model Studio | Qwen3-Max | `qwen3-max` | 128K | Tiered by region |
|  | Qwen3-Plus | `qwen3-plus` | 1M | Tiered by region |
|  | Qwen3-VL-Plus | `qwen3-vl-plus` | 128K | Tiered by region |
| Gonka Broker | zai-org/GLM-5.3-Flash | `zai-org-glm-5-3-flash` | 400K | ~1M tokens/month (shared, varies by model) |
|  | deepseek-ai/DeepSeek-V4-Flash-0731 | `deepseek-ai-deepseek-v4-flash-0731` | 400K | ~1M tokens/month (shared, varies by model) |
|  | MiniMaxAI/MiniMax-M2.7 | `minimaxai-minimax-m2-7` | 200K | ~1M tokens/month (shared, varies by model) |
| Z AI (Zhipu AI) | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-7-flash" target="_blank" rel="noopener">GLM-4.7-Flash</a> | `glm-4.7-flash` | 200K | 1 concurrent request |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-5-flash" target="_blank" rel="noopener">GLM-4.5-Flash</a> | `glm-4.5-flash` | 128K | 1 concurrent request |
|  | <a href="https://freellms.org/models/z-ai-zhipu-ai/glm-4-6v-flash" target="_blank" rel="noopener">GLM-4.6V-Flash</a> | `glm-4.6v-flash` | 128K | 1 concurrent request |
| SambaNova | <a href="https://freellms.org/models/sambanova/deepseek-v3-1" target="_blank" rel="noopener">DeepSeek-V3.1</a> | `DeepSeek-V3.1` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/deepseek-v3-2-preview" target="_blank" rel="noopener">DeepSeek-V3.2 (Preview)</a> | `DeepSeek-V3.2` | 128K | 20 RPM, 20 RPD, 200K TPD |
|  | <a href="https://freellms.org/models/sambanova/minimax-m2-7" target="_blank" rel="noopener">MiniMax-M2.7</a> | `MiniMax-M2.7` | 128K | 20 RPM, 20 RPD, 200K TPD |
| SiliconFlow | XingChenAGI/Xing4.0-29B | `xingchenagi-xing4-0-29b` | N/A | See provider |
|  | tencent/Hunyuan-MT-7B | `tencent-hunyuan-mt-7b` | N/A | See provider |
| xAI | grok-4.3 | `grok-4-3` | 1M | Credit-based |
|  | grok-4.1-fast | `grok-4-1-fast` | 2M | Credit-based |
|  | grok-3-mini | `grok-3-mini` | 131K | Credit-based |
| Chutes.ai | <a href="https://freellms.org/models/chutes-ai/deepseek-ai-deepseek-r1" target="_blank" rel="noopener">DeepSeek-R1</a> | `deepseek-ai/DeepSeek-R1` | 131K | Community-powered, no hard cap |
|  | <a href="https://freellms.org/models/chutes-ai/meta-llama-meta-llama-3-1-70b-instruct" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Community-powered, no hard cap |
| Glhf.chat | <a href="https://freellms.org/models/glhf-chat/meta-llama-meta-llama-3-1-70b-instruct-2" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Unlimited for free models |
|  | <a href="https://freellms.org/models/glhf-chat/mistralai-mixtral-8x7b-instruct-v0-1" target="_blank" rel="noopener">Mixtral 8x7B</a> | `mistralai/Mixtral-8x7B-Instruct-v0.1` | 32K | Unlimited for free models |
| AI21 Labs | Jamba Large 1.7 | `jamba-large-1.7` | 256K | 200 RPM, 10 RPS |
|  | Jamba Mini 2 | `jamba-mini-2` | 256K | 200 RPM, 10 RPS |
| DeepSeek | deepseek-chat (V3.2) | `deepseek-chat` | 128K | Dynamic |
|  | deepseek-reasoner (R1) | `deepseek-reasoner` | 128K | Dynamic |
| Nscale | Llama-3.3-70B-Instruct | `llama-3-3-70b-instruct` | 128K | Fair-use |
|  | DeepSeek-R1-Distill-Llama-70B | `deepseek-r1-distill-llama-70b` | 128K | Fair-use |
| Nebius | Qwen3-235B-A22B | `Qwen/Qwen3-235B-A22B` | 128K | Tier-based |
<!-- END_BEST_MODELS -->



### 🖥️ Local / Self-Hosted (Unlimited, Private, Free Forever)

| Tool | Type | Highlights |
|---|---|---|
| <a href="https://ollama.com" target="_blank" rel="noopener">Ollama</a> | CLI + API | 100+ models, GPU acceleration, OpenAI-compatible endpoint |
| <a href="https://lmstudio.ai" target="_blank" rel="noopener">LM Studio</a> | Desktop GUI | Any GGUF model, built-in model browser, offline |
| <a href="https://github.com/ggerganov/llama.cpp" target="_blank" rel="noopener">llama.cpp</a> | C/C++ engine | Runs any GGUF, minimal dependencies |
| <a href="https://gpt4all.io" target="_blank" rel="noopener">GPT4All</a> | Desktop app | CPU-only, no GPU required, open source |
| <a href="https://jan.ai" target="_blank" rel="noopener">Jan.ai</a> | Desktop app | Privacy-focused, 100% offline ChatGPT alternative |
| <a href="https://github.com/LostRuins/koboldcpp" target="_blank" rel="noopener">KoboldCpp</a> | Single executable | Optimized for creative writing, GGUF |

---

## Top Free Models (by Weekly Usage)

Data from freellms.org, updated daily via API monitoring.

<!-- BEGIN_TOP_MODELS -->
| Model | Provider | Context | Weekly Usage |
|---|---|---|---|
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Crouton Alpha</a> | OpenRouter | 1M | 4.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (free)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (free)</a> | OpenRouter | 1M | 3.3T tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Dots Studio: Dots3-Note Preview (free)</a> | OpenRouter | 512K | 737.6B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Tinsel Alpha</a> | OpenRouter | 1M | 685.8B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Lightning (free)</a> | OpenRouter | 1M | 446.0B tokens |
| <a href="https://freellms.org/providers/groq" target="_blank" rel="noopener">GPT-OSS 120B</a> | Groq | 131K | 440.5B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Recursive: Flint 1.1 (free)</a> | OpenRouter | 262K | 347.3B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Nano Omni (free)</a> | OpenRouter | 256K | 216.8B tokens |
| <a href="https://freellms.org/providers/openrouter" target="_blank" rel="noopener">Recursive: Flint (free)</a> | OpenRouter | 262K | 191.9B tokens |
<!-- END_TOP_MODELS -->

## Toolkit in This Repository

The tables above are the front door. The repo also ships data files and runnable starters that work against the free endpoints listed here:

| Resource | What it gives you | Open |
|:---|:---|:---|
| 📊 Data | `data/providers.json` and `data/models.json` — base URLs, key pages, context sizes, limits and verification flags from the freellms.org catalogue | [`data/`](data/) |
| 🧩 Protocol matrix | Which providers speak Chat Completions, Responses, Gemini native or Cloudflare's run API, and the model each row was tested with | [`docs/compatibility.md`](docs/compatibility.md) |
| 🤖 Agent skill | `skills/freellms/SKILL.md` — teaches an AI assistant to answer free-LLM questions from this repo | [`skills/freellms/SKILL.md`](skills/freellms/SKILL.md) |
| 🧱 Framework starters | Nine copy-paste guides: LangChain (Python & JS), LlamaIndex, LiteLLM, Pydantic AI, OpenAI Agents SDK, Vercel AI SDK, CrewAI, smolagents | [`code-examples/frameworks/`](code-examples/frameworks/README.md) |
| 🛠️ Starter apps | Six single-file Python apps: commit messages, code review, release notes, JSON extraction, RSS digest, doc search | [`apps/`](apps/README.md) |
| 📝 Repo policies | Changelog, contribution guide, code of conduct and security policy | [`CHANGELOG.md`](CHANGELOG.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md) |

---

## Repository Structure

```
freellms/
├── README.md                    ← Complete provider directory & code examples
├── README.zh-CN.md              ← 简体中文 translation
├── README.zh-TW.md              ← 繁體中文 translation
├── README.ja.md                 ← 日本語 translation
├── README.ko.md                 ← 한국어 translation
├── README.es.md                 ← Español translation
├── README.la.md                 ← Latine translation
├── data/
│   ├── providers.json           ← Provider catalogue (base URL, key page, tier, protocols)
│   └── models.json              ← Model catalogue (context, limits, score, verification)
├── docs/
│   └── compatibility.md         ← Protocol support matrix (Chat Completions, Responses, Gemini…)
├── skills/
│   └── freellms/SKILL.md        ← Agent skill for free-LLM questions
├── code-examples/
│   ├── claude-code.md
│   ├── cursor.md
│   ├── codex.md
│   └── frameworks/              ← 9 framework starters (LangChain, LlamaIndex, LiteLLM…)
├── apps/                        ← 6 single-file starter apps (commit-msg, code-review…)
├── scripts/
│   └── validate_repo.py         ← Repository consistency checks
├── assets/                      ← Static assets (provider logo marquee)
├── .github/                     ← Issue/PR templates, workflows & funding config
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE                      ← MIT
```

> For the full structured dataset with 330 models and daily updates, visit **<a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a>**.

---

## FAQ

### Are these APIs really free?

Yes — the list separates providers into **permanently free tiers** and **renewable credits** (see the [Provider Directory](#provider-directory)). Every entry shows exactly what's required — credit card, phone verification, or just registration — so there are no surprises at sign-up.

### Do I need a credit card?

Most permanently free providers do **not** require one. Providers that do are clearly marked in the [Provider Directory](#provider-directory) table — look for the "Credit Card?" column before signing up.

### How often is the data updated?

Daily. The provider directory, base URLs, and rate limits are refreshed automatically from <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> — see the "Data refreshed daily" badge at the top of this page.

### Which model should I start with?

[Groq](https://console.groq.com/keys) is the usual first pick: no credit card, 30 RPM free tier. For the strongest free models overall, see [Best Free Models by Provider](#best-free-models-by-provider) and [Top Free Models (by Weekly Usage)](#top-free-models-by-weekly-usage).

### Can I use these APIs with my own tools?

Yes — every provider exposes an **OpenAI-compatible endpoint**, so any tool that accepts `baseURL` + `apiKey` works. See [Quick Start](#quick-start--use-any-free-api-in-30-seconds) and the ready-made configs for Claude Code, Cursor, Codex, and more in `code-examples/`.

### I found a new free API. How do I add it?

Open a [submission issue](https://github.com/freellms/awesome-freellm-apis/issues/new?template=submit_api.yml) or submit a PR following the [Contributing](#contributing) guide — a genuine free tier and a working API key link are required.

---

## Related Projects

Looking for more free LLM API resources, AI agent tools, and API proxy gateways? Here are similar open-source projects and directories in the free AI API ecosystem. All links below route to the unified directory at <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a>.

| Project | Keywords | Description |
|---|---|---|
| <a href="https://freellms.org/" target="_blank" rel="noopener">awesome-free-llm-apis</a> | free llm api, awesome free ai api, free large language model api | A curated list of permanently free LLM APIs — rate limits, context windows, and one-click configs for 29 providers. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">free-llm-api-resources</a> | free llm api resources, free inference api, free ai api list | A community-maintained directory of free LLM inference resources accessible via API, with quota and verification details. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">FreeLLMAPI</a> | freellm api, free openai compatible api, unified free llm endpoint | An OpenAI-compatible endpoint aggregating 16+ free LLM providers with ~1.7B tokens/month of free inference. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome-LLM-Apps</a> | free ai agent, awesome llm apps, free ai tools | A collection of 200+ open-source LLM apps and AI agent projects — assistants, chatbots, and automation workflows. |
| <a href="https://freellms.org/" target="_blank" rel="noopener">Awesome AI Agents</a> | ai proxy, free ai agent gateway, autonomous agent api | A curated list of AI autonomous agent frameworks, tools, and research — covering agent orchestration and API proxy patterns. |

> **Note:** <a href="https://freellms.org/" target="_blank" rel="noopener">freellms.org</a> consolidates all of the above — free API directory, comparison tools, config generator, and daily-updated model data — in one place.

---

## Contributing

We welcome contributions!

- **Add a missing free model** — Open an <a href="https://github.com/freellms/freellms/issues" target="_blank" rel="noopener">issue</a> or submit a PR
- **Fix inaccurate data** — Rate limits change, providers graduate. PRs welcome
- **Add a config snippet** — Have a working config for a tool we don't cover? Add it to `code-examples/`

### Criteria for inclusion

A model belongs in this list if:
1. The provider explicitly offers a **free tier** (not just a trial credit)
2. The API is **publicly accessible** (no waitlist, closed beta, or reverse-engineering)
3. For trial credits: clearly labeled and minimum $1 credit value

---

## Links

- 🌐 **Live site**: <a href="https://freellms.org" target="_blank" rel="noopener">freellms.org</a> — search, compare, config generator
- 🔑 **API key directory**: <a href="https://freellms.org/free-llm-api-keys" target="_blank" rel="noopener">freellms.org/free-llm-api-keys</a>
- ⚙️ **Config generator**: <a href="https://freellms.org/config" target="_blank" rel="noopener">freellms.org/config</a>
- 📊 **Compare models**: <a href="https://freellms.org/compare" target="_blank" rel="noopener">freellms.org/compare</a>

## License

MIT © <a href="https://github.com/freellms" target="_blank" rel="noopener">freellms</a>

---

<p align="center">
  <sub>Last updated: <!-- AUTO_LAST_UPDATED -->
2026-12-20
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
