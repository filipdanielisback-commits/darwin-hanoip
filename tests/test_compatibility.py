"""Unit tests for evidence-gated compatibility metadata validation."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from validate_compatibility import (  # noqa: E402
    EXPECTED_COMPONENTS,
    render_table,
    validate_data,
    validate_document,
)


class CompatibilityValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "devices/hanoip/compatibility.json").read_text(encoding="utf-8"))
        cls.document = (ROOT / "docs/HARDWARE-COMPATIBILITY.md").read_text(encoding="utf-8")

    def test_inventory_has_expected_components_and_valid_statuses(self):
        self.assertEqual(validate_data(self.data), [])
        self.assertEqual([row["component"] for row in self.data["components"]], EXPECTED_COMPONENTS)

    def test_markdown_table_matches_machine_readable_source(self):
        self.assertEqual(validate_document(self.data, self.document), [])
        self.assertIn(render_table(self.data), self.document)

    def test_rejects_unknown_status(self):
        changed = copy.deepcopy(self.data)
        changed["components"][0]["status"] = "WORKS ON ANDROID"
        self.assertTrue(any("not an allowed status" in error for error in validate_data(changed)))

    def test_rejects_supported_without_target_test_record(self):
        changed = copy.deepcopy(self.data)
        row = changed["components"][2]
        row["status"] = "SUPPORTED"
        self.assertTrue(any("verification must name" in error for error in validate_data(changed)))

    def test_supported_requires_a_passing_test(self):
        changed = copy.deepcopy(self.data)
        row = changed["components"][2]
        row["status"] = "SUPPORTED"
        row["verification"] = {
            "target_os": "Darwin/XNU on XT2135-2",
            "test_name": "Wi-Fi scan and association",
            "observed_on": "2026-12-03",
            "result": "FAIL",
        }
        self.assertTrue(any("result must be PASS" in error for error in validate_data(changed)))

    def test_rejects_documentation_drift(self):
        changed = self.document.replace("| Wi-Fi | W.I.P. |", "| Wi-Fi | SUPPORTED |")
        self.assertTrue(any("does not match" in error for error in validate_document(self.data, changed)))


if __name__ == "__main__":
    unittest.main()
