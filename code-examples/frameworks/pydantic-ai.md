# Pydantic AI on a free endpoint

Give Pydantic AI an `OpenAIProvider` with a custom `base_url` and it runs on any OpenAI-compatible free tier. Typed outputs come from ordinary Pydantic models.

```bash
pip install pydantic-ai
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import os
from typing import Literal

from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider

provider = OpenAIProvider(
    base_url="https://api.groq.com/openai/v1",   # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
)
model = OpenAIModel("llama-3.3-70b-versatile", provider=provider)   # model_id from data/models.json


class Triage(BaseModel):
    topic: Literal["billing", "bug", "feature", "other"]
    urgency: int
    one_line: str


agent = Agent(model, output_type=Triage, system_prompt="Classify short support messages.")

result = agent.run_sync("My API calls started returning 429 after I deployed — help!")
print(result.output)
```

## Plain-text agent with one tool

```python
from pydantic_ai import Agent

assistant = Agent(
    model,
    system_prompt="You answer in one sentence and use the tool for arithmetic.",
)


@assistant.tool_plain
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


print(assistant.run_sync("What is 17.5 times 4?").output)
```

## Notes

- Swap `OpenAIModel` for `OpenAIChatModel` (a subclass) in newer releases — both take `model_name` + `provider`.
- Model names are passed to the provider verbatim; use the row's `model_id`.
- Tool calling needs provider support. Check the provider page or the model's chips before relying on `@agent.tool_plain`.

Back to [framework starters](README.md).