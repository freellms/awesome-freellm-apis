# Vercel AI SDK on a free endpoint

Use `@ai-sdk/openai-compatible` to register any OpenAI-compatible free provider as a custom provider, then call it with the regular `generateText` / `streamText` helpers.

```bash
npm install ai @ai-sdk/openai-compatible
export GROQ_API_KEY="gsk_..."   # https://console.groq.com/keys
```

```ts
// chat.mjs — run with: node chat.mjs  (Node 18+)
import { createOpenAICompatible } from "@ai-sdk/openai-compatible";
import { generateText, streamText } from "ai";

const freeProvider = createOpenAICompatible({
  name: "groq",
  baseURL: "https://api.groq.com/openai/v1", // provider base_url from data/providers.json
  apiKey: process.env.GROQ_API_KEY,
});

const model = freeProvider("llama-3.3-70b-versatile"); // model_id from data/models.json

const { text, usage } = await generateText({
  model,
  prompt: "Explain what a rate limit is to a new developer, in two sentences.",
});
console.log(text);
console.log("tokens:", usage.totalTokens);

const stream = streamText({ model, prompt: "Write a haiku about HTTP 429." });
for await (const chunk of stream.textStream) process.stdout.write(chunk);
```

## Notes

- The argument order is `createOpenAICompatible({ name, baseURL, apiKey })`, then call the returned function with the model ID.
- `name` is only a label; it must be lowercase and free of spaces.
- Works in Next.js route handlers the same way — export `async function POST(req)` and return `stream.toTextStreamResponse()` for streaming.
- Swap providers by rebuilding the provider object with another `baseURL` from [`data/providers.json`](../../data/providers.json).

Back to [framework starters](README.md).