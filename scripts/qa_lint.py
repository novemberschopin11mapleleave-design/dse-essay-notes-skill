#!/usr/bin/env python3
"""Pre-render HKDSE Paper 2 QA linter for generated notes HTML files.

Checks:
1. US vs UK spelling consistency (--spelling us|uk).
2. Informal/slang/grammar-trap blacklist for HKDSE formal-neutral writing.
3. AI/draft editing meta-comment leaks in student-facing output.
4. Continuous page numbers across <div class="pagenum"> tags.

Example:
    python scripts/qa_lint.py notes.html --spelling us
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

UK_ONLY = [
    "normalise", "normalised", "normalising",
    "personalised", "personalise", "personalising",
    "individualised", "individualise",
    "marketisation", "commercialisation",
    "capitalise", "capitalising",
    "generalising", "generalise",
    "realised", "realise",
    "disorganised", "unorganised", "organised",
    "revolutionises", "revolutionise",
    "favour", "favourable", "favourite",
    "neighbourhood", "neighbourhoods",
    "defence", "defences",
    "plough", "maths",
    "minimise", "maximise", "synthesise", "democratise", "marginalise", "prioritise",
]

US_ONLY = [
    "normalize", "normalized", "normalizing",
    "personalized", "personalize", "personalizing",
    "individualized", "individualize",
    "marketization", "commercialization",
    "capitalize", "capitalizing",
    "generalizing", "generalize",
    "realized", "realize",
    "disorganized", "unorganized", "organized",
    "revolutionizes", "revolutionize",
    "favor", "favorable", "favorite",
    "neighborhood", "neighborhoods",
    "defense", "defenses",
    "plow", "math",
    "minimize", "maximize", "synthesize", "democratize", "marginalize", "prioritize",
]

BLACKLIST = [
    "paying through the nose", "forking out", "without breaking a sweat",
    "go one better", "learning sidekick", "bake into", "bake ai into",
    "a tall order", "shines at", "naysayers", "for nothing",
    "if and only if", "bounded by", "falsely mistake", "mistakenly mistake",
    "watched-over", "brought to the maximum", "the same old unpacking",
    "gets graded", "in the opposite case", "leaf through",
]

META_LEAKS = ["原初稿", "对比原范文", "新增闭环", "原版", "DeepSeek", "Claude", "Gemini"]


def strip_html(raw: str) -> str:
    raw = re.sub(r"<style.*?>.*?</style>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<script.*?>.*?</script>", " ", raw, flags=re.S | re.I)
    return re.sub(r"<[^>]+>", " ", raw)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("html", help="Path to generated notes HTML file")
    ap.add_argument("--spelling", choices=["us", "uk"], default="us")
    args = ap.parse_args()

    raw = Path(args.html).read_text(encoding="utf-8")
    text = strip_html(raw)
    low = text.lower()
    issues: list[str] = []

    forbidden_spelling = UK_ONLY if args.spelling == "us" else US_ONLY
    for w in forbidden_spelling:
        if re.search(r"\b" + re.escape(w) + r"\b", text, re.I):
            issues.append(f"[SPELLING/{args.spelling.upper()}] found '{w}'")

    for phrase in BLACKLIST:
        if phrase in low:
            issues.append(f"[REGISTER/GRAMMAR] found '{phrase}'")

    for meta in META_LEAKS:
        if meta in text:
            issues.append(f"[META-LEAK] found '{meta}'")

    pnums = [int(m) for m in re.findall(r'<div class="pagenum">\s*(\d+)\s*</div>', raw)]
    if pnums:
        expected = list(range(pnums[0], pnums[0] + len(pnums)))
        if pnums != expected:
            issues.append(f"[PAGENUM] non-continuous page numbers: {pnums[:10]}...")

    if issues:
        print(f"QA LINT FAILED ({len(issues)} issues) in {args.html}:")
        for it in issues:
            print(" -", it)
        sys.exit(1)
    print(f"QA LINT PASSED: {args.html} ({len(pnums)} pages, spelling={args.spelling.upper()}, 0 issues)")


if __name__ == "__main__":
    main()
