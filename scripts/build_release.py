#!/usr/bin/env python3
"""Build the release archives for both editions.

Writes, into the output folder:
  fde-workflow-en.zip      root folder fde-workflow-en/
  fde-workflow-zh-CN.zip   root folder fde-workflow-zh-CN/
  SHA256SUMS.txt
  RELEASE_NOTES.md         the CHANGELOG section for VERSION

Files are sorted, timestamps fixed and caches skipped, so the same content gives
the same archive on the same platform; checksums can differ between operating
systems because their compression libraries differ. Contents stay identical.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("en", "zh-CN")
SKIP_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", "node_modules"}
SKIP_SUFFIXES = {".pyc", ".pyo"}
SKIP_NAMES = {".DS_Store", "Thumbs.db"}
EXECUTABLE_SUFFIXES = {".sh"}
EXECUTABLE_NAMES = {"launch_evo_semantic_mcp"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def edition_files(base: Path) -> list[Path]:
    files = []
    for path in base.rglob("*"):
        rel = path.relative_to(base)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.is_dir() or path.suffix in SKIP_SUFFIXES or path.name in SKIP_NAMES:
            continue
        files.append(path)
    return sorted(files, key=lambda p: p.relative_to(base).as_posix())


def build_zip(edition: str, out_dir: Path) -> Path:
    base = ROOT / edition
    if not (base / "scripts" / "install_skills.py").is_file():
        sys.exit(f"edition folder looks incomplete: {base}")
    prefix = f"fde-workflow-{edition}"
    target = out_dir / f"{prefix}.zip"
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in edition_files(base):
            rel = path.relative_to(base).as_posix()
            info = zipfile.ZipInfo(f"{prefix}/{rel}", date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            executable = path.suffix in EXECUTABLE_SUFFIXES or path.name in EXECUTABLE_NAMES
            info.external_attr = (0o100755 if executable else 0o100644) << 16
            zf.writestr(info, path.read_bytes())
    return target


def release_notes(version: str) -> str:
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(rf"^## {re.escape(version)}\b.*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not match:
        sys.exit(f"CHANGELOG.md has no section for {version}")
    body = match.group(1).strip()
    return (
        f"{body}\n\n"
        "**Downloads**: `fde-workflow-en.zip` (English edition) and "
        "`fde-workflow-zh-CN.zip` (中文版). Unpack one and run "
        "`python3 scripts/install_skills.py <workspace>` inside it.\n\n"
        "Publicly visible, all rights reserved; third-party components keep their own "
        "licenses (see NOTICE.md).\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--output", default=str(ROOT / "dist"), help="output folder (default: dist/)")
    args = parser.parse_args()

    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    out_dir = Path(args.output).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    sums = []
    for edition in EDITIONS:
        target = build_zip(edition, out_dir)
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        sums.append(f"{digest}  {target.name}")
        with zipfile.ZipFile(target) as zf:
            count = len(zf.namelist())
        print(f"{target.name}: {count} files, {target.stat().st_size} bytes")

    (out_dir / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    (out_dir / "RELEASE_NOTES.md").write_text(release_notes(version), encoding="utf-8")
    print(f"version {version} -> {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
