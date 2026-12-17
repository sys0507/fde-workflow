#!/usr/bin/env python3
"""Run every bundled skill test suite with the standard library unittest runner.

Usage: python3 scripts/run_tests.py [skill-name ...]
Each test directory runs in its own process so module names never collide.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
SKILLS = PACKAGE / "skills"
INSTALLER_TESTS = PACKAGE / "scripts" / "tests"
TRIAL_TOOL_TESTS = PACKAGE / "docs" / "trials" / "tests"


def test_directories(selected: set[str]) -> list[Path]:
    found = set()
    for test_file in SKILLS.rglob("test_*.py"):
        skill = test_file.relative_to(SKILLS).parts[0]
        if selected and skill not in selected:
            continue
        found.add(test_file.parent)
    if (not selected or "installer" in selected) and INSTALLER_TESTS.is_dir():
        found.add(INSTALLER_TESTS)
    if (not selected or "trials" in selected) and TRIAL_TOOL_TESTS.is_dir():
        found.add(TRIAL_TOOL_TESTS)
    return sorted(found)


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    selected = set(sys.argv[1:])
    failures = []
    for directory in test_directories(selected):
        label = directory.relative_to(PACKAGE).as_posix()
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", ".", "-p", "test_*.py"],
            cwd=directory,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        summary = [line for line in result.stderr.splitlines() if line.startswith(("Ran ", "OK", "FAILED"))]
        print(f"{'PASS' if result.returncode == 0 else 'FAIL'}  {label}  {' '.join(summary)}")
        if result.returncode != 0:
            failures.append(label)
            print(result.stderr[-4000:])
    print(f"\n{len(failures)} failing suite(s)" if failures else "\nall suites passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
