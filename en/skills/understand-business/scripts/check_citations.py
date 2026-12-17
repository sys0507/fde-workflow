#!/usr/bin/env python3
"""Check that quoted source text really appears on the cited line numbers.

Usage: python3 check_citations.py --source <original> <document.md or folder> [...]

In each document line that contains both a quotation (straight or curly double quotes) and a line reference
(line 12, lines 13 and 15, lines 21-23, L12), every quotation must appear on one of the referenced
lines of the source file (whitespace and quotation marks ignored). Directories are searched for *.md. Quotations shorter than 4 characters are skipped.
Reports ok / wrong_line (with the lines where the quotation actually is) / not_found / out_of_range.
Exit status 1 when anything other than ok is found. Read-only; standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

QUOTE = re.compile(r"“([^”]+)”|\"([^\"]+)\"")
LINE_REF = re.compile(r"\blines?\s+(\d+(?:\s*(?:,|and|to|-|–)\s*(?:and\s+)?\d+)*)|\bL(\d+)\b", re.IGNORECASE)


def squash(text: str) -> str:
    """Ignore whitespace and quotation marks, which are often changed when quoting."""
    return re.sub(r"[\s“”‘’\"']+", "", text)


def parse_numbers(spec: str) -> list[int]:
    numbers: list[int] = []
    for part in re.split(r"\s*(?:,|\band\b)\s*", spec.strip()):
        if not part:
            continue
        span = re.split(r"\s*(?:-|–|\bto\b)\s*", part)
        if len(span) == 2 and span[0].isdigit() and span[1].isdigit():
            numbers.extend(range(int(span[0]), int(span[1]) + 1))
        elif part.isdigit():
            numbers.append(int(part))
    return numbers


def check(document: Path, source_lines: list[str]) -> list[dict]:
    squashed = [squash(line) for line in source_lines]
    results = []
    for number, line in enumerate(document.read_text(encoding="utf-8").splitlines(), 1):
        refs: list[int] = []
        for match in LINE_REF.finditer(line):
            refs.extend(parse_numbers(match.group(1)) if match.group(1) else [int(match.group(2))])
        if not refs:
            continue
        for match in QUOTE.finditer(line):
            quote = next(group for group in match.groups() if group)
            needle = squash(quote)
            if len(needle) < 4:
                continue
            found = [i for i, text in enumerate(squashed, 1) if needle in text]
            if any(ref < 1 or ref > len(source_lines) for ref in refs):
                status = "out_of_range"
            elif any(needle in squashed[ref - 1] for ref in refs):
                status = "ok"
            elif found:
                status = "wrong_line"
            else:
                status = "not_found"
            results.append({"document": str(document), "line": number, "quote": quote,
                            "cited": refs, "found_at": found, "status": status})
    return results


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", required=True, type=Path, help="the original file the line numbers refer to")
    parser.add_argument("documents", nargs="+", type=Path)
    args = parser.parse_args(argv)
    source_lines = args.source.read_text(encoding="utf-8").splitlines()
    documents = []
    for value in args.documents:
        documents.extend(sorted(value.rglob("*.md")) if value.is_dir() else [value])
    results = [item for doc in documents for item in check(doc, source_lines)]
    problems = [item for item in results if item["status"] != "ok"]
    print(json.dumps({"checked": len(results), "problems": problems}, ensure_ascii=False, indent=2))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
