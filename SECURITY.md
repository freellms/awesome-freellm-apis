# Security Policy

This repository holds documentation, data files and example code — it does not run a server and does not store API keys. The points below explain what counts as a security issue here and how to report it.

## Supported versions

Only the `main` branch is supported. Fixes go to `main`; there are no release branches.

## Reporting a vulnerability

- **Preferred:** use GitHub's private vulnerability reporting on this repository (Security tab → "Report a vulnerability").
- **Alternative:** email the maintainers at the address on the [freellms.org about page](https://www.freellms.org/about). Please put "security" in the subject.

Please do not open a public issue or pull request for an unfixed problem.

Include: what you found, where (file path or URL), how to reproduce it, and what impact you think it has. A proof of concept helps but is not required.

We aim to acknowledge reports within 5 working days and to agree on a fix timeline with you. This is a volunteer-run project, so these are best-effort targets.

## What is in scope

- Example code in `apps/`, `code-examples/` or `skills/` that leaks credentials, executes untrusted input unsafely, or silently sends data somewhere other than the endpoint the user configured.
- Instructions in the docs that would lead a reader to an insecure setup (for example, recommending keys in source files).
- Scripts in `scripts/` or `.github/` with injection or permission problems.
- A committed secret (key, token, personal email) in this repository's history.

## What is out of scope

- **Problems at the API providers themselves** — report those to the provider through their security or support channel. We only list their endpoints.
- **The freellms.org website infrastructure** — report via the site's about page unless the problem is visible in this repository.
- Rate limits, quotas or models being removed. Those are data accuracy issues; open a normal issue.

## Safe harbour

We will not pursue legal action against researchers who report findings in good faith, stay within the scope above, avoid privacy violations and do not damage the project or its users. Please give us a reasonable time to fix an issue before writing about it publicly.