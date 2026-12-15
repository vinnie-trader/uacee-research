"""Verification tests for the GENESIS-35 deterministic question bank and oracles."""

from __future__ import annotations

import json
import re
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BANK_PATH = ROOT / "library" / "genesis-35-question-bank.json"


def evaluate_oracle_py(oracle: dict, text: str) -> bool:
    kind = oracle["kind"]
    if kind == "exact-text":
        return text == oracle["expected"]
    if kind == "trimmed-text":
        a, b = text.strip(), oracle["expected"].strip()
        return a.lower() == b.lower() if oracle.get("ignoreCase") else a == b
    if kind == "regex":
        flags = re.IGNORECASE if "i" in oracle.get("flags", "") else 0
        return bool(re.search(oracle["pattern"], text, flags))
    if kind == "json-schema":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return False
        return _check_schema(oracle["schema"], data)
    if kind == "command":
        proc = subprocess.run(
            oracle["command"],
            input=text,
            text=True,
            capture_output=True,
            timeout=oracle.get("timeoutMs", 8000) / 1000,
        )
        return proc.returncode == 0
    raise ValueError(f"Unknown oracle kind: {kind}")


def _check_schema(schema: dict, val) -> bool:
    if "const" in schema and val != schema["const"]:
        return False
    if "enum" in schema and val not in schema["enum"]:
        return False
    t = schema.get("type")
    if t == "object":
        if not isinstance(val, dict):
            return False
        for req in schema.get("required", []):
            if req not in val:
                return False
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            if any(k not in props for k in val):
                return False
        for k, sub in props.items():
            if k in val and not _check_schema(sub, val[k]):
                return False
        return True
    if t == "array":
        if not isinstance(val, list):
            return False
        if "minItems" in schema and len(val) < schema["minItems"]:
            return False
        if "maxItems" in schema and len(val) > schema["maxItems"]:
            return False
        if "prefixItems" in schema:
            if not all(_check_schema(sub, val[i]) for i, sub in enumerate(schema["prefixItems"]) if i < len(val)):
                return False
        if "items" in schema:
            return all(_check_schema(schema["items"], item) for item in val)
        return True
    if t == "string":
        if not isinstance(val, str):
            return False
        if "pattern" in schema and not re.search(schema["pattern"], val):
            return False
        return True
    if t == "integer":
        return isinstance(val, int) and not isinstance(val, bool)
    if t == "number":
        return isinstance(val, (int, float)) and not isinstance(val, bool)
    if t == "boolean":
        return isinstance(val, bool)
    if t == "null":
        return val is None
    return True


class TestGenesisBank(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
        cls.questions = cls.bank["questions"]

    def test_counts_and_full_35_paper_coverage(self) -> None:
        self.assertEqual(len(self.questions), 108)
        self.assertEqual(self.bank["stats"]["coveredPapers"], 35)
        self.assertEqual(self.bank["stats"]["fastScreenQuestions"], 24)
        self.assertEqual(self.bank["stats"]["originUaceeCore"], 10)
        self.assertEqual(self.bank["stats"]["originGenesis35"], 98)
        ids = [q["id"] for q in self.questions]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate question IDs found")

    def test_every_golden_answer_passes_and_bogus_fails(self) -> None:
        for q in self.questions:
            with self.subTest(question=q["id"]):
                self.assertTrue(
                    evaluate_oracle_py(q["oracle"], q["goldenAnswer"]),
                    f"Golden answer FAILED oracle for {q['id']}",
                )
                self.assertFalse(
                    evaluate_oracle_py(q["oracle"], "___DEFINITELY_WRONG_OUTPUT_999___"),
                    f"Bogus answer unexpectedly PASSED oracle for {q['id']}",
                )


if __name__ == "__main__":
    unittest.main()
