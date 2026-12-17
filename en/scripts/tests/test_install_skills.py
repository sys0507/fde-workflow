from __future__ import annotations

import importlib.util
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "install_skills.py"
spec = importlib.util.spec_from_file_location("install_skills", SCRIPT)
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)

SUBSET = "fde-workflow,understand-existing-system"


def run(*argv: str) -> tuple[int, dict]:
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        code = installer.main(list(argv))
    return code, json.loads(buffer.getvalue())


class InstallSkillsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.workspace = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_both_platforms_share_one_copy_and_vendor_links_resolve(self):
        code, report = run(str(self.workspace), "--skills", SUBSET)
        self.assertEqual(code, 0, report)
        for base in (".agents", ".claude"):
            skill = self.workspace / base / "skills/understand-existing-system"
            self.assertTrue((skill / "SKILL.md").is_file(), base)
            # The method index links ../../../vendor/...; it must resolve inside each platform folder.
            method_index = skill / "references/method-sources.md"
            target = (method_index.parent / "../../../vendor/existing-system-methods/README.md").resolve()
            self.assertTrue(target.is_file(), base)
            self.assertTrue((self.workspace / base / "vendor/evoontology/INSTALL.md").is_file())
        self.assertEqual(report["mode"], "link")
        claude_entries = [p for p in report["installed"] if p.startswith(".claude/")]
        self.assertTrue(claude_entries)
        # Each Claude Code entry is either a link to the Codex copy or (without link permission) a copy.
        for label in claude_entries:
            target = self.workspace / label
            if installer.is_link(target):
                self.assertEqual(target.resolve(), (self.workspace / label.replace(".claude/", ".agents/", 1)).resolve())
        edited = self.workspace / ".agents/skills/fde-workflow/SKILL.md"
        if installer.is_link(self.workspace / ".claude/skills/fde-workflow"):
            original = edited.read_bytes()
            edited.write_bytes(original + b"\nshared\n")
            self.assertIn("shared", (self.workspace / ".claude/skills/fde-workflow/SKILL.md").read_text(encoding="utf-8"))
            edited.write_bytes(original)
        code, checked = run(str(self.workspace), "--skills", SUBSET, "--check")
        self.assertEqual(code, 0, checked)
        self.assertFalse(checked["missing"] or checked["outdated"])

    def test_single_platform_copy_and_rerun_is_unchanged(self):
        code, report = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        self.assertEqual(code, 0)
        self.assertIn(".claude/skills/fde-workflow", report["installed"])
        self.assertFalse((self.workspace / ".agents").exists())
        code, again = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        self.assertEqual(code, 0)
        self.assertIn(".claude/skills/fde-workflow", again["unchanged"])

    def test_local_modification_is_reported_and_only_replaced_with_update(self):
        run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow", "--mode", "copy")
        installed = self.workspace / ".agents/skills/fde-workflow/SKILL.md"
        installed.write_text(installed.read_text(encoding="utf-8") + "\nlocal edit\n", encoding="utf-8")
        code, checked = run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow", "--check")
        self.assertEqual(code, 1)
        self.assertIn(".agents/skills/fde-workflow", checked["outdated"])
        code, refused = run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow")
        self.assertEqual(code, 1)
        self.assertIn(".agents/skills/fde-workflow", refused["conflicts"])
        self.assertIn("local edit", installed.read_text(encoding="utf-8"))
        code, updated = run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow", "--update")
        self.assertEqual(code, 0)
        self.assertNotIn("local edit", installed.read_text(encoding="utf-8"))

    def test_conflicts_leave_entry_files_untouched(self):
        run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow", "--mode", "copy")
        installed = self.workspace / ".agents/skills/fde-workflow/SKILL.md"
        installed.write_text(installed.read_text(encoding="utf-8") + "\nlocal edit\n", encoding="utf-8")
        stale = self.read("AGENTS.md").replace(installer.RULES_END, "stale rules\n" + installer.RULES_END)
        (self.workspace / "AGENTS.md").write_text(stale, encoding="utf-8")
        code, refused = run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow")
        self.assertEqual(code, 1)
        self.assertEqual(refused["rules"]["agents_md"], "skipped (conflicts)")
        self.assertEqual(self.read("AGENTS.md"), stale)

    def test_unrelated_skills_are_untouched(self):
        other = self.workspace / ".claude/skills/team-skill/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("---\nname: team-skill\ndescription: x\n---\n", encoding="utf-8")
        run(str(self.workspace), "--skills", "fde-workflow", "--update")
        self.assertTrue(other.is_file())

    def test_user_scope_uses_home(self):
        home = self.workspace / "home"
        home.mkdir()
        with mock.patch.dict(os.environ, {"HOME": str(home), "USERPROFILE": str(home)}):
            code, report = run("--scope", "user", "--platform", "claude", "--skills", "fde-workflow")
        self.assertEqual(code, 0, report)
        self.assertTrue((home / ".claude/skills/fde-workflow/SKILL.md").is_file())

    def test_dry_run_writes_nothing(self):
        code, report = run(str(self.workspace), "--skills", "fde-workflow", "--dry-run")
        self.assertEqual(code, 0)
        self.assertTrue(report["installed"])
        self.assertEqual(list(self.workspace.iterdir()), [])

    def read(self, name: str) -> str:
        return (self.workspace / name).read_text(encoding="utf-8")

    def test_rules_create_agents_and_claude_files(self):
        code, report = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        self.assertEqual(code, 0, report)
        self.assertEqual(report["rules"], {"agents_md": "created", "claude_md": "created"})
        agents = self.read("AGENTS.md")
        self.assertEqual(agents.count(installer.RULES_END), 1)
        self.assertEqual(len(installer.RULES_BEGIN_RE.findall(agents)), 1)
        self.assertIn(installer.RULES_HEADING, agents)
        self.assertIn("Raw/", agents)
        self.assertEqual(self.read("CLAUDE.md"), "@AGENTS.md\n")

    def test_rules_for_codex_only_write_agents_md(self):
        code, report = run(str(self.workspace), "--platform", "codex", "--skills", "fde-workflow")
        self.assertEqual(code, 0, report)
        self.assertEqual(report["rules"]["claude_md"], "skipped")
        self.assertTrue((self.workspace / "AGENTS.md").is_file())
        self.assertFalse((self.workspace / "CLAUDE.md").exists())

    def test_rules_are_appended_without_touching_existing_content(self):
        (self.workspace / "AGENTS.md").write_text("# Mine\n\nkeep me\n", encoding="utf-8")
        (self.workspace / "CLAUDE.md").write_text("# Claude notes\n", encoding="utf-8")
        code, report = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        self.assertEqual(code, 0, report)
        self.assertEqual(report["rules"], {"agents_md": "appended", "claude_md": "appended"})
        agents = self.read("AGENTS.md")
        self.assertTrue(agents.startswith("# Mine\n\nkeep me\n"))
        self.assertEqual(agents.count(installer.RULES_END), 1)
        self.assertEqual(self.read("CLAUDE.md"), "# Claude notes\n@AGENTS.md\n")

    def test_rules_are_idempotent_and_update_in_place(self):
        (self.workspace / "AGENTS.md").write_text("# Mine\n\nkeep me\n", encoding="utf-8")
        args = (str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        run(*args)
        first = (self.workspace / "AGENTS.md").read_bytes(), (self.workspace / "CLAUDE.md").read_bytes()
        code, again = run(*args)
        self.assertEqual(code, 0, again)
        self.assertEqual(again["rules"], {"agents_md": "unchanged", "claude_md": "unchanged"})
        self.assertEqual(((self.workspace / "AGENTS.md").read_bytes(), (self.workspace / "CLAUDE.md").read_bytes()), first)
        # A stale block is replaced where it stands; text before and after it survives.
        agents = self.read("AGENTS.md")
        start = installer.RULES_BEGIN_RE.search(agents).end()
        stale = agents[:start] + "\nstale rules\n" + agents[agents.index(installer.RULES_END):] + "\n## After\nkeep too\n"
        (self.workspace / "AGENTS.md").write_text(stale, encoding="utf-8")
        code, updated = run(*args)
        self.assertEqual(updated["rules"]["agents_md"], "updated")
        agents = self.read("AGENTS.md")
        self.assertNotIn("stale rules", agents)
        self.assertEqual(agents.count(installer.RULES_END), 1)
        self.assertTrue(agents.startswith("# Mine\n\nkeep me\n"))
        self.assertTrue(agents.endswith("\n## After\nkeep too\n"))

    def test_rules_leave_unmarked_routing_and_existing_import_alone(self):
        original = "# Entry\n\n## Which skill to use when\n\n(written earlier by hand)\n"
        (self.workspace / "AGENTS.md").write_text(original, encoding="utf-8")
        (self.workspace / "CLAUDE.md").write_text("@AGENTS.md\nextra\n", encoding="utf-8")
        code, report = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        self.assertEqual(report["rules"], {"agents_md": "present-unmarked", "claude_md": "unchanged"})
        self.assertEqual(self.read("AGENTS.md"), original)
        self.assertEqual(self.read("CLAUDE.md"), "@AGENTS.md\nextra\n")

    def test_rules_keep_crlf_files_consistent(self):
        (self.workspace / "AGENTS.md").write_bytes("# Mine\r\nkeep me\r\n".encode("utf-8"))
        run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow")
        raw = (self.workspace / "AGENTS.md").read_bytes()
        self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))

    def test_no_rules_skips_entry_files(self):
        code, report = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow", "--no-rules")
        self.assertEqual(code, 0, report)
        self.assertEqual(report["rules"], {"agents_md": "skipped", "claude_md": "skipped"})
        self.assertTrue((self.workspace / ".claude/skills/fde-workflow/SKILL.md").is_file())
        self.assertFalse((self.workspace / "AGENTS.md").exists())
        self.assertFalse((self.workspace / "CLAUDE.md").exists())

    def test_check_reports_rules_without_writing_and_without_failing(self):
        run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow", "--no-rules")
        code, checked = run(str(self.workspace), "--platform", "claude", "--skills", "fde-workflow", "--check")
        self.assertEqual(code, 0, checked)
        self.assertEqual(checked["rules"], {"agents_md": "missing", "claude_md": "missing"})
        self.assertFalse((self.workspace / "AGENTS.md").exists())


if __name__ == "__main__":
    unittest.main()
