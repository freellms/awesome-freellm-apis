# LangChain (Python) on a free endpoint

Point `ChatOpenAI` at any OpenAI-compatible free provider. The example uses Groq.

```bash
pip install langchain-openai
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import os

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="llama-3.3-70b-versatile",          # any model_id from data/models.json
    base_url="https://api.groq.com/openai/v1",  # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
    temperature=0.2,
)

messages = [
    SystemMessage(content="You answer in one short paragraph."),
    HumanMessage(content="What is a token, in plain words?"),
]
print(llm.invoke(messages).content)
```

## Streaming

```python
for chunk in llm.stream("List three uses for a small language model."):
    print(chunk.content, end="", flush=True)
```

## Notes

- `base_url` (not `openai_api_base`) is the current argument name in `langchain-openai`.
- Works with every provider whose `openai_compatible` flag is true; swap `model`, `base_url` and the env var.
- For tool calling, pass `llm.bind_tools([...])` — check that the model row's `modalities` and the provider page mention function calling first.
- If you prefer the Responses API and the provider has `openai_responses` in `verified_protocols`, add `use_responses_api=True`.

Back to [framework starters](README.md).