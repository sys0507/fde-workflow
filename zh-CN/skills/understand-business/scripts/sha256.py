#!/usr/bin/env python3
"""Print the SHA-256 of one or more files (standard library only, works on Windows/macOS/Linux).

Usage: python3 sha256.py <file> [<file> ...]
Output: one line per file, "<sha256>  <path>"; exit status 1 if any file cannot be read.
"""

import hashlib
import sys
from pathlib import Path


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    paths = argv if argv is not None else sys.argv[1:]
    if not paths:
        print(__doc__, file=sys.stderr)
        return 2
    status = 0
    for value in paths:
        path = Path(value)
        try:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
        except OSError as exc:
            print(f"error  {path}: {exc}", file=sys.stderr)
            status = 1
            continue
        print(f"{digest}  {path}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
