#!/usr/bin/env python3
"""Build a themed news digest from RSS / Atom feeds using a free LLM endpoint.

Usage:
    python digest.py                       # feeds.txt, last 24 hours
    python digest.py --hours 48 --out digest.md
"""
from __future__ import annotations

import argparse
import html
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urlparse

from openai import OpenAI

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"
USER_AGENT = "freellms-rss-digest/1.0 (+https://freellms.org)"

SYSTEM_PROMPT = """\
You turn a list of news headlines into a short digest for a busy developer.

Rules:
- Group the items under 3 to 5 short theme headings (## level), using only themes that the items support.
- Under each theme, one bullet per item: a plain-language summary of at most 20 words, then the source name and the link in parentheses.
- Merge items that cover the same story; drop pure press releases and listicles if there is not enough room.
- Use only the items provided. Never add facts, numbers or links that are not in the list.
- Reply with the Markdown digest only — no preamble.
"""

TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


@dataclass
class Entry:
    title: str
    link: str
    summary: str
    published: datetime | None
    feed: str


def clean(text: str | None) -> str:
    if not text:
        return ""
    text = html.unescape(TAG_RE.sub(" ", text))
    return WS_RE.sub(" ", text).strip()


def parse_date(raw: str | None) -> datetime | None:
    if not raw:
        return None
    raw = raw.strip()
    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError, IndexError):
        try:
            dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        except ValueError:
            return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def child_text(node: ET.Element, *names: str) -> str:
    for child in node:
        if local(child.tag) in names:
            text = "".join(child.itertext())
            if text.strip():
                return text
    return ""


def atom_link(node: ET.Element) -> str:
    fallback = ""
    for child in node:
        if local(child.tag) == "link":
            href = child.get("href") or (child.text or "").strip()
            if child.get("rel", "alternate") == "alternate" and href:
                return href
            fallback = fallback or href
    return fallback


def fetch(url: str, timeout: int = 15) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def parse_feed(raw: bytes, feed_url: str) -> list[Entry]:
    root = ET.fromstring(raw)
    feed_title = ""
    for node in root:
        if local(node.tag) in {"channel", "feed"}:
            feed_title = clean(child_text(node, "title"))
            break
    feed_name = feed_title or urlparse(feed_url).netloc

    entries: list[Entry] = []
    for node in root.iter():
        if local(node.tag) not in {"item", "entry"}:
            continue
        title = clean(child_text(node, "title"))
        link = atom_link(node) if local(node.tag) == "entry" else clean(child_text(node, "link"))
        if not link:
            guid = clean(child_text(node, "guid", "id"))
            link = guid if guid.startswith("http") else ""
        summary = clean(child_text(node, "description", "summary", "content", "encoded"))[:300]
        published = parse_date(child_text(node, "pubdate", "published", "updated", "date"))
        if title and link:
            entries.append(Entry(title=title, link=link, summary=summary, published=published, feed=feed_name))
    return entries


def load_feed_urls(path: str) -> list[str]:
    urls: list[str] = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line and not line.startswith("#"):
                urls.append(line)
    return urls


def main() -> int:
    parser = argparse.ArgumentParser(description="Digest RSS/Atom feeds with an LLM.")
    parser.add_argument("--feeds", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "feeds.txt"))
    parser.add_argument("--hours", type=int, default=24, help="window in hours (default 24)")
    parser.add_argument("--per-feed", type=int, default=5, help="max entries per feed (default 5)")
    parser.add_argument("--max-items", type=int, default=60, help="cap on entries sent to the model")
    parser.add_argument("--out", metavar="FILE", help="save the digest to FILE")
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", DEFAULT_MODEL))
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY (or GROQ_API_KEY) first.", file=sys.stderr)
        return 1
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)

    try:
        urls = load_feed_urls(args.feeds)
    except OSError as exc:
        print(f"Cannot read feed list: {exc}", file=sys.stderr)
        return 1
    if not urls:
        print("No feed URLs found.", file=sys.stderr)
        return 1

    cutoff = datetime.now(timezone.utc) - timedelta(hours=args.hours)
    collected: list[Entry] = []
    for url in urls:
        try:
            entries = parse_feed(fetch(url), url)
        except Exception as exc:  # noqa: BLE001 - one bad feed should not stop the run
            print(f"skipped {url}: {exc}", file=sys.stderr)
            continue
        recent = [e for e in entries if e.published and e.published >= cutoff]
        recent.sort(key=lambda e: e.published, reverse=True)
        collected.extend(recent[: args.per_feed])
        print(f"{url}: {len(recent)} recent of {len(entries)}", file=sys.stderr)

    if not collected:
        print(f"No entries published in the last {args.hours} hours.")
        return 0

    collected.sort(key=lambda e: e.published or cutoff, reverse=True)
    collected = collected[: args.max_items]

    lines = []
    for i, e in enumerate(collected, 1):
        when = e.published.strftime("%Y-%m-%d %H:%M UTC") if e.published else "unknown time"
        line = f"{i}. [{e.feed}] {e.title} ({when}) {e.link}"
        if e.summary:
            line += f"\n   Summary: {e.summary}"
        lines.append(line)

    client = OpenAI(base_url=base_url, api_key=api_key)
    try:
        resp = client.chat.completions.create(
            model=args.model,
            temperature=0.3,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"Window: last {args.hours} hours, {len(collected)} items.\n\n" + "\n".join(lines),
                },
            ],
        )
    except Exception as exc:  # noqa: BLE001
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    text = f"# Feed digest — {today} (last {args.hours}h)\n\n{(resp.choices[0].message.content or '').strip()}\n"
    sys.stdout.write(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Saved to {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())