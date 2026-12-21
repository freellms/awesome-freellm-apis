# smolagents (Hugging Face) on a free endpoint

`OpenAIServerModel` lets smolagents talk to any server that implements the OpenAI Chat Completions API. A free provider is enough to run a code-writing agent.

```bash
pip install smolagents openai
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import os

from smolagents import CodeAgent, OpenAIServerModel

model = OpenAIServerModel(
    model_id="llama-3.3-70b-versatile",         # model_id from data/models.json
    api_base="https://api.groq.com/openai/v1",     # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
)

agent = CodeAgent(tools=[], model=model, max_steps=4)
answer = agent.run(
    "A CSV file has 12 rows and 3 columns. Write Python that prints the mean of each numeric column."
)
print(answer)
```

## Add a tool the agent can call

```python
from smolagents import tool


@tool
def word_frequency(text: str, word: str) -> int:
    """Count how many times `word` appears in `text`.

    Args:
        text: The text to search.
        word: The word to count.
    """
    return text.lower().split().count(word.lower())


agent_with_tool = CodeAgent(tools=[word_frequency], model=model, max_steps=4)
print(agent_with_tool.run("How many times does 'free' appear in: free models, free keys, free tiers?"))
```

## Notes

- `CodeAgent` writes and executes Python locally — review generated code, or use `ToolCallingAgent` if you only want tool calls without code execution.
- Prefer a model with reliable code generation and tool calling; check the model's chips and provider page.
- Free-tier rate limits can cut a long agent loop short — `max_steps` keeps runs bounded.

Back to [framework starters](README.md).