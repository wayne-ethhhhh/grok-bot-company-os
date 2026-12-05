#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_roster as vr  # noqa: E402

EXAMPLE = json.loads((ROOT / "config" / "roster.example.json").read_text())


class RosterTests(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(vr.validate(EXAMPLE), [])

    def test_rejects_empty_and_non_object(self):
        self.assertTrue(vr.validate([]))
        self.assertTrue(vr.validate({"dispatcher": "CEO", "roles": []}))

    def test_duplicate_name(self):
        data = deepcopy(EXAMPLE)
        data["roles"].append(dict(data["roles"][1]))
        errors = vr.validate(data)
        self.assertTrue(any("duplicate" in e for e in errors))

    def test_overlapping_owns(self):
        data = deepcopy(EXAMPLE)
        data["roles"][2]["owns"].append("draft-cards")
        errors = vr.validate(data)
        self.assertTrue(any("draft-cards" in e for e in errors))

    def test_missing_dispatcher(self):
        data = deepcopy(EXAMPLE)
        data["dispatcher"] = "Intern"
        errors = vr.validate(data)
        self.assertTrue(any("not a role" in e for e in errors))

    def test_required_fields(self):
        data = deepcopy(EXAMPLE)
        data["roles"][0]["mission"] = ""
        errors = vr.validate(data)
        self.assertTrue(any("mission" in e for e in errors))

    def test_owns_must_be_list(self):
        data = deepcopy(EXAMPLE)
        data["roles"][0]["owns"] = "scheduling"
        errors = vr.validate(data)
        self.assertTrue(any("owns must be a list" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
