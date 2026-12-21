# LlamaIndex on a free endpoint

`OpenAILike` is LlamaIndex's adapter for servers that imitate the OpenAI API — exactly what most free providers expose.

```bash
pip install llama-index-llms-openai-like
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import os

from llama_index.llms.openai_like import OpenAILike

llm = OpenAILike(
    model="llama-3.3-70b-versatile",            # any model_id from data/models.json
    api_base="https://api.groq.com/openai/v1",    # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
    is_chat_model=True,
    is_function_calling_model=False,              # flip to True when the provider supports tools
    context_window=131072,                        # match the model row's context_tokens
)

print(llm.complete("Give me a one-line summary of retrieval-augmented generation."))
```

## Use it inside a chat engine

```python
from llama_index.core.chat_engine import SimpleChatEngine

engine = SimpleChatEngine.from_defaults(llm=llm)
print(engine.chat("What can I ask a free LLM endpoint to do?"))

# follow-up uses the conversation history kept by the engine
print(engine.chat("Give one concrete example of that."))
```

## Notes

- `context_window` only affects how LlamaIndex truncates prompts; it does not change the provider's limit — take the value from `data/models.json`.
- Setting `is_function_calling_model` honestly avoids tool-call errors on providers that only do plain Chat Completions.
- Every provider with `openai_compatible: true` works here; switch `api_base`, `model` and the key.

Back to [framework starters](README.md).