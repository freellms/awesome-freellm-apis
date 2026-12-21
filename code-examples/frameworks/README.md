# Framework starters — run free LLM APIs inside your stack

Short copy-paste recipes for pointing popular agent and LLM frameworks at a free-tier endpoint from the [freellms.org directory](../../README.md). Every recipe uses the same reference backend — **Groq** (`https://api.groq.com/openai/v1`, model `llama-3.3-70b-versatile`, free, no credit card, key from [console.groq.com/keys](https://console.groq.com/keys)) — so you can compare them side by side. Swap in any provider from [`data/providers.json`](../../data/providers.json) that exposes an OpenAI-compatible base URL.

| Framework | Language | Install | Starter |
|:---|:---|:---|:---|
| [LangChain (Python)](langchain-python.md) | Python | `pip install langchain-openai` | [langchain-python.md](langchain-python.md) |
| [LangChain.js](langchain-js.md) | TypeScript / JavaScript | `npm i @langchain/openai @langchain/core` | [langchain-js.md](langchain-js.md) |
| [LlamaIndex](llamaindex.md) | Python | `pip install llama-index-llms-openai-like` | [llamaindex.md](llamaindex.md) |
| [LiteLLM](litellm.md) | Python | `pip install litellm` | [litellm.md](litellm.md) |
| [Pydantic AI](pydantic-ai.md) | Python | `pip install pydantic-ai` | [pydantic-ai.md](pydantic-ai.md) |
| [OpenAI Agents SDK](openai-agents-sdk.md) | Python | `pip install openai-agents` | [openai-agents-sdk.md](openai-agents-sdk.md) |
| [Vercel AI SDK](vercel-ai-sdk.md) | TypeScript / JavaScript | `npm i ai @ai-sdk/openai-compatible` | [vercel-ai-sdk.md](vercel-ai-sdk.md) |
| [CrewAI](crewai.md) | Python | `pip install crewai` | [crewai.md](crewai.md) |
| [smolagents](smolagents.md) | Python | `pip install smolagents openai` | [smolagents.md](smolagents.md) |

## Before you start

```bash
export GROQ_API_KEY="gsk_..."        # free key from https://console.groq.com/keys
```

Pick a different provider? Copy its `base_url` and `key_url` from `data/providers.json` and choose a `model_id` from `data/models.json`. Two things decide whether a framework works with a provider:

1. **OpenAI-compatible Chat Completions** — nearly all of them accept a custom `base_url` (or `api_base` / `baseURL`), so any provider whose `openai_compatible` flag is `true` fits.
2. **Responses API** — a few newer SDKs default to `/responses`; look for a chat-completions switch (shown in each recipe) unless the provider has `openai_responses` in `verified_protocols` ([compatibility table](../../docs/compatibility.md)).

When a provider throttles you, switch `base_url` and `model` to a second row from the directory — nothing else in the code changes.

> Recipes are minimal on purpose: one file, one request, no hidden agent loop. Add tools, memory or streaming once the first call answers.