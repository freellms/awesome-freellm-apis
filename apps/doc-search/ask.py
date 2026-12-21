#!/usr/bin/env python3
"""Answer a question from local Markdown/text files: keyword retrieval + a free LLM endpoint.

Usage:
    python ask.py "how do I rotate an API key?" --dir sample-docs
"""
from __future__ import annotations

import argparse
import math
import os
import re
import sys

from openai import OpenAI

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"
MAX_FILE_BYTES = 200_000
OVERLAP = 200

STOPWORDS = {
    "the", "and", "for", "are", "but", "not", "you", "your", "with", "this", "that", "how",
    "what", "when", "where", "which", "who", "why", "can", "could", "should", "would", "does",
    "did", "was", "were", "has", "have", "had", "from", "into", "about", "there", "their",
    "them", "then", "than", "its", "it's", "our", "out", "all", "any", "one", "two", "get",
    "does", "doing", "use", "using", "used", "will", "shall", "may", "might", "must",
}

SYSTEM_PROMPT = """\
You answer questions using only the numbered excerpts provided by the user.

Rules:
- Every factual claim must cite the excerpt it came from as [filename#chunk], e.g. [rotating-keys.md#1].
- If the excerpts do not contain the answer, say so plainly and do not use outside knowledge.
- Be concise: 2 to 6 sentences unless the question needs a short list.
- Reply with the answer only — no preamble, no restating the question.
"""

TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9_-]+", re.I)


def tokenize(text: str) -> list[str]:
    return [t.lower() for t in TOKEN_RE.findall(text) if len(t) >= 3 and t.lower() not in STOPWORDS]


def chunk_text(text: str, window: int) -> list[str]:
    """Split at paragraph boundaries into windows of about `window` chars with OVERLAP carry-over."""
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks: list[str] = []
    current = ""
    for para in paragraphs:
        if current and len(current) + len(para) + 2 > window:
            chunks.append(current.strip())
            carry = current[-OVERLAP:] if OVERLAP and len(current) > OVERLAP else ""
            current = (carry + "\n\n" + para).strip() if carry else para
        else:
            current = f"{current}\n\n{para}".strip() if current else para
        while len(current) > window * 2:  # a single paragraph longer than 2x window
            chunks.append(current[:window].strip())
            current = current[window - OVERLAP :].strip()
    if current.strip():
        chunks.append(current.strip())
    return chunks


def gather_files(root: str, exts: tuple[str, ...]) -> list[str]:
    found: list[str] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not d.startswith(".") and d != "node_modules"]
        for name in sorted(filenames):
            if name.startswith(".") or not name.lower().endswith(exts):
                continue
            path = os.path.join(dirpath, name)
            try:
                if os.path.getsize(path) > MAX_FILE_BYTES:
                    continue
            except OSError:
                continue
            found.append(path)
    return sorted(found)


def main() -> int:
    parser = argparse.ArgumentParser(description="Answer a question from local text files.")
    parser.add_argument("question", help="the question to ask")
    parser.add_argument("--dir", default=".", help="folder to search (default .)")
    parser.add_argument("--ext", default=".md,.txt,.rst", help="comma-separated extensions (default .md,.txt,.rst)")
    parser.add_argument("--top", type=int, default=4, help="passages to send (default 4)")
    parser.add_argument("--window", type=int, default=1200, help="characters per passage (default 1200)")
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", DEFAULT_MODEL))
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY (or GROQ_API_KEY) first.", file=sys.stderr)
        return 1
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)

    exts = tuple(e.strip().lower() for e in args.ext.split(",") if e.strip())
    q_tokens = tokenize(args.question)
    if not q_tokens:
        print("Could not extract search words from the question.", file=sys.stderr)
        return 1

    files = gather_files(args.dir, exts)
    if not files:
        print(f"No files with {exts} under {args.dir}.", file=sys.stderr)
        return 1

    scored: list[tuple[float, str, int, str]] = []
    for path in files:
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError:
            continue
        rel = os.path.relpath(path, args.dir)
        for idx, chunk in enumerate(chunk_text(text, args.window), 1):
            lower = chunk.lower()
            hits = sum(lower.count(tok) for tok in q_tokens)
            if hits == 0:
                continue
            score = hits / math.sqrt(max(len(chunk), 1))
            scored.append((score, rel, idx, chunk))

    if not scored:
        print("No passage matched the question's words. Try different words.")
        return 0

    scored.sort(key=lambda item: item[0], reverse=True)
    picked: list[tuple[float, str, int, str]] = []
    per_file: dict[str, int] = {}
    for score, rel, idx, chunk in scored:
        if per_file.get(rel, 0) >= 2:
            continue
        picked.append((score, rel, idx, chunk))
        per_file[rel] = per_file.get(rel, 0) + 1
        if len(picked) >= args.top:
            break

    excerpts = "\n\n".join(
        f"[{rel}#{idx}]\n{chunk}" for _score, rel, idx, chunk in picked
    )

    client = OpenAI(base_url=base_url, api_key=api_key)
    try:
        resp = client.chat.completions.create(
            model=args.model,
            temperature=0.1,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Excerpts:\n\n{excerpts}\n\nQuestion: {args.question}"},
            ],
        )
    except Exception as exc:  # noqa: BLE001
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    print((resp.choices[0].message.content or "").strip())
    print("\nExcerpts used:")
    for score, rel, idx, _chunk in picked:
        print(f"  {os.path.join(args.dir, rel)} (chunk {idx}, score {score:.2f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())