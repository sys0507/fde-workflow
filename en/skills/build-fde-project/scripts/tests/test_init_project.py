from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "init_project.py"
PRD_VALIDATOR = SCRIPT.parents[2] / "product-prd/scripts/validate_prd.py"


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=False,
    )


class InitProjectTest(unittest.TestCase):
    def run_script(self, project: Path, *extra: str) -> subprocess.CompletedProcess[str]:
        return run(
            str(SCRIPT),
            str(project),
            "--product-name",
            "Test Product",
            "--summary",
            "Help users complete one observable task.",
            *extra,
        )

    def test_creates_standard_skeleton_and_renders_product_facts(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "AgenticRAG"
            result = self.run_script(project)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["project_directory_name"], "AgenticRAG")
            self.assertEqual(report["product_name"], "Test Product")
            self.assertIn("frontend", report["created_directories"])
            self.assertIn("backend", report["created_directories"])
            self.assertTrue((project / "docs/verification").is_dir())
            self.assertTrue((project / "docs/specs/feature-map.md").is_file())
            self.assertTrue((project / "docs/specs/product-spec.md").is_file())
            self.assertFalse((project / "frontend/public/brand").exists())
            self.assertFalse((project / "docs/plans/implementation-plan.md").exists())
            self.assertEqual((project / "CLAUDE.md").read_text(encoding="utf-8"), "@AGENTS.md\n")
            agents = (project / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("Test Product", agents)
            self.assertIn("AgenticRAG", agents)
            self.assertIn("@AGENTS.md", agents)
            # Routing rules are embedded so sessions see them without relying on skill descriptions.
            for text in (agents, (Path(temp) / "AGENTS.md").read_text(encoding="utf-8")):
                self.assertIn("Which skill to use when", text)
                self.assertIn("`read-session-context`", text)
                self.assertIn("exclude installed skills such as `.claude/` and `.agents/`", text)
                self.assertNotIn("not sure about the current stage", text)
            readme = (project / "README.md").read_text(encoding="utf-8")
            self.assertIn("`frontend/`", readme)
            # No bundled brand assets: the skeleton contains only directories and text documents.
            self.assertEqual([p for p in project.rglob("*") if p.is_file() and p.suffix not in (".md",)], [])
            for path in project.rglob("*.md"):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("{{", text, path)
            self.assertIn("No logo, trademark, brand name or attribution footer by default", agents)
            self.assertIn(
                "Feature Map",
                (project / "docs/specs/feature-map.md").read_text(encoding="utf-8"),
            )
            self.assertIn(
                "Product Specification",
                (project / "docs/specs/product-spec.md").read_text(encoding="utf-8"),
            )
            draft_validation = run(str(PRD_VALIDATOR), str(project))
            self.assertEqual(draft_validation.returncode, 0, draft_validation.stdout)
            confirmed_validation = run(str(PRD_VALIDATOR), str(project), "--require-confirmed")
            self.assertNotEqual(confirmed_validation.returncode, 0)

    def test_creates_workspace_entry_and_raw_without_overwriting(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            workspace = Path(temp)
            (workspace / "AGENTS.md").write_text("user-owned\n", encoding="utf-8")
            project = workspace / "OrderAssistant"
            result = self.run_script(project)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertTrue((workspace / "Raw").is_dir())
            self.assertIn("../Raw", report["created_directories"])
            self.assertIn("../AGENTS.md", report["kept_files"])
            self.assertIn("../CLAUDE.md", report["created_files"])
            self.assertEqual((workspace / "AGENTS.md").read_text(encoding="utf-8"), "user-owned\n")
            self.assertEqual((workspace / "CLAUDE.md").read_text(encoding="utf-8"), "@AGENTS.md\n")

    def test_workspace_entry_points_to_project(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "order-assistant"
            result = self.run_script(project)
            self.assertEqual(result.returncode, 0, result.stderr)
            entry = (Path(temp) / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("order-assistant/AGENTS.md", entry)
            self.assertIn("Raw/", entry)

    def test_workspace_entry_marks_routing_block_for_the_installer(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_script(Path(temp) / "OrderAssistant")
            self.assertEqual(result.returncode, 0, result.stderr)
            entry = (Path(temp) / "AGENTS.md").read_text(encoding="utf-8")
            self.assertEqual(entry.count("<!-- fde-routing:begin"), 1)
            self.assertEqual(entry.count("<!-- fde-routing:end -->"), 1)
            # The project-level AGENTS.md carries the rules without markers (it is not managed by the installer).
            project_agents = (Path(temp) / "OrderAssistant/AGENTS.md").read_text(encoding="utf-8")
            self.assertNotIn("fde-routing", project_agents)

    def test_existing_installer_entry_gets_project_pointer_once(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            workspace = Path(temp)
            block = "<!-- fde-routing:begin (x) -->\n## Which skill to use when\n<!-- fde-routing:end -->\n"
            (workspace / "AGENTS.md").write_text("# Entry\n\n" + block, encoding="utf-8")
            project = workspace / "OrderAssistant"
            report = json.loads(self.run_script(project).stdout)
            self.assertIn("../AGENTS.md", report["kept_files"])
            self.assertIn("../AGENTS.md", report["appended_files"])
            entry = (workspace / "AGENTS.md").read_text(encoding="utf-8")
            self.assertTrue(entry.startswith("# Entry\n\n" + block))
            self.assertIn("OrderAssistant/AGENTS.md", entry)
            again = json.loads(self.run_script(project).stdout)
            self.assertEqual(again["appended_files"], [])
            self.assertEqual((workspace / "AGENTS.md").read_text(encoding="utf-8"), entry)

    def test_no_workspace_entry_flag(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "Project"
            result = self.run_script(project, "--no-workspace-entry")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((Path(temp) / "Raw").exists())
            self.assertFalse((Path(temp) / "AGENTS.md").exists())

    def test_without_frontend_skips_directory_and_readme_line(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "ApiOnly"
            result = self.run_script(project, "--without", "frontend")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((project / "frontend").exists())
            self.assertTrue((project / "backend").is_dir())
            self.assertNotIn("`frontend/`", (project / "README.md").read_text(encoding="utf-8"))

    def test_product_name_defaults_to_folder_name(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "SearchUpgrade"
            result = run(str(SCRIPT), str(project), "--summary", "Improve site search.")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["product_name"], "SearchUpgrade")
            self.assertIn("# SearchUpgrade", (project / "README.md").read_text(encoding="utf-8"))

    def test_keeps_existing_files_on_repeat_run(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "OcrPlatform"
            first = self.run_script(project)
            self.assertEqual(first.returncode, 0, first.stderr)
            readme = project / "README.md"
            readme.write_text("user-owned\n", encoding="utf-8")

            second = self.run_script(project)
            self.assertEqual(second.returncode, 0, second.stderr)
            report = json.loads(second.stdout)
            self.assertIn("README.md", report["kept_files"])
            self.assertEqual(readme.read_text(encoding="utf-8"), "user-owned\n")

    def test_dry_run_does_not_write(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "AgenticRAG"
            result = self.run_script(project, "--dry-run")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(project.exists())
            self.assertFalse((Path(temp) / "Raw").exists())
            self.assertFalse((Path(temp) / "AGENTS.md").exists())

    def test_occupied_paths_fail_before_any_generated_files(self) -> None:
        for relative, directory in (("backend", False), ("docs", False),
                                    ("docs/PRD.md", True), ("CLAUDE.md", True)):
            for dry_run in (False, True):
                with self.subTest(relative=relative, dry_run=dry_run), tempfile.TemporaryDirectory() as temp:
                    project = Path(temp) / "Project"
                    occupied = project / relative
                    occupied.parent.mkdir(parents=True, exist_ok=True)
                    if directory:
                        occupied.mkdir()
                    else:
                        occupied.write_text("user-owned", encoding="utf-8")
                    before = sorted(str(path.relative_to(temp)) for path in Path(temp).rglob("*"))
                    result = self.run_script(project, *(('--dry-run',) if dry_run else ()))
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("occupied", result.stderr)
                    self.assertEqual(before, sorted(str(path.relative_to(temp)) for path in Path(temp).rglob("*")))
                    if not directory:
                        self.assertEqual(occupied.read_text(encoding="utf-8"), "user-owned")

    def test_linked_directory_outside_project_is_rejected_before_writing(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "Project"
            outside = Path(temp) / "Outside"
            project.mkdir()
            outside.mkdir()
            try:
                (project / "docs").symlink_to(outside, target_is_directory=True)
            except OSError:
                self.skipTest("symbolic links are not permitted in this environment")
            result = self.run_script(project)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("outside", result.stderr)
            self.assertFalse((project / "frontend").exists())
            self.assertEqual(list(outside.iterdir()), [])

    def test_rejects_unsafe_project_folder_names_without_writing(self) -> None:
        invalid_names = ("1project", "my project", "projet-\u00e9t\u00e9", ".hidden")
        with tempfile.TemporaryDirectory() as temp:
            for invalid_name in invalid_names:
                with self.subTest(invalid_name=invalid_name):
                    project = Path(temp) / invalid_name
                    result = self.run_script(project)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("start with a letter", result.stderr)
                    self.assertFalse(project.exists())

    def test_accepts_common_naming_styles(self) -> None:
        for name in ("OrderAssistant", "order-assistant", "order_assistant"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                result = self.run_script(Path(temp) / name, "--dry-run")
                self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
