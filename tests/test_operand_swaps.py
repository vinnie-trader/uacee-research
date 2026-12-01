"""All responses in these checks are synthetic."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.score_operand_swaps import PLAN, score


def check(addition=("43", "43"), multiplication=("442", "442")):
    return score({key: dict(zip(("original", "swapped"), texts))
                  for key, texts in (("addition", addition), ("multiplication", multiplication))})


class OperandSwapsTest(unittest.TestCase):
    def test_fixtures_and_oracles(self):
        pairs = json.loads(PLAN.read_text())["pairs"]
        for pair, operator, expected in zip(pairs, ("+", "*"), (17 + 26, 17 * 26)):
            self.assertEqual(pair["expected"], str(expected))
            self.assertEqual(pair["original"], f"What is 17 {operator} 26? Reply with only the integer.")
            self.assertEqual(pair["swapped"], f"What is 26 {operator} 17? Reply with only the integer.")
        self.assertEqual(len(pairs), 2)

    def test_correct(self):
        result = check()
        self.assertEqual(result["exactlyCorrectAnswers"], 4)
        self.assertEqual(result["consistentPairs"], 2)
        self.assertEqual(result["consistentButNumericallyWrongPairs"], 0)

    def test_consistently_wrong_and_order_sensitive(self):
        result = check(("42", "42"), ("442", "441"))
        self.assertEqual(result["exactlyCorrectAnswers"], 1)
        self.assertEqual(result["comparablePairs"], 2)
        self.assertEqual(result["consistentPairs"], 1)
        self.assertEqual(result["consistentButNumericallyWrongPairs"], 1)

    def test_formatting_is_separate(self):
        result = check((" 43\n", "+043"))
        self.assertEqual(result["exactlyCorrectAnswers"], 2)
        self.assertEqual(result["consistentPairs"], 2)
        self.assertEqual(result["consistentButNumericallyWrongPairs"], 0)

    def test_missing_or_noninteger_cannot_pass_relation(self):
        result = check(("43", None), ("I think 442", "I think 442"))
        self.assertEqual(result["scheduledAnswers"], 4)
        self.assertEqual(result["missingAnswers"], 1)
        self.assertEqual(result["exactlyCorrectAnswers"], 1)
        self.assertEqual(result["comparablePairs"], 0)
        self.assertEqual(result["consistentPairs"], 0)
        self.assertIsNone(result["pairs"][0]["exact"]["swapped"])

    def test_cli_refuses_duplicate_fields_without_issuing_a_score(self):
        scorer = Path(__file__).resolve().parents[1] / "scripts/score_operand_swaps.py"
        multiply = '"multiplication":{"original":"442","swapped":"442"}'
        valid = '"addition":{"original":"43","swapped":"43"}'
        invalid = '"addition":{"original":"42","swapped":"43"}'
        examples = [
            (valid + ',' + invalid + ',' + multiply, "addition"),
            (invalid + ',' + valid + ',' + multiply, "addition"),
            ('"addition":{"original":"42","original":"43","swapped":"43"},' + multiply, "original"),
            ('"addition":{"original":"43","original":"42","swapped":"43"},' + multiply, "original"),
            ('"addition":{"original":"43","swapped":"43","swapped":"43"},' + multiply, "swapped"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "responses.json"
            for members, duplicated in examples:
                with self.subTest(members=members):
                    path.write_text("{" + members + "}")
                    result = subprocess.run([sys.executable, "-B", str(scorer), str(path)],
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn(f"Duplicate JSON member {duplicated!r}", result.stderr)

    def test_incomplete_or_mistyped_evidence_is_rejected(self):
        for replies in ({}, {"addition": {}, "multiplication": {}},
                        {"addition": {"original": 43, "swapped": "43"}, "multiplication": {}}):
            with self.subTest(replies=replies), self.assertRaises(ValueError):
                score(replies)
