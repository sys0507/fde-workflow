"""Behavioral checks use isolated local files and never touch a user project."""

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "delivery_manifest.py"
SPEC = importlib.util.spec_from_file_location("delivery_manifest", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class DeliveryManifestTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="delivery-skill-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "projet-\u00e9t\u00e9"
        self.root.mkdir()
        self.write("src/query.py", "def query():\n    return {'status': 'waiting'}\n")
        self.write("docs/spec.md", "AC-01: an order query returns the current status.\n")
        self.write("docs/verification.md", "AC-01: pass; takeover in the target environment: not_run.\n")
        self.write("docs/delivery/README.md", "# Delivery\nLocal query accepted; takeover in the target environment and sign-off have not happened.\n")
        self.manifest = "docs/delivery/delivery-manifest.json"
        self.definition = {
            "schema_version": 1, "project": "Order Desk", "release": "v1-review",
            "scope": "local delivery of the order query",
            "inputs": [{"path": "src/query.py", "role": "implementation"},
                       {"path": "docs/spec.md", "role": "specification"},
                       {"path": "docs/verification.md", "role": "verification"}],
            "artifacts": [{"id": "D-01", "title": "Delivery entry",
                           "path": "docs/delivery/README.md", "audience": "recipient"}],
            "omissions": [{"id": "D-02", "title": "Takeover record in the target environment",
                           "reason": "target environment not provided yet", "next_step": "run the takeover check once operations provides it"}],
        }
        self.save(self.definition)

    def write(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def save(self, definition):
        self.write(self.manifest, json.dumps(definition, ensure_ascii=False))

    def run_operation(self, operation):
        return MODULE.process(operation, self.root, self.manifest)

    def snapshot(self):
        result = self.run_operation("snapshot")
        self.assertTrue(result["ok"], result)

    def test_recipient_material_must_not_include_or_name_internal_files(self):
        self.write("docs/internal/cost-sheet.md", "internal cost")
        self.write("src/local_settings.json", "{}")
        self.snapshot()
        self.write("docs/delivery/README.md", "# Delivery\nNot included: `src/local_settings.json` and cost-sheet.md.\n")
        result = self.run_operation("snapshot")
        self.assertFalse(result["ok"])
        self.assertIn("local_settings.json", result["errors"][0])
        self.assertIn("cost-sheet.md", result["errors"][0])
        definition = copy.deepcopy(self.definition)
        definition["artifacts"][0]["path"] = "docs/internal/cost-sheet.md"
        self.save(definition)
        self.assertIn("cannot be marked recipient", self.run_operation("snapshot")["errors"][0])

    def test_snapshot_and_readonly_check_keep_omissions_and_no_signoff(self):
        original = (self.root / "src/query.py").read_bytes()
        self.snapshot()
        manifest = self.root / self.manifest
        before = manifest.read_bytes()
        result = self.run_operation("check")
        self.assertTrue(result["ok"], result)
        self.assertEqual(result["omissions"], 1)
        self.assertEqual(result["behavior"], "not_evaluated")
        self.assertEqual(result["recipient_signoff"], "not_evaluated")
        self.assertEqual(manifest.read_bytes(), before)
        self.assertEqual((self.root / "src/query.py").read_bytes(), original)
        saved = json.loads(before)
        self.assertEqual(saved["inputs"][0]["sha256"], hashlib.sha256(original).hexdigest())

    def test_source_and_artifact_drift_are_detected(self):
        self.snapshot()
        self.write("src/query.py", "def query():\n    return {'status': 'done'}\n")
        self.write("docs/delivery/README.md", "# Unverified update\n")
        result = self.run_operation("check")
        self.assertFalse(result["ok"])
        self.assertEqual(len(result["errors"]), 2)
        self.assertIn("src/query.py", " ".join(result["errors"]))
        self.assertIn("docs/delivery/README.md", " ".join(result["errors"]))

    def test_missing_file_preserves_existing_manifest(self):
        self.snapshot()
        before = (self.root / self.manifest).read_bytes()
        (self.root / "docs/spec.md").unlink()
        for operation in ("snapshot", "check"):
            result = self.run_operation(operation)
            self.assertFalse(result["ok"], result)
            self.assertEqual((self.root / self.manifest).read_bytes(), before)

    def test_outside_paths_directories_and_self_reference_are_rejected(self):
        for path in ("../outside.txt", "/etc/hosts", "C:/outside.txt", "docs", self.manifest):
            with self.subTest(path=path):
                definition = copy.deepcopy(self.definition)
                definition["inputs"][0]["path"] = path
                self.save(definition)
                self.assertFalse(self.run_operation("snapshot")["ok"])

    def test_external_symlink_is_rejected(self):
        outside = Path(self.temporary.name) / "outside.txt"
        outside.write_text("must not be read", encoding="utf-8")
        (self.root / "outside-link").symlink_to(outside)
        self.definition["inputs"][0]["path"] = "outside-link"
        self.save(self.definition)
        self.assertFalse(self.run_operation("snapshot")["ok"])

    def test_missing_hash_does_not_pass_as_verified(self):
        result = self.run_operation("check")
        self.assertFalse(result["ok"])
        self.assertIn("SHA-256", " ".join(result["errors"]))

    def test_empty_deliverable_is_rejected_but_empty_source_is_valid(self):
        self.write("src/query.py", "")
        self.snapshot()
        self.write("docs/delivery/README.md", "")
        self.assertFalse(self.run_operation("snapshot")["ok"])

    def test_duplicate_delivery_and_omission_id_is_rejected(self):
        self.definition["omissions"][0]["id"] = "D-01"
        self.save(self.definition)
        self.assertFalse(self.run_operation("snapshot")["ok"])

    def test_invalid_schema_and_audience_fail_without_overwrite(self):
        for update in ({"schema_version": True}, {"inputs": []}, {"omissions": "none"}):
            with self.subTest(update=update):
                self.save(dict(self.definition, **update))
                before = (self.root / self.manifest).read_bytes()
                self.assertFalse(self.run_operation("snapshot")["ok"])
                self.assertEqual((self.root / self.manifest).read_bytes(), before)
        self.definition["artifacts"][0]["audience"] = "public"
        self.save(self.definition)
        self.assertFalse(self.run_operation("snapshot")["ok"])

    def test_invalid_json_returns_error_without_echoing_contents(self):
        self.write(self.manifest, '{"private-value": not-valid-json}')
        result = self.run_operation("snapshot")
        self.assertFalse(result["ok"])
        self.assertNotIn("private-value", json.dumps(result))

    def test_cli_exit_status_and_movable_project(self):
        command = [sys.executable, "-B", str(SCRIPT), "snapshot", "--project", str(self.root),
                   "--manifest", self.manifest]
        snapshot = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=False)
        self.assertEqual(snapshot.returncode, 0, snapshot.stdout + snapshot.stderr)
        moved = self.root.with_name("takeover")
        self.root.rename(moved)
        command[3] = "check"
        command[5] = str(moved)
        checked = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=False)
        self.assertEqual(checked.returncode, 0, checked.stdout + checked.stderr)
        (moved / "src/query.py").write_text("changed", encoding="utf-8")
        changed = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=False)
        self.assertEqual(changed.returncode, 1)
        self.assertFalse(json.loads(changed.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
