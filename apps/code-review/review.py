#!/usr/bin/env python3
"""Review a git diff for real defects using a free LLM endpoint.

Examples:
    python review.py --staged              # review what is staged
    python review.py --base main           # review the current branch against main
    python review.py --staged --out review.md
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
You are a senior code reviewer. Read the unified diff and report only defects that could bite in production.

Focus on:
- correctness bugs and wrong edge-case handling
- security problems (injection, unsafe deserialisation, leaked secrets)
- data loss, migrations that cannot roll back, broken error paths
- concurrency, resource leaks, and API misuse

Rules:
- Skip naming, formatting and personal-preference comments.
- For each finding use this exact shape:
  **<severity>: <file>:<line> — <short title>**
  Why it matters: one sentence.
  Fix: one concrete suggestion.
  <severity> is one of blocker, major, minor.
- Order findings by severity. Quote code only when it is needed to make the point.
- If the diff has no real defect, reply exactly: No blocking issues found.
- Reply in Markdown. Do not add an introduction or a summary section.
"""

MAX_DIFF_CHARS = 40_000


def run_git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)


def collect_diff(args: argparse.Namespace) -> tuple[str, str]:
    """Return (diff text, human-readable label of what was diffed)."""
    if args.base:
        ref = args.base
        diff = run_git("diff", "--no-color", f"{ref}...HEAD").stdout
        return diff, f"{ref}...HEAD"
    if args.staged:
        return run_git("diff", "--cached", "--no-color").stdout, "staged changes"
    # Default: working tree vs HEAD (staged + unstaged).
    return run_git("diff", "HEAD", "--no-color").stdout, "working tree vs HEAD"


def main() -> int:
    parser = argparse.ArgumentParser(description="Review a git diff for real defects.")
    parser.add_argument("--staged", action="store_true", help="review staged changes (git diff --cached)")
    parser.add_argument("--base", metavar="REF", help="review the current branch against REF (git diff REF...HEAD)")
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", DEFAULT_MODEL))
    parser.add_argument("--out", metavar="FILE", help="also write the review to FILE")
    parser.add_argument("--max-diff", type=int, default=MAX_DIFF_CHARS)
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY (or GROQ_API_KEY) first.", file=sys.stderr)
        return 1
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)

    diff, label = collect_diff(args)
    if not diff.strip():
        print(f"No changes found for: {label}.")
        return 0

    if len(diff) > args.max_diff:
        diff = diff[: args.max_diff] + "\n... [diff truncated] ..."

    client = OpenAI(base_url=base_url, api_key=api_key)
    try:
        resp = client.chat.completions.create(
            model=args.model,
            temperature=0.1,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Diff under review ({label}):\n\n{diff}"},
            ],
        )
    except Exception as exc:  # noqa: BLE001
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    review = (resp.choices[0].message.content or "").strip()
    header = f"## Review of {label}\n\n"
    output_text = header + review + "\n"

    print(output_text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(output_text)
        print(f"Saved to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())