#!/usr/bin/env python3
"""Snapshot or check explicitly listed delivery files; never evaluate behavior."""

import argparse
import sys
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import tempfile
from datetime import datetime, timezone


class ManifestError(ValueError):
    pass


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ManifestError(f"{label} must be non-empty text")


def project_file(root, value):
    require_text(value, "path")
    relative = PurePosixPath(value)
    if (relative.is_absolute() or "\\" in value or ":" in value
            or any(part in {"", ".", ".."} for part in value.split("/"))):
        raise ManifestError(f"path must be a normalized file path relative to the project: {value}")
    path = root.joinpath(*relative.parts).resolve()
    try:
        path.relative_to(root)
    except ValueError as exc:
        raise ManifestError(f"path points outside the project root: {value}") from exc
    if not path.is_file():
        raise ManifestError(f"file does not exist or is not a regular file: {value}")
    return path


def validate_structure(document):
    if not isinstance(document, dict):
        raise ManifestError("the manifest must be a JSON object")
    if type(document.get("schema_version")) is not int or document["schema_version"] != 1:
        raise ManifestError("schema_version must be 1")
    for key in ("project", "release", "scope"):
        require_text(document.get(key), key)
    for key in ("inputs", "artifacts", "omissions"):
        if not isinstance(document.get(key), list):
            raise ManifestError(f"{key} must be an array")
    if not document["inputs"] or not document["artifacts"]:
        raise ManifestError("inputs and artifacts each need at least one entry")

    identifiers = set()
    for group in ("inputs", "artifacts", "omissions"):
        paths = set()
        for index, item in enumerate(document[group]):
            label = f"{group}[{index}]"
            if not isinstance(item, dict):
                raise ManifestError(f"{label} must be an object")
            fields = {"inputs": ("path", "role"),
                      "artifacts": ("id", "title", "path", "audience"),
                      "omissions": ("id", "title", "reason", "next_step")}[group]
            for key in fields:
                require_text(item.get(key), f"{label}.{key}")
            if "id" in fields:
                if item["id"] in identifiers:
                    raise ManifestError(f"duplicate delivery ID: {item['id']}")
                identifiers.add(item["id"])
            if "path" in fields:
                if item["path"] in paths:
                    raise ManifestError(f"duplicate path in {group}: {item['path']}")
                paths.add(item["path"])
            if group == "artifacts" and item["audience"] not in {"recipient", "internal"}:
                raise ManifestError(f"{label}.audience must be recipient or internal")


def fingerprint(path):
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


SKIP_DIRS = {".git", ".fde", ".codex", ".agents", ".claude", "node_modules", "__pycache__", ".venv", "venv"}


def internal_files(root):
    """Files that belong to the team only: under an internal folder, marked internal, or holding local settings/secrets."""
    found = []
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        internal = "internal" in {p.lower() for p in Path(folder).relative_to(root).parts}
        for name in names:
            lower = name.lower()
            if internal or re.search(r"(?:^|[-_ ])internal(?:[-_ ]only)?\.(?:md|docx?|xlsx?|pdf|txt|csv)$", lower) or lower == ".env" or lower.startswith((".env.", "local_settings", "secrets.")):
                found.append((Path(folder) / name).relative_to(root).as_posix())
    return found


def internal_mentions(document, root):
    """Recipient material must neither include nor name internal files."""
    internal = internal_files(root)
    errors = []
    for item in document["artifacts"]:
        if item["audience"] != "recipient":
            continue
        if item["path"] in internal:
            errors.append(f"artifacts: an internal file cannot be marked recipient: {item['path']}")
            continue
        try:
            text = project_file(root, item["path"]).read_text(encoding="utf-8")
        except (ManifestError, OSError, UnicodeError):
            continue
        named = [value for value in internal if PurePosixPath(value).name in text]
        if named:
            errors.append(f"artifacts: {item['path']} names internal files: {', '.join(named)}; remove them from customer material and tell the user about exclusions in the conversation only")
    return errors


def inspect_files(document, root, manifest, operation):
    errors = internal_mentions(document, root)
    for group in ("inputs", "artifacts"):
        for item in document[group]:
            try:
                path = project_file(root, item["path"])
                if path == manifest:
                    raise ManifestError("the manifest cannot list itself")
                digest, size = fingerprint(path)
                if group == "artifacts" and size == 0:
                    raise ManifestError(f"delivery file is empty: {item['path']}")
                if operation == "snapshot":
                    item.update(sha256=digest, bytes=size)
                    continue
                saved_digest = item.get("sha256")
                if not isinstance(saved_digest, str) or not re.fullmatch(r"[0-9a-f]{64}", saved_digest):
                    raise ManifestError(f"missing a valid SHA-256: {item['path']}")
                if type(item.get("bytes")) is not int or item["bytes"] < 0:
                    raise ManifestError(f"missing a valid byte count: {item['path']}")
                if digest != saved_digest or size != item["bytes"]:
                    raise ManifestError(f"file has changed; re-check the version and whether the evidence still applies: {item['path']}")
            except (ManifestError, OSError, RuntimeError) as exc:
                errors.append(f"{group}: {exc}")
    return errors


def save_manifest(path, document):
    """Replace only after the full snapshot has been successfully inspected."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".delivery-manifest-", delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(document, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        temporary.chmod(path.stat().st_mode & 0o777)
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def process(operation, project, manifest_path):
    result = {"ok": False, "operation": operation, "validation": "files_and_hashes",
              "behavior": "not_evaluated", "recipient_signoff": "not_evaluated",
              "errors": []}
    try:
        root = Path(project).resolve()
        if not root.is_dir():
            raise ManifestError("project root does not exist or is not a directory")
        manifest = project_file(root, manifest_path)
        document = json.loads(manifest.read_text(encoding="utf-8"))
        validate_structure(document)
        result.update(inputs=len(document["inputs"]), artifacts=len(document["artifacts"]),
                      omissions=len(document["omissions"]))
        result["errors"] = inspect_files(document, root, manifest, operation)
        if not result["errors"]:
            if operation == "snapshot":
                document["prepared_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
                save_manifest(manifest, document)
            result["ok"] = True
    except json.JSONDecodeError as exc:
        result["errors"] = [f"JSON syntax error at line {exc.lineno}, column {exc.colno}"]
    except (ManifestError, OSError, UnicodeError, RuntimeError) as exc:
        result["errors"] = [str(exc)]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("snapshot", "check"))
    parser.add_argument("--project", required=True, help="root of the actual application")
    parser.add_argument("--manifest", required=True, help="path of the manifest JSON, relative to the application root")
    args = parser.parse_args()
    result = process(args.operation, args.project, args.manifest)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8")
    raise SystemExit(main())
