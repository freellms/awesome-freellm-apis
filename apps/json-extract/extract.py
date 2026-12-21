#!/usr/bin/env python3
"""Extract structured JSON from messy text using a free LLM endpoint, checked against a schema.

Usage:
    python extract.py sample-invoice.txt --schema schemas/invoice.json
    cat ticket.txt | python extract.py - --schema schemas/ticket.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Any

from openai import OpenAI

DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """\
You extract data from unstructured text and return exactly one JSON value.

Rules:
- The JSON must validate against the JSON Schema you are given: same keys, same types, respect "required", "enum" and "format".
- Copy values from the text; never invent a value that is not present. Use null for optional fields you cannot find.
- Output the raw JSON only. No markdown fences, no comments, no explanation.
"""


def strip_fences(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text


TYPE_MAP = {
    "object": dict,
    "array": list,
    "string": str,
    "boolean": bool,
    "integer": int,
    "number": (int, float),
    "null": type(None),
}


def _type_ok(value: Any, name: str) -> bool:
    py_type = TYPE_MAP.get(name)
    if py_type is None:
        return True
    if name in {"integer", "number"} and isinstance(value, bool):
        return False
    return isinstance(value, py_type)


def validate(value: Any, schema: dict, path: str = "$") -> list[str]:
    """Small JSON Schema subset validator: type (incl. type lists), required, properties, items, enum."""
    errors: list[str] = []
    expected = schema.get("type")
    if isinstance(expected, list):
        if not any(_type_ok(value, t) for t in expected):
            errors.append(f"{path}: expected one of {expected}, got {type(value).__name__}")
            return errors
    elif expected and not _type_ok(value, expected):
        errors.append(f"{path}: expected {expected}, got {type(value).__name__}")
        return errors
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} is not one of {schema['enum']}")
    if isinstance(value, dict):
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing required key '{key}'")
        for key, sub in schema.get("properties", {}).items():
            if key in value and value[key] is not None:
                errors.extend(validate(value[key], sub, f"{path}.{key}"))
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            errors.extend(validate(item, schema["items"], f"{path}[{i}]"))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract schema-valid JSON from text.")
    parser.add_argument("input", help="text file to read, or - for stdin")
    parser.add_argument("--schema", required=True, help="path to a JSON Schema file")
    parser.add_argument("--out", metavar="FILE", help="write the JSON to FILE instead of stdout")
    parser.add_argument("--model", default=os.environ.get("OPENAI_MODEL", DEFAULT_MODEL))
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Set OPENAI_API_KEY (or GROQ_API_KEY) first.", file=sys.stderr)
        return 1
    base_url = os.environ.get("OPENAI_BASE_URL", DEFAULT_BASE_URL)

    if args.input == "-":
        source = sys.stdin.read()
    else:
        with open(args.input, encoding="utf-8") as fh:
            source = fh.read()
    if not source.strip():
        print("Input text is empty.", file=sys.stderr)
        return 1

    with open(args.schema, encoding="utf-8") as fh:
        schema = json.load(fh)

    client = OpenAI(base_url=base_url, api_key=api_key)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": "JSON Schema:\n"
            + json.dumps(schema, ensure_ascii=False)
            + "\n\nText:\n"
            + source,
        },
    ]

    parsed: Any = None
    for attempt in range(2):
        try:
            resp = client.chat.completions.create(model=args.model, temperature=0, messages=messages)
        except Exception as exc:  # noqa: BLE001
            print(f"Request failed: {exc}", file=sys.stderr)
            return 1
        raw = strip_fences(resp.choices[0].message.content or "")
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as exc:
            problem = f"Your reply was not valid JSON: {exc}"
        else:
            problems = validate(parsed, schema)
            if not problems:
                break
            problem = "The JSON did not match the schema:\n- " + "\n- ".join(problems)
        if attempt == 0:
            messages.append({"role": "assistant", "content": raw})
            messages.append({"role": "user", "content": problem + "\nReturn the corrected JSON only."})
        else:
            print(problem, file=sys.stderr)
            return 2

    output = json.dumps(parsed, ensure_ascii=False, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(output + "\n")
        print(f"Saved to {args.out}", file=sys.stderr)
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())