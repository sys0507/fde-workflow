#!/usr/bin/env python3
"""Count-only profile of a table file, for judging whether data is enough to start.

Usage: python3 profile_table.py <file.csv|.tsv|.jsonl> [--max-values 30]

Reports, without printing any cell content that may contain personal data:
  - row count, and min/max of columns that look like dates;
  - per column: blank count, distinct count, and (when there are at most --max-values distinct
    values and the column holds no personal-data matches) each value with its count;
  - per column: how many rows contain a phone number, e-mail address, ID-card number or
    address-like text (counts only).
Read-only; standard library only. Values in columns with personal-data matches are never printed.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

PERSONAL = {
    "phone": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)|(?<!\d)\d{3,4}-\d{7,8}(?!\d)|(?<!\d)(?:\+?\d{1,3}[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?!\d)"),
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "id_card": re.compile(r"(?<!\d)\d{17}[\dXx](?!\d)|(?<!\d)\d{3}-\d{2}-\d{4}(?!\d)"),
    "address": re.compile(r"\b\d{1,6}\s+(?:[A-Z][\w.'-]*\s+){1,4}(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln|Drive|Dr|Boulevard|Blvd|Way|Court|Ct)\b"),
}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def read_rows(path: Path) -> list[dict]:
    if path.suffix.lower() == ".jsonl":
        return [json.loads(line) for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    delimiter = "\t" if path.suffix.lower() == ".tsv" else ","
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter=delimiter))


def profile(rows: list[dict], max_values: int) -> dict:
    columns = list(rows[0].keys()) if rows else []
    report = {"rows": len(rows), "columns": {}}
    for column in columns:
        values = ["" if row.get(column) is None else str(row.get(column)).strip() for row in rows]
        filled = [v for v in values if v]
        personal = {kind: sum(1 for v in filled if pattern.search(v)) for kind, pattern in PERSONAL.items()}
        personal = {kind: count for kind, count in personal.items() if count}
        info = {"blank": len(values) - len(filled), "distinct": len(set(filled))}
        dates = sorted(v[:10] for v in filled if DATE.match(v))
        if dates and len(dates) == len(filled):
            info["date_range"] = [dates[0], dates[-1]]
        elif personal:
            info["rows_with_personal_data"] = personal
        elif 0 < info["distinct"] <= max_values:
            info["values"] = dict(Counter(filled).most_common())
        if personal and "rows_with_personal_data" not in info:
            info["rows_with_personal_data"] = personal
        report["columns"][column] = info
    return report


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--max-values", type=int, default=30)
    args = parser.parse_args(argv)
    print(json.dumps({"file": str(args.path), **profile(read_rows(args.path), args.max_values)},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
