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
    "# 访谈纪要",
    "",
    "1. 每天上午先从 ERP 导出未完工订单，再逐张核对。",
    "2. 最常见的延期原因是缺料，其次是插单。",
    "3. 发现延期后在群里催料，经常没人回。",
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
        [item] = self.run_check("资料事实：“最常见的延期原因是缺料”（纪要第 4 行）\n")
        self.assertEqual(item["status"], "ok")

    def test_off_by_one_is_reported_with_actual_line(self):
        [item] = self.run_check("资料事实：“最常见的延期原因是缺料”（纪要第 5 行）\n")
        self.assertEqual((item["status"], item["found_at"]), ("wrong_line", [4]))

    def test_list_and_range_references(self):
        results = self.run_check("“逐张核对”“经常没人回”（第 3、5 行）\n“插单”无关\n“在群里催料”（第 4-5 行）\n")
        self.assertEqual([r["status"] for r in results], ["ok", "ok", "ok"])

    def test_missing_quote_and_out_of_range(self):
        results = self.run_check("“完全不存在的说法”（第 3 行）\n“缺料，其次是插单”（第 99 行）\n")
        self.assertEqual([r["status"] for r in results], ["not_found", "out_of_range"])

    def test_lines_without_references_are_ignored(self):
        self.assertEqual(self.run_check("分析假设：“发现太晚”可能是主要问题\n"), [])


class Sha256Tests(unittest.TestCase):
    def test_missing_file_returns_error_status(self):
        self.assertEqual(sha256.main(["definitely-missing-file.txt"]), 1)


if __name__ == "__main__":
    unittest.main()
