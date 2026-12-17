#!/usr/bin/env python3
"""Build a standalone HTML page from explicitly listed normalized documents and project review data. Standard library only."""

import argparse
import sys
import hashlib
import html
import json
from pathlib import Path
import re


CATEGORIES = {"requirements", "agreements", "communications", "materials", "questions"}
ORIGINS = {"Stated in source", "Summarized from records", "Suggested, pending confirmation"}


def read_document(path, source):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != source["sha256"]:
        raise ValueError(f"source has changed; check the review content and update the checksum: {path}")
    text = raw.decode("utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError(f"source lacks normalized metadata: {path}")
    metadata, body = match.groups()
    meta = {}
    for key in ("id", "type", "source_date"):
        entry = re.search(rf"^{key}:\s*(.*?)\s*$", metadata, re.M)
        if not entry:
            raise ValueError(f"source lacks {key}: {path}")
        value = entry[1]
        try:
            meta[key] = json.loads(value)
        except json.JSONDecodeError:
            meta[key] = value.strip("\"'")
    if meta["id"] != source["id"]:
        raise ValueError(f"source id does not match: {path}")
    title = re.search(r"^# (.+)$", body, re.M)
    headings = list(re.finditer(r"^## ([A-Za-z0-9][A-Za-z0-9_-]*) (.+)$", body, re.M))
    if not title or not headings:
        raise ValueError(f"source lacks a title or stable item ids: {path}")
    sections = []
    for i, heading in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(body)
        section_text = re.sub(r'<a id="[^"]+"></a>\s*', "", body[heading.end():end]).strip()
        sections.append({"id": heading[1], "title": heading[2], "text": section_text})
    return {"id": meta["id"], "type": meta["type"], "date": meta["source_date"],
            "title": title[1], "sections": sections, "sha256": source["sha256"]}


def build(input_path, output_path):
    data = json.loads(input_path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1:
        raise ValueError("unsupported review data format")
    for field in ("id", "title", "subtitle", "summary", "scope", "as_of", "review_note"):
        if not isinstance(data["project"].get(field), str) or not data["project"][field].strip():
            raise ValueError(f"project lacks a valid field: {field}")
    documents = []
    for source in data["sources"]:
        path = (input_path.parent / source["path"]).resolve()
        if path.suffix.lower() != ".md":
            raise ValueError(f"only explicitly listed normalized Markdown is accepted: {path}")
        documents.append(read_document(path, source))
    if len({d["id"] for d in documents}) != len(documents):
        raise ValueError("duplicate source document ids")
    refs = [s["id"] for d in documents for s in d["sections"]]
    if len(set(refs)) != len(refs):
        raise ValueError("duplicate source item ids")
    ids = set()
    for item in data["items"]:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", item["id"]) or item["id"] in ids:
            raise ValueError("invalid or duplicate review item id")
        ids.add(item["id"])
        if item["category"] not in CATEGORIES or item["origin"] not in ORIGINS:
            raise ValueError(f"invalid item category or origin: {item['id']}")
        if not item["references"] or not set(item["references"]) <= set(refs):
            raise ValueError(f"item references a source that does not exist: {item['id']}")
        for field in ("title", "summary"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f"item lacks {field}: {item['id']}")
        if not item.get("fields") or any(not isinstance(f.get(k), str) for f in item["fields"] for k in ("label", "value")):
            raise ValueError(f"invalid item details: {item['id']}")
        if item.get("date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", item["date"]):
            raise ValueError(f"invalid item date: {item['id']}")
    relationships = data.get("relationships", [])
    by_id = {item["id"]: item for item in data["items"]}
    pairs = set()
    for edge in relationships:
        requirement = by_id.get(edge.get("requirement"))
        target = by_id.get(edge.get("target"))
        if not requirement or requirement["category"] != "requirements" or not target or target["category"] == "requirements":
            raise ValueError("a relationship must point from a requirement to an existing agreement, communication, material or open question")
        pair = (requirement["id"], target["id"])
        if pair in pairs or not isinstance(edge.get("reason"), str) or not edge["reason"].strip():
            raise ValueError(f"duplicate relationship or missing reason: {pair}")
        pairs.add(pair)
        evidence = set(edge.get("references", []))
        if not evidence or not evidence <= set(refs) or not evidence.intersection(requirement["references"]) or not evidence.intersection(target["references"]):
            raise ValueError(f"a relationship needs evidence from the actual sources of both sides: {pair}")
    payload = {"schema_version": 1, "project": data["project"], "documents": documents, "items": data["items"]}
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    payload["revision"] = hashlib.sha256(canonical.encode()).hexdigest()[:16]
    # Relationships are a separate layer. While sources and items are unchanged, existing review comments stay valid.
    payload["relationships"] = relationships
    payload["relationship_revision"] = hashlib.sha256(json.dumps(relationships, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]
    for document, source in zip(documents, data["sources"]):
        document["filename"] = Path(source["path"]).name
    embedded = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    template = Path(__file__).resolve().parents[1] / "assets/panel.html"
    page = template.read_text(encoding="utf-8").replace("__PROJECT_TITLE__", html.escape(data["project"]["title"])).replace("__REVIEW_DATA__", embedded)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(page, encoding="utf-8")
    print(f"wrote {output_path}: {len(documents)} documents, {len(refs)} source items, {len(ids)} review items, revision {payload['revision']}")


if __name__ == "__main__":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        build(args.input.resolve(), args.output.resolve())
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"cannot build the panel: {error}\n")
