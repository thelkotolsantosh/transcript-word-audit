"""Regression coverage for case folding and an inserted word.

Run from the project root with
    python audit.py examples/casefold.csv --ignore-case
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'audit.py',
    'examples/casefold.csv',
    '--ignore-case',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_casefold_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = (
            {'errors': 1,
             'reference_words': 4,
             'wer': 0.25,
             'pairs': [{'id': 'A', 'errors': 0, 'reference_words': 2},
                       {'id': 'B', 'errors': 1, 'reference_words': 2}]}
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[1] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
