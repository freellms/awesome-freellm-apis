# LangChain.js on a free endpoint

`@langchain/openai` accepts a custom `configuration.baseURL`, so the same class talks to any OpenAI-compatible free tier.

```bash
npm install @langchain/openai @langchain/core
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```ts
// chat.mjs — run with: node chat.mjs
import { ChatOpenAI } from "@langchain/openai";
import { HumanMessage, SystemMessage } from "@langchain/core/messages";

const llm = new ChatOpenAI({
  model: "llama-3.3-70b-versatile", // any model_id from data/models.json
  apiKey: process.env.GROQ_API_KEY,
  temperature: 0.2,
  configuration: {
    baseURL: "https://api.groq.com/openai/v1", // provider base_url from data/providers.json
  },
});

const reply = await llm.invoke([
  new SystemMessage("Explain things like a patient tutor."),
  new HumanMessage("Why do LLM APIs measure usage in tokens?"),
]);
console.log(reply.content);
```

## Streaming in Node

```ts
const stream = await llm.stream("Suggest three names for a CLI linter.");
for await (const part of stream) process.stdout.write(String(part.content));
```

## Notes

- `configuration.baseURL` is passed straight to the underlying `openai` client; `base_url` at the top level is ignored.
- `.content` may be an array of content blocks when the provider returns multimodal output — `String(reply.content)` is a safe print.
- Swap providers by changing only the three values marked in the comments; see [`data/providers.json`](../../data/providers.json).

Back to [framework starters](README.md).