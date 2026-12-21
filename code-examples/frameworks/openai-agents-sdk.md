# OpenAI Agents SDK on a free endpoint

The Agents SDK defaults to OpenAI's Responses API. To use a free provider, hand it an `AsyncOpenAI` client pointed at the provider and an `OpenAIChatCompletionsModel` (which speaks `/chat/completions`). Disable tracing so the SDK does not try to upload traces with a non-OpenAI key.

```bash
pip install openai-agents
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import asyncio
import os

from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled
from openai import AsyncOpenAI

client = AsyncOpenAI(
    base_url="https://api.groq.com/openai/v1",   # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
)
model = OpenAIChatCompletionsModel(
    model="llama-3.3-70b-versatile",              # model_id from data/models.json
    openai_client=client,
)
set_tracing_disabled(True)


def word_count(text: str) -> int:
    """Count the words in a piece of text."""
    return len(text.split())


agent = Agent(
    name="Editor",
    instructions="You are a terse editor. Use the word_count tool when asked about length.",
    model=model,
    tools=[word_count],
)

result = Runner.run_sync(agent, "Count the words in: free APIs make prototypes cheap.")
print(result.final_output)
```

## Async version

```python
async def main() -> None:
    result = await Runner.run(agent, "Rewrite that sentence in a friendlier tone.")
    print(result.final_output)


asyncio.run(main())
```

## Notes

- Pick a model with tool calling if you pass `tools=[...]`; plain chat models still work for instruction-only agents.
- `set_tracing_disabled(True)` avoids trace-upload warnings when the key is not an OpenAI key.
- If a provider lists `openai_responses` in `verified_protocols` ([compatibility table](../../docs/compatibility.md)), you can also use the SDK's default `OpenAIResponsesModel` against its `/responses` endpoint.

Back to [framework starters](README.md).