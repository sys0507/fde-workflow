import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("profile_table", Path(__file__).resolve().parents[1] / "profile_table.py")
profile_table = importlib.util.module_from_spec(spec)
spec.loader.exec_module(profile_table)

ROWS = [
    {"id": "T-1", "created_at": "2026-10-01", "text": "Refund please, call 415-555-0132", "label": "refund"},
    {"id": "T-2", "created_at": "2026-10-05", "text": "No shipping update", "label": "return and refund"},
    {"id": "T-3", "created_at": "2026-10-09", "text": "Change address to 12 Example Street", "label": ""},
    {"id": "T-4", "created_at": "2026-10-28", "text": "Wrong invoice title", "label": "refund"},
]


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.report = profile_table.profile(ROWS, max_values=30)

    def test_counts_blanks_and_label_variants(self):
        label = self.report["columns"]["label"]
        self.assertEqual((label["blank"], label["distinct"]), (1, 2))
        self.assertEqual(label["values"], {"refund": 2, "return and refund": 1})

    def test_personal_data_is_counted_never_printed(self):
        text = self.report["columns"]["text"]
        self.assertEqual(text["rows_with_personal_data"], {"phone": 1, "address": 1})
        self.assertNotIn("values", text)
        self.assertNotIn("13812345678", repr(self.report))

    def test_date_range(self):
        self.assertEqual(self.report["columns"]["created_at"]["date_range"], ["2026-10-01", "2026-10-28"])
        self.assertEqual(self.report["rows"], 4)


if __name__ == "__main__":
    unittest.main()
