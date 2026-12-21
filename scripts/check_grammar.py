#!/usr/bin/env python3
"""Optional grammar check via the free LanguageTool public API.

Privacy: send only the short sentence(s) you need to check, never a whole essay.

Examples:
    python scripts/check_grammar.py --text "AI can pinpoints the problem."
    python scripts/check_grammar.py --file sentences.txt --language en-US
"""
from __future__ import annotations
import argparse
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path


def check(text: str, language: str, api_url: str) -> dict:
    data = urllib.parse.urlencode({"text": text, "language": language}).encode("utf-8")
    req = urllib.request.Request(
        api_url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "dse-essay-notes-skill/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def report(text: str, result: dict) -> None:
    matches = result.get("matches", [])
    print(f"\n=== {text}")
    if not matches:
        print("No LanguageTool issues found.")
        return
    for m in matches:
        start = m.get("offset", 0)
        length = m.get("length", 0)
        bad = text[start:start + length]
        repl = ", ".join(r.get("value", "") for r in m.get("replacements", [])[:5])
        print(f"- [{m.get('rule', {}).get('id', '?')}] {m.get('message')}")
        if bad:
            print(f"  span: {bad!r}")
        if repl:
            print(f"  suggestions: {repl}")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", action="append", help="sentence to check (repeatable)")
    ap.add_argument("--file", help="text file with one sentence per line")
    ap.add_argument("--language", default="en-US")
    ap.add_argument("--api-url", default="https://api.languagetool.org/v2/check")
    args = ap.parse_args()

    lines: list[str] = []
    if args.text:
        lines.extend(args.text)
    if args.file:
        for line in Path(args.file).read_text(encoding="utf-8").splitlines():
            if line.strip():
                lines.append(line.strip())
    if not lines:
        ap.error("Provide --text or --file")

    for line in lines:
        try:
            result = check(line, args.language, args.api_url)
        except Exception as exc:
            print(f"LanguageTool error for {line!r}: {exc}", file=sys.stderr)
            continue
        report(line, result)


if __name__ == "__main__":
    main()
