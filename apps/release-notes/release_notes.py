#!/usr/bin/env python3
"""Turn a range of git commits into grouped Markdown release notes with a free LLM endpoint.

Examples:
    python release_notes.py --from v1.2.0 --to HEAD --version v1.3.0
    python release_notes.py                 # previous tag..HEAD, or last 30 commits
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

from openai import OpenAI

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """\
You write release notes for developers from a list of git commits.

Output Markdown with these sections, in this order, skipping any that have no commits:
## Added
## Fixed
## Changed
## Performance
## Internal

Rules:
- One bullet per user-visible change, plain language, no commit hashes.
- Merge duplicate commits that describe the same change.
- Only describe changes that are present in the commit list. Never invent features.
- End with a single line: `**Full changelog**: <range>` using the range string I give you.
- Reply with the Markdown only — no preamble, no code fences.
"""

CONVENTIONAL = re.compile(r"^(feat|fix|perf|refactor|docs|test|build|ci|chore|revert)(\([^)]+\))?!?:\s*", re.I)


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip(), file=sys.stderr)
        sys.exit(result.returncode)
    return result.stdout


def guess_from() -> str:
    tag = subprocess.run(["git", "describe", "--tags", "--abbrev=0"], capture_output=True, text=True)
    if tag.returncode == 0 and tag.stdout.strip():
        return tag.stdout.strip()
    return "HEAD~30"


def bucket(subject: str) -> str:
    """Local pre-grouping so the model sees an organised list."""
    m = CONVENTIONAL.match(subject)
    kind = m.group(1).lower() if m else ""
    if kind == "feat":
        return "Added"
    if kind == "fix":
        return "Fixed"
    if kind == "perf":
        return "Performance"
    if kind in {"docs", "test", "build", "ci", "chore", "refactor"}:
        return "Internal"
    return "Changed"


def main() -> int:
    parser = argparse.ArgumentParser(description="Draft grouped release notes from git history.")
    parser.add_argument("--from", dest="from_ref", help="start ref (exclusive); default: latest tag or HEAD~30")
    parser.add_argument("--to", dest="to_ref", default="HEAD", help="end ref (default HEAD)")
    parser.add_argument("--version", help="version label for the heading, e.g. v1.3.0")
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", DEFAULT_MODEL))
    parser.add_argument("--out", metavar="FILE", help="write the notes to FILE")
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY (or GROQ_API_KEY) first.", file=sys.stderr)
        return 1
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)

    from_ref = args.from_ref or guess_from()
    log = git("log", "--no-merges", "--reverse", "--pretty=format:%h%x09%s", f"{from_ref}..{args.to_ref}")
    lines = [ln for ln in log.splitlines() if ln.strip()]
    if not lines:
        print(f"No commits in range {from_ref}..{args.to_ref}.")
        return 0

    groups: dict[str, list[str]] = {}
    for line in lines:
        _sha, _, subject = line.partition("\t")
        groups.setdefault(bucket(subject), []).append(subject)

    listing = "\n".join(f"[{name}]\n" + "\n".join(f"- {s}" for s in items) for name, items in groups.items())
    range_label = f"{from_ref}..{args.to_ref}"

    client = OpenAI(base_url=base_url, api_key=api_key)
    try:
        resp = client.chat.completions.create(
            model=args.model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Range: {range_label}\nCommits:\n{listing}"},
            ],
        )
    except Exception as exc:  # noqa: BLE001
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    body = (resp.choices[0].message.content or "").strip()
    heading = f"# Release notes — {args.version}" if args.version else f"# Release notes — {range_label}"
    text = f"{heading}\n\n{body}\n"

    sys.stdout.write(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Saved to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())