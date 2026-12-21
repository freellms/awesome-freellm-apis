# Protocol compatibility

Which free endpoints speak which wire protocol, based on the live checks published with the directory on [freellms.org](https://freellms.org).

A green check means a request in that protocol answered (HTTP 2xx) on the date of the check; a dash means the protocol has not been confirmed for that provider. Anything not marked here still usually works through the OpenAI-style Chat Completions URL shown on the provider page.

| Provider | Base URL | Tested model | Chat Completions | Responses | Anthropic Messages | Gemini native |
|:---|:---|:---|:---:|:---:|:---:|:---:|
| [Agnes AI](https://freellms.org/providers/agnes-ai) | `https://apihub.agnes-ai.com/v1` | `agnes-2.0-flash` | ✅ | ✅ | — | — |
| [Aion Labs](https://freellms.org/providers/aion-labs) | `https://api.aionlabs.ai/v1` | not tested yet | — | — | — | — |
| [Cerebras](https://freellms.org/providers/cerebras) | `https://api.cerebras.ai/v1` | `gpt-oss-120b` | ✅ | — | — | — |
| [Chutes.ai](https://freellms.org/providers/chutes-ai) | `https://llm.chutes.ai/v1` | not tested yet | — | — | — | — |
| [Cloudflare Workers AI](https://freellms.org/providers/cloudflare-workers-ai) | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | `@cf/meta/llama-3.1-8b-instruct-fp8-fast` | ✅ | — | — | — |
| [Cohere](https://freellms.org/providers/cohere) | `https://api.cohere.com/v2` | not tested yet | — | — | — | — |
| [Glhf.chat](https://freellms.org/providers/glhf-chat) | `https://glhf.chat/api/openai/v1` | not tested yet | — | — | — | — |
| [Google Gemini](https://freellms.org/providers/google-gemini) | `https://generativelanguage.googleapis.com/v1beta` | `gemini-2.5-flash` | ✅ | — | — | ✅ |
| [Grok (xAI)](https://freellms.org/providers/grok-xai) | `https://api.x.ai/v1` | not tested yet | — | — | — | — |
| [Groq](https://freellms.org/providers/groq) | `https://api.groq.com/openai/v1` | `llama-3.1-8b-instant` | ✅ | ✅ | — | — |
| [Hugging Face](https://freellms.org/providers/hugging-face) | `https://router.huggingface.co/v1` | `meta-llama/Llama-3.1-8B-Instruct` | ✅ | ✅ | — | — |
| [Kilo Code](https://freellms.org/providers/kilo-code) | `https://api.kilo.ai/api/gateway` | not tested yet | — | — | — | — |
| [LLM7.io](https://freellms.org/providers/llm7-io) | `https://api.llm7.io/v1` | `codestral-latest` | ✅ | — | — | — |
| [Mistral AI](https://freellms.org/providers/mistral-ai) | `https://api.mistral.ai/v1` | `open-mistral-nemo` | ✅ | — | — | — |
| [ModelScope](https://freellms.org/providers/modelscope) | `https://api-inference.modelscope.cn/v1` | `Qwen/Qwen3.5-27B` | ✅ | ✅ | — | — |
| [NVIDIA NIM](https://freellms.org/providers/nvidia-nim) | `https://integrate.api.nvidia.com/v1` | `meta/llama-3.1-8b-instruct` | ✅ | — | — | — |
| [Ollama Cloud](https://freellms.org/providers/ollama-cloud) | `https://ollama.com/v1` | not tested yet | — | — | — | — |
| [OpenCode Zen](https://freellms.org/providers/opencode) | `https://opencode.ai/zen/v1` | `big-pickle` | ✅ | — | — | — |
| [OpenRouter](https://freellms.org/providers/openrouter) | `https://openrouter.ai/api/v1` | `moonshotai/kimi-k2.6` | ✅ | ✅ | — | — |
| [OVHcloud AI Endpoints](https://freellms.org/providers/ovhcloud-ai-endpoints) | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | not tested yet | — | — | — | — |
| [SambaNova](https://freellms.org/providers/sambanova) | `https://api.sambanova.ai/v1` | `DeepSeek-V3.1` | ✅ | — | — | — |
| [SiliconFlow](https://freellms.org/providers/siliconflow) | `https://api.siliconflow.cn/v1` | `Qwen/Qwen2.5-7B-Instruct` | ✅ | — | — | — |
| [Z AI (Zhipu AI)](https://freellms.org/providers/z-ai-zhipu-ai) | `https://open.bigmodel.cn/api/paas/v4` | `glm-4-flash` | ✅ | — | — | — |

## What the protocols mean

- **Chat Completions** — `POST /chat/completions`; the format almost every OpenAI-compatible SDK and chat UI expects.
- **Responses** — `POST /responses`; OpenAI's newer API shape, used by the Codex CLI and the OpenAI Agents SDK.
- **Anthropic Messages** — `POST /v1/messages`; required by Claude Code and other tools built on the Anthropic SDK.
- **Gemini native** — Google's `generateContent` family; Gemini SDKs call this directly instead of an OpenAI-compatible wrapper.

## Turning a provider endpoint into another protocol

[freellms.org/config/](https://freellms.org/config) lists ready-to-paste settings for coding tools, including which providers (or gateways) accept the Anthropic Messages format when a tool insists on it. Export buttons on every provider and model page also build deep links for CC Switch, Cherry Studio, LobeChat, NextChat, DeepChat, AionUi, AI as Workspace, AMA and OpenCat.

> Checks run at different dates and free tiers change without notice. Treat this table as a starting point: the provider page linked above is the place to confirm limits and status.
