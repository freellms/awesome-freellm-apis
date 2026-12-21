#!/usr/bin/env python3
"""Draft a commit message from your staged git diff using a free LLM endpoint.

Usage:
    git add -p
    python commit_msg.py              # print the drafted message
    python commit_msg.py --commit     # commit with it after confirming
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys

from openai import OpenAI

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """\
You write git commit messages from a unified diff.

Follow these rules:
- Line 1 is the subject: imperative mood, no trailing period, at most 72 characters.
- If NO_STYLE is False, format the subject as `type(scope): summary` where type is one of \
feat, fix, docs, refactor, perf, test, build, ci, chore; omit `(scope)` when nothing fits.
- Leave a blank line after the subject, then add short `-` bullets only if the change needs explanation.
- Describe what changed and why, based on the diff only. Never invent files, features or tests.
- Reply with the commit message text only. No preamble, no code fences, no quotes.
"""

MAX_DIFF_CHARS = 30_000


def run_git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)


def draft(client: OpenAI, model: str, diff: str, style: str) -> str:
    user = (
        f"NO_STYLE is {style == 'plain'}. STYLE={style}.\n"
        f"Write the commit message for this staged diff:\n\n{diff}"
    )
    resp = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user},
        ],
    )
    text = (resp.choices[0].message.content or "").strip()
    # Some models wrap the answer in a fenced block despite the instructions.
    if text.startswith("```"):
        lines = text.splitlines()
        text = "\n".join(lines[1:-1] if lines[-1].strip() == "```" else lines[1:]).strip()
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Draft a commit message from staged changes.")
    parser.add_argument("--commit", action="store_true", help="commit with the drafted message")
    parser.add_argument(
        "--style",
        choices=["conventional", "plain"],
        default=os.environ.get("COMMIT_STYLE", "conventional"),
        help="conventional (default) or plain subject line",
    )
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", DEFAULT_MODEL))
    parser.add_argument("--max-diff", type=int, default=MAX_DIFF_CHARS, help="characters of diff to send")
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY (or GROQ_API_KEY) first.", file=sys.stderr)
        return 1
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)

    diff = run_git("diff", "--cached", "--no-color").stdout
    if not diff.strip():
        print("Nothing staged. Run `git add` first, then try again.", file=sys.stderr)
        return 1

    truncated = len(diff) > args.max_diff
    payload = diff[: args.max_diff] + ("\n... [diff truncated] ..." if truncated else "")

    client = OpenAI(base_url=base_url, api_key=api_key)
    try:
        message = draft(client, args.model, payload, args.style)
    except Exception as exc:  # noqa: BLE001 - surface API errors plainly
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    print("\n----- commit message -----\n")
    print(message)
    print("\n--------------------------\n")

    if args.commit:
        result = run_git("commit", "-m", message)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        return result.returncode
    print("Not committed. Re-run with --commit to use this message.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())