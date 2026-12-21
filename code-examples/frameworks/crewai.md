# CrewAI on a free endpoint

CrewAI routes model calls through LiteLLM under the hood, so a free OpenAI-compatible provider is just a `base_url` + `api_key` on the `LLM` object. Prefix the model with `openai/` so LiteLLM keeps using the OpenAI-compatible path.

```bash
pip install crewai
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import os

from crewai import Agent, Crew, LLM, Process, Task

free_llm = LLM(
    model="openai/llama-3.3-70b-versatile",    # openai/<model_id from data/models.json>
    base_url="https://api.groq.com/openai/v1",    # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
    temperature=0.3,
)

planner = Agent(
    role="Release planner",
    goal="Turn a changelog into a short release brief",
    backstory="You write crisp release notes for developers and never invent features.",
    llm=free_llm,
    verbose=False,
)

summarise = Task(
    description=(
        "Write a 4-bullet release brief from these notes: "
        "added CSV export, fixed a login redirect loop, raised the free rate limit, deprecated v1 webhooks."
    ),
    expected_output="Four bullets, each under 15 words.",
    agent=planner,
)

crew = Crew(agents=[planner], tasks=[summarise], process=Process.sequential)
print(crew.kickoff())
```

## Notes

- `model="openai/..."` matters: it tells LiteLLM to treat the model as OpenAI-compatible and use your `base_url`.
- Two-agent crews work the same way — build a second `Agent` with the same `free_llm` and add its `Task` to the list.
- CrewAI's verbose logs can be noisy on free tiers; keep `verbose=False` unless debugging.

Back to [framework starters](README.md).