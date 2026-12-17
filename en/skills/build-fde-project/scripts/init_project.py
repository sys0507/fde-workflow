#!/usr/bin/env python3
"""Create the non-destructive standard workspace entry and project skeleton for a new FDE project."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


SOURCE_DIRECTORIES = {
    "frontend": "Front-end product code, static assets, tests and its own configuration.",
    "backend": "Back end, Agent/LLM, data services, tests and its own configuration.",
}
DOC_DIRECTORIES = (
    "docs/specs",
    "docs/architecture",
    "docs/verification",
)

PROJECT_DIR_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
# Same markers as scripts/install_skills.py, so a workspace AGENTS.md written by either script is
# recognised (and updated in place) by the other.
ROUTING_MARK = "<!-- fde-routing:begin"
ROUTING_BEGIN = ROUTING_MARK + " (managed by scripts/install_skills.py; edits inside this block are overwritten) -->"
ROUTING_END = "<!-- fde-routing:end -->"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize a standard project skeleton and workspace entry without overwriting files."
    )
    parser.add_argument("project", type=Path, help="Target project root (sibling of the workspace Raw/ folder)")
    parser.add_argument(
        "--product-name",
        help="Product name shown in documents and UI; defaults to the project folder name",
    )
    parser.add_argument("--summary", required=True, help="One-sentence product positioning")
    parser.add_argument(
        "--without",
        action="append",
        default=[],
        choices=sorted(SOURCE_DIRECTORIES),
        help="Skip a default source directory; repeatable",
    )
    parser.add_argument(
        "--no-workspace-entry",
        action="store_true",
        help="Do not create Raw/, AGENTS.md or CLAUDE.md in the parent workspace",
    )
    parser.add_argument("--dry-run", action="store_true", help="Report changes without writing")
    return parser.parse_args()


def render(template: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def workspace_pointer(agents: Path, project: Path, product_name: str) -> bool:
    """Append a pointer to the product project to a workspace AGENTS.md that carries the routing block
    (written by scripts/install_skills.py). Files without that block are user-owned and stay untouched.
    Returns True if the pointer was appended."""
    with agents.open("r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if ROUTING_MARK not in text or f"{project.name}/AGENTS.md" in text:
        return False
    newline = "\r\n" if "\r\n" in text else "\n"
    section = newline.join([
        "",
        "## Product project",
        "",
        f"- `{project.name}/`: the product project ({product_name}). Read `{project.name}/AGENTS.md` before working on product requirements, specs, development, acceptance or delivery.",
        "",
    ])
    with agents.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text + ("" if text.endswith("\n") else newline) + section)
    return True


def check_inside(target: Path, boundary: Path, label: str) -> None:
    resolved = target.resolve()
    if resolved != boundary and not resolved.is_relative_to(boundary):
        raise SystemExit(f"required {label} resolves outside {boundary}: {target}")


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = parse_args()
    summary = args.summary.strip()
    if not summary:
        raise SystemExit("--summary must not be empty")

    project = args.project.expanduser().resolve()
    if not PROJECT_DIR_PATTERN.fullmatch(project.name):
        raise SystemExit(
            "project folder name must use ASCII letters, digits, '-' or '_' and start with a letter; "
            "examples: OrderAssistant, order-assistant"
        )
    product_name = (args.product_name or project.name).strip()
    if not product_name:
        raise SystemExit("--product-name must not be empty")
    if project.exists() and not project.is_dir():
        raise SystemExit(f"target project root is not a directory: {project}")
    workspace = project.parent

    skill_root = Path(__file__).resolve().parents[1]
    assets = skill_root / "assets"
    skills_root = skill_root.parent
    templates = {
        "README.md": assets / "README.template.md",
        "AGENTS.md": assets / "AGENTS.template.md",
        "docs/PRD.md": skills_root / "product-prd/assets/PRD.template.md",
        "docs/specs/product-spec.md": (
            skills_root / "product-spec/assets/product-spec.template.md"
        ),
        "docs/specs/feature-map.md": (
            skills_root / "feature-spec-planning/assets/feature-map.template.md"
        ),
        "docs/architecture/architecture.md": assets / "architecture.template.md",
    }
    workspace_template = assets / "WORKSPACE-AGENTS.template.md"
    routing_snippet = assets / "ROUTING.snippet.md"
    required_templates = [*templates.values(), routing_snippet]
    if not args.no_workspace_entry:
        required_templates.append(workspace_template)
    missing_templates = [str(path) for path in required_templates if not path.is_file()]
    if missing_templates:
        raise SystemExit(
            "required project-level workflow templates are missing: "
            + ", ".join(missing_templates)
        )

    source_dirs = [name for name in SOURCE_DIRECTORIES if name not in args.without]
    directories = (*source_dirs, *DOC_DIRECTORIES)
    values = {
        "PROJECT_DIR_NAME": project.name,
        "PRODUCT_NAME": product_name,
        "PUBLIC_NAME": product_name,  # placeholder name used by older templates
        "SUMMARY": summary,
        "DATE": date.today().isoformat(),
        "ROUTING_RULES": routing_snippet.read_text(encoding="utf-8").strip(),
        "SOURCE_DIRS": "\n".join(
            f"- `{name}/`: {SOURCE_DIRECTORIES[name]}" for name in source_dirs
        ),
    }

    # Validate every target before writing anything.
    file_targets = [project / relative for relative in (*templates, "CLAUDE.md")]
    directory_targets = {project / relative for relative in directories}
    for target in file_targets + list(directory_targets):
        directory_targets.update(
            parent for parent in target.parents if parent != project and project in parent.parents
        )
    for target in sorted(directory_targets, key=lambda path: (len(path.parts), str(path))):
        check_inside(target, project, "directory")
        if (target.exists() or target.is_symlink()) and not target.is_dir():
            raise SystemExit(f"required directory path is occupied by a file: {target}")
    for target in file_targets:
        check_inside(target, project, "file")
        if (target.exists() or target.is_symlink()) and not target.is_file():
            raise SystemExit(f"required file path is occupied by a non-file: {target}")

    workspace_files: dict[str, str] = {}
    raw_dir = workspace / "Raw"
    if not args.no_workspace_entry:
        if (raw_dir.exists() or raw_dir.is_symlink()) and not raw_dir.is_dir():
            raise SystemExit(f"workspace Raw path is occupied by a file: {raw_dir}")
        workspace_values = {
            **values,
            "ROUTING_RULES": f"{ROUTING_BEGIN}\n{values['ROUTING_RULES']}\n{ROUTING_END}",
        }
        workspace_files = {
            "AGENTS.md": render(workspace_template.read_text(encoding="utf-8"), workspace_values),
            "CLAUDE.md": "@AGENTS.md\n",
        }
        for name in workspace_files:
            target = workspace / name
            if (target.exists() or target.is_symlink()) and not target.is_file():
                raise SystemExit(f"workspace file path is occupied by a non-file: {target}")

    rendered = {
        relative: render(path.read_text(encoding="utf-8"), values)
        for relative, path in templates.items()
    }
    rendered["CLAUDE.md"] = "@AGENTS.md\n"

    created_dirs: list[str] = []
    created_files: list[str] = []
    kept_files: list[str] = []
    appended_files: list[str] = []

    if not args.no_workspace_entry:
        if not raw_dir.exists():
            created_dirs.append("../Raw")
            if not args.dry_run:
                raw_dir.mkdir(parents=True, exist_ok=True)
        for name, content in workspace_files.items():
            target = workspace / name
            if target.exists():
                kept_files.append(f"../{name}")
                if name == "AGENTS.md" and not args.dry_run and workspace_pointer(target, project, product_name):
                    appended_files.append("../AGENTS.md")
                continue
            created_files.append(f"../{name}")
            if not args.dry_run:
                workspace.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")

    for relative in directories:
        target = project / relative
        if not target.exists():
            created_dirs.append(relative)
            if not args.dry_run:
                target.mkdir(parents=True, exist_ok=True)

    for relative, content in rendered.items():
        target = project / relative
        if target.exists():
            kept_files.append(relative)
            continue
        created_files.append(relative)
        if not args.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

    print(
        json.dumps(
            {
                "workspace": str(workspace),
                "project": str(project),
                "project_directory_name": project.name,
                "product_name": product_name,
                "source_directories": source_dirs,
                "dry_run": args.dry_run,
                "created_directories": created_dirs,
                "created_files": created_files,
                "kept_files": kept_files,
                "appended_files": appended_files,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
