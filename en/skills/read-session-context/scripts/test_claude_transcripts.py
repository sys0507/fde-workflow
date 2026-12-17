#!/usr/bin/env python3
"""Synthetic Claude Code transcripts. No real history, credentials, or model calls."""

import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import session_history as history


SESSION = "11111111-2222-3333-4444-555555555555"


def rec(kind, uuid, ts, content=None, **extra):
    record = {"type": kind, "uuid": uuid, "timestamp": ts, "sessionId": SESSION,
              "cwd": extra.pop("cwd", None), "isSidechain": False}
    if content is not None:
        record["message"] = {"role": "assistant" if kind == "assistant" else "user", "content": content}
    record.update(extra)
    return record


def records(cwd):
    return [
        {"type": "custom-title", "customTitle": "Plan discussion", "sessionId": SESSION},
        rec("user", "u1", "2026-11-01T01:00:00Z", "The goal is to view orders. Discuss plan A first, do not send email.", cwd=cwd),
        rec("assistant", "a1", "2026-11-01T01:00:05Z", [
            {"type": "thinking", "thinking": "INTERNAL_NOT_FOR_TRANSCRIPT"},
        ], cwd=cwd),
        rec("assistant", "a2", "2026-11-01T01:00:06Z", [{"type": "text", "text": "I suggest plan A."}], cwd=cwd),
        rec("user", "u2", "2026-11-01T02:00:00Z", [{"type": "text", "text": "I agree to plan A, please run the check."}], cwd=cwd),
        rec("assistant", "a3", "2026-11-01T02:00:03Z", [
            {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": "run-checks"}},
        ], cwd=cwd),
        rec("user", "r1", "2026-11-01T02:00:09Z", [
            {"type": "tool_result", "tool_use_id": "toolu_1", "is_error": True, "content": "check failed"},
        ], cwd=cwd),
        rec("assistant", "a4", "2026-11-01T02:00:10Z", [{"type": "text", "text": "Already done."}], cwd=cwd),
        rec("user", "meta", "2026-11-01T02:00:11Z", "INJECTED_NOT_USER_COMMUNICATION", cwd=cwd, isMeta=True),
        {**rec("user", "side", "2026-11-01T02:00:12Z", "SIDECHAIN_NOT_MAIN", cwd=cwd), "isSidechain": True},
        rec("user", "u3", "2026-11-01T03:00:00Z", "I withdraw plan A, use plan B. Release is not approved yet.", cwd=cwd),
        rec("assistant", "a5", "2026-11-01T03:00:04Z", [
            {"type": "tool_use", "id": "toolu_2", "name": "Read", "input": {"file_path": "plan.md"}},
        ], cwd=cwd),
    ]


class ClaudeTranscriptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.cwd = str(self.root / "work space" / "\u9879\u76ee")
        project = self.root / "projects" / history.claude_project_dir_name(self.cwd)
        project.mkdir(parents=True)
        lines = "\n".join(json.dumps(r, ensure_ascii=False) for r in records(self.cwd)) + "\n"
        (project / f"{SESSION}.jsonl").write_text(lines + "{partial line", encoding="utf-8")
        self.client = history.ClaudeTranscripts(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, operation, arguments):
        args = history.parser().parse_args([operation, *arguments])
        rows = []
        function = {"read": history.read_history, "search": history.search_history,
                    "show": history.show_source, "list": history.list_threads}[operation]
        coverage = function(self.client, args, rows.append)
        return rows, coverage

    def test_project_directory_encoding_matches_claude_code(self):
        self.assertEqual(history.claude_project_dir_name("D:\\\u793a\u4f8b\u9879\u76eeAI"), "D------AI")

    def test_list_by_cwd_and_title(self):
        rows, coverage = self.invoke("list", ["--cwd", self.cwd, "--title", "Plan"])
        sessions = [r["thread"] for r in rows if r["record"] == "session"]
        self.assertEqual([s["id"] for s in sessions], [SESSION])
        self.assertEqual(sessions[0]["name"], "Plan discussion")
        self.assertTrue(coverage["complete_scan"])
        rows, _ = self.invoke("list", ["--cwd", self.cwd, "--title", "does not exist"])
        self.assertFalse([r for r in rows if r["record"] == "session"])

    def test_list_marks_the_current_session(self):
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": SESSION}):
            rows, _ = self.invoke("list", ["--cwd", self.cwd])
        self.assertTrue([r for r in rows if r["record"] == "session"][0]["thread"]["is_current"])
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "another"}):
            rows, _ = self.invoke("list", ["--cwd", self.cwd])
        self.assertNotIn("is_current", [r for r in rows if r["record"] == "session"][0]["thread"])

    def test_complete_read_keeps_order_failure_and_hides_internal_records(self):
        rows, coverage = self.invoke("read", [SESSION, "--all"])
        turns = [r for r in rows if r["record"] == "turn"]
        self.assertEqual([t["source"]["turn_id"] for t in turns], ["u3", "u2", "u1"])
        self.assertTrue(coverage["complete_history"])
        self.assertEqual(coverage["checkpoint"]["last_turn_id"], "u3")
        self.assertEqual(turns[0]["status"], "inProgress")
        self.assertEqual(turns[1]["status"], "completed")
        tool = turns[1]["items"][1]
        self.assertEqual((tool["type"], tool["status"]), ("dynamicToolCall", "failed"))
        self.assertEqual(tool["details"]["output"], "check failed")
        self.assertEqual(turns[2]["omitted_item_types"], {"reasoning": 1})
        serialized = json.dumps(rows, ensure_ascii=False)
        for hidden in ("INTERNAL_NOT_FOR_TRANSCRIPT", "INJECTED_NOT_USER_COMMUNICATION", "SIDECHAIN_NOT_MAIN"):
            self.assertNotIn(hidden, serialized)

    def test_increment_includes_anchor_turn(self):
        rows, coverage = self.invoke("read", [SESSION, "--after-turn", "u2"])
        turns = [r["source"]["turn_id"] for r in rows if r["record"] == "turn"]
        self.assertEqual(turns, ["u3", "u2"])
        self.assertTrue(coverage["overlap_anchor_included"])

    def test_search_and_show_return_original_source(self):
        rows, coverage = self.invoke("search", [SESSION, "--query", "Release is not approved"])
        matches = [r for r in rows if r["record"] == "match"]
        self.assertEqual(matches[0]["source"], history.source(SESSION, "u3", "u3"))
        self.assertTrue(coverage["complete_scan"])
        rows, _ = self.invoke("show", [SESSION, "--turn", "u2", "--item", "toolu_1"])
        shown = json.loads(rows[0]["text"])
        self.assertEqual(shown["details"]["arguments"], {"command": "run-checks"})

    def test_rejects_mutation_unsafe_ids_and_archived(self):
        with self.assertRaisesRegex(history.HistoryError, "read-only helper refuses"):
            self.client.call("thread/delete", {"threadId": SESSION})
        with self.assertRaises(history.HistoryError):
            self.client.call("thread/read", {"threadId": "../escape"})
        with self.assertRaisesRegex(history.HistoryError, "archived"):
            self.invoke("list", ["--cwd", self.cwd, "--archived"])

    def test_auto_platform_prefers_running_host(self):
        with mock.patch.dict(os.environ, {"CLAUDECODE": "1", "CLAUDE_CONFIG_DIR": str(self.root)}):
            platform, client = history.open_history_client("auto")
            self.assertEqual(platform, "claude")
            client.close()


if __name__ == "__main__":
    unittest.main()
