#!/usr/bin/env python3
"""Read persisted agent conversations read-only (stdlib only).

Codex: through the local `codex app-server` read methods.
Claude Code: from local session files under ~/.claude/projects (or $CLAUDE_CONFIG_DIR/projects),
exposed through the same read methods so list/read/search/show behave identically.
"""

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import queue
import re
import shutil
import subprocess
import sys
import threading
import time


READ_METHODS = {
    "initialize", "thread/list", "thread/read", "thread/turns/list", "thread/items/list"
}
MESSAGE_TYPES = {"userMessage", "agentMessage"}
ACTION_TYPES = {
    "commandExecution", "fileChange", "mcpToolCall", "dynamicToolCall",
    "functionCallOutput", "webSearch", "imageView", "imageGeneration",
    "plan", "enteredReviewMode", "exitedReviewMode", "contextCompaction",
    "collabAgentToolCall", "collabToolCall", "subAgentActivity",
}


class HistoryError(Exception):
    pass


class AppServer:
    """Short-lived stdio connection; no generation or thread mutation methods."""

    def __init__(self, timeout=30):
        self.timeout = timeout
        self.messages = queue.Queue()
        self.serial = 0
        try:
            self.process = subprocess.Popen(
                ["codex", "app-server", "--stdio"], stdin=subprocess.PIPE,
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                text=True, encoding="utf-8", bufsize=1,
            )
        except FileNotFoundError as exc:
            raise HistoryError("codex not found; install or provide the Codex CLI in this environment.") from exc
        self.reader = threading.Thread(target=self._receive, daemon=True)
        self.reader.start()
        try:
            self.call("initialize", {
                "clientInfo": {"name": "read_session_context", "version": "1.0"},
                "capabilities": {"experimentalApi": True},
            })
            self._send({"method": "initialized", "params": {}})
        except Exception:
            self.close()
            raise

    def _receive(self):
        try:
            for line in self.process.stdout:
                try:
                    self.messages.put(json.loads(line))
                except ValueError:
                    continue
        finally:
            self.messages.put(None)

    def _send(self, message):
        try:
            self.process.stdin.write(json.dumps(message) + "\n")
            self.process.stdin.flush()
        except (BrokenPipeError, OSError) as exc:
            raise HistoryError("App Server connection lost.") from exc

    def call(self, method, params):
        if method not in READ_METHODS:
            raise HistoryError(f"read-only helper refuses to call: {method}")
        self.serial += 1
        request_id = self.serial
        self._send({"id": request_id, "method": method, "params": params})
        deadline = time.monotonic() + self.timeout
        while True:
            try:
                message = self.messages.get(timeout=max(0, deadline - time.monotonic()))
            except queue.Empty as exc:
                raise HistoryError(f"{method} timed out; no complete result.") from exc
            if message is None:
                raise HistoryError(f"App Server exited before returning {method}.")
            if "method" in message and "id" in message:
                # Do not authorize server-initiated execution or approval requests.
                self._send({"id": message["id"], "error": {
                    "code": -32601, "message": "Read-only history client"
                }})
                continue
            if message.get("id") != request_id:
                continue
            if "error" in message:
                error = message["error"]
                raise HistoryError(
                    f"{method}: {error.get('code')} {error.get('message')}. "
                    "Do not migrate storage, resume sessions or start a model just to read history; check whether the interface is supported."
                )
            return message.get("result", {})

    def close(self):
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
        self.reader.join(timeout=3)
        for stream in (self.process.stdin, self.process.stdout):
            if stream:
                stream.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def claude_root():
    base = os.environ.get("CLAUDE_CONFIG_DIR")
    return Path(base).expanduser() if base else Path.home() / ".claude"


def claude_project_dir_name(cwd):
    """Claude Code stores a project's sessions under its cwd with every non-alphanumeric char replaced by '-'."""
    return re.sub(r"[^A-Za-z0-9]", "-", str(cwd))


def epoch(value):
    if not isinstance(value, str):
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def block_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
            elif isinstance(block, dict):
                parts.append(f"<{block.get('type', 'content')} omitted>")
        return "\n".join(parts)
    return ""


class ClaudeTranscripts:
    """Read-only view of local Claude Code session files, served through the same
    read methods the Codex App Server exposes so every operation stays identical."""

    def __init__(self, root=None):
        self.projects = Path(root or claude_root()) / "projects"
        if not self.projects.is_dir():
            raise HistoryError(f"Claude Code session folder not found: {self.projects}; set CLAUDE_CONFIG_DIR to the configuration root if needed.")
        self._cache = {}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def close(self):
        self._cache.clear()

    # -- locating -------------------------------------------------------
    def session_file(self, thread_id):
        if not isinstance(thread_id, str) or not SAFE_ID.match(thread_id):
            raise HistoryError("malformed session ID.")
        matches = sorted(self.projects.glob(f"*/{thread_id}.jsonl"))
        if not matches:
            raise HistoryError(f"Claude Code session not found: {thread_id}")
        if len(matches) > 1:
            raise HistoryError("several project folders contain this session ID; the source is ambiguous.")
        return matches[0]

    def project_dirs(self, cwd):
        wanted = Path(cwd).expanduser()
        names = {claude_project_dir_name(wanted), claude_project_dir_name(wanted.resolve())}
        found = [self.projects / name for name in names if (self.projects / name).is_dir()]
        if found:
            return found
        # Long paths may be shortened on disk; fall back to the cwd recorded inside the files.
        target = os.path.normcase(str(wanted.resolve()))
        result = []
        for directory in self.projects.iterdir():
            if not directory.is_dir():
                continue
            for path in directory.glob("*.jsonl"):
                recorded = self.load(path)["thread"].get("cwd")
                if recorded and os.path.normcase(str(Path(recorded).resolve())) == target:
                    result.append(directory)
                    break
        return result

    # -- parsing --------------------------------------------------------
    def load(self, path):
        stat = path.stat()
        key = (str(path), stat.st_mtime_ns, stat.st_size)
        if key not in self._cache:
            records = []
            with path.open(encoding="utf-8", errors="replace") as stream:
                for line in stream:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        records.append(json.loads(line))
                    except ValueError:
                        continue  # a trailing line may still be being written
            self._cache[key] = self.build(path, records)
        return self._cache[key]

    def build(self, path, records):
        thread = {"id": path.stem, "source": "claude-code"}
        title = agent_name = summary = None
        turns, current, tools = [], None, {}

        def new_turn(identifier, timestamp):
            turn = {"id": identifier, "itemsView": "full", "status": None,
                    "startedAt": timestamp, "completedAt": timestamp, "items": []}
            turns.append(turn)
            return turn

        for record in records:
            kind = record.get("type")
            if kind == "custom-title":
                title = record.get("customTitle") or title
                continue
            if kind == "agent-name":
                agent_name = record.get("agentName") or agent_name
                continue
            if kind == "summary":
                summary = record.get("summary") or summary
                continue
            if record.get("isSidechain"):
                continue
            timestamp = record.get("timestamp")
            stamp = epoch(timestamp)
            if stamp is not None:
                thread["createdAt"] = min(thread.get("createdAt", stamp), stamp)
                thread["updatedAt"] = max(thread.get("updatedAt", stamp), stamp)
            if record.get("cwd") and "cwd" not in thread:
                thread["cwd"] = record["cwd"]
            if kind == "system" and record.get("subtype") == "compact_boundary" and current:
                current["items"].append({"id": record.get("uuid"), "type": "contextCompaction",
                                         "status": "completed"})
                continue
            if kind not in ("user", "assistant"):
                continue
            message = record.get("message") or {}
            content = message.get("content")
            identifier = record.get("uuid") or f"line-{len(turns)}"
            if kind == "user":
                if record.get("isMeta"):
                    continue  # injected caveats and command output, not user communication
                if record.get("isCompactSummary"):
                    current = current or new_turn(identifier, timestamp)
                    current["items"].append({"id": identifier, "type": "contextCompaction",
                                             "status": "completed", "summary": block_text(content)})
                    continue
                parts = content if isinstance(content, list) else (
                    [{"type": "text", "text": content}] if isinstance(content, str) else [])
                results = [p for p in parts if isinstance(p, dict) and p.get("type") == "tool_result"]
                human = [p for p in parts if isinstance(p, dict) and p.get("type") != "tool_result"]
                for result in results:
                    item = tools.get(result.get("tool_use_id"))
                    if item is not None:
                        item["status"] = "failed" if result.get("is_error") else "completed"
                        item["output"] = block_text(result.get("content"))
                if human:
                    if not results:
                        current = new_turn(identifier, timestamp)
                    current = current or new_turn(identifier, timestamp)
                    current["items"].append({"id": identifier, "type": "userMessage", "content": [
                        {"type": "text", "text": p.get("text", "")} if p.get("type") == "text" else p
                        for p in human]})
                if current is not None and timestamp:
                    current["completedAt"] = timestamp
                continue
            current = current or new_turn(f"preamble-{identifier}", timestamp)
            blocks = content if isinstance(content, list) else [{"type": "text", "text": block_text(content)}]
            for index, block in enumerate(blocks):
                if not isinstance(block, dict):
                    continue
                block_id = identifier if len(blocks) == 1 else f"{identifier}:{index}"
                block_type = block.get("type")
                if block_type == "text":
                    current["items"].append({"id": block_id, "type": "agentMessage", "text": block.get("text", "")})
                elif block_type == "tool_use":
                    item = {"id": block.get("id") or block_id, "type": "dynamicToolCall",
                            "status": "inProgress", "tool": block.get("name"),
                            "arguments": block.get("input")}
                    tools[block.get("id")] = item
                    current["items"].append(item)
                else:
                    current["items"].append({"id": block_id, "type": "reasoning"})
            if timestamp:
                current["completedAt"] = timestamp

        for position, turn in enumerate(turns):
            last = position == len(turns) - 1
            pending = any(i.get("status") == "inProgress" for i in turn["items"])
            spoken = [i for i in turn["items"] if i["type"] in ("agentMessage", "dynamicToolCall")]
            ended = bool(spoken) and spoken[-1]["type"] == "agentMessage" and not pending
            turn["status"] = "completed" if ended else ("inProgress" if last else "interrupted")
        first_user = next((i for t in turns for i in t["items"] if i["type"] == "userMessage"), None)
        preview = block_text(first_user["content"]) if first_user else ""
        thread["preview"] = preview[:200]
        thread["name"] = title or agent_name or summary or preview[:60]
        return {"thread": thread, "turns": turns}

    # -- read-only methods ----------------------------------------------
    def call(self, method, params):
        if method not in READ_METHODS:
            raise HistoryError(f"read-only helper refuses to call: {method}")
        if method == "initialize":
            return {}
        if method == "thread/list":
            return self.list(params)
        session = self.load(self.session_file(params.get("threadId")))
        if method == "thread/read":
            return {"thread": session["thread"]}
        if method == "thread/turns/list":
            rows = list(session["turns"])
            if params.get("sortDirection", "desc") == "desc":
                rows.reverse()
            return self.page(rows, params, 50)
        turn = next((t for t in session["turns"] if t["id"] == params.get("turnId")), None)
        rows = [{"turnId": turn["id"], "item": item} for item in turn["items"]] if turn else []
        return self.page(rows, params, 100)

    @staticmethod
    def page(rows, params, default_limit):
        try:
            start = int(params.get("cursor") or 0)
        except ValueError as exc:
            raise HistoryError("invalid page cursor.") from exc
        end = min(len(rows), start + int(params.get("limit") or default_limit))
        return {"data": rows[start:end], "nextCursor": str(end) if end < len(rows) else None}

    def list(self, params):
        if params.get("archived"):
            raise HistoryError("Claude Code has no archived session list; do not use --archived.")
        if params.get("cwd"):
            directories = self.project_dirs(params["cwd"])
        else:
            directories = [d for d in self.projects.iterdir() if d.is_dir()]
        threads = []
        for directory in directories:
            for path in directory.glob("*.jsonl"):
                threads.append(self.load(path)["thread"])
        term = (params.get("searchTerm") or "").casefold()
        if term:
            threads = [t for t in threads if term in (t.get("name") or "").casefold()]
        threads.sort(key=lambda t: t.get("updatedAt") or 0, reverse=True)
        return self.page(threads, params, 50)


def open_history_client(platform):
    if platform == "auto":
        if os.environ.get("CLAUDECODE") == "1" or os.environ.get("CLAUDE_CODE_SESSION_ID"):
            platform = "claude"
        elif os.environ.get("CODEX_THREAD_ID") or shutil.which("codex"):
            platform = "codex"
        elif (claude_root() / "projects").is_dir():
            platform = "claude"
        else:
            platform = "codex"
    return platform, (ClaudeTranscripts() if platform == "claude" else AppServer())


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def source(thread_id, turn_id, item_id=None):
    result = {"thread_id": thread_id, "turn_id": turn_id}
    if item_id is not None:
        result["item_id"] = item_id
    return result


def thread_summary(thread):
    return {key: thread[key] for key in (
        "id", "name", "preview", "cwd", "createdAt", "updatedAt", "status",
        "forkedFromId", "source"
    ) if key in thread}


def attachment(content):
    """Keep attachment references, not embedded media or large binary payloads."""
    result = {"type": content.get("type", "unknown"), "attachment_not_read": True}
    for key in ("path", "url", "imageUrl", "name", "id"):
        value = content.get(key)
        if isinstance(value, str):
            result[key] = "<embedded media omitted>" if value.startswith("data:") else value
    return result


def project_item(item, detail_chars=4000):
    kind = item.get("type")
    result = {"item_id": item.get("id"), "type": kind}
    if kind == "userMessage":
        result["role"] = "user"
        result["content"] = [
            {"type": "text", "text": c["text"]} if isinstance(c.get("text"), str)
            else attachment(c) for c in item.get("content", [])
        ]
    elif kind == "agentMessage":
        result.update(role="assistant", text=item.get("text", ""))
        for key in ("phase", "questions"):
            if item.get(key) is not None:
                result[key] = item[key]
    elif kind in ACTION_TYPES:
        # Status is always outside truncated details: a failed action stays failed.
        for key in ("status", "success", "exitCode"):
            if key in item:
                result[key] = item[key]
        details = {k: v for k, v in item.items()
                   if k not in {"id", "type", "status", "success", "exitCode"}}
        encoded = json.dumps(details, ensure_ascii=False)
        if detail_chars is not None and len(encoded) > detail_chars:
            result["details_excerpt"] = encoded[:detail_chars]
            result["details_truncated"] = True
            result["details_total_chars"] = len(encoded)
        else:
            result["details"] = details
    else:
        # Reasoning, injected hook prompts, and unknown internal records are not
        # user/assistant communication. Never turn them into a transcript.
        return None
    return result


def turn_record(thread_id, turn):
    items, omitted = [], {}
    for item in turn.get("items", []):
        projected = project_item(item)
        if projected is None:
            kind = item.get("type", "unknown")
            omitted[kind] = omitted.get(kind, 0) + 1
        else:
            projected["source"] = source(thread_id, turn["id"], item.get("id"))
            items.append(projected)
    return {
        "record": "turn", "source": source(thread_id, turn["id"]),
        "status": turn.get("status"), "started_at": turn.get("startedAt"),
        "completed_at": turn.get("completedAt"), "items": items,
        "omitted_item_types": omitted,
    }


def check_cursor(cursor, seen):
    if cursor is not None:
        if cursor in seen:
            raise HistoryError("page cursor repeated; stopped. Do not claim that the whole history was read.")
        seen.add(cursor)


def metadata(client, thread_id):
    return client.call("thread/read", {"threadId": thread_id, "includeTurns": False})["thread"]


def list_threads(client, args, emit):
    cursor, seen, total = args.cursor, set(), 0
    while total < args.limit:
        check_cursor(cursor, seen)
        params = {
            "limit": min(50, args.limit - total), "sortKey": "updated_at",
            "sortDirection": "desc", "archived": args.archived,
            "useStateDbOnly": True,
            "sourceKinds": ["cli", "vscode", "appServer", "exec"],
        }
        if cursor is not None:
            params["cursor"] = cursor
        if not args.all_projects:
            params["cwd"] = str(Path(args.cwd).expanduser().resolve())
        if args.title:
            params["searchTerm"] = args.title
        page = client.call("thread/list", params)
        current = {os.environ.get("CLAUDE_CODE_SESSION_ID"), os.environ.get("CODEX_THREAD_ID")} - {None, ""}
        for thread in page.get("data", []):
            if args.since is None or thread.get("updatedAt", 0) >= args.since:
                summary = thread_summary(thread)
                if summary.get("id") in current:
                    summary["is_current"] = True  # the session doing the reading; exclude when resuming
                emit({"record": "session", "thread": summary})
                total += 1
        cursor = page.get("nextCursor")
        if cursor is None:
            break
    return {
        "record": "coverage", "operation": "list", "sessions_returned": total,
        "next_cursor": cursor, "complete_scan": cursor is None,
        "title_filter_is_not_full_text_search": True,
    }


def read_history(client, args, emit):
    thread = metadata(client, args.thread)
    emit({"record": "session", "thread": thread_summary(thread),
          "observed_at": now(), "order": "newest_first"})
    cursor, seen, total, newest = args.cursor, set(), 0, None
    anchor_found = False
    exhaustive = args.all or args.after_turn is not None
    while True:
        check_cursor(cursor, seen)
        params = {
            "threadId": args.thread, "itemsView": "full", "sortDirection": "desc",
            "limit": 50 if exhaustive else min(50, args.limit - total),
        }
        if cursor is not None:
            params["cursor"] = cursor
        page = client.call("thread/turns/list", params)
        for turn in page.get("data", []):
            if newest is None:
                newest = turn["id"]
            if turn.get("itemsView") not in (None, "full"):
                raise HistoryError("the server did not return full turns; a display summary is not the complete record.")
            emit(turn_record(args.thread, turn))
            total += 1
            if turn["id"] == args.after_turn:
                anchor_found = True
                break
        cursor = page.get("nextCursor")
        if anchor_found or cursor is None or (not exhaustive and total >= args.limit):
            break
    if args.after_turn and not anchor_found:
        raise HistoryError("the incremental anchor does not exist; the session may have been rolled back or the wrong one chosen. Read the range again.")
    return {
        "record": "coverage", "operation": "read", "thread_id": args.thread,
        "scope": "since_anchor_inclusive" if args.after_turn else "history",
        "turns_returned": total, "scope_complete": anchor_found or cursor is None,
        "start_cursor": args.cursor,
        "complete_history": not args.cursor and not args.after_turn and cursor is None,
        "next_cursor": None if anchor_found else cursor,
        "overlap_anchor_included": anchor_found,
        "checkpoint": None if args.cursor else {
            "thread_id": args.thread, "last_turn_id": newest, "observed_at": now(),
        },
        "live_history_is_not_atomic_snapshot": True,
    }


def searchable_text(item, actions=False):
    if item.get("type") not in MESSAGE_TYPES and not actions:
        return ""
    projected = project_item(item, detail_chars=None)
    if projected is None:
        return ""
    if projected.get("role") == "user":
        return "\n".join(c.get("text", "") for c in projected["content"])
    if projected.get("role") == "assistant":
        return projected["text"] + (
            "\n" + json.dumps(projected["questions"], ensure_ascii=False)
            if "questions" in projected else ""
        )
    return json.dumps(projected, ensure_ascii=False)


def search_history(client, args, emit):
    emit({"record": "session", "thread": thread_summary(metadata(client, args.thread)),
          "observed_at": now()})
    cursor, seen, turns, hits = None, set(), 0, 0
    for_query = [q.casefold() for q in args.query]
    while True:
        check_cursor(cursor, seen)
        params = {"threadId": args.thread, "limit": 50,
                  "itemsView": "full", "sortDirection": "desc"}
        if cursor is not None:
            params["cursor"] = cursor
        page = client.call("thread/turns/list", params)
        for turn in page.get("data", []):
            if turn.get("itemsView") not in (None, "full"):
                raise HistoryError("full-text search needs full turns; do not search display summaries and claim the text was searched.")
            turns += 1
            for item in turn.get("items", []):
                text = searchable_text(item, args.actions)
                folded = text.casefold()
                matched = [q for q in for_query if q in folded]
                if not matched:
                    continue
                position = folded.find(matched[0])
                # This is a discovery excerpt, never an exact quotation API.
                start = max(0, position - 180)
                end = min(len(text), position + len(matched[0]) + 350)
                emit({"record": "match", "source": source(args.thread, turn["id"], item.get("id")),
                      "item_type": item.get("type"), "turn_status": turn.get("status"),
                      "matched_queries": matched, "excerpt": text[start:end],
                      "excerpt_only": True})
                hits += 1
                if hits >= args.max_hits:
                    return {"record": "coverage", "operation": "search", "hits": hits,
                            "turns_scanned": turns, "complete_scan": False,
                            "stop_reason": "hit_limit", "queries": args.query}
        cursor = page.get("nextCursor")
        if cursor is None:
            return {"record": "coverage", "operation": "search", "hits": hits,
                    "turns_scanned": turns, "complete_scan": True,
                    "stop_reason": "end_of_history", "queries": args.query}


def show_source(client, args, emit):
    cursor, seen, selected = None, set(), []
    while True:
        check_cursor(cursor, seen)
        params = {"threadId": args.thread, "turnId": args.turn,
                  "limit": 100, "sortDirection": "asc"}
        if cursor is not None:
            params["cursor"] = cursor
        page = client.call("thread/items/list", params)
        for entry in page.get("data", []):
            if entry.get("turnId") != args.turn:
                raise HistoryError("the server returned a different turn; stopped locating the original text.")
            item = entry["item"]
            if args.item and item.get("id") != args.item:
                continue
            projected = project_item(item, detail_chars=None)
            if projected is None:
                if args.item:
                    raise HistoryError("this item is not an exportable conversation or work record.")
                continue
            selected.append(projected)
        cursor = page.get("nextCursor")
        if (args.item and selected) or cursor is None:
            break
    if not selected:
        raise HistoryError("the requested record was not found; the original text is never rebuilt from a summary.")
    text = json.dumps(selected[0] if args.item else selected, ensure_ascii=False, indent=2)
    if args.offset > len(text):
        raise HistoryError("offset is beyond the end of the text.")
    end = min(len(text), args.offset + args.chars)
    emit({"record": "source_excerpt", "source": source(args.thread, args.turn, args.item),
          "encoding": "json", "offset": args.offset, "end_offset": end,
          "total_chars": len(text), "text": text[args.offset:end],
          "complete": args.offset == 0 and end == len(text),
          "next_offset": end if end < len(text) else None})
    return {"record": "coverage", "operation": "show", "items_found": len(selected),
            "scope_complete": args.offset == 0 and end == len(text)}


def positive(value):
    n = int(value)
    if n <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return n


def iso_time(value):
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use an ISO date or time, for example 2026-09-28T00:00:00+00:00") from exc


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--platform", choices=("auto", "codex", "claude"), default="auto",
                   help="session source; auto follows the current environment (place it before the subcommand)")
    sub = p.add_subparsers(dest="operation", required=True)
    ls = sub.add_parser("list", help="list candidate sessions of the current project; title filters titles only")
    scope = ls.add_mutually_exclusive_group()
    scope.add_argument("--cwd", default=os.getcwd())
    scope.add_argument("--all-projects", action="store_true")
    ls.add_argument("--title")
    ls.add_argument("--since", type=iso_time, help="filter by last update time of the session")
    ls.add_argument("--archived", action="store_true")
    ls.add_argument("--limit", type=positive, default=20)
    ls.add_argument("--cursor")
    rd = sub.add_parser("read", help="read session turns; full or incremental reads go to the given temporary file")
    rd.add_argument("thread", help="exact session UUID")
    mode = rd.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true")
    mode.add_argument("--after-turn", help="this turn and everything after it, to complete an unfinished last turn")
    mode.add_argument("--cursor", help="coverage.next_cursor of the previous page")
    rd.add_argument("--limit", type=positive, default=10)
    se = sub.add_parser("search", help="literal search in the conversation text of one session")
    se.add_argument("thread")
    se.add_argument("--query", action="append", required=True, help="repeatable; several keywords are combined with OR")
    se.add_argument("--actions", action="store_true", help="also search work records")
    se.add_argument("--max-hits", type=positive, default=20)
    sh = sub.add_parser("show", help="look up the original text or work evidence by turn/item ID")
    sh.add_argument("thread")
    sh.add_argument("--turn", required=True)
    sh.add_argument("--item")
    sh.add_argument("--offset", type=int, default=0)
    sh.add_argument("--chars", type=positive, default=12000)
    for command in (ls, rd, se, sh):
        command.add_argument("--out", type=Path, help="create a JSONL file; existing files are never overwritten")
    return p


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    if args.operation == "read" and (args.all or args.after_turn) and not args.out:
        p.error("full or incremental reads need --out with a temporary file, so terminal truncation cannot hide content.")
    if args.operation == "show" and args.offset < 0:
        p.error("offset must not be negative")
    if args.operation == "search" and any(not q for q in args.query):
        p.error("query must not be empty")
    stream = sys.stdout
    try:
        if args.out:
            fd = os.open(args.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            stream = os.fdopen(fd, "w", encoding="utf-8")
        def emit(record):
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
        platform, client = open_history_client(args.platform)
        with client:
            action = {"list": list_threads, "read": read_history,
                      "search": search_history, "show": show_source}[args.operation]
            coverage = action(client, args, emit)
            coverage["platform"] = platform
            emit(coverage)
        if args.out:
            print(json.dumps({"output": str(args.out.resolve()), **coverage}, ensure_ascii=False))
        return 0
    except (HistoryError, OSError, KeyError, ValueError) as exc:
        message = str(exc)
        if stream is not sys.stdout:
            stream.write(json.dumps({"record": "error", "scope_complete": False,
                                     "message": message}, ensure_ascii=False) + "\n")
        print(json.dumps({"error": message, "scope_complete": False}, ensure_ascii=False), file=sys.stderr)
        return 1
    finally:
        if stream is not sys.stdout:
            stream.close()


if __name__ == "__main__":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8")
    sys.exit(main())
