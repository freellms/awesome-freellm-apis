# LiteLLM on a free endpoint

LiteLLM speaks to 100+ providers behind one `completion()` call. For a free OpenAI-compatible endpoint, prefix the model with `openai/` and pass `api_base`.

```bash
pip install litellm
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```python
import os

from litellm import completion

response = completion(
    model="openai/llama-3.3-70b-versatile",     # openai/<model_id from data/models.json>
    api_base="https://api.groq.com/openai/v1",    # provider base_url from data/providers.json
    api_key=os.environ["GROQ_API_KEY"],
    messages=[{"role": "user", "content": "Name three things an HTTP 429 tells you."}],
)
print(response.choices[0].message.content)
```

## Fallback chain across two free providers

```python
response = completion(
    model="openai/llama-3.3-70b-versatile",
    api_base="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
    messages=[{"role": "user", "content": "Summarise the CAP theorem in two lines."}],
    fallbacks=["openai/gpt-oss-120b"],
)

# If you want per-deployment credentials for the fallback, declare both in a config file instead:
# model_list:
#   - model_name: primary
#     litellm_params: { model: openai/llama-3.3-70b-versatile, api_base: https://api.groq.com/openai/v1, api_key: env/GROQ_API_KEY }
#   - model_name: backup
#     litellm_params: { model: openai/gemini-2.5-flash, api_base: https://generativelanguage.googleapis.com/v1beta/openai, api_key: env/GEMINI_API_KEY }
```

## Notes

- The `openai/` prefix routes the call through LiteLLM's OpenAI-compatible handler; without it LiteLLM tries to guess the provider from the model name and fails.
- `api_base` is the parameter name (not `base_url`).
- A LiteLLM proxy (`litellm --config config.yaml`) in front of several free keys gives you one local endpoint with retries, budgets and logging.

Back to [framework starters](README.md).