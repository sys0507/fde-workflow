#!/usr/bin/env python3
"""Install the FDE workflow skills (and the vendor material they reference) for Codex and/or Claude Code.

Examples
  python3 scripts/install_skills.py /path/to/workspace                     # both platforms, project scope
  python3 scripts/install_skills.py /path/to/workspace --platform claude
  python3 scripts/install_skills.py --scope user --platform codex
  python3 scripts/install_skills.py /path/to/workspace --check             # report missing / outdated copies
  python3 scripts/install_skills.py /path/to/workspace --update            # replace outdated copies
  python3 scripts/install_skills.py /path/to/workspace --no-rules          # skills only, no AGENTS.md / CLAUDE.md

Layout (project scope):
  Codex       <workspace>/.agents/skills/<name>/   <workspace>/.agents/vendor/<name>/
  Claude Code <workspace>/.claude/skills/<name>/   <workspace>/.claude/vendor/<name>/
With --platform both, the Codex copy is the single source and the Claude Code entries link to it
(directory junctions on Windows, symbolic links elsewhere); --mode copy makes two plain copies instead.
Skills already present in the target that are not part of this package are never touched.

Routing rules (project scope only): the skills are only reliably picked up when the workspace has an entry file
that tells the agent to read them. Unless --no-rules is given, the content of
skills/build-fde-project/assets/ROUTING.snippet.md is written into <workspace>/AGENTS.md as a block between
"<!-- fde-routing:begin ... -->" and "<!-- fde-routing:end -->" (file created, block appended, or block updated
in place; nothing outside the block changes; re-running does not duplicate it). For --platform claude or both,
<workspace>/CLAUDE.md gets a line "@AGENTS.md" (file created, or one line appended). Nothing is written under the
user's home directory. --dry-run writes nothing.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
IGNORED_NAMES = {"__pycache__", ".DS_Store"}
IGNORED_SUFFIXES = {".pyc", ".pyo"}
PLATFORM_DIRS = {"codex": ".agents", "claude": ".claude"}
RULES_BEGIN = "<!-- fde-routing:begin (managed by scripts/install_skills.py; edits inside this block are overwritten) -->"
RULES_END = "<!-- fde-routing:end -->"
RULES_BEGIN_RE = re.compile(r"<!-- fde-routing:begin[^>]*-->")
RULES_HEADING = "Which skill to use when"
ROUTING_SNIPPET = PACKAGE / "skills/build-fde-project/assets/ROUTING.snippet.md"
IMPORT_LINE_RE = re.compile(r"(?m)^[ \t]*@AGENTS\.md[ \t]*\r?$")
NEW_AGENTS_HEAD = (
    "# AGENTS.md (workspace entry)\n\n"
    "This directory is the project workspace. Codex reads this file directly; Claude Code imports it through `@AGENTS.md` in the `CLAUDE.md` next to it. "
    "Customer originals live in `Raw/` (read-only).\n\n"
)


def read_raw(path: Path) -> str:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return handle.read()


def write_raw(path: Path, text: str) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def rules_block(newline: str) -> str:
    snippet = ROUTING_SNIPPET.read_text(encoding="utf-8").strip().replace("\r\n", "\n")
    return newline.join([RULES_BEGIN, *snippet.split("\n"), RULES_END])


def ensure_rules(args: argparse.Namespace, check_only: bool = False) -> dict:
    """Write the routing rules into <workspace>/AGENTS.md (and the Claude Code import into CLAUDE.md).

    Idempotent: the rules live in a marked block that is created, appended or updated in place; text outside
    the block is never changed. Status values: created, appended, updated, unchanged, present-unmarked
    (the file already carries the rules without markers, left alone), malformed-markers (left alone), missing
    (check only), skipped.
    """
    report = {"agents_md": "skipped", "claude_md": "skipped"}
    if args.scope != "project" or args.no_rules:
        return report
    if not ROUTING_SNIPPET.is_file():
        report["agents_md"] = "skipped (ROUTING.snippet.md not found in package)"
        return report
    write = not (args.dry_run or check_only)
    agents = args.workspace / "AGENTS.md"
    if agents.exists():
        raw = read_raw(agents)
        newline = "\r\n" if "\r\n" in raw else "\n"
        block = rules_block(newline)
        begins = RULES_BEGIN_RE.findall(raw)
        if begins and raw.count(RULES_END) == len(begins) == 1 and raw.index(RULES_END) > RULES_BEGIN_RE.search(raw).start():
            start = RULES_BEGIN_RE.search(raw).start()
            end = raw.index(RULES_END) + len(RULES_END)
            updated = raw[:start] + block + raw[end:]
            report["agents_md"] = "unchanged" if updated == raw else "updated"
            if updated != raw and write:
                write_raw(agents, updated)
        elif begins or RULES_END in raw:
            report["agents_md"] = "malformed-markers"
        elif RULES_HEADING in raw:
            report["agents_md"] = "present-unmarked"
        else:
            report["agents_md"] = "missing" if check_only else "appended"
            if write:
                separator = "" if raw.endswith(("\n", "\r\n")) or not raw else newline
                write_raw(agents, raw + separator + newline + block + newline)
    else:
        report["agents_md"] = "missing" if check_only else "created"
        if write:
            write_raw(agents, NEW_AGENTS_HEAD + rules_block("\n") + "\n")
    if args.platform in ("claude", "both"):
        claude = args.workspace / "CLAUDE.md"
        if claude.exists():
            raw = read_raw(claude)
            if IMPORT_LINE_RE.search(raw):
                report["claude_md"] = "unchanged"
            else:
                report["claude_md"] = "missing" if check_only else "appended"
                if write:
                    newline = "\r\n" if "\r\n" in raw else "\n"
                    separator = "" if raw.endswith("\n") or not raw else newline
                    write_raw(claude, raw + separator + "@AGENTS.md" + newline)
        else:
            report["claude_md"] = "missing" if check_only else "created"
            if write:
                write_raw(claude, "@AGENTS.md\n")
    return report


def package_items(kind: str, selected: set[str] | None) -> dict[str, Path]:
    root = PACKAGE / kind
    if not root.is_dir():
        return {}
    items = {}
    for path in sorted(root.iterdir()):
        if not path.is_dir() or path.name in IGNORED_NAMES:
            continue
        if kind == "skills" and not (path / "SKILL.md").is_file():
            continue
        if kind == "skills" and selected and path.name not in selected:
            continue
        items[path.name] = path
    return items


def ignored(path: Path) -> bool:
    return path.name in IGNORED_NAMES or path.suffix in IGNORED_SUFFIXES


def tree_digest(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if any(ignored(part) for part in path.relative_to(root).parents if part != Path(".")) or ignored(path):
            continue
        if path.is_file():
            digest.update(path.relative_to(root).as_posix().encode("utf-8") + b"\0")
            digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def is_link(path: Path) -> bool:
    if path.is_symlink():
        return True
    is_junction = getattr(path, "is_junction", None)
    return bool(is_junction and is_junction())


def make_link(source: Path, target: Path) -> str:
    if os.name == "nt":
        try:
            import _winapi

            _winapi.CreateJunction(str(source), str(target))
            return "junction"
        except (ImportError, OSError):
            pass
    os.symlink(source, target, target_is_directory=True)
    return "symlink"


def remove(path: Path) -> None:
    if is_link(path):
        try:
            path.unlink()
        except (IsADirectoryError, PermissionError, OSError):
            os.rmdir(path)  # Windows junctions are removed as empty directories
    elif path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


def copy_tree(source: Path, target: Path) -> None:
    shutil.copytree(source, target, ignore=shutil.ignore_patterns(*IGNORED_NAMES, *(f"*{s}" for s in IGNORED_SUFFIXES)))


def base_dir(scope: str, workspace: Path | None, platform: str) -> Path:
    root = Path.home() if scope == "user" else workspace
    return root / PLATFORM_DIRS[platform]


def plan_targets(args: argparse.Namespace) -> list[tuple[str, Path]]:
    platforms = ["codex", "claude"] if args.platform == "both" else [args.platform]
    return [(platform, base_dir(args.scope, args.workspace, platform)) for platform in platforms]


def install(args: argparse.Namespace) -> dict:
    selected = set(args.skills.split(",")) if args.skills else None
    if selected:
        unknown = selected - set(package_items("skills", None))
        if unknown:
            raise SystemExit("unknown skills: " + ", ".join(sorted(unknown)))
    groups = {"skills": package_items("skills", selected), "vendor": package_items("vendor", None)}
    targets = plan_targets(args)
    mode = args.mode
    if mode == "auto":
        mode = "link" if len(targets) == 2 else "copy"
    report = {"package": str(PACKAGE), "scope": args.scope, "mode": mode, "dry_run": args.dry_run,
              "installed": [], "unchanged": [], "updated": [], "linked": [], "conflicts": []}
    primary_platform, primary_base = targets[0]
    for index, (platform, base) in enumerate(targets):
        link_from_primary = index > 0 and mode == "link"
        for kind, items in groups.items():
            for name, source in items.items():
                target = base / kind / name
                label = f"{target.relative_to(base.parent).as_posix()}"
                expected = tree_digest(source)
                link_source = primary_base / kind / name
                if target.exists() or is_link(target):
                    if link_from_primary and is_link(target) and target.resolve() == link_source.resolve():
                        report["unchanged"].append(label)
                        continue
                    if not is_link(target) and tree_digest(target) == expected:
                        report["unchanged"].append(label)
                        continue
                    if not args.update:
                        report["conflicts"].append(label)
                        continue
                    if not args.dry_run:
                        remove(target)
                    report["updated"].append(label)
                else:
                    report["installed"].append(label)
                if args.dry_run:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                if link_from_primary:
                    try:
                        report["linked"].append(f"{label} ({make_link(link_source, target)})")
                        continue
                    except OSError:
                        pass  # no link permission: fall back to a plain copy
                copy_tree(source, target)
    if report["conflicts"]:
        # Nothing is decided while conflicts remain: leave AGENTS.md and CLAUDE.md as they are.
        report["rules"] = {"agents_md": "skipped (conflicts)", "claude_md": "skipped (conflicts)"}
    else:
        report["rules"] = ensure_rules(args)
    return report


def check(args: argparse.Namespace) -> dict:
    selected = set(args.skills.split(",")) if args.skills else None
    groups = {"skills": package_items("skills", selected), "vendor": package_items("vendor", None)}
    report = {"package": str(PACKAGE), "scope": args.scope, "ok": [], "missing": [], "outdated": []}
    for platform, base in plan_targets(args):
        for kind, items in groups.items():
            for name, source in items.items():
                target = base / kind / name
                label = target.relative_to(base.parent).as_posix()
                if not target.exists():
                    report["missing"].append(label)
                elif tree_digest(target) != tree_digest(source):
                    report["outdated"].append(label)
                else:
                    report["ok"].append(label)
    report["rules"] = ensure_rules(args, check_only=True)  # informational: does not change the exit code
    return report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("workspace", nargs="?", type=Path, help="workspace root (required for --scope project)")
    parser.add_argument("--platform", choices=("codex", "claude", "both"), default="both")
    parser.add_argument("--scope", choices=("project", "user"), default="project")
    parser.add_argument("--mode", choices=("auto", "copy", "link"), default="auto",
                        help="auto: link Claude Code to the Codex copy when installing both, otherwise copy")
    parser.add_argument("--skills", help="comma-separated subset of skills (vendor material is always included)")
    parser.add_argument("--update", action="store_true", help="replace installed copies that differ from this package")
    parser.add_argument("--check", action="store_true", help="only report missing or outdated copies")
    parser.add_argument("--no-rules", action="store_true",
                        help="do not write the routing rules into <workspace>/AGENTS.md or the @AGENTS.md import into CLAUDE.md")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if args.scope == "project":
        if args.workspace is None:
            parser.error("workspace is required for --scope project")
        args.workspace = args.workspace.expanduser().resolve()
        if not args.workspace.is_dir():
            parser.error(f"workspace does not exist: {args.workspace}")
    return args


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parse_args(argv)
    if args.check:
        report = check(args)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1 if report["missing"] or report["outdated"] else 0
    report = install(args)
    if report["conflicts"]:
        report["next_step"] = "These locations already hold different content. Once you are sure it can be replaced, run again with --update (local edits there will be overwritten)."
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["conflicts"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
