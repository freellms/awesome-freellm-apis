# Rate limits and 429 responses

Every free tier has a ceiling. Most providers count requests per minute (RPM), tokens per minute (TPM), and requests per day (RPD) at the same time, and the first limit you reach decides the error.

## What a 429 looks like

The HTTP status is 429 Too Many Requests. The JSON body usually contains a message naming the limit, and the response often carries a `Retry-After` header telling you how many seconds to wait. Some OpenAI-compatible providers also send `x-ratelimit-remaining-requests` and `x-ratelimit-remaining-tokens` headers on successful responses.

## Handling it

- Read `Retry-After` if present and sleep for that many seconds before retrying.
- If it is missing, back off exponentially: 1 s, 2 s, 4 s, 8 s, then give up after 4 attempts.
- Add a little jitter so parallel workers do not all retry at the same instant.
- Never retry a 401 or 403 — those are key problems, not rate limits.

## Staying under the ceiling

- Reduce the `max_tokens` of each reply; output tokens count toward TPM too.
- Truncate long prompts before sending; old chat history is the usual culprit.
- Batch work during off-peak hours if the provider publishes a daily reset time.
- Spread load over two or three providers and fall back when one returns 429.