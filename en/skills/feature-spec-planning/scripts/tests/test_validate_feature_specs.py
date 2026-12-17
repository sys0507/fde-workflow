from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "validate_feature_specs.py"
SPEC = importlib.util.spec_from_file_location("validate_feature_specs", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def prd() -> str:
    return (
        "---\ndocument: product-prd\nstatus: confirmed\n---\n"
        "| REQ-001 | P0 | requirement |\n"
        "| NFR-001 | performance | requirement |\n"
        "### AC-001 - Product acceptance\n"
    )


def product_spec(status: str = "confirmed") -> str:
    return (
        "---\ndocument: product-spec\n"
        f"status: {status}\n"
        "prd: docs/PRD.md\n---\n"
        "| PSC-001 | invariant | REQ-001, NFR-001 | AC-001 | contract | section 5 | whole product |\n"
        "- [PSC-001] Global contract.\n"
    )


def feature_map(status: str = "confirmed", row_status: str = "planned") -> str:
    return (
        f"---\ndocument: feature-map\nstatus: {status}\n"
        "prd: docs/PRD.md\n"
        "product_spec: docs/specs/product-spec.md\n---\n"
        "## Feature Map\n"
        "| Feature ID | Directory | Feature | Observable Result | Source Contracts | Dependencies | Priority | Status |\n"
        "|---|---|---|---|---|---|---|---|\n"
        f"| F001 | F001-example | Example | user sees the result | REQ-001, NFR-001, PSC-001 | none | P0 | {row_status} |\n"
    )


def feature_doc(name: str, status: str, headings: tuple[str, ...], body: str = "") -> str:
    document = {"spec.md": "feature-spec", "plan.md": "feature-plan", "tasks.md": "feature-tasks"}[name]
    rendered = "\n".join(f"## {heading}\n\nContent." for heading in headings)
    return (
        "---\n"
        f"document: {document}\n"
        "feature: F001\n"
        f"status: {status}\n"
        "---\n\n"
        "# F001 - Example Feature\n\n"
        f"{rendered}\n{body}"
    )


def spec_body() -> str:
    return (
        "\nSource requirements: REQ-001, NFR-001\n"
        "Source product contracts: PSC-001\n"
        "### AC-F001-001 - Observable result\n"
        "- Source: REQ-001, NFR-001, PSC-001\n"
        "- PRD Acceptance: AC-001\n"
        "- Given the user has opened the entry\n"
        "- When the user performs the action\n"
        "- Then the user sees the result\n"
    )


def tasks_body(count: int = 6, checked: bool = False, forbidden: bool = False) -> str:
    rows: list[str] = []
    for number in range(1, count + 1):
        mark = "x" if checked else " "
        label = " [FE]" if forbidden and number == 1 else ""
        dependency = "none" if number == 1 else f"T{number - 1:03d}"
        rows.append(
            f"- [{mark}] T{number:03d} Independent result {number}{label}\n"
            "  - Source: REQ-001, NFR-001, AC-F001-001\n"
            f"  - Depends On: {dependency}\n"
            f"  - Changes: module/{number}\n"
            f"  - Completion Evidence: evidence/{number}\n"
            f"  - Verification: test-{number}\n"
        )
    return "\n" + "\n".join(rows) + "\n- Reason: Not applicable\n"


class ValidateFeatureSpecsTests(unittest.TestCase):
    def make_project(
        self,
        *,
        task_count: int = 6,
        checked: bool = False,
        task_status: str = "planned",
        row_status: str = "planned",
        forbidden: bool = False,
    ) -> tuple[tempfile.TemporaryDirectory[str], Path]:
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        feature_root = root / "docs/specs/F001-example"
        feature_root.mkdir(parents=True)
        (root / "docs/PRD.md").write_text(prd(), encoding="utf-8")
        (root / "docs/specs/product-spec.md").write_text(
            product_spec(), encoding="utf-8"
        )
        (root / "docs/specs/feature-map.md").write_text(
            feature_map(row_status=row_status), encoding="utf-8"
        )
        (feature_root / "spec.md").write_text(
            feature_doc("spec.md", "ready", MODULE.REQUIRED_HEADINGS["spec.md"], spec_body()),
            encoding="utf-8",
        )
        (feature_root / "plan.md").write_text(
            feature_doc(
                "plan.md",
                "ready",
                MODULE.REQUIRED_HEADINGS["plan.md"],
                "\n| AC | Implementation Result | Narrowest Verification | Expected Evidence |\n"
                "|---|---|---|---|\n"
                "| AC-F001-001 | user gets the result | use the entry and check the result | operation record |\n",
            ),
            encoding="utf-8",
        )
        (feature_root / "tasks.md").write_text(
            feature_doc(
                "tasks.md",
                task_status,
                MODULE.REQUIRED_HEADINGS["tasks.md"],
                tasks_body(task_count, checked=checked, forbidden=forbidden),
            ),
            encoding="utf-8",
        )
        (root / "evals").mkdir()
        (root / "evals/F001.json").write_text('{"cases": [{"source_ac": ["AC-F001-001"]}]}', encoding="utf-8")
        return temp, root

    def test_acceptance_cases_must_exist_before_implementation(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        suite = root / "evals/F001.json"
        suite.write_text('{"cases": [{"source_ac": ["AC-F001-009"]}]}', encoding="utf-8")
        result = MODULE.validate_project(root, require_ready=True)
        self.assertTrue(any("does not cover: AC-F001-001" in item for item in result["errors"]), result)
        suite.unlink()
        result = MODULE.validate_project(root, require_ready=True)
        self.assertTrue(any("design the acceptance cases" in item for item in result["errors"]), result)

    def test_feature_finished_before_evals_only_warns(self) -> None:
        temp, root = self.make_project(checked=True, task_status="completed", row_status="completed")
        self.addCleanup(temp.cleanup)
        (root / "evals/F001.json").unlink()
        result = MODULE.validate_project(root, require_ready=True, require_complete=True)
        self.assertTrue(result["ok"], result)
        self.assertTrue(any("evals/F001.json" in item for item in result["warnings"]))

    def test_ready_feature_passes_without_technical_labels(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        result = MODULE.validate_project(root, require_ready=True)
        self.assertTrue(result["ok"], result["errors"])

    def test_fe_label_is_rejected(self) -> None:
        temp, root = self.make_project(forbidden=True)
        self.addCleanup(temp.cleanup)
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("forbidden FE/BE/INT" in item for item in result["errors"]))

        tasks = root / "docs/specs/F001-example/tasks.md"
        tasks.write_text(
            tasks.read_text(encoding="utf-8").replace("Independent result 1 [FE]", "FE front-end result 1"),
            encoding="utf-8",
        )
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("forbidden FE/BE/INT" in item for item in result["errors"]))

    def test_dependency_cycle_is_rejected(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        tasks = root / "docs/specs/F001-example/tasks.md"
        text = tasks.read_text(encoding="utf-8").replace("- Depends On: none", "- Depends On: T006", 1)
        tasks.write_text(text, encoding="utf-8")
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("dependency cycle" in item for item in result["errors"]))

    def test_prd_acceptance_must_be_carried_into_feature_spec(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        spec = root / "docs/specs/F001-example/spec.md"
        spec.write_text(
            spec.read_text(encoding="utf-8").replace("- PRD Acceptance: AC-001\n", ""),
            encoding="utf-8",
        )
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("PRD Acceptance" in item for item in result["errors"]))

    def test_product_spec_contract_must_be_mapped_and_carried(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        feature_map_path = root / "docs/specs/feature-map.md"
        feature_map_path.write_text(
            feature_map_path.read_text(encoding="utf-8").replace(", PSC-001", ""),
            encoding="utf-8",
        )
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("must map at least one PSC" in item for item in result["errors"]))

    def test_more_than_eighteen_tasks_requires_reason(self) -> None:
        temp, root = self.make_project(task_count=19)
        self.addCleanup(temp.cleanup)
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("more than 18" in item for item in result["errors"]))

        tasks = root / "docs/specs/F001-example/tasks.md"
        tasks.write_text(
            tasks.read_text(encoding="utf-8").replace(
                "## Task Count Review\n\nContent.",
                "## Task Count Review\n\n- Total tasks: 19\n- Reason: these tasks deliver one indivisible transaction and verify separate failure boundaries.",
            ),
            encoding="utf-8",
        )
        result = MODULE.validate_project(root, require_ready=True)
        self.assertTrue(result["ok"], result["errors"])

    def test_map_and_tasks_status_must_match(self) -> None:
        temp, root = self.make_project(task_status="in-progress", row_status="planned")
        self.addCleanup(temp.cleanup)
        result = MODULE.validate_project(root, require_ready=True)
        self.assertFalse(result["ok"])
        self.assertTrue(any("does not match" in item for item in result["errors"]))

    def test_complete_feature_requires_all_tasks_checked(self) -> None:
        temp, root = self.make_project(task_status="completed", row_status="completed")
        self.addCleanup(temp.cleanup)
        result = MODULE.validate_project(root, require_complete=True, selected_features={"F001"})
        self.assertFalse(result["ok"])
        self.assertTrue(any("incomplete tasks" in item for item in result["errors"]))

        tasks = root / "docs/specs/F001-example/tasks.md"
        tasks.write_text(tasks.read_text(encoding="utf-8").replace("- [ ]", "- [x]"), encoding="utf-8")
        result = MODULE.validate_project(root, require_complete=True, selected_features={"F001"})
        self.assertTrue(result["ok"], result["errors"])

    def test_blank_given_when_then_are_rejected(self) -> None:
        for keyword, value in (("Given", "the user has opened the entry"), ("When", "the user performs the action"), ("Then", "the user sees the result")):
            with self.subTest(keyword=keyword):
                temp, root = self.make_project()
                self.addCleanup(temp.cleanup)
                path = root / "docs/specs/F001-example/spec.md"
                path.write_text(path.read_text(encoding="utf-8").replace(f"- {keyword} {value}", f"- {keyword}   "), encoding="utf-8")
                result = MODULE.validate_project(root, require_ready=True)
                self.assertFalse(result["ok"])
                self.assertTrue(any(f"missing non-empty {keyword}" in error for error in result["errors"]))

    def test_empty_task_fields_do_not_consume_the_next_line(self) -> None:
        for label, value in (("Changes", "module/1"), ("Completion Evidence", "evidence/1"), ("Depends On", "none")):
            with self.subTest(label=label):
                temp, root = self.make_project()
                self.addCleanup(temp.cleanup)
                path = root / "docs/specs/F001-example/tasks.md"
                path.write_text(path.read_text(encoding="utf-8").replace(f"  - {label}: {value}", f"  - {label}: ", 1), encoding="utf-8")
                result = MODULE.validate_project(root, require_ready=True)
                self.assertFalse(result["ok"])
                self.assertTrue(any(f"missing fields: {label}" in error for error in result["errors"]))

    def test_plan_requires_actual_acceptance_mapping(self) -> None:
        original = "| AC-F001-001 | user gets the result | use the entry and check the result | operation record |"
        for replacement in ("The text mentions AC-F001-001", "| AC-F001-001 | user gets the result |   | operation record |"):
            with self.subTest(replacement=replacement):
                temp, root = self.make_project()
                self.addCleanup(temp.cleanup)
                path = root / "docs/specs/F001-example/plan.md"
                path.write_text(path.read_text(encoding="utf-8").replace(original, replacement), encoding="utf-8")
                result = MODULE.validate_project(root, require_ready=True)
                self.assertFalse(result["ok"])
                self.assertTrue(any("plan.md" in error for error in result["errors"]))

    def test_eval_column_and_escaped_pipe_keep_mapping_valid(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        path = root / "docs/specs/F001-example/plan.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "| AC-F001-001 | user gets the result | use the entry and check the result | operation record |",
            r"| AC-F001-001 | EV-F001-001 | shows A \| B | use the entry and check the result | operation record |",
        ), encoding="utf-8")
        result = MODULE.validate_project(root, require_ready=True)
        self.assertTrue(result["ok"], result["errors"])

    def test_blocking_questions_prevent_ready_in_map_spec_and_plan(self) -> None:
        for relative in ("feature-map.md", "F001-example/spec.md", "F001-example/plan.md"):
            with self.subTest(relative=relative):
                temp, root = self.make_project()
                self.addCleanup(temp.cleanup)
                path = root / "docs/specs" / relative
                path.write_text(path.read_text(encoding="utf-8") + "\n| OQ-001 | core rule not confirmed | yes | confirm before development | pending | |\n", encoding="utf-8")
                result = MODULE.validate_project(root, require_ready=True)
                self.assertFalse(result["ok"])
                self.assertTrue(any("blocking open question" in error for error in result["errors"]))

    def test_nonblocking_and_resolved_questions_can_proceed(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        path = root / "docs/specs/F001-example/spec.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n| OQ-001 | trial assumption | no | count after the trial | pending | |\n"
                        "| OQ-002 | scope | yes | confirm before development | resolved | see confirmed DEC-001 |\n", encoding="utf-8")
        result = MODULE.validate_project(root, require_ready=True)
        self.assertTrue(result["ok"], result["errors"])

    def test_map_empty_outcome_or_invalid_dependency_is_rejected(self) -> None:
        for old, new in (("user sees the result", "   "), ("| none |", "| check later |")):
            with self.subTest(field=old):
                temp, root = self.make_project()
                self.addCleanup(temp.cleanup)
                path = root / "docs/specs/feature-map.md"
                path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
                result = MODULE.validate_project(root, require_ready=True)
                self.assertFalse(result["ok"])

    def test_selected_feature_does_not_require_other_drafts_ready(self) -> None:
        temp, root = self.make_project()
        self.addCleanup(temp.cleanup)
        path = root / "docs/specs/feature-map.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n| F002 | F002-later | Later result | later observable result | REQ-001, PSC-001 | F001 | P1 | deferred |\n", encoding="utf-8")
        result = MODULE.validate_project(root, require_ready=True, selected_features={"F001"})
        self.assertTrue(result["ok"], result["errors"])


if __name__ == "__main__":
    unittest.main()
