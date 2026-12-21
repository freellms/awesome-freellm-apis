#!/usr/bin/env python3
"""Consistency checks for the freellms repository.

Run from anywhere:
    python scripts/validate_repo.py
    python scripts/validate_repo.py --site-dir ../   # also check freellms.org routes against a local checkout

Checks:
  1. data/providers.json and data/models.json shape, counts and cross-references
  2. relative Markdown links resolve to existing files
  3. freellms.org URLs are well-formed (no dead /playground, no parentheses, no trailing slash)
  4. every README lists all seven language versions
  5. <!-- BEGIN_X --> / <!-- END_X --> markers are balanced in every Markdown file

Exit code 0 when everything passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LANGUAGES = [
    "README.md",
    "README.zh-CN.md",
    "README.zh-TW.md",
    "README.ja.md",
    "README.ko.md",
    "README.es.md",
    "README.la.md",
]

PROTOCOLS = {
    "openai_chat_completions",
    "openai_responses",
    "google_gemini_native",
    "cloudflare_workers_ai_run",
    "anthropic_messages",
}
TIERS = {"permanent", "quota"}

PROVIDER_FIELDS = {
    "slug": str,
    "name": str,
    "tier": str,
    "tier_label": str,
    "base_url": str,
    "key_url": str,
    "openai_compatible": bool,
    "credit_card_required": bool,
    "capabilities": list,
    "verified_protocols": list,
    "models_count": int,
}
MODEL_FIELDS = {
    "name": str,
    "provider_slug": str,
    "model_id": str,
    "context_tokens": int,
    "free_tier_listing": bool,
    "verified": bool,
    "score": (int, float),
    "modalities": list,
}
# Unknown context sizes and scores are stored as null rather than guessed.
NULLABLE_MODEL_FIELDS = {"context_tokens", "score"}

# First path segments that exist on freellms.org.
SITE_ROUTES = {
    "", "about", "blog", "changelog", "compare", "config", "contact", "faq", "feed.json",
    "for-developers", "free-llm-api-keys", "glossary", "models", "privacy", "providers",
    "rss.xml", "terms", "use-cases",
}
CONFIG_ANCHORS = {
    "claude-code", "codex", "cursor", "faq", "gemini-cli", "hermes", "openclaw", "opencode",
    "openhuman", "recipes", "recommended-models", "which-tool",
}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HREF_RE = re.compile(r'(?:href|src)="([^"]+)"')
FREELLMS_RE = re.compile(r"https?://(?:www\.)?freellms\.org([^\s\"'<>)\]`]*)")
FENCE_RE = re.compile(r"^```")
BEGIN_RE = re.compile(r"<!--\s*BEGIN_([A-Z0-9_]+)\s*-->")
END_RE = re.compile(r"<!--\s*END_([A-Z0-9_]+)\s*-->")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.checks = 0

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def ok(self) -> None:
        self.checks += 1


def check_data(report: Report) -> None:
    data_dir = os.path.join(ROOT, "data")
    try:
        providers_doc = json.load(open(os.path.join(data_dir, "providers.json"), encoding="utf-8"))
        models_doc = json.load(open(os.path.join(data_dir, "models.json"), encoding="utf-8"))
    except FileNotFoundError as exc:
        report.fail(f"data: missing file {exc.filename}")
        return
    except json.JSONDecodeError as exc:
        report.fail(f"data: invalid JSON: {exc}")
        return

    for name, doc in (("providers.json", providers_doc), ("models.json", models_doc)):
        for key in ("name", "schema_version", "generated_on", "count", "fields"):
            if key not in doc:
                report.fail(f"data/{name}: missing top-level key '{key}'")
        report.ok()

    providers = providers_doc.get("providers", [])
    models = models_doc.get("models", [])
    if providers_doc.get("count") != len(providers):
        report.fail(f"providers.json: count says {providers_doc.get('count')} but list has {len(providers)}")
    if models_doc.get("count") != len(models):
        report.fail(f"models.json: count says {models_doc.get('count')} but list has {len(models)}")

    slugs = Counter(p.get("slug") for p in providers)
    for slug, n in slugs.items():
        if n > 1:
            report.fail(f"providers.json: duplicate slug '{slug}' ({n} times)")

    for p in providers:
        for field, typ in PROVIDER_FIELDS.items():
            if field not in p:
                report.fail(f"provider '{p.get('slug')}': missing '{field}'")
            elif not isinstance(p[field], typ) or (typ is int and isinstance(p[field], bool)):
                report.fail(f"provider '{p.get('slug')}': '{field}' should be {typ.__name__}")
        if p.get("tier") not in TIERS:
            report.fail(f"provider '{p.get('slug')}': unexpected tier '{p.get('tier')}'")
        bad = set(p.get("verified_protocols", [])) - PROTOCOLS
        if bad:
            report.fail(f"provider '{p.get('slug')}': unknown protocol(s) {sorted(bad)}")
        if p.get("base_url", "").endswith("/"):
            report.fail(f"provider '{p.get('slug')}': base_url should not end with '/'")
    report.ok()

    counts = Counter(m.get("provider_slug") for m in models)
    for p in providers:
        slug = p.get("slug")
        if p.get("models_count") != counts.get(slug, 0):
            report.fail(f"provider '{slug}': models_count={p.get('models_count')} but models.json has {counts.get(slug, 0)}")
    for slug in counts:
        if slug not in slugs:
            report.fail(f"models.json: provider_slug '{slug}' has no matching provider")

    for m in models:
        for field, typ in MODEL_FIELDS.items():
            if field not in m:
                report.fail(f"model '{m.get('model_id')}': missing '{field}'")
                continue
            value = m[field]
            if value is None and field in NULLABLE_MODEL_FIELDS:
                continue
            is_bool = isinstance(value, bool)
            if is_bool and typ is not bool:
                report.fail(f"model '{m.get('model_id')}': '{field}' has wrong type")
            elif not isinstance(value, typ):
                report.fail(f"model '{m.get('model_id')}': '{field}' has wrong type")
        page = m.get("page") or ""
        if page and page.rstrip("/").endswith(("(", ")", " ")):
            report.fail(f"model '{m.get('model_id')}': malformed page URL {page}")
    report.ok()


def iter_markdown_files() -> list[str]:
    found: list[str] = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules", "cdn-cgi"}]
        for name in filenames:
            if name.endswith(".md"):
                found.append(os.path.join(dirpath, name))
    return sorted(found)


def strip_fences(text: str) -> str:
    """Return text with fenced code blocks blanked out, keeping line count."""
    out: list[str] = []
    inside = False
    for line in text.splitlines():
        if FENCE_RE.match(line.strip()):
            inside = not inside
            out.append("")
            continue
        out.append("" if inside else line)
    return "\n".join(out)


def site_route_exists(site_dir: str, path: str) -> bool:
    rel = path.strip("/")
    if rel == "":
        return True
    candidates = [rel, rel + ".html", os.path.join(rel, "index.html")]
    if rel.endswith(".html") or rel.endswith(".xml") or rel.endswith(".json"):
        candidates = [rel]
    return any(os.path.isfile(os.path.join(site_dir, c)) for c in candidates)


def check_markdown(report: Report, site_dir: str | None) -> None:
    for path in iter_markdown_files():
        rel_file = os.path.relpath(path, ROOT)
        text = open(path, encoding="utf-8", errors="replace").read()
        body = strip_fences(text)

        # --- relative links ---
        targets = [m.group(1) for m in LINK_RE.finditer(body)]
        targets += [m.group(1) for m in HREF_RE.finditer(body)]
        for target in targets:
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), clean))
            if not os.path.exists(resolved):
                report.fail(f"{rel_file}: relative link does not resolve: {target}")
        report.ok()

        # --- freellms.org URLs ---
        for m in FREELLMS_RE.finditer(text):
            rest = m.group(1)
            url = m.group(0)
            if rest == "" or rest == "/":
                continue
            if "(" in rest or ")" in rest:
                report.fail(f"{rel_file}: malformed freellms.org URL (parenthesis): {url}")
                continue
            if rest.endswith("/"):
                report.fail(f"{rel_file}: trailing slash on freellms.org URL: {url}")
            path_only, _, anchor = rest.partition("#")
            segments = [s for s in path_only.split("/") if s]
            if not segments:
                continue
            if segments[0] == "playground":
                report.fail(f"{rel_file}: /playground does not exist on freellms.org: {url}")
            if segments[0] not in SITE_ROUTES:
                report.fail(f"{rel_file}: unknown freellms.org route: {url}")
            if segments[0] == "config" and anchor and anchor not in CONFIG_ANCHORS and anchor != "faq":
                report.fail(f"{rel_file}: unknown config anchor #{anchor}")
            if site_dir and "{" not in path_only and "<" not in path_only and not site_route_exists(site_dir, path_only):
                report.fail(f"{rel_file}: route not found on site: {url}")
        report.ok()

        # --- AUTO markers ---
        # The sync bot writes <!-- BEGIN_NAME --> ... <!-- END_NAME --> for tables and
        # <!-- NAME --> ... <!-- END_NAME --> for the three header/footer blocks.
        tokens = re.findall(r"<!--\s*(?:(BEGIN|END)_)?([A-Z0-9_]+)\s*-->", text)
        begins = Counter(name for kind, name in tokens if kind != "END")
        ends = Counter(name for kind, name in tokens if kind == "END")
        if begins != ends:
            report.fail(f"{rel_file}: unbalanced AUTO markers: start={sorted(begins)} end={sorted(ends)}")
        report.ok()


def check_language_switcher(report: Report) -> None:
    for name in LANGUAGES:
        path = os.path.join(ROOT, name)
        if not os.path.isfile(path):
            report.fail(f"missing {name}")
            continue
        head = open(path, encoding="utf-8").read(6000)
        block = ""
        for line in head.splitlines():
            if 'href="README.zh-CN.md"' in line or 'href="README.zh-TW.md"' in line:
                block = line
                break
        for other in LANGUAGES:
            if other == name:
                # the current language is rendered as <strong>…</strong>, not a link
                if f'href="{other}"' not in block and "<strong>" not in block:
                    report.fail(f"{name}: language switcher missing entry for itself")
            elif f'href="{other}"' not in block:
                report.fail(f"{name}: language switcher does not link to {other}")
    report.ok()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--site-dir", help="path to a local freellms.org checkout to verify routes against")
    args = parser.parse_args()

    site_dir = args.site_dir
    if site_dir and not os.path.isdir(site_dir):
        print(f"--site-dir is not a directory: {site_dir}", file=sys.stderr)
        return 2

    report = Report()
    check_data(report)
    check_markdown(report, site_dir)
    check_language_switcher(report)

    if report.errors:
        print(f"FAILED: {len(report.errors)} problem(s)")
        for err in report.errors:
            print(" -", err)
        return 1
    print(f"OK: {report.checks} checks passed (data, markdown links, freellms.org URLs, language switcher)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())