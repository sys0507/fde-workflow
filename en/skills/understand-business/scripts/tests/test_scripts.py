import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check_citations = load("check_citations")
sha256 = load("sha256")

SOURCE = [
    "# Interview notes",
    "",
    "1. Every morning we export open orders from the ERP and check them one by one.",
    "2. The most common cause of delay is missing material, then rush orders.",
    "3. After we find a delay we chase material in the group chat, often nobody answers.",
]


class CitationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.doc = Path(self.temp.name) / "doc.md"

    def tearDown(self):
        self.temp.cleanup()

    def run_check(self, text):
        self.doc.write_text(text, encoding="utf-8")
        return check_citations.check(self.doc, SOURCE)

    def test_correct_reference_passes(self):
        [item] = self.run_check('Source fact: "most common cause of delay is missing material" (notes, line 4)\n')
        self.assertEqual(item["status"], "ok")

    def test_off_by_one_is_reported_with_actual_line(self):
        [item] = self.run_check('Source fact: "most common cause of delay is missing material" (notes, line 5)\n')
        self.assertEqual((item["status"], item["found_at"]), ("wrong_line", [4]))

    def test_list_and_range_references(self):
        results = self.run_check('"check them one by one" and "often nobody answers" (lines 3 and 5)\n"rush orders" has no reference\n\u201cin the group chat\u201d (lines 4-5)\n')
        self.assertEqual([r["status"] for r in results], ["ok", "ok", "ok"])

    def test_missing_quote_and_out_of_range(self):
        results = self.run_check('"something nobody said" (line 3)\n"missing material, then rush orders" (line 99)\n')
        self.assertEqual([r["status"] for r in results], ["not_found", "out_of_range"])

    def test_lines_without_references_are_ignored(self):
        self.assertEqual(self.run_check('Assumption: "found too late" may be the main problem\n'), [])


class Sha256Tests(unittest.TestCase):
    def test_missing_file_returns_error_status(self):
        self.assertEqual(sha256.main(["definitely-missing-file.txt"]), 1)


if __name__ == "__main__":
    unittest.main()
