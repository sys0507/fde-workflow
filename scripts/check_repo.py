#!/usr/bin/env python3
"""Repository-level checks that the per-edition tests do not cover.

- both editions contain the same skills, and each skill has SKILL.md and README.md
- both editions have the same file list
- relative links in the root pages point to existing files
- VERSION has a CHANGELOG section
- no cache folders or compiled Python files are present
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("en", "zh-CN")
ROOT_PAGES = ("README.md", "README.zh-CN.md", "NOTICE.md", "CONTRIBUTING.md", "SECURITY.md")
# Files that may exist in only one edition. Empty: both editions have the same file list.
ALLOWED_ONLY_IN: dict[str, set[str]] = {"en": set(), "zh-CN": set()}
LINK = re.compile(r"\]\(([^)\s]+)\)|href=\"([^\"]+)\"|src=\"([^\"]+)\"")


def files_of(edition: str) -> set[str]:
    base = ROOT / edition
    return {
        p.relative_to(base).as_posix()
        for p in base.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }


def main() -> int:
    problems: list[str] = []

    skills = {}
    for edition in EDITIONS:
        base = ROOT / edition / "skills"
        names = sorted(p.name for p in base.iterdir() if p.is_dir())
        skills[edition] = names
        for name in names:
            for required in ("SKILL.md", "README.md"):
                if not (base / name / required).is_file():
                    problems.append(f"{edition}: skills/{name}/{required} is missing")
    if skills["en"] != skills["zh-CN"]:
        problems.append(f"skill sets differ: {sorted(set(skills['en']) ^ set(skills['zh-CN']))}")

    en_files, zh_files = files_of("en"), files_of("zh-CN")
    for name in sorted((en_files - zh_files) - ALLOWED_ONLY_IN["en"]):
        problems.append(f"only in en/: {name}")
    for name in sorted((zh_files - en_files) - ALLOWED_ONLY_IN["zh-CN"]):
        problems.append(f"only in zh-CN/: {name}")

    for page in ROOT_PAGES:
        text = (ROOT / page).read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            target = next(g for g in match.groups() if g)
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if path and not (ROOT / path).exists():
                problems.append(f"{page}: broken link {target}")

    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.search(rf"^## {re.escape(version)}\b", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M):
        problems.append(f"CHANGELOG.md has no section for VERSION {version}")

    for path in ROOT.rglob("*"):
        if ".git" in path.relative_to(ROOT).parts:
            continue
        if path.name == "__pycache__" or path.suffix in {".pyc", ".pyo"}:
            problems.append(f"cache file present: {path.relative_to(ROOT).as_posix()}")

    for line in problems:
        print(f"FAIL {line}")
    print(f"{'FAIL' if problems else 'OK'}: {len(skills['en'])} skills per edition, "
          f"{len(en_files)} / {len(zh_files)} files (en / zh-CN), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
