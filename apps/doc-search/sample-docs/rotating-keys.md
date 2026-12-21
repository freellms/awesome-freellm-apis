# Rotating API keys

Free API keys get shared, pasted into screenshots, or committed by accident. This note explains a rotation that does not break running clients.

## Steps

1. Create a replacement key in the provider console. Leave the old key active for now.
2. Deploy the new key to one client at a time — environment variable, secret manager, or CI secret.
3. Watch the provider's usage dashboard until the old key shows no requests for an hour (free tiers usually show per-key usage).
4. Revoke the old key in the console.

## If the old key leaked

Create the replacement first, switch clients, then revoke immediately — do not wait for the hourly check. Check the usage dashboard for requests you do not recognise and treat any data those requests could reach as exposed.

## Habits that make rotation easy

- Keep keys in environment variables or a secret manager; never in source files or shell history.
- Store one key per environment (local, CI, production) so revoking one does not take down the others.
- Note the creation date next to each key's name in the console; rotate anything older than 90 days.
- Give each provider key the narrowest scope its console allows (read-only, single project, single model).