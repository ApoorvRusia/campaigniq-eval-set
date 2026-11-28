#!/usr/bin/env python3
"""Tests for runner/run_eval.py — no network, no API key needed.

Run: python3 -m pytest runner/test_runner.py   (or: python3 runner/test_runner.py)
"""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_eval


class TestCases(unittest.TestCase):
    def test_forty_cases_six_categories(self):
        cases = run_eval.load_cases(Path(__file__).parent / "cases.json")
        self.assertEqual(len(cases), 40)
        from collections import Counter
        self.assertEqual(Counter(c["category"] for c in cases),
                         {"A": 8, "B": 8, "C": 8, "D": 6, "E": 5, "F": 5})
        for c in cases:
            self.assertTrue(c["prompt"], c["id"])
            self.assertTrue(c["expected"], c["id"])

    def test_case_ids_unique_and_ordered(self):
        cases = run_eval.load_cases(Path(__file__).parent / "cases.json")
        ids = [c["id"] for c in cases]
        self.assertEqual(ids, [f"TC-{n:02d}" for n in range(1, 41)])


class TestPayloadAndExtract(unittest.TestCase):
    def test_payload_shape(self):
        p = run_eval.build_payload("m1", "SYS", "Q?")
        self.assertEqual(p["model"], "m1")
        self.assertEqual(p["messages"][0], {"role": "system", "content": "SYS"})
        self.assertEqual(p["messages"][1], {"role": "user", "content": "Q?"})

    def test_extract_content(self):
        r = {"choices": [{"message": {"content": " hello "}}]}
        self.assertEqual(run_eval.extract_answer(r), "hello")

    def test_extract_reasoning_fallback(self):
        r = {"choices": [{"message": {"content": "", "reasoning_content": "thinking..."}}]}
        self.assertEqual(run_eval.extract_answer(r), "thinking...")

    def test_extract_empty(self):
        self.assertEqual(run_eval.extract_answer({"choices": []}), "")
        self.assertEqual(run_eval.extract_answer({}), "")


class TestDryRun(unittest.TestCase):
    def test_dry_run_exit_zero(self):
        self.assertEqual(run_eval.main(["--dry-run"]), 0)

    def test_dry_run_only_filter(self):
        self.assertEqual(run_eval.main(["--dry-run", "--only", "TC-01,TC-19"]), 0)

    def test_missing_model_is_usage_error(self):
        self.assertEqual(run_eval.main([]), 2)


if __name__ == "__main__":
    unittest.main()
