# json-extract

Pull structured JSON out of messy text — invoices, support tickets, emails — with a free LLM endpoint. The result is checked against a JSON Schema before it is printed, and the model gets one chance to fix its own mistakes.

## Setup

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_..."          # https://console.groq.com/keys
export OPENAI_MODEL="llama-3.3-70b-versatile"
pip install -r requirements.txt
```

## Use

```bash
python extract.py sample-invoice.txt --schema schemas/invoice.json
cat ticket.txt | python extract.py - --schema schemas/ticket.json --out ticket.json
```

Expected output for the bundled sample (abridged):

```json
{
  "invoice_number": "2026-114",
  "vendor": "Northwind Cloud Services Ltd.",
  "invoice_date": "2026-11-30",
  "due_date": "2026-12-30",
  "currency": "EUR",
  "subtotal": 119.0,
  "tax": 22.61,
  "total": 141.61,
  "line_items": [
    { "description": "Object storage, 2 TB, Nov 2026", "amount": 40.0 },
    { "description": "Egress, 1.2 TB", "amount": 54.0 },
    { "description": "Support plan (Standard)", "amount": 25.0 }
  ]
}
```

## How it works

1. Sends the schema and the text to the model with `temperature=0`.
2. Strips accidental markdown fences, parses the JSON.
3. Runs a small built-in validator covering `type` (including type lists like `["string","null"]`), `required`, `properties`, `items` and `enum`.
4. On a parse or validation error, sends the error back once and asks for a corrected object. If the second attempt still fails, exits with code 2 and prints the problem.

## Options

| Flag | Meaning |
|:---|:---|
| `--schema FILE` | Required. JSON Schema the output must satisfy. |
| `--out FILE` | Write the JSON to a file instead of stdout. |
| `--model NAME` | Override `$OPENAI_MODEL`. |

## What leaves your machine

The input text and the schema file contents.

Back to [starter apps](../README.md).